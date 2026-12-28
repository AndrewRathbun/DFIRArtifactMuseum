# eventlog.txt

## Description

This subfolder contains samples of `eventlog.txt`, a text copy of the event log kept by the Chromebook's firmware.

**Location:** `/var/log/eventlog.txt`

**For examiners:**

* It can show startups, shutdowns, sleep, power loss, and use of recovery or developer mode.
* The firmware records these events, so they can help confirm or question what other logs show.
* Times have no time zone. In this sample they match the local time in the [secure log](../SecureLog/README.md) (UTC-4 on April 5, 2021).

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `eventlog.txt` | 209 numbered lines, February 21 to April 5, 2021 |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Event 205 shows that the recovery button was used on April 5, 2021 at 03:41:40. This was just before the samples were last modified (03:48 to 03:50 local time).
* Line 209 has a number but no event.

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** these files were checked for passwords, email addresses and Wi-Fi details, and none were found.

## Documentation

* [Chrome OS logging](https://chromium.googlesource.com/chromiumos/docs/+/HEAD/logging.md)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
