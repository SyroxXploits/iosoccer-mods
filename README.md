# IOSoccer Mod Manager

IOSoccer Mod Manager is a desktop app for browsing, installing, and uninstalling community mods for [IOSoccer](https://store.steampowered.com/app/673560/IOSoccer/). It downloads each mod archive and extracts it into the game folder, then keeps a backup so the original files can be restored later.

The official catalog lives in this repository as JSON metadata. The actual mod archives are hosted on GitHub Releases and GitHub file attachments.

## Features

- Browse the official mod catalog with search and sort
- View mod details, author, tags, and gallery images
- Install ZIP mods, with RAR support through `rarfile` or WinRAR
- Uninstall a mod by restoring its backup folder
- Remember the IOSoccer game path between launches
- Check GitHub for manager updates

## Requirements

- Windows (the packaged manager is a Windows executable)
- Python 3.10+ if you run from source
- Tkinter (included with the official Windows Python installer)
- IOSoccer installed through Steam
- WinRAR only if a RAR archive cannot be extracted with `rarfile`

Python packages are listed in `requirements.txt`:

- `requests`
- `Pillow`
- `ttkbootstrap`
- `packaging`
- `rarfile`

## Install and run

### Packaged app

1. Open the [Mod Releases](https://github.com/SyroxXploits/iosoccer-mods/releases/tag/mods) page.
2. Download `IOSoccer.Mod.Manager.zip` or `IOSoccer.Mod.Manager.exe`.
3. Extract the zip if needed, then run the executable.

### From source

```bash
git clone https://github.com/SyroxXploits/iosoccer-mods.git
cd iosoccer-mods
python -m pip install -r requirements.txt
python app.py
```

On first launch, open **Settings** and set the IOSoccer game path. A typical Steam install is:

```text
C:\Program Files (x86)\Steam\steamapps\common\IOSoccer
```

Use the folder that actually contains the game files. If mods do not appear in-game, confirm that path before installing again.

## Project structure

```text
.
├── app.py                 # Tkinter mod manager
├── archive_utils.py       # Safe archive extraction helpers
├── app.spec               # PyInstaller spec for the Windows build
├── requirements.txt       # Runtime Python dependencies
├── official-mods/         # Official catalog entries (one JSON file per mod)
├── modrepo/
│   ├── mods_index.json    # List of catalog JSON URLs used by the app
│   └── app_version.json   # Latest manager version and download URL
└── tests/                 # Catalog and archive safety tests
```

Each file in `official-mods/` describes one mod: name, version, description, tags, author, download URL, and preview image. `modrepo/mods_index.json` is the list the manager fetches at startup.

## Adding a catalog mod

1. Host the mod archive somewhere the manager can download over HTTPS.
2. Add a JSON file under `official-mods/` using the same fields as the existing entries.
3. Add the raw GitHub URL for that JSON file to `modrepo/mods_index.json`.

## Build the Windows executable

```bash
python -m pip install -r requirements.txt pyinstaller
python -m PyInstaller --noconfirm --clean app.spec
```

The executable is written to `dist/`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Support

- [GitHub issues](https://github.com/SyroxXploits/iosoccer-mods/issues)
- [Discord](https://discord.gg/vSTvNs9ENJ)

## License

This repository does not currently include a license file. Until one is added, reuse of the manager source and catalog metadata is not granted by an explicit open-source license.
