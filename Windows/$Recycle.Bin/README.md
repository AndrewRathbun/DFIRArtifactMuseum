# Recycle Bin

## Description

This subfolder contains multiple samples of Windows Recycle Bin artifacts. When a file is sent to the Recycle Bin, Windows keeps its contents and records where it came from and when it was deleted.

**Location:**

| Windows version | Folder | Files |
|---|---|---|
| Vista and later | `C:\$Recycle.Bin\<user SID>` | `$I` files hold the original path, size and deletion time. The matching `$R` file holds the contents |
| XP and earlier | `C:\RECYCLER` or `C:\RECYCLED` | `INFO2` holds the details of all deleted files. Files starting with `D` hold the contents |

**For examiners:**

* The folder name is the SID of the user account whose Recycle Bin it is.
* Files deleted with Shift+Delete, or from the command line, do not normally go to the Recycle Bin.
* The `$I` samples here use version 1 of the format up to Windows 8.1 and Server 2012 R2, and version 2 on Windows 10 and 11.

## Samples

| Windows version | Folder |
|---|---|
| Windows XP | `WinXP` (`INFO2`) |
| Windows 7 | `Win7` |
| Windows 8.1 | `Win8.1` |
| Server 2012 R2 | `Win2012R2/StolenSzechuan` (matching `$I` and `$R` files) |
| Windows 10 | `Win10` |
| Windows 11 | `Win11` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Recycler file formats (libyal)](https://github.com/libyal/dtformats/blob/main/documentation/Windows%20Recycler%20file%20formats.asciidoc), for `INFO2`
* Parser: [RBCmd](https://github.com/EricZimmerman/RBCmd)

## Acknowledgments

* Andrew Rathbun, for `Win10/$IRL4KYI.txt` and the Windows 11 sample
* [Eric Zimmerman](https://github.com/EricZimmerman), for the [RBCmd test files](https://github.com/EricZimmerman/RBCmd/tree/master/RecycleBin.Test/TestFiles)
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
