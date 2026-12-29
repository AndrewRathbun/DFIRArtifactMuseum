"""Look for access tokens, personal data and damaged files in samples.

Usage, from the root of the repository:
  python Tools/check_samples.py PATH...          check files or folders, for example Windows/LNK/Win11
  python Tools/check_samples.py --changed BASE   check the samples added or changed since a Git commit

Run it on your own computer before you open a pull request. Pull requests are
public, so by the time GitHub runs this check, the samples can already be seen.

FAIL         an access token or private key, a file that has only zeros, or a
             database that is damaged
WARNING      something a person needs to look at, such as phone numbers, a
             database without its -wal file, or a file that is not what its
             name says
NOT CHECKED  the script could not look inside, for example an archive with a
             password

The script reports the type of data and how many times it was found, never the
data itself. It cannot tell whether data is real or made up, and it does not
find everything, so read your samples too. The samples are not changed.
Exits with 1 if there is a FAIL. Only the Python standard library is used.
.7z and .rar files are checked if 7-Zip is installed.
"""
import base64
import bz2
import gzip
import io
import json
import lzma
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import zipfile
import zlib
from collections import namedtuple
from pathlib import Path

FAIL, WARNING, SKIPPED = "FAIL", "WARNING", "NOT CHECKED"
# "kind" groups similar findings, for example two files with different numbers of phone numbers
Finding = namedtuple("Finding", "level name text kind", defaults=("",))

NOT_SAMPLES = {"Tools"}
LIST = "SHA256SUMS.txt"
SIDECARS = ("-wal", "-shm", "-journal")
MAX_UNPACKED = 300 * 1024 * 1024  # for each file inside an archive
MAX_ARCHIVE = 2 * 1024 * 1024 * 1024  # for everything inside an archive
# Files that Windows normally fills with zeros: reserved and temporary database logs, registry transactions, and $T
NORMAL_ZEROS = re.compile(r"(?:\.jrs|\.regtrans-ms|tmp\.log|[/ ]\$T)$", re.I)
SQLITE = b"SQLite format 3\0"
COMPRESSED = {b"\x1f\x8b": (".gz", gzip.open), b"BZh": (".bz2", bz2.open), b"\xfd7zXZ\0": (".xz", lzma.open)}
ARCHIVES = {b"7z\xbc\xaf\x27\x1c": ".7z", b"Rar!\x1a\x07": ".rar"}
ZIP_METHODS = {zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED, zipfile.ZIP_BZIP2, zipfile.ZIP_LZMA}

# How a file must start, for file names that can only mean one thing: (name, type, place, any of these bytes)
ESE = "ESE database", 4, (b"\xef\xcd\xab\x89",)
SIGNATURES = [(re.compile(name, re.I), kind, place, starts) for name, (kind, place, starts) in {
    r".*\.evtx": ("Windows event log", 0, (b"ElfFile\0",)),
    r".*\.evt": ("Windows event log", 4, (b"LfLe",)),
    r".*\.lnk": ("shortcut", 0, (b"L\0\0\0\x01\x14\x02\0",)),
    r".*\.automaticDestinations-ms": ("jump list", 0, (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1",)),
    r"(NTUSER|UsrClass)\.DAT|SAM|SECURITY|SOFTWARE|SYSTEM|Amcache\.hve": ("registry hive", 0, (b"regf",)),
    r"\$MFT": ("master file table", 0, (b"FILE",)),
    r"SRUDB\.dat|ntds\.dit|WebCacheV01\.dat|Windows\.edb": ESE,
    r".*\.sqlite": ("SQLite database", 0, (SQLITE,)),
    r".*\.zip": (".zip file", 0, (b"PK\x03\x04", b"PK\x05\x06")),
    r".*\.7z": (".7z file", 0, (b"7z\xbc\xaf\x27\x1c",)),
    r".*\.gz": (".gz file", 0, (b"\x1f\x8b",)),
}.items()]
PREFETCH = re.compile(r".*\.pf", re.I)
# Windows keeps details of a deleted file under the same extension, for example $IABC123.zip
RECYCLED = re.compile(r"\$I[A-Z0-9]{6}(\..*)?")

TOKENS = {
    "Slack token": rb"xox[abcdeoprs]-[A-Za-z0-9-]{10,}|xapp-\d-[A-Za-z0-9-]{10,}",
    "GitHub token": rb"\bgh[opsur]_[A-Za-z0-9]{36,}|\bgithub_pat_[A-Za-z0-9_]{40,}",
    "Google sign-in token": rb"\bya29\.[A-Za-z0-9_-]{20,}|\b1//0[A-Za-z0-9_-]{30,}",
    "Google account token": rb"\baas_et/[A-Za-z0-9_=-]{20,}|\boauth2rt_1/[A-Za-z0-9_=-]{20,}",
    "Amazon access key": rb"\b(?:AKIA|ASIA)[A-Z2-7]{16}\b",
    "Stripe key": rb"\b[rs]k_live_[A-Za-z0-9]{20,}",
    "private key": rb"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY(?: BLOCK)?-----\s+(?:[A-Za-z-]+: [^\r\n]*\s+)*[A-Za-z0-9+/=]{40,}",
    "Authorization header": rb"(?i:\bauthorization)\W{0,4}(?i:bearer|basic)\s+[A-Za-z0-9._~+/=-]{16,}",
}
# A pattern is only tried on a file that has one of its markers, which saves a lot of time
MARKERS = {
    "Slack token": (b"xox", b"xapp-"),
    "GitHub token": (b"gho_", b"ghp_", b"ghs_", b"ghu_", b"ghr_", b"github_pat_"),
    "Google sign-in token": (b"ya29.", b"1//0"),
    "Google account token": (b"aas_et/", b"oauth2rt_1/"),
    "Amazon access key": (b"AKIA", b"ASIA"),
    "Stripe key": (b"k_live_",),
    "private key": (b"PRIVATE KEY",),
    "email address": (b"@",),
    "phone number": (b"+",),
    "Authorization header": (b"uthorization", b"UTHORIZATION"),
    "Wi-Fi password": (b"PreSharedKey", b"assphrase", b"keyMaterial", b"psk="),
}
JWT = re.compile(rb"\beyJ[A-Za-z0-9_-]{8,}\.(eyJ[A-Za-z0-9_-]{8,})\.[A-Za-z0-9_-]{16,}")
PERSONAL = {
    "email address": rb"\b[A-Za-z0-9][A-Za-z0-9._%+-]{1,63}@(?:[A-Za-z0-9-]{1,63}\.)+(?:com|net|org|edu|gov|io|me|co|uk|de|fr|ca|au|us)\b",
    "phone number": rb"\+(?<![\w+.]\+)[1-9]\d{9,14}(?![\w.])",
    "Wi-Fi password": rb"name=\"(?:PreSharedKey|(?:Wpa2)?Passphrase)\">[^<\s]|<keyMaterial>[^<\s]|(?m:^\s*(?:psk|wpa_passphrase)=[^\r\n]{8,})",
}
# Columns that hold personal data whenever they are filled in
COLUMNS = {
    "transcription": "voicemail or audio transcript",
    "transcript": "voicemail or audio transcript",
    "imsi": "SIM card identifier",
    "icc_id": "SIM card identifier",
    "iccid": "SIM card identifier",
    "password": "password",
    "password_value": "password",
}
WIDE = re.compile(rb"(?:[\x20-\x7e]\0){12,}")
# SQLite says this when a database needs something from the app that made it
NEEDS_APP = re.compile(r"no such (?:module|function|tokenizer)|unknown (?:function|tokenizer)|malformed database schema.*(?:function|module)", re.I)
NO_COLLATION = re.compile(r"no such collation sequence: (.+)")


def readable(data):
    """The data, then any UTF-16 text in it as plain text."""
    return data, b"\n".join(m[0][::2] for m in WIDE.finditer(data))


def still_valid(payload, now):
    """False if a signed token has expired or cannot be read."""
    try:
        fields = json.loads(base64.urlsafe_b64decode(payload + b"=" * (-len(payload) % 4)))
        return isinstance(fields, dict) and float(fields.get("exp", now + 1)) > now
    except (ValueError, TypeError, OverflowError):
        return False


def plural(count, kind):
    return f"{count} {kind}" if count == 1 else f"{count} {kind}es" if kind.endswith("s") else f"{count} {kind}s"


def check_text(name, data):
    texts = readable(data)

    def count(kind, pattern):
        markers = MARKERS.get(kind, (b"",))
        return len({m[0] for text in texts if any(marker in text for marker in markers) for m in re.finditer(pattern, text)})

    for kind, pattern in TOKENS.items():
        if found := count(kind, pattern):
            yield Finding(FAIL, name, f"has {plural(found, kind)}")
    now = time.time()
    signed = {m[0] for text in texts if b"eyJ" in text for m in JWT.finditer(text) if still_valid(m[1], now)}
    if signed:
        yield Finding(WARNING, name, f"has {plural(len(signed), 'signed token')} (JWT) with no expiry date or one in the future", "signed token")
    for kind, pattern in PERSONAL.items():
        if found := count(kind, pattern):
            yield Finding(WARNING, name, f"has {plural(found, kind)}", kind)


def ask(connection, sql):
    """Run a query, adding any sort rules that the app would have supplied."""
    for _ in range(20):
        try:
            return connection.execute(sql).fetchall()
        except sqlite3.OperationalError as error:
            missing = NO_COLLATION.search(str(error))
            if not missing:
                raise
            connection.create_collation(missing[1], lambda a, b: (a > b) - (a < b))
    raise sqlite3.OperationalError("too many sort rules are missing")


def quoted(name):
    return '"' + name.replace('"', '""') + '"'


def check_database(name, data, beside):
    """Check a copy of a SQLite database, so that the sample is not changed."""
    wal = beside("-wal")
    uses_wal = data[18:20] == b"\x02\x02"
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "copy.db"
        copy.write_bytes(data)
        # A -journal file can hold what SQLite needs to undo a change that was not finished
        for end, content in (("-wal", wal), ("-journal", beside("-journal"))):
            if content:
                copy.with_name(copy.name + end).write_bytes(content)
        connection = sqlite3.connect(str(copy))
        connection.text_factory = lambda b: b.decode("utf-8", "replace")
        try:
            tables = [row[0] for row in ask(connection, "SELECT name FROM sqlite_master WHERE type = 'table'")]
            result = ask(connection, "PRAGMA quick_check(1)")[0][0]
            if result != "ok" and not NEEDS_APP.search(result):
                yield Finding(FAIL, name, "is a damaged SQLite database")
            found = {}
            for table in tables:
                try:
                    columns = [row[1] for row in ask(connection, f"PRAGMA table_info({quoted(table)})")]
                    for column in columns:
                        kind = COLUMNS.get(column.lower())
                        if kind:
                            sql = f"SELECT COUNT(*) FROM {quoted(table)} WHERE LENGTH({quoted(column)}) > 0"
                            found[kind] = found.get(kind, 0) + ask(connection, sql)[0][0]
                except sqlite3.OperationalError:
                    yield Finding(SKIPPED, name, "has a table that only its own app can read")
            for kind, count in found.items():
                if count:
                    yield Finding(WARNING, name, f"has {plural(count, kind)}", kind)
            if uses_wal and wal is None:
                extra = "" if tables else ", and it has no tables without it"
                yield Finding(WARNING, name, f"uses a -wal file, but there is none beside it{extra}")
        except sqlite3.DatabaseError as error:
            if NEEDS_APP.search(str(error)):
                yield Finding(SKIPPED, name, "needs its own app to be fully checked")
            else:
                yield Finding(FAIL, name, "is a damaged SQLite database")
        finally:
            connection.close()


def unpack(stream):
    data = stream.read(MAX_UNPACKED + 1)
    return data if len(data) <= MAX_UNPACKED else None


def grouped(name, findings, limit=3):
    """Every FAIL, but only the first few warnings of each kind, so that a large archive stays readable."""
    seen = {}
    for finding in findings:
        key = finding.level, finding.kind or finding.text
        seen[key] = seen.get(key, 0) + 1
        if finding.level == FAIL or seen[key] <= limit:
            yield finding
    for (level, kind), count in seen.items():
        if level != FAIL and count > limit:
            yield Finding(level, name, f"has {plural(count - limit, 'more file')} inside with the same finding: {kind}")


def check_zip(name, data):
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, ValueError, OSError):
        yield Finding(FAIL, name, "is a damaged .zip file")
        return
    with archive:
        entries = {i.filename: i for i in archive.infolist() if not i.is_dir()}
        if sum(i.file_size for i in entries.values()) > MAX_ARCHIVE:
            yield Finding(SKIPPED, name, "is too large to look inside")
            return
        if find_7zip() and any(i.compress_type not in ZIP_METHODS for i in entries.values()):
            try:
                yield from check_with_7zip(name, data, ".zip")
            except subprocess.TimeoutExpired:
                yield Finding(SKIPPED, name, "took too long to unpack")
            return

        def read(entry):
            if entry not in entries:
                return None
            with archive.open(entries[entry]) as stream:
                return unpack(stream)

        for entry in entries:
            inside = f"{name} > {entry}"
            try:
                content = read(entry)
                if content is None:
                    yield Finding(SKIPPED, inside, "is too large to check")
                else:
                    yield from check_data(inside, content, lambda end, e=entry: read(e + end), nested=True)
            except (RuntimeError, NotImplementedError):
                yield Finding(SKIPPED, inside, "is encrypted, or packed in a way that Python cannot read")
            except (zipfile.BadZipFile, zlib.error, EOFError, OSError):
                yield Finding(FAIL, inside, "is damaged")


def find_7zip():
    # The full path goes first, because Windows would also run a 7z.exe from the current folder
    for program in (r"C:\Program Files\7-Zip\7z.exe", "7z", "7zz", "7za"):
        if found := shutil.which(program):
            return found
    return None


def run_7zip(*args):
    # The password is made up. It stops 7-Zip from waiting for someone to type one.
    done = subprocess.run([find_7zip(), args[0], "-y", "-pnone", "-sccUTF-8", *args[1:]], stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=900)
    return done.returncode, done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")


def listed(text):
    """The files in the output of "7z l -slt", as dictionaries."""
    items = [dict(re.findall(r"^([A-Z][A-Za-z ]*) = (.*)$", block, re.M)) for block in text.split("\n\n")]
    return [i for i in items if "Path" in i and i.get("Folder") != "+" and not i.get("Attributes", "").startswith("D")]


def unsafe(item):
    """True for a link, or a path that could be unpacked somewhere else."""
    path = item["Path"].replace("\\", "/")
    return bool(path.startswith("/") or ":" in path or ".." in path.split("/") or item.get("Symbolic Link")
                or item.get("Hard Link") or re.search(r"\bl[r-][w-][xsS-]", item.get("Attributes", "")))


def check_with_7zip(name, data, kind):
    if not find_7zip():
        yield Finding(SKIPPED, name, f"is a {kind} file, and 7-Zip is not installed")
        return
    with tempfile.TemporaryDirectory() as folder:
        packed, out = Path(folder) / "packed", Path(folder) / "out"
        packed.write_bytes(data)
        code, text = run_7zip("l", "-slt", "-ba", "--", str(packed))
        items = listed(text)
        sizes = [int(i["Size"]) if i.get("Size", "").isdigit() else MAX_ARCHIVE + 1 for i in items]
        problem = None
        if any(i.get("Encrypted") == "+" for i in items) or re.search("encrypted archive|wrong password", text, re.I):
            problem = SKIPPED, "needs a password"
        elif code > 1:
            problem = FAIL, f"is a damaged {kind} file"
        elif any(map(unsafe, items)):
            problem = SKIPPED, "has links or unsafe paths, so it was not unpacked"
        elif sizes and (sum(sizes) > MAX_ARCHIVE or min(sizes) > MAX_UNPACKED):
            problem = SKIPPED, "is too large to look inside"
        else:
            code, text = run_7zip("x", "-aou", f"-o{out}", "--", str(packed))
            if code > 1:
                unknown = re.search("unsupported method", text, re.I)
                problem = (SKIPPED, "is packed in a way that this 7-Zip cannot read") if unknown else (FAIL, f"is a damaged {kind} file")
        if problem:
            yield Finding(problem[0], name, problem[1])
            return
        files = sorted(p for p in out.rglob("*") if p.is_file() and not p.is_symlink())
        if len(files) < len(items):
            yield Finding(SKIPPED, name, f"has {plural(len(items) - len(files), 'file')} that could not be unpacked")
        for path in files:
            inside = f"{name} > {path.relative_to(out).as_posix()}"
            try:
                if path.stat().st_size > MAX_UNPACKED:
                    yield Finding(SKIPPED, inside, "is too large to check")
                else:
                    yield from check_data(inside, path.read_bytes(), reader(path), nested=True)
            except OSError:
                yield Finding(SKIPPED, inside, "could not be read after unpacking")


def reader(path):
    """A function that reads the file beside a database, such as its -wal file."""
    def beside(end):
        other = path.with_name(path.name + end)
        return other.read_bytes() if other.is_file() else None
    return beside


def check_signature(name, data):
    """Does the file start the way its name says it should?"""
    last = re.split(r"[/\\]", name)[-1].split(" > ")[-1]
    if RECYCLED.fullmatch(last):
        return
    if PREFETCH.fullmatch(last):
        if not data.startswith(b"MAM") and data[4:8] != b"SCCA":
            yield Finding(WARNING, name, "does not start like a prefetch file")
        return
    for pattern, kind, place, starts in SIGNATURES:
        if pattern.fullmatch(last) and not data.startswith(starts, place):
            yield Finding(WARNING, name, f"does not start like {'an' if kind == ESE[0] else 'a'} {kind}")


def check_data(name, data, beside, nested=False):
    if not data:
        if not nested and not name.endswith(SIDECARS):  # empty files are common inside archives
            yield Finding(WARNING, name, "is empty")
        return
    if not data.strip(b"\0"):
        if not name.endswith(SIDECARS) and not NORMAL_ZEROS.search(name):
            yield Finding(FAIL, name, "has only zeros")
        return
    yield from check_signature(name, data)
    kind = next((kind for start, kind in ARCHIVES.items() if data.startswith(start)), None)
    if nested and (kind or data.startswith(b"PK\x03\x04")):
        yield Finding(SKIPPED, name, f"is a {kind or '.zip'} file inside another archive")
        return
    if kind:
        try:
            yield from grouped(name, check_with_7zip(name, data, kind))
        except subprocess.TimeoutExpired:
            yield Finding(SKIPPED, name, "took too long to unpack")
        return
    if data.startswith((b"PK\x03\x04", b"PK\x05\x06")):
        yield from grouped(name, check_zip(name, data))
        return
    for start, (kind, opener) in COMPRESSED.items():
        if data.startswith(start):
            try:
                with opener(io.BytesIO(data)) as stream:
                    data = unpack(stream)
            except (OSError, EOFError, zlib.error, lzma.LZMAError):
                yield Finding(FAIL, name, f"is a damaged {kind} file")
                return
            if data is None:
                yield Finding(SKIPPED, name, "is too large to check")
                return
            break
    yield from check_text(name, data)
    if data.startswith(SQLITE):
        yield from check_database(name, data, beside)


def check_file(root, name):
    path = root / name
    try:
        yield from check_data(name, path.read_bytes(), reader(path))
        for end in SIDECARS:
            if name.endswith(end) and not (root / name[: -len(end)]).is_file():
                yield Finding(WARNING, name, "is here without its database")
    except OSError as error:
        yield Finding(FAIL, name, f"cannot be read: {error.strerror or 'unknown error'}")


def is_sample(name):
    parts = name.split("/")
    return (len(parts) > 1 and not parts[0].startswith(".") and parts[0] not in NOT_SAMPLES
            and parts[-1].lower() != "readme.md" and parts[-1] != LIST)


def names_in(root, paths):
    """The samples in some files and folders, and the paths that do not exist."""
    names, missing = set(), []
    for given in paths:
        path = Path(given) if Path(given).is_absolute() else root / given
        if path.is_dir():
            files = [p for p in path.rglob("*") if p.is_file()]
        elif path.is_file():
            files = [path]
        else:
            missing.append(given)
            continue
        for file in files:
            try:
                name = file.resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                names.add(file.resolve().as_posix())  # outside the museum, for example before copying it in
                continue
            if is_sample(name):
                names.add(name)
    return sorted(names), missing


def names_changed(root, base):
    """Samples added or changed since a commit, and databases whose -wal file was."""
    out = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", "-z", base, "--"], cwd=root, check=True, stdout=subprocess.PIPE,
    ).stdout.decode("utf-8", "surrogateescape")
    names = {name for name in out.split("\0") if name and is_sample(name)}
    names |= {name[: -len(end)] for name in names for end in SIDECARS if name.endswith(end)}
    return sorted(name for name in names if (root / name).is_file())


def plain(text):
    return text.encode("ascii", "backslashreplace").decode().replace("\n", "\\n").replace("\r", "\\r")


def show(finding):
    line = plain(f"{finding.name} {finding.text}")
    print(f"{finding.level:<12} {line}")
    if os.environ.get("GITHUB_ACTIONS") == "true" and finding.level != SKIPPED:
        # Also show it at the top of the pull request's checks
        print(f"::{'error' if finding.level == FAIL else 'warning'}::{line.replace('%', '%25')}")


def main(args, root=Path(".")):
    missing = []
    if len(args) == 2 and args[0] == "--changed" and not args[1].startswith("-"):
        try:
            names = names_changed(root, args[1])
        except (OSError, subprocess.CalledProcessError):
            print("Git could not list the changed files")
            return 2
    elif args and not args[0].startswith("-"):
        names, missing = names_in(root, args)
    else:
        print(__doc__)
        return 2
    findings = [Finding(FAIL, name, "does not exist") for name in missing]
    for name in names:
        findings += check_file(root, name)
    for finding in sorted(findings):
        show(finding)
    counts = {level: sum(f.level == level for f in findings) for level in (FAIL, WARNING, SKIPPED)}
    print(f"{len(names)} samples checked: {counts[FAIL]} failed, {counts[WARNING]} warnings, {counts[SKIPPED]} not checked")
    return 1 if counts[FAIL] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
