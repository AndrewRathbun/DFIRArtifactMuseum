# Prefetch

## Description

This subfolder contains multiple samples of Prefetch files from various versions of Windows. Windows creates these files when programs run, so that they start faster next time.

**Location:** `C:\Windows\Prefetch`, with names like `PROGRAM.EXE-<hash>.pf`

**For examiners:**

* A Prefetch file is strong evidence that a program was run. It can show the run count, the last run times (up to eight since Windows 8) and the files the program loaded.
* A missing file does not prove that a program was not run. Prefetch can be turned off, it is usually off on Windows Server, and older files are removed.
* Windows 10 and later compress these files, so they need to be decompressed before the format version can be read.

## Samples

| Windows version | Folder | Format version |
|---|---|---|
| Windows 7 and 7 SP1 | `Win7/RathbunVM`, `Win7SP1/RathbunVM` | 23 |
| Windows 8 | `Win8/RathbunVM` | 26 |
| Windows 8.1 | `Win81NoUpdate/RathbunVM`, `Win81Update/RathbunVM` | 26 |
| Windows 10 | `Win10` | 30 |
| Windows 11 | `Win11/RathbunVM`, `Win11/RathbunVM2` | 30 |
| Windows 11 (build 22621) | `Win11/SutharPC` (already decompressed) | 31 |

In the folder names, "Variant 1" and "Variant 2" are two layouts of format version 30. Many folders have their own README with details of the computer the samples came from.

In `Win81NoUpdate/RathbunVM`, `SEARCHFILTERHOST.EXE-AA7A1FDD.pf` contains only zeros, so parsers will report an error for it.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Prefetch File (PF) format (libscca)](https://github.com/libyal/libscca/blob/main/documentation/Windows%20Prefetch%20File%20(PF)%20format.asciidoc)
* Parser: [PECmd](https://github.com/EricZimmerman/PECmd)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM, APTSimulatorVM and Windows 10 ISO samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
* Nisarg Suthar ([nisargsuthar](https://github.com/nisargsuthar)), for the SutharPC samples
