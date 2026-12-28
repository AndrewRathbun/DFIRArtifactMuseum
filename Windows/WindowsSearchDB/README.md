# Windows Search Database

## Description

This subfolder contains samples of the Windows Search database. Windows uses it to make searches faster. It can hold file names, paths, dates and parts of the contents of indexed files.

**Location:** `C:\ProgramData\Microsoft\Search\Data\Applications\Windows`

| File | Format | Samples here |
|---|---|---|
| `Windows.edb` | Extensible Storage Engine (ESE) | Windows 10 and an earlier Windows 11 sample |
| `Windows.db`, `Windows-gather.db`, `Windows-usn.db` | SQLite | Newer Windows 11 samples |

**For examiners:**

* Only some folders are indexed by default, so a missing file does not mean it never existed.
* It can hold details of files that have been deleted, until the index is updated.
* Check which format you have before choosing a tool, because Windows 11 can use either one.

## Samples

| Windows version | Folder | Format |
|---|---|---|
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/BelkasoftCTF_InsiderThreat`, `Win10/RathbunVM` | ESE |
| Windows 11 | `Win11/RathbunVM` | ESE |
| Windows 11 | `Win11/RathbunVM2` | SQLite |

`Win11/RathbunVM2` has three sets from the same computer: `preBrowsing`, `postBrowsingAndDownload` and `postBrowsingAndDownloadWithIdleTime`. Compare them to see how activity changes the database.

`Win10/APTSimulatorVM` has a `Dirty` copy, as it was collected, and a `Clean` copy after repair.

**Changed line endings:** Git probably changed the line endings in the repair log `Win10/APTSimulatorVM/Clean/Windows.INTEG.RAW` when it was added, so it probably differs from the original in size and hash. The hash in `SHA256SUMS.txt` is for the current copy. The databases are not affected.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Search (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/search/windows-search)
* [Windows Search database (libyal)](https://github.com/libyal/esedb-kb/blob/main/documentation/Windows%20Search.asciidoc), for `Windows.edb`
* Parser: [SIDR](https://github.com/strozfriedberg/sidr), for both formats

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
