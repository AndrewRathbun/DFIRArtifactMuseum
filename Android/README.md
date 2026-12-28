# DFIRArtifactMuseum
The goal of this repo is to archive artifacts from all versions of various OS's and categorizing them by type. This will help with artifact validation processes as well as increase access to artifacts that may no longer be readily available anymore. 

# Acknowledgments

* Josh Hickman
    * Many iOS and Android artifacts come from his public images, which can be found [here](https://thebinaryhick.blog/public_images/)

## Databases that need their `-wal` files

Eight databases look empty when they are opened without their `-wal` files. All of their tables and data are in the `-wal` files:

* `Android9/JoshHickman`: `alarms.db`, `btopp.db`, `carrierIdentification.db`, `CarrierInformation.db`, `modem_configs.db` and `slices_index.db`
* `Android10/JoshHickman` and `Android11/JoshHickman`: `sulogs.db`

Keep the files together. These samples are a good test of whether a tool reads `-wal` files. The README in each folder says what to expect.
