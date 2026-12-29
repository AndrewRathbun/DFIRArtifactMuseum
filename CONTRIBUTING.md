# Contributing to DFIRArtifactMuseum

Thank you for helping! You can contribute samples, improve a README, report a mistake or suggest an artifact. For small fixes, go straight to a pull request. For large additions, please open an issue first.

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

## The Catalog

[catalog.csv](catalog.csv) is a searchable list of the samples. [catalog.md](catalog.md) lists the same folders with links. Both are built from the folder names, so you do not need to add anything. Following the folder format above is enough.

If you want to add more about a source, such as a link, when it was collected or permission to share it, add an entry to [Tools/sources.json](Tools/sources.json) under "sources". Use the name of its folder, such as `RathbunVM`. This is optional.

The [search page](https://andrewrathbun.github.io/DFIRArtifactMuseum/) uses the same details and updates itself.

After samples are added, a maintainer updates both files with:

`python Tools/catalog.py build`

If your pull request moves, renames or removes a folder, please run this yourself. Otherwise the links in catalog.md will be broken and the checks will fail.

## Opening a Pull Request

1. Keep each pull request to one artifact or topic.
2. Fill in the description and the checklist.
3. If it resolves an issue, add a line such as `This closes #123`.

GitHub then checks that:

* Every sample matches its hash, and every new sample is listed
* Every artifact folder has a README
* Links between files in the museum work
* `Tools/sources.json` has no mistakes

It also warns us if existing samples are changed, moved or removed. To check the READMEs yourself, run `python Tools/check_readmes.py` from the root of the repository.

## Reporting a Problem

If you find a mistake, or personal data in a sample, please [open an issue](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues/new/choose).

Issues are public. If you are reporting personal data, a password or a key, give the path of the file and the type of data, but do not copy the data itself into the issue.

Thank you for any contribution you make!
