# Update Engine Logs

## Description

This subfolder contains samples of the logs written by `update_engine`, the program that updates Chrome OS.

**Location:** `/var/log/update_engine/`

**For examiners:**

* They can show update checks, the release channel and errors.
* A new file is made each time the program starts. The start date and time are in the file name.
* Times are written as `MMDD/HHMMSS`, with no year. The file name has the year.

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `update_engine.20210404-225155` | Starts April 4, 2021 at 22:51:55 |
| `update_engine.20210405-010848` | Starts April 5, 2021 at 01:08:48 |
| `update_engine.20210405-011546` | Starts April 5, 2021 at 01:15:46 |
| `update_engine.20210405-013637` | Starts April 5, 2021 at 01:36:37 |
| `update_engine.20210405-034105` | Starts April 5, 2021 at 03:41:05 |
| `update_engine.20210405-034128` | Starts April 5, 2021 at 03:41:28 |
| `update_engine.20210405-034844` | Starts April 5, 2021 at 03:48:44 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times are local time (UTC-4).
* The Chromebook was on the stable channel.

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** these files were checked for passwords, email addresses and Wi-Fi details, and none were found.

## Documentation

* [update_engine README](https://chromium.googlesource.com/aosp/platform/system/update_engine/+/HEAD/README.md)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
