# APT Logs

## Description

This subfolder contains samples of the logs kept by APT, the tool that installs and removes software on Debian and Ubuntu.

**Location:** `/var/log/apt`

**For examiners:**

* `history.log` lists what was installed, upgraded or removed, the command used and often the user who asked for it.
* `term.log` holds the text that was shown on screen during each change.
* They can help show when a tool was added. Software installed in other ways, such as Snap packages or downloads, is not listed.
* Compare them with [dpkg.log](../Dpkg/README.md), which lists each step.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `history.log` | 2022-02-12 23:13:44 | Feb 1 to 12, 2022 |
| `history.log.1.gz` | 2022-02-01 04:23:27 | Oct 12, 2021 to Jan 31, 2022 |
| `term.log` | 2022-02-12 23:13:44 | Feb 1 to 12, 2022 |
| `term.log.1.gz` | 2022-02-01 04:23:27 | Dec 26, 2021 to Jan 31, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times in the log are local time (`America/New_York`, UTC-5 on these dates). The October 2021 entries were not checked for time zone.
* Ubuntu was installed on December 26, 2021. The October 12, 2021 entries are older than that, and probably come from when the Ubuntu installer was built.
* Software added by the user includes Wireshark, PostgreSQL, `xrdp`, Maven and Java 8.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [apt manual page (Debian)](https://manpages.debian.org/stable/apt/apt.8.en.html)
* [apt.conf manual page (Debian)](https://manpages.debian.org/stable/apt/apt.conf.5.en.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
