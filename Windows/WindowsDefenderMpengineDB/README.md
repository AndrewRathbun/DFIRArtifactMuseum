# Windows Defender mpenginedb Database

## Description

This subfolder contains samples of the Windows Defender `mpenginedb.db` database. Microsoft Defender Antivirus uses it to keep information about files it has examined.

**Location:** `C:\ProgramData\Microsoft\Windows Defender\Scans\mpenginedb.db`, with `-wal` and `-shm` files beside it

**For examiners:**

* It is a SQLite database, but every page is encrypted. Normal SQLite tools cannot open it, so use a parser that decrypts it.
* Keep the `-wal` file with the database, because it can hold recent changes that are not in the main file yet.
* Research on this database is recent, so confirm what you find with other artifacts.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/MUS-CTF-19-DESKTOP-001`, `Win10/StolenSzechuan` |
| Server 2016 | `Win2016/HRServer` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Defender's hidden flight recorder: mpenginedb (Protokol-7)](https://protokol-7.github.io/dfir/2026/11/10/defenders-hidden-flight-recorder-mpenginedb.html)
* Parser: [mpenginedb_parser](https://github.com/Protokol-7/mpenginedb_parser)

## Acknowledgments

* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
* [reece394](https://github.com/reece394), for adding the StolenSzechuan, HRServer (DEF CON CTF 2018) and MUS-CTF-19-DESKTOP-001 (Magnet CTF 2019) samples
