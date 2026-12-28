# auth.log

## Description

This subfolder contains samples of `auth.log`, the plain text log where Debian and Ubuntu record logins and other security events.

**Location:** `/var/log/auth.log`. Older logs are named `auth.log.1`, `auth.log.2.gz` and so on.

**For examiners:**

* It can show logins, failed logins, commands run with `sudo`, and new users and groups.
* Each line has the month, day and time, but no year. Use other evidence, such as file times or `wtmp`, to confirm the year.
* Collect the older logs too. The newest file may cover only a few hours or days.
* Times are normally in the computer's local time zone, so check `/etc/timezone` or `/etc/localtime`.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `auth.log` | 2022-02-16 03:47:33 | Feb 14, 2022 |
| `auth.log.1` | 2022-02-14 21:30:14 | Feb 6 to 14, 2022 |
| `auth.log.2.gz` | 2022-02-06 04:30:01 | Feb 2 to 5, 2022 |
| `auth.log.3.gz` | 2022-02-02 04:30:01 | Jan 26 to Feb 1, 2022 |
| `auth.log.4.gz` | 2022-01-06 08:36:37 | Dec 26, 2021 to Jan 6, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times in the log are local time (`America/New_York`, UTC-5 on these dates).
* The logs show 3 failed logins at the desktop, 3 failed `sudo` attempts and 12 failed `xrdp` logins. The `xrdp` attempts came from the laptop itself. See [XRDP](../XRDP/README.md).
* `auth.log.1` includes `sudo` commands that started Metasploit as part of the staged attack.
* `auth.log` has two runs of empty (NUL) bytes: 469 bytes at offset 707 and 101 bytes at offset 3995. The entries just before each run show the laptop powering down. The cause is not confirmed. Some tools may treat this file as binary.
* `auth.log` was last modified on February 16, but its last readable entry is from February 14.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [rsyslog.conf manual page (Debian)](https://manpages.debian.org/stable/rsyslog/rsyslog.conf.5.en.html)
* [pam_unix manual page](https://man7.org/linux/man-pages/man8/pam_unix.8.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
