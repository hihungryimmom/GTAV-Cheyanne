# Cheyanne for GTA V Enhanced

Cheyanne is an add-on ped for Story Mode. The skirt uses GTA V's native cloth physics.

[Download Cheyanne 1.0](https://github.com/hihungryimmom/GTAV-Cheyanne/releases/download/1.0/GTAV-Cheyanne.zip) · 218 MiB

## Installation

You'll need a working `mods` folder for GTA V Enhanced and a trainer that can load custom ped models.

1. Close the game and extract the ZIP into the game directory. Check that the file is at `mods/update/x64/dlcpacks/cheyanne/dlc.rpf`.
2. Open `mods/update/update.rpf` in your RPF editor. In `common/data/dlclist.xml`, add this entry inside `<Paths>` and save the archive.

   ```xml
   <Item>dlcpacks:/cheyanne/</Item>
   ```

3. Start Story Mode and use your trainer to switch to `cheyanne`.

If you're updating an existing installation, replace `dlc.rpf` and keep the existing list entry. Disable any older Cheyanne skirt physics script.

## Uninstall

Remove the `cheyanne` folder from `dlcpacks` and delete its entry from `dlclist.xml`.

## Mod files

[`ped/stream`](ped/stream) contains the model, textures and cloth data. The skirt mesh and cloth are the `lowr_000_u.ydd` and `lowr_000_u.yld` pair. [`ped/peds.meta`](ped/peds.meta) defines the ped, and [`dlc/`](dlc) contains the DLC manifests.
