# Pagefile

## Description

This subfolder contains multiple samples of `pagefile.sys`. Windows moves memory pages that are not used often into this file, to free up physical memory.

**Default location:** `C:\pagefile.sys`, which is a hidden system file

**For examiners:**

* It can hold fragments of what was in memory, such as text, URLs, commands or parts of files.
* The fragments have little context. It is often not possible to say which program they came from, or when.
* The file is locked while Windows is running, so it needs a forensic tool or a disk image to collect.
* It can be analyzed on its own with string searches, or together with a memory capture from the same time.

## Samples

Each sample is compressed as `pagefile.7z`.

| Windows version | Folder |
|---|---|
| Server 2012 R2 | `Win2012R2/StolenSzechuan` |
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`. They cover the `.7z` files, not the pagefiles inside them.

## Documentation

* [Introduction to the page file (Microsoft)](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/introduction-to-the-page-file)
* Tools: [bulk_extractor](https://github.com/simsong/bulk_extractor), [bstrings](https://github.com/EricZimmerman/bstrings) and [MemProcFS](https://github.com/ufrisk/MemProcFS)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
