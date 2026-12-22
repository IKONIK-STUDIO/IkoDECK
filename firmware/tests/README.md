# Firmware Serial Test Harness

This directory contains an interactive Python test harness for checking the ESP32 firmware over its serial connection. It is intended for use with a connected IkoDECK device running the firmware. These are hardware-facing serial tests, not isolated Python unit tests.

## Requirements

- Python 3.
- The ESP32 firmware uploaded to the device.
- A USB serial connection to the device.
- The Python package in [`requirements.txt`](requirements.txt).

The harness defaults to serial port `COM3` at 115200 baud. Change `SERIAL_PORT` in [`config.py`](config.py) if the device appears on a different port. Close the PlatformIO serial monitor or any other program using the same port before starting a test.

## Setup and Run

Run the following commands from this directory:

```sh
python -m venv .venv
```

Activate the virtual environment. In Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```sh
source .venv/bin/activate
```

Install the dependency and start the interactive runner:

```sh
python -m pip install -r requirements.txt
python test_runner.py
```

The runner displays available test ID ranges and asks for one test ID, such as `CON-001`. It has 42 test IDs in total, runs one selected test, and prints whether it succeeded, failed, or raised a runtime error. Run the program again to select another test.

## Test Groups

| ID range | Group | Coverage area |
|---|---|---|
| `CON-001`–`CON-008` | Connection | Startup announcement and initialization handshake cases. |
| `PRO-001`–`PRO-015` | Protocol | Serial command and protocol behavior. |
| `UPD-001`–`UPD-006` | Update | Image update session behavior. |
| `IMG-001`–`IMG-010` | Image | Image transfer cases using RGB565 data. |
| `STR-001`–`STR-003` | Stress | Repeated image transfer loads; the scripts are set up for 60, 300, and 600 image sends. |

Test implementations are in [`tests_suites/`](tests_suites/). The runner is interactive and does not provide a command to execute every test automatically.

## Configuration and Test Images

The main serial and image settings are in [`config.py`](config.py):

| Setting | Default |
|---|---:|
| Serial port | `COM3` |
| Baud rate | `115200` |
| Read timeout | `0.5` seconds |
| Command write timeout | `2` seconds |
| Image timeout | `10` seconds |
| Image dimensions | 131 × 131 pixels |
| Bytes per image | 34,322 |
| Image count | 6 |

Prepared RGB565 files are stored in [`test_data/`](test_data/). [`generate_images.py`](generate_images.py) recreates the zero, white, pattern, alternating-byte, and deterministic random test images in that directory.

## Test Effects

Image and update tests send data to the ESP32 and can replace the device's `/images/img1.rgb565` through `/images/img6.rgb565` files. Stress tests send many images. Run these tests with a development device and SD card whose contents can be overwritten; they do not preserve existing device images.

## Related Documentation

- [Firmware overview and upload instructions](../README.md)
- [Development setup](../../docs/development/setup.md)
- [Communication protocol](../../docs/architecture/communication-protocol.md)
