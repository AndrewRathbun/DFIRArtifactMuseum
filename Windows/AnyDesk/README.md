# AnyDesk

## Description

AnyDesk is a remote access program. It has legitimate uses, but attackers also use remote access tools to control computers. See MITRE ATT&CK T1219 below.

**These samples are excerpts, not complete files from a computer.** Their contents match the examples published in the Synacktiv article below. The certificate and private key in `service.conf` are shortened, as they are in the article.

| File | Usual location | What it can show |
|---|---|---|
| `ad.trace` | `%APPDATA%\AnyDesk` | User interface log, with the other computer's IP address and AnyDesk ID, and file transfer events |
| `ad_svc.trace` | `%PROGRAMDATA%\AnyDesk` | Service log, with similar connection details. Only present if AnyDesk is installed |
| `connection_trace.txt` | `%PROGRAMDATA%\AnyDesk` | Incoming connections, and how each was approved |
| `service.conf` | `%PROGRAMDATA%\AnyDesk` | Settings, including a password hash and salt if unattended access has a password |

**For examiners:** locations differ between installed and portable versions. The KAPE target below lists more places to look.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Legitimate RATs: a comprehensive forensic analysis of the usual suspects (Synacktiv)](https://www.synacktiv.com/en/publications/legitimate-rats-a-comprehensive-forensic-analysis-of-the-usual-suspects)
* [What are Trace files? (AnyDesk)](https://support.anydesk.com/docs/what-are-trace-files)
* [Remote Access Tools, T1219 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1219/)
* [AnyDesk KAPE target](https://github.com/EricZimmerman/KapeFiles/blob/master/Targets/Apps/AnyDesk.tkape)

## Acknowledgments

* [Synacktiv](https://www.synacktiv.com/en/publications/legitimate-rats-a-comprehensive-forensic-analysis-of-the-usual-suspects), for the examples
