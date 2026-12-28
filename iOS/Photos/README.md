# iOS Photos

## Description

This database stores information about the pictures and videos in the Photos app, such as dates, places, albums and recognized faces.

**Location:** `/private/var/mobile/Media/PhotoData/Photos.sqlite`

**For examiners:**

* **The main table changed its name.** It is `ZGENERICASSET` in the iOS 13.4.1 sample and `ZASSET` in the newer ones, so older queries may fail.
* Dates are seconds since January 1, 2001 (UTC).
* `ZTRASHEDSTATE` is 1 for items in Recently Deleted.
* A picture in the library was not always taken with this phone. It may have been saved from a message, an app or iCloud.
* The picture and video files are not part of these samples.
* Keep the `-wal` and `-shm` files with the database. New data may only be in the `-wal` file.

## Samples

| iOS version | Folder | Main table | Items | In Recently Deleted |
|---|---|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | `ZGENERICASSET` | 59 | 5 |
| Probably 14.3 | `iOS 14.1 - Hickman` | `ZASSET` | 131 | 3 |
| 15.0.2 | `iOS 15.0.2 - Magnet 2022 CTF` | `ZASSET` | 13 | 0 |

The numbers include the `-wal` files. The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [How Did That Photo Get on That iPhone?](https://www.msab.com/guides-whitepapers/forensic-dive-into-ios-photos-sqlite-database), by MSAB
* [iOS Photos.sqlite queries](https://github.com/ScottKjr3347/iOS_Local_PL_Photos.sqlite_Queries), by Scott Koenig
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP)

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) the iOS 13 and 14 samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the iOS 13 and 14 samples
* [Magnet Forensics](https://www.magnetforensics.com/), for the iOS 15.0.2 image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating that image
