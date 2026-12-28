# dpkg.log

## Description

This subfolder contains samples of `dpkg.log`, a plain text log of every package change on Debian and Ubuntu.

**Location:** `/var/log/dpkg.log`. Older logs are named `dpkg.log.1`, `dpkg.log.2.gz` and so on.

**For examiners:**

* Each line has the date and time, the action, the package and its version.
* It also records packages installed directly with `dpkg`, which the [APT logs](../APT/README.md) can miss.
* It does not show which user made the change.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `dpkg.log` | 2022-02-12 23:13:44 | Feb 1 to 12, 2022 |
| `dpkg.log.1` | 2022-02-01 04:23:27 | Oct 12, 2021 to Jan 31, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times in the log are local time (`America/New_York`, UTC-5 on these dates). The October 2021 entries were not checked for time zone.
* Ubuntu was installed on December 26, 2021. The October 12, 2021 entries are older than that, and probably come from when the Ubuntu installer was built.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [dpkg manual page (Debian)](https://manpages.debian.org/stable/dpkg/dpkg.1.en.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
