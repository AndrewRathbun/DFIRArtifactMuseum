# Swapfile

## Description

This subfolder contains samples of `swapfile.sys`. Windows 8 added this file to save the memory of suspended Microsoft Store (modern) apps. It is separate from [`pagefile.sys`](../Pagefile), which Windows uses for memory in general.

**Location:** `C:\swapfile.sys`, which is a hidden system file

**For examiners:**

* It can hold fragments of memory from suspended apps, such as text or parts of files.
* The fragments have little context, so it is often not possible to say which app they came from, or when.
* The file is locked while Windows is running, so it needs a forensic tool or a disk image to collect.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/APTSimulatorVM` (compressed), `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows 8 / Windows Server 2012: The New Swap File (Microsoft)](https://techcommunity.microsoft.com/blog/askperf/windows-8--windows-server-2012-the-new-swap-file/375155)
* Tools: [bulk_extractor](https://github.com/simsong/bulk_extractor), [bstrings](https://github.com/EricZimmerman/bstrings) and [MemProcFS](https://github.com/ufrisk/MemProcFS)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
