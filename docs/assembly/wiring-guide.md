# Temporary Wiring Guide

<badge color="warning">Temporary test configuration - not final</badge>

> **Important:** This document describes the current temporary test wiring of IkoDECK. It is not the final hardware design. Pin assignments, module connections, and power requirements may change during development.

## 1. Components

The current test setup consists of:

| Component | Description |
| :--- | :--- |
| Microcontroller | ESP32 DevKit V1 (ESP-WROOM-32) |
| Display | 3.5-inch ILI9488 SPI TFT |
| Storage module | 6-pin SPI MicroSD module |
| Buttons | 6 physical buttons arranged as a 2×3 matrix |

## 2. Temporary Pin Assignments

The following GPIO assignments are used for the current test setup.

| ESP32 Pin | Connected Component | Signal |
| :--- | :--- | :--- |
| `GPIO18` | TFT / MicroSD | SPI SCK |
| `GPIO23` | TFT / MicroSD | SPI MOSI |
| `GPIO19` | MicroSD module | SPI MISO |
| `GPIO17` | TFT display | CS |
| `GPIO4` | TFT display | DC |
| `GPIO22` | TFT display | RST |
| `GPIO16` | MicroSD module | CS |
| `GPIO32` | Button matrix | ROW1 |
| `GPIO33` | Button matrix | ROW2 |
| `GPIO25` | Button matrix | COL1 |
| `GPIO26` | Button matrix | COL2 |
| `GPIO27` | Button matrix | COL3 (to be checked) |

## 3. Display and MicroSD Connections

The TFT display and MicroSD module use the SPI interface.

The currently assigned shared SPI signals are:

- `GPIO18` - SCK
- `GPIO23` - MOSI

The MicroSD module uses `GPIO19` for MISO.

Separate chip-select pins are assigned:

- TFT display: `GPIO17`
- MicroSD module: `GPIO16`

Additional TFT control pins:

- `GPIO4` - DC
- `GPIO22` - RST

The TFT display's `SDO/MISO` pin is currently left unconnected.

## 4. Six-Button Matrix

The six physical buttons are arranged in a 2×3 matrix.

| Matrix Signal | ESP32 GPIO |
| :--- | :--- |
| ROW1 | `GPIO32` |
| ROW2 | `GPIO33` |
| COL1 | `GPIO25` |
| COL2 | `GPIO26` |
| COL3 | `GPIO27` (to be checked) |

The individual physical button-to-matrix-position mapping is not specified in this document.

## 5. Power and Voltage Notes

- ESP32 GPIO pins operate at 3.3 V logic levels.
- ESP32 GPIO pins are **not 5 V tolerant**.
- Never apply a 5 V logic signal directly to an ESP32 GPIO pin.
- The required supply voltage for the TFT and MicroSD modules has not yet been finalized.
- Check the exact module specifications before connecting their power pins.
- Do not assume that a module's power input and its logic signal voltage have the same requirements.

## 6. Temporary Configuration Notice

This wiring configuration is intended only for the current test setup.

It must not be treated as the final electrical design or manufacturing reference.

If a GPIO assignment or physical connection changes during testing, update this document and `firmware/README.md` immediately so that both remain consistent with the actual hardware.

The final wiring guide will be prepared after the hardware connections have been tested and finalized.