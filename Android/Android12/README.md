# Android 12

## Description

This folder contains 19 SQLite databases from Josh Hickman's Android 12 image. They appear to come from Android's device-encrypted storage, which can be used before the phone is unlocked.

**Location:** `/data/user_de/0/<app>/databases`

The folders keep the app names from the phone. For a list of every SQLite database found in the image, see [Android12SQLiteDBs.txt](../Android12SQLiteDBs.txt).

**For examiners:**

* Android uses this storage for data that apps need before the phone is unlocked. On phones with file-based encryption, it may be readable when most user data is not.
* `mmssms.db` is empty here. The Android 12 messages are in [SMS_MMS](../SMS_MMS), which has the copy from `/data/data`.
* `calllog_shadow.db` is empty here. For the main call log, see [Call Logs](../Call%20Logs).
* An empty database can still be useful for testing. A parser should report no results, not an error.

## Samples

All of the samples are in `JoshHickman`.

| Database | App | What it stores | Has data |
|---|---|---|---|
| `btopp.db` | `com.android.bluetooth` | Files sent or received over Bluetooth | No |
| `cell_broadcasts_v13.db` | `com.android.cellbroadcastreceiver` | Cell broadcast alerts, such as emergency alerts | No |
| `blockednumbers.db` | `com.android.providers.blockednumber` | Blocked phone numbers | No |
| `calllog_shadow.db` | `com.android.providers.contacts` | Calls logged before the phone is unlocked | No |
| `carrierIdentification.db` | `com.android.providers.telephony` | Reference list used to identify mobile carriers | Yes |
| `CarrierInformation.db` | `com.android.providers.telephony` | Mobile carrier information | No |
| `HbpcdLookup.db` | `com.android.providers.telephony` | Reference list of mobile country and network codes | Yes |
| `mmssms.db` | `com.android.providers.telephony` | SMS and MMS messages | No |
| `battery_settings.db` | `com.android.settings` | Battery data from the Settings app | No |
| `homepage_cards.db` | `com.android.settings` | Cards shown in the Settings app | Yes |
| `slices_index.db` | `com.android.settings` | Index of items in the Settings app | Yes |
| `call_data_logs.db` | `com.google.android.apps.scone` | Call data from Google's Adaptive Connectivity Services | Yes |
| `de_sms.db` | `com.google.android.apps.tycho` | Google Fi data used to find duplicate SMS messages | Yes |
| `cell_broadcasts_v13.db` | `com.google.android.cellbroadcastreceiver` | Cell broadcast alerts, such as emergency alerts | No |
| `alarms.db` | `com.google.android.deskclock` | Alarms from the Google Clock app | Yes |
| `com.google.android.gms.devicedoctor.db` | `com.google.android.gms` | Google Play services data about fixes made to the phone | Yes |
| `phenotype.db` | `com.google.android.gms` | Feature settings for Google Play services | Yes |
| `rmq.db` | `com.google.android.gms` | Message queue for Google Play services | No |
| `IpMemoryStore.db` | `com.google.android.networkstack` | Details of networks the phone has used | Yes |

`mmssms.db`, `phenotype.db` and `rmq.db` exist in more than one place on the phone. The museum did not record which copy each one is, but the folder probably holds the ones from `/data/user_de/0`.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot), Android Developers
* [File-based encryption](https://source.android.com/docs/security/features/encryption/file-based), Android Open Source Project
* [Android 12 Image Now Available!](https://thebinaryhick.blog/2021/12/17/android-12-image-now-available/), by Josh Hickman
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Andrew Rathbun, who added the samples
