# macOS Audit Logs

## Description

This subfolder contains samples of the OpenBSM audit logs, which macOS uses to record logins and other security events.

**Location:** `/private/var/audit/`

**For examiners:**

* They can show logins, failed logins, SSH source addresses, and requests for administrator rights.
* To read a file on a Mac, run `praudit -x <file>`.
* The file name has the start time in UTC. It normally has the end time too.
* A name ending in `not_terminated` means the log was still in use. `crash_recovery` means it was not closed normally, for example after a sudden restart.
* Newer versions of macOS no longer turn this logging on by default.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `20210211015502.crash_recovery` | 2021-02-11 02:58:38 | February 11, 2021, 01:55 to 02:58 |
| `20210212002755.crash_recovery` | 2021-02-12 00:58:04 | February 12, 2021, 00:27 to 00:58 |
| `20210212011449.crash_recovery` | 2021-02-12 01:53:02 | February 12, 2021, 00:57 to 01:53 |
| `20210212015706.crash_recovery` | 2021-02-12 02:09:08 | February 12, 2021, 01:57 to 02:09 |
| `20210212035924.crash_recovery` | 2021-02-12 04:39:48 | February 12, 2021, 03:59 to 04:39 |
| `20210222035317.crash_recovery` | 2021-02-22 04:40:58 | February 22, 2021, 03:52 to 04:40 |
| `20210307045233.crash_recovery` | 2021-03-07 06:46:44 | March 7, 2021, 04:52 to 06:46 |
| `20210319212601.crash_recovery` | 2021-04-05 06:28:42 | March 19 to April 5, 2021, **12 SSH login records** |
| `20210405200450.not_terminated` | 2021-04-06 01:54:32 | April 5 to 6, 2021, **8 SSH login records** |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times in the table are UTC.
* **There are 20 SSH login records: 18 successful and 2 failed.** All are for the user `eliflatt`. The failed logins were on March 25, 2021 at 01:57:01 and 01:57:36 UTC, followed by a successful one at 01:58:18.
* One SSH connection can create more than one record, so 18 records do not mean 18 separate sessions.
* The logins came from `184.171.155.71` (7 records), `184.171.149.230` (5) and `184.171.149.138` (8).
* The logins on April 5, 2021 may be from the people who collected the image. This is not confirmed.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** the person is made up for the CTF. The logs include their test email address and the three addresses above. The addresses appear to belong to a college network and date from 2021. They were left in because removing them would change the evidence.

## Documentation

* [auditd manual page (FreeBSD)](https://man.freebsd.org/cgi/man.cgi?query=auditd&sektion=8)
* [praudit manual page (FreeBSD)](https://man.freebsd.org/cgi/man.cgi?query=praudit&sektion=1)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
