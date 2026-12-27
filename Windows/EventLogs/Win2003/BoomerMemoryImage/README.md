# Windows Server 2003 event logs (.evt) recovered from memory

## Description

Three legacy `.evt` event logs from a Windows Server 2003 system with no service pack, for [issue #12](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/12). They were recovered from the public `boomer-win2003` memory image, [Digital Forensics Tool Testing image #13](https://dftt.sourceforge.net/test13/).

**These are not byte-for-byte copies of the files on disk.** See [Recovery](#recovery) before using them.

| File | Log | Records | Earliest event (UTC) | Latest event (UTC) |
|---|---|---|---|---|
| `AppEvent.Evt` | Application | 38 | 2006-03-17 21:26:03 | 2006-03-18 05:45:17 |
| `SecEvent.Evt` | Security | 33 | 2006-03-17 21:25:59 | 2006-03-18 05:43:30 |
| `SysEvent.Evt` | System | 23 | 2006-03-17 21:25:44 | 2006-03-18 05:47:41 |

The times are the "time generated" values stored in the records.

| File | SHA-256 |
|---|---|
| `AppEvent.Evt` | `ab6684e21e2602a434f8a65cfeedc7eaffa07ff967a833b3ba4497ab66aa9c08` |
| `SecEvent.Evt` | `0ce5f6932f8c8bdf369c9a50afe01765857742c3043981a7b1e2108bb4e300f0` |
| `SysEvent.Evt` | `3a54334691ca18de122f55de65052f4e42dec64ab2c57bb81977b08aeb6d5c3d` |

The same hashes are in `SHA256SUMS.txt`.

## Source

| File | Hash |
|---|---|
| `boomer-win2003.zip` | MD5 `e7685030a01b2bd0485d8bc5479f1e3e` (matches the value listed by SourceForge) |
| `boomer-win2003.zip` | SHA-256 `97986c9db2ec47e4ed87579b8c1b0fcd42ecf5173c45da7d3db4ae147738cfcd` |
| `boomer-win2003-2006-03-17.img` | SHA-256 `dc7022c2183dade6c36ebf19c74af5234bff8800e2a6f95e825287da9a214adb` |

The original location of the logs was `C:\WINDOWS\system32\config\`.

## Recovery

Windows Server 2003 maps its event logs into the memory of `services.exe`. The mapping for each file was followed to find which 4,096-byte pages were in memory:

| File | Physical offsets of the recovered pages, in file order | Pages not in memory |
|---|---|---|
| `AppEvent.Evt` | `0x6B3C000`, `0x3BB6D000` | 14 of 16 |
| `SecEvent.Evt` | `0x3BAE6000`, `0x3BB17000`, `0x3BAC8000` | 13 of 16 |
| `SysEvent.Evt` | `0x29F000`, `0x3CD50000` | 14 of 16 |

* The recovered pages are unchanged.
* **The pages that were not in memory are filled with zeros**, to restore each file's mapped size of 65,536 bytes. They all come after the end-of-file record. What the files on disk held there is not known.
* The record numbers in each file run from 1 with no gaps, and agree with the end-of-file record.

## Opening the files

The logs were in use when the memory was captured, so each header is still marked dirty and its offsets and record numbers are out of date. The headers have been left as recovered. Because of this, Windows 11's `Get-WinEvent` rejects the files with "The data is invalid", and other tools may show fewer records than the files hold.

To open them with Windows, work on a copy:

1. Find the end-of-file record, which starts at the offset below.
2. Copy the 16 bytes at `0x14` in that record to offset `0x10` in the file.
3. Clear the lowest bit of the flags at offset `0x24` in the file, changing `0x09` to `0x08`.

| File | End-of-file record offset |
|---|---|
| `AppEvent.Evt` | `0x1780` |
| `SecEvent.Evt` | `0x28A0` |
| `SysEvent.Evt` | `0x12A4` |

With copies repaired this way, `Get-WinEvent` read 38, 33 and 23 records, the same as the purpose-written reader used for the recovery.

## Observations

* Event 6009 in `SysEvent.Evt` records the Windows version as `5.02. 3790`, with no service pack.
* `SecEvent.Evt` contains successful logons (528 and 540), privilege assignments (576), audit policy changes (612), a shutdown (513), and one each of events 552 and 680.
* The computer name changes from `MACHINENAME` to `BATTLESTAR` during setup. The image's documentation calls the system "Boomer".

## Limitations

* The logs cover only the first hours after installation, on a quiet standalone test machine. There are no failed logons.
* The recovery used purpose-written scripts. It was not repeated with a separate memory forensics tool.

## Documentation

* [Event Log File Format](https://learn.microsoft.com/en-us/windows/win32/eventlog/event-log-file-format)
* [Windows Memory Analysis #1](https://dftt.sourceforge.net/test13/), the source of the image
* [Basic Memory Images](https://cfreds-archive.nist.gov/mem/Basic_Memory_Images.html), the NIST page that also lists it

## Acknowledgments

* Jesse Kornblum (ManTech), who created the memory image, and [Digital Forensics Tool Testing](https://dftt.sourceforge.net/), which published it. The images are "released under the [GPL](http://www.gnu.org/licenses/licenses.html#GPL), so anyone can use them".
* Recovered by Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC
