# Scheduled Tasks

## Description

This subfolder contains samples of Windows Scheduled Tasks. A task runs a program at a set time, or when something happens, such as a user logging on. Each task is an XML file with no file extension.

**Location:** `C:\Windows\System32\Tasks`. Older tasks are `.job` files in `C:\Windows\Tasks`

**For examiners:**

* Attackers use scheduled tasks to keep access to a computer. See MITRE ATT&CK T1053.005 below.
* The XML can show the command, its arguments, the trigger, the author and the account it runs as. The author and date can be set to any value by whoever creates the task.
* Task details are also kept in the `SOFTWARE` registry hive, under `Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache`. Compare the two.

## Samples

| Windows version | Folder | Contents |
|---|---|---|
| Server 2022 | `Server2022/APTSimulatorVM` | `GameOver` and `falshupdate22`, created by APTSimulator |
| Windows 10 | `Win10/APTSimulatorVM` | `GameOver`, along with the normal tasks on the same computer |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Task Scheduler (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-start-page)
* [Task Scheduler Schema (Microsoft)](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-schema)
* [Scheduled Task, T1053.005 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1053/005/)
* [APTSimulator](https://github.com/Nextron-Labs/APTSimulator)

## Acknowledgments

* Andrew Rathbun, for the APTSimulatorVM samples
