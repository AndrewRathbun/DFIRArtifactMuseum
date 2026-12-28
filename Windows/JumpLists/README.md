# JumpLists

## Description

This subfolder contains multiple samples of JumpLists, both AutomaticDestinations and CustomDestinations. Windows uses JumpLists to show recent and pinned items for a program on the taskbar and Start menu.

**Location:** `C:\Users\%username%\AppData\Roaming\Microsoft\Windows\Recent\`, in these two folders:

| Folder | File extension | Format |
|---|---|---|
| `AutomaticDestinations` | `.automaticDestinations-ms` | OLE compound file that holds LNK data and a `DestList` stream |
| `CustomDestinations` | `.customDestinations-ms` | A series of LNK entries, usually created by the program itself |

**For examiners:**

* The file name is the application ID (AppID), which identifies the program. Lists of known AppIDs are not complete.
* JumpLists can refer to files that have since been deleted, or that were on removable or network drives.

## Samples

| Windows version | Folder |
|---|---|
| Windows 7 | `Win7` |
| Windows 8.0 | `Win80` |
| Windows 8.1 | `Win81` |
| Server 2012 R2 | `Win2012R2/StolenSzechuan` |
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Jump lists format (libyal)](https://github.com/libyal/dtformats/blob/main/documentation/Jump%20lists%20format.asciidoc)
* [Jump lists in depth](https://binaryforay.blogspot.com/2016/02/jump-lists-in-depth-understand-format.html)
* Parser: [JLECmd](https://github.com/EricZimmerman/JLECmd)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Eric Zimmerman](https://github.com/EricZimmerman), for the [JumpList test files](https://github.com/EricZimmerman/JumpList/tree/master/JumpList.Test/TestFiles)
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
