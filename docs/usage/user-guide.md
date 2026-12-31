# IkoDECK User Guide

This guide covers the current Python desktop GUI and the firmware functions it can use. The application is launched from source; a packaged installer is not currently provided.

## Start and connect

1. Connect the ESP32 to the computer with a USB data cable and power on the deck.
2. Start the application with `python GUI.py` from the `desktop/` directory.
3. On **Setup**, select **Auto find** or refresh the serial-port list and choose the ESP32 port.
4. Select **Connect**. The status shows the connected port when successful.

The serial connection uses 115200 baud. If no device is found, check that the firmware is running, the cable carries data, and the correct USB serial driver is installed.

## Assign and upload key images

1. Open **Keys** and click one of the six key tiles.
2. Choose a PNG or JPG image. The application converts it to RGB and resizes it to 131 × 131 pixels for the deck.
3. Repeat for any other keys. Use **Delete** to clear a tile.
4. Click **Send to deck** to upload all six slots.

An empty slot is uploaded as a black image. The transfer sends six fixed-size RGB565 images over serial. Keep the deck connected until the update finishes; progress and errors appear in the Debug log.

## Button actions

The current GUI supports executable-path bindings for key events. In **Debug**, enter a command in this form and send it:

```text
connect_KEY_PRESS_1->C:\path\to\program.exe
```

Use a key number from 1 to 6 and an existing executable path. The binding is saved in the application's local data. When that physical key is pressed, the application launches the bound program. Current fallback actions are temporary: key 1 opens Notepad, key 2 prints a placeholder, and keys 3–6 have no default action.

## Rotary controls

- Encoder 1 changes the Windows default output volume; pressing its knob toggles mute.
- Encoder 2 position is displayed and logged, but has no assigned host action yet.
- Encoder 2's push-button event is logged; it currently has no host action.

## Debug page

The **Debug** page shows received serial messages and application events. **Send raw** writes a text command to the connected deck. **Save log** stores the visible log, and **Clear terminal** clears it from the window.

## Local application data

The application stores resized images, layout settings, and key bindings under `%APPDATA%/IkoDECKapp` on Windows. The source log-dump helper writes files under `desktop/logs/`.
