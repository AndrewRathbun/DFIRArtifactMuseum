# Android Contacts

## Description

This database stores the contacts on the phone, including contacts synced from accounts such as Google.

**Location:** `/data/data/com.android.providers.contacts/databases/contacts2.db`

**For examiners:**

* One person can have several rows in `raw_contacts`, one for each account or app. Android groups them into one row in `contacts`.
* Names, phone numbers and email addresses are in the `data` table. The `mimetypes` table shows what each row means.
* `deleted_contacts` records the ID and time of deleted contacts, but not their names or numbers.
* A contact may have been synced from an account, so it does not prove that someone typed it into this phone.

## Samples

| Android version | Folder | Rows in `raw_contacts` | Rows in `deleted_contacts` |
|---|---|---|---|
| 10 | `Android 10 - Hickman` | 10 | 9 |
| 11 | `Android 11 - Hickman` | 15 | 13 |
| 12 | `Android 12 - Hickman` | 15 | 3 |
| 13 | `Android 13 - Hickman` | 28 | 8 |

Each version folder has its own README with the original file paths.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [ContactsContract](https://developer.android.com/reference/android/provider/ContactsContract), Android Developers
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, who added the Android 13 samples
