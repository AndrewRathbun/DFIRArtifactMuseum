# Android 9

## Description

This folder contains 13 SQLite databases from Josh Hickman's Android 9 image. They appear to come from Android's device-encrypted storage, which can be used before the phone is unlocked.

**Location:** `/data/user_de/0/<app>/databases`

The folders keep the app names from the phone. For a list of every SQLite database found in the image, see [Android9SQLiteDBs.txt](../Android9SQLiteDBs.txt).

**For examiners:**

* Android uses this storage for data that apps need before the phone is unlocked. On phones with file-based encryption, it may be readable when most user data is not.
* `mmssms.db` has no messages in its main tables here, only three rows in `raw`. The museum's file list shows another copy in `/data/data`, which is not in this folder.
* `calllog_shadow.db` is empty here. It is not the main call log, which is in `calllog.db`.
* `telephony.db` can show details of SIM cards that were used in the phone.
* An empty database can still be useful for testing. A parser should report no results, not an error.
* **Keep the `-wal` and `-shm` files with the database.** Six databases here have no tables without them. Work on a copy, because opening a database can merge its `-wal` file into it and delete the `-wal` file.

## Samples

All of the samples are in `JoshHickman`.

| Database | App | What it stores | Has data |
|---|---|---|---|
| `btopp.db` | `com.android.bluetooth` | Files sent or received over Bluetooth | Tables only, in the `-wal` file |
| `blockednumbers.db` | `com.android.providers.blockednumber` | Blocked phone numbers | No |
| `calllog_shadow.db` | `com.android.providers.contacts` | Calls logged before the phone is unlocked | No |
| `carrierIdentification.db` | `com.android.providers.telephony` | Reference list used to identify mobile carriers | Yes, only in the `-wal` file |
| `CarrierInformation.db` | `com.android.providers.telephony` | Mobile carrier information | Yes, only in the `-wal` file |
| `HbpcdLookup.db` | `com.android.providers.telephony` | Reference list of mobile country and network codes | Yes |
| `mmssms.db` | `com.android.providers.telephony` | SMS and MMS messages | Yes |
| `telephony.db` | `com.android.providers.telephony` | SIM cards and mobile network settings | Yes |
| `battery_settings.db` | `com.android.settings` | Battery data from the Settings app | No |
| `slices_index.db` | `com.android.settings` | Index of items in the Settings app | Yes, only in the `-wal` file |
| `modem_configs.db` | `com.google.android.carrier` | Modem settings for mobile carriers | Tables only, in the `-wal` file |
| `alarms.db` | `com.google.android.deskclock` | Alarms from the Google Clock app | Yes, only in the `-wal` file |
| `com.google.android.gms.devicedoctor.db` | `com.google.android.gms` | Google Play services data about fixes made to the phone | No |

**What the `-wal` files add**

Without its `-wal` file, each of these databases opens with no tables. With it:

| Database | Rows |
|---|---|
| `alarms.db` | 2 in `alarm_templates` (8:30 and 9:00, both turned off), 0 in `alarm_instances` |
| `btopp.db` | 0 in `btopp` |
| `carrierIdentification.db` | 1,671 in `carrier_id` |
| `CarrierInformation.db` | 1 in `carrier_key`, a public key |
| `modem_configs.db` | 0 in `ModemConfig` |
| `slices_index.db` | 30 in `slices_index` |

The image has no `-wal` files for the other seven databases, so none are missing here.

The `-wal` and `-shm` files were added in December 2026. They come from `Google Pixel 3.tar` in the same image, and its SHA-256 matches the one published with the image. The six databases in that file are identical to the ones here.

`mmssms.db` exists in more than one place on the phone. The museum did not record which copy this is, but the folder probably holds the ones from `/data/user_de/0`.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot), Android Developers
* [File-based encryption](https://source.android.com/docs/security/features/encryption/file-based), Android Open Source Project
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Andrew Rathbun, who added the samples
