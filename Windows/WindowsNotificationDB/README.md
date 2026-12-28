# Windows Notification Database

## Description

This subfolder contains samples of the Windows Notification Database. It holds notifications that apps sent to the user, such as pop-up messages and live tile updates. It is a SQLite database.

**Location:** `C:\Users\%username%\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db`

**For examiners:**

* It can hold the text of notifications, such as message previews, along with the app that sent them.
* Notifications expire and are removed, so it only covers a short period. Tile and badge notifications expire after three days by default.
* Collect the `-wal` and `-shm` files too, if there are any. The samples here have only the main file.
* The Windows 11 sample has a `TimedNotification` table that the Windows 10 sample does not.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10` |
| Windows 11 | `Win11` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows 10 Notifications research and scripts (kacos2000)](https://github.com/kacos2000/Win10/blob/master/Notifications/readme.md)
* Parser: [SQLECmd](https://github.com/EricZimmerman/SQLECmd), which has maps for this database

## Acknowledgments

* Andrew Rathbun, for the samples
