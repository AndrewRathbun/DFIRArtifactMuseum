# Windows Clipboard

## Description

This subfolder contains a sample of the Windows clipboard history. This feature lets a user see items they copied earlier by pressing Windows key + V. These files are items that the user pinned.

**Location:** `C:\Users\%username%\AppData\Local\Microsoft\Windows\Clipboard\Pinned`

**For examiners:**

* Pinned items stay after a restart. Other items are cleared, and the history keeps up to 25 of them.
* Each item has its own folder, with a `metadata.json` file and one file for each format that was copied.
* Those file names are Base64. In this sample, `VGV4dA==` is `Text` and `TG9jYWxl` is `Locale`.
* The contents are encrypted. The files in this sample are `PKCS#7` encrypted data, not plain text.
* Clipboard history is off until the user turns it on.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Windows10/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Using the clipboard (Microsoft)](https://support.microsoft.com/en-us/windows/apps/using-the-clipboard)
* [How to Perform Clipboard Forensics (Inversecos)](https://inversecos.com/2022/05/how-to-perform-clipboard-forensics.html), which also covers clipboard data in memory and in the [Windows Timeline](../WindowsTimeline)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM samples
