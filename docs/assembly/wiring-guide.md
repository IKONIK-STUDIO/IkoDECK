# Temporary Wiring Guide

> **Important:** This document describes the current temporary test wiring of IkoDECK. It is not the final hardware design. Pin assignments, module connections, and power requirements may change during development.

## 1. Components

The current test setup consists of:

| Component | Description |
| :--- | :--- |
| Microcontroller | ESP32 DevKit V1 (ESP-WROOM-32) |
| Display | 3.5-inch ILI9488 SPI TFT |
| Storage module | 6-pin SPI MicroSD module |
| Buttons | 6 physical buttons arranged as a 2×3 matrix |
| Rotary controls | 2 rotary encoders with push buttons |

## 2. Current Pin Assignments

The following assignments match the current firmware configuration.

| ESP32 Pin | Connected Component | Signal |
| :--- | :--- | :--- |
| `GPIO18` | TFT / MicroSD | Shared SPI SCK |
| `GPIO23` | TFT / MicroSD | Shared SPI MOSI |
| `GPIO19` | MicroSD module | SPI MISO (SD DO) |
| `GPIO17` | TFT display | CS |
| `GPIO4` | TFT display | DC |
| `GPIO22` | TFT display | RST |
| `GPIO16` | MicroSD module | CS |
| `GPIO5` | Button matrix | ROW1 |
| `GPIO33` | Button matrix | ROW2 |
| `GPIO25` | Button matrix | COL1 |
| `GPIO26` | Button matrix | COL2 |
| `GPIO27` | Button matrix | COL3 |
| `GPIO34` | Rotary encoder 1 | Phase A |
| `GPIO35` | Rotary encoder 1 | Phase B |
| `GPIO13` | Rotary encoder 1 | Push button |
| `GPIO36` | Rotary encoder 2 | Phase A |
| `GPIO39` | Rotary encoder 2 | Phase B |
| `GPIO21` | Rotary encoder 2 | Push button |

## 3. Display and MicroSD Connections

The TFT display and MicroSD module use the SPI interface.

The display and MicroSD module share the SPI clock and controller-to-device data line:

- `GPIO18` - SCK
- `GPIO23` - MOSI

The MicroSD module's `DO/MISO` connects to `GPIO19`. The TFT display's `SDO/MISO` pin is not connected; the display only needs the clock, MOSI, and its control pins for the current write-only use.

Separate chip-select pins are assigned:

- TFT display: `GPIO17`
- MicroSD module: `GPIO16`

Additional TFT control pins:

- `GPIO4` - DC
- `GPIO22` - RST


## 4. Six-Button Matrix

The six physical buttons are arranged in a 2×3 matrix.

| Matrix Signal | ESP32 GPIO |
| :--- | :--- |
| ROW1 | `GPIO5` |
| ROW2 | `GPIO33` |
| COL1 | `GPIO25` |
| COL2 | `GPIO26` |
| COL3 | `GPIO27` |

The row pins are outputs; the firmware drives the active row LOW. The column pins use `INPUT_PULLUP`. The individual physical button-to-matrix-position mapping is not specified in this document.

`GPIO5` is an ESP32 strapping pin. Keep the button matrix from forcing it to an unintended level while the ESP32 resets or boots.

## 5. Rotary Encoders

| Encoder Signal | ESP32 GPIO |
| :--- | :--- |
| Encoder 1 phase A | `GPIO34` |
| Encoder 1 phase B | `GPIO35` |
| Encoder 1 push button | `GPIO13` |
| Encoder 2 phase A | `GPIO36` |
| Encoder 2 phase B | `GPIO39` |
| Encoder 2 push button | `GPIO21` |

The phase pins are configured as inputs without internal pull-ups. GPIO34, GPIO35, GPIO36, and GPIO39 are input-only pins on the ESP32. The push-button pins use `INPUT_PULLUP` and are active LOW.

## 6. Power and Voltage Notes

- ESP32 GPIO pins operate at 3.3 V logic levels.
- ESP32 GPIO pins are **not 5 V tolerant**.
- Never apply a 5 V logic signal directly to an ESP32 GPIO pin.
- The required supply voltage for the TFT and MicroSD modules has not yet been finalized.
- Check the exact module specifications before connecting their power pins.
- Do not assume that a module's power input and its logic signal voltage have the same requirements.

## 7. Temporary Configuration Notice

This wiring configuration is intended only for the current test setup.

It must not be treated as the final electrical design or manufacturing reference.

If a GPIO assignment or physical connection changes during testing, update this document and `firmware/README.md` immediately so that both remain consistent with the actual hardware.

The final wiring guide will be prepared after the hardware connections have been tested and finalized.
