# WBEM

## Description

This subfolder contains samples of the Windows Management Instrumentation (WMI) repository. Windows and other programs use WMI to manage and monitor computers. The main file is `OBJECTS.DATA`.

**Location:** `C:\Windows\System32\wbem\Repository`

**For examiners:**

* Attackers can use WMI event subscriptions to run code automatically and keep access to a computer. See MITRE ATT&CK T1546.003 below.
* A subscription has a filter (when to run), a consumer (what to run) and a binding that connects them. Normal software uses them too.
* Collect the whole folder, not only `OBJECTS.DATA`. Some tools also need `INDEX.BTR` and the `MAPPING*.MAP` files.
* On computers managed with Microsoft Configuration Manager (SCCM), it can also list recently used programs.

## Samples

| Windows version | Folder |
|---|---|
| Server 2022 | `Server2022/APTSimulatorVM` |
| Windows 10 | `Win10/APTSimulatorVM_Defender` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [About WMI (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/wmisdk/about-wmi)
* [WMI Event Subscription, T1546.003 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1546/003/)
* Parsers: [flare-wmi](https://github.com/mandiant/flare-wmi) and [WMI_Forensics](https://github.com/davidpany/WMI_Forensics)

## Acknowledgments

* Andrew Rathbun, for the APTSimulatorVM samples
