# IkoDECK Desktop Application

The desktop application is a Python/PySide6 GUI for connecting to an IkoDECK, assigning images to its six keys, uploading those images, and handling control events. The current source is run directly from Python; no packaged installer or executable release is provided.

## Requirements

- Python 3.10 or newer
- Windows for the current host-action implementation (the application uses `os.startfile`, Notepad, and Windows audio APIs)
- A USB data cable and an ESP32 running the IkoDECK firmware

Install the declared dependencies from this directory:

```sh
python -m pip install -r requirement.txt
```

Run the GUI with:

```sh
python GUI.py
```

`main.py` is an unfinished serial test script and is not the GUI entry point.

## Application pages

- **Setup:** scan for the deck or select a serial port manually, then connect at 115200 baud.
- **Keys:** choose an image for each of the six keys. PNG and JPG files are accepted and resized to 131 × 131 pixels. **Send to deck** uploads all six slots; empty slots are sent as black images.
- **Debug:** inspect serial and input logs, send raw text commands, and save the visible log.

Encoder 1 changes the Windows output volume; pressing it toggles mute. Encoder 2 reports its position in the interface but does not currently have a host action. Key events use a saved executable binding when configured; otherwise key 1 opens Notepad, key 2 writes a placeholder message, and keys 3–6 have no default action.

## Local data

Application data is stored under `%APPDATA%/IkoDECKapp` (or the user's home directory fallback): imported/resized images, the device layout file, and `bindings.json`. The layout currently uses 131 × 131 pixel key images. Debug log dumps are written under `desktop/logs/`.

## Related documentation

- [Installation and first launch](../docs/usage/installation.md)
- [User guide](../docs/usage/user-guide.md)
- [Serial protocol](../docs/architecture/communication-protocol.md)
