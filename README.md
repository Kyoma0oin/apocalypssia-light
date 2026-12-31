# Apocalypssia Light (unofficial local utility)

Apocalypssia is made by Truyty. Download the original 5.39 ZIP from the [official CurseForge release](https://www.curseforge.com/minecraft/modpacks/apocalypssia/files/10436277). This repository does not redistribute the modpack, its assets or mods. The original is All Rights Reserved.

## Reduce the ZIP locally

1. Install/use Python 3 (no external packages required).
2. Download `lighten.py` from this repository and put it next to the original ZIP.
3. Run `python lighten.py Apocalypssia-5.39.zip` (on Windows `py lighten.py Apocalypssia-5.39.zip`).
4. Import the generated `Apocalypssia-5.39-Light.zip` in your CurseForge-compatible launcher.

The utility removes an unreferenced menu background video and generated QuantifiedAPI cache. The manifest, all 274 mod references, remaining configurations and assets are left unchanged. Tested output: 942,718,008 bytes for the original 1,286,577,401-byte archive. Installed size will be larger; this is not a dedicated-server pack. The utility refuses to overwrite an existing output and checks the retained files by CRC.
