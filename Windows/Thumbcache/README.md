# ThumbCache

## Description

This subfolder contains samples of the Windows ThumbCache. File Explorer saves small preview images here, so that it does not need to create them again.

**Location:** `C:\Users\%username%\AppData\Local\Microsoft\Windows\Explorer\thumbcache_*.db`

**For examiners:**

* A thumbnail can remain after the original picture has been deleted.
* The databases do not store the original file name or path. A tool may be able to match a thumbnail to a file through the [Windows Search database](../WindowsSearchDB).
* A thumbnail does not prove that the user opened the file. Windows can create it when a folder is displayed.
* Most file names include the largest thumbnail size they hold, in pixels. `thumbcache_idx.db` is the index for the others.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Explorer Thumbnail Cache database format (libwtcdb)](https://github.com/libyal/libwtcdb/blob/main/documentation/Windows%20Explorer%20Thumbnail%20Cache%20database%20format.asciidoc)
* Parser: [Thumbcache Viewer](https://thumbcacheviewer.github.io/)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM samples
