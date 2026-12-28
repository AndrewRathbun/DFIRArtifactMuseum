# iOS iTunes Media Library

## Description

This database lists the music, videos, podcasts and other media in the iPhone's library.

**Location:** `/private/var/mobile/Media/iTunes_Control/iTunes/MediaLibrary.sqlitedb`

**For examiners:**

* The `item` table has one row for each media item. Titles are in `item_extra`, and album and artist names are in their own tables.
* `item_stats` holds play information, and `item_store` holds store information such as the purchase date.
* Dates are seconds since January 1, 2001 (UTC).
* The library can sync from an Apple account, so an item may never have been downloaded or played on this phone.
* Keep the `-wal` and `-shm` files with the database. New data may only be in the `-wal` file.

## Samples

| iOS version | Folder | Items |
|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 267 |
| Probably 14.3 | `iOS 14.1 - Hickman` | 630 |

The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP). Its [notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/mediaLibrary.py) explain the columns.

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
