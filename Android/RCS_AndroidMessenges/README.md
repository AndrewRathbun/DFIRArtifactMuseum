# Google Messages (RCS, SMS and MMS)

## Description

This database belongs to the Google Messages app, which used to be called Android Messages. It stores SMS, MMS and RCS messages. RCS is a newer type of message that can be sent over the internet.

**Location:** `/data/data/com.google.android.apps.messaging/databases/bugle_db`

**For examiners:**

* The `messages`, `parts`, `participants` and `conversations` tables are the main places to start. Message text is in `parts`.
* RCS messages may be missing from `mmssms.db`, so check both databases.
* Keep `bugle_db-wal` and `bugle_db-shm` with the database. New data may only be in the `-wal` file.
* The database layout changes often, so check that your tool supports the app version.

## Samples

| Android version | Folder | Messages without `-wal` | Messages with `-wal` |
|---|---|---|---|
| 10 | `Android 10 - Hickman` | 35 | 36 |
| 11 | `Android 11 - Hickman` | 28 | 28 |
| 12 | `Android 12 - Hickman` | 53 | 53 |
| 13 | `Android 13 - Hickman` | 192 | 192 |

Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Android Messaging Forensics: SMS/MMS and Beyond](https://www.magnetforensics.com/blog/android-messaging-forensics-sms-mms-and-beyond/), by Magnet Forensics
* [Turn on RCS chats in Google Messages](https://support.google.com/messages/answer/7189714), Google
* [SQLite write-ahead logging](https://www.sqlite.org/wal.html)
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
