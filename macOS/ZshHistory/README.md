# macOS zsh History

## Description

This subfolder contains samples of the command history kept by zsh, the default Terminal shell since macOS 10.15.

**Location:** `/Users/<user>/.zsh_history` and `/Users/<user>/.zsh_sessions/`

**For examiners:**

* It can show programs that were run, files that were opened and settings that were changed.
* A command being listed does not prove that it worked.
* By default there are no times. The `.session` file has the time a Terminal session was saved, in seconds since 1970 (UTC).
* Users can edit or delete these files.

## Samples

All samples are in `macOS11.2.1/Magnet2021CTF`.

| File | Last modified (UTC) | What it covers |
|---|---|---|
| `.zsh_history` | 2021-04-05 20:08:16 | Command history |
| `.zsh_sessions/7A8A3DC6-A0E9-4DA9-B772-199379C8FC26.history` | 2021-04-05 20:08:16 | The same commands, saved for one session |
| `.zsh_sessions/7A8A3DC6-A0E9-4DA9-B772-199379C8FC26.session` | 2021-04-05 20:08:16 | When the session was saved: April 5, 2021 at 20:08:16 UTC |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

**Known details:**

* The commands try to turn on remote login (SSH), then run a program called `Agent`.
* What `Agent` is has not been confirmed. It may be a tool used to collect the image.
* The two history files are identical.

## About the samples

* **Computer:** a Mac mini running macOS Big Sur 11.2.1, from the [Magnet Forensics 2021 CTF macOS image](../README.md#magnet-forensics-2021-ctf-macos-image)
* **Dates:** the archive stores "last modified" times without a time zone. They were read as `America/New_York` and changed to UTC.
* **Changes:** none. Each file matches the CRC-32 checksum stored in the archive.
* **Privacy:** these files were checked for passwords, email addresses, phone numbers and network addresses, and none were found.

## Documentation

* [zsh history options](https://zsh.sourceforge.io/Doc/Release/Options.html#History)

## Acknowledgments

* [Magnet Forensics](https://www.magnetforensics.com/), for the image and for permission to share samples from it
* Madi Brumbelow, Jordan Kimball, Dylan Navarro and Jessica Hyde, for creating the image
