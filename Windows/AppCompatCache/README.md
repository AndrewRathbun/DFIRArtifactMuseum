# AppCompatCache (ShimCache)

## Description

This subfolder contains multiple samples of Windows AppCompatCache (aka ShimCache) artifacts. Windows uses this cache to track whether executables need compatibility fixes. It can include a file's full path and last modified time.

These are the raw, binary contents of the `AppCompatCache` value in the `SYSTEM\CurrentControlSet\Control\Session Manager\AppCompatCache` key. They are not full registry hives.

**For examiners:**

* An entry does not always mean that a file was run. Files can be added in other ways, such as by browsing a folder.
* Some Windows versions also record whether a file was executed, and others do not. Check what applies to the version you are examining.
* The timestamp is when the file was last modified, not when it was run.

## Samples

| Windows version | File |
|---|---|
| Windows XP (x86) | `WinXP/WinXPx86.bin` |
| Server 2008 Standard | `Win2008/Win2k8Standard.bin` |
| Windows 7 (x86 and x64) | `Win7/win7x86.bin`, `Win7/win7x64.bin` |
| Windows 8.0 | `Win8.0/Win80.bin` |
| Windows 8.1 | `Win8.1/Win81.bin` |
| Windows 10 | `Win10/Win10.bin` |
| Windows 10 Creators Update | `Win10/Win10Creators.bin` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Caching Out: The Value of Shimcache for Investigators (Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val)
* Parser: [AppCompatCacheParser](https://github.com/EricZimmerman/AppCompatCacheParser)

## Acknowledgments

* [Eric Zimmerman](https://github.com/EricZimmerman), for the [AppCompatCacheParser test files](https://github.com/EricZimmerman/AppCompatCacheParser/tree/master/AppCompatCacheParserTest/TestFiles)
