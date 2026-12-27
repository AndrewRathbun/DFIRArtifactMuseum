# Windows XP event logs (.evt) from NPS 2009 Domexusers

## Description

Five legacy `.evt` event logs from a Windows XP SP3 system, for [issue #25](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/25) and the Windows XP part of [issue #12](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/12). They were copied unmodified from the public [NPS 2009 Domexusers](https://digitalcorpora.org/corpora/disk-images/) disk image, a scripted test scenario published by Digital Corpora.

| File | Log | Size in bytes | Records | Earliest event (UTC) | Latest event (UTC) |
|---|---|---|---|---|---|
| `AppEvent.Evt` | Application | 65,536 | 110 | 2008-10-20 21:33:44 | 2008-10-30 07:36:58 |
| `SysEvent.Evt` | System | 393,216 | 411 | 2008-10-20 14:30:02 | 2008-10-30 16:50:11 |
| `OSession.evt` | Microsoft Office Sessions | 65,536 | 17 | 2008-10-28 16:58:29 | 2008-10-30 03:38:35 |
| `SecEvent.Evt` | Security | 65,536 | 0 | | |
| `ODiag.evt` | Microsoft Office Diagnostics | 65,536 | 0 | | |

The times are the "time generated" values stored in the records.

| File | SHA-256 |
|---|---|
| `AppEvent.Evt` | `8accf5ad66657eeb2885d67c6a63e00b2415940bb48c34bef0b3aa5284d84833` |
| `SysEvent.Evt` | `dbabfc705578aae3422ff673be74c139cdf44c909acd2be01e73d5f85f8941be` |
| `OSession.evt` | `6f0c9fb0b97044da2c31dd48620b6e72bacfcaca6d33343b7c3405b970295bf1` |
| `SecEvent.Evt` | `69e8d6daf3a51780bb4adeef4190622bec003468c8206724be8c0c560f4d5484` |
| `ODiag.evt` | `82e3928d2626f00c359d05cf4a7036af0b2069fff2f069731bc5353a09b8aa50` |

The same hashes are in `SHA256SUMS.txt`.

## Source and extraction

* Image: `nps-2009-domexusers.redacted.E01` to `.E03`. This is the redacted version, in which Microsoft executables were redacted. No `.evt` file is listed in the published redaction report.
* Image check: the MD5 calculated over the full 42,949,672,960 bytes of media matched the MD5 stored in the image, `ba9c78b5c2e6a024d3b2518572a1f33e`.
* Original location: `C:\WINDOWS\system32\config\`, in the NTFS partition at byte offset 32256.
* The files were read from the image with The Sleuth Kit and libewf through their Python bindings. No deleted `.evt` files were found.

| Image segment | SHA-256 |
|---|---|
| `.E01` | `cd774b24bccc8dc3a2eb72e8a76d379d2404967b4ee749db28c15cc8f7587e28` |
| `.E02` | `a207ae77a76a3835a046d55f5ff3d0e4926d302d644ae3457cad1a8e4057405d` |
| `.E03` | `e4fa35c66ada777bd0925b6f2c080ce23e52030b6f148b7925c8d8de722bd169` |

## Observations

* All five files have a valid `LfLe` header, format version 1.1, and none is marked dirty.
* For the three logs with records, a purpose-written reader and Windows 11's `Get-WinEvent` found the same number of records.
* `Get-WinEvent` could not open the two empty logs and returned an error, although their headers are valid.
* The computer name changes over time: `MACHINENAME`, `USER-7B73421FE5` and `REALISTIC_XP` all appear in `SysEvent.Evt`.

## Limitations

* Windows XP only. There is no Windows Server 2003 sample here.
* The Security log holds no records, so there are no logon or audit events.
* The records contain the scenario's made-up user details, including the email addresses of the test user `domexuser2`, as in the public image.
* Record contents were not checked with a separate forensic `.evt` parser.

## Documentation

* [Event Log File Format](https://learn.microsoft.com/en-us/windows/win32/eventlog/event-log-file-format)
* [Digital Corpora disk images](https://digitalcorpora.org/corpora/disk-images/)
* [NPS 2009 Domexusers on CFReDS](https://cfreds.nist.gov/all/DigitalCorpora/NPS2009Domexusers)

## Acknowledgments

* [Digital Corpora](https://digitalcorpora.org/), which publishes its original content under CC0 unless otherwise noted ([terms of use](https://digitalcorpora.org/about-digitalcorpora/terms-of-use/))
* Extracted by Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC
