# Gemini-Assisted Intrusion Scenario

**These logs were written by an AI. They did not come from a real computer.** Do not use them to validate a forensic tool or as a reference for how Linux logs look. They can be used for simple practice, such as searching for suspicious activity.

Known differences from real logs:

* `audit.log` has timestamps from May 2024, but the other dated logs are from May 2026.
* `system.journal` is a plain text file. Real systemd journal files are binary.

## How they were made

I decided to ask Gemini the following prompt:

```
can you generate an authentic set of linux logs from the various high-fidelity logs that show evidence of malware running? maybe 10 lines from each of them, or even malicious logins, etc
```

Not the best prompt in the world, but I didn't really know what to expect, so I wanted to see what it came up with and go from there. Considering how there's absolutely NOTHING in the Linux section of this site right now, I figured the output it provided was better than nothing!
