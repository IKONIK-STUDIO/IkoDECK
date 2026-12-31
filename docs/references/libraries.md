# Third-Party Software Libraries

This document records dependencies declared by the current desktop and firmware projects. Desktop versions are not pinned in `desktop/requirement.txt`; firmware platform versions are not pinned in `platformio.ini`.

## Desktop application

| Library | Declaration | Purpose | Official project |
|---|---|---|---|
| PySide6 | `PySide6` | Desktop GUI | [Qt for Python](https://doc.qt.io/qtforpython-6/) |
| pyserial | `pyserial` | USB serial port discovery and communication | [pySerial](https://pyserial.readthedocs.io/) |
| Pillow | `Pillow` | Image loading, resizing, and RGB565 preparation | [Pillow](https://pillow.readthedocs.io/) |
| pycaw | `pycaw` | Windows audio volume and mute control | [pycaw](https://github.com/AndreMiras/pycaw) |
| comtypes | `comtypes` | Windows COM access used by pycaw | [comtypes](https://github.com/enthought/comtypes) |

Install these dependencies from `desktop/` with `python -m pip install -r requirement.txt`.

## ESP32 firmware

| Library | Declaration | Purpose | Official project |
|---|---|---|---|
| TFT_eSPI | `bodmer/TFT_eSPI@^2.5.43` | ILI9488 TFT drawing | [Bodmer/TFT_eSPI](https://github.com/Bodmer/TFT_eSPI) |
| Arduino `SD` and `SPI` | Supplied by the ESP32 Arduino framework | SD storage and shared SPI bus | [Arduino-ESP32](https://github.com/espressif/arduino-esp32) |

The PlatformIO `espressif32` platform is not pinned to a specific version.

## License notes

Check upstream license files when distributing third-party libraries. The application currently targets Windows because its host actions use Windows APIs. PySide6's licensing should be reviewed for the intended distribution model.
