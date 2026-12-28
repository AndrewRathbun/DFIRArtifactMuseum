# Power Manager Logs

## Description

This subfolder contains samples of the logs written by `powerd`, the program that manages power on Chrome OS.

**Location:** `/var/log/power_manager/`

**For examiners:**

* They can show battery level, charging, lid and screen activity, sleep and shutdown.
* A new file is made each time the program starts. The start date and time are in the file name.
* Times are written as `MMDD/HHMMSS`, with no year. The file name has the year.

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `powerd.20210404-225151` | Starts April 4, 2021 at 22:51:51 |
| `powerd.20210405-010844` | Starts April 5, 2021 at 01:08:44 |
| `powerd.20210405-011542` | Starts April 5, 2021 at 01:15:42 |
| `powerd.20210405-013633` | Starts April 5, 2021 at 01:36:33 |
| `powerd.20210405-034101` | Starts April 5, 2021 at 03:41:01 |
| `powerd.20210405-034124` | Starts April 5, 2021 at 03:41:24 |
| `powerd.20210405-034840` | Starts April 5, 2021 at 03:48:40 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Times are local time (UTC-4).

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** these files were checked for passwords, email addresses and Wi-Fi details, and none were found.

## Documentation

* [Power manager README](https://chromium.googlesource.com/chromiumos/platform2/+/HEAD/power_manager/README.md)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
