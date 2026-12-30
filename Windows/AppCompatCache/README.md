# AppCompatCache (ShimCache)

## Description

This subfolder contains multiple samples of Windows AppCompatCache (aka ShimCache) artifacts. Windows uses this cache to track whether executables need compatibility fixes. It can include a file's full path and last modified time.

These are the raw, binary contents of the `AppCompatCache` value in the `SYSTEM\CurrentControlSet\Control\Session Manager\AppCompatCache` key. They are not full registry hives.

**For examiners:**

* An entry does not always mean that a file was run. Files can be added in other ways, such as by browsing a folder.
* Some Windows versions also record whether a file was executed, and others do not. Check what applies to the version you are examining.
* The timestamp is when the file was last modified, not when it was run.

## Samples

| Windows version | Build | File | Source |
|---|---|---|---|
| Windows XP (x86) | unknown | `WinXP/WinXPx86.bin` | Eric Zimmerman |
| Server 2008 Standard (x64) | unknown | `Win2008/Win2k8Standard.bin` | Eric Zimmerman |
| Windows 7 (x86 and x64) | unknown | `Win7/win7x86.bin`, `Win7/win7x64.bin` | Eric Zimmerman |
| Windows 8.0 | unknown | `Win8.0/Win80.bin` | Eric Zimmerman |
| Windows 8.1 | unknown | `Win8.1/Win81.bin` | Eric Zimmerman |
| Server 2012 R2 Standard Evaluation (x64) | 9600 | `Win2012R2/StolenSzechuan/Win2012R2.bin` | StolenSzechuan |
| Windows 10 | unknown | `Win10/Win10.bin` | Eric Zimmerman |
| Windows 10 Creators Update | unknown | `Win10/Win10Creators.bin` | Eric Zimmerman |
| Windows 10 Enterprise LTSC 2019, version 1809 (x86) | 17763.1757 | `Win10/BelkasoftCTF_InsiderThreat/Win10_1809_x86.bin` | BelkasoftCTF_InsiderThreat |
| Windows 10 Pro, version 21H1 (x64) | 19043.1466 | `Win10/RathbunVM/Win10_21H1.bin` | RathbunVM |
| Windows 10 Pro, version 21H2 (x64) | 19044.1526 | `Win10/APTSimulatorVM/Win10_21H2.bin` | APTSimulatorVM |
| Windows 11 Pro, version 21H2 (x64) | 22000.434 | `Win11/RathbunVM/Win11_21H2.bin` | RathbunVM |
| Server 2022 Standard (x64) | 20348.2031 | `Server2022/APTSimulatorVM/Server2022.bin` | APTSimulatorVM |

**Things to know about these samples:**

* The newest file date in `Win10/Win10.bin` is in March 2015, before Windows 10 was released. It may come from a preview version.
* The samples that are not from Eric Zimmerman were copied out of the `SYSTEM` hives in [Windows/Registry](../Registry/README.md), from `ControlSet001`, which was the control set in use. The build comes from the `SOFTWARE` hive next to each one. That hive says "Windows 10 Pro" for the Windows 11 sample, but build 22000 is Windows 11.
* They were read with a script written for this purpose. The value in each hive is the same with and without the log files. The Belkasoft hives have no log files.
* The Server 2022 hive also has a `ControlSet002`, with a different and smaller cache. It is not included here.

### What changes between versions

These are the differences seen in the samples above. Versions that are not in the table may be different.

| Windows version | Start of the value | Size of the header | Start of each entry |
|---|---|---|---|
| XP | `EF BE AD DE` | 400 bytes | No marker, 552 bytes each |
| Server 2008 (x64) | `FE 0F DC BA` | 8 bytes | No marker, 32 bytes each |
| 7 | `EE 0F DC BA` | 128 bytes | No marker, 32 bytes each (x86) or 48 (x64) |
| 8.0 | `00 00 00 00` | 128 bytes | `00ts` |
| 8.1 | `80 00 00 00` | 128 bytes | `10ts` |
| Server 2012 R2 | `00 00 00 00` | 128 bytes | `10ts` |
| 10 (`Win10.bin`) | `30 00 00 00` | 48 bytes | `10ts` |
| 10 Creators Update to 21H2, 11 version 21H2 and Server 2022 | `34 00 00 00` | 52 bytes | `10ts` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Caching Out: The Value of Shimcache for Investigators (Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val)
* Parser: [AppCompatCacheParser](https://github.com/EricZimmerman/AppCompatCacheParser)

## Acknowledgments

* [Eric Zimmerman](https://github.com/EricZimmerman), for the [AppCompatCacheParser test files](https://github.com/EricZimmerman/AppCompatCacheParser/tree/master/AppCompatCacheParserTest/TestFiles)
* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat sample
* [DFIR Madness](https://dfirmadness.com/the-stolen-szechuan-sauce/), for the StolenSzechuan sample
