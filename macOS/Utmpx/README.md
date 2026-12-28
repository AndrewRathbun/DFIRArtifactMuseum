# macOS utmpx

## Description

This subfolder contains samples of `utmpx`, a binary file that lists who is logged in.

**Location:** `/private/var/run/utmpx`

**For examiners:**

* It shows current logins, not past ones.
* Each record has the user, terminal, process ID and time. Times are in seconds since 1970 (UTC).
* On a running Mac, the `who` command shows much of the same information.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `utmpx` | 2021-04-05 20:08:26 | 4 records, April 5, 2021 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The records are a file header, a startup at 20:04:48 UTC, a login on the Mac's own screen at 20:07:07 UTC, and a Terminal window opened at 20:08:26 UTC. The user is `eliflatt`.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** these files were checked for passwords, email addresses, phone numbers and network addresses, and none were found.

## Documentation

* [getutxent manual page (FreeBSD)](https://man.freebsd.org/cgi/man.cgi?query=getutxent&sektion=3)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
