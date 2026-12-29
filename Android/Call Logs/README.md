# Android Call Logs

## Description

These databases store the phone's call history, and data used by the Google Phone app.

**Location:**

| File | Path |
|---|---|
| `calllog.db` | `/data/data/com.android.providers.contacts/databases/calllog.db` |
| `dialer.db` | `/data/data/com.google.android.dialer/databases/dialer.db` |

**For examiners:**

* The `calls` table in `calllog.db` stores the number, date, length and type of each call. Dates are milliseconds since 1970 (UTC).
* Common types are 1 (incoming), 2 (outgoing), 3 (missed), 4 (voicemail) and 5 (rejected).
* `dialer.db` supports number search in the Google Phone app. It is not a call history.
* Users can delete calls, and other calling apps may keep their own records. A call that is not listed may still have happened.

## Samples

| Android version | Folder | Calls in `calllog.db` |
|---|---|---|
| 10 | `Android 10 - Hickman` | 14 |
| 11 | `Android 11 - Hickman` | 14 |
| 12 | `Android 12 - Hickman` | 30 |
| 13 | `Android 13 - Hickman` | Not included |

The `-journal` files in the Android 11, 12 and 13 folders are empty. Each version folder has its own README with the original file paths.

The Android 13 folder has only `dialer.db`. `calllog.db` was left out for privacy.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [CallLog.Calls](https://developer.android.com/reference/android/provider/CallLog.Calls), Android Developers
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
