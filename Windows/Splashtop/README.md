# Splashtop

## Description

Splashtop is a remote access program. It has legitimate uses, but attackers also use remote access tools to control computers. See MITRE ATT&CK T1219 below.

**These samples are excerpts, not complete files from a computer.** Their contents match the examples published in the Synacktiv article below.

| File | Usual location | What it can show |
|---|---|---|
| `FTCLog.txt` | `C:\ProgramData\Splashtop\Temp\log` | File transfers, with the time, file path, user name and IP address of the other computer |
| `SPLog.txt` | `C:\Program Files (x86)\Splashtop\Splashtop Remote\Server\log` | Connections, with the name and IP address of the other computer, as well as file transfers and chat use |

**For examiners:**

* The times in `SPLog.txt` do not include the year.
* Splashtop also has its own Windows event logs and a database. The KAPE target below lists where to find them.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Legitimate RATs: a comprehensive forensic analysis of the usual suspects (Synacktiv)](https://www.synacktiv.com/en/publications/legitimate-rats-a-comprehensive-forensic-analysis-of-the-usual-suspects)
* [Remote Access Tools, T1219 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1219/)
* [Splashtop KAPE target](https://github.com/EricZimmerman/KapeFiles/blob/master/Targets/Apps/Splashtop.tkape)

## Acknowledgments

* Very special thank you to [this blog post](https://www.synacktiv.com/en/publications/legitimate-rats-a-comprehensive-forensic-analysis-of-the-usual-suspects) for samples
