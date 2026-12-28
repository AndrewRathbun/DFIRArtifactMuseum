# iOS Health

## Description

These databases store Apple Health data, such as steps, heart rate, sleep and workouts. The data can come from the iPhone, an Apple Watch or other apps and devices.

**Location:**

| File | Path |
|---|---|
| `healthdb_secure.sqlite` | `/private/var/mobile/Library/Health/healthdb_secure.sqlite` |
| `healthdb.sqlite` | `/private/var/mobile/Library/Health/healthdb.sqlite` |

**For examiners:**

* The measurements are in `healthdb_secure.sqlite`. `healthdb.sqlite` has details about the apps and devices that supplied them.
* Dates in the `samples` table are seconds since January 1, 2001 (UTC).
* Check the source of each entry. People and apps can add data by hand, and data can sync from another device.
* The `data_provenances` table records details such as the device type and software build, which can show the iOS version at the time.
* Keep the `-wal` and `-shm` files with the database. New data may only be in the `-wal` file.

## Samples

| iOS version | Folder | Entries in `samples` | Workouts |
|---|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 48,950 | 6 |
| Probably 14.3 | `iOS 14.1 - Hickman` | 146,482 | 12 |
| 15.0.2 | `iOS 15.0.2 - Magnet 2022 CTF` | 688 | 0 |

The numbers include the `-wal` files. The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [HealthKit](https://developer.apple.com/documentation/healthkit), Apple Developer
* [The Provenance of Apple Health Data: A Timeline of Update History](https://dfrws.org/presentation/the-provenance-of-apple-health-data-a-timeline-of-update-history/), by Luke Jennings, Matthew Sorell and Hugo G. Espinosa (DFRWS)
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP)

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) the iOS 13 and 14 samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the iOS 13 and 14 samples
* [Magnet Forensics](https://www.magnetforensics.com/), for the iOS 15.0.2 image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating that image
