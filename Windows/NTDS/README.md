# NTDS.dit

## Description

This subfolder contains a sample of the `ntds.dit` database from a Windows domain controller. It stores Active Directory data, including users, groups, computers and password hashes. It is an Extensible Storage Engine (ESE) database.

**Default location:** `C:\Windows\NTDS\ntds.dit`

| File | Purpose |
|---|---|
| `ntds.dit` | The database |
| `edb.log`, `edb00002.log` | Transaction logs, written before changes reach the database |
| `edb.chk` | Tracks which logged transactions are already in the database |
| `edbres00001.jrs`, `edbres00002.jrs` | Reserved log space |
| `edbtmp.log`, `temp.edb` | Temporary files |

**For examiners:**

* Attackers often copy this file to steal credentials. See MITRE ATT&CK T1003.003 below.
* Password hashes in the database are encrypted. Reading them also needs the `SYSTEM` registry hive from the same domain controller.
* Keep the log files with the database, because recent changes may only be in the logs.

## Samples

| Windows version | Folder |
|---|---|
| Server 2012 R2 | `Win2012R2/StolenSzechuan` |

Registry hives from the same scenario are in [`Windows/Registry/Win2012R2/StolenSzechuan`](../Registry/Win2012R2/StolenSzechuan).

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [How the Data Store Works (Microsoft)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc772829(v=ws.10))
* [OS Credential Dumping: NTDS, T1003.003 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1003/003/)
* Parsers: [DSInternals](https://github.com/MichaelGrafnetter/DSInternals), [Impacket](https://github.com/fortra/impacket) (`secretsdump.py`) and [libesedb](https://github.com/libyal/libesedb)

## Acknowledgments

* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
