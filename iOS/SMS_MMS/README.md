# iOS Messages (SMS, MMS and iMessage)

## Description

This database stores messages from the Messages app, including iMessage.

**Location:** `/private/var/mobile/Library/SMS/sms.db`

**For examiners:**

* Messages are in `message`, contacts are in `handle`, and conversations are in `chat`. Tables with `join` in their name connect them.
* In these samples, `message.date` is in nanoseconds since January 1, 2001 (UTC). Some older versions of iOS used seconds.
* The `service` column shows whether a message was SMS or iMessage.
* Attached files are kept outside the database and are not part of these samples.
* iMessages can sync between devices, so a message may have been sent or read on a different device.
* Keep the `-wal` and `-shm` files with the database. New messages may only be in the `-wal` file.

## Samples

| iOS version | Folder | Messages without `-wal` | Messages with `-wal` |
|---|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 44 | 48 |
| Probably 14.3 | `iOS 14.1 - Hickman` | 104 | 106 |

The folder named iOS 14.1 is probably from iOS 14.3. See the [iOS README](../README.md) for details.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* Parser: [iLEAPP](https://github.com/abrignoni/iLEAPP)

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
