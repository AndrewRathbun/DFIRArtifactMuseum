# $LogFile versions 1.1 and 2.0 from the same volume

## Description

Two copies of `$LogFile` from one small NTFS volume on Windows 11, for [issue #13](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/13). One was read while the volume was attached and in use, the other after it was cleanly detached.

| | `Attached/$LogFile` | `Detached/$LogFile` |
|---|---|---|
| Version in both restart pages | 2.0 | 1.1 |
| Marked clean in both restart pages | No | Yes |
| Read (UTC, 2026-12-27) | 20:45:49 | 20:45:51 |
| Size in bytes | 2,097,152 | 2,097,152 |
| SHA-256 (these files) | `6ca34d5f9b576c8b128bfb41212e97fa56c6155db4d90340367757232e790712` | `15aa76499b36c66308896bc71e226b672520ac8cbaf2b01417e5d3a69f007e3f` |
| SHA-256 (before sanitization) | `938b6ccda89f6bca0dfcb382ae620fda1d5954c8c5e08151a33d87742a22b15f` | `ad7a121bd933a202a4883deb949efa7ba20d8e4178920ef31b167a8573e4ea26` |

Operating system: Windows 11 Home, 10.0.26300. The volume holds only made-up files.

## Sanitization

**These files are not byte-for-byte originals.** A network adapter address was present three times in each file, inside a version 1 GUID written by Windows. Those six bytes were replaced with zeros at offsets `0xE912`, `0x1E912` and `0x2E912` in both files, 18 bytes per file. Nothing else was changed. The restart pages, which hold the version, were not touched.

The last six bytes of that GUID should therefore not be used for analysis.

## How it was generated

1. Create a 100 MB fixed-size VHD with `diskpart` and attach it with `Mount-DiskImage`.
2. Create one MBR partition and format it as NTFS with `Format-Volume`.
3. Create a folder with 20 text files, rename one, delete one, and flush the volume with `Write-VolumeCache`.
4. Read `$LogFile` (MFT record 2) from the raw volume while it is attached.
5. Detach the VHD with `Dismount-DiskImage`.
6. Read `$LogFile` again, directly from the detached VHD file.

The files were created by a process whose default owner was the built-in Administrators group, so that no personal account SID was logged.

To check the version yourself, read the restart pages at offsets 0 and 4096. The minor version is the 16-bit value at offset `0x1A` in the page and the major version is at `0x1C`, both little-endian.

## Observations

* `fsutil fsinfo ntfsinfo` also reported LFS version 2.0 while the volume was attached.
* The same change from 2.0 to 1.1 was seen on all four test volumes made this way. One of them had been formatted with `mkntfs` instead of Windows.

## Limitations

* Tested on one computer with one Windows 11 build. Other Windows versions were not tested.
* Only a clean detach of a VHD was tested, not a shutdown, a physical disk or an unclean removal.
* The attached copy was read from a live volume, so its contents could have changed while it was being read.
* The files were checked with a purpose-written reader, not with a separate `$LogFile` parser.

## Documentation

* [ntfs-3g `logfile.h`](https://github.com/tuxera/ntfs-3g/blob/edge/include/ntfs-3g/logfile.h), which describes the restart page layout
* [`fsutil fsinfo`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-fsinfo)

## Acknowledgments

* Dielle De Noon ([Gear-I](https://github.com/Gear-I)), Corrobora Technologies LLC
