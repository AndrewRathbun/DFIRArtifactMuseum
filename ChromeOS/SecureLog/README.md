# secure Log

## Description

This subfolder contains samples of `secure`, the log where Chrome OS records security messages such as `sudo` use.

**Location:** `/var/log/secure`. Older logs are named `secure.1`, `secure.2` and so on.

**For examiners:**

* It is similar to `auth.log` on [Ubuntu](../../Linux/AuthLog/README.md).
* Each line has a full date and time with the time zone.
* Look at who ran a command. System programs use `sudo` too, so an entry does not always mean a person ran something.

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `secure` | March 8 to April 5, 2021, 11 `sudo` commands |
| `secure.1` | March 4, 2021, 2 `sudo` commands |
| `secure.2` | February 28 to March 1, 2021, 2 `sudo` commands |
| `secure.3` | February 24, 2021, 1 `sudo` command |
| `secure.4` | February 22, 2021, 2 `sudo` commands |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The time zone changes from UTC to UTC-5 in `secure.4`, and to UTC-4 when daylight saving time starts in March.

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** these files were checked for passwords, email addresses and Wi-Fi details, and none were found.

## Documentation

* [Chrome OS logging](https://chromium.googlesource.com/chromiumos/docs/+/HEAD/logging.md)
* [sudo manual page](https://man7.org/linux/man-pages/man8/sudo.8.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
