# Android 10

## Description

This folder contains 23 SQLite databases from Josh Hickman's Android 10 image. They appear to come from Android's device-encrypted storage, which can be used before the phone is unlocked.

**Location:** `/data/user_de/0/<app>/databases`

The folders keep the app names from the phone. For a list of every SQLite database found in the image, see [Android10SQLiteDBsCellebrite.txt](../Android10SQLiteDBsCellebrite.txt) and [Android10SQLiteDBsNonCellebrite.txt](../Android10SQLiteDBsNonCellebrite.txt).

**For examiners:**

* Android uses this storage for data that apps need before the phone is unlocked. On phones with file-based encryption, it may be readable when most user data is not.
* `mmssms.db` is empty here. The Android 10 messages are in [SMS_MMS](../SMS_MMS), which has the copy from `/data/data`.
* `calllog_shadow.db` is empty here. For the main call log, see [Call Logs](../Call%20Logs).
* `telephony.db` can show details of SIM cards that were used in the phone.
* `sulogs.db` belongs to Magisk, so it shows that Magisk, a tool for rooting phones, was on this phone.
* An empty database can still be useful for testing. A parser should report no results, not an error.
* **Keep the `-wal` and `-shm` files with the database.** `sulogs.db` has no tables without them. Work on a copy, because opening a database can merge its `-wal` file into it and delete the `-wal` file.

## Samples

All of the samples are in `JoshHickman`.

| Database | App | What it stores | Has data |
|---|---|---|---|
| `btopp.db` | `com.android.bluetooth` | Files sent or received over Bluetooth | No |
| `cell_broadcasts.db` | `com.android.cellbroadcastreceiver` | Cell broadcast alerts, such as emergency alerts | Yes |
| `blockednumbers.db` | `com.android.providers.blockednumber` | Blocked phone numbers | Yes |
| `calllog_shadow.db` | `com.android.providers.contacts` | Calls logged before the phone is unlocked | No |
| `carrierIdentification.db` | `com.android.providers.telephony` | Reference list used to identify mobile carriers | Yes |
| `CarrierInformation.db` | `com.android.providers.telephony` | Mobile carrier information | No |
| `cellbroadcasts.db` | `com.android.providers.telephony` | Cell broadcast alerts, such as emergency alerts | Yes |
| `HbpcdLookup.db` | `com.android.providers.telephony` | Reference list of mobile country and network codes | Yes |
| `mmssms.db` | `com.android.providers.telephony` | SMS and MMS messages | No |
| `telephony.db` | `com.android.providers.telephony` | SIM cards and mobile network settings | Yes |
| `battery_settings.db` | `com.android.settings` | Battery data from the Settings app | No |
| `homepage_cards.db` | `com.android.settings` | Cards shown in the Settings app | Yes |
| `slices_index.db` | `com.android.settings` | Index of items in the Settings app | Yes |
| `call_data_logs.db` | `com.google.android.apps.scone` | Call data from Google's Adaptive Connectivity Services | No |
| `de_sms.db` | `com.google.android.apps.tycho` | Google Fi data used to find duplicate SMS messages | Yes |
| `vendor_configs.db` | `com.google.android.carrier` | Settings for mobile carriers | No |
| `alarms.db` | `com.google.android.deskclock` | Alarms from the Google Clock app | Yes |
| `com.google.android.gms.devicedoctor.db` | `com.google.android.gms` | Google Play services data about fixes made to the phone | No |
| `phenotype.db` | `com.google.android.gms` | Feature settings for Google Play services | Yes |
| `rmq.db` | `com.google.android.gms` | Message queue for Google Play services | No |
| `IpMemoryStore.db` | `com.google.android.networkstack` | Details of networks the phone has used | Yes |
| `superpacks.db` | `com.google.android.tts` | Voice downloads for text-to-speech | Yes |
| `sulogs.db` | `com.topjohnwu.magisk` | Log for Magisk, a tool used to root the phone | Yes, only in the `-wal` file |

**What the `-wal` file adds**

Without its `-wal` file, `sulogs.db` opens with no tables. With it, the `logs` table has 4 root requests from Android's shell app (`com.android.shell`), dated January 29 to February 14, 2020 (UTC). The command each time is `/system/bin/sh`.

The `-wal` and `-shm` files were added in December 2026. They come from `Pixel 3.zip`, the non-Cellebrite extraction in the same image. The `sulogs.db` in that file is identical to the one here.

`mmssms.db`, `phenotype.db` and `rmq.db` exist in more than one place on the phone. The museum did not record which copy each one is, but the folder probably holds the ones from `/data/user_de/0`.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot), Android Developers
* [File-based encryption](https://source.android.com/docs/security/features/encryption/file-based), Android Open Source Project
* [Android 10 Image Now Available!](https://thebinaryhick.blog/2020/02/15/android-10-image-now-available/), by Josh Hickman
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Andrew Rathbun, who added the samples
