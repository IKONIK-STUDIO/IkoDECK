# IkoDECK wiring guide

Use this with the [assembly guide](assembly-guide.md). The tables follow the [Main PCB](../../hardware/pcb/Main/Main.kicad_pcb), [Matrix PCB](../../hardware/pcb/Matrix/Matrix.kicad_pcb) and [firmware pin definitions](../../firmware/IkoDECK/include/config.h) at `f7beb6f`. Pin numbers refer to **PCB pads**. Find pad 1 before turning a board over. Main J1 and Matrix J1 are different connectors.

## Power and signal paths

```mermaid
flowchart LR
  USB["Rear USB-C socket"] -->|Data and power| ESP["DOIT ESP32 · Main J1/J2"]
  ESP -->|"VIN, 3V3 LED, GND"| TFT["TFT · J3"]
  ESP -->|"3V3, GND"| SD["microSD · J4"]
  ESP -->|"18 SCK, 23 MOSI"| Bus["Shared SPI lines"]
  Bus --> TFT
  Bus --> SD
  ESP -->|"17 CS, 4 DC, 22 RST"| TFT
  ESP -->|"16 CS"| SD
  SD -->|"19 MISO"| ESP
  ESP <-->|"J5 to J1 · five wires"| Keys["Matrix · six keys"]
  Knobs["EC11 pair · SW1/SW2"] -->|"A, B, push"| ESP
```

Power the deck through the ESP32 USB data port via the extension. Leave other power sources disconnected. The Main routes VIN to the TFT supply. Use a TFT breakout rated for the USB-derived VIN rail with 3.3 V logic and a 3.3 V-compatible LED input. Check the actual module before applying power. Keep VIN off the microSD supply and all GPIOs.

### Main J1 and J2 · ESP32

Fit the **30-pin DOIT ESP32 DevKit V1** on the rear. Viewed through the front, USB points left. Check both row ends before soldering.

| Main row | Pad 1 | Pad 14 | Pad 15 |
|---|---|---|---|
| J1 | GPIO23 | GND | 3V3 |
| J2 | EN, unused on Main | GND | VIN |

Solder both ground pins. J1.14 and J2.14 share one GND net. With USB disconnected, verify continuity to J3.13 and J4.1.

### Main J3 · ILI9488 TFT

The header is on the right of the display when viewed from the front. Pad 1 is at the top, pad 14 at the bottom. For a shorter header, match the VCC and GND end first and check every signal.

| J3 | Module marking | Main connection |
|---|---|---|
| 1–5 | Touch pins, if present | Unconnected |
| 6 | SDO / MISO | Unconnected |
| 7 | LED / BL | 3V3 |
| 8 | SCK / CLK | GPIO18 |
| 9 | SDI / MOSI | GPIO23 |
| 10 | DC / RS | GPIO4 |
| 11 | RESET / RST | GPIO22 |
| 12 | CS | GPIO17 |
| 13 | GND | GND |
| 14 | VCC | VIN |

The firmware names GPIO19 as SPI MISO. Only the separate card reader drives that line. Leave TFT SDO and the display's onboard card slot disconnected.

### Main J4 · separate 3.3 V microSD reader

Fit the reader on the rear. Match its printed labels even if the row appears reversed.

| J4 | Module marking | Main connection |
|---|---|---|
| 1 | GND | GND |
| 2 | MISO / DO | GPIO19 |
| 3 | CLK / SCK | GPIO18 |
| 4 | MOSI / DI | GPIO23 |
| 5 | CS | GPIO16 |
| 6 | 3V3 | 3V3 |

## Main J5 to Matrix J1

Solder five insulated wires straight through by **pad number**. These are all scan signals. No supply or ground wire goes on this connector.

| Main J5 | Matrix J1 | Signal | ESP32 | Keys |
|---|---|---|---|---|
| 1 | 1 | COL3 | GPIO27 | 3, 6 |
| 2 | 2 | COL2 | GPIO26 | 2, 5 |
| 3 | 3 | COL1 | GPIO25 | 1, 4 |
| 4 | 4 | ROW1 | GPIO32 | 1, 2, 3 |
| 5 | 5 | ROW2 | GPIO33 | 4, 5, 6 |

Viewed from the front, keys 1–3 run left to right across the top and 4–6 across the bottom. The firmware pulls the columns high and drives one row low at a time.

For key *n*, the path is column → SW*n* pad 2 → SW*n* pad 1 → D*n* pad 2 (anode) → D*n* pad 1 (banded cathode) → row. Matrix SW1–SW6 are active. SW7–SW24 provide mechanical support and have no signal connection.

## Main SW1 and SW2 · raised rotary encoders

Wire each encoder to its own footprint with five short leads. The two footprints face opposite ways. Use pad names and check the common terminal with a meter. The two MP slots are mechanical.

| Main footprint | A | B | C | S1 push | S2 |
|---|---|---|---|---|---|
| SW1, upper | GPIO34 via R4 pull-up | GPIO35 via R3 pull-up | GND | GPIO13 | GND |
| SW2, lower | GPIO36 via R1 pull-up | GPIO39 via R2 pull-up | GND | GPIO21 | GND |

R1–R4 each connect a phase to 3V3 through 10 kΩ. The push inputs use internal pull-ups and read low when pressed. Do not feed a supply into C or S2.

Before tightening H1–H4, route the five Matrix leads clear of the screw heads and spacers. Keep the encoder leads clear of H5 and H6. With USB disconnected, confirm continuity from each end of every lead to its matching pad.

For first power-up and signal checks, see [troubleshooting](troubleshooting.md).
