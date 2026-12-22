# Project Goals and Requirements

## Core Goals (Mandatory MVP Scope)

The goal of IkoDECK is to create a custom-built, six-button programmable control device consisting of ESP32-based hardware and a desktop application running on a computer.

### 1. Hardware

1. **Six Physical Buttons:** The device must have six individually usable physical buttons.
2. **Display:** The device must have a display capable of showing a unique image for each button.
3. **ESP32-Based Operation:** The hardware must be controlled by an ESP32 microcontroller.
4. **Reproducibility:** The hardware design, components, and wiring must be documented so that the device can be built again.

### 2. Firmware

1. **Button Detection:** The firmware must independently detect all six physical buttons.
2. **Button Identification:** When a button is pressed, the firmware must identify which of the six buttons was pressed.
3. **Serial Communication:** The firmware must communicate with the desktop application according to the IkoDECK communication protocol.
4. **Image Reception:** The firmware must receive image data sent by the desktop application.
5. **Transfer Verification:** After receiving image data, the firmware must report whether the transfer was successful using either `PICTURE_LOSSLESS` or `PICTURE_LOSS`.
6. **Image Display:** The firmware must display each received image in the display area corresponding to its button.
7. **Rotary Encoders:** The firmware must report position changes and push-button presses from both rotary encoders.

### 3. Desktop Application

1. **Device Detection:** The application must detect the IkoDECK device by scanning available serial ports.
2. **Six-Button Configuration:** The application must allow all six buttons to be configured independently.
3. **Individual Images:** A separate image must be assignable to each button.
4. **Individual Actions:** A separate action must be assignable to each button.
5. **Image Importing:** The application must allow images to be imported and converted to the firmware's 131 × 131 RGB565 format.
6. **Change Synchronization:** The application must only resend images whose actual content has changed. A change in the file path alone must not trigger another transfer.
7. **Program Launching:** Users must be able to specify a custom executable path that the application launches when the corresponding button is pressed.
8. **Protocol-Based Communication:** The application must follow the IkoDECK communication protocol, including the update handshake and image-transfer verification.
9. **Failed Image Transfer Handling:** If the application receives `PICTURE_LOSS`, it must resend the affected image.
10. **Rotary Encoder Support:** The application must handle position and push-button messages from both rotary encoders.

## Measurable Technical Metrics

The following criteria define how the completion of the MVP can be verified.

| Area | Success Criterion |
|---|---|
| Physical buttons | All six buttons can be detected and identified independently. |
| Button configuration | Each of the six buttons can have its own image and action. |
| Button press communication | A button press reaches the PC as the corresponding `KEY_PRESS_(1-6)` message. |
| Rotary encoder communication | Both encoder positions and push-button presses reach the PC using the documented protocol messages. |
| Image display | Each button displays its corresponding individual image. |
| Image-transfer verification | The DECK reports the result of every image transfer using `PICTURE_LOSSLESS` or `PICTURE_LOSS`. |
| Failed image transfer | If `PICTURE_LOSS` is received, the application resends the affected image. |
| Image updates | Image updates take place after the `STREAM_DECK_UPDATE` handshake. |
| Unnecessary transfers | Images with unchanged content are not transferred again. |
| Image format | Imported images are converted to 131 × 131 RGB565 payloads. |
| Platform support | The desktop application can be used on Windows, Linux, and macOS. |

**Technical values still to be determined:**

- Maximum permitted time between a physical button press and its processing by the desktop application.
- Maximum permitted image-transfer duration.

Specific numerical limits will be added after implementation and testing.

## Optional and Future Development Goals

The following features are not part of the MVP. They may be considered for future versions.

- A graphical user interface (GUI) to replace the initial CLI-based application.
- Support for multiple configuration profiles.
- Automatic profile switching based on the currently active desktop application.
- Additional button actions and integrations to be determined in the future.

These features must not prevent the completion of the core project requirements.

## Non-Goals (Scope Exclusions)

The following are outside the scope of the MVP:

- Reproducing the entire feature set of the commercial Stream Deck product line.
- Supporting an unlimited number of physical buttons.
- Managing multiple IkoDECK devices simultaneously.
- Automatic application detection and profile switching.
- Developing the graphical user interface as part of the initial CLI version.

## Project Completion Criteria

The IkoDECK MVP is considered complete when:

1. The hardware is fully functional and all six physical buttons can be used.
2. The ESP32 firmware and desktop application communicate according to the documented protocol.
3. Each of the six buttons can be assigned an individual image and action.
4. Images can be transferred successfully and displayed on the device.
5. Failed image transfers can be detected and handled.
6. The desktop application can execute the configured actions.
7. The project documentation provides sufficient information to understand and reproduce the device.
