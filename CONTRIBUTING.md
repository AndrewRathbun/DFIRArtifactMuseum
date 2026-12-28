# Contributing to DFIRArtifactMuseum
This will be created in the very near future. Thank you for your patience! 

In the meantime, please gather as many artifacts as you can and store them in the following format when you do a PR:

`OS\ArtifactType\OSVersion\Artifact.db`

For instance:

`Windows\JumpLists\Win10\5f7b5f1e01b83767.automaticDestinations-ms`

## Adding Documentation

If you are contributing a new Artifact, please use the [ArtifactTemplate.md](https://github.com/AndrewRathbun/DFIRArtifactMuseum/blob/main/.github/ArtifactTemplates.md) document as the README in that artifact's folder.

If you are contributing to an Operating System, please consider updating the associated README, if it makes sense.

## Adding Hashes

Each artifact folder, such as `Windows/LNK`, has a `SHA256SUMS.txt` file that lists the SHA-256 of every sample in it. After adding samples, update the list from the root of the repository with Python 3.8 or later:

`python Tools/sha256_lists.py update Windows/LNK`

To check every list:

`python Tools/sha256_lists.py check`

The hashes show that a sample has not changed since its list was made. They do not show that it matches what was originally collected, so please add the original hash to your README if you have it.

Thank you for any contribution you make! 
