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

The repository does not currently include an automated or interactive firmware test harness. Firmware validation is performed by building with PlatformIO and testing on the connected ESP32 hardware.
