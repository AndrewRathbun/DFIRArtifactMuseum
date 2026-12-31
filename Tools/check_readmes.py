"""Check the READMEs in the museum.

Usage, from the root of the repository:
  python Tools/check_readmes.py          every folder has a README, and links to files in the museum work
  python Tools/check_readmes.py --web    links to websites work, also those in Tools/parsers.json (needs an internet connection)

A README is needed in each operating system folder, such as Windows, and in each
artifact folder, such as Windows/LNK.

Web links to files on the main branch of the museum are compared with the files here, so
that links to samples that are being added are not reported as broken.

Exits with 1 if there is a problem. A website that refuses automated checks, is
busy or does not answer is listed as NOT CHECKED, which is not a problem.
Only the Python standard library is used.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, unquote, urldefrag

NOT_ARTIFACTS = {"Tools"}
PARSERS = "Tools/parsers.json"
FENCE = re.compile(r"^ {0,3}(```|~~~).*?^ {0,3}\1[^\n]*$", re.S | re.M)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)[^\n]+?(?<!`)\1(?!`)")
# [text](target "title"), where the target may hold one level of brackets
LINK = re.compile(r"\]\(\s*(?:<([^>\n]+)>|((?:[^()\s]|\([^()\s]*\))+))(?:\s+[\"'(][^\n]*?)?\s*\)")
HTML_LINK = re.compile(r"<(?:a|img)\b[^>]*?\b(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
BARE_LINK = re.compile(r"(?<![(\"'=\w])<?(https?://[^\s<>)\]\"'`|]+)")
# GitHub answers 404 for these pages unless you are signed in
SIGN_IN = re.compile(r"https://github\.com/[^/]+/[^/]+/(?:stargazers|watchers)/?$", re.I)
# Files on the main branch of the museum itself
OWN = re.compile(r"https://(?:github\.com/AndrewRathbun/DFIRArtifactMuseum/(?:tree|blob)|"
                 r"raw\.githubusercontent\.com/AndrewRathbun/DFIRArtifactMuseum)/main/([^?#]+)", re.I)
SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:|//", re.I)


def repository_paths(root):
    """Every file and folder, spelled exactly as on disk, with forward slashes."""
    paths = (p.relative_to(root) for p in root.rglob("*"))
    return {p.as_posix() for p in paths if p.parts[0] != ".git"}


def links(text):
    text = INLINE_CODE.sub(" ", FENCE.sub(" ", text))
    found = [a or b for a, b in LINK.findall(text)] + HTML_LINK.findall(text)
    found += [url.rstrip(".,;:!?*_") for url in BARE_LINK.findall(text)]
    return list(dict.fromkeys(found))


def markdown_links(root, paths):
    for name in sorted(p for p in paths if p.lower().endswith(".md")):
        if (root / name).is_file():
            text = (root / name).read_bytes().decode("utf-8", "replace")
            for link in links(text):
                yield name, link


def tool_links(root):
    """The links to the tools that the live page shows. build_page.py checks the file itself."""
    if (root / PARSERS).is_file():
        for tool in json.loads((root / PARSERS).read_text(encoding="utf-8"))["tools"].values():
            yield PARSERS, tool["url"]


def missing_readmes(paths):
    parts = [p.split("/") for p in paths]
    folders = {"/".join(p[:n]) for p in parts for n in (1, 2) if len(p) > n}
    have = {p.lower() for p in paths}
    for folder in sorted(folders):
        if folder.startswith(".") or folder.split("/")[0] in NOT_ARTIFACTS:
            continue
        if f"{folder}/readme.md".lower() not in have:
            yield f"NO README    {folder}"


def resolve(name, link):
    """The path a link points to, or None if it leaves the repository."""
    target = unquote(urldefrag(link)[0])
    parts = [] if target.startswith("/") else name.split("/")[:-1]
    for part in target.split("/"):
        if part == "..":
            if not parts:
                return None
            parts.pop()
        elif part not in ("", "."):
            parts.append(part)
    return "/".join(parts)


def check_local(root):
    paths = repository_paths(root)
    problems, count = list(missing_readmes(paths)), 0
    for name, link in markdown_links(root, paths):
        if SCHEME.match(link) or link.startswith("#"):
            continue
        count += 1
        target = resolve(name, link)
        if target is None or (target and target not in paths):
            problems.append(f"BROKEN LINK  {name}: {link}")
    if "readme.md" not in {p.lower() for p in paths}:
        problems.append("NO README    run this from the root of the repository")
    return f"{count} links to files checked", problems, []


def status(url):
    """The HTTP status, or the name of the error."""
    try:
        address = quote(url, safe="%/:=&?~#+!$,;'@()*[]")
        request = urllib.request.Request(address, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=20) as reply:
            return reply.status
    except urllib.error.HTTPError as error:
        return error.code
    except Exception as error:  # one bad address must not stop the other checks
        return f"{type(error).__name__}: {error}"


def check_web(root, get=status):
    pages, paths = {}, repository_paths(root)
    for name, link in [*markdown_links(root, paths), *tool_links(root)]:
        if link.lower().startswith(("http://", "https://")):
            pages.setdefault(urldefrag(link)[0], []).append(name)

    def check(url):
        own = OWN.match(url)
        if own:
            return 200 if unquote(own[1]).strip("/") in paths else 404
        return get(url)

    with ThreadPoolExecutor(8) as pool:
        results = dict(zip(pages, pool.map(check, pages)))
    problems, unchecked = [], []
    for url, result in results.items():
        line = f"{url} ({result}) in {', '.join(sorted(set(pages[url])))}"
        if result in (404, 410) and not SIGN_IN.match(url):
            problems.append(f"BROKEN LINK  {line}")
        elif not (isinstance(result, int) and result < 400):
            unchecked.append(f"NOT CHECKED  {line}")
    return f"{len(pages)} web links found", problems, unchecked


def main(args, root=Path(".")):
    if args not in ([], ["--web"]):
        print(__doc__)
        return 2
    summary, problems, unchecked = check_web(root) if args else check_local(root)
    for line in problems + unchecked:
        print(line.encode("ascii", "backslashreplace").decode())
    print(f"{summary}, {len(problems)} problems" + (f", {len(unchecked)} not checked" if args else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
