# ChromeOS

This folder contains artifacts from Chromebooks and other devices that run Chrome OS.

## Samples

| Artifact | Folder |
|---|---|
| Chrome browser history, bookmarks and related data | [`Chrome`](Chrome/README.md) |
| crosh command history | [`CroshHistory`](CroshHistory/README.md) |
| Firmware event log | [`EventLog`](EventLog/README.md) |
| Power manager logs | [`PowerManager`](PowerManager/README.md) |
| `secure` log | [`SecureLog`](SecureLog/README.md) |
| Update engine logs | [`UpdateEngine`](UpdateEngine/README.md) |

## Magnet Forensics 2021 CTF Chromebook image

**Short description:** a Chromebook image for the Magnet Forensics 2021 CTF, created by Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde.

**Long description:** a copy of the files from a Chromebook running Chrome OS 76, used by a made-up person called Eli Flatt. The user's files had already been decrypted. Magnet Forensics made the image as a public service and provides it "as is", with no warranty. Their notice says the data may include malicious code. The full notice is on the [NIST CFReDS page](https://cfreds.nist.gov/search/author/MagnetForensics).

| Detail | Value |
|---|---|
| Chrome OS version | 12239.92.0 (Chrome 76), stable channel |
| Board name | `glimmer` |
| Time zone | UTC-5, then UTC-4 from March 14, 2021 |
| Download | `2021 CTF - Chromebook.tgz` from [Digital Corpora](https://downloads.digitalcorpora.org/corpora/scenarios/magnet/) (408,901,035 bytes) |
| SHA-256 of the download | `67211e1aebd876a677a1298e5b08746790b22c83a3ed6605308276aab94b3c2c` |

The download matched the checksum (S3 ETag) published by its server. The image does not include a hash of the original Chromebook, so the copy could not be compared with the device.

Magnet Forensics gave permission to use their images in this project, as recorded in [issue 8](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/8). The network and general system logs are not included because they contain details of real Wi-Fi networks.
