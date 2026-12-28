# LNK Files

## Description

This subfolder contains multiple samples of Windows LNK files, also called shortcuts or shell links. An LNK file points to another file, folder or program. Users and installers create them, and Windows also creates them when files are opened.

**Common location for recently opened files:** `C:\Users\%username%\AppData\Roaming\Microsoft\Windows\Recent`

**For examiners:**

* An LNK file can hold the target's path, size and timestamps, the volume serial number, and the name of the computer the target was on.
* The timestamps stored inside describe the target file. They are separate from the timestamps of the LNK file itself.
* An LNK file can remain after its target has been deleted.

## Samples

There are samples from Windows XP, Server 2003, Windows Vista, 7, 8.0 and 8.1, Server 2012 and 2012 R2, and Windows 10 and 11. `Misc` holds test files for unusual cases.

Files ending in `.test` are LNK samples with an extra extension added.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [[MS-SHLLINK]: Shell Link (.LNK) Binary File Format (Microsoft)](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-shllink/16cb4ca1-9339-4d0c-a68d-bf1d6cc0f943)
* [Windows Shortcut File (LNK) format (liblnk)](https://github.com/libyal/liblnk/blob/main/documentation/Windows%20Shortcut%20File%20(LNK)%20format.asciidoc)
* Parser: [LECmd](https://github.com/EricZimmerman/LECmd)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM sample
* [Eric Zimmerman](https://github.com/EricZimmerman), for the [Lnk test files](https://github.com/EricZimmerman/Lnk/tree/master/Lnk.Test/TestFiles)
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
