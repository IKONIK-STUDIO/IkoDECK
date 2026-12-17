# Project Overview

## 1. Motivation and Problem Statement

Commercial macro keyboards and programmable button controllers provide convenient ways to automate frequently used actions, control applications, and improve desktop workflows. However, these products can have limitations for users who want full control over their hardware, software, and configuration.

IkoDECK is an open DIY alternative to commercial macro keyboards. Its purpose is to provide a customizable six-button controller that users can build, understand, modify, and extend themselves.

The project focuses on:

- Building the physical device from individual electronic and mechanical components.
- Developing custom ESP32 firmware instead of relying on a closed device ecosystem.
- Creating a desktop application that manages button configurations and executes assigned actions.
- Allowing each physical button to have its own image and action.
- Providing accessible project documentation so that others can understand and reproduce the design.

The goal is not to recreate every feature of commercial Stream Deck products. Instead, IkoDECK focuses on a clearly defined, independently developed device and software ecosystem.

## 2. Target Users and Use Cases

IkoDECK is intended for people interested in building and using customizable desktop controllers.

Potential users include:

- DIY electronics enthusiasts.
- Students and hobbyist developers.
- People interested in ESP32-based projects.
- Users who want configurable physical shortcuts for desktop applications.
- Developers who want to experiment with hardware and software integration.

### Intended Use Cases

The six physical buttons can be individually configured to perform different actions.

Each button has:

- An assigned image displayed on the device.
- An associated action executed by the desktop application.

The desktop application is responsible for managing these configurations and performing the assigned PC-side actions.

Examples of intended functionality include:

- Launching an application using a configured executable path.
- Toggling the Discord microphone mute state.
- Assigning different images and actions to individual buttons.

Additional actions and integrations may be considered in future development.

## 3. Hardware and Software Architecture

IkoDECK consists of two main systems: the physical ESP32-based device and the desktop application.

### 3.1 Hardware

The hardware is based on an ESP32 microcontroller and includes:

- Six physical buttons.
- A display capable of showing an individual image for each button.
- The electronic connections required for communication and operation.

The ESP32 handles the physical device itself. It detects button presses, identifies which button was pressed, receives images from the desktop application, and displays those images in their assigned areas.

The current test configuration uses an ESP32 DevKit V1, an ILI9488 SPI TFT display, a MicroSD module, and a 2×3 button matrix.

The current wiring is temporary and is documented in `docs/assembly/wiring-guide.md`. It must not be treated as the final hardware design.

### 3.2 ESP32 Firmware

The firmware runs on the ESP32 and is responsible for the device-side functionality.

Its main responsibilities are:

- Detecting physical button presses.
- Identifying buttons individually.
- Communicating with the desktop application over a serial connection.
- Receiving image data.
- Checking whether image transfers were received completely.
- Displaying the received images in the appropriate areas.

The firmware is being developed separately from the desktop application.

### 3.3 Desktop Application

The desktop application is written in Python and is responsible for configuring and controlling IkoDECK from the PC.

Its planned responsibilities include:

- Detecting the connected device through serial port scanning.
- Managing the configuration of all six buttons.
- Importing images and converting them to PNG.
- Resizing images to a predefined square resolution.
- Sending images to the ESP32 when their actual content changes.
- Executing the actions assigned to physical buttons.
- Managing communication with the device.

The initial version is planned to use a command-line interface (CLI).

A graphical interface using PySide6 is planned for a later development stage.

The desktop application is intended to support Windows, Linux, and macOS.

### 3.4 Communication Between Hardware and Software

The ESP32 and desktop application communicate through a serial connection.

The protocol defines the following main message types:

| Message | Purpose |
| :--- | :--- |
| `STREAM_DECK_INITIAL` | Device initialization handshake |
| `STREAM_DECK_UPDATE` | Picture update handshake |
| `PICTURE_START` | Marks the beginning of an image transfer |
| `PICTURE_END` | Marks the end of an image transfer |
| `PICTURE_LOSSLESS` | Confirms successful image reception |
| `PICTURE_LOSS` | Indicates an incomplete image transfer |
| `KEY_PRESS_(1-6)` | Identifies a physical button press |

The `STREAM_DECK_UPDATE` exchange prepares both sides for the picture transfer process.

The desktop application sends the six images individually. The ESP32 checks each transfer and responds with the appropriate status message. If an image is not received completely, the desktop application sends it again.

The protocol's message sequence is defined, but some implementation details still require agreement and finalization.

## 4. Current Project Status

IkoDECK is currently in the planning and early development stage. Its overall architecture, main components, initial test hardware configuration, and basic communication protocol have been defined.

However, defining a design or documenting a requirement does not mean that the corresponding functionality has already been implemented or tested.

### 4.1 Hardware and CAD

- **Defined:** The project uses an ESP32-based controller with six physical buttons and a display.
- **Defined:** An initial test configuration and temporary wiring arrangement have been documented.
- **Not finalized:** The final electrical design, PCB, and physical construction.
- **Pending:** Complete CAD design and verification of the final hardware arrangement.

### 4.2 ESP32 Firmware

- **Planned:** Button detection and identification.
- **Planned:** Serial communication and image reception.
- **Planned:** Image transfer verification and display handling.
- **Not yet confirmed:** Complete firmware functionality on the physical device.

PlatformIO is used as the firmware development environment.

### 4.3 Serial Communication Protocol

- **Defined:** The initialization handshake using `STREAM_DECK_INITIAL`.
- **Defined:** The picture update handshake using `STREAM_DECK_UPDATE`.
- **Defined:** The image transfer sequence and its verification responses.
- **Defined:** The button press message format `KEY_PRESS_(1-6)`.
- **Pending:** Byte-level framing, image length handling, timeout behavior, retry limits, and final serial settings.
- **Pending:** Implementation and integration testing on both sides.

### 4.4 Desktop Application

- **Defined:** Python as the desktop application language.
- **Planned:** An initial CLI implementation.
- **Planned:** Six independent button configurations.
- **Planned:** Image importing, PNG conversion, and resizing.
- **Planned:** Serial communication and image transfer handling.
- **Planned:** Configurable application launching and button actions.
- **Planned:** A future PySide6 graphical interface.

The complete desktop application is not yet considered implemented or tested.

### 4.5 Documentation

The repository documentation is being developed alongside the project.

Its purpose is to describe the architecture, requirements, communication protocol, hardware connections, development rules, and usage instructions.

Documentation must remain consistent with the actual implementation and physical hardware.

## 5. Development Philosophy

IkoDECK is developed as an independently designed and documented DIY project.

The following principles guide its development:

- **Transparency:** Hardware, software, and design decisions should be documented.
- **Reproducibility:** The project should provide enough information for others to build and understand the device.
- **Originality:** The design and implementation should represent independent project work.
- **Modularity:** Hardware firmware and desktop application responsibilities should remain separated.
- **Maintainability:** Code and documentation should remain understandable as the project grows.
- **Accuracy:** Documentation must describe the actual state of the project, not an intended future state.

The project is developed incrementally. Hardware, firmware, desktop software, and documentation will be tested and updated as the implementation progresses.