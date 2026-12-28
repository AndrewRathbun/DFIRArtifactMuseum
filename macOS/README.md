# DFIRArtifactMuseum

The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

## macOS Artifacs

If you have any macOS artifacts laying around that you'd be willing to share, PLEASE let me know and we'll get them in here!

## Samples

| Artifact | Folder |
|---|---|
| App permissions (TCC) | [`TCC`](TCC/README.md) |
| Audit logs, including SSH logins | [`AuditLogs`](AuditLogs/README.md) |
| File system events | [`FSEvents`](FSEvents/README.md) |
| Install history | [`InstallHistory`](InstallHistory/README.md) |
| `system.log` | [`SystemLog`](SystemLog/README.md) |
| `utmpx` | [`Utmpx`](Utmpx/README.md) |
| zsh history | [`ZshHistory`](ZshHistory/README.md) |

## Magnet Forensics 2021 CTF macOS image

**Short description:** a Mac image for the Magnet Forensics 2021 CTF, created by Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde.

**Long description:** a copy of the files from a Mac mini running macOS Big Sur, used by a made-up person called Eli Flatt. Magnet Forensics made the image as a public service and provides it "as is", with no warranty. Their notice says the data may include malicious code. The full notice is on the [NIST CFReDS page](https://cfreds.nist.gov/search/author/MagnetForensics).

| Detail | Value |
|---|---|
| Computer name | `Elis-Mac-mini` |
| macOS version | 11.2.1 (20D74) |
| Time zone | `America/New_York` |
| Newest sample | last modified on April 6, 2021 at 05:14:20 UTC |
| Download | `2021 CTF - MacOS.zip` from [Digital Corpora](https://downloads.digitalcorpora.org/corpora/scenarios/magnet/) (81,139,010,088 bytes) |
| Archive ETag | `8e93722395134de4c6d8756adec54af4-9673` |

**Only the needed files were downloaded, not the whole archive.** Each one matched the CRC-32 checksum stored in the archive. The archive as a whole was not checked or hashed.

The image's `SystemVersion.plist` says 10.16, which macOS 11 reports to some older programs. The build number and `InstallHistory.plist` show that it is 11.2.1.

Magnet Forensics gave permission to use their images in this project, as recorded in [issue 8](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/8). Safari history, app usage data and the daily maintenance log are not included because they contain a sign-in token, phone numbers or network hardware addresses. Messages, calls, contacts and Wi-Fi logs were not checked and are not included.
