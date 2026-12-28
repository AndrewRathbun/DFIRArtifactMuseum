# SRUM

## Description

This subfolder contains samples of the Windows System Resource Usage Monitor (SRUM) database. It records how programs used resources, including network traffic, by program and user. It is an Extensible Storage Engine (ESE) database.

**Location:** `C:\Windows\System32\sru\SRUDB.dat`, with its log files in the same folder

**For examiners:**

* It can show how much data a program sent and received, which can help when looking for data theft. It does not show what the data was, or where it went.
* It normally covers about the last 30 days.
* Collect the `SOFTWARE` registry hive too. Parsers use it to add names for users and Wi-Fi networks.

## Samples

| Windows version | Folder |
|---|---|
| Server 2022 | `Server2022/APTSimulatorVM` |
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/BelkasoftCTF_InsiderThreat`, `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

`Dirty` folders have the database as it was collected, before its log files were applied. `Clean` folders have it after repair, so some tools can only open those. Use the `Dirty` samples to test how a tool handles a database from a live computer. The exception is `Win10/RathbunVM/Dirty`, where the database header is already marked as clean.

**Changed line endings:** Git probably changed the line endings in the three `SRUDB.INTEG.RAW` repair logs when they were added, so they probably differ from the originals in size and hash. The hashes in `SHA256SUMS.txt` are for the current copies. The databases are not affected.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [System Resource Usage Monitor (SRUM) database (libyal)](https://github.com/libyal/esedb-kb/blob/main/documentation/System%20Resource%20Usage%20Monitor%20(SRUM).asciidoc)
* Parsers: [SrumECmd](https://github.com/EricZimmerman/Srum) and [SRUM-DUMP](https://github.com/MarkBaggett/srum-dump)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
