# Android SMS and MMS

## Description

This is Android's main database for SMS and MMS messages.

**Location:** `/data/data/com.android.providers.telephony/databases/mmssms.db`

**For examiners:**

* SMS messages are in the `sms` table. MMS messages are in `pdu`, with their text and files listed in `part` and their addresses in `addr`.
* **The dates use different units.** In these samples, `sms` dates are in milliseconds since 1970 and `pdu` dates are in seconds since 1970.
* MMS pictures and videos are saved as separate files. They are not in the database and are not part of these samples.
* Messages from chat apps are not stored here. For RCS messages, see [RCS_AndroidMessenges](../RCS_AndroidMessenges).

## Samples

| Android version | Folder | SMS (`sms`) | MMS (`pdu`) |
|---|---|---|---|
| 10 | `Android 10 - Hickman` | 24 | 7 |
| 11 | `Android 11 - Hickman` | 27 | 2 |
| 12 | `Android 12 - Hickman` | 32 | 3 |
| 13 | `Android 13 - Hickman` | 87 | 37 |

The `-journal` files in the Android 11, 12 and 13 folders are empty. Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Telephony](https://developer.android.com/reference/android/provider/Telephony), Android Developers
* [Android Messaging Forensics: SMS/MMS and Beyond](https://www.magnetforensics.com/blog/android-messaging-forensics-sms-mms-and-beyond/), by Magnet Forensics
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
