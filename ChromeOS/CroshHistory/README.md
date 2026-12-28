# crosh History

## Description

This subfolder contains samples of `.crosh_history`, the command history of crosh, the command window built into Chrome OS.

**Location:** `/home/chronos/user/.crosh_history`

**For examiners:**

* Users open crosh with Ctrl+Alt+T.
* The file has no dates or times.
* A command being listed does not prove that a person typed it or that it worked.

## Samples

All samples are in `ChromeOS76/Magnet2021CTF`.

| File | What it covers |
|---|---|
| `.crosh_history` | 61 lines |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* **The first 54 lines were probably not typed by a person.** They are an alphabetical list of crosh commands.
* The last 7 lines are not in that order and are more likely to have been typed: `top`, `network_diag`, `tracepath`, `ping google.com`, `memory_test`, `battery_test 10` and `exit`.

## About the samples

* **Computer:** a Chromebook running Chrome OS 76 (version 12239.92.0), from the [Magnet Forensics 2021 CTF Chromebook image](../README.md#magnet-forensics-2021-ctf-chromebook-image)
* **Dates:** every sample here was last modified on April 5, 2021, between 07:48 and 07:50 UTC. That is probably when the files were copied or decrypted, so use the dates inside the files instead.
* **Changes:** none. The files are exactly as they were in the image.
* **Privacy:** these files were checked for passwords, email addresses and Wi-Fi details, and none were found.

## Documentation

* [crosh README](https://chromium.googlesource.com/chromiumos/platform2/+/HEAD/crosh/README.md)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
