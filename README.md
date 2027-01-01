
<p align="center">
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum">
   <img src="https://raw.githubusercontent.com/AndrewRathbun/DFIRArtifactMuseum/main/DFIRArtifactMuseumLogo.jpg" alt="Logo" width="329" height="250">
   </a>
<h3 align="center">DFIR Artifact Museum</h3>
<p align="center">
   <a href="LICENSE" alt="License">
   <img src="https://img.shields.io/github/license/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues" alt="Issues">
   <img src="https://img.shields.io/github/issues/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/graphs/contributors" alt="Contributors">
   <img src="https://img.shields.io/github/contributors/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/pulls?q=is%3Apr+is%3Aclosed" alt="Closed PRs">
   <img src="https://img.shields.io/github/issues-pr-closed/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/network/members/" alt="Forks">
   <img src="https://img.shields.io/github/forks/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/stargazers/" alt="Stars">
   <img src="https://img.shields.io/github/stars/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
   <a href="https://github.com/AndrewRathbun/DFIRArtifactMuseum/watchers/" alt="Watchers">
   <img src="https://img.shields.io/github/watchers/AndrewRathbun/DFIRArtifactMuseum?style=flat-square" /></a>
</p>
</p>

<h3 align="center"><a href="https://andrewrathbun.github.io/DFIRArtifactMuseum/">Search the museum on the live page</a></h3>

## Description
The DFIR Artifact Museum is a community-driven archive of DFIR-related artifacts. It was created to provide a centralized location for examples of artifacts from various operating systems. 

## Finding Samples

**[Go to the live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/)** to see the whole catalog. There you can:

* Search by artifact, file name or SHA-256, including the names of files inside `.zip`, `.7z` and `.rar` samples
* Check if a file of yours is in the museum. The file stays on your computer
* Filter by operating system, artifact, version and source
* Select Coverage to see which artifacts the museum has for each version, and where the gaps are
* Select New to see which samples were added last
* Select Artifact Bounty to see which samples the museum is looking for, and offer one (there is no cash reward)
* See the size and SHA-256 of each file, and download it
* Find free tools for a sample, or search for a tool by name to see samples to test it on

The page is updated after every change to the museum. "Unknown" means that the detail is not recorded.

The catalog is also in this repository, as a [spreadsheet file](catalog.csv) and as a [list with links](catalog.md).

To use the catalog in your own tool or script, read [the guide to samples.json](Tools/samples-json.md).

### Downloading Samples

To download one file, find it on the [live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/), open its folder in the list and select the file name. If a text file opens in the browser instead, save it from there.

On Windows, [the museum app](Tools/museum-app.md) lets you choose samples in a window. It downloads only those, and checks every file against its hash.

To download one folder without the rest of the museum, use [Git](https://git-scm.com/downloads). Put the folder path, which the live page shows, in single quotes. The live page can also copy these commands for you:

```
git clone --filter=blob:none --sparse https://github.com/AndrewRathbun/DFIRArtifactMuseum.git
cd DFIRArtifactMuseum
git sparse-checkout set 'Windows/Prefetch/Win11/RathbunVM'
```

This also downloads the READMEs and hash lists of the folders above it. To add another folder later, use `git sparse-checkout add` with its path.

To download everything, which is more than 2 GB, select Code and then Download ZIP on the [main page](https://github.com/AndrewRathbun/DFIRArtifactMuseum).

## Purpose
To increase accessibility to sample artifacts without individual researchers having to duplicate efforts to generate data that frankly should be done once and then shared with the community so more time and energy can be spent on analysis rather than artifact generation. 

## Benefits
Hopefully, with more exposure to artifacts from various operating systems centralized in a single location, someone who never uses Linux might gain more familiarity with what Linux artifacts look like. Same with someone who only uses Linux and doesn't use Windows. 

Additionally, with more exposure to artifacts, hopefully those who enjoy creating tools will have sample data from which they can create a parser and share with the community. Having an artifact readily available as sample data takes one major hassle out of the way when it comes to having an idea for a parsing tool to actually creating it and sharing it. 

## DFIRArtifactMuseum Roadmap
Want to see what the future holds for the DFIRArtifactMuseum repo? Check out the [project boards](https://github.com/AndrewRathbun/DFIRArtifactMuseum/projects) where the to-do lists can be found! 

## Contributing to DFIRArtifactMuseum
Please check out [CONTRIBUTING.md](https://github.com/AndrewRathbun/DFIRArtifactMuseum/blob/main/CONTRIBUTING.md) if you want guidance on how you can contribute to the DFIRArtifactMuseum. 

If you have a sample but do not use Git, [fill in this form](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/new?template=sample.yml) instead.

## Other Projects of Interest

* [EVTX-ETW-Resources](https://github.com/nasbench/EVTX-ETW-Resources) - This repo contains XML and CSV files that contain every Event ID, Event Message, etc for every Event Provider for nearly every major version of Windows 8, 10, and 11 and Windows Server 2016, 2019, and 2022. Did you know most Event Providers in Windows are disabled? Now you have visibility into every single one that ships with Windows. Additionally, you'll never have to wonder what an Event ID means for a Provider that's native to Windows. Just search the repo and your answer will be there! [ETWProvidersManifests](https://github.com/nasbench/EVTX-ETW-Resources/tree/main/ETWProvidersManifests) will have the raw XMLs generated from [WEPExplorer](https://github.com/lallousx86/WinTools/tree/master/WEPExplorer) and [ETWEventsList](https://github.com/nasbench/EVTX-ETW-Resources/tree/main/ETWEventsList) will have the CSVs generated from those XMLs. One CSV per version of Windows will have all  event Providers and associated event IDs enumerated. 
* [VanillaWindowsRegistryHives](https://github.com/AndrewRathbun/VanillaWindowsRegistryHives) - This repo contains zip files containing raw Registry hives post-clean install and JSON dumps of these Registry hives (from the topmost ROOT key) for nearly every major version of Windows 8, 10, and 11 and Windows Server 2016, 2019, and 2022. This is a great way for seeing what's normal within the Registry before user activity kicks in.
* [VanillaWindowsReference](https://github.com/AndrewRathbun/VanillaWindowsReference) - This repo contains a CSV file that consists of a directory listing of every file that comes in a clean install for for nearly every major version of Windows 8, 10, and 11 and Windows Server 2016, 2019, and 2022. This includes filenames, parent folders, hash values, file sizes, etc for EVERY file. A perfect way to see where files are supposed to be located on Windows system. Also, once could technically generate an open source hash database of known good files from this dataset.
* [AboutDFIR - Tool Testing](https://aboutdfir.com/resources/tool-testing/) - AboutDFIR has a Tool Testing page which contains links to many other forensic images. Use them to tinker with for research or to validate your findings!
* [ArtifactParsers](https://github.com/Digital-Forensics-Discord-Server/ArtifactParsers) - Looking for a way to parse the artifacts found in this repo? Look no further! This is a comprehensive (will likely never be exhaustive) list of parsers for various artifacts, separated by whether they are CLI, GUI, or both. 

## Acknowledgements

Special thank you to [Kevin Pagano](https://twitter.com/KevinPagano3) for the [awesome logo](https://github.com/AndrewRathbun/DFIRArtifactMuseum/blob/main/DFIRArtifactMuseumLogo.jpg)!

## Licensing/Source Attribution

* Android 7-10 Images - [Digital Corpora](https://digitalcorpora.org/corpora/cell-phones) (with explicit permission from [Josh Hickman](https://twitter.com/josh_hickman1) and under public domain)
* Android 11-12 - [Josh Hickman's blog](https://thebinaryhick.blog/) (with explicit permission)
* Belkasoft CTF artifacts - [Belkasoft CTF - Insider Threat](https://belkasoft.com/ctf_march/) (with explicit permission)
* Eric Zimmerman's artifacts - [Eric Zimmerman](https://twitter.com/EricRZimmerman) (with explicit permission)
   * [AppCompatCacheParser](https://github.com/EricZimmerman/AppCompatCacheParser/tree/master/AppCompatCacheParserTest/TestFiles)
   * [JumpList](https://github.com/EricZimmerman/JumpList/tree/master/JumpList.Test/TestFiles)
   * [Lnk](https://github.com/EricZimmerman/Lnk/tree/master/Lnk.Test/TestFiles)
   * [MFT](https://github.com/EricZimmerman/MFT/tree/master/MFT.Test/TestFiles)
   * [OleCf](https://github.com/EricZimmerman/OleCf/tree/master/OleCf.Test/TestFiles)
   * [Prefetch](https://github.com/EricZimmerman/Prefetch/tree/master/Prefetch.Test/TestFiles)
   * [RBCmd](https://github.com/EricZimmerman/RBCmd/tree/master/RecycleBin.Test/TestFiles)
   * [RecentFileCacheParser](https://github.com/EricZimmerman/RecentFileCacheParser/tree/master/RecentFileCache.Test/Files)
   * [Registry](https://github.com/EricZimmerman/Registry/tree/master/Registry.Test)
   * [SDB](https://github.com/EricZimmerman/SDB/tree/c8fbacf2a5e30babf6a959c5ff7d4ed13f6fda1f/SBD.Test/Test%20Files)
* Windows Server 2003 event logs - recovered from the `boomer-win2003` memory image by Jesse Kornblum, [Digital Forensics Tool Testing](https://dftt.sourceforge.net/test13/) (released under the [GPL](http://www.gnu.org/licenses/licenses.html#GPL))
* Magnet Forensics 2021 and 2022 CTF images - [Digital Corpora](https://downloads.digitalcorpora.org/corpora/scenarios/magnet/) (with permission from Magnet Forensics, as recorded in [issue 8](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/8))
* NPS 2009 Domexusers (Windows XP) event logs - [Digital Corpora](https://digitalcorpora.org/corpora/disk-images/) (original content is [CC0 unless otherwise noted](https://digitalcorpora.org/about-digitalcorpora/terms-of-use/))
* [James Smith](https://twitter.com/DFIRmadness) - [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/) (with explicit permission)
* [Maxim Suhanov](https://twitter.com/errno_fail) - Various samples from [his GitHub repositories](https://github.com/msuhanov?tab=repositories) (with [explicit permission](https://twitter.com/errno_fail/status/1509473411793408005?s=20&t=QPEMSLpH1eLvkqcVBQQHBg))

Please see Digital Corpora's [Research Paper](https://simson.net/clips/academic/2009.DFRWS.Corpora.pdf) on `Bringing science to digital forensics with standardized
forensic corpora`
