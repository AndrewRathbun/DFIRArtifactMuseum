# Amcache

## Description

`Amcache.hve` is a registry hive that Windows uses to keep application compatibility data. It holds details about programs, executables and drivers, such as paths, SHA-1 hashes and timestamps.

**Location:** `C:\Windows\appcompat\Programs\Amcache.hve`, with its transaction logs `Amcache.hve.LOG1` and `Amcache.hve.LOG2`

**For examiners:**

* An entry shows that a file was present. On its own, it does not always show that the file was run. What an entry means depends on the Windows version and the key it is in, which the ANSSI paper below covers in detail.
* Keep the transaction logs with the hive, because they can hold changes that have not been written to it yet.

## Samples

| Windows version | Folder |
|---|---|
| Server 2012 R2 | `Win2012R2/StolenSzechuan` |
| Server 2022 | `Server2022/APTSimulatorVM` |
| Windows 10 | `Win10/APTSimulatorVM`, `Win10/RathbunVM` |
| Windows 11 | `Win11/RathbunVM` |

`Win11/RathbunVM` also has three Program Compatibility Assistant (PCA) files: `PcaAppLaunchDic.txt`, `PcaGeneralDb0.txt` and `PcaGeneralDb1.txt`. These come from `C:\Windows\appcompat\pca`, which was new in Windows 11 22H2, and are a separate artifact that shows program execution.

**Changed line endings:** Git probably changed the line endings in `PcaAppLaunchDic.txt` when it was added, so it probably differs from the original in size and hash. The hash in `SHA256SUMS.txt` is for the current copy.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [Analysis of the AmCache (ANSSI, 2019, PDF)](https://web.archive.org/web/20211215231559/https://www.ssi.gouv.fr/uploads/2019/01/anssi-coriin_2019-analysis_amcache.pdf)
* [New Windows 11 Pro (22H2) Evidence of Execution Artifact (AboutDFIR)](https://aboutdfir.com/new-windows-11-pro-22h2-evidence-of-execution-artifact/), about the PCA files
* [AmcacheParser: Reducing the noise, finding the signal](https://binaryforay.blogspot.com/2015/07/amcacheparser-reducing-noise-finding.html)
* Parser: [AmcacheParser](https://github.com/EricZimmerman/AmcacheParser)

## Acknowledgments

* Andrew Rathbun, for the RathbunVM and APTSimulatorVM samples
* [James Smith](https://twitter.com/DFIRmadness), for the StolenSzechuan samples from [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/)
