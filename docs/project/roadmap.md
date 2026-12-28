# Development Roadmap

This document tracks the development phases, milestones, and current status of the IkoDECK project.

## Status Definitions

| Status | Description |
| :--- | :--- |
| Planned | The task has been identified but work has not started. |
| In Progress | The task is currently being worked on. |
| Testing | The task has been implemented and is being tested. |
| Done | The task has been completed. |

Firmware implementation statuses refer to functionality present in the source. Hardware and end-to-end testing are tracked separately.

## Phase 1: Hardware Design, CAD and PCB

| Task | Component | Status |
| :--- | :--- | :--- |
| Define the hardware requirements and layout | Hardware | In Progress |
| Design the enclosure and physical button layout | Hardware / CAD | In Progress |
| Create the 3D CAD model | Hardware / CAD | Planned |
| Design the Main and Matrix PCBs | Hardware / PCB | In Progress |
| Verify component placement and physical compatibility | Hardware / CAD / PCB | Planned |
| Prepare the manufacturing files and source files | Hardware / CAD / PCB | In Progress |

## Phase 2: ESP32 Firmware

| Task | Component | Status |
| :--- | :--- | :--- |
| Set up the ESP32 firmware project | `firmware/` | Done |
| Implement detection of the six physical buttons | `firmware/` | Done |
| Identify individual button presses | `firmware/` | Done |
| Implement two rotary encoders and their push buttons | `firmware/` | Done |
| Implement serial communication | `firmware/` | Done |
| Implement image reception | `firmware/` | Done |
| Implement image transfer verification responses | `firmware/` | Done |
| Display the received images in their assigned areas | `firmware/` | Done |
| Test firmware functionality with the hardware | `firmware/` | Planned |

## Phase 3: Serial Communication Protocol

| Task | Component | Status |
| :--- | :--- | :--- |
| Define the device initialization handshake (`STREAM_DECK_INITIAL`) | Protocol | Done |
| Define the picture update handshake (`STREAM_DECK_UPDATE`) | Protocol | Done |
| Define the picture transfer sequence (`PICTURE_START` / `PICTURE_END`) | Protocol | Done |
| Define image transfer verification (`PICTURE_LOSSLESS` / `PICTURE_LOSS`) | Protocol | Done |
| Define button press messages (`KEY_PRESS_(1-6)`) | Protocol | Done |
| Define rotary encoder messages | Protocol | Done |
| Finalize byte-level framing and image length handling | Protocol | Done |
| Define timeout and retry limits | Protocol | In Progress |
| Agree on serial communication settings | Protocol | Done |
| Implement and test the protocol on both sides | `desktop/` / `firmware/` | Planned |

## Phase 4: Python Desktop Application

| Task | Component | Status |
| :--- | :--- | :--- |
| Set up the Python desktop application project | `desktop/` | Planned |
| Implement the initial command-line interface | `desktop/` | Planned |
| Implement serial port detection and device initialization | `desktop/` | Planned |
| Implement independent configuration for all six buttons | `desktop/` | Planned |
| Implement image importing and PNG conversion | `desktop/` | Planned |
| Implement image resizing to a predefined square resolution | `desktop/` | Planned |
| Detect actual image content changes | `desktop/` | Planned |
| Implement the picture update handshake and transfer cycle | `desktop/` | Planned |
| Handle image transfer errors and retransmission | `desktop/` | Planned |
| Implement configurable executable paths | `desktop/` | Planned |
| Implement button actions, including application launching | `desktop/` | Planned |
| Handle rotary encoder position and push-button messages | `desktop/` | Planned |
| Implement the Discord microphone mute toggle | `desktop/` | Planned |
| Design and implement the PySide6 graphical interface | `desktop/` | Planned |
| Test the application on supported operating systems | `desktop/` | Planned |

## Phase 5: Physical Construction and Testing

| Task | Component | Status |
| :--- | :--- | :--- |
| Acquire the required components | BOM / Hardware | Planned |
| Manufacture the PCB | Hardware / PCB | Planned |
| Manufacture the enclosure and other physical parts | Hardware / CAD | Planned |
| Assemble the physical device | Hardware | Planned |
| Install and test the ESP32 firmware | `firmware/` | Planned |
| Connect and test the desktop application | `desktop/` | Planned |
| Test all six physical buttons | Hardware / Firmware | Planned |
| Test image transfer and display functionality | `desktop/` / `firmware/` | Planned |
| Test configured button actions | `desktop/` | Planned |
| Perform final system testing | Hardware / `desktop/` / `firmware/` | Planned |

## Phase 6: Documentation and Project Finalization

| Task | Component | Status |
| :--- | :--- | :--- |
| Document the project goals and requirements | `docs/` | Done |
| Document the serial communication protocol | `docs/` | Done |
| Document the bill of materials | `BOM/` | Done |
| Create the security policy | `SECURITY.md` | Done |
| Create the AI usage policy | `AI_USAGE.md` | Done |
| Create GitHub issue templates | `.github/` | Done |
| Create the pull request template | `.github/` | Done |
| Document hardware assembly and wiring | `docs/` | In Progress |
| Add PCB design sources and Gerber archives | `hardware/` | In Progress |
| Add build documentation and project photographs | `docs/` | In Progress |
| Prepare the final project README | Repository root | In Progress |
| Review and verify the complete documentation | `docs/` | In Progress |

---

## Roadmap Maintenance

- Update task statuses when work actually starts, enters testing, or is completed.
- Do not mark unfinished or untested functionality as Done.
- Do not add estimated completion dates.
- Add dates only when recording milestones that have actually happened.
- Keep this roadmap consistent with the current state of the repository and the project.
