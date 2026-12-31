# System Architecture Overview

IkoDECK consists of an ESP32-based embedded device and a Windows
desktop application communicating over USB serial at 115200 baud.

![System architecture](../../images/diagrams/system-overview.png)

## Component responsibilities

| Component | Responsibility |
|---|---|
| Desktop application | Image preparation, configuration and host-side actions |
| USB serial | Bidirectional communication |
| ESP32 firmware | Input scanning, communication and peripheral management |
| ILI9488 display | Rendering six individual key images |
| microSD storage | Persistent storage of RGB565 images |
| Button matrix | Detection of six physical key presses |
| Rotary encoders | Rotation and push-button input |

## Image transfer

The desktop application imports images, resizes them to 131 × 131
pixels and converts them into RGB565 data.

The ESP32 receives each image, stores it on the microSD card and
refreshes the display after receiving all six images.

![Image data flow](../../images/diagrams/data-flow.png)

## Input events

The firmware scans the button matrix and rotary encoders.

Input events are transmitted to the desktop application, which
handles configured executable bindings and Windows audio controls.

The second encoder currently reports its position and button events.

## Communication

Communication uses a custom USB serial protocol with device discovery,
image transfer acknowledgements and input event messages.

![Serial protocol](../../images/diagrams/serial-protocol.png)

## Related documentation

- [Communication protocol](communication-protocol.md)
- [Wiring guide](../assembly/wiring-guide.md)
- [Desktop application](../../desktop/README.md)
- [Firmware source](../../firmware/IkoDECK/)