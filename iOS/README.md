# DFIRArtifactMuseum
The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

# Acknowledgments

* Josh Hickman
    * Many iOS and Android artifacts come from his public images, which can be found [here](https://thebinaryhick.blog/public_images/)

## Known Issues

**The folders named "iOS 14.1" are probably from iOS 14.3.** This affects Address Book, Application Permissions, Health, iTunes Media Library, Photos and SMS_MMS.

* **Health and Photos** have data that was recorded on iOS 14.3, so they cannot come from a phone that was still on iOS 14.1.
* **The other four** do not record the iOS version. Their newest data is from February 2021, when the photos show that the phone was already on iOS 14.3. This assumes that all of the samples are from the same phone.
* **[Josh Hickman's post about the image](https://thebinaryhick.blog/2021/02/20/ios-14-macos-big-sur-lots-of-images)** is dated February 20, 2021, the same day as the newest data in the samples. It describes images of one iPhone SE, but calls the main image only "iOS 14", so the exact version is not confirmed.

The folders have not been renamed, because that would break existing links.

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
