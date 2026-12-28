# macOS Install History

## Description

This subfolder contains samples of the files that record software installs and updates on macOS.

**Location:** `/private/var/log/install.log` and `/Library/Receipts/InstallHistory.plist`

**For examiners:**

* `InstallHistory.plist` is a short list with the date, name, version and program that did each install. Its dates are in UTC.
* `install.log` has far more detail, including update checks and errors.
* Apps that are copied into the Applications folder without an installer are not listed.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `install.log` | 2021-04-06 05:05:20 | 26,043 lines, February to April 6, 2021 |
| `InstallHistory.plist` | 2021-04-05 23:05:18 | 16 installs, February 11 to April 5, 2021 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* They show the updates to macOS 11.2 and then 11.2.1 on February 12, 2021 (UTC).
* **The time format changes in `install.log`.** Some lines have no time zone, and others use UTC-8, UTC-5 or UTC-4.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** the person is made up for the CTF. `install.log` includes the user name, private network addresses and a computer name based on a public address (`stu-21-155-171-184`). The addresses appear to belong to a college network and date from 2021. They were left in because removing them would change the evidence.

## Documentation

* [Parser: mac_apt](https://github.com/ydkhatri/mac_apt)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
