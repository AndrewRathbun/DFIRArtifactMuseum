# iOS Safari

## Description

This database stores the websites visited in Safari.

**Location:** `/private/var/mobile/Library/Safari/History.db`

**For examiners:**

* `history_items` has one row for each address. `history_visits` has one row for each visit, with the time and page title.
* `visit_time` is in seconds since January 1, 2001 (UTC).
* A visit is not always a page the user chose to open. It can also be a redirect.
* A visit may have been made on another Apple device that uses the same iCloud account.
* Keep the `-wal` and `-shm` files with the database. New data may only be in the `-wal` file.

## Samples

| iOS version | Folder | Visits without `-wal` | Visits with `-wal` | Dates (UTC) |
|---|---|---|---|---|
| 15.0.2 | `iOS 15.0.2 - Magnet 2022 CTF` | 23 | 44 | January 15 to February 11, 2022 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The searches on February 11, 2022 are about what to do after being hacked. They are part of the CTF story.
* Nearly half of the visits, 21 of 44, are only in the `-wal` file.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* LEAPP tool: Brignoni, A., & iLEAPP contributors. iLEAPP: iOS Logs, Events, And Plists Parser [Computer software]. https://github.com/abrignoni/iLEAPP

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
