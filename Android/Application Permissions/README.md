# Android Application Permissions

## Description

These files record which apps are installed, which permissions they have, and when some permissions were last used.

**Location:**

| File | Path |
|---|---|
| `appops.xml` | `/data/system/appops.xml` |
| `packages.xml` | `/data/system/packages.xml` |
| `packages.list` | `/data/system/packages.list` |

**For examiners:**

* `appops.xml` can show when an app last used, or was refused, something sensitive such as the camera, microphone or location. It is not a full history.
* `packages.xml` lists installed apps with their install and update times, and which app installed them. The times are hexadecimal milliseconds since 1970 (UTC).
* In `packages.xml`, the `ft` value is a file time for the app's code. It is not the install time.
* A granted permission does not prove that the app used it.
* In Android 12 and 13, `appops.xml` and `packages.xml` use a binary format called ABX. They look like damaged text in a normal editor and must be converted first.

## Samples

| Android version | Folder | Format of the XML files |
|---|---|---|
| 10 | `Android 10 - Hickman` | Text |
| 11 | `Android 11 - Hickman` | Text |
| 12 | `Android 12 - Hickman` | Binary (ABX) |
| 13 | `Android 13 - Hickman` | Binary (ABX) |

Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [AppOpsManager](https://developer.android.com/reference/android/app/AppOpsManager), Android Developers
* [Permissions on Android](https://developer.android.com/guide/topics/permissions/overview), Android Developers
* [Android ABX: binary XML](https://www.cclsolutionsgroup.com/post/android-abx-binary-xml), by CCL Solutions Group
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
