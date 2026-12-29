"""Build a list of the samples from the folder names.

catalog.csv can be searched on GitHub or opened in a spreadsheet. catalog.md has the same
folders, with links that can be clicked on GitHub.

Usage, from the root of the repository:
  python Tools/catalog.py check    check Tools/sources.json
  python Tools/catalog.py build    check it, then write catalog.csv and catalog.md

Contributors do not need to do anything. The catalog is read from the folder names:

  Windows/Prefetch/Win11/RathbunVM
  OS      artifact version source

Tools/sources.json adds what a folder name cannot show, such as a link to the source.
"sources" describes a source once, by the name of its folder. "folders" corrects the
details for one folder and everything below it. Anything that is not known is "unknown".

"check" exits with 1 if Tools/sources.json has a mistake. A catalog that is out of date is
only shown as a note. Only the Python standard library is used.
"""
import csv
import io
import json
import os
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

from sha256_lists import LIST, artifact_folders

SOURCES = "Tools/sources.json"
CATALOG = "catalog.csv"
PAGE = "catalog.md"
MUSEUM = "https://github.com/AndrewRathbun/DFIRArtifactMuseum/tree/main/"
DETAILS = ["artifact", "os_version", "source", "source_url", "collected", "collected_with", "permission"]
COLUMNS = ["folder", "os", "artifact", "title", *DETAILS[1:], "files", "bytes", "link"]
NOT_SAMPLES = {"readme.md", LIST.lower()}
DATE = re.compile(r"(\d{4})(?:-(\d\d)(?:-(\d\d))?)?")
SERVERS = {"2k3": "2003", "2k8": "2008"}


def os_version(name):
    """Turn a folder name such as Win11, Ubuntu21.10 or "iOS 14.3 - Hickman" into a version, or None."""
    name = name.split(" - ")[0].strip()
    match = re.fullmatch(r"(?i)(?:win|windows|server) ?(20\d\d|2k\d)(r2)?", name)
    if match:
        return f"Windows Server {SERVERS.get(match[1].lower(), match[1])}{' R2' if match[2] else ''}"
    match = re.fullmatch(r"(?i)win(?:dows)? ?(xp|vista|7|8|8\.\d|8\d|10|11)(sp\d)?(noupdate|update)?", name)
    if match:
        number = match[1].lower()
        number = {"xp": "XP", "vista": "Vista"}.get(number, number)
        if len(number) == 2 and number[0] == "8":
            number = f"8.{number[1]}"
        extra = {"noupdate": " (no update)", "update": " (update)"}.get((match[3] or "").lower(), "")
        return f"Windows {number}{' ' + match[2].upper() if match[2] else ''}{extra}"
    match = re.fullmatch(r"(?i)(android|ios|ipados|macos|chromeos|ubuntu|debian|fedora|kali|centos) ?(\d[\d.]*)", name)
    if match:
        names = {"android": "Android", "ios": "iOS", "ipados": "iPadOS", "macos": "macOS", "chromeos": "Chrome OS",
                 "centos": "CentOS"}
        return f"{names.get(match[1].lower(), match[1].capitalize())} {match[2]}"
    return None


def valid_date(text):
    """True for a real date written as YYYY, YYYY-MM or YYYY-MM-DD."""
    match = DATE.fullmatch(text)
    if not match:
        return False
    try:
        date(int(match[1]), int(match[2] or 1), int(match[3] or 1))
    except ValueError:
        return False
    return True


def read_sources(root):
    """Return the two sections of sources.json and a list of mistakes."""
    try:
        data = json.loads((root / SOURCES).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return {}, {}, [f"cannot be read: {error}"]
    if not isinstance(data, dict) or set(data) != {"sources", "folders"} or \
            not all(isinstance(v, dict) for v in data.values()):
        return {}, {}, ['must have two sections, "sources" and "folders"']
    mistakes = []
    for section, entries in data.items():
        allowed = [*DETAILS, "same_as"] if section == "folders" else DETAILS[1:]
        for name, details in entries.items():
            if not isinstance(details, dict):
                mistakes.append(f"{name}: must be a list of details in curly brackets")
                continue
            for field, value in details.items():
                if field not in allowed:
                    mistakes.append(f'{name}: "{field}" is not a known detail')
                elif not isinstance(value, str) or not value or value != " ".join(value.split()):
                    mistakes.append(f'{name}: "{field}" must be text on one line')
                elif field == "collected" and value != "unknown" and not valid_date(value):
                    mistakes.append(f'{name}: "collected" must be YYYY, YYYY-MM, YYYY-MM-DD or "unknown"')
                elif field == "source_url" and value != "unknown" and not re.fullmatch(r"https?://\S+", value):
                    mistakes.append(f'{name}: "source_url" must be a web address or "unknown"')
                elif field == "same_as" and value not in data["sources"]:
                    mistakes.append(f'{name}: "{value}" is not in "sources"')
    return data["sources"], data["folders"], mistakes


def set_source(found, details):
    """Use a new source. Details of the previous source are dropped, so they cannot be mixed up."""
    for detail in ("source", "source_url", "collected", "collected_with", "permission"):
        found.pop(detail, None)
    found.update(details)


def describe(parts, sources, folders):
    """Read the details of one sample from the names of the folders it is in.

    Returns the folder that the details belong to, the details, and the names that were used
    from sources.json."""
    found = {"artifact": parts[1]}
    depth, used = 2, set()
    fixed_artifact = False
    has_version = any(os_version(p) for p in parts[2:])
    for i in range(1, len(parts)):
        name, path = parts[i], "/".join(parts[:i + 1])
        version = os_version(name) if i > 1 else None
        named = name in sources and i > 1
        if named:
            set_source(found, {"source": name, **sources[name]})
            used.add(name)
        if version and "os_version" not in found:
            found["os_version"] = version
            if " - " in name and "source" not in found:
                found["source"] = name.split(" - ", 1)[1].strip()
        elif i > 1 and not named and path not in folders:
            if "os_version" not in found and not fixed_artifact and "source" not in found and has_version:
                found["artifact"] += "/" + name
            elif "source" not in found:
                found["source"] = name
            else:
                continue
        if path in folders:
            details = dict(folders[path])
            same = details.pop("same_as", None)
            if same:
                set_source(found, {"source": same, **sources[same]})
                used.add(same)
            if "source" in details:
                set_source(found, details)
            found.update(details)
            fixed_artifact = fixed_artifact or "artifact" in details
            used.add(path)
        depth = i + 1
    return "/".join(parts[:depth]), found, used


def title(folder):
    """The heading of the README in an artifact folder."""
    for path in sorted(folder.iterdir()):
        if path.name.lower() == "readme.md":
            for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
                if line.startswith("# "):
                    return " ".join(line[2:].split())
    return "unknown"


def scan(root):
    """Return the catalog rows and any mistakes in sources.json."""
    sources, folders, mistakes = read_sources(root)
    if mistakes:
        return [], mistakes
    rows, used = {}, set()
    for artifact in artifact_folders(root):
        heading = title(artifact)
        for path in artifact.rglob("*"):
            if not path.is_file() or path.name.lower() in NOT_SAMPLES:
                continue
            folder, found, names = describe(path.relative_to(root).parts[:-1], sources, folders)
            used |= names
            row = rows.setdefault(folder, {
                "folder": folder, "os": artifact.parent.name, "title": heading,
                **{d: found.get(d, "unknown") for d in DETAILS}, "files": 0, "bytes": 0,
                "link": MUSEUM + quote(folder)})
            row["files"] += 1
            row["bytes"] += path.stat().st_size
    mistakes += [f"{name}: no samples use this entry" for name in [*sources, *folders] if name not in used]
    return [rows[k] for k in sorted(rows, key=lambda k: (k.lower(), k))], mistakes


def catalog_bytes(rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return text.getvalue().encode("utf-8")


def size(number):
    for unit in ("bytes", "KB", "MB"):
        if number < 1000:
            break
        number /= 1000
    else:
        unit = "GB"
    return f"{number:.0f} {unit}" if unit == "bytes" or number >= 10 else f"{number:.1f} {unit}"


def cell(text):
    """Text for a Markdown table, shown exactly as it is written."""
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", text)


def page_bytes(rows):
    systems = list(dict.fromkeys(row["os"] for row in rows))
    lines = [
        "# Catalog", "",
        "Every sample folder in the museum. Select a folder to open it on GitHub. "
        "[How to download samples](README.md#downloading-samples)", "",
        "This page is built by `Tools/catalog.py`, so please do not edit it. To search or sort the list, "
        "use [catalog.csv](catalog.csv), which also has the collection details and permission.", "",
        *[f"* [{name}](#{name.lower()})" for name in systems]]
    for name in systems:
        lines += ["", f"## {name}", "", "| Folder | Artifact | OS version | Source | Files | Size |",
                  "|---|---|---|---|---|---|"]
        for row in rows:
            if row["os"] == name:
                source = cell(row["source"])
                if row["source_url"] != "unknown":
                    source = f"[{source}](<{row['source_url']}>)"
                folder = f"[`{row['folder'].split('/', 1)[1]}`]({quote(row['folder'])})"
                lines.append(f"| {folder} | {cell(row['artifact'])} | {cell(row['os_version'])} | {source} "
                             f"| {row['files']} | {size(row['bytes'])} |")
    return ("\n".join(lines) + "\n").encode("utf-8")


def show(kind, text):
    text = text.encode("ascii", "backslashreplace").decode()
    if kind == "NOTE" and os.environ.get("GITHUB_ACTIONS") == "true":
        print("::warning::" + text)
    else:
        print(f"{kind}  {text}")


def main(args, root=Path(".")):
    if args not in (["check"], ["build"]):
        print(__doc__)
        return 2
    rows, mistakes = scan(root)
    for mistake in mistakes:
        show("PROBLEM", f"{SOURCES}: {mistake}")
    if mistakes:
        print(f"{len(mistakes)} problems, the catalog was not checked or written")
        return 1
    for name, content in ((CATALOG, catalog_bytes(rows)), (PAGE, page_bytes(rows))):
        path = root / name
        if args == ["build"]:
            path.write_bytes(content)
            print(f"{name} written")
        elif not path.is_file() or path.read_bytes().replace(b"\r\n", b"\n") != content:
            show("NOTE", f"{name} is out of date. A maintainer can run: python Tools/catalog.py build")
    print(f"{len(rows)} folders, {sum(r['files'] for r in rows)} samples, 0 problems")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
