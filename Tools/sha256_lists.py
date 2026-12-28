"""Create or check the SHA256SUMS.txt file in each artifact folder.

Usage, from the root of the repository:
  python Tools/sha256_lists.py check            check every list and report any problem
  python Tools/sha256_lists.py create           create lists for artifact folders that have none
  python Tools/sha256_lists.py update FOLDER    rewrite one list, for example Windows/LNK

An artifact folder is a second-level folder such as Windows/LNK or iOS/Photos.
README.md files and the lists themselves are not hashed.
The hashes show that a file has not changed since its list was made. They do not
show that it matches what was originally collected.

"check" exits with 1 if a file is changed, missing, unreadable or not listed.
Only the Python standard library is used.
"""
import hashlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LIST = "SHA256SUMS.txt"
NOT_ARTIFACTS = {"Tools"}
LINE = re.compile(r"([0-9a-f]{64}) [ *](.+)")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            h.update(block)
    return h.hexdigest()


def try_sha256(path):
    try:
        return sha256(path), None
    except OSError as error:
        return None, error.strerror or str(error)


def artifact_folders(root):
    for top in sorted(root.iterdir()):
        if top.is_dir() and not top.name.startswith(".") and top.name not in NOT_ARTIFACTS:
            yield from sorted(p for p in top.iterdir() if p.is_dir())


def artifact_files(folder):
    """Relative paths, with forward slashes, of every file that needs a hash."""
    skip = {"readme.md", LIST.lower()}
    files = (p for p in folder.rglob("*") if p.is_file() and p.name.lower() not in skip)
    return sorted(p.relative_to(folder).as_posix() for p in files)


def hash_all(folder, names):
    with ThreadPoolExecutor(4) as pool:
        return dict(zip(names, pool.map(lambda n: try_sha256(folder / n), names)))


def write_list(folder):
    """Write the list, or write nothing and return the problems."""
    names = artifact_files(folder)
    results = hash_all(folder, names)
    problems = [f"UNREADABLE  {folder.as_posix()}/{n}: {e}" for n, (_, e) in results.items() if e]
    problems += [f"BAD NAME    {folder.as_posix()}/{n!r}" for n in names if "\n" in n or "\\" in n]
    if not problems and names:
        text = "".join(f"{results[n][0]} *{n}\n" for n in names)
        (folder / LIST).write_bytes(text.encode("utf-8"))
    return len(names), problems


def read_list(path):
    entries, problems = {}, []
    text = path.read_bytes().decode("utf-8", "replace")
    for number, line in enumerate(text.splitlines(), 1):
        match = LINE.fullmatch(line)
        if not match or match[2] in entries:
            problems.append(f"BAD LINE    {path.as_posix()}:{number}")
        else:
            entries[match[2]] = match[1]
    return entries, problems


def check_list(path):
    """Compare one list with the files in its folder, in both directions."""
    folder = path.parent
    entries, problems = read_list(path)
    present = set(artifact_files(folder))
    results = hash_all(folder, sorted(present & set(entries)))
    for name, (digest, error) in results.items():
        if error:
            problems.append(f"UNREADABLE  {folder.as_posix()}/{name}: {error}")
        elif digest != entries[name]:
            problems.append(f"CHANGED     {folder.as_posix()}/{name}")
    problems += [f"MISSING     {folder.as_posix()}/{n}" for n in sorted(set(entries) - present)]
    problems += [f"NOT LISTED  {folder.as_posix()}/{n}" for n in sorted(present - set(entries))]
    return len(entries), problems


def check(root):
    lists = sorted(root.rglob(LIST))
    total, problems = 0, []
    for path in lists:
        count, found = check_list(path)
        total += count
        problems += found
    for folder in artifact_folders(root):
        if not (folder / LIST).is_file() and artifact_files(folder):
            problems.append(f"NO LIST     {folder.as_posix()}")
    if not lists:
        problems.append("NO LISTS    run this from the root of the repository")
    return f"{len(lists)} lists, {total} entries checked", problems


def create(root):
    made, total, problems = 0, 0, []
    for folder in artifact_folders(root):
        if (folder / LIST).exists():
            continue
        count, found = write_list(folder)
        made += bool(count) and not found
        total += count
        problems += found
    return f"{made} lists created for {total} files", problems


def update(root, name):
    folder = root / name
    if folder.resolve() not in {f.resolve() for f in artifact_folders(root)}:
        return "nothing written", [f"NOT AN ARTIFACT FOLDER  {name}"]
    count, problems = write_list(folder)
    return f"{0 if problems else count} files listed in {name}", problems


def main(args, root=Path(".")):
    if args == ["check"]:
        summary, problems = check(root)
    elif args == ["create"]:
        summary, problems = create(root)
    elif len(args) == 2 and args[0] == "update":
        summary, problems = update(root, args[1])
    else:
        print(__doc__)
        return 2
    for problem in problems:
        print(problem.encode("ascii", "backslashreplace").decode())
    print(f"{summary}, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
