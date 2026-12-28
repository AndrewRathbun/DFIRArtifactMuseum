# Windows Error Reporting (WER)

## Description

This subfolder contains samples of Windows Error Reporting (WER) files. Windows creates a `Report.wer` file when a program crashes, stops responding or has another problem. It is a text file.

**Location:**

* `C:\ProgramData\Microsoft\Windows\WER`
* `C:\Users\%username%\AppData\Local\Microsoft\Windows\WER`

**For examiners:**

* A report can show the program's name, its full path and when the problem happened. That can show that a program was run, even if it has been deleted since.
* Only programs that had a problem are recorded.
* `EventTime` is a Windows FILETIME value in decimal, so it needs to be converted.
* Crash dumps, if there are any, may be in other folders, such as `%LOCALAPPDATA%\CrashDumps`.

## Samples

| Windows version | Folder | Contents |
|---|---|---|
| Windows 10 | `Win10` | Two critical reports from the Windows Modules Installer, and two noncritical reports about failed update scans |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Error Reporting (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/wer/windows-error-reporting)
* [WER Settings (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/wer/wer-settings)

## Acknowledgments

* Andrew Rathbun, for the samples
