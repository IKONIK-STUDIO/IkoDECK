# IkoDECK ESP32 Firmware

This directory contains the PlatformIO firmware project for the IkoDECK device. The firmware runs on a DOIT ESP32 DevKit V1 and handles the physical controls, serial communication, MicroSD image storage, and TFT display.

The desktop application is still under development. The serial messages and image format documented here are the current firmware interface; see the [communication protocol](../docs/architecture/communication-protocol.md) for the PC-side message sequence.

## Board and Build Configuration

The PlatformIO project is in `firmware/IkoDECK/`. Its `platformio.ini` selects:

| Setting | Value |
|---|---|
| PlatformIO environment | `esp32doit-devkit-v1` |
| Board | DOIT ESP32 DevKit V1 (`esp32doit-devkit-v1`) |
| Framework | Arduino |
| Display library | TFT_eSPI, dependency constraint `^2.5.43` |
| Serial monitor baud rate | 115200 |

The `espressif32` platform is not pinned to a specific version in `platformio.ini`. Arduino `SD` and `SPI` are provided through the ESP32 Arduino framework. See [Libraries and Dependencies](../docs/references/libraries.md) for the dependency record.

## Build, Upload, and Monitor

Install PlatformIO Core or the [PlatformIO IDE for Visual Studio Code](https://docs.platformio.org/en/stable/integration/ide/pioide.html). Connect the ESP32 DevKit V1 using a USB data cable. Run the commands from `firmware/IkoDECK/`:

```sh
pio run
pio run -t upload
pio device monitor -b 115200
```

PlatformIO attempts to detect the serial port for upload and monitoring. To choose a port manually, list detected ports and pass the board's port to the upload command. Replace `COM3` with the port shown by PlatformIO:

```sh
pio device list
pio run -t upload --upload-port COM3
```

The full DIY upload instructions are also in the [Installation Guide](../docs/usage/installation.md#esp32-firmware-installation).

## Hardware Connections

These are the GPIO assignments configured by the firmware. The [temporary wiring guide](../docs/assembly/wiring-guide.md) describes the corresponding connections.

| Function | ESP32 GPIO | Firmware configuration |
|---|---:|---|
| TFT and MicroSD SPI SCLK | 18 | Shared SPI clock |
| TFT and MicroSD SPI MOSI | 23 | Shared SPI data out |
| MicroSD SPI MISO (DO) | 19 | SD card data out to ESP32; TFT SDO/MISO is not connected |
| TFT chip select | 17 | TFT_eSPI configuration |
| TFT data/command | 4 | TFT_eSPI configuration |
| TFT reset | 22 | TFT_eSPI configuration |
| MicroSD chip select | 16 | `SD.begin()` |
| Button matrix row 1 | 32 | Output; active row driven LOW |
| Button matrix row 2 | 33 | Output; active row driven LOW |
| Button matrix column 1 | 25 | `INPUT_PULLUP` |
| Button matrix column 2 | 26 | `INPUT_PULLUP` |
| Button matrix column 3 | 27 | `INPUT_PULLUP` |
| Encoder 1 phase A / phase B | 34 / 35 | `INPUT` |
| Encoder 1 push button | 13 | `INPUT_PULLUP`; pressed LOW |
| Encoder 2 phase A / phase B | 36 / 39 | `INPUT` |
| Encoder 2 push button | 21 | `INPUT_PULLUP`; pressed LOW |

GPIO34, GPIO35, GPIO36, and GPIO39 are input-only ESP32 pins and have no internal pull-ups. The encoder phase inputs are configured as plain `INPUT` pins, so their electrical idle levels must be provided by the encoder circuit or wiring. The TFT and MicroSD share SCLK and MOSI and use separate chip-select pins. GPIO19 is connected to the MicroSD module's MISO/DO; the TFT's SDO/MISO pin is left unconnected.


## Source Layout

| File | Responsibility |
|---|---|
| `src/main.cpp` | Initializes modules and coordinates serial, encoder, and button processing in the main loop. |
| `src/serial_protocol.cpp` | Implements the initialization handshake, line commands, image byte reception, transfer timeouts, and serial messages. |
| `src/buttons.cpp` | Scans the 2 × 3 button matrix and debounces its six inputs. |
| `src/rotary_encoders.cpp` | Reads two quadrature encoders and debounces their push buttons. |
| `src/image_manager.cpp` | Receives fixed-size image data, saves image files through `Storage`, and requests display drawing. |
| `src/storage.cpp` | Initializes the SD card and reads, writes, and checks files under `/images`. |
| `src/display.cpp` | Initializes the TFT and draws images at their assigned positions. |
| `include/config.h` | Defines GPIO assignments and serial timing constants. |

## Startup and Main Loop

At startup the firmware initializes serial communication and sends `STREAM_DECK_INITIAL`. It repeats this message after one second without received serial activity until the PC responds with the same line. It then initializes the encoders, button matrix, display, and SD card, and ensures the `/images` directory exists. SD startup first initializes the card and mounts its FAT filesystem through the framework's low-level SD functions, releases that temporary mount, then initializes the normal Arduino `SD` interface on the same SPI bus. If the SD card contains six `.rgb565` files in that directory, the firmware attempts to display the six images.

Each loop calls the serial protocol handler first. While an image update is active, the loop skips encoder and button sampling so control events are not sent during image reception. Otherwise, the firmware samples both encoders and the button matrix and sends messages for changed positions or new presses.

## Physical Controls

### Six-button matrix

The matrix has two rows and three columns. The firmware scans columns with internal pull-ups, drives one row LOW at a time, and accepts a changed state after a 25 ms debounce interval. Button numbers follow row order: row 1 is buttons 1–3, and row 2 is buttons 4–6. Only press events are sent; there are no release messages.

| Event | Message |
|---|---|
| Button 1 pressed | `KEY_PRESS_1` |
| Button 2 pressed | `KEY_PRESS_2` |
| Button 3 pressed | `KEY_PRESS_3` |
| Button 4 pressed | `KEY_PRESS_4` |
| Button 5 pressed | `KEY_PRESS_5` |
| Button 6 pressed | `KEY_PRESS_6` |

### Rotary encoders

The firmware tracks quadrature position changes for both encoders and reads both push buttons as active-low inputs. Push-button states must remain stable for 25 ms before they are accepted, which filters contact bounce. Position values are sent when they change. Encoder push buttons send press events only.

| Event | Message format |
|---|---|
| Encoder 1 position changed | `POT_1_VALUE_<integer>` |
| Encoder 2 position changed | `POT_2_VALUE_<integer>` |
| Encoder 1 button pressed | `POT_1_BUTTON_PRESS` |
| Encoder 2 button pressed | `POT_2_BUTTON_PRESS` |

## Serial Communication

Serial communication runs at 115200 baud. Text messages are newline-terminated; incoming carriage returns are ignored. The firmware's text input buffer accepts up to 63 message bytes. Once initialized, it accepts `STREAM_DECK_UPDATE` to begin an image update and replies with `STREAM_DECK_UPDATE`.

For each of six images, the PC sends `PICTURE_START`, exactly 34,322 raw bytes, then `PICTURE_END`. Each image is 131 × 131 pixels in RGB565 format, with the high byte first for each pixel. After an image is saved successfully, the firmware sends `PICTURE_LOSSLESS`. After the sixth image, it attempts to display all six and sends `STREAM_DECK_UPDATE_COMPLETE`.

If the raw payload times out before all expected bytes arrive, the firmware sends `PICTURE_LOSS` followed by an `ERROR: ...` line. The update remains active so the PC can retry the same image. If the full payload arrived but `PICTURE_END` does not arrive before the timeout, the firmware sends a timeout error and ends the update without `PICTURE_LOSS`. Storage and allocation errors are reported as errors, not as picture loss. There is no firmware retry-count limit.

The image format is fixed-size and has no checksum. While receiving the raw payload, incoming bytes are treated as image data rather than text commands. See the [communication protocol](../docs/architecture/communication-protocol.md) for the complete message definitions and transfer sequence.

## Image Storage and Display

Images are stored on the MicroSD card in `/images/` as `img1.rgb565` through `img6.rgb565`, in transfer order. Each file contains 34,322 bytes. On startup, the firmware checks that `/images/` contains six files with the `.rgb565` extension before attempting to display them. After a successful six-image update, it reads the six expected filenames and draws them in a 3 × 2 layout, in button order from left to right and top to bottom.

The display uses the ILI9488 driver through TFT_eSPI and is initialized with rotation 1. Image placement is fixed in firmware; there is no per-button position configuration.

## Interactive Firmware Test Harness

The Python serial test harness is in `firmware/tests/`. Its dependencies are listed in `firmware/tests/requirements.txt`; the current file lists `pyserial` without a pinned version. The runner is interactive and expects a test ID. It defaults to `COM3` and 115200 baud; port and image parameters are set in `firmware/tests/config.py`.

See the [firmware test harness README](tests/README.md) for requirements, configuration, and test IDs. These serial tests require a connected device and are separate from compiling the firmware with `pio run`.

## Related Documentation

- [Communication protocol](../docs/architecture/communication-protocol.md)
- [Wiring guide](../docs/assembly/wiring-guide.md)
- [Installation guide](../docs/usage/installation.md)
- [Development setup and test harness](../docs/development/setup.md)
- [Libraries and dependencies](../docs/references/libraries.md)
