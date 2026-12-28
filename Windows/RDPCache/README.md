# RDP Cache

## Description

This subfolder contains samples of the Windows RDP Cache. The Remote Desktop client saves small image tiles of the remote screen, so that it does not need to download them again.

**Location:** `C:\Users\%username%\AppData\Local\Microsoft\Terminal Server Client\Cache`, as `bcache*.bmc` and `Cache####.bin` files

**For examiners:**

* The cache is on the computer that connected, not on the computer that was connected to.
* The tiles can show parts of what was on the remote screen. Putting them back together is manual work, and the result is rarely a complete screen.
* The tiles do not record when they were shown, or which remote computer they came from.

## Samples

| Color depth | Folder |
|---|---|
| 15-bit | `Windows11/RathbunVM/15bit` |
| 16-bit | `Windows11/RathbunVM/16bit` |
| 24-bit | `Windows11/RathbunVM/24bit` |
| 32-bit | `Windows11/RathbunVM/32bit` |

All samples are from Windows 11. Each folder has a zip file collected with KAPE, and the KAPE console log.

**Changed line endings:** Git probably changed the line endings in the four KAPE console logs when they were added, so they probably differ from the originals in size and hash. The hashes in `SHA256SUMS.txt` are for the current copies.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [BMC-Tools (ANSSI)](https://github.com/ANSSI-FR/bmc-tools), which extracts the tiles
* [RdpCacheStitcher (BSI)](https://github.com/BSI-Bund/RdpCacheStitcher), which helps put them back together

## Acknowledgments

* Andrew Rathbun, for the RathbunVM samples
