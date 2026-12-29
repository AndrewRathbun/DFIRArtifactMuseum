# DFIRArtifactMuseum
The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

# Acknowledgments

* Josh Hickman
    * Many iOS and Android artifacts come from his public images, which can be found [here](https://thebinaryhick.blog/public_images/)

## Josh Hickman iOS 14.3 image

All of the samples in the `iOS 14.3 - Hickman` folders come from this image. In December 2026, all 24 sample files were compared with the files in the image, and their SHA-256 hashes match.

| Detail | Value |
|---|---|
| Model | iPhone SE, 1st generation (`iPhone8,4`) |
| iOS version | 14.3 (18C66) |
| Time zone | `America/New_York` |
| Collected | February 20, 2021 (UTC), with Magnet ACQUIRE |
| Image file | `iOS 14-3 - Apple iPhone SE.tar` (21,048,975,360 bytes) |
| SHA-1 in the imaging log | `a019dd7d0308dc37e5a3cbddbba4e0435caa4e83` |
| Download and documentation | [Josh Hickman's post about the image](https://thebinaryhick.blog/2021/02/20/ios-14-macos-big-sur-lots-of-images) |

Only the parts of the image that were needed were downloaded, so the SHA-1 of the whole image was not checked.

**These folders used to have a different name.** Until December 2026, the folders in Address Book, Application Permissions, Health, iTunes Media Library, Photos and SMS_MMS were named `iOS 14.1 - Hickman`. The samples did not change, but older links to those folders no longer work.

## Magnet Forensics 2022 CTF iOS image

**Short description:** an iPhone image for the Magnet Forensics 2022 CTF, created by Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde.

**Long description:** a full file system extraction of an iPhone 8 running iOS 15.0.2, used by a made-up person called Patrick Bentley. Magnet Forensics made the image as a public service and provides it "as is", with no warranty. Their notice says the data may include malicious code. The full notice is on the [NIST CFReDS page](https://cfreds.nist.gov/search/author/MagnetForensics).

| Detail | Value |
|---|---|
| Model | iPhone 8 (`iPhone10,1`) |
| iOS version | 15.0.2 (19A404) |
| Time zone | `America/New_York` |
| Collected | February 14, 2022, with GrayKey |
| Download | `2022 CTF - iOS Full File System.zip` from [Digital Corpora](https://downloads.digitalcorpora.org/corpora/scenarios/magnet/) (4,711,962,945 bytes) |
| SHA-256 of the download | `f6bce77f357c504f9dea5bd00906d52c9bdb02604a543ec58688ba1907a7b5f7` |

The download matched the checksum (S3 ETag) published by its server. The samples were copied out of the extraction without changes.

Magnet Forensics gave permission to use their images in this project, as recorded in [issue 8](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/8). Calls and messages are not included because they contain phone numbers and an email address that may belong to real people. The contacts and media library databases are not included because they are empty.
