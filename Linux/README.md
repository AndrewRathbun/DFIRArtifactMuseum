# DFIRArtifactMuseum
The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

## Help Wanted!

In this Linux section, if you have samples of any of the logs (yes, I know they're plain text files), please consider contributing sanitized copies of those files. Anything that's potentially forensically interesting, we need samples of!

## Samples

| Artifact | Folder |
|---|---|
| APT logs | [`APT`](APT/README.md) |
| `auth.log` | [`AuthLog`](AuthLog/README.md) |
| Bash history | [`BashHistory`](BashHistory/README.md) |
| `dpkg.log` | [`Dpkg`](Dpkg/README.md) |
| systemd journal | [`SystemdJournal`](SystemdJournal/README.md) |
| `wtmp` | [`Wtmp`](Wtmp/README.md) |
| xrdp logs | [`XRDP`](XRDP/README.md) |
| Practice logs written by an AI, not real samples | [`GeminiIntrusion`](GeminiIntrusion/README.md) |

## Magnet Forensics 2022 CTF Linux image

**Short description:** a Linux image for the Magnet Forensics 2022 CTF, created by Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde.

**Long description:** a full disk image of a Lenovo laptop running Ubuntu 21.10, with a user named `rafael`. It was used to set up a staged Log4j (Log4Shell) attack. Magnet Forensics made the image as a public service and provides it "as is", with no warranty. Their notice says the data may include malicious code. The full notice is on the [NIST CFReDS page](https://cfreds.nist.gov/search/author/MagnetForensics).

| Detail | Value |
|---|---|
| Computer name | `rshell-lenovo` |
| Time zone | `America/New_York` |
| Imaged | February 16, 2022 at 04:51:59 UTC, with Guymager 0.8.13-1 |
| Disk size | 120,034,123,776 bytes |
| MD5 of the disk, recorded in the image | `508eca5a6408e017f12210ac1e163216` |
| Download | `2022 CTF - Linux.7z` from [Digital Corpora](https://downloads.digitalcorpora.org/corpora/scenarios/magnet/) (14,552,740,705 bytes) |
| SHA-256 of the download | `3196b438c82fd9b021acc0704983944aa67e55fc86c8f9cfcfc28ea3b9415774` |

The whole image was read before the samples were taken, and its MD5 matched the recorded value. The samples were read directly from the disk image, without replaying the file system's own journal.

Magnet Forensics gave permission to use their images in this project, as recorded in [issue 8](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/8). The syslog and most kernel logs are not included because they contain details of a home network.
