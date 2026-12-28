# macOS system.log

## Description

This subfolder contains samples of `system.log`, a plain text log of messages from macOS and its programs.

**Location:** `/private/var/log/system.log`. Older logs are named `system.log.0.gz`, `system.log.1.gz` and so on.

**For examiners:**

* Since macOS 10.12, most messages go to the [unified log](https://developer.apple.com/documentation/os/logging) instead, so this file has much less detail than it used to.
* Each line has the month, day and local time, but no year or time zone.
* The computer name is on each line. It can change with the network the Mac is on.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `system.log` | 2021-04-06 05:14:20 | April 6, 2021 |
| `system.log.0.gz` | 2021-04-06 04:00:00 | April 5, 2021 |
| `system.log.1.gz` | 2021-04-05 04:00:00 | April 4, 2021 |
| `system.log.2.gz` | 2021-04-04 04:00:00 | April 3, 2021 |
| `system.log.3.gz` | 2021-04-03 04:00:00 | April 2, 2021 |
| `system.log.4.gz` | 2021-04-02 04:00:00 | April 1, 2021 |
| `system.log.5.gz` | 2021-04-01 04:00:00 | March 31, 2021 |
| `system.log.6.gz` | 2021-03-31 04:00:00 | March 30, 2021 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times are local time (UTC-4).
* The computer name changes between `Elis-Mac-mini` and names based on a network address, such as `stu-21-155-171-184`.
* `system.log.0.gz` has 8 lines about SSH. Compare them with the [audit logs](../AuditLogs/README.md).
* No unified logs are included, because none were found in the Mac's Data volume in the archive.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** the person is made up for the CTF. `system.log`, `system.log.0.gz` and `system.log.6.gz` include computer names based on public addresses. The addresses appear to belong to a college network and date from 2021. They were left in because removing them would change the evidence.

## Documentation

* [Apple unified logging](https://developer.apple.com/documentation/os/logging)
* [newsyslog manual page (FreeBSD)](https://man.freebsd.org/cgi/man.cgi?query=newsyslog&sektion=8)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
