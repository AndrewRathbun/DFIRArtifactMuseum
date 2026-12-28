# wtmp

## Description

This subfolder contains samples of `wtmp`, a binary log of logins, logouts, startups and shutdowns.

**Location:** `/var/log/wtmp`

**For examiners:**

* It can show who logged in, on which terminal, from where, and when.
* To read it, run `last -f wtmp`. `utmpdump wtmp` shows every record.
* Times are stored in UTC. Tools may show them in the time zone of the computer you are using.
* Failed logins are not kept here. They are in `btmp`, which was empty on this laptop.
* Some newer Linux versions no longer use this file.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `wtmp` | 2022-02-16 03:47:32 | Dec 26, 2021 to Feb 14, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The file holds 60 records of 384 bytes.
* The last two records are empty (all NUL bytes). The file was last modified on February 16, but its last readable record is from February 14.
* Not every startup has a matching shutdown record.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [utmp and wtmp manual page](https://man7.org/linux/man-pages/man5/utmp.5.html)
* [last manual page](https://man7.org/linux/man-pages/man1/last.1.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
