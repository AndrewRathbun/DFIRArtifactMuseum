# RecentFileCache

## Description

This subfolder contains samples of the Windows `RecentFileCache.bcf` file. It lists the paths of executables that ran recently, for the application compatibility feature in Windows 7 and Server 2008 R2.

**Location:** `C:\Windows\AppCompat\Programs\RecentFileCache.bcf`

**For examiners:**

* It stores paths only. It does not record when each program ran, or which user ran it.
* A program can be listed because another program started it, not only because a user opened it.
* It does not list every program that ran. In ANSSI's tests, programs run from USB drives and network shares were not recorded.
* Later versions of Windows use [Amcache](../Amcache) instead.

## Samples

| Windows version | Folder |
|---|---|
| Windows 7 | `Win7/EricZimmerman` |

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Analysis of the AmCache (ANSSI, 2019, PDF)](https://web.archive.org/web/20211215231559/https://www.ssi.gouv.fr/uploads/2019/01/anssi-coriin_2019-analysis_amcache.pdf), which also covers `RecentFileCache.bcf`
* Parser: [RecentFileCacheParser](https://github.com/EricZimmerman/RecentFileCacheParser)

## Acknowledgments

* [Eric Zimmerman](https://github.com/EricZimmerman), for the [RecentFileCacheParser test files](https://github.com/EricZimmerman/RecentFileCacheParser/tree/master/RecentFileCache.Test/Files)
