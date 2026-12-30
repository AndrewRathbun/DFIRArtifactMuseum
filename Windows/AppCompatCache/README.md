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
| Windows 10 Enterprise Evaluation, version 1511 (x64) | 10586.164 | `Win10/CFReDS2017_1511/Win10_1511.bin` | NIST CFReDS |
| Windows 10 Enterprise Evaluation, version 1607 (x64) | 14393.0 | `Win10/CFReDS2017_1607/Win10_1607.bin` | NIST CFReDS |
| Windows 10 Creators Update | unknown | `Win10/Win10Creators.bin` | Eric Zimmerman |
| Windows 10 Enterprise LTSC 2019, version 1809 (x86) | 17763.1757 | `Win10/BelkasoftCTF_InsiderThreat/Win10_1809_x86.bin` | BelkasoftCTF_InsiderThreat |
| Windows 10 Pro, version 1909 (x64) | 18363.418 | `Win10/VanillaWindows_1909/Win10_1909.bin` | VanillaWindowsRegistryHives |
| Windows 10 Enterprise Evaluation, version 2004 (x64) | 19041.264 | `Win10/StolenSzechuan/Win10_2004.bin` | StolenSzechuan |
| Windows 10 Pro, version 21H1 (x64) | 19043.1466 | `Win10/RathbunVM/Win10_21H1.bin` | RathbunVM |
| Windows 10 Pro, version 21H2 (x64) | 19044.1526 | `Win10/APTSimulatorVM/Win10_21H2.bin` | APTSimulatorVM |
| Windows 10 Pro, version 22H2 (x64) | 19045.2251 | `Win10/VanillaWindows_22H2/Win10_22H2.bin` | VanillaWindowsRegistryHives |
| Windows 11 Pro, version 21H2 (x64) | 22000.434 | `Win11/RathbunVM/Win11_21H2.bin` | RathbunVM |
| Windows 11 Pro, version 22H2 (x64) | 22621.382 | `Win11/VanillaWindows_22H2/Win11_22H2.bin` | VanillaWindowsRegistryHives |
| Server 2022 Standard (x64) | 20348.2031 | `Server2022/APTSimulatorVM/Server2022.bin` | APTSimulatorVM |

**Things to know about these samples:**

* The newest file date in `Win10/Win10.bin` is in March 2015, before Windows 10 was released. It may come from a preview version.
* The samples that are not from Eric Zimmerman were copied out of `SYSTEM` hives, from `ControlSet001`, which was the control set in use. The build comes from the `SOFTWARE` hive next to each one. For the Windows 11 samples, that hive says "Windows 10 Pro", but builds 22000 and 22621 are Windows 11.
* The hives for versions 1511, 1607, 1909, 2004 and 22H2 are not in the museum, but can be downloaded:
  * Versions 1511 and 1607: `cfreds-2017-winreg_sgrd-10.7z` and `cfreds-2017-winreg_sgrd-10rs1.7z` from the [NIST Windows registry dataset](https://cfreds-archive.nist.gov/winreg/cfreds-2017-winreg/cfreds-2017-winreg.html). The samples come from the `p1` folder, not from the volume shadow copies.
  * Version 1909, and 22H2 of Windows 10 and 11: `RegistryHives.zip` from [VanillaWindowsRegistryHives](https://github.com/AndrewRathbun/VanillaWindowsRegistryHives), in the folders `Windows10/1909/W10_1909_Pro_20191005_18363.418`, `Windows10/22H2/W10_22H2_Pro_20221115_19045.2251` and `Windows11/22H2/W11_22H2_Pro_20220920_22621.382`.
  * Version 2004: `DESKTOP-SDN1RPT-Protected Files.zip` from [DFIR Madness](https://dfirmadness.com/the-stolen-szechuan-sauce/).
* The hives for the other samples are in [Windows/Registry](../Registry/README.md).
* The hive for version 2004 was not closed cleanly, and its log files are not in the download. The latest changes may be missing from that sample.
* The samples from VanillaWindowsRegistryHives are from clean installs, so they show little user activity.
* In `Win10_1909.bin` and `Win10_22H2.bin`, 9 and 3 entries have a modified time about three hours after the cache was saved. The clock was probably changed while Windows was being set up.
* They were read with a script written for this purpose. Where a hive has log files, the value is the same with and without them. The Belkasoft hives have no log files.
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
| 10 (`Win10.bin`), and 10 versions 1511 and 1607 | `30 00 00 00` | 48 bytes | `10ts` |
| 10 Creators Update to 22H2, 11 versions 21H2 and 22H2, and Server 2022 | `34 00 00 00` | 52 bytes | `10ts` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Caching Out: The Value of Shimcache for Investigators (Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val)
* Parser: [AppCompatCacheParser](https://github.com/EricZimmerman/AppCompatCacheParser)

## Acknowledgments

* [Eric Zimmerman](https://github.com/EricZimmerman), for the [AppCompatCacheParser test files](https://github.com/EricZimmerman/AppCompatCacheParser/tree/master/AppCompatCacheParserTest/TestFiles)
* Andrew Rathbun, for the RathbunVM, APTSimulatorVM and [VanillaWindowsRegistryHives](https://github.com/AndrewRathbun/VanillaWindowsRegistryHives) samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat sample
* [DFIR Madness](https://dfirmadness.com/the-stolen-szechuan-sauce/), for the StolenSzechuan samples
* [NIST CFReDS](https://cfreds.nist.gov/), for the CFReDS2017 samples
