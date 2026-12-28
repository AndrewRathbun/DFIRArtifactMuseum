# Windows Defender Logs

## Description

This subfolder contains samples of Windows Defender logs (not event logs). They are text files that Microsoft Defender Antivirus writes for troubleshooting.

**Location:** `C:\ProgramData\Microsoft\Windows Defender\Support`

**For examiners:**

* `MPLog` files can show files that Defender scanned and programs that ran, including some that have since been deleted.
* `MPDetection` files list detections. The `APTSimulatorVM` sample also has `DetectionHistory` files, which hold the details of each detection.
* The logs were not designed as evidence, so confirm what you find with other artifacts.
* Detections are also in the `Microsoft-Windows-Windows Defender` event logs and the [mpenginedb database](../WindowsDefenderMpengineDB).

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `APTSimulatorVM`, `BelkasoftCTF_InsiderThreat` |
| Server 2022 | `Server2022/APTSimulatorVM` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Windows Defender scan DetectionHistory file format (libyal)](https://github.com/libyal/dtformats/blob/main/documentation/Windows%20Defender%20scan%20DetectionHistory%20file%20format.asciidoc)
* [How to Use Microsoft Protection Logging for Forensic Investigations (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/how-to-use-microsoft-protection-logging-for-forensic-investigations/)
* [Collect Microsoft Defender Antivirus diagnostic data (Microsoft)](https://learn.microsoft.com/en-us/defender-endpoint/collect-diagnostic-data)
* [Microsoft Defender Antivirus event IDs and error codes (Microsoft)](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)

## Acknowledgments

* Andrew Rathbun, for the APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
