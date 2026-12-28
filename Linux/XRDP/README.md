# xrdp Logs

## Description

This subfolder contains samples of the logs kept by `xrdp`, a program that lets people connect to a Linux desktop with Microsoft's Remote Desktop Protocol (RDP).

**Location:** `/var/log/xrdp.log` and `/var/log/xrdp-sesman.log`

**For examiners:**

* `xrdp.log` can show the address and computer name of the client, and whether the login failed.
* `xrdp-sesman.log` covers the part of `xrdp` that checks logins and starts sessions.
* Compare them with [auth.log](../AuthLog/README.md), which also records failed `xrdp` logins.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `xrdp.log` | 2022-02-16 03:47:33 | Feb 11 to 15, 2022 |
| `xrdp-sesman.log` | 2022-02-16 03:47:33 | Feb 11 to 15, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times in the log are local time (`America/New_York`, UTC-5 on these dates).
* **All 12 login attempts failed, and all came from the laptop itself.** The client addresses are `127.0.0.1` and `192.168.191.253`, the laptop's own ZeroTier address, and the client name is `rshell-lenovo`. This is not an example of a login from another computer.
* The user names that were tried are not in these logs. `auth.log` only says "user unknown".

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [xrdp project](https://github.com/neutrinolabs/xrdp)
* [xrdp.ini manual page (Debian)](https://manpages.debian.org/stable/xrdp/xrdp.ini.5.en.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
