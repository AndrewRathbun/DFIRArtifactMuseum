"""A Windows app to choose, download and check samples from the DFIR Artifact Museum.

Usage:
  python museum_app.py

It needs Python 3.8 or later, and Git 2.29 or later. Tools/museum-app.md explains how to use it.

The list of samples comes from the live page's samples.json, and the samples come from the museum's
repository on GitHub. Git downloads only the files that were chosen. Every file is then read back
from the disk and compared with the SHA256SUMS.txt list in the museum.

The app only downloads. It sends nothing, needs no account, and never replaces a file that you
changed unless you ask it to, and then your copy is kept. museum-samples.json, in the folder where
the samples are saved, records where each file came from and its SHA-256.

Only the Python standard library is used.
"""
import csv
import ctypes
import hashlib
import json
import os
import queue
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import webbrowser
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple
from urllib.error import HTTPError, URLError  # noqa: F401 - the tests use URLError
from urllib.request import Request, urlopen

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    from tkinter import font as tkfont
except ImportError:
    tk = None  # the tests of the downloads run without a window

VERSION = "1.0"
REPO = "https://github.com/AndrewRathbun/DFIRArtifactMuseum"
PAGE = "https://andrewrathbun.github.io/DFIRArtifactMuseum/"
LATEST = "https://raw.githubusercontent.com/AndrewRathbun/DFIRArtifactMuseum/main/Tools/museum_app.py"
GUIDE = f"{REPO}/blob/main/Tools/museum-app.md"
FORMAT = 1  # the version of samples.json that the app can read
LIST = "SHA256SUMS.txt"
RECORD = "museum-samples.json"
OLDEST_GIT = (2, 29)
LONGEST_FOLDER = 150  # Git cannot work in a folder with a much longer path. The samples inside can go past it
BATCH_BYTES, BATCH_FILES = 64_000_000, 500  # one request to GitHub
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

MATCH, DIFFERENT, MISSING, NOT_SAVED = "Match", "Different", "Missing", "Not saved"
CURRENT, UPDATE, CHANGED, GONE, BROKEN = "current", "update", "changed", "gone", "broken"


class Problem(Exception):
    """Something the person needs to know, in words they can use."""


class Cancelled(Exception):
    pass


class Result(NamedTuple):
    status: str
    sample: dict
    path: str  # inside the sample's folder
    size: int
    expected: str = ""
    actual: str = ""
    note: str = ""


# ---------- Small helpers ----------

def plural(number, word):
    return f"{number:,} {word}{'' if number == 1 else 's'}"


def exact_size(number):
    """Every unit that is big enough, with GB from 0.1 GB, as on the live page: 1,048,576 bytes | 1,024.00 KB | 1.00 MB"""
    parts = [plural(number, "byte")]
    for power, unit in enumerate(("KB", "MB", "GB"), 1):
        size = number / 1024 ** power
        if size >= (0.1 if unit == "GB" else 1):
            parts.append(f"{size:,.2f} {unit}")
    return " | ".join(parts)


def size_text(number):
    """Only the largest unit, as the live page shows on a phone: 1.00 MB"""
    return exact_size(number).split(" | ")[-1]


def total(samples):
    return sum(size for sample in samples for _, size, _ in sample["contents"])


def name_of(sample):
    return f"{sample['title']}, {sample['os_version']}"


def on_disk(path):
    """Windows needs a prefix for paths that are longer than 260 characters."""
    path = os.path.abspath(path)
    if os.name != "nt" or path.startswith("\\\\?\\"):
        return path
    return "\\\\?\\UNC" + path[1:] if path.startswith("\\\\") else "\\\\?\\" + path


def sha256(path):
    digest = hashlib.sha256()
    with open(on_disk(path), "rb") as file:
        while block := file.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def reason(error):
    return getattr(error, "strerror", None) or str(error)


def safe_path(path):
    """True if Windows can save this path, and it stays inside the chosen folder."""
    for part in path.split("/"):
        if not part or part in (".", "..") or part[-1] in ". " or re.search(r'[<>:"|?*\\\x00-\x1f]', part):
            return False
        if re.fullmatch(r"(con|prn|aux|nul|com\d|lpt\d)", part.split(".")[0].strip(), re.I):
            return False
    return True


def remove_folder(path):
    """Remove a temporary folder that the app made. Git marks its files as read-only."""
    def retry(function, name, _):
        os.chmod(name, stat.S_IWRITE)
        function(name)
    for _ in range(10):
        try:
            shutil.rmtree(on_disk(path), onerror=retry)
            return True
        except OSError:
            time.sleep(0.3)
    return False


# ---------- The list of samples ----------

def read_web(url, limit=50_000_000):
    try:
        request = Request(url, headers={"User-Agent": "museum-app", "Cache-Control": "no-cache"})
        with urlopen(request, timeout=30) as reply:
            content = reply.read(limit + 1)
    except HTTPError as error:
        raise Problem(f"The website answered with error {error.code}. Try again later.") from error
    except (OSError, ValueError) as error:
        raise Problem("There is no connection to the museum. Check your internet connection, then try again.") from error
    if len(content) > limit:
        raise Problem("The museum sent more than expected, so it was not used.")
    return content


def read_samples(content):
    """The samples in samples.json, or a Problem if the app cannot use it."""
    try:
        data = json.loads(content)
        if data["version"] != FORMAT:
            raise Problem("The museum's list has a new format. Get the latest version of this app.")
        samples = data["samples"]
        for sample in samples:
            for field in ("folder", "os", "title", "os_version", "source", "permission"):
                if not isinstance(sample[field], str):
                    raise TypeError(field)
            for path, size, digest in sample["contents"]:
                if not (isinstance(path, str) and isinstance(size, int) and re.fullmatch("[0-9a-f]{64}", digest)):
                    raise TypeError("contents")
    except (KeyError, TypeError, ValueError) as error:
        raise Problem("The museum's list could not be read. Try again in a few minutes.") from error
    return samples


def get_samples():
    return read_samples(read_web(PAGE + "samples.json"))


def latest_version():
    match = re.search(rb'^VERSION = "([\d.]+)"', read_web(LATEST), re.M)
    if not match:
        raise Problem("The latest version of the app could not be read.")
    return match[1].decode()


def newer(latest, current=VERSION):
    return [int(n) for n in latest.split(".") if n] > [int(n) for n in current.split(".")]


# ---------- Git ----------

def find_git():
    """The path and version of Git, or a Problem."""
    places = [shutil.which("git")]
    places += [os.path.join(os.environ.get(name, ""), *parts, "Git", "cmd", "git.exe")
               for name, parts in (("ProgramFiles", ()), ("LocalAppData", ("Programs",)))]
    for path in places:
        if path and os.path.isfile(path):
            try:
                reply = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=30, creationflags=NO_WINDOW)
            except (OSError, subprocess.SubprocessError):
                continue
            match = re.search(r"(\d+)\.(\d+)(\.\d+)?", reply.stdout)
            if match and (int(match[1]), int(match[2])) < OLDEST_GIT:
                raise Problem(f"Git {match[0]} is too old. Install version 2.29 or later.")
            if match:
                return path, match[0]
    raise Problem("Git was not found. Install it, then select Check again.")


class Git:
    """A temporary repository that only holds the files that are being downloaded."""

    def __init__(self, program, folder, url, cancel, log):
        self.cancel, self.log = cancel, log
        self.folder = os.path.join(folder, "git")
        self.env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
        # No questions about passwords: the museum is public
        self.env.update(GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", GIT_ASKPASS="", SSH_ASKPASS="",
                        GIT_NO_LAZY_FETCH="1", LC_ALL="C", LANGUAGE="C")
        self.command = [program, "--git-dir", self.folder, "-c", "safe.directory=*", "-c", "core.longpaths=true",
                        "-c", "gc.auto=0", "-c", "maintenance.auto=false", "-c", "credential.helper=",
                        "-c", "http.lowSpeedLimit=1000", "-c", "http.lowSpeedTime=60"]
        self.run("init", "--quiet", "--bare", "--template=")
        self.run("remote", "add", "origin", url)

    def start(self, args, **pipes):
        return subprocess.Popen([*self.command, *args], env=self.env, creationflags=NO_WINDOW, **pipes)

    def stop(self, process):
        """Git starts other programs, so stop those as well."""
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True, creationflags=NO_WINDOW)
        process.kill()
        process.wait()

    def run(self, *args, feed=b"", progress=None):
        with tempfile.TemporaryFile() as given, tempfile.TemporaryFile() as output:
            given.write(feed)
            given.seek(0)
            process = self.start(args, stdin=given, stdout=output, stderr=subprocess.PIPE)
            lines = []
            reader = threading.Thread(target=self.read_messages, args=(process.stderr, lines, progress), daemon=True)
            reader.start()
            while True:
                try:
                    code = process.wait(0.1)
                    break
                except subprocess.TimeoutExpired:
                    if self.cancel.is_set():
                        self.stop(process)
                        raise Cancelled from None
            reader.join(10)
            process.stderr.close()
            if code:
                self.log(f"git {args[0]} stopped with code {code}: " + " / ".join(lines))
                raise Problem(self.explain(lines))
            output.seek(0)
            return output.read()

    @staticmethod
    def read_messages(stream, lines, progress):
        line = b""
        while byte := stream.read(1):
            if byte not in b"\r\n":
                line += byte
                continue
            text, line = line.decode("utf-8", "replace").strip(), b""
            received = re.match(r"Receiving objects:.*?, ([\d.]+) (bytes|KiB|MiB|GiB)", text)
            if received and progress:
                progress(int(float(received[1]) * 1024 ** ("bytes", "KiB", "MiB", "GiB").index(received[2])))
            elif text and not re.match(r"(remote: )?[A-Z][a-z]+ \w+: +\d", text):
                lines.append(text)
        if line.strip():
            lines.append(line.decode("utf-8", "replace").strip())

    @staticmethod
    def explain(lines):
        text = " ".join(lines)
        if re.search("resolve host|connect to|timed out|timeout|unable to access|hung up|early EOF|reset|too slow|RPC failed", text, re.I):
            return "The connection to GitHub was lost or could not be made. Check your internet connection, then try again."
        if re.search("no space left|disk full|not enough space", text, re.I):
            return "The disk is full."
        return f"Git could not do this: {lines[-1] if lines else 'it gave no reason'}"

    def latest(self):
        """Get the folder names of the museum as it is now. Returns the commit and {path: Git's id of the file}."""
        self.run("fetch", "--quiet", "--depth", "1", "--filter=blob:none", "origin", "main")
        commit = self.run("rev-parse", "FETCH_HEAD").decode().strip()
        files = {}
        for line in self.run("ls-tree", "-r", "-z", commit).split(b"\0"):
            if line:
                details, path = line.split(b"\t", 1)
                mode, _, blob = details.decode().split()
                if mode.startswith("100"):  # ordinary files only
                    files[path.decode("utf-8", "replace")] = blob
        return commit, files

    def fetch(self, blobs, progress=None):
        self.run("-c", "fetch.negotiationAlgorithm=noop", "fetch", "--progress", "--no-tags", "--no-write-fetch-head",
                 "--filter=blob:none", "--stdin", "origin", feed="".join(f"{b}\n" for b in blobs).encode(), progress=progress)

    def read(self, blob):
        return self.run("cat-file", "blob", blob)

    def save(self, blobs, place):
        """Write each file to place(number). Yields (number, SHA-256 or None, what went wrong)."""
        with tempfile.TemporaryFile() as given:
            given.write("".join(f"{b}\n" for b in blobs).encode())
            given.seek(0)
            process = self.start(["cat-file", "--batch"], stdin=given, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            try:
                for number in range(len(blobs)):
                    if self.cancel.is_set():
                        raise Cancelled
                    head = process.stdout.readline().split()
                    if len(head) != 3 or head[1] != b"blob":
                        if not head:
                            raise Problem("Git stopped before all the files were saved.")
                        yield number, None, "GitHub did not send this file"
                        continue
                    left, digest, error = int(head[2]), hashlib.sha256(), None
                    try:
                        file = open(on_disk(place(number)), "wb")
                    except OSError as problem:
                        file, error = None, reason(problem)
                    while left:
                        block = process.stdout.read(min(left, 1 << 20))
                        if not block:
                            raise Problem("Git stopped before all the files were saved.")
                        left -= len(block)
                        digest.update(block)
                        try:
                            if file and not error:
                                file.write(block)
                        except OSError as problem:
                            error = reason(problem)
                    process.stdout.read(1)
                    try:
                        if file:
                            file.close()
                    except OSError as problem:
                        error = error or reason(problem)
                    yield number, None if error else digest.hexdigest(), error
            finally:
                if process.poll() is None:
                    self.stop(process)
                process.stdout.close()


# ---------- The record of what was downloaded ----------

def read_record(folder):
    """{sample folder: details}. A record that cannot be read is a Problem, so it is never replaced."""
    path = Path(on_disk(Path(folder) / RECORD))
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["version"] != 1 or not all(isinstance(s["files"], dict) for s in data["samples"].values()):
            raise ValueError
        return data["samples"]
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        raise Problem(f"{RECORD} in this folder could not be read. Move it somewhere else, or choose another folder.") from error


def write_record(folder, record):
    path = on_disk(Path(folder) / RECORD)
    text = json.dumps({"version": 1, "museum": REPO, "samples": record}, indent=1, ensure_ascii=False)
    with open(path + ".new", "w", encoding="utf-8", newline="\n") as file:
        file.write(text)
    os.replace(path + ".new", path)


def note_file(record, sample, commit, path, digest):
    entry = record.setdefault(sample["folder"], {"files": {}})
    for field in ("title", "os_version", "source", "source_url", "collected", "collected_with", "permission"):
        entry[field] = sample.get(field, "unknown")
    entry["commit"] = commit
    entry["checked"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entry["files"][path] = digest


# ---------- Downloading ----------

def read_sums(content):
    return {m[2]: m[1] for m in re.finditer(r"^([0-9a-f]{64}) [ *](.+?)\r?$", content.decode("utf-8", "replace"), re.M)}


def inside(folder, path):
    """False if a link or junction leads out of the chosen folder."""
    def real(name):
        name = os.path.realpath(on_disk(name))
        return os.path.normcase(re.sub(r"^\\\\\?\\(UNC(?=\\))?", lambda m: "\\" if m[1] else "", name))
    top = real(folder)
    try:
        return os.path.commonpath([top, real(path)]) == top
    except ValueError:  # another drive
        return False


def look(path):
    """What is at a path now: (SHA-256 or None, what went wrong)."""
    if not os.path.lexists(on_disk(path)):
        return None, None
    try:
        return sha256(path), None
    except OSError as error:
        return None, f"The file could not be read: {reason(error)}"


def spare_name(path):
    for number in range(1, 1000):
        name = f"{path}.old" if number == 1 else f"{path}.old{number}"
        if not os.path.lexists(on_disk(name)):
            return name
    raise OSError("there are too many old copies of this file")


class Download:
    """Downloads samples to a folder and checks every file.

    say(text, done, total) reports the progress, log(text) keeps the details. Files in replace, as
    full museum paths, are saved even if the person changed them. Their copy is kept, with .old at the end.
    """

    def __init__(self, samples, folder, say=lambda *_: None, log=lambda *_: None, cancel=None, replace=(), url=f"{REPO}.git"):
        self.samples, self.folder, self.say, self.log = samples, Path(folder), say, log
        self.cancel, self.replace, self.url = cancel or threading.Event(), set(replace), url
        self.stopped = ""  # why the download ended early

    def run(self):
        """Returns a Result for every file of every chosen sample."""
        program, version = find_git()
        self.log(f"Museum app {VERSION}, Git {version}, saving to {self.folder}")
        self.record = read_record(self.folder)
        try:
            os.makedirs(on_disk(self.folder), exist_ok=True)
            work = tempfile.mkdtemp(prefix=".museum-", dir=self.folder)
        except OSError as error:
            raise Problem(f"This folder cannot be used: {reason(error)}") from error
        try:
            self.say("Looking at the museum...", 0, 0)
            git = Git(program, work, self.url, self.cancel, self.log)
            self.commit, self.files = git.latest()
            self.log(f"Museum commit {self.commit}")
            self.make_plan(git)
            try:
                self.get(git, work)
            except Cancelled:
                self.stopped = "You stopped the download."
            except Problem as problem:
                self.stopped = str(problem)
            except OSError as error:
                self.stopped = f"The download stopped: {reason(error)}"
            return self.check()
        finally:
            if not remove_folder(work):
                self.log(f"The temporary folder {work} could not be removed. You can delete it.")

    def make_plan(self, git):
        """Find the museum's hash of each file, and decide which files to download."""
        tops = sorted({"/".join(s["folder"].split("/")[:2]) for s in self.samples})
        lists = {top: self.files.get(f"{top}/{LIST}") for top in tops}
        wanted = sorted({blob for blob in lists.values() if blob})
        if wanted:
            git.fetch(wanted)
        sums = {f"{top}/{path}": digest for top, blob in lists.items() if blob for path, digest in read_sums(git.read(blob)).items()}
        self.expected, self.notes, self.known, self.todo = {}, {}, {}, []
        listed = {f"{s['folder']}/{c[0]}" for s in self.samples for c in s["contents"]}
        for sample in self.samples:
            for path, size, _ in sample["contents"]:
                full = f"{sample['folder']}/{path}"
                self.expected[full] = sums.get(full, "")
                if not safe_path(full):
                    self.notes[full] = (NOT_SAVED, "Windows cannot save a file with this name")
                elif full not in self.files:
                    self.notes[full] = (MISSING, "This file is no longer in the museum")
                elif full not in sums:
                    self.notes[full] = (NOT_SAVED, "The museum has no hash for this file, so it cannot be checked")
                elif self.may_save(sample, path, full):
                    self.todo.append((sample, path, size, full))
        for folder in sorted({s["folder"] for s in self.samples}):
            new = [p for p in sums if p.startswith(folder + "/") and p not in listed and "/" not in p[len(folder) + 1:]]
            if new:
                self.log(f"{folder} has {plural(len(new), 'file')} that the list does not show yet. Check for updates in a few minutes.")

    def may_save(self, sample, path, full):
        """False if the file is already right, or if the person changed it."""
        if self.cancel.is_set():
            raise Cancelled
        place = self.folder / full
        if not inside(self.folder, place):
            self.notes[full] = (NOT_SAVED, "A link in this folder leads somewhere else, so it was not used")
            return False
        digest, error = look(place)
        if error:
            self.notes[full] = (NOT_SAVED, error)
            return False
        if digest == self.expected[full]:
            self.known[full] = digest
            return False
        if digest is None or full in self.replace:
            return True
        if digest == self.record.get(sample["folder"], {}).get("files", {}).get(path):
            return True  # the app saved this copy, and nobody changed it since
        self.notes[full] = (DIFFERENT, "Your copy is not the museum's, so it was left as it is")
        return False

    def get(self, git, work):
        whole, done, here = sum(t[2] for t in self.todo), 0, set()
        batches = [[]]
        for item in self.todo:
            batch = batches[-1]
            if batch and (len(batch) == BATCH_FILES or sum(t[2] for t in batch) + item[2] > BATCH_BYTES):
                batches.append([])
            batches[-1].append(item)
        self.say("Downloading...", 0, whole)
        for batch in batches:
            size = sum(t[2] for t in batch)
            blobs = [self.files[t[3]] for t in batch]
            need = sorted(set(blobs) - here)
            if need:
                git.fetch(need, lambda got, done=done, size=size: self.say("Downloading...", done + min(got, size), whole))
                here.update(need)
            for number, digest, error in git.save(blobs, lambda n: os.path.join(work, f"file{n}")):
                self.place(batch[number], os.path.join(work, f"file{number}"), digest, error)
            done += size
            self.say("Downloading...", done, whole)
            if batch:
                write_record(self.folder, self.record)

    def place(self, item, temporary, digest, error):
        """Move a downloaded file to its folder, if it is right and nothing is in the way."""
        sample, path, _, full = item
        place = self.folder / full
        if error:
            self.notes[full] = (NOT_SAVED, error)
        elif digest != self.expected[full]:
            self.notes[full] = (NOT_SAVED, "The file from GitHub does not match the museum's own hash list")
        else:
            try:
                os.makedirs(on_disk(place.parent), exist_ok=True)
                if not self.may_save(sample, path, full):  # it may have changed while the download ran
                    return
                if full in self.replace and os.path.lexists(on_disk(place)):
                    old = spare_name(str(place))
                    os.rename(on_disk(place), on_disk(old))
                    self.log(f"Your copy was kept as {old}")
                os.replace(on_disk(temporary), on_disk(place))
                note_file(self.record, sample, self.commit, path, digest)
                self.log(f"Saved {full}")
            except OSError as problem:
                self.notes[full] = (NOT_SAVED, reason(problem))

    def check(self):
        """Read every file back from the disk."""
        results, number = [], 0
        whole = total(self.samples)
        for sample in self.samples:
            for path, size, _ in sample["contents"]:
                full, place = f"{sample['folder']}/{path}", self.folder / sample["folder"] / path
                self.say("Checking the files...", number, whole)
                number += size
                expected, (status, note) = self.expected[full], self.notes.get(full, ("", ""))
                digest = self.known.get(full)
                if digest is None and safe_path(full) and inside(self.folder, place):
                    digest, error = look(place)
                    if error:
                        status, note = NOT_SAVED, error
                if not status:
                    if digest is None:
                        status = MISSING
                        note = "The download stopped before this file" if self.stopped else "The file is gone. Your antivirus may have removed it"
                    else:
                        status = MATCH if digest == expected else DIFFERENT
                        note = "" if status == MATCH else "Your copy is not the same as the museum's"
                if status == MATCH:
                    note_file(self.record, sample, self.commit, path, digest)
                results.append(Result(status, sample, path, size, expected, digest or "", note))
        if self.record:
            try:
                write_record(self.folder, self.record)
            except OSError as error:
                self.stopped = self.stopped or f"{RECORD} could not be saved, so the app cannot check these samples for updates: {reason(error)}"
        for r in results:
            if r.status != MATCH:
                self.log(f"{r.status.upper()}  {r.sample['folder']}/{r.path}: {r.note}")
        return results


def compare(folder, samples, say=lambda *_: None):
    """Compare downloaded samples with the museum's list. Returns [(sample folder, sample or None, state, text)]."""
    rows, by_folder, record = [], {s["folder"]: s for s in samples}, read_record(folder)
    for number, (name, entry) in enumerate(sorted(record.items())):
        say("Checking your samples...", number, len(record))
        sample = by_folder.get(name)
        if not sample:
            rows.append((name, None, GONE, "No longer in the museum. Your copy is kept"))
            continue
        old = changed = missing = broken = 0
        for path, _, museum in sample["contents"]:
            if not safe_path(f"{name}/{path}"):
                continue
            digest, error = look(Path(folder) / name / path)
            if error:
                broken += 1
            elif digest is None:
                missing += 1
            elif digest != museum:
                if digest == entry["files"].get(path):
                    old += 1
                else:
                    changed += 1
        text = [f"{plural(old, 'file')} changed in the museum"] if old else []
        text += [f"{plural(missing, 'file')} missing here"] if missing else []
        text += [f"You changed {plural(changed, 'file')}. {'It' if changed == 1 else 'They'} will be left as {'it is' if changed == 1 else 'they are'}"] if changed else []
        text += [f"{plural(broken, 'file')} could not be read"] if broken else []
        state = UPDATE if old or missing else BROKEN if broken else CHANGED if changed else CURRENT
        rows.append((name, sample, state, ". ".join(text) or "Up to date"))
    return rows


def write_report(path, results, commit, stopped=""):
    with open(path, "w", encoding="utf-8-sig", newline="") as file:
        rows = csv.writer(file)
        rows.writerow(["Result", "File", "Size in bytes", "Museum SHA-256", "Your SHA-256", "Note", "Sample", "Source", "Permission", "Museum commit"])
        for r in results:
            rows.writerow([r.status, f"{r.sample['folder']}/{r.path}", r.size, r.expected, r.actual, r.note,
                           name_of(r.sample), r.sample["source"], r.sample["permission"], commit])
        if stopped:
            rows.writerow(["Stopped early", "", "", "", "", stopped])


# ---------- The window ----------

LIGHT = dict(bg="#ffffff", ink="#23282a", soft="#5a6365", line="#d9dcdd", field="#ffffff", foot="#f4f5f5", accent="#a11d48",
             on_accent="#ffffff", good="#1b6b3a", bad="#b3261e", edge="#6b7476", head="#454b4c")
DARK = dict(bg="#1b1e1f", ink="#eceeee", soft="#a9b1b3", line="#3b4143", field="#1b1e1f", foot="#272b2c", accent="#ff9db5",
            on_accent="#1b1e1f", good="#7fd39a", bad="#ff9a8f", edge="#8b9496", head="#33383a")
FONT = "Segoe UI"
STEPS = (("choose", "Choose samples"), ("save", "Save folder"), ("download", "Download"), ("results", "Results"))
ALL = "All"
SETTINGS = Path(os.environ.get("APPDATA") or Path.home()) / "DFIRArtifactMuseum" / "settings.json"


def prefers_dark():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
            return not winreg.QueryValueEx(key, "AppsUseLightTheme")[0]
    except (ImportError, OSError):
        return False


def tools_of(sample):
    tools = sample.get("tools")
    return [t["name"] for t in tools if isinstance(t, dict) and isinstance(t.get("name"), str)] if isinstance(tools, list) else []


def words_of(sample):
    """The texts that Find looks through: the details, then the name of each file."""
    details = [sample["title"], str(sample.get("artifact", "")), sample["os"], sample["os_version"], sample["source"], sample["folder"], *tools_of(sample)]
    return ["\n".join(details).lower(), *(c[0].lower() for c in sample["contents"])]


def matches(texts, words):
    """True if one of the texts has every word."""
    return any(all(w in text for w in words) for text in texts)


def read_list(text):
    """The folders in a saved list of samples."""
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


class App:
    def __init__(self, root, settings=SETTINGS, get=get_samples, version=latest_version, url=f"{REPO}.git"):
        self.root, self.settings_path, self.get, self.version, self.url = root, Path(settings), get, version, url
        self.tell, self.ask = messagebox.showerror, messagebox.askyesno
        try:
            self.settings = dict(json.loads(self.settings_path.read_text(encoding="utf-8")))
        except (OSError, ValueError, TypeError):
            self.settings = {}
        self.dark = bool(self.settings.get("dark", prefers_dark()))
        folder = self.settings.get("folder")
        self.folder = tk.StringVar(value=folder if isinstance(folder, str) else str(Path.home() / "Museum samples"))
        self.samples, self.words, self.chosen, self.new = [], {}, set(), set()
        self.find, self.system, self.source = tk.StringVar(), tk.StringVar(value=ALL), tk.StringVar(value=ALL)
        self.found, self.result = tk.StringVar(), tk.StringVar(value=ALL)
        self.only_new, self.styled = False, None
        self.step, self.list_problem, self.git = "choose", "", None
        self.results, self.commit, self.stopped, self.saved_to = [], "", "", ""
        self.updates, self.update_rows = {}, []
        self.messages, self.cancel, self.busy, self.closing = queue.Queue(), threading.Event(), "", False
        self.log_lines, self.progress, self.pending = [], ("", 0, 0), None
        for value, change in ((self.find, self.fill), (self.system, self.fill), (self.source, self.fill),
                              (self.found, self.fill_results), (self.result, self.fill_results), (self.folder, self.folder_changed)):
            value.trace_add("write", lambda *_, change=change: change())
        root.title("DFIR Artifact Museum")
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.logo, self.icon = tk.PhotoImage(data=LOGO), tk.PhotoImage(data=ICON)
        root.iconphoto(True, self.icon)
        self.scale = root.winfo_fpixels("1i") / 96
        wide, high = min(self.px(1180), root.winfo_screenwidth() - 40), min(self.px(700), root.winfo_screenheight() - 120)
        root.geometry(f"{wide}x{high}+20+10")
        root.minsize(min(self.px(970), wide), min(self.px(560), high))
        root.bind("<Control-f>", lambda _: self.go_find())
        root.bind_class("TButton", "<Return>", lambda event: event.widget.invoke())
        self.draw()
        self.listening = self.root.after(50, self.listen)
        root.bind("<Destroy>", lambda event: event.widget is root and self.forget())
        self.load()

    def forget(self):
        """Nothing may run after the window has closed."""
        for waiting in (self.listening, self.pending):
            if waiting:
                self.root.after_cancel(waiting)

    def px(self, number):
        return round(number * self.scale)

    # ----- Work that runs beside the window -----

    def work(self, name, job, done):
        """Run job() in a thread, then done(answer, problem) in the window."""
        self.busy = name
        self.cancel.clear()

        def run():
            try:
                answer, problem = job(), ""
            except Problem as error:
                answer, problem = None, str(error)
            except Cancelled:
                answer, problem = None, "You stopped it."
            except Exception as error:  # noqa: BLE001 - a fault must be shown, not lost with the thread
                answer, problem = None, f"Something went wrong: {type(error).__name__}: {error}"
                self.messages.put(("log", problem))
            self.messages.put(("done", lambda: done(answer, problem)))
        threading.Thread(target=run, daemon=True).start()

    def say(self, text, done, total):
        self.messages.put(("say", (text, done, total)))

    def log(self, text):
        self.messages.put(("log", f"{datetime.now():%H:%M:%S}  {text}"))

    def listen(self):
        said = None
        for _ in range(500):
            try:
                kind, value = self.messages.get_nowait()
            except queue.Empty:
                break
            if kind == "say":
                said = value
            elif kind == "log":
                self.log_lines.append(value)
                self.add_log(value)
            else:
                self.busy = ""
                if self.closing:
                    self.root.destroy()
                    return
                value()
                self.check_ready()
        if said:
            self.progress = said
            self.show_progress()
        self.listening = self.root.after(80, self.listen)

    def close(self):
        if self.busy == "download":
            if not self.ask("DFIR Artifact Museum", "A download is running. Stop it and close the app?"):
                return
            self.closing = True
            self.cancel.set()
            return
        self.root.destroy()

    def remember(self, **values):
        self.settings.update(values)
        try:
            self.settings_path.parent.mkdir(parents=True, exist_ok=True)
            self.settings_path.write_text(json.dumps(self.settings, indent=1), encoding="utf-8")
        except OSError:
            pass  # the app works without its settings

    # ----- Drawing -----

    def draw(self):
        """Draw the whole window again, for a new step or theme."""
        self.c = DARK if self.dark else LIGHT
        for child in self.root.winfo_children():
            child.destroy()
        self.root.configure(bg=self.c["bg"])
        self.table = self.details = self.footer = self.count = self.bar = self.now = self.log_box = self.ready = self.go = None
        if self.styled != self.dark:  # slow, so only for a new theme
            self.styles()
            self.title_bar()
            self.styled = self.dark
        self.menu()
        self.header()
        if self.step != "updates":
            self.step_bar()
        page = tk.Frame(self.root, bg=self.c["bg"])
        foot = tk.Frame(self.root, bg=self.c["foot"])
        foot.pack(side="bottom", fill="x")
        tk.Frame(foot, bg=self.c["line"], height=1).pack(fill="x")
        page.pack(fill="both", expand=True, padx=self.px(14), pady=(0, self.px(8)))
        getattr(self, f"draw_{self.step}")(page, foot)

    def styles(self):
        c, style = self.c, ttk.Style(self.root)
        style.theme_use("clam")
        plain = dict(background=c["field"], foreground=c["ink"], bordercolor=c["edge"], lightcolor=c["field"], darkcolor=c["field"])
        rows = tkfont.Font(family=FONT, size=10).metrics("linespace") + self.px(6)
        style.configure(".", font=(FONT, 10))
        style.configure("TButton", padding=(self.px(11), self.px(4)), focuscolor=c["ink"], **plain)
        style.map("TButton", background=[("active", c["foot"]), ("disabled", c["foot"])], foreground=[("disabled", c["soft"])],
                  bordercolor=[("disabled", c["line"]), ("focus", c["accent"])], lightcolor=[("focus", c["accent"])], darkcolor=[("focus", c["accent"])])
        style.configure("Go.TButton", background=c["accent"], foreground=c["on_accent"], bordercolor=c["accent"], lightcolor=c["accent"],
                        darkcolor=c["accent"], focuscolor=c["on_accent"], font=(FONT, 10, "bold"))
        style.map("Go.TButton", background=[("disabled", c["line"]), ("active", c["accent"])], foreground=[("disabled", c["soft"])],
                  bordercolor=[("disabled", c["line"]), ("focus", c["ink"])], lightcolor=[("disabled", c["line"])], darkcolor=[("disabled", c["line"])])
        field = dict(fieldbackground=c["field"], insertcolor=c["ink"], arrowcolor=c["ink"], padding=self.px(3), **plain)
        focus = [("focus", c["accent"])]
        style.configure("TEntry", **field)
        style.map("TEntry", bordercolor=focus, lightcolor=focus, darkcolor=focus)
        style.configure("TCombobox", **field)
        style.map("TCombobox", fieldbackground=[("readonly", c["field"])], foreground=[("readonly", c["ink"])], bordercolor=focus,
                  lightcolor=focus, selectbackground=[("readonly", c["field"])], selectforeground=[("readonly", c["ink"])])
        for option, value in (("background", c["field"]), ("foreground", c["ink"]), ("selectBackground", c["accent"]),
                              ("selectForeground", c["on_accent"])):
            self.root.option_add(f"*TCombobox*Listbox.{option}", value)
        style.configure("Treeview", rowheight=rows, fieldbackground=c["field"], **plain)
        style.map("Treeview", background=[("selected", c["accent"])], foreground=[("selected", c["on_accent"])], bordercolor=focus)
        style.configure("Treeview.Heading", background=c["foot"], foreground=c["ink"], font=(FONT, 10, "bold"), relief="flat",
                        padding=(self.px(4), self.px(4)), bordercolor=c["foot"], lightcolor=c["foot"], darkcolor=c["foot"])
        style.map("Treeview.Heading", background=[("active", c["foot"])])
        style.configure("Vertical.TScrollbar", background=c["foot"], troughcolor=c["bg"], bordercolor=c["line"], arrowcolor=c["ink"], lightcolor=c["foot"], darkcolor=c["foot"])
        style.map("Vertical.TScrollbar", background=[("disabled", c["bg"]), ("active", c["line"])], arrowcolor=[("disabled", c["line"])])
        style.configure("TProgressbar", background=c["accent"], troughcolor=c["foot"], bordercolor=c["line"], lightcolor=c["accent"],
                        darkcolor=c["accent"], thickness=self.px(18))
        self.ticked, self.empty = self.box(True), self.box(False)

    def box(self, ticked):
        """A tick box for a row of the table."""
        size, c = self.px(13), self.c
        image = tk.PhotoImage(width=size + self.px(5), height=size)
        image.put(c["edge"], to=(0, 0, size, size))
        image.put(c["accent"] if ticked else c["field"], to=(1, 1, size - 1, size - 1))
        if ticked:
            thick = max(2, self.px(1.6))
            points = [(0.20 + 0.25 * i / 20, 0.48 + 0.25 * i / 20) for i in range(21)] + [(0.45 + 0.35 * i / 20, 0.73 - 0.45 * i / 20) for i in range(21)]
            for x, y in points:
                left, top = int(x * size) - thick // 2, int(y * size) - thick // 2
                image.put(c["on_accent"], to=(left, top, left + thick, top + thick))
        return image

    def title_bar(self):
        if os.name == "nt":
            try:
                self.root.update_idletasks()
                user = ctypes.windll.user32
                user.GetParent.restype, user.GetParent.argtypes = ctypes.c_void_p, [ctypes.c_void_p]
                value = ctypes.c_int(int(self.dark))
                ctypes.windll.dwmapi.DwmSetWindowAttribute(ctypes.c_void_p(user.GetParent(self.root.winfo_id())), 20, ctypes.byref(value), 4)
            except (OSError, AttributeError):
                pass  # older versions of Windows have no dark title bar

    def menu(self):
        bar = tk.Menu(self.root)
        idle = "disabled" if self.busy == "download" else "normal"
        menus = (("File", (("Load list...", self.load_list, idle), ("Save list...", self.save_list, "normal"), ("Close", self.close, "normal"))),
                 ("View", (("Light mode" if self.dark else "Dark mode", self.switch, "normal"), ("Find\tCtrl+F", self.go_find, idle))),
                 ("Help", (("How to use this app", lambda: webbrowser.open(GUIDE), "normal"), ("The museum's live page", lambda: webbrowser.open(PAGE), "normal"),
                           ("Check for updates", self.check_updates, idle), ("About", self.about, "normal"))))
        for name, items in menus:
            menu = tk.Menu(bar, tearoff=0)
            for text, command, state in items:
                label, _, key = text.partition("\t")
                menu.add_command(label=label, accelerator=key, command=command, state=state)
            bar.add_cascade(label=name, menu=menu, underline=0)
        self.root.configure(menu=bar)

    def about(self):
        messagebox.showinfo("About", f"DFIR Artifact Museum app, version {VERSION}\n\nDownloads samples from the museum and checks their hashes.\n\n{REPO}")

    def header(self):
        head = tk.Frame(self.root, bg=self.c["head"])
        head.pack(fill="x")
        tk.Label(head, image=self.logo, bd=0).pack(side="left", padx=self.px(14), pady=self.px(8))
        text = tk.Frame(head, bg=self.c["head"])
        text.pack(side="left")
        self.label(text, "DFIR Artifact Museum", "#ffffff", font=(FONT, 14, "bold")).pack(anchor="w")
        self.label(text, "Download samples and check their hashes", "#fff2f4").pack(anchor="w")
        self.update_button = self.button(head, "Check for updates", self.check_updates, side="right", padx=self.px(14))
        self.button(head, "Light mode" if self.dark else "Dark mode", self.switch, side="right")
        if self.busy in ("download", "updates"):
            self.update_button.state(["disabled"])
        tk.Frame(self.root, bg="#d9476f", height=self.px(3)).pack(fill="x")

    def step_bar(self):
        bar, c, at = tk.Frame(self.root, bg=self.c["bg"]), self.c, [s[0] for s in STEPS].index(self.step)
        bar.pack(fill="x", padx=self.px(12), pady=(self.px(10), self.px(6)))
        for i, (_, text) in enumerate(STEPS):
            bar.columnconfigure(i, weight=1, uniform="step")
            edge = tk.Frame(bar, bg=c["accent"] if i == at else c["line"], padx=1, pady=1)
            edge.grid(row=0, column=i, sticky="ew", padx=2)
            tk.Label(edge, text=f"✓  {text}" if i < at else f"{i + 1}  {text}", bg=c["accent"] if i == at else c["foot"],
                     fg=c["on_accent"] if i == at else c["good"] if i < at else c["ink"],
                     font=(FONT, 10, "bold" if i == at else "normal"), pady=self.px(6)).pack(fill="x")

    def label(self, parent, text, color=None, **options):
        return tk.Label(parent, text=text, fg=color or self.c["ink"], bg=parent["bg"], anchor="w", justify="left", **{"font": (FONT, 10), **options})

    def button(self, parent, text, command, go=False, side="left", padx=None, pady=0):
        button = ttk.Button(parent, text=text, command=command, style="Go.TButton" if go else "TButton")
        button.pack(side=side, padx=padx if padx is not None else (0, self.px(7)), pady=pady)
        return button

    def foot(self, foot, text, back, go, command):
        self.footer = self.label(foot, text)
        self.go = self.button(foot, go, command, go=True, side="right", padx=self.px(14), pady=self.px(9))
        if back:
            self.button(foot, "Back", back, side="right", padx=0)
        self.footer.pack(side="left", padx=self.px(14))

    def choices(self, parent, text, value, values, width):
        self.label(parent, text).pack(side="left", padx=(self.px(12), self.px(6)))
        ttk.Combobox(parent, textvariable=value, values=[ALL, *values], width=width, state="readonly").pack(side="left")

    def row(self, parent):
        row = tk.Frame(parent, bg=self.c["bg"])
        row.pack(fill="x", pady=(0, self.px(6)))
        return row

    def make_table(self, parent, columns):
        frame = tk.Frame(parent, bg=self.c["bg"])
        frame.pack(fill="both", expand=True)
        table = ttk.Treeview(frame, columns=[name for name, _ in columns[1:]], selectmode="browse", height=3)
        for i, (name, width) in enumerate(columns):
            key = "#0" if i == 0 else name
            table.heading(key, text=name, anchor="w")
            table.column(key, width=self.px(width), minwidth=self.px(40), anchor="w", stretch=name not in ("Files", "Size"))
        bar = ttk.Scrollbar(frame, command=table.yview)
        table.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        table.pack(side="left", fill="both", expand=True)
        for tag in ("good", "bad", "soft"):
            table.tag_configure(tag, foreground=self.c[tag])
        return table

    def text_box(self, parent, height, **pack):
        """Text that can be copied but not changed."""
        box = tk.Text(parent, height=height, bg=self.c["field"], fg=self.c["ink"], font=("Consolas", 10), relief="flat", bd=0, highlightthickness=1,
                      highlightbackground=self.c["line"], highlightcolor=self.c["accent"], padx=self.px(7), pady=self.px(5), wrap="word",
                      selectbackground=self.c["accent"], selectforeground=self.c["on_accent"], insertwidth=0)
        box.bind("<Key>", lambda e: None if e.keysym in ("Up", "Down", "Left", "Right", "Prior", "Next", "Home", "End") or e.state & 4 and e.keysym.lower() in "ac" else "break")
        box.bind("<Tab>", lambda e: (e.widget.tk_focusNext().focus(), "break")[1])
        box.bind("<<Cut>>", lambda _: "break")
        box.bind("<<Paste>>", lambda _: "break")
        box.pack(**pack)
        return box

    def make_details(self, parent, height):
        frame = tk.Frame(parent, bg=self.c["bg"])
        frame.pack(side="bottom", fill="x", pady=(self.px(7), 0))
        self.label(frame, "Details of the chosen line", font=(FONT, 10, "bold")).pack(anchor="w", pady=(0, self.px(4)))
        self.details = self.text_box(frame, height, fill="x")

    def show_details(self, pairs):
        wide = max((len(name) for name, _ in pairs), default=0) + 3
        self.details.delete("1.0", "end")
        self.details.insert("1.0", "\n".join(f"{name + ':':<{wide}}{value}" for name, value in pairs))

    def show(self, step):
        self.step = step
        self.draw()

    def switch(self):
        self.dark = not self.dark
        self.remember(dark=self.dark)
        self.draw()

    # ----- Step 1: choose samples -----

    def load(self):
        self.list_problem = ""

        def done(samples, problem):
            self.list_problem = problem
            if samples is not None:
                self.use(samples)
                if not isinstance(self.settings.get("seen"), list):
                    self.remember(seen=sorted(s["folder"] for s in samples))
            self.draw()
        self.work("list", self.get, done)
        self.draw()

    def use(self, samples):
        self.samples = sorted(samples, key=lambda s: (s["title"].lower(), s["folder"].lower()))
        self.words = {s["folder"]: words_of(s) for s in samples}
        self.chosen &= set(self.words)

    def picked(self):
        return [s for s in self.samples if s["folder"] in self.chosen]

    def shown(self):
        words = self.find.get().lower().split()
        return [s for s in self.samples if self.system.get() in (ALL, s["os"]) and self.source.get() in (ALL, s["source"])
                and (not self.only_new or s["folder"] in self.new) and matches(self.words[s["folder"]], words)]

    def draw_choose(self, page, foot):
        self.foot(foot, "", None, f"Next: {dict(STEPS)['save']}", lambda: self.show("save"))
        row = self.row(page)
        self.button(row, "Select all shown", self.select_shown)
        self.button(row, "Clear", self.clear)
        self.button(row, "Load list...", self.load_list)
        self.button(row, "Save list...", self.save_list)
        if self.only_new:
            self.button(row, "Show all samples", self.show_all)
        row = self.row(page)
        self.label(row, "Find").pack(side="left", padx=(0, self.px(6)))
        self.find_box = ttk.Entry(row, textvariable=self.find, width=26)
        self.find_box.pack(side="left")
        self.choices(row, "System", self.system, sorted({s["os"] for s in self.samples}, key=str.lower), 13)
        self.choices(row, "Source", self.source, sorted({s["source"] for s in self.samples}, key=str.lower), 24)
        self.count = self.label(row, "", self.c["soft"])
        self.count.pack(side="left", padx=self.px(12))
        if not self.samples:
            place = tk.Frame(page, bg=self.c["bg"])
            place.pack(expand=True)
            self.label(place, self.list_problem or "Getting the list of samples...", self.c["bad"] if self.list_problem else None).pack(pady=self.px(10))
            if self.list_problem:
                self.button(place, "Try again", self.load, side="top", padx=0)
            self.go.state(["disabled"])
            return
        self.make_details(page, 6)
        self.table = self.make_table(page, (("Sample", 125), ("Version", 130), ("Source", 140), ("Folder", 130), ("Files", 45), ("Size", 345)))
        self.table.bind("<<TreeviewSelect>>", lambda _: self.sample_details())
        self.table.bind("<space>", lambda _: self.toggle(self.table.focus()))
        self.table.bind("<ButtonRelease-1>", self.click)
        self.fill()

    def click(self, event):
        if self.table.identify_region(event.x, event.y) == "tree":
            self.toggle(self.table.identify_row(event.y))

    def toggle(self, folder):
        if folder:
            self.chosen ^= {folder}
            self.table.item(folder, image=self.ticked if folder in self.chosen else self.empty)
            self.totals()
        return "break"

    def fill(self):
        if self.step != "choose" or not self.table:
            return
        self.table.delete(*self.table.get_children())
        shown = self.shown()
        for s in shown:
            self.table.insert("", "end", iid=s["folder"], text=" " + s["title"], image=self.ticked if s["folder"] in self.chosen else self.empty,
                              values=(s["os_version"], s["source"], s["folder"].split("/", 2)[-1], f"{len(s['contents']):,}", exact_size(total([s]))))
        self.count.configure(text=f"{len(shown)} of {len(self.samples)} samples")
        if shown:
            self.table.selection_set(shown[0]["folder"])
            self.table.focus(shown[0]["folder"])
        else:
            self.show_details([("No samples", "Nothing matches. Change what is in Find, System or Source.")])
        self.totals()

    def totals(self):
        picked = self.picked()
        files = sum(len(s["contents"]) for s in picked)
        self.footer.configure(text=f"{plural(len(picked), 'sample')} chosen, {plural(files, 'file')}, {exact_size(total(picked))}" if picked
                              else "Choose the samples you want: click the box, or press Space")
        self.go.state(["!disabled" if picked else "disabled"])

    def sample_details(self):
        sample = next((s for s in self.samples if s["folder"] in self.table.selection()), None)
        if sample:
            names, tools = [c[0] for c in sample["contents"]], tools_of(sample)
            self.show_details([("Folder", sample["folder"]), ("Source", sample["source"]), ("Permission", sample["permission"]),
                               ("Size", exact_size(total([sample]))), ("Files", ", ".join(names[:12]) + (f" and {len(names) - 12:,} more" if len(names) > 12 else "")),
                               ("Tools", ", ".join(tools) or "none listed")])

    def select_shown(self):
        self.chosen |= {s["folder"] for s in self.shown()}
        self.fill()

    def clear(self):
        self.chosen.clear()
        self.fill()

    def show_all(self):
        self.only_new = False
        self.draw()

    def go_find(self):
        if self.busy != "download":
            if self.step != "choose":
                self.show("choose")
            self.find_box.focus()

    def load_list(self):
        if not self.samples or self.busy == "download":
            return
        name = filedialog.askopenfilename(title="Load list", filetypes=[("Text", "*.txt"), ("All files", "*.*")])
        if name:
            try:
                folders = read_list(Path(name).read_text(encoding="utf-8-sig"))
            except (OSError, ValueError) as error:
                self.tell("Load list", f"The list could not be read: {reason(error)}")
                return
            self.choose_folders(folders)

    def choose_folders(self, folders):
        unknown = [f for f in folders if f not in self.words]
        self.chosen = set(folders) - set(unknown)
        self.show("choose")
        if unknown:
            more = f"\n...and {len(unknown) - 10} more" if len(unknown) > 10 else ""
            self.tell("Load list", "These are not in the museum, so they were not chosen:\n\n" + "\n".join(unknown[:10]) + more)

    def save_list(self):
        if not self.chosen:
            self.tell("Save list", "Choose some samples first.")
            return
        name = filedialog.asksaveasfilename(title="Save list", defaultextension=".txt", initialfile="museum-list.txt", filetypes=[("Text", "*.txt")])
        if name:
            try:
                Path(name).write_text("# Samples from the DFIR Artifact Museum\n" + "".join(f"{s['folder']}\n" for s in self.picked()), encoding="utf-8")
            except OSError as error:
                self.tell("Save list", f"The list could not be saved: {reason(error)}")

    # ----- Step 2: where to save -----

    def draw_save(self, page, foot):
        picked = self.picked()
        self.foot(foot, "Nothing is downloaded until you select Download.", lambda: self.show("choose"), "Download", self.start)
        self.label(page, "1. Where to save", font=(FONT, 10, "bold")).pack(anchor="w")
        frame = tk.Frame(page, bg=self.c["bg"], highlightthickness=1, highlightbackground=self.c["line"], padx=self.px(12), pady=self.px(9))
        frame.pack(fill="x", pady=(self.px(4), self.px(10)))
        row = tk.Frame(frame, bg=self.c["bg"])
        row.pack(fill="x")
        self.label(row, "Folder").pack(side="left", padx=(0, self.px(7)))
        self.button(row, "Browse...", self.browse, side="right", padx=(self.px(7), 0))
        ttk.Entry(row, textvariable=self.folder).pack(side="left", fill="x", expand=True)
        self.ready = tk.Frame(frame, bg=self.c["bg"])
        self.ready.pack(fill="x", pady=(self.px(8), 0))
        self.label(page, "2. What will be downloaded", font=(FONT, 10, "bold")).pack(anchor="w", pady=(0, self.px(4)))
        table = self.make_table(page, (("Sample", 210), ("Folder in the museum", 310), ("Files", 45), ("Size", 345)))
        for s in picked:
            table.insert("", "end", text=name_of(s), values=(s["folder"], f"{len(s['contents']):,}", exact_size(total([s]))))
        table.insert("", "end", text="Total", values=("", f"{sum(len(s['contents']) for s in picked):,}", exact_size(total(picked))), tags=("soft",))
        self.check_ready()

    def browse(self):
        name = filedialog.askdirectory(title="Save folder", initialdir=self.folder.get())
        if name:
            self.folder.set(str(Path(name)))

    def folder_changed(self):
        if self.pending:
            self.root.after_cancel(self.pending)
        self.pending = self.root.after(300, self.check_ready)

    def readiness(self):
        """[(True if fine, text)] for Git, the folder and the space."""
        checks = []
        if not self.git:
            try:
                self.git = find_git()
            except Problem as problem:
                checks.append((False, str(problem)))
        if self.git:
            checks.append((True, f"Git was found (version {self.git[1]})"))
        text, need = self.folder.get().strip(), total(self.picked()) * 2
        place = Path(text)
        try:
            if not text or not place.is_absolute():
                return [*checks, (False, r"Enter the full path of a folder, such as C:\Museum samples")]
            if len(text) > LONGEST_FOLDER:
                return [*checks, (False, "The path of this folder is too long. Choose one that is shorter")]
            near = next((p for p in (place, *place.parents) if p.exists()), None)
            if not near:
                return [*checks, (False, "This drive was not found")]
            if not near.is_dir():
                return [*checks, (False, "This is a file, not a folder")]
            checks.append((True, "The folder was found" if near == place else "A new folder will be made"))
            free = shutil.disk_usage(near).free
            checks.append((free > need, f"There is enough space ({size_text(free)} free)" if free > need
                           else f"There is not enough space: {size_text(need)} is needed while downloading, and {size_text(free)} is free"))
        except (OSError, ValueError) as error:
            checks.append((False, f"This folder cannot be used: {reason(error)}"))
        return checks

    def check_ready(self):
        self.pending = None
        if self.step != "save" or not self.ready:
            return
        for child in self.ready.winfo_children():
            child.destroy()
        checks = self.readiness()
        for fine, text in checks:
            self.label(self.ready, f"{'✓' if fine else '✗'} {text}", self.c["good" if fine else "bad"]).pack(side="left" if all(c[0] for c in checks) else "top",
                                                                                                           anchor="w", padx=(0, self.px(18)))
        if not self.git:
            row = tk.Frame(self.ready, bg=self.c["bg"])
            row.pack(anchor="w", pady=(self.px(6), 0))
            self.button(row, "Get Git", lambda: webbrowser.open("https://git-scm.com/downloads/win"))
            self.button(row, "Check again", self.check_ready)
        self.go.state(["!disabled" if all(c[0] for c in checks) and self.chosen and not self.busy else "disabled"])

    # ----- Step 3: download -----

    def start(self, samples=None, replace=(), folder=None):
        if self.busy:
            return
        samples, folder = samples or self.picked(), folder or self.folder.get().strip()
        self.chosen = {s["folder"] for s in samples}
        self.folder.set(folder)
        self.remember(folder=folder)
        self.log_lines, self.progress, self.saved_to = [], ("Starting...", 0, 0), folder
        download = Download(samples, folder, self.say, self.log, self.cancel, replace, self.url)

        def done(results, problem):
            if results is None:
                self.show("save")
                self.tell("Download", problem)
                return
            order = (DIFFERENT, MISSING, NOT_SAVED, MATCH)
            self.results = sorted(results, key=lambda r: order.index(r.status))
            self.commit, self.stopped = download.commit, download.stopped
            self.found.set("")
            self.result.set(ALL)
            self.show("results")
        self.work("download", download.run, done)
        self.show("download")

    def draw_download(self, page, foot):
        self.foot(foot, "Files that are finished are kept if you stop.", None, "Stop", self.stop)
        self.now = self.label(page, "")
        self.now.pack(anchor="w", pady=(self.px(10), self.px(6)))
        self.bar = ttk.Progressbar(page, maximum=1000)
        self.bar.pack(fill="x", pady=(0, self.px(12)))
        self.label(page, "What is happening", font=(FONT, 10, "bold")).pack(anchor="w", pady=(0, self.px(4)))
        self.log_box = self.text_box(page, 5, fill="both", expand=True)
        self.log_box.insert("1.0", "".join(f"{line}\n" for line in self.log_lines))
        self.log_box.see("end")
        self.show_progress()

    def stop(self):
        self.cancel.set()
        self.go.state(["disabled"])
        self.footer.configure(text="Stopping...")

    def show_progress(self):
        text, done, whole = self.progress
        if self.step == "download" and self.bar:
            share = min(1, done / whole) if whole else 0
            self.bar.configure(value=share * 1000)
            self.now.configure(text=f"{text} {share:.0%}, {size_text(done)} of {size_text(whole)}" if whole else text)
        elif self.step == "updates" and self.now:
            self.now.configure(text=text)

    def add_log(self, line):
        if self.step == "download" and self.log_box:
            self.log_box.insert("end", line + "\n")
            if int(self.log_box.index("end-1c").split(".")[0]) > 2000:
                self.log_box.delete("1.0", "500.0")
            self.log_box.see("end")

    # ----- Step 4: results -----

    def draw_results(self, page, foot):
        counts = {s: sum(r.status == s for r in self.results) for s in (MATCH, DIFFERENT, MISSING, NOT_SAVED)}
        self.foot(foot, "A match means that your copy is the same as the museum's.", lambda: self.show("save"), "New download", self.new_download)
        row = self.row(page)
        self.button(row, "Open folder", self.open_folder)
        self.button(row, "Save report...", self.save_report)
        if counts[DIFFERENT]:
            self.button(row, f"Download {plural(counts[DIFFERENT], 'different file')} again", self.replace_different)
        if counts[MISSING] or counts[NOT_SAVED]:
            self.button(row, "Try again", self.try_again)
        self.button(row, "Show log", self.show_log)
        if self.stopped:
            self.label(page, f"✗ {self.stopped}", self.c["bad"]).pack(anchor="w", pady=(0, self.px(6)))
        row = self.row(page)
        self.label(row, "Find").pack(side="left", padx=(0, self.px(6)))
        ttk.Entry(row, textvariable=self.found, width=26).pack(side="left")
        self.choices(row, "Result", self.result, [s for s in counts if counts[s]], 11)
        good = counts[MATCH] == len(self.results)
        text = f"All {plural(len(self.results), 'file')} match" if good and len(self.results) > 1 else ", ".join(
            [f"{plural(len(self.results), 'file')}: {counts[MATCH]:,} match", *(f"{counts[s]:,} {s.lower()}" for s in (DIFFERENT, MISSING, NOT_SAVED))])
        self.label(row, text, self.c["good" if good else "bad"]).pack(side="left", padx=self.px(12))
        self.make_details(page, 5)
        self.table = self.make_table(page, (("Result", 90), ("File", 180), ("Sample", 150), ("Folder", 150), ("Size", 345)))
        self.table.bind("<<TreeviewSelect>>", lambda _: self.result_details())
        self.fill_results()

    def fill_results(self):
        if self.step != "results" or not self.table:
            return
        self.table.delete(*self.table.get_children())
        words = self.found.get().lower().split()
        for i, r in enumerate(self.results):
            full = f"{r.sample['folder']}/{r.path}"
            if self.result.get() in (ALL, r.status) and all(w in f"{full} {name_of(r.sample)}".lower() for w in words):
                self.table.insert("", "end", iid=str(i), text=f"{'✓' if r.status == MATCH else '✗'}  {r.status}", tags=("good" if r.status == MATCH else "bad",),
                                  values=(r.path, name_of(r.sample), r.sample["folder"].split("/", 2)[-1], exact_size(r.size)))
        rows = self.table.get_children()
        if rows:
            self.table.selection_set(rows[0])
            self.table.focus(rows[0])
        else:
            self.show_details([])

    def result_details(self):
        chosen = self.table.selection()
        if chosen:
            r = self.results[int(chosen[0])]
            text = "MATCH. This copy is the same as the museum's." if r.status == MATCH else f"{r.status.upper()}. {r.note}."
            self.show_details([("File", f"{r.sample['folder']}/{r.path}"), ("Museum size", exact_size(r.size)), ("Result", text),
                               ("Museum SHA-256", r.expected or "none"), ("Your SHA-256", r.actual or "none")])

    def new_download(self):
        self.chosen.clear()
        self.show("choose")

    def samples_of(self, *statuses):
        found = {r.sample["folder"]: r.sample for r in self.results if r.status in statuses}
        return list(found.values())

    def replace_different(self):
        files = [f"{r.sample['folder']}/{r.path}" for r in self.results if r.status == DIFFERENT]
        if self.ask("Download again", f"Save the museum's copy of {plural(len(files), 'file')}?\n\nYour own copy is kept in the same folder, with .old at the end of its name."):
            self.start(self.all_samples(), replace=files, folder=self.saved_to)

    def all_samples(self):
        return self.samples_of(MATCH, DIFFERENT, MISSING, NOT_SAVED)

    def try_again(self):
        self.start(self.all_samples(), folder=self.saved_to)

    def open_folder(self):
        try:
            os.startfile(self.saved_to)
        except (OSError, AttributeError) as error:
            self.tell("Open folder", f"The folder could not be opened: {reason(error)}")

    def save_report(self):
        name = filedialog.asksaveasfilename(title="Save report", defaultextension=".csv", initialfile="museum-report.csv", filetypes=[("CSV", "*.csv")])
        if name:
            try:
                write_report(name, self.results, self.commit, self.stopped)
            except OSError as error:
                self.tell("Save report", f"The report could not be saved: {reason(error)}")

    def show_log(self):
        window = tk.Toplevel(self.root, bg=self.c["bg"])
        window.title("Log")
        window.geometry(f"{self.px(760)}x{self.px(420)}")
        box = self.text_box(window, 10, fill="both", expand=True, padx=self.px(10), pady=self.px(10))
        box.insert("1.0", "\n".join(self.log_lines))
        window.bind("<Escape>", lambda _: window.destroy())
        box.focus()

    # ----- Updates -----

    def check_updates(self):
        """Only runs when the person asks for it."""
        if self.busy:
            return
        folder = self.folder.get().strip()

        def job():
            found = {}
            for key, get in (("version", self.version), ("samples", self.get)):
                self.say("Looking at the museum...", 0, 0)
                try:
                    found[key] = get()
                except Problem as problem:
                    found[key + "_problem"] = str(problem)
            try:
                found["rows"] = compare(folder, found["samples"], self.say) if "samples" in found else []
            except Problem as problem:
                found["rows"], found["rows_problem"] = [], str(problem)
            return found

        def done(found, problem):
            self.updates = found or {"version_problem": problem, "samples_problem": problem, "rows": []}
            if "samples" in self.updates:
                self.use(self.updates["samples"])
                folders, seen = set(self.words), self.settings.get("seen")
                self.new = folders - set(seen if isinstance(seen, list) else folders)
                self.remember(seen=sorted(folders))
            if self.step in ("updates", "choose"):
                self.draw()
        self.updates, self.updates_folder, self.progress = {}, folder, ("Checking...", 0, 0)
        self.work("updates", job, done)
        self.show("updates")

    def draw_updates(self, page, foot):
        self.foot(foot, "The app only checks for updates when you ask it to. It never updates itself.", None, f"Back to {dict(STEPS)['choose']}", lambda: self.show("choose"))
        self.label(page, "Check for updates", font=(FONT, 14, "bold")).pack(anchor="w", pady=self.px(8))
        found = self.updates
        if not found:
            self.now = self.label(page, "")
            self.now.pack(anchor="w")
            self.show_progress()
            return
        new = plural(len(self.new), "folder")
        latest = found.get("version", "0")
        for title, problem, text, button, command in (
                ("1. This app", found.get("version_problem"), f"A new version is ready: {latest}. You have {VERSION}." if newer(latest) else f"You have the latest version, {VERSION}.",
                 "Open the download page" if newer(latest) else "", lambda: webbrowser.open(GUIDE)),
                ("2. The museum", found.get("samples_problem"), f"{new} of samples {'was' if len(self.new) == 1 else 'were'} added since you last checked." if self.new
                 else "No new samples since you last checked.", "Show new samples" if self.new else "", self.show_new)):
            self.label(page, title, font=(FONT, 10, "bold")).pack(anchor="w", pady=(self.px(4), self.px(3)))
            frame = tk.Frame(page, bg=self.c["bg"], highlightthickness=1, highlightbackground=self.c["line"], padx=self.px(12), pady=self.px(6))
            frame.pack(fill="x")
            self.label(frame, problem or text, self.c["bad"] if problem else None).pack(side="left", pady=self.px(4))
            if button and not problem:
                self.button(frame, button, command, side="right", padx=0)
        rows = found["rows"]
        row = tk.Frame(page, bg=self.c["bg"])
        row.pack(fill="x", pady=(self.px(10), self.px(5)))
        self.label(row, "3. Samples you downloaded", font=(FONT, 10, "bold")).pack(side="left")
        self.update_rows = [r[1] for r in rows if r[2] == UPDATE]
        if self.update_rows:
            self.button(row, f"Update {plural(len(self.update_rows), 'sample')}", self.update_samples, side="right", padx=0)
        text = found.get("rows_problem") or ("" if rows else "They could not be checked without the museum's list." if "samples" not in found else "None in this folder yet.")
        self.label(page, f"In {self.updates_folder}", self.c["soft"]).pack(anchor="w", pady=(0, self.px(4)))
        if text:
            self.label(page, text, self.c["bad"] if found.get("rows_problem") else None).pack(anchor="w")
            return
        table = self.make_table(page, (("Sample", 140), ("Folder in the museum", 180), ("Size", 345), ("Status", 250)))
        for folder, sample, state, status in rows:
            table.insert("", "end", text=name_of(sample) if sample else folder.split("/")[-1], tags=({CURRENT: "good", UPDATE: "bad", BROKEN: "bad"}.get(state, ""),),
                         values=(folder, exact_size(total([sample])) if sample else "", ("✓  " if state == CURRENT else "") + status))

    def show_new(self):
        self.only_new = True
        self.find.set("")
        self.system.set(ALL)
        self.source.set(ALL)
        self.show("choose")

    def update_samples(self):
        self.start(list(self.update_rows), folder=self.updates_folder)


# The museum's logo, kept here so that the app is one file
LOGO = (
    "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"
)
ICON = (
    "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"
)


def main():
    if tk is None:
        print("This app needs tkinter. Install Python from python.org, which includes it.")
        return 1
    if os.name == "nt":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)  # sharp text on large screens
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("DFIRArtifactMuseum.App")  # its own icon in the taskbar
        except (OSError, AttributeError):
            pass
    root = tk.Tk()
    App(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
