# Google Chrome

## Description

This subfolder contains samples from Google Chrome. Chrome keeps each profile's data in its own folder. Much of it is in SQLite databases with no file extension, such as `History`, `Cookies` and `Login Data`.

**Default location:** `C:\Users\%username%\AppData\Local\Google\Chrome\User Data\Default`

**For examiners:**

* Other profiles have their own folders next to `Default`, such as `Profile 1` and `Guest Profile`.
* Database layouts change between Chrome versions, so a parser may fail or miss data on a version it does not support.
* SQLite databases can have `-journal` or `-wal` files beside them. Collect these too.

## Samples

| Windows version | Folder | Contents |
|---|---|---|
| Windows 11 | `Win11/GuestProfile` | Guest Profile `Login Data` without the `date_last_used` column. See its README |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [User Data Directory (Chromium)](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/user_data_dir.md)
* Parsers: [Hindsight](https://github.com/RyanDFIR/hindsight) and [SQLECmd](https://github.com/EricZimmerman/SQLECmd)

## Acknowledgments

* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC, for the Guest Profile sample
