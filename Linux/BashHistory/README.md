# Bash History

## Description

This subfolder contains samples of `.bash_history`, where the Bash shell saves the commands a user typed.

**Location:** `/home/<user>/.bash_history`, or `/root/.bash_history` for root

**For examiners:**

* It can show programs that were run, files that were opened and addresses that were contacted.
* A command being listed does not prove that it worked.
* By default there are no times. Commands run with `sudo` can often be matched to times in [auth.log](../AuthLog/README.md).
* Bash normally saves commands when the shell closes, so some commands may be missing or out of order. Users can also edit or delete this file.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `.bash_history` | 2022-02-13 04:21:24 | 196 lines, with no times |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* **This sample contains attack commands.** They were typed to set up the staged Log4j (Log4Shell) attack, and include Metasploit commands. The file contains no attack code. Do not run the commands.
* The file ends with 877 empty (NUL) bytes, starting at offset 5506. The cause is not confirmed.
* `192.168.191.253` is this laptop's own address on a ZeroTier virtual network.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found.

## Documentation

* [Bash history (GNU)](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Facilities.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
