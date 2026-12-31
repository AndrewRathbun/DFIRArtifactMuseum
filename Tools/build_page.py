"""Build the web page that searches the samples.

Usage, from the root of the repository:
  python Tools/build_page.py FOLDER               write the page and its lists to FOLDER
  python Tools/build_page.py FOLDER --one-file    write one index.html that opens without a web server

The page is Tools/page/index.html. The details come from the same place as catalog.csv, and
the hashes come from the SHA256SUMS.txt lists. The page links to the samples on GitHub and
holds no copies of them.

samples.json is explained in Tools/samples-json.md. Other tools use it, so change VERSION and the
guide if a field is removed, renamed, or changes its type or meaning.

inside.json has the names of the files inside .zip, .7z and .rar samples. .7z and .rar files
are only listed if 7-Zip is installed. An archive that cannot be listed is shown as NOT LISTED,
but the page is still written.

wanted.json is a copy of Tools/wanted.json, the samples that people are asked for.

The tools shown for a sample come from Tools/parsers.json. A folder's tools are also used for the
folders inside it, unless one of those has its own. Folders under "none" have no tools.

The dates when samples were added come from the history in Git. They are left out, and the page has
no list of new samples, if this is not a clone with the full history. The files themselves are not needed:
  git clone --filter=blob:none https://github.com/AndrewRathbun/DFIRArtifactMuseum.git

Exits with 1, and writes nothing, if a sample has no hash, a listed file does not exist, or
Tools/wanted.json or Tools/parsers.json has a mistake.
Only the Python standard library is used.
"""
import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import catalog
import check_samples
from sha256_lists import LIST, artifact_files, artifact_folders, read_list

PAGE = Path(__file__).parent / "page" / "index.html"
PLACES = {name: f'<script type="application/json" id="{name}"></script>' for name in ("data", "packed", "asked")}
VERSION = 1  # of samples.json
WANTED = "Tools/wanted.json"
PARSERS = "Tools/parsers.json"
RUNS = ("command line", "desktop app", "web interface")
STATUSES = ("alpha", "archived")


def readme(root, folder):
    """The nearest README at or above a folder."""
    for parent in [folder, *folder.parents]:
        for path in sorted(parent.iterdir()):
            if path.is_file() and path.name.lower() == "readme.md":
                return path.relative_to(root).as_posix()
        if parent == root:
            break
    return None


def collect(root):
    """Return the catalog rows, each with its files, and a list of problems."""
    rows, problems = catalog.scan(root)
    problems = [f"{catalog.SOURCES}: {p}" for p in problems]
    if problems:
        return [], problems
    for row in rows:
        row["readme"] = readme(root, root / row["folder"])
        row["contents"] = []
    by_folder = {row["folder"]: row for row in rows}
    for artifact in artifact_folders(root):
        top = artifact.relative_to(root).as_posix()
        names = artifact_files(artifact)
        if not (artifact / LIST).is_file():
            problems += [f"{top}: no {LIST}"] if names else []
            continue
        hashes, mistakes = read_list(artifact / LIST)
        problems += [f"{top}/{LIST}: {m}" for m in mistakes]
        problems += [f"{top}/{n}: listed, but the file does not exist" for n in sorted(set(hashes) - set(names))]
        for name in names:
            if name not in hashes:
                problems.append(f"{top}/{name}: no hash in {LIST}")
                continue
            path = f"{top}/{name}"
            folder = path.rpartition("/")[0]
            while folder not in by_folder:
                folder = folder.rpartition("/")[0]
            by_folder[folder]["contents"].append(
                [path[len(folder) + 1:], (root / path).stat().st_size, hashes[name]])
    for row in rows:
        if len(row["contents"]) != row["files"] and not problems:
            problems.append(f"{row['folder']}: {row['files']} files in the catalog, {len(row['contents'])} found")
    return rows, problems


def names_inside(path):
    """The names of the files inside an archive, or None if it cannot be listed."""
    with path.open("rb") as file:
        start = file.read(8)
    if start.startswith(b"PK"):
        try:
            with zipfile.ZipFile(path) as archive:
                return [i.filename for i in archive.infolist() if not i.is_dir()]
        except (zipfile.BadZipFile, ValueError, OSError):
            return None
    if not start.startswith(tuple(check_samples.ARCHIVES)) or not check_samples.find_7zip():
        return None
    try:
        code, text = check_samples.run_7zip("l", "-slt", "-ba", "--", str(path))
    except subprocess.TimeoutExpired:
        return None
    return [i["Path"].replace("\\", "/") for i in check_samples.listed(text)] if code <= 1 else None


def collect_inside(root, rows):
    """Return {path of an archive: names of the files inside}, and the archives that could not be listed."""
    inside, missed = {}, []
    for row in rows:
        for name, *_ in row["contents"]:
            path = f"{row['folder']}/{name}"
            if path.lower().endswith((".zip", ".7z", ".rar")):
                names = names_inside(root / path)
                if names is None:
                    missed.append(path)
                else:
                    inside[path] = names
    return inside, missed


def git(root, *args):
    """What Git prints, or None if it fails or is not installed."""
    try:
        done = subprocess.run(["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except OSError:
        return None
    return done.stdout.decode("utf-8", "surrogateescape") if done.returncode == 0 else None


def dates_added(root):
    """Return {path: the date, in UTC, when it was added to this branch}, or {} without the full history.

    A file that was moved keeps its date, and so does a file that was changed.
    """
    # The second line is the folder inside the repository, which is empty at the top
    if git(root, "rev-parse", "--is-shallow-repository", "--show-prefix") != "false\n\n":
        return {}
    # Only the main line is read, so that the date is when a pull request was merged, not when it was written
    log = git(root, "log", "--first-parent", "-m", "--reverse", "--no-renames", "--no-abbrev", "--raw", "-z",
              "--format=commit %ct")
    dates, day, added, removed = {}, None, [], {}

    def finish():
        for path, blob in added:
            moved = removed.get(blob)
            dates[path] = moved.pop(0) if moved else day

    parts = iter((log or "").split("\0"))
    for part in parts:
        part = part.strip("\n")
        if part.startswith("commit "):
            finish()
            day = datetime.fromtimestamp(int(part[7:]), timezone.utc).date().isoformat()
            added, removed = [], {}
        elif part.startswith(":"):
            _, _, old, new, change = part.split()
            path = next(parts)
            if change == "A":
                added.append((path, new))
            elif change == "D" and path in dates:
                removed.setdefault(old, []).append(dates.pop(path))
    finish()
    return dates


def add_dates(root, rows):
    """Give each row its dates, newest first: [[date, number of files added], ...]. Returns how many files have one."""
    dates = dates_added(root)
    for row in rows:
        found = (dates.get(f"{row['folder']}/{name}") for name, *_ in row["contents"])
        row["added"] = [list(x) for x in sorted(Counter(d for d in found if d).items(), reverse=True)]
    return sum(n for row in rows for _, n in row["added"])


def read_wanted(root):
    """Return the samples that people are asked for, and a list of mistakes. The file is optional."""
    path = root / WANTED
    if not path.is_file():
        return [], []
    try:
        wanted = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:
        return [], [f"{WANTED}: {error}"]
    if not isinstance(wanted, list):
        return [], [f"{WANTED}: must be a list"]
    problems = []
    for number, entry in enumerate(wanted, 1):
        good = isinstance(entry, dict) and set(entry) == {"artifact", "versions", "details", "issue"}
        if good:
            versions = entry["versions"]
            texts = [entry["artifact"], entry["details"], *(versions if isinstance(versions, list) else [None])]
            good = (len(texts) > 2 and all(isinstance(x, str) and x.strip() for x in texts)
                    and type(entry["issue"]) is int and entry["issue"] > 0)
        if not good:
            problems.append(f"{WANTED}: entry {number} needs artifact, versions (a list), details and issue (a number)")
    return wanted, problems


def add_tools(root, rows):
    """Give each row the tools for its files: [{name, url, runs, status, note}, ...]. Returns a list of mistakes.

    The file is optional, and so are status and note.
    """
    for row in rows:
        row["tools"] = []
    path = root / PARSERS
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        tools, folders, none = data["tools"], data["folders"], data["none"]
        entries = {folder: [x if isinstance(x, dict) else {"tool": x} for x in names]
                   for folder, names in folders.items()}
        used = {x["tool"] for names in entries.values() for x in names}
        problems = []
        for name, tool in tools.items():
            if not (set(tool) - {"status"} == {"url", "runs"} and re.fullmatch(r"https://\S+", tool["url"])
                    and tool["runs"] and set(tool["runs"]) <= set(RUNS) and tool.get("status", "alpha") in STATUSES):
                problems.append(f"{name} needs a url (https), runs ({' or '.join(RUNS)}) "
                                f"and, if it has one, a status ({' or '.join(STATUSES)})")
        problems += [f"{name} is not used by any folder" for name in tools if name not in used]
        for folder, names in entries.items():
            if not names or any(set(x) - {"note"} != {"tool"} or not isinstance(x.get("note", ""), str) for x in names):
                problems.append(f"{folder} needs a list of tools, each a name or a tool and a note")
            problems += [f"{folder}: {x['tool']} is not under tools" for x in names if x["tool"] not in tools]
        here = [row["folder"] for row in rows]
        problems += [f"{folder} has no samples" for folder in entries
                     if not any(f"{x}/".startswith(f"{folder}/") for x in here)]
        problems += [f"{folder} has no samples" for folder in none if folder not in here]
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        return [f"{PARSERS}: {type(error).__name__}: {error}"]
    if problems:
        return [f"{PARSERS}: {p}" for p in problems]
    for row in rows:
        folder = "" if row["folder"] in none else row["folder"]
        while folder and folder not in entries:
            folder = folder.rpartition("/")[0]
        for entry in entries.get(folder, []):
            note = {"note": entry["note"]} if "note" in entry else {}
            row["tools"].append({"name": entry["tool"], **tools[entry["tool"]], **note})
    return []


def main(args, root=Path(".")):
    if len(args) not in (1, 2) or args[0].startswith("-") or args[1:] not in ([], ["--one-file"]):
        print(__doc__)
        return 2
    rows, problems = collect(root)
    wanted, mistakes = read_wanted(root)
    problems += mistakes
    if rows and not problems:
        problems += add_tools(root, rows)
    for problem in problems:
        catalog.show("PROBLEM", problem)
    if problems or not rows:
        print(f"{len(problems)} problems, the page was not written")
        return 1
    dated = add_dates(root, rows)
    inside, missed = collect_inside(root, rows)
    for path in missed:
        catalog.show("NOT LISTED", path)
    lists = ({"version": VERSION, "samples": rows}, inside, wanted)
    texts = [json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in lists]
    page = PAGE.read_text(encoding="utf-8")
    out = Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    if len(args) == 2:
        for place, text in zip(PLACES.values(), texts):
            page = page.replace(place, place.replace("></", ">" + text.replace("<", "\\u003c") + "</"))
    else:
        for name, text in zip(("samples.json", "inside.json", "wanted.json"), texts):
            (out / name).write_bytes(text.encode("utf-8"))
    (out / "index.html").write_bytes(page.encode("utf-8"))
    print(f"{len(rows)} folders, {sum(r['files'] for r in rows)} samples written to {out}, "
          f"{len(inside)} archives listed, {len(missed)} not listed, "
          f"{dated} samples with a date, {sum(bool(r['tools']) for r in rows)} folders with tools")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
