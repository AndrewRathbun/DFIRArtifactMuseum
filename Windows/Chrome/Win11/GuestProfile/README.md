# Chrome Guest Profile - Login Data

## Description

A `Login Data` SQLite database from a Chromium Guest Profile whose `logins` table has no `date_last_used` column. It was generated for [issue #30](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/30), to help test parsers against the condition reported in [Hindsight issue #260](https://github.com/RyanDFIR/hindsight/issues/260).

| Item | Value |
|---|---|
| File | `Login Data` |
| Original location | `<User Data>\Guest Profile\Login Data` |
| Created by | Chromium 77.0.3865.0 (snapshot build 681077, Win_x64), guest session |
| Operating system | Windows 11 Home, 10.0.26300 |
| Session (UTC) | 2026-12-26 20:41:31 to 20:41:50 |
| Size | 22,528 bytes |
| SHA-256 | `53ba07b066622771da3a02619765321ba3b7429cc37a87ed8c3b15b0f2086c42` |
| `Login Data` schema version | 24 |
| Rows in `logins` and `stats` | 0 |

The file is an unmodified copy of what the browser wrote. The session used a new, empty user data folder, a login page served from `127.0.0.1` and made-up credentials.

## How it was generated

1. Start Chromium 77 with a new user data folder: `chrome.exe --user-data-dir=<new folder> --guest http://127.0.0.1:8765/login`
2. Submit the login form on the local test page, then close the browser.
3. Copy `Guest Profile\Login Data`. The empty (0 byte) `Login Data-journal` beside it is not included here.

The sessions that loaded the login page were also started with `--no-first-run`, `--no-default-browser-check`, `--disable-background-networking`, `--disable-sync`, `--disable-component-update` and `--host-resolver-rules="MAP * ~NOTFOUND , EXCLUDE 127.0.0.1"`. The blank-page Chrome 150 session below used the same options except `--host-resolver-rules`.

Chromium 77 is long out of support. Only run it against local test pages.

## Observations

* A copy of the whole user data folder was then opened as a guest in Chrome 150.0.7871.187. The Guest Profile's `Login Data` was unchanged (same SHA-256).
* As a control, the same steps with a regular profile gave a schema 24 database that Chrome 150 upgraded to schema 43, which has `date_last_used`.
* A guest session in a new user data folder with Chrome 150 did not create `Login Data` in `Guest Profile`. That session only opened a blank page.
* Hindsight 2026.01, run on a copy of the Guest Profile after it had been opened in Chrome 150, stopped with `sqlite3.OperationalError: no such column: date_last_used`. Hindsight 2026.11 completed on the same data.

## Limitations

* This shows one way a Guest Profile can hold a database without this column. It does not establish how the database in the original report came to exist.
* It was created by a Chromium snapshot build, not a Google Chrome release.
* There are no saved logins, so it does not test parsing of login records.
* Each step was run once, on one computer.

## Documentation

* [Chromium 78 `login_database.cc`](https://github.com/chromium/chromium/blob/78.0.3904.108/components/password_manager/core/browser/login_database.cc), where schema version 25 adds `date_last_used`
* [Chromium 77 `login_database.cc`](https://github.com/chromium/chromium/blob/77.0.3865.120/components/password_manager/core/browser/login_database.cc), schema version 24
* [Hindsight](https://github.com/RyanDFIR/hindsight)

## Acknowledgments

* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC
