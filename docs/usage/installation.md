# Installation Guide

IkoDECK is a DIY device. Install the desktop application from its Python source and build/upload the ESP32 firmware separately.

## Desktop application installation

### Requirements

- Windows 10 or later (the current key-launch and audio-control code uses Windows APIs)
- Python 3.10 or later
- USB data cable for the ESP32
- USB-to-serial driver appropriate for the USB bridge on the ESP32 board

### Install dependencies and launch

Open a terminal in `desktop/` and run:

```powershell
python -m pip install -r requirement.txt
python GUI.py
```

There is no packaged installer or standalone executable yet. `GUI.py` is the graphical application entry point; `main.py` is not.

### Connect the deck

On the Setup page, use **Auto find**, or refresh and select the ESP32 serial port manually, then connect. Communication uses 115200 baud. If Windows does not show a serial port, verify the USB cable supports data and install the board's USB-serial driver.

## ESP32 firmware installation

### Requirements

- DOIT ESP32 DevKit V1 / ESP-WROOM-32 board
- USB data cable
- Repository checkout
- PlatformIO Core or PlatformIO IDE for Visual Studio Code

### Build and upload

Open a terminal in `firmware/IkoDECK/` and run:

```sh
pio run
pio run -t upload
```

If PlatformIO does not select the port automatically, list ports and provide the ESP32 port:

```sh
pio device list
pio run -t upload --upload-port COM3
```

View serial output with:

```sh
pio device monitor -b 115200
```

Use the [wiring guide](../assembly/wiring-guide.md) for the current prototype pin assignments. For first connection and image upload, see the [user guide](user-guide.md); protocol details are in the [communication protocol](../architecture/communication-protocol.md).
