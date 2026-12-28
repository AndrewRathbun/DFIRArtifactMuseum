# Chrome Browser

## Description

This subfolder contains samples of the databases Chrome uses on a Chromebook to store browsing history, bookmarks and related data.

**Location:** `/home/chronos/user/`, which points to the signed-in user's own folder, `/home/chronos/u-<user hash>/`

**For examiners:**

* The user folder is encrypted while the user is signed out. In this image it had already been decrypted.
* Dates in `History` are in microseconds since January 1, 1601 (UTC). Dates in `Bookmarks` use the same format.
* **A visit may have been made on another device.** Chrome can sync history. In `History`, a `source` of 0 in the `visit_source` table marks a synced visit.
* `Shortcuts` holds text typed in the address bar and the page that was chosen. `Top Sites` lists often-visited pages. `Favicons` holds website icons and can show pages that were visited.
* Everything except `Bookmarks` is an SQLite database. `Bookmarks` is a JSON text file.

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `History` | 130 addresses, 447 visits, 28 searches and 2 downloads, February 3 to April 5, 2021 |
| `Bookmarks` | 1 bookmark |
| `Shortcuts` | 22 entries |
| `Top Sites` | 6 sites |
| `Favicons` | 29 icons |
| `*-journal` | 4 empty files, kept because they were next to the databases |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* 14 of the 447 visits came from another device through sync. They are dated February 3 to 21, 2021.
* The databases have no free pages, so deleted records are less likely to be recoverable.
* The `Cookies`, `Login Data` and `Web Data` databases and the account and settings files were left out on purpose.

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** the person is made up for the CTF. The history includes their test email address and places near Burlington, Vermont. It also has an old Facebook login page address that contains a cookie settings code. Saved logins and cookies are not included.

## Documentation

* [Chrome user data folder](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/user_data_dir.md)
* [SQLite file format](https://www.sqlite.org/fileformat2.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
