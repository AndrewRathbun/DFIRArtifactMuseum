# The samples.json File

[samples.json](https://andrewrathbun.github.io/DFIRArtifactMuseum/samples.json) is the list of samples behind the [live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/). Your own tools and scripts can use it too. It is updated after every change to the museum, and you do not need an account or a key.

It has the details and hashes of the samples, not the samples themselves.

## The Format

| Field | Type | What it is |
|---|---|---|
| `version` | number | The version of this format, now 1 |
| `samples` | list | One entry for each folder of samples |

Each entry in `samples` has these fields. If a detail is not recorded, it is the text `"unknown"`.

| Field | Type | What it is | Example |
|---|---|---|---|
| `folder` | text | The path of the folder in the museum. No two entries have the same one | `"Windows/Prefetch/Win7/RathbunVM"` |
| `os` | text | The operating system or platform, from the first folder name | `"Windows"` |
| `title` | text | The name of the artifact, from the heading of its README | `"Windows Event Logs"` |
| `artifact` | text | The artifact, usually from its folder name | `"EventLogs"` |
| `os_version` | text | The version of the operating system | `"Windows 11"` |
| `source` | text | Who or what the samples come from | `"Josh Hickman Android 10 image"` |
| `source_url` | text | A link to the source | `"https://thebinaryhick.blog/"` |
| `collected` | text | When the samples were collected: `YYYY`, `YYYY-MM` or `YYYY-MM-DD` | `"2024-11"` |
| `collected_with` | text | The tool that collected them | `"KAPE"` |
| `permission` | text | What is known about the permission to use them | `"Shared by the person who made it"` |
| `files` | number | How many files the entry has | `3` |
| `bytes` | number | Their total size in bytes | `1250894` |
| `link` | text | The folder on GitHub | `"https://github.com/..."` |
| `readme` | text | The path of the nearest README | `"Windows/Prefetch/README.md"` |
| `contents` | list | The files, each as `[path, size in bytes, SHA-256]`. The path starts from `folder` | `[["CMD.EXE-1.pf", 5, "5994..."]]` |
| `tools` | list | Free tools made for this kind of file. It can be empty | See below |
| `added` | list | When files were added to the museum, newest first, each as `[date in UTC, number of files]`. It can be empty | `[["2022-07-03", 1]]` |

`added` is not the date when a sample was collected. A tool in `tools` may not have been tested on the sample.

Each entry in `tools` has these fields:

| Field | Type | What it is | Example |
|---|---|---|---|
| `name` | text | The name of the tool | `"PECmd"` |
| `url` | text | The website of the tool | `"https://github.com/EricZimmerman/PECmd"` |
| `runs` | list | How the tool runs: `command line`, `desktop app` or `web interface` | `["command line"]` |
| `status` | text | `alpha` or `archived`. Left out for other tools | `"archived"` |
| `note` | text | Something to know before using it. Left out if there is nothing | `"Reads ..."` |

## What Stays the Same

The version number goes up if a field is removed, renamed, or changes its type or meaning. Check it before you read the rest, and stop with a clear message if it is not the one you know.

New fields can be added without a new version, so ignore fields that you do not know. The values are not fixed: folders can be moved, and details can be corrected.

The other files behind the live page, `inside.json` and `wanted.json`, can change without notice.

## Downloading and Checking a File

This Python example downloads one file, and saves it only if it matches its hash:

```python
import hashlib
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

PAGE = "https://andrewrathbun.github.io/DFIRArtifactMuseum/samples.json"
FILES = "https://raw.githubusercontent.com/AndrewRathbun/DFIRArtifactMuseum/main/"

with urlopen(PAGE) as reply:
    data = json.load(reply)
if data["version"] != 1:
    raise SystemExit("samples.json has a new format")

entry = next(e for e in data["samples"] if e["artifact"] == "Prefetch" and e["os_version"] == "Windows 11")
path, size, sha256 = entry["contents"][0]
with urlopen(FILES + quote(f"{entry['folder']}/{path}")) as reply:
    content = reply.read()
if hashlib.sha256(content).hexdigest() != sha256:
    raise SystemExit("The file does not match its hash")
Path(Path(path).name).write_bytes(content)
print("Saved", Path(path).name)
```

If the museum has just changed, the list can be a few minutes behind. If a file is missing or does not match, wait a little and download the list again.
