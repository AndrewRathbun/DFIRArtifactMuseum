# Windows Registry

## Description

This subfolder contains multiple samples of Windows Registry hives. The Registry stores settings for Windows, its users and many programs. Each hive is a file that holds one part of it.

**Location:**

| Hive | Path |
|---|---|
| `SYSTEM`, `SOFTWARE`, `SAM`, `SECURITY`, `DEFAULT` | `C:\Windows\System32\config` |
| `NTUSER.DAT` | `C:\Users\<user>` |
| `UsrClass.dat` | `C:\Users\<user>\AppData\Local\Microsoft\Windows` |

**For examiners:**

* Registry hives can show user accounts, connected USB devices, network settings, installed programs and recent user activity.
* Each key has a last write time (UTC). It shows that something in the key changed, but not which value.
* Recent changes may only be in the `.LOG1` and `.LOG2` files. Collect them with the hive, and use a tool that can apply them.
* `SAM` and `SECURITY` can hold password data, so take care when you share hives from a real computer.

## Samples

| Windows version | Folder | Hives | Log files |
|---|---|---|---|
| Windows 7 | `Win7/EricZimmerman` | Test hives, see below | Empty |
| Windows 10 | `Win10/APTSimulatorVM` | System hives and one user | Yes |
| Windows 10 | `Win10/BelkasoftCTF_InsiderThreat` | System hives | **None** |
| Windows 10 | `Win10/RathbunVM` | System hives and one user | Yes |
| Windows 11 | `Win11/RathbunVM` | System hives and one user | Yes |
| Windows Server 2012 R2 | `Win2012R2/StolenSzechuan` | System hives | Yes |
| Windows Server 2022 | `Server2022/APTSimulatorVM` | System hives | Yes |

The hives are in `.7z` files.

**Things to know about these samples:**

* Every archive has some "dirty" hives, which means that they were not fully saved when they were collected. They are useful for testing whether a tool applies the log files.
* In `Win10/BelkasoftCTF_InsiderThreat`, `DEFAULT`, `SECURITY`, `SOFTWARE` and `SYSTEM` are dirty, but there are no log files to apply.
* `Win7/EricZimmerman` is a set of test files, and some have names that describe an error, such as `SAMBadHBinHeader`. `NotAHive` is not a Registry hive. Expect some tools to report errors.
* The log files directly in `Win10` have no hives next to them. They have the same names as the ones missing from the `Win10/RathbunVM` archive, so they may belong to it.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Registry Hives](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-hives), Microsoft
* [Windows registry file format specification](https://github.com/msuhanov/regf/blob/master/Windows%20registry%20file%20format%20specification.md), by Maxim Suhanov
* Tools: [Registry Explorer and RECmd](https://ericzimmerman.github.io/), by Eric Zimmerman, and [RegRipper](https://github.com/keydet89/RegRipper3.0), by Harlan Carvey
* More samples: [VanillaWindowsRegistryHives](https://github.com/AndrewRathbun/VanillaWindowsRegistryHives), with registry hives from clean installs of pretty much every version of Windows from Windows 7 to present
* More samples: [Maxim Suhanov's Test Hives](https://github.com/msuhanov/yarp/tree/master/hives_for_tests) and [Registry Samples](https://github.com/msuhanov/regf-samples)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* Eric Zimmerman, for the Windows 7 test hives
* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat samples
* [DFIR Madness](https://dfirmadness.com/the-stolen-szechuan-sauce/), for the StolenSzechuan samples
