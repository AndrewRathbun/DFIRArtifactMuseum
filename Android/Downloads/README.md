# Android Downloads

## Description

This database stores files requested through Android's download manager, which many apps use to download files.

**Location:** `/data/data/com.android.providers.downloads/databases/downloads.db`

**For examiners:**

* The `downloads` table can show the web address, the saved file path, the size, the status and the app that asked for the download.
* `lastmod` is the last time the download's status changed. It is not always the time the download finished.
* A row does not prove that the file was saved or opened. Check the status, and look for the file.
* Some apps download files without the download manager, so their downloads will not be listed here.

## Samples

| Android version | Folder | Rows in `downloads` |
|---|---|---|
| 10 | `Android 10 - Hickman` | 4 |
| 11 | `Android 11 - Hickman` | 5 |
| 12 | `Android 12 - Hickman` | 10 |

The `-journal` files in the Android 11 and 12 folders are empty. Each version folder has its own README with the original file paths.

The Android 13 `downloads.db` was left out for privacy.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [DownloadManager](https://developer.android.com/reference/android/app/DownloadManager), Android Developers
* LEAPP tool: Brignoni, A., & ALEAPP contributors. ALEAPP: Android Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/ALEAPP

## Acknowledgments

* Josh Hickman, who made the [public Android images](https://thebinaryhick.blog/public_images/) these samples come from
* Kevin Pagano ([stark4n6](https://github.com/stark4n6)), who added the samples
