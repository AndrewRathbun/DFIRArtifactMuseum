# UpdateStore.db

## Description

This subfolder contains samples of the Windows Update `store.db` database, from the `UpdateStore` folder. It holds records of Windows updates. It is a SQLite database.

**Location:** `C:\ProgramData\USOPrivate\UpdateStore\store.db`

**For examiners:**

* It can help show which updates were installed, for example when checking whether a computer was protected against a known vulnerability.
* Little has been published about this database, so test what its fields mean before relying on them.
* The Windows 11 sample has three tables that the Windows 10 sample does not: `APPROVEDUPDATES`, `SIGNALUPDATES` and `WSXPACKUPDATES`.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10` |
| Windows 11 | `Win11` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [How Windows Update works (Microsoft)](https://learn.microsoft.com/en-us/windows/deployment/update/how-windows-update-works)
* Viewer: [FullUpdatesHistoryView (NirSoft)](https://www.nirsoft.net/utils/full_updates_history_view.html)

## Acknowledgments

* Andrew Rathbun, for the samples
