# Android 7

## Description

This folder contains 8 SQLite databases from Josh Hickman's Android 7 image. They appear to come from Android's device-encrypted storage, which can be used before the phone is unlocked.

**Location:** `/data/user_de/0/<app>/databases`

The folders keep the app names from the phone. For a list of every SQLite database found in the image, see [Android7SQLiteDBs.txt](../Android7SQLiteDBs.txt).

**For examiners:**

* Android uses this storage for data that apps need before the phone is unlocked. On phones with file-based encryption, it may be readable when most user data is not.
* `mmssms.db` has SMS messages in this version. In the Android 9 to 12 samples, the copy in this storage has none.
* `calllog_shadow.db` is empty here. It is not the main call log, which is in `calllog.db`.
* `telephony.db` can show details of SIM cards that were used in the phone.
* An empty database can still be useful for testing. A parser should report no results, not an error.

## Samples

All of the samples are in `JoshHickman`.

| Database | App | What it stores | Has data |
|---|---|---|---|
| `btopp.db` | `com.android.bluetooth` | Files sent or received over Bluetooth | No |
| `blockednumbers.db` | `com.android.providers.blockednumber` | Blocked phone numbers | No |
| `calllog_shadow.db` | `com.android.providers.contacts` | Calls logged before the phone is unlocked | No |
| `HbpcdLookup.db` | `com.android.providers.telephony` | Reference list of mobile country and network codes | Yes |
| `mmssms.db` | `com.android.providers.telephony` | SMS and MMS messages | Yes |
| `telephony.db` | `com.android.providers.telephony` | SIM cards and mobile network settings | Yes |
| `search_index.db` | `com.android.settings` | Search index for the Settings app | Yes |
| `alarms.db` | `com.google.android.deskclock` | Alarms from the Google Clock app | Yes |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot), Android Developers
* [File-based encryption](https://source.android.com/docs/security/features/encryption/file-based), Android Open Source Project
* [Android 7 image](https://digitalcorpora.org/corpora/cell-phones/android-7), Digital Corpora
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Andrew Rathbun, who added the samples
