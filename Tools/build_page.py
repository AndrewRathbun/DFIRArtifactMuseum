"""Build the web page that searches the samples.

Usage, from the root of the repository:
  python Tools/build_page.py FOLDER               write index.html and samples.json to FOLDER
  python Tools/build_page.py FOLDER --one-file    write one index.html that opens without a web server

The page is Tools/page/index.html. The details come from the same place as catalog.csv, and
the hashes come from the SHA256SUMS.txt lists. The page links to the samples on GitHub and
holds no copies of them.

Exits with 1, and writes nothing, if a sample has no hash or a listed file does not exist.
Only the Python standard library is used.
"""
import json
import sys
from pathlib import Path

import catalog
from sha256_lists import LIST, artifact_files, artifact_folders, read_list

PAGE = Path(__file__).parent / "page" / "index.html"
PLACE = '<script type="application/json" id="data"></script>'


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


def main(args, root=Path(".")):
    if len(args) not in (1, 2) or args[0].startswith("-") or args[1:] not in ([], ["--one-file"]):
        print(__doc__)
        return 2
    rows, problems = collect(root)
    for problem in problems:
        catalog.show("PROBLEM", problem)
    if problems or not rows:
        print(f"{len(problems)} problems, the page was not written")
        return 1
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":"))
    page = PAGE.read_text(encoding="utf-8")
    out = Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    if len(args) == 2:
        page = page.replace(PLACE, PLACE.replace("></", ">" + data.replace("<", "\\u003c") + "</"))
    else:
        (out / "samples.json").write_bytes(data.encode("utf-8"))
    (out / "index.html").write_bytes(page.encode("utf-8"))
    print(f"{len(rows)} folders, {sum(r['files'] for r in rows)} samples written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
