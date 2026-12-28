# PowerShell - ConsoleHost_history.txt

## Description

This subfolder currently contains a sample of a `ConsoleHost_history.txt` file, which contains a user's PowerShell command history. It is a plain text file, written by the PSReadLine module.

**Location:** `C:\Users\%username%\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`

**For examiners:**

* It shows what was typed at the PowerShell prompt, with the oldest commands first. It does not record when each command was run, or its output.
* It does not include commands run inside scripts, or in programs that do not use PSReadLine.
* Commands that contain words such as `password`, `token` or `secret` may be left out, because PSReadLine filters them. Other sensitive data can still be saved.
* A user can delete the file, move it or turn it off, so a missing file does not prove that PowerShell was not used. See MITRE ATT&CK T1070.003 below.
* Compare it with the PowerShell event logs, which have times.

## Samples

| Windows version | Folder |
|---|---|
| Windows 10 | `BelkasoftCTF_InsiderThreat` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [about_PSReadLine (Microsoft)](https://learn.microsoft.com/en-us/powershell/module/psreadline/about/about_psreadline)
* [Set-PSReadLineOption (Microsoft)](https://learn.microsoft.com/en-us/powershell/module/psreadline/set-psreadlineoption), which covers where the history is saved
* [Clear Command History, T1070.003 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1070/003/)

## Acknowledgments

* [Belkasoft](https://belkasoft.com/ctf_march/), for the BelkasoftCTF_InsiderThreat sample
