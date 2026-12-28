# systemd Journal

## Description

This subfolder contains samples of the systemd journal, the binary log used by most current Linux systems.

**Location:** `/var/log/journal/<machine ID>`, or `/run/log/journal/<machine ID>` if logs are not kept after a restart

**For examiners:**

* It holds messages from the kernel, services and programs, with extra details such as the process ID, user ID and command line.
* To read one file, run `journalctl --file <file>`. Add `-o verbose` to see every field and `--utc` to show times in UTC.
* `system` files hold system messages and `user-1000` files hold messages from the user with ID 1000.
* A name ending in `.journal~` means the file was not closed properly or was damaged, so systemd set it aside.
* Some messages are compressed. A plain text search of the file can miss them.

## Samples

All samples are in `Ubuntu21.10/Magnet2022CTF`. "Last modified" is the time stored in the image, because Git does not keep it.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `system@0005d801225cedf7-cc97454423927346.journal~` | 2022-02-14 21:31:06 | 2,352 entries, Feb 14, 2022, 21:30:06 to 21:30:28 UTC |
| `user-1000@b43a951d142e4959beb12bba151c1c94-00000000000007fe-0005d40a791da130.journal` | 2022-01-26 21:48:34 | 861 entries, Dec 26, 2021, 10:58:50 UTC to Jan 6, 2022, 08:38:36 UTC |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* Both files passed `journalctl --verify` with systemd 257.
* The machine ID folder was left out to keep paths short on Windows. It was `06a3242922fc4ad9a639319ccf68a8be`.
* Only part of the journal is here. Two other system journals were left out because they contain home Wi-Fi details, and a large user journal was left out because of its size. An empty journal and one more system journal were also left out.

## About the samples

* **Computer:** a Lenovo laptop named `rshell-lenovo` running Ubuntu 21.10, from the [Magnet Forensics 2022 CTF Linux image](../README.md#magnet-forensics-2022-ctf-linux-image)
* **Collected:** the disk image was made on February 16, 2022 at 04:51:59 UTC with Guymager 0.8.13-1. The files were copied out of it later with pytsk3 4.15.0 and libewf.
* **Changes:** none. The files are exactly as they were read from the image.
* **Privacy:** these files were checked for passwords, personal email addresses and Wi-Fi details, and none were found. The system journal does contain the laptop's own network hardware address and some USB serial numbers.

## Documentation

* [Journal file format (systemd)](https://systemd.io/JOURNAL_FILE_FORMAT/)
* [journalctl manual page](https://man7.org/linux/man-pages/man1/journalctl.1.html)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Jordan Kimball, Dylan Navarro, Hayley Froio, Alayna Cash and Jessica Hyde, for creating the image
