# SUM

## Description

This subfolder contains samples of the Windows SUM databases, also known as User Access Logging (UAL). Windows Server uses them to record which users and devices used its roles and services. They are Extensible Storage Engine (ESE) databases.

**Location:** `C:\Windows\System32\LogFiles\Sum`

**For examiners:**

* They can show the user name, the client IP address, the first and last access times and the number of accesses for each role.
* They often go back further than event logs. Microsoft says up to two years of history is kept, and CrowdStrike says up to three.
* `Current.mdb` is the active database. Files named `<GUID>.mdb` hold copies and earlier years. `SystemIdentity.mdb` describes the server and its roles.
* This feature is only on Windows Server.

## Samples

| Windows version | Folder |
|---|---|
| Server 2012 R2 | `Win2012R2/StolenSzechuan` |
| Server 2016 | `Win2016/HRServer` |
| Server 2019 | `Win2019/GCVM-MUS-001` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Get Started with User Access Logging (Microsoft)](https://learn.microsoft.com/en-us/windows-server/administration/user-access-logging/get-started-with-user-access-logging)
* [Manage User Access Logging (Microsoft)](https://learn.microsoft.com/en-us/windows-server/administration/user-access-logging/manage-user-access-logging)
* [User Access Logging overview (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/user-access-logging-ual-overview/)
* Parser: [SumECmd](https://github.com/EricZimmerman/Sum)

## Acknowledgments

* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
* [reece394](https://github.com/reece394), for adding the HRServer (DEF CON CTF 2018) and GCVM-MUS-001 (Magnet Virtual Summit CTF 2023) samples
