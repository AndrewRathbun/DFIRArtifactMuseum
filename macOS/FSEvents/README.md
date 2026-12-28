# macOS File System Events

## Description

This subfolder contains samples of FSEvents logs, where macOS records changes to files and folders.

**Location:** `/.fseventsd/` on each volume. On macOS 10.15 and later, the user's files are on the Data volume, at `/System/Volumes/Data/.fseventsd/`.

**For examiners:**

* They can show that a file or folder was created, changed, renamed or removed, even if it is now gone.
* Records have an event number but no time. The "last modified" time of each log file helps narrow down when an event happened.
* Several changes to one file can be joined into one record.
* The log files are gzip-compressed.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `0000000000005578` | 2021-04-05 20:07:14 | 2,730 records |
| `000000000000a849` | 2021-04-05 20:09:34 | 2,730 records |
| `000000000000dfa5` | 2021-04-05 20:10:34 | 2,730 records |
| `0000000000011bfc` | 2021-04-05 20:13:04 | 2,730 records |
| `0000000000014640` | 2021-04-05 20:14:04 | 2,730 records |
| `0000000000018f25` | 2021-04-05 21:07:08 | 2,730 records |
| `000000000001f817` | 2021-04-05 23:03:48 | 2,730 records |
| `0000000000025faf` | 2021-04-06 00:22:38 | 2,730 records |
| `000000000002b7f8` | 2021-04-06 01:42:38 | 2,730 records |
| `0000000000031753` | 2021-04-06 03:15:16 | 2,730 records |
| `0000000000038497` | 2021-04-06 05:03:36 | 2,730 records |
| `fseventsd-uuid` | 2021-04-05 20:04:50 | Volume ID |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The 11 logs have 30,030 records in the version 2 format.
* They cover only part of April 5 to 6, 2021, close to when the image was made.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** the person is made up for the CTF. The records contain file and folder names, but no file contents.

## Documentation

* [File System Events](https://developer.apple.com/documentation/coreservices/file_system_events)
* [Parser: FSEventsParser](https://github.com/dlcowen/FSEventsParser)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
