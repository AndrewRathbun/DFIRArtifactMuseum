# IconCache

## Description

This subfolder contains samples of the Windows `IconCache.db` file. Windows uses it so that it does not need to load each icon again. It contains a series of full paths to the files and programs that the icons came from.

**Location:** `%LOCALAPPDATA%\IconCache.db`. The icon images are in separate files, `%LOCALAPPDATA%\Microsoft\Windows\Explorer\iconcache_*.db`

**For examiners:**

* An entry shows that a file existed on the computer or on a connected drive. It does not show that the file was run.
* The paths can include files that have since been deleted.
* The file seems to be written when Windows shuts down or restarts, so recent activity may be missing.

## Samples

| File | Format version |
|---|---|
| `IconCache.db (v0506)` | `0x0506` |
| `IconCache.db (v0507)` | `0x0507` |

The version is at byte `0x8`, and causes minor differences in parsing. It does not tell you the Windows version. A computer that was upgraded to Windows 11 can still have the older format.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Examining the IconCache database (ThinkDFIR)](https://thinkdfir.com/2025/12/28/examining-the-iconcache-database), by the person who provided these samples. It includes a template for parsing the file in 010 Editor
* [The Windows IconCache.db: A resource for forensic artifacts from USB connectable devices (Open University)](https://oro.open.ac.uk/70045)
* Tool: [Thumbcache Viewer](https://thumbcacheviewer.github.io/), for the `iconcache_*.db` image files

## Acknowledgments

* Phill Moore ([randomaccess3](https://github.com/randomaccess3)), for the samples
