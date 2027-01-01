# The Museum App

This Windows app downloads samples from the museum without any Git commands. You choose the samples, and it downloads only those and checks every file against the museum's hashes.

## What You Need

* Windows 10 or 11
* [Python](https://www.python.org/downloads/windows/) 3.8 or later. The installer from python.org has everything the app uses
* [Git](https://git-scm.com/downloads/win) 2.29 or later

## Starting It

1. Open [museum_app.py](museum_app.py) on GitHub and select the download button (Download raw file).
2. Open the folder where you saved it, and double-click `museum_app.py`. You can also run `py museum_app.py` in a terminal.

The app is one file, so there is nothing to install. A black window opens with it. Leave that one open while you use the app.

## Downloading Samples

1. **Choose samples.** Use Find, System and Source to make the list shorter. Click the box next to a sample, or press Space, to choose it. The total size is at the bottom. Save list keeps your choice in a text file, and Load list opens it again.
2. **Save folder.** Choose where to save the samples. While it downloads, the app needs about twice the size of the samples.
3. **Download.** You can stop at any time. Files that are finished are kept, and the next download continues from there.
4. **Results.** Every file is read back from your disk and compared with the museum's `SHA256SUMS.txt`.

| Result | What it means |
|---|---|
| Match | Your copy is the same as the museum's |
| Different | Your copy is not the same. If you did not change it yourself, download it again |
| Missing | The file is not on your disk. The line's details say why |
| Not saved | The file could not be saved or checked. The line's details say why |

Save report makes a CSV file with the result, both hashes and the source of every file.

The samples keep the museum's folders, such as `Windows\Prefetch\Win11\RathbunVM`. The app also saves `museum-samples.json` next to them. It records where each file came from, the version of the museum, and the SHA-256. Keep it there, because the app uses it to find updates.

## Checking for Updates

Select Check for updates to see:

* If there is a new version of the app. It never updates itself: download the file again to replace it
* Which samples are new in the museum
* If the samples in your save folder have changed in the museum, and a button to update them

## Good to Know

* **Your changes are safe.** The app never replaces a file that you changed, unless you ask it to. Then it keeps your copy with `.old` at the end of its name.
* **Antivirus programs** can remove some samples, because they show what attackers do. The app shows those files as Missing. Use a test computer or virtual machine for them.
* **Privacy.** The app connects to GitHub to get the list, the samples and the version number. It sends nothing about you or your files, and needs no account. It gets the list when it starts, and only looks for updates when you ask.
* **Screen readers.** Windows screen readers cannot read much of this kind of app. The [live page](https://andrewrathbun.github.io/DFIRArtifactMuseum/) works better with them, and it can also copy the Git commands for you.
* **Settings** are kept in `%APPDATA%\DFIRArtifactMuseum`. To remove the app, delete that folder and `museum_app.py`.

A match shows that your copy is the same as the museum's. It does not show that the museum's copy is the same as what was first collected.

If something does not work, select Show log in the results and [open an issue](https://github.com/AndrewRathbun/DFIRArtifactMuseum/issues). The log can have your Windows user name in the folder path, so remove that first.
