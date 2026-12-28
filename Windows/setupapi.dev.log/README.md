# setupapi.dev.log

## Description

This subfolder contains samples of the Windows `setupapi.dev.log` file. It is a plain text log of device and driver installations.

**Location:** `C:\Windows\INF\setupapi.dev.log`. Windows XP uses `C:\Windows\setupapi.log`

**For examiners:**

* It is often used to find when a USB device was first connected, because Windows installs a driver at that point.
* It records installations, not every time a device was connected.
* Check which time zone the timestamps use before comparing them with artifacts that store UTC.
* Older entries may be in other files in the same folder, named `setupapi.dev.<date>_<time>.log`.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

**Changed line endings:** Git probably changed the line endings in both log files when they were added, so they probably differ from the originals in size and hash. The hashes in `SHA256SUMS.txt` are for the current copies.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [SetupAPI Text Logs (Microsoft)](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/setupapi-text-logs)
* [SetupAPI Device Installation Log Entries (Microsoft)](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/setupapi-device-installation-log-entries)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM samples
