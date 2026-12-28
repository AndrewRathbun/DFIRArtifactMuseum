# macOS App Permissions (TCC)

## Description

This subfolder contains samples of the databases macOS uses to remember which programs may use private data and features. TCC stands for Transparency, Consent, and Control.

**Location:** `/Library/Application Support/com.apple.TCC/TCC.db` for the whole Mac, and `/Users/<user>/Library/Application Support/com.apple.TCC/TCC.db` for each user

**For examiners:**

* The `access` table has one row for each program and permission. The permission is in `service` and the program is in `client`.
* In `auth_value`, 0 is usually read as not allowed, 2 as allowed and 3 as limited.
* `last_modified` is in seconds since 1970 (UTC). It shows when the row changed, not when the program used the permission.
* Compare them with the [iOS version](../../iOS/Application%20Permissions/README.md), which works in a similar way.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `System/TCC.db` | 2021-03-19 21:32:10 | 4 rows for the whole Mac |
| `User/TCC.db` | 2021-02-22 04:33:18 | 11 rows for the user `eliflatt` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* **`/usr/libexec/sshd-keygen-wrapper` was given full disk access on March 19, 2021 at 21:32:11 UTC.** This setting lets people who connect over SSH read protected files.
* There were no `-wal` or `-shm` files next to these databases.
* The `System` and `User` folders were added here to keep the two files apart.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** these files were checked for passwords, email addresses, phone numbers and network addresses, and none were found.

## Documentation

* [SQLite file format](https://www.sqlite.org/fileformat2.html)
* [Parser: mac_apt](https://github.com/ydkhatri/mac_apt)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
