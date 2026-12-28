# Power Efficiency Diagnostics

## Description

This subfolder contains multiple samples of Windows Power Efficiency Diagnostics files. Windows watches the computer for a short time, then reports anything that wastes power. The samples here each cover 60 seconds.

**Location:** `C:\ProgramData\Microsoft\Windows\Power Efficiency Diagnostics`

Windows has a scheduled task for this, named `AnalyzeSystem`. There is a copy of it in the [Scheduled Tasks samples](../ScheduledTasks). A user can also make a report with `powercfg /energy`, which saves it in the current folder instead.

**For examiners:**

* A report gives a snapshot of the computer at one time. It can include the computer name, hardware model, Windows build, connected USB devices and number of running processes.
* It names some programs that were running, such as those using the processor heavily. It is not a full list of processes.
* The scan time in these samples is in UTC.
* Older reports may still be there as dated files, which can help build a timeline.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

Each folder has `energy-report.html` and one or more dated XML reports.

**Changed line endings:** Git probably changed the line endings in the three XML reports when they were added, so they probably differ from the originals in size and hash. The hashes in `SHA256SUMS.txt` are for the current copies.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Powercfg command-line options (Microsoft)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options), under `/energy`

## Acknowledgments

* Andrew Rathbun, for the RathbunVM samples
* Special thanks to Phill Moore for making me aware of this artifact!
