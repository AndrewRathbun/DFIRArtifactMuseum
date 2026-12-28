# OneDrive Personal

## Description

This subfolder contains multiple versions of OneDrive's AppData directories. OneDrive uses this folder for its settings, logs, and records of the files it syncs.

**Location:** `C:\Users\%username%\AppData\Local\Microsoft\OneDrive`

| Folder or file | What it is |
|---|---|
| `settings\Personal\<UserCid>.dat` | Records of synced files and folders, in older versions |
| `settings\Personal\SyncEngineDatabase.db` | The same kind of records in newer versions, as a SQLite database |
| `logs\Personal` | Activity logs, with extensions such as `.odl`, `.odlgz`, `.odlsent` and `.aodl` |

**For examiners:**

* It can show files that are only stored in the cloud, not just those saved on the computer.
* The logs are binary files, so they need a parser.
* Names and paths in the logs are hidden. Older versions keep the original values in `ObfuscationStringMap.txt`. Since about April 2022, OneDrive encrypts them and uses a key file instead, so collect the whole folder.
* Work accounts use folders such as `Business1` instead of `Personal`.

## Samples

There are 529 zip files, one for each OneDrive version, from `17.3.6673.1011` to `24.219.1030.0001`. The file name is the version number. Use them to see how the files changed over time, or to test a parser against many versions.

In these samples, `<UserCid>.dat` files are in versions up to `23.216.1017.0001`, and `SyncEngineDatabase.db` is in versions from `23.038.0219.0001`. Some versions have both.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [All Things OneDrive](https://malwaremaloney.blogspot.com/p/all-things-onedrive.html), by the person who provided these samples
* [Reading OneDrive Logs](https://www.swiftforensics.com/2022/02/reading-onedrive-logs.html) and [Part 2](https://www.swiftforensics.com/2022/11/reading-onedrive-logs-part-2.html) (Yogesh Khatri)
* Parser: [OneDriveExplorer](https://github.com/Beercow/OneDriveExplorer)

## Acknowledgments

* Brian Maloney
    * [All Things OneDrive](https://malwaremaloney.blogspot.com/p/all-things-onedrive.html)
