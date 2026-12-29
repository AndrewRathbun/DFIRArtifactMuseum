# Android Wi-Fi Profiles

## Description

These files store the phone's saved Wi-Fi networks and its hotspot settings.

**Location:**

| File | Path |
|---|---|
| `WifiConfigStore.xml (Android 10)` | `/data/misc/wifi/WifiConfigStore.xml` |
| `softap.conf (Android 10)` | `/data/misc/wifi/softap.conf` |
| `WifiConfigStore.xml (Android 11 to 13)` | `/data/misc/apexdata/com.android.wifi/WifiConfigStore.xml` |
| `WifiConfigStoreSoftAp.xml (Android 11 to 13)` | `/data/misc/apexdata/com.android.wifi/WifiConfigStoreSoftAp.xml` |

**For examiners:**

* `WifiConfigStore.xml` can show the names of saved networks, their security settings and whether the phone ever connected to them.
* A saved network does not show when or where the phone connected.
* These files can contain Wi-Fi passwords in plain text. Remove them before you share files from a real phone.
* Hotspot settings are in `softap.conf` in Android 10, and in `WifiConfigStoreSoftAp.xml` from Android 11.

## Samples

| Android version | Folder | Saved networks |
|---|---|---|
| 10 | `Android 10 - Hickman` | None |
| 11 | `Android 11 - Hickman` | 1 |
| 12 | `Android 12 - Hickman` | 1 |
| 13 | `Android 13 - Hickman` | 4 |

Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Wi-Fi module](https://source.android.com/docs/core/ota/modular-system/wifi), Android Open Source Project
* [Wi-Fi file changes in Android 11](https://android.googlesource.com/platform/frameworks/base.git/+/android-13.0.0_r24/wifi/migration_samples/README.txt), Android Open Source Project
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
