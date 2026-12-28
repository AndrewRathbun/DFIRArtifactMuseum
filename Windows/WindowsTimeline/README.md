# Windows Timeline

## Description

This subfolder contains samples of the Windows Timeline database. Timeline was a Windows 10 feature that showed a history of the apps, files and websites a person used. It is a SQLite database.

**Location:** `C:\Users\%username%\AppData\Local\ConnectedDevicesPlatform\<account folder>\ActivitiesCache.db`

**For examiners:**

* It can show which program was used, which file or website was open, and the start and end times. It can also hold clipboard text.
* If the user turned on syncing, some activity may be from another device. Check the device details for each entry.
* Keep the `-wal` and `-shm` files with the database, because recent activity may only be in the `-wal` file.
* In folder names, `L.` means a local account.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/BelkasoftCTF_InsiderThreat`, `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Get Help With Timeline (Microsoft)](https://support.microsoft.com/en-us/windows/ai/ai-features/get-help-with-timeline)
* [WindowsTimeline research and parser (kacos2000)](https://github.com/kacos2000/WindowsTimeline)
* Parser: [WxTCmd](https://github.com/EricZimmerman/WxTCmd)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
