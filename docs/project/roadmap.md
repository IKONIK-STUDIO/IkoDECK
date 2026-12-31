# Development Roadmap

This document tracks the development milestones, implementation
progress and remaining validation tasks of IkoDECK.

## Project Status

**Current milestone:** v1.0.0 — Initial Release

IkoDECK has reached its first public release milestone. The hardware
designs, ESP32 firmware, Windows desktop application, enclosure models
and project documentation are available in the repository.

Core hardware functionality has been tested using a breadboard
prototype. Manufacturing and validation of the final custom PCBs
and complete enclosure remain pending.

## Status Definitions

| Status | Description |
| :--- | :--- |
| ✅ Done | Implementation or design work has been completed. |
| 🧪 Testing | Implementation is complete and validation is underway. |
| 🚧 In Progress | Work has started and is still ongoing. |
| 📋 Planned | Work has been identified but has not started yet. |

Implementation and physical validation are tracked separately.

---

## Phase 1 — Hardware Design and Engineering

| Task | Status |
| :--- | :--- |
| Define hardware requirements and system architecture | ✅ Done |
| Select the ESP32 development board | ✅ Done |
| Select the TFT display and microSD module | ✅ Done |
| Design the six-button matrix | ✅ Done |
| Design the dual rotary encoder layout | ✅ Done |
| Design the Main PCB | ✅ Done |
| Design the Matrix PCB | ✅ Done |
| Create KiCad schematics and source files | ✅ Done |
| Prepare Gerber manufacturing archives | ✅ Done |
| Design PCB mounting points and spacer layout | ✅ Done |
| Verify physical compatibility with manufactured components | 📋 Planned |

**Resources**

- [Hardware](../../hardware/)
- [PCB Designs](../../hardware/pcb/)
- [Gerber Files](../../hardware/pcb/Gerber/)
- [Bill of Materials](../../BOM/BOM.csv)

---

## Phase 2 — Mechanical Design and CAD

| Task | Status |
| :--- | :--- |
| Design the enclosure and internal layout | ✅ Done |
| Design the front panel | ✅ Done |
| Design the transparent button cap mechanism | ✅ Done |
| Design the side panels and enclosure components | ✅ Done |
| Design the rotary encoder stands | ✅ Done |
| Design the USB-C extension mounting solution | ✅ Done |
| Create the complete assembly model | ✅ Done |
| Export STEP and STL files | ✅ Done |
| Create individual component renders | ✅ Done |
| Create assembled device renders | ✅ Done |
| Validate printed component tolerances | 📋 Planned |
| Validate button travel and mechanical stability | 📋 Planned |
| Verify final enclosure compatibility | 📋 Planned |

**Resources**

- [3D Models](../../hardware/3d-models/)
- [STEP Files](../../hardware/3d-models/step/)
- [STL Files](../../hardware/3d-models/stl/)
- [Component Renders](../../images/renders/)
- [Finished Build Renders](../../images/finished-build/)

---

## Phase 3 — ESP32 Firmware

| Task | Status |
| :--- | :--- |
| Set up the PlatformIO development environment | ✅ Done |
| Configure ESP32 GPIO assignments | ✅ Done |
| Implement the 2 × 3 button matrix | ✅ Done |
| Implement button debouncing | ✅ Done |
| Implement individual button identification | ✅ Done |
| Implement dual rotary encoder support | ✅ Done |
| Implement rotary encoder push-button detection | ✅ Done |
| Implement serial communication | ✅ Done |
| Implement microSD storage management | ✅ Done |
| Implement shared SPI bus initialization | ✅ Done |
| Implement ILI9488 TFT display support | ✅ Done |
| Implement RGB565 image reception | ✅ Done |
| Implement image transfer verification | ✅ Done |
| Implement automatic display updates | ✅ Done |
| Implement firmware error reporting | ✅ Done |
| Test core functionality on a breadboard prototype | ✅ Done |
| Validate firmware on the manufactured PCBs | 📋 Planned |

**Resources**

- [Firmware](../../firmware/IkoDECK/)
- [Firmware Source Code](../../firmware/IkoDECK/src/)
- [Firmware Headers](../../firmware/IkoDECK/include/)

---

## Phase 4 — Communication Protocol

| Task | Status |
| :--- | :--- |
| Define serial communication settings | ✅ Done |
| Implement device initialization handshake | ✅ Done |
| Implement picture update handshake | ✅ Done |
| Define binary RGB565 image transfers | ✅ Done |
| Implement image transfer acknowledgements | ✅ Done |
| Implement failed image transfer retries | ✅ Done |
| Define individual key press messages | ✅ Done |
| Define rotary encoder messages | ✅ Done |
| Implement image transfer timeout handling | ✅ Done |
| Test six-image transfer and display indexing on the prototype | ✅ Done |
| Validate connection recovery and interrupted transfers | 🧪 Testing |
| Complete end-to-end testing with the Windows application | 🧪 Testing |

**Resources**

- [Communication Protocol](../architecture/communication-protocol.md)
- [System Overview](../architecture/system-overview.md)
- [Architecture Diagrams](../../images/diagrams/)

---

## Phase 5 — Windows Desktop Application

| Task | Status |
| :--- | :--- |
| Set up the Python desktop application | ✅ Done |
| Implement the PySide6 graphical interface | ✅ Done |
| Create the Setup, Keys and Debug pages | ✅ Done |
| Implement automatic serial device discovery | ✅ Done |
| Implement manual serial port selection | ✅ Done |
| Implement individual key configuration | ✅ Done |
| Implement graphical application selection | ✅ Done |
| Implement application launching | ✅ Done |
| Implement PNG and JPG image importing | ✅ Done |
| Implement image resizing to 131 × 131 pixels | ✅ Done |
| Implement RGB565 image conversion | ✅ Done |
| Implement six-image uploads | ✅ Done |
| Implement image transfer retries | ✅ Done |
| Implement persistent key bindings | ✅ Done |
| Implement rotary encoder event handling | ✅ Done |
| Implement Windows volume and mute controls | ✅ Done |
| Implement the volume overlay | ✅ Done |
| Implement debug logging and log export | ✅ Done |
| Integrate application branding | ✅ Done |
| Create the automated Windows build workflow | ✅ Done |
| Validate the packaged Windows executable | 📋 Planned |
| Complete application and device integration testing | 🧪 Testing |

**Resources**

- [Desktop Application](../../desktop/)
- [Installation Guide](../usage/installation.md)
- [User Guide](../usage/user-guide.md)
- [Windows Build Workflow](../../.github/workflows/build-windows.yml)

---

## Phase 6 — Prototyping and Physical Construction

| Task | Status |
| :--- | :--- |
| Acquire core electronic components | ✅ Done |
| Assemble a breadboard prototype | ✅ Done |
| Upload and run the ESP32 firmware | ✅ Done |
| Test button matrix functionality | ✅ Done |
| Test rotary encoder functionality | ✅ Done |
| Test TFT display communication | ✅ Done |
| Test microSD initialization and storage | ✅ Done |
| Test individual image placement and indexing | ✅ Done |
| Verify shared SPI operation | ✅ Done |
| Acquire remaining production components | 📋 Planned |
| Manufacture the Main and Matrix PCBs | 📋 Planned |
| Manufacture the enclosure and button caps | 📋 Planned |
| Solder and assemble the final PCBs | 📋 Planned |
| Assemble the complete physical device | 📋 Planned |
| Validate all six physical button mechanisms | 📋 Planned |
| Perform extended reliability testing | 📋 Planned |
| Document the finished physical build | 📋 Planned |

### Prototype Validation

The breadboard prototype demonstrated the core functionality of
the IkoDECK hardware, including physical inputs, display rendering,
microSD storage and serial image transfers.

Testing also helped identify and resolve wiring and power distribution
issues before final PCB manufacturing.

The final custom PCB assembly and enclosure still require physical
validation.

---

## Phase 7 — Documentation and Media

| Task | Status |
| :--- | :--- |
| Document the project overview | ✅ Done |
| Document project goals and requirements | ✅ Done |
| Document the system architecture | ✅ Done |
| Document the serial communication protocol | ✅ Done |
| Prepare the bill of materials | ✅ Done |
| Create the assembly guide | ✅ Done |
| Create the wiring guide | ✅ Done |
| Create the troubleshooting guide | ✅ Done |
| Create installation and usage documentation | ✅ Done |
| Document the development environment | ✅ Done |
| Collect component specifications and references | ✅ Done |
| Create hardware and communication diagrams | ✅ Done |
| Create assembly illustrations | ✅ Done |
| Create PCB and mechanical renders | ✅ Done |
| Create promotional materials and branding | ✅ Done |
| Create the English demonstration video | ✅ Done |
| Create the Hungarian demonstration video | ✅ Done |
| Create contribution guidelines | ✅ Done |
| Create the security policy | ✅ Done |
| Document AI usage | ✅ Done |
| Create GitHub issue and pull request templates | ✅ Done |
| Prepare the project changelog | ✅ Done |
| Prepare the final project README | ✅ Done |
| Add photographs of the manufactured device | 📋 Planned |

**Resources**

- [Documentation](../)
- [Assembly Guide](../assembly/assembly-guide.md)
- [Wiring Guide](../assembly/wiring-guide.md)
- [Troubleshooting](../assembly/troubleshooting.md)
- [Reference Materials](../../references/)
- [Media](../../media/)

---

## Phase 8 — Initial Public Release

| Task | Status |
| :--- | :--- |
| Integrate firmware into the main branch | ✅ Done |
| Integrate the desktop application into the main branch | ✅ Done |
| Publish hardware design sources | ✅ Done |
| Publish manufacturing files | ✅ Done |
| Publish mechanical design files | ✅ Done |
| Prepare release documentation | ✅ Done |
| Configure automated Windows builds | ✅ Done |
| Create the v1.0.0 release tag | ✅ Done |
| Publish the initial GitHub Release | ✅ Done |
| Verify the downloadable Windows executable | ✅ Done |

The initial release provides the source code, hardware designs,
manufacturing files and documentation required to reproduce
and further develop IkoDECK.

Final physical construction and long-term reliability testing
will continue after the initial release.

---

## Future Development

The following improvements may be considered after the initial
hardware has been manufactured and validated.

### Hardware

- Improve mechanical tolerances based on physical testing.
- Refine button stability and tactile feedback.
- Evaluate enclosure durability.
- Optimize PCB layouts based on manufacturing feedback.

### Firmware

- Improve serial connection recovery.
- Optimize image transfer performance.
- Improve storage error recovery.
- Reduce unnecessary image transfers.
- Evaluate additional diagnostic capabilities.

### Desktop Application

- Add multiple configuration profiles.
- Add automatic profile switching.
- Support additional configurable button actions.
- Expand rotary encoder customization.
- Improve device connection recovery.
- Improve application usability and accessibility.

### Documentation

- Add photographs of the physical assembly process.
- Publish real-world hardware testing results.
- Document manufacturing feedback and hardware revisions.
- Expand troubleshooting documentation based on user feedback.

These improvements are potential future development directions.
Their implementation depends on testing results, available resources
and project priorities.

---

## Roadmap Maintenance

- Update milestones when their actual status changes.
- Track implementation and physical validation separately.
- Record completed releases in the [Changelog](../../CHANGELOG.md).
- Avoid speculative completion dates.
- Keep the roadmap consistent with the repository and physical hardware.

---

[Back to the project README](../../README.md)