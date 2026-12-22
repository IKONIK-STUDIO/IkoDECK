# Development Setup

This guide covers preparing the IkoDECK source repository for development. It is separate from the [desktop application installation guide](../usage/installation.md), which is intended for end users.

## Desktop Application Development

**Work in progress:** the desktop application has not been implemented yet. The sections below identify the setup topics that will be documented when its source is available.

### Requirements and Dependencies

Work in progress. The Python version and desktop application dependencies have not been defined in project files.

### Python Environment

Work in progress. Virtual environment and dependency installation instructions will be added with the desktop application source.

### Run the Application from Source

Work in progress. No desktop application entry point is available yet.

### Desktop Application Tests

Work in progress. No desktop application test commands are defined yet.

## ESP32 Firmware Development

### Requirements

- Git.
- PlatformIO Core, or the PlatformIO IDE for Visual Studio Code.
- An ESP32 DevKit V1 for upload and hardware testing.

PlatformIO Core and IDE installation instructions are available from the [PlatformIO documentation](https://docs.platformio.org/en/latest/core/installation/index.html).

### Clone the Repository

```sh
git clone https://github.com/IKONIK-STUDIO/IkoDECK.git
cd IkoDECK
```

### Build and Upload the Firmware

Run the following commands from `firmware/IkoDECK/`:

```sh
pio run
pio run -t upload
```

If the upload port is not detected automatically, list the available ports and specify the ESP32 port. Replace `COM3` with the port reported on the development computer.

```sh
pio device list
pio run -t upload --upload-port COM3
```

Open the serial monitor at the configured baud rate with:

```sh
pio device monitor -b 115200
```

### Run the Interactive Serial Test Harness

The repository includes an interactive Python test harness in `firmware/tests/`. It requires Python and the `pyserial` dependency listed in `requirements.txt`. From the repository root:

```sh
cd firmware/tests
python -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux, use:

```sh
source .venv/bin/activate
```

Install the test dependency and start the interactive runner:

```sh
python -m pip install -r requirements.txt
python test_runner.py
```

The test configuration defaults to `COM3` at 115200 baud. Update `SERIAL_PORT` in `firmware/tests/config.py` if the board uses another port. The harness communicates with the connected device; it is not a desktop application test suite.
