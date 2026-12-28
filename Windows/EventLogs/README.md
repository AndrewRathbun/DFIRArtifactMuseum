# Windows Event Logs

## Description

This subfolder contains multiple samples of Windows Event Logs. They record activity such as logons, service changes, application errors and system startup.

There are two formats:

| Format | Used by | Default location |
|---|---|---|
| `.evt` | Windows XP and Server 2003, and earlier | `C:\Windows\System32\config` |
| `.evtx` | Windows Vista and Server 2008, and later | `C:\Windows\System32\winevt\Logs` |

**For examiners:**

* What is logged depends on the audit policy, so a missing event does not prove that something did not happen.
* Logs have a maximum size, and older events may have been overwritten.

## Samples

| Windows version | Format | Folder |
|---|---|---|
| Windows XP | `.evt` | `WinXP/NPS2009Domexusers` |
| Server 2003 | `.evt` | `Win2003/BoomerMemoryImage` (recovered from memory, see its README) |
| Server 2012 R2 | `.evtx`, archived | `Win2012R2/StolenSzechuan` |
| Server 2022 | `.evtx`, archived | `Server2022/APTSimulatorVM` |
| Windows 10 | `.evtx`, archived | `Win10/APTSimulatorVM`, `Win10/BelkasoftCTF_InsiderThreat`, `Win10/RathbunVM` |
| Windows 11 | `.evtx` | `Win11/TheTechHiveScenario`, `Win11/RathbunVM` (archived) |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Event Log File Format (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/eventlog/event-log-file-format), for `.evt`
* [Windows Event Log (EVT) format (libevt)](https://github.com/libyal/libevt/blob/main/documentation/Windows%20Event%20Log%20(EVT)%20format.asciidoc)
* [Windows XML Event Log (EVTX) format (libevtx)](https://github.com/libyal/libevtx/blob/main/documentation/Windows%20XML%20Event%20Log%20(EVTX).asciidoc)
* [EVTX-ETW-Resources](https://github.com/nasbench/EVTX-ETW-Resources), a reference for event IDs and messages by provider and Windows version
* Parser: [EvtxECmd](https://github.com/EricZimmerman/evtx), for `.evtx`

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
* Phill Moore ([randomaccess3](https://github.com/randomaccess3)), for the TheTechHiveScenario samples
* [Digital Corpora](https://digitalcorpora.org/corpora/disk-images/), for the source of the Windows XP samples
* Jesse Kornblum and [Digital Forensics Tool Testing](https://dftt.sourceforge.net/test13/), for the source of the Server 2003 samples
