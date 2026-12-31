# IkoDECK component specifications

For one six-key deck. Item numbers follow the [BOM](../../BOM/BOM.csv). Use the [datasheet index](../datasheets/README.md) for manufacturer limits, the [wiring guide](../../docs/assembly/wiring-guide.md) for individual pads and the [assembly guide](../../docs/assembly/assembly-guide.md) for fitting order.

Board and firmware references use revision `f7beb6f` of [Main](../../hardware/pcb/Main/Main.kicad_pcb), [Matrix](../../hardware/pcb/Matrix/Matrix.kicad_pcb), [config.h](../../firmware/IkoDECK/include/config.h) and [display.cpp](../../firmware/IkoDECK/src/display.cpp). Mechanical dimensions are nominal millimetres. Check purchased modules against the [enclosure models](../../hardware/3d-models/) before soldering or gluing.

## Electronics and interfaces

| BOM | Part | Required variant and fit |
|---|---|---|
| 5 | 1 × DOIT ESP32 DevKit V1 | 30 pins, USB-C, 4 MB flash. Rear mount with USB on the left when viewed from the front. Main J1 and J2 each have 15 pins at 2.54 mm pitch, 25.40 mm between rows. Both pad 14 connections are GND. |
| 7, 16 | 1 × ILI9488 TFT | 3.5-inch SPI, non-touch, 480 × 320 landscape. Main J3 on the right, 14 positions at 2.54 mm. Optional ZL262-14SG. Align VCC with pad 14 and GND with pad 13. Leave pads 1–6 open. |
| 6, 15, 17 | 1 × separate SPI reader and 1 × microSD | Rear J4, 6 positions at 2.54 mm. Optional ZL262-6SG. Pad order is GND, MISO, CLK, MOSI, CS, 3V3. Use a FAT-formatted card of at least 1 GB. A 32 GB FAT32 card worked on the bench. Leave the TFT card slot unused. |
| 3 | 24 × Alps Alpine SKRKAHE020 | Normally open, top push, 3.9 × 2.9 × 2.0. Travel 0.13 mm and operating force 0.98 N per switch. Matrix SW1–SW6 carry signals. SW7–SW24 support the caps. Check that the caps do not preload the switches. |
| 2 | 6 × Vishay 1N4148WS-G3-08 | SOD-323, one per active key. Banded cathode to pad 1 on the row side. Anode to pad 2 on the switch side. |
| 8 | 2 × EC11 push encoders | Seller option “20MM Plum”. Three rotation contacts plus two push contacts. Check shaft length, spline and knob fit on the actual parts. Wire the raised bodies to Main SW1 and SW2. |
| 4 | 4 × axial metal-film resistors | R1–R4, 10 kΩ ±1%, ¼ W. Horizontal DIN0207 footprint, 6.3 × Ø2.5 body, 10.16 mm lead pitch. |
| 1, 14 | USB-C extension and internal leads | 10 cm angled USB-C plug to rear USB-C receptacle, USB 2.0 data and power. Use 28 AWG stranded insulated copper for five Matrix lines and five leads per encoder. Cut to fit after routing. |

### Signal map

GPIO numbers below refer to the ESP32. Main and Matrix each have their own J1.

| Interface | Signals |
|---|---|
| Shared SPI | SCK 18, MOSI 23. Only the separate reader drives MISO 19. |
| TFT | CS 17, DC 4, RESET 22. Firmware rotation 1. |
| microSD | CS 16. The diagnostic initialisation requests 4 MHz. The subsequent SD.begin call uses the library default. |
| Main J5 → Matrix J1 | Match pads 1–5 one-to-one at 2.54 mm pitch. In order, COL3 / 27, COL2 / 26, COL1 / 25, ROW1 / 32, ROW2 / 33. All five are signals. |
| Upper encoder | A 34, B 35, push 13. Common and S2 to GND. |
| Lower encoder | A 36, B 39, push 21. Common and S2 to GND. |

### Supply and current

Power enters through the DevKit USB-C port. Main routes the USB-derived VIN rail to TFT VCC. Confirm that the actual breakout accepts that rail and that its LED input accepts 3.3 V with suitable current limiting. The reader and encoder pull-ups use 3.3 V. Keep VIN off the reader and GPIOs.

| Load | Electrical reference | Design implication |
|---|---|---|
| ESP32-WROOM-32 | 3.0–3.6 V, nominal 3.3 V. Espressif specifies at least 500 mA supply capability for the module. | This figure describes the module supply. It does not specify the current available from the carrier's 3V3 pin. |
| Encoder phases | 3.3 V ÷ 10 kΩ = 0.33 mA per grounded phase, nominally 1.32 mA with all four low. | Each closed phase dissipates about 1.09 mW in its resistor. |
| Matrix | Passive row scan with internal column pull-ups. Switch contact maximum 50 mA at 12 V DC. | The contact rating is a limit. The scan circuit determines actual current. |
| TFT, backlight, reader and card | Peak currents depend on the supplied breakouts and card. No verified current figures for these exact variants are available. | Measure USB current with the backlight on during repeated image transfers and card writes. Check 3V3 at J4 under load and verify regulator temperature before assigning a total current rating. |

## Mechanical interfaces

| BOM | Item | Dimensions and fit |
|---|---|---|
| 18 | Main | 150 × 56.34 × 1.60, two layers. H1–H6 are Ø3.2. |
| 19 | Matrix | 98 × 56.34 × 1.60, two layers. H1–H4 are Ø3.2. Six 20 × 20 windows on 25.50 pitch in both directions. |
| 20 | Front panel | 166 × 72.34 × 2. Six 20.8 × 20.8 openings and two Ø18 encoder openings. |
| 21–26 | Shell | One left side, one right side, top `side_2`, upper rear `side_3`, rear `side_4` and base `side_5`. Rear USB opening 11 × 5 with R2 corners. |
| 27 | Rotary stands | Two 12 × 12 × 8 supports. Check shaft travel with the panel in place. |
| 28–29 | Key assemblies | Six frames, each 26.5 × 26.5 × 5 overall including offset tabs. Each takes a 20 × 20 × 4 transparent insert. A centred insert has 0.4 clearance per side at the faceplate. Keep the tabs in the modelled orientation. |

### Front-panel coordinates

Origin is the outside top-left corner viewed from the front. X increases rightwards and Y downwards. All entries are centres in mm. The two PCBs start at (8, 8) in this frame.

| Feature | X | Y |
|---|---|---|
| H1, H2, H5 from left to right | 11, 103, 154 | 11.42 |
| H3, H4, H6 from left to right | 11, 103, 154 | 60.92 |
| Keys 1–3 | 29, 54.5, 80 | 23.42 |
| Keys 4–6 | 29, 54.5, 80 | 48.92 |
| Upper and lower encoder openings | 138 | 20.415, 51.790 |

The display uses **top-left pixel coordinates** for each 131 × 131 RGB565 image. Columns start at X = 7, 173 and 340. Rows start at Y = 11 and 178. Use the mechanical centres above for CAD.

### Stack and fastening

Measure depth inward from the front exterior. Matrix spans 8.30–9.90 mm and Main spans 20.10–21.70 mm. The gap between boards is 10.20 mm.

| BOM | Position | Fit check |
|---|---|---|
| 9–10 | H1–H4, four 3 mm and four 5 mm spacers | The pair leaves 2.20 mm for the TFT at each mounting point. Measure the actual TFT and adjust spacers to suit. A shared M3 screw needs free passage through both spacers and the TFT. The BOM's threaded brass examples are pricing references. |
| 11 | H1–H4, four M3 × 18 | Head seats on Matrix. Nominal engagement is 18 − (21.70 − 8.30) = 4.60 mm. Support the PCB around each hole and keep pressure off the glass. |
| 12 | H5–H6, two M3 × 5 | Main only. Nominal engagement is 3.40 mm. The six M3 bosses have Ø2.5 pilots, 7 mm deep. |
| 13 | Front corners, four M2 × 3 | Only 1 mm nominal engagement through the 2 mm face. Check retention and available depth before closing the case. |

The enclosure clearance study used **test envelopes** of 54 × 30.34 × 7 for the DevKit, 24 × 25 × 10 for the reader and 4.5 × 14 × 11 for the angled plug. Check the real parts including header tails, cable bend and card access. These envelopes are modelling assumptions.
