# Android 13

## Description

This folder contains 22 SQLite databases from Josh Hickman's Android 13 image. They come from Android's device-encrypted storage, which can be used before the phone is unlocked.

**Location:** `/data/user_de/0/<app>/databases`

The folders keep the app names from the phone. For a list of every SQLite database found in the image, see [Android13SQLiteDBs.txt](../Android13SQLiteDBs.txt).

**For examiners:**

* Android uses this storage for data that apps need before the phone is unlocked. On phones with file-based encryption, it may be readable when most user data is not.
* `mmssms.db` has no messages in its `sms` table here. Its `raw` table has six rows, all marked as deleted. The main Android 13 messages are in [SMS_MMS](../SMS_MMS), which has the copy from `/data/data`.
* `calllog_shadow.db` is empty here. The main call log was left out of the museum for privacy. See [Call Logs](../Call%20Logs).
* Keep `bluetooth_db-wal` and `bluetooth_db-shm` with `bluetooth_db`. New data may only be in the `-wal` file.
* An empty database can still be useful for testing. A parser should report no results, not an error.

## Samples

All of the samples are in `JoshHickman`.

| Database | App | What it stores | Has data |
|---|---|---|---|
| `bluetooth_db` | `com.android.bluetooth` | Bluetooth devices known to the phone, and their settings | Yes |
| `btopp.db` | `com.android.bluetooth` | Files sent or received over Bluetooth | No |
| `cell_broadcasts_v13.db` | `com.android.cellbroadcastreceiver` | Cell broadcast alerts, such as emergency alerts | No |
| `blockednumbers.db` | `com.android.providers.blockednumber` | Blocked phone numbers | Yes |
| `calllog_shadow.db` | `com.android.providers.contacts` | Calls logged before the phone is unlocked | No |
| `carrierIdentification.db` | `com.android.providers.telephony` | Reference list used to identify mobile carriers | Yes |
| `CarrierInformation.db` | `com.android.providers.telephony` | Mobile carrier information | No |
| `HbpcdLookup.db` | `com.android.providers.telephony` | Reference list of mobile country and network codes | Yes |
| `mmssms.db` | `com.android.providers.telephony` | SMS and MMS messages | Yes |
| `battery_settings.db` | `com.android.settings` | Battery data from the Settings app | No |
| `homepage_cards.db` | `com.android.settings` | Cards shown in the Settings app | Yes |
| `slices_index.db` | `com.android.settings` | Index of items in the Settings app | Yes |
| `call_data_logs.db` | `com.google.android.apps.scone` | Call data from Google's Adaptive Connectivity Services | Yes |
| `com.google.modemservice` | `com.google.android.apps.scone` | A small list of names and times | Yes |
| `de_sms.db` | `com.google.android.apps.tycho` | Google Fi data used to find duplicate SMS messages | Yes |
| `cell_broadcasts_v13.db` | `com.google.android.cellbroadcastreceiver` | Cell broadcast alerts, such as emergency alerts | Yes |
| `cellbroadcasts.db` | `com.google.android.cellbroadcastservice` | Cell broadcast messages that the phone received | Yes |
| `alarms.db` | `com.google.android.deskclock` | Alarms from the Google Clock app | Yes |
| `com.google.android.gms.devicedoctor.db` | `com.google.android.gms` | Google Play services data about fixes made to the phone | Yes |
| `phenotype.db` | `com.google.android.gms` | Feature settings for Google Play services | Yes |
| `rmq.db` | `com.google.android.gms` | Message queue for Google Play services | No |
| `IpMemoryStore.db` | `com.google.android.networkstack` | Details of networks the phone has used | Yes |

"Has data" means that at least one table has rows, apart from Android's own `android_metadata` table.

The files were copied unchanged from `android_13_data.tar.gz`. The archive's SHA-256 matched the one in Josh Hickman's post:

```
aeb95fe9ed2dabefef786c3dc620b0cd92255476c7a9be01049cb05d995a39f9
```

The `-journal` files beside the databases were empty, so they are not included. Four other databases from this storage were left out:

* `telephony.db` has SIM card identifiers.
* `sulogs.db` is a log from the rooting tool.
* `vendor_configs.db` is empty.
* `superpacks.db` only tracks text-to-speech downloads.

The samples have not been compared with the [image's documentation](https://thebinaryhick.blog/wp-content/uploads/2022/12/android13-imagecreation.pdf). It says the image was made on December 5, 2022 with Magnet ACQUIRE 2.58.0.32373.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot), Android Developers
* [File-based encryption](https://source.android.com/docs/security/features/encryption/file-based), Android Open Source Project
* [Android 13 Image Now Available](https://thebinaryhick.blog/2022/12/07/android-13-image-now-available/), by Josh Hickman
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the samples
