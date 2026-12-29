# iOS Call Logs

## Description

This database stores the iPhone's call history, including FaceTime calls.

**Location:** `/private/var/mobile/Library/CallHistoryDB/CallHistory.storedata`

**For examiners:**

* Calls are in the `ZCALLRECORD` table. `ZORIGINATED` is 1 for outgoing calls and 0 for incoming calls.
* `ZDATE` is in seconds since January 1, 2001 (UTC), and `ZDURATION` is in seconds.
* Calls from some other apps can also be listed. `ZSERVICE_PROVIDER` helps to show which app was used.
* For outgoing calls, `ZANSWERED` does not reliably show whether the other person answered.
* **Keep the `-wal` and `-shm` files with the database.** In the iOS 13.4.1 sample, every call is only in the `-wal` file. A tool that ignores it will show no calls.

## Samples

| iOS version | Folder | Calls without `-wal` | Calls with `-wal` |
|---|---|---|---|
| 13.4.1 | `iOS 13.4.1 - Hickman` | 0 | 37 |
| 14.3 | `iOS 14.3 - Hickman` | 23 | 25 |

This makes the iOS 13.4.1 sample a good test of whether a tool reads `-wal` files.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* LEAPP tool: Brignoni, A., & iLEAPP contributors. iLEAPP: iOS Logs, Events, And Plists Parser [Computer software]. https://github.com/abrignoni/iLEAPP. Its [notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/callHistory.py) explain the limits of each column.

## Acknowledgments

* Josh Hickman, who made the [public iOS images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
