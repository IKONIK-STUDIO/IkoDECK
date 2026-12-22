# Third-Party Software Libraries

This document records libraries declared or planned for IkoDECK. Versions and statuses reflect the dependency files in the repository; an unpinned dependency may resolve to a different release in another build environment.

## Desktop Application (`desktop/`)

| Library | Version / status | Component | Purpose | License | Official link |
|---|---|---|---|---|---|
| PySide6 | Planned; version not selected | `desktop/` | Planned graphical user interface | To be reviewed when selected | [Qt for Python documentation](https://doc.qt.io/qtforpython-6/) |

The desktop application has not been implemented yet, so it has no dependency declaration.

## ESP32 Firmware (`firmware/`)

| Library | Version / status | Component | Purpose | License | Official link |
|---|---|---|---|---|---|
| TFT_eSPI | 2.5.43; configured as `^2.5.43` | `firmware/` | TFT graphics and display control | FreeBSD license; the distribution also contains MIT- and BSD-licensed components and notices | [Bodmer/TFT_eSPI](https://github.com/Bodmer/TFT_eSPI) |
| pyserial | Unpinned in `firmware/tests/requirements.txt` | `firmware/tests/` | Serial communication for the manual test tools | BSD-3-Clause | [pyserial project](https://github.com/pyserial/pyserial) |

The firmware uses the Arduino framework's `SD` and `SPI` libraries. They are provided by the configured ESP32 platform and are not listed as separately versioned dependencies in `platformio.ini`.

## License Notes

The repository's project license is in [`../../LICENSE`](../../LICENSE). Third-party libraries retain their own licenses and notices; check the relevant upstream license files when distributing them. PySide6's licensing must be reviewed after the project selects and declares a version.
