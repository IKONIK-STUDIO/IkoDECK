# Project Overview

IkoDECK is a programmable desktop control deck built around an ESP32,
featuring six physical keys with customizable display icons and two
rotary encoders with integrated push buttons.

The project includes custom electronics, ESP32 firmware, a Windows
desktop application and a modular 3D-printable enclosure.

## Hardware

The hardware consists of two custom PCBs, a DOIT ESP32 DevKit V1,
a 3.5-inch ILI9488 TFT display, an external microSD reader and
two rotary encoders.

## Firmware

The firmware handles physical inputs, serial communication, image
reception, persistent storage and display rendering.

## Desktop application

The Python and PySide6 desktop application manages device discovery,
image configuration, executable bindings and Windows audio controls.

Its source code is available in the [desktop directory](../../desktop/).

## Project status

Core electronics have been tested on a breadboard prototype.
The custom PCB designs and enclosure models are available for review.
Final manufacturing, assembly and hardware validation remain pending.

## Related documentation

- [Project goals](goals.md)
- [Development roadmap](roadmap.md)
- [System architecture](../architecture/system-overview.md)
- [Assembly guide](../assembly/assembly-guide.md)