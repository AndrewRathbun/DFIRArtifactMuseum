# Google Takeout

## Description

Google Takeout lets people download a copy of the data in their Google account. This subfolder contains three exports from one test account, and the email from each export in two other formats.

**Location:** Google Takeout is a cloud export, so it has no fixed location on a computer. Look for names like `takeout-20241102T042057Z-001.zip`, often in the Downloads folder.

**For examiners:**

* An export only includes the Google services that the person chose. A missing service does not mean that it was not used.
* The time in the `.zip` name is in UTC. The `Z` at the end means UTC.
* `archive_browser.html` lists what is in the export, so it is a good place to start.
* Email is in one `.mbox` file. Gmail labels, such as Inbox, Unread and Spam, are in the `X-Gmail-Labels` header of each message.
* The `My Activity` folder has a record of actions in Google services, including searches and Takeout itself.
* An export can contain a lot of private data. Do not share one from a real account.

## Samples

| Export | Emails | Zip file in `RawExport` | Email file in `mbox` |
|---|---|---|---|
| 1 | 107 | `takeout-20241102T042057Z-001.zip` | `All_mail_Including_Spam_and_Trash_20241102.mbox` |
| 2 | 116 | `takeout-20241102T152957Z-001.zip` | `All_mail_Including_Spam_and_Trash_20241102-2.mbox` |
| 3 | 481 | `takeout-20241106T151517Z-001.zip` | `All_mail_Including_Spam_and_Trash_20241106.mbox` |

Each folder has a subfolder named after the test account, `digitalforensicstestdata@gmail.com`.

* **`RawExport`** has the original exports. They also include data from other services, such as Chrome, Maps, Calendar and My Activity.
* **`mbox`** has the email file from each export. These files are identical to the ones inside the zip files.
* **`PST`** has the same email converted to Outlook format. **These files are not exact copies.** They were made with a trial version of Aid4Mail, which shortens subjects, replaces the sender's address and can remove large attachments. See the [mbox README](mbox/README.md) for details.

The three exports show the same account at different times, so they are useful for testing how a tool compares them.

SHA-256 hashes for the samples are in `SHA256SUMS.txt`.

## Documentation

* [How to download your Google data](https://support.google.com/accounts/answer/3024190), Google
* [The application/mbox Media Type (RFC 4155)](https://datatracker.ietf.org/doc/html/rfc4155)
* [Outlook Personal Folders (.pst) File Format](https://learn.microsoft.com/en-us/openspecs/office_file_formats/ms-pst/141923d5-15ab-4ef1-a524-6dce75aae546), Microsoft
* LEAPP tool: Brignoni, A., & RLEAPP contributors. RLEAPP: Returns, Logs, Events and Protobuf Parser [Computer software]. https://github.com/abrignoni/RLEAPP. Its Chrome history parser looks for `BrowserHistory.json`, but these exports use the name `History.json`, so check that file yourself.
* Viewer: [Windows MBox Viewer](https://sourceforge.net/projects/mbox-viewer/)

## Acknowledgments

* Andrew Rathbun, who added the samples
