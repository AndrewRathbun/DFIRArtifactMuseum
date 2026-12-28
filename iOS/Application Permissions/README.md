# iOS Application Permissions

## Description

iOS uses this database to remember which apps may use private data and features, such as the camera, microphone, photos and contacts. TCC stands for Transparency, Consent, and Control.

**Location:** `/private/var/mobile/Library/TCC/TCC.db`

**For examiners:**

* The `access` table has one row for each app and permission. The permission is in `service` and the app is in `client`.
* **The columns are not the same in every sample.** The iOS 13.4.1 sample uses `allowed` (0 is no, 1 is yes). The newer ones use `auth_value`, where 0 is usually read as not allowed, 2 as allowed and 3 as limited.
* `last_modified` is in seconds since 1970 (UTC). It shows when the row changed, not when the app used the permission.
* There are no rows for location access in these samples, so look for it in other files.
* Keep the `-wal` and `-shm` files with the database. In the iOS 13.4.1 and 15.0.2 samples, most rows are only in the `-wal` file.

## Samples

| iOS version | Folder | Rows without `-wal` | Rows with `-wal` |
|---|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 4 | 138 |
| Probably 14.3 | `iOS 14.1 - Hickman` | 109 | 154 |
| 15.0.2 | `iOS 15.0.2 - Magnet 2022 CTF` | 8 | 76 |

The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP)

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) the iOS 13 and 14 samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the iOS 13 and 14 samples
* [Magnet Forensics](https://www.magnetforensics.com/), for the iOS 15.0.2 image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating that image
