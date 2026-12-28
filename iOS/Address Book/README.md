# iOS Address Book

## Description

This database stores the contacts on an iPhone.

**Location:** `/private/var/mobile/Library/AddressBook/AddressBook.sqlitedb`

**For examiners:**

* Names are in the `ABPerson` table. Phone numbers, email addresses and similar details are in `ABMultiValue`.
* Dates are seconds since January 1, 2001 (UTC).
* Many contacts can share the same creation date, for example after a sync. The date may not show when a person added the contact.
* Contact photos are kept in a separate database, `AddressBookImages.sqlitedb`, which is not part of these samples.
* Keep the `-wal` and `-shm` files with the database. New data may only be in the `-wal` file.

## Samples

| iOS version | Folder | Contacts in `ABPerson` |
|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 2 |
| Probably 14.3 | `iOS 14.1 - Hickman` | 4 |

The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP). Its [notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/addressBook.py) explain the number codes in `ABMultiValue`.

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
