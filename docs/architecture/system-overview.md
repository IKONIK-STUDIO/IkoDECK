# System Architecture Overview

IkoDECK is a programmable control deck built around an ESP32 and a desktop application. The desktop application is intended to let users assign images and shortcuts or other host-side actions to the device controls. It sends the selected images to the deck and handles input events reported by the ESP32.

The desktop application is planned but has not been implemented yet. Its responsibilities below describe the intended system interface; the device-side responsibilities reflect the current firmware.

## System Architecture

```text
 [Desktop application] <---- USB serial ----> [ESP32 firmware]
                                                |       |       |
                                                |       |       +----> [ILI9488 display]
                                                |       +<-----------> [MicroSD storage]
                                                ^              ^
                                                |              |
                                [2 x 3 button matrix]   [2 rotary encoders]
```

## Component Responsibilities

| Component | Responsibility |
|---|---|
| Desktop application | Intended to configure images and shortcuts for the device controls, resize and convert images to the firmware's 131 × 131 RGB565 format, upload them, and launch the assigned host-side action when an input event arrives. Its implementation is not available here. |
| USB serial connection | Carries image updates and commands from the desktop application to the ESP32, and button and rotary events from the ESP32 to the application. |
| ESP32 firmware | Handles serial communication, receives image data, stores and displays images, and scans the physical controls. |
| ILI9488 display | Displays the six images managed by the firmware. |
| MicroSD storage | Stores the received image files. |
| Six-button matrix | Provides six physical button inputs to the firmware. |
| Two rotary encoders | Provide rotation and push-button inputs to the firmware. |

## Data Flow

### Desktop application to device

The user selects an image for each control in the desktop application. The application is intended to resize and convert the six images to the firmware's 131 × 131 RGB565 format, then upload them over USB serial. The firmware receives the image data, stores the images on the MicroSD card, and calls the display routine after all six have been saved.

### Device to desktop application

The firmware reports presses from the six-button matrix and both rotary encoder push buttons. It also reports rotary position changes. The desktop application is intended to map these events to the configured shortcuts or other host-side actions and launch the assigned action on the computer.

## Hardware and Software Boundary

Image selection, image preparation, shortcut configuration, and host-side action launching belong to the desktop application. Serial handling, physical input scanning, image storage, and display output belong to the ESP32 firmware. The current message formats and transfer sequence are specified in the [communication protocol](communication-protocol.md); temporary GPIO assignments are listed in the [wiring guide](../assembly/wiring-guide.md).
