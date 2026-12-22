# Installation Guide

IkoDECK is a DIY project with an ESP32 firmware and a planned desktop application. The desktop application is not ready for installation yet. Firmware build and upload instructions are provided below.

## Desktop Application Installation

**Work in progress:** the desktop application is still under development. The following sections identify the end-user installation topics that will be completed when the application is ready.

### System Requirements and Supported Operating Systems

Work in progress.

### Download and Installation

Work in progress. No desktop application release package is available yet.

### USB Serial Drivers

Work in progress. The USB-to-serial bridge and driver requirements will be documented for the supported device and operating systems.

### First Launch and Device Connection

Work in progress.

### Application Updates

Work in progress. The release and update process has not been defined yet.

## ESP32 Firmware Installation

### Requirements

- An ESP32 DevKit V1 connected with a USB data cable.
- The IkoDECK repository.
- [PlatformIO IDE for Visual Studio Code](https://docs.platformio.org/en/stable/integration/ide/pioide.html), which includes PlatformIO Core, or [PlatformIO Core](https://docs.platformio.org/en/latest/core/installation/index.html) installed separately.

### Build and Upload

Open a terminal in the `firmware/IkoDECK/` directory. Build the project and upload the firmware:

```sh
pio run
pio run -t upload
```

The project configuration selects the DOIT ESP32 DevKit V1 board and Arduino framework. PlatformIO may select the serial port automatically. If it does not, list the available ports and specify the board's port (replace `COM3` with the port shown on your computer):

```sh
pio device list
pio run -t upload --upload-port COM3
```

### Serial Monitor

To view firmware output after upload, run:

```sh
pio device monitor -b 115200
```

The [wiring guide](../assembly/wiring-guide.md) lists the current GPIO assignments. The [communication protocol](../architecture/communication-protocol.md) describes the serial messages exchanged with the desktop application.
