# NTFS Artifacts

## Description

This subfolder contains samples of the metadata files and streams that NTFS uses to manage a volume. They can show which files existed, when they changed and what happened to them, sometimes after the files were deleted.

| Artifact | Folder | What it is |
|---|---|---|
| `$MFT` | `MFT` | Master File Table, with at least one entry for every file on the volume |
| `$J` | `J` | The USN change journal records, stored in `$Extend\$UsnJrnl` |
| `$Max` | `Max` | Settings for the change journal, also in `$UsnJrnl` |
| `$LogFile` | `LogFile` | Journal of metadata transactions |
| `$I30` | `$I30` | Directory index, which can keep traces of deleted entries |
| `$Boot` | `Boot` | Boot record, with the volume's layout |
| `$Bitmap` | `$Bitmap` | Shows which clusters are in use |
| `$Secure:$SDS` | `Secure_$SDS` | Security descriptors used for access control |
| `$T` | `T` | Stream of the Transactional NTFS `$Tops` file |
| USN record | `Usn` | A single change journal record |

**For examiners:**

* These files are hidden and locked on a running system, so they need a forensic tool or raw disk access to collect.
* `$J` and `$LogFile` reuse or discard old data, so they only cover a limited period.

## Samples

Most folders have samples from Windows 10, Windows 11 and Server 2012 R2. `MFT`, `J` and `LogFile` also have Server 2022.

`LogFile/Win11/CleanDetachPair` has `$LogFile` versions 1.1 and 2.0 from the same volume, and its own README.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Master File Table (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/fileio/master-file-table)
* [Change Journals (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/fileio/change-journals)
* [New Technologies File System (NTFS) (libfsntfs)](https://github.com/libyal/libfsntfs/blob/main/documentation/New%20Technologies%20File%20System%20(NTFS).asciidoc)
* [NTFS Documentation (Linux-NTFS project)](https://flatcap.github.io/linux-ntfs/ntfs/)
* Parsers: [MFTECmd](https://github.com/EricZimmerman/MFTECmd) and [dfir_ntfs](https://github.com/msuhanov/dfir_ntfs)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
* [Eric Zimmerman](https://github.com/EricZimmerman), for the [MFT test files](https://github.com/EricZimmerman/MFT/tree/master/MFT.Test/TestFiles) and the `$I30` samples
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
* [Maxim Suhanov's Test Data](https://github.com/msuhanov/dfir_ntfs/tree/master/test_data)
