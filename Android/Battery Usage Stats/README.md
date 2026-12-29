# Android Battery Usage Stats

## Description

Android records battery use to show which apps and features use power. The records can also give clues about when the phone was active.

**Location:**

| File | Path |
|---|---|
| `batterystats.bin` | `/data/system/batterystats.bin` |
| `batterystats-checkin.bin` | `/data/system/batterystats-checkin.bin` |
| `batterystats-daily.xml` | `/data/system/batterystats-daily.xml` |
| `Batterystats.xml` | `/data/data/com.google.android.gms/shared_prefs/Batterystats.xml` |
| `BatterystatsDumpsysTask.gz` | `/data/data/com.google.android.gms/files/BatterystatsDumpsysTask.gz` |

**For examiners:**

* `batterystats-daily.xml` covers separate time periods. It lists battery level changes and app updates in each one.
* `BatterystatsDumpsysTask.gz` contains a text report. Its first line includes the Android build number, which helps to confirm the version.
* Battery use alone does not show that a person was using the phone. Apps also run in the background.
* The layout of the `.bin` files changes between Android versions, so a tool made for one version may not read another.

## Samples

| Android version | Folder | Build number | `batterystats-daily.xml` format |
|---|---|---|---|
| 10 | `Android 10 - Hickman` | QQ1A.200105.003 | Text |
| 11 | `Android 11 - Hickman` | RP1A.200720.009 | Text |
| 12 | `Android 12 - Hickman` | SP1A.210812.015 | Binary (ABX) |
| 13 | `Android 13 - Hickman` | TP1A.220624.014 | Binary (ABX) |

The build numbers were read from `BatterystatsDumpsysTask.gz`. Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Profile battery usage with Batterystats and Battery Historian](https://developer.android.com/topic/performance/power/setup-battery-historian), Android Developers
* [Android ABX: binary XML](https://www.cclsolutionsgroup.com/post/android-abx-binary-xml), by CCL Solutions Group
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP. It reads `batterystats-daily.xml`.

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
