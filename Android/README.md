# DFIRArtifactMuseum
The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

# Acknowledgments

* Josh Hickman
    * Many iOS and Android artifacts come from his public images, which can be found [here](https://thebinaryhick.blog/public_images/)

## Known Issues

**Some databases have no tables.** These files are valid SQLite databases, but they are empty. All of them are identical, except for the Android 11 file:

* `Android9/JoshHickman`: `alarms.db`, `btopp.db`, `carrierIdentification.db`, `CarrierInformation.db`, `modem_configs.db` and `slices_index.db`
* `Android10/JoshHickman` and `Android11/JoshHickman`: `sulogs.db`

They use SQLite's write-ahead log mode, so their data may have been in `-wal` files that were not collected with them. An empty result from a parser is expected for these samples.
