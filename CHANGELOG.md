# Changelog

All notable changes to IkoDECK are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [1.0.0] - 2026-12-31

### Initial release

The first public release of IkoDECK includes the ESP32 firmware,
Windows desktop application, custom PCB designs, 3D-printable
enclosure models and supporting documentation.

This release represents the initial design and software milestone.
Physical assembly and complete hardware validation remain pending.

### Added

- English and Hungarian product showcase animations.
- Complete repository README.
- Windows executable packaging with bundled graphical assets.
- Updated project and development documentation.
- Added English and Hungarian project demonstration videos.
- Added per-key application selection through the graphical interface.
- Added the final project README and updated development roadmap.

### Development history

### 2026-12-31 — Desktop integration and project documentation

#### Added

- Merged the Windows desktop application into the main branch.
- Added a GitHub Actions workflow for building Windows executables and
  creating GitHub Releases from version tags.
- Added the bill of materials with component quantities, pricing and
  supplier references.
- Added assembly instructions, troubleshooting documentation and updated
  wiring diagrams.
- Added system architecture, image data flow and serial protocol diagrams.
- Added component specifications, manufacturer datasheets and design
  references.
- Added assembly illustrations and finished-build CAD renders.

#### Changed

- Improved firmware error reporting and storage-related error handling.
- Updated the desktop interface and integrated application branding.

### 2026-12-30 — Enclosure design and hardware revisions

#### Added

- Added complete enclosure models in STEP and STL formats.
- Added the assembled enclosure model and individual printable panels.
- Added dedicated rotary encoder stands.
- Added desktop rotary encoder support and a volume overlay.
- Added updated hardware renders and promotional materials.

#### Changed

- Revised the Main and Matrix PCB layouts and regenerated their Gerber files.
- Updated the front panel and button cap models.

#### Fixed

- Corrected RGB565 byte ordering when rendering images on the TFT display.

### 2026-12-29 — Mechanical design

#### Added

- Added the initial front panel and button cap CAD models.
- Added renders of the individual mechanical components.

#### Changed

- Revised the PCB design to improve mechanical integration.

### 2026-12-28 — PCB designs and desktop GUI

#### Added

- Added the Main and Matrix PCB designs, schematics and KiCad project files.
- Added manufacturing-ready Gerber archives for both PCB designs.
- Implemented the initial PySide6 desktop interface with serial connection
  management, image selection, image transfer and serial logging.

#### Fixed

- Corrected desktop log saving functionality.

### 2026-12-23 to 2026-12-24 — Hardware compatibility and communication

#### Changed

- Updated GPIO assignments for the button matrix and rotary encoders.
- Moved the second encoder push button to GPIO21.
- Restored the first button matrix row to GPIO32.
- Started development of the graphical desktop interface.

#### Fixed

- Improved shared SPI bus initialization for the TFT display and microSD
  module.
- Added explicit chip select handling during peripheral initialization.
- Improved SD card initialization diagnostics.

### 2026-12-22 — Display and rotary encoder support

#### Added

- Implemented rotary encoder input handling.
- Added TFT image rendering functionality.
- Added automatic display refresh after a successful six-image update.

### 2026-12-21 — Firmware testing

#### Added

- Created a Python-based firmware testing suite.
- Added serial handshake and connection tests.
- Added protocol, image transfer, update and storage tests.
- Added test image generation and a command-line test runner.

### 2026-12-19 to 2026-12-20 — Image transfer and desktop communication

#### Added

- Implemented the image update process between the desktop application
  and ESP32 firmware.
- Added desktop image processing and upload functionality.
- Added serial terminal logging utilities.

#### Fixed

- Improved detection and reporting of incomplete image transfers.

### 2026-12-18 — Firmware foundation

#### Added

- Created the PlatformIO firmware project for the ESP32.
- Implemented the initial GPIO configuration and button matrix scanning.
- Added microSD storage management and shared SPI initialization.
- Started development of the serial communication protocol and image manager.
- Added automatic device discovery on the desktop side.

### 2026-12-16 to 2026-12-17 — Project initialization

#### Added

- Created the IkoDECK repository and initial project structure.
- Established the project roadmap and development guidelines.
- Added contribution guidelines, issue templates and a pull request template.
- Added initial hardware wiring documentation and BOM guidelines.
