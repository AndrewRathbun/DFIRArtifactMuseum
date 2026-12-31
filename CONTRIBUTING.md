# Contributing to DFIRArtifactMuseum

Thank you for helping! You can contribute samples, improve a README, report a mistake or suggest an artifact. For small fixes, go straight to a pull request. For large additions, please open an issue first.

If you do not use Git, you can [offer a sample with a form](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/new?template=sample.yml). To see what the museum is looking for, select Artifact Bounty on the [live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/).

## Before You Share a Sample

Anything published here can be copied right away, and it stays in the repository's history even if it is deleted later. Please check these two things first.

**Privacy**

* Use a test computer, phone or account with made-up data whenever you can.
* Never share data from a real case, a client, an employer or another person.
* Look for names, email addresses, phone numbers, locations, messages, browsing history, passwords, tokens and keys. Check inside databases and archives too, including deleted records.
* If you remove or change anything, say so in the README. Changing a file can also change how a parser reads it.

**Permission**

* Only share files you made yourself, or that you are allowed to share.
* If a sample comes from someone else, such as a public disk image or a CTF, name the source, link to it and include its license or terms.
* The MIT license of this repository does not automatically apply to samples made by other people.

## Where to Put Files

Use this format:

`OS\ArtifactType\OSVersion\Artifact`

For instance:

`Windows\JumpLists\Win10\5f7b5f1e01b83767.automaticDestinations-ms`

If there is more than one source for the same version, add a folder for the computer or scenario:

`Windows\Prefetch\Win11\RathbunVM\...`

## Keep Related Files Together

Some artifacts need more than one file. If a file is missing, data can be lost. Collect these together and keep their original names:

| Artifact | Also include, if present |
|---|---|
| SQLite databases | `-wal`, `-shm` and `-journal` files |
| ESE databases, such as SRUM | Log files (`.log`, `.chk`, `.jrs`, `.jfm`) |
| Registry hives | `.LOG1` and `.LOG2` files |
| LevelDB | The whole folder |

Please do not open samples in a program that might change them. For example, opening a SQLite database can merge its `-wal` file. Work on a copy instead.

## Adding Documentation

Every artifact folder needs a README. If you are contributing a new artifact, start with the [ArtifactTemplates.md](https://github.com/AndrewRathbun/DFIRArtifactMuseum/blob/main/.github/ArtifactTemplates.md) document. [Windows/Prefetch](https://github.com/AndrewRathbun/DFIRArtifactMuseum/tree/main/Windows/Prefetch) is a good example.

Please include what you know about each sample:

* Operating system, version and build
* Where the file came from on the computer or phone
* How it was collected, with the name and version of the tool
* When it was collected, with the time zone
* What was done to create it, such as "opened Notepad twice"
* Anything unusual, such as a damaged or empty file
* Who made it

If you do not know something, write "unknown" instead of guessing. If a sample was made by an AI or edited by hand, say so clearly at the top of the README.

If you are contributing to an operating system, please consider updating the associated README, if it makes sense.

## Large Files

GitHub does not accept files over 100 MB. Compress large samples, or host them somewhere else and add a README with the link, file size and SHA-256 hash.

## Adding Hashes

Each artifact folder, such as `Windows/LNK`, has a `SHA256SUMS.txt` file that lists the SHA-256 of every sample in it. After adding samples, update the list from the root of the repository with Python 3.8 or later:

`python Tools/sha256_lists.py update Windows/LNK`

If the artifact folder is new and has no list yet, use this instead:

`python Tools/sha256_lists.py create`

To check every list:

`python Tools/sha256_lists.py check`

The hashes show that a sample has not changed since its list was made. They do not show that it matches what was originally collected, so please add the original hash to your README if you have it.

## Checking for Private Data and Damage

Pull requests are public. Before you open one, check your samples from the root of the repository:

`python Tools/check_samples.py Windows/LNK/Win11`

| Result | What it means |
|---|---|
| `FAIL` | An access token or private key, a file that has only zeros, or a damaged database. Do not add the sample. If the damage is part of the sample, explain it in your pull request. |
| `WARNING` | Something to look at, such as phone numbers, email addresses, passwords, voicemail transcripts, a database without its `-wal` file, or a file that is not what its name says. |
| `NOT CHECKED` | The script could not look inside, for example an archive with a password. Check those files yourself. |

To check inside `.7z` and `.rar` files, install [7-Zip](https://www.7-zip.org/) first. GitHub already has it.

The script never shows the data it finds. It cannot tell real data from made-up data, and it does not find everything, so please read your samples too.

## The Catalog

The [live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/) shows the catalog of samples. It is built from the folder names and updates itself, so you do not need to add anything. Following the folder format above is enough.

If you want to add more about a source, such as a link, when it was collected or permission to share it, add an entry to [Tools/sources.json](Tools/sources.json) under "sources". Use the name of its folder, such as `RathbunVM`. This is optional.

The repository also has two copies of the catalog, [catalog.csv](catalog.csv) and [catalog.md](catalog.md). After samples are added, a maintainer updates them with:

`python Tools/catalog.py build`

If your pull request moves, renames or removes a folder, please run this yourself. Otherwise the links in catalog.md will be broken and the checks will fail.

Other tools can use the live page's list of samples. If you change its fields, follow [the guide to samples.json](Tools/samples-json.md) and update it.

## The Artifact Bounty List

The samples under Artifact Bounty on the live page come from [Tools/wanted.json](Tools/wanted.json). Each one belongs to an open issue. If your pull request adds a sample from this list, remove its entry or the versions you added. Maintainers can add new entries. There is no cash reward.

## The Tools List

The tools shown with a sample on the live page come from [Tools/parsers.json](Tools/parsers.json). You do not need to change it to add a sample. New samples get the tools that are listed for the folder they are in.

To add a tool, add it under `tools`, then under each folder it is for. The same rules apply to every tool:

* It is free, and its source code is public
* Its own documentation or code shows that it is made for that kind of file
* `runs` is `command line`, `desktop app` or `web interface`, and can have more than one
* `status` is `alpha` if its authors call it that, or `archived` if its repository is archived

If a tool only reads some of the files, use a note: `{"tool": "Name", "note": "Reads ..."}`. A folder with its own list does not also use the list of the folder above it. Many of the tools were found through [ArtifactParsers](https://github.com/Digital-Forensics-Discord-Server/ArtifactParsers).

## Opening a Pull Request

1. Keep each pull request to one artifact or topic.
2. Fill in the description and the checklist.
3. If it resolves an issue, add a line such as `This closes #123`.

GitHub then checks that:

* Every sample matches its hash, and every new sample is listed
* Every artifact folder has a README
* Links between files in the museum work
* `Tools/sources.json` has no mistakes
* New and changed samples have no access tokens, files with only zeros or damaged databases

It also warns us about possible personal data and missing `-wal` files, and if existing samples are changed, moved or removed. To check the READMEs yourself, run `python Tools/check_readmes.py` from the root of the repository.

## Reporting a Problem

If you find a mistake, or personal data in a sample, please [open an issue](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/new/choose).

Issues are public. If you are reporting personal data, a password or a key, give the path of the file and the type of data, but do not copy the data itself into the issue.

Thank you for any contribution you make!
