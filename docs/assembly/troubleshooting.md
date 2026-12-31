# IkoDECK troubleshooting

Start with the case open if possible. Disconnect USB before moving a connector, removing the card, measuring continuity or reworking solder joints. Use the [wiring tables](wiring-guide.md) to identify pads and the [assembly guide](assembly-guide.md) for mechanical checks.

## First check · separate startup from input testing

1. Close the desktop app. Open one serial monitor at **115200 baud**, select LF line endings and reset the ESP32.
2. Save the first error after reset. The firmware can still print `STREAM_DECK_INITIAL` after a storage failure. Resolve any fatal message first.
3. When you see `STREAM_DECK_INITIAL`, send that same text once with a newline. Repeated announcements should stop. Press key 1 and look for `KEY_PRESS_1`. No separate handshake acknowledgement is required.
4. Close the monitor before reconnecting the desktop app. Reset the deck to start a fresh handshake. Input polling pauses before the handshake and during an image update.

## No serial port or repeated disconnects

- Try a known data cable directly in the ESP32. If that works, test the extension outside the case. Check whether the rear cutout prevents full insertion or the ribbon is pinched.
- If the direct connection also fails, compare the OS port list before and after plugging in. Check the USB-to-serial chip marking and its driver. The prototype uses a CH340C. Select the port that appeared.
- If a port exists but cannot be opened, close other monitors, upload tools and app instances. If the board resets under load, check the USB supply and both Main ground joints.

## Storage fails at power-up

| First message | What to check |
|---|---|
| `FATAL_ERROR_SD_INITIALIZATION` or `SD initialization failed` | With power off, reseat the card in the separate J4 reader. Check J4.1 GND, J4.6 3V3, J4.5 CS and both ESP32 ground pins. |
| `no token received`, `CMD55` or `APP_OP_COND failed` | Check CLK on GPIO18, MOSI on 23, MISO on 19 and SD CS on 16. TFT CS is 17. Leave the TFT SDO disconnected. A valid CMD0 or CMD8 reply alone does not establish a successful mount. |
| `FATAL_ERROR_IMAGES_DIRECTORY` | Back up the card on a PC. Check that the root is writable and that `/images` is a directory. Rename a conflicting file before retrying. |
| `File write failed` or `SD card storage error` | Check free space, card seating and supply stability. Verify a small write and read on a PC after backing up the files. |

On the prototype, connecting the second ESP32 ground restored card access. Both pins share ground. With power off, check J1.14 and J2.14 to J4.1. With power on, use DC volts to compare J4.6 against J4.1 with the ESP32's own 3V3-to-GND reading during startup. A lower module reading points to loss along the power or return path. A handheld meter can miss brief dips.

Use a compatible card of at least 1 GB. FAT32 worked on the prototype. Back up files before any filesystem repair. An initialization error alone is insufficient reason to reformat.

## Display lights up but shows no icons

| Symptom | Next check |
|---|---|
| No backlight | Inspect J3.7 LED, J3.13 ground and J3.14 supply. Check for a reversed or shifted header. |
| Solid white | Check the first serial error, then J3.8 SCK on **GPIO18**, not the adjacent GPIO5. Check MOSI 23, DC 4, reset 22 and CS 17. Verify the ILI9488 build flags in [platformio.ini](../../firmware/IkoDECK/platformio.ini). |
| Black after startup | The firmware clears the screen before loading saved tiles. On an empty card, send a complete six-image set. |
| Images disappear after reset | Inspect `/images` for exactly `img1.rgb565` through `img6.rgb565`. Move extra files, hidden metadata and nested directories out of that folder. Each file must be 34,322 bytes. |
| Wrong tile or colour | Send six visibly numbered test images. Expect 1, 2, 3 above 4, 5, 6. Check RGB565 high byte first and the matching firmware display settings. If the images are in order but clipped, check TFT seating and cap alignment. |

## Upload stalls or never refreshes

Use the desktop app for binary transfers. For a custom sender, compare the log with the [serial implementation](../../firmware/IkoDECK/src/serial_protocol.cpp).

1. Complete the handshake. Send `STREAM_DECK_UPDATE` and wait for its echo.
2. For each of six images, send the `PICTURE_START` line, then exactly **131 × 131 × 2 = 34,322** raw bytes, then the `PICTURE_END` line. Terminate commands with LF. Do not insert a separator between the binary payload and the end command.
3. Expect `PICTURE_LOSSLESS` for each accepted image. The firmware attempts to redraw after the sixth and prints `STREAM_DECK_UPDATE_COMPLETE`. Check for file-read errors and verify the actual screen.

A PNG renamed to `.rgb565` will not work. For `PICTURE_LOSS` or `Image transfer timeout`, check the byte count and gaps of 5 seconds or more during an image. If the sender and deck lose sync, stop the sender, reset, reconnect and resend all six. An interrupted update can leave old and new files mixed.

## Buttons and encoders

| Symptom | Test and action |
|---|---|
| All controls silent | Complete the handshake, finish or restart an interrupted upload and retest. |
| One dead key | Lift the cap and press the active Matrix switch SW1–SW6 directly. The other three switches per key are supports. If the bare switch works, inspect the cap feet. Otherwise check the matching diode band at pad 1 and both switch joints. |
| Row 1–3 or 4–6 missing | Check J5 to Matrix J1 wire 4 or 5 respectively. |
| Pair 1/4, 2/5 or 3/6 missing | Check wire 3, 2 or 1 respectively. Check for bridges between neighbouring pads. |
| Key sticks after closing | Loosen the front evenly. Check the insert for excess glue, the 20.8 mm opening for burrs and all four feet for equal seating. Recheck spacer height if several keys bind. |
| Encoder jumps or turns backwards | Look for `POT_1_VALUE_` or `POT_2_VALUE_` followed by a number. Check A/B order, common ground and the two 10 kΩ pull-ups per encoder. |
| Encoder push fails | Remove the knob to rule out rubbing. Expect `POT_1_BUTTON_PRESS` or `POT_2_BUTTON_PRESS`. Check S1 and S2, then the stand height. |

If tightening the housing causes a fault, disconnect power and reopen it. Check that the four M3 × 18 mm screws are at H1–H4 and the two M3 × 5 mm screws are at H5–H6. Inspect the USB ribbon, spacer contact areas and solder joints near the base. Never pull a bowed PCB into place with the screws.
