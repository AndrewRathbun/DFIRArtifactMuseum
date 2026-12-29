# Android Installed Applications

## Description

These databases belong to the Google Play Store and Google Play services. They record apps linked to the phone and its Google accounts.

**Location:**

| File | Path |
|---|---|
| `localappstate.db` | `/data/data/com.android.vending/databases/localappstate.db` |
| `library.db` | `/data/data/com.android.vending/databases/library.db` |
| `gass.db` | `/data/data/com.google.android.gms/databases/gass.db` |

**For examiners:**

* `localappstate.db` can show an app's name, account, first download time and last update time.
* `library.db` lists items owned by a Google account. This follows the account, so an item may never have been installed on this phone.
* `gass.db` lists app package names with version codes and SHA-256 hashes, which can help to identify an exact app version.
* None of these files proves that an app is still installed. Compare them with `packages.xml` in [Application Permissions](../Application%20Permissions).

## Samples

| Android version | Folder | `localappstate.db` | `library.db` | `gass.db` |
|---|---|---|---|---|
| 10 | `Android 10 - Hickman` | 94 | 116 | 87 |
| 11 | `Android 11 - Hickman` | 100 | 165 | 105 |
| 12 | `Android 12 - Hickman` | 149 | 207 | 135 |
| 13 | `Android 13 - Hickman` | 154 | 237 | 158 |

The numbers are rows in the `appstate`, `ownership` and `app_info` tables. The `-journal` files are empty. Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP. Its notes on [localappstate.db](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/installedappsVending.py), [library.db](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/installedappsLibrary.py) and [gass.db](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/installedappsGass.py) explain what each one can and cannot show.

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
