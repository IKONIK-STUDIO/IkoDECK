# IkoDECK Communication Protocol

**Status:** Draft  
**Scope:** Communication between the IkoDECK desktop application (PC) and the IkoDECK ESP32 device (DECK).

## 1. Purpose

This document describes the currently defined communication between the IkoDECK desktop application and the ESP32 device.

It records the messages and communication sequences agreed upon so far. Details that have not yet been decided are explicitly marked as pending and must not be treated as finalized requirements.

## 2. Communication Overview

The protocol uses a serial connection between the PC and the DECK.

The two sides have different responsibilities:

- **PC:** Discovers the device, initiates communication, sends display images, and receives button and rotary input notifications.
- **DECK:** Responds to initialization, receives display images, reports image-transfer results, and sends physical input notifications.

Communication uses serial at 115200 baud. Text messages end with a newline (`\n`); the firmware ignores carriage returns (`\r`).

## 3. Message Definitions

The message names below are written exactly as currently defined.

### 3.1 Initialization

| Property | Definition |
|---|---|
| Message | `STREAM_DECK_INITIAL` |
| Direction | DECK -> PC, PC -> DECK |
| Purpose | Identify the IkoDECK device and complete the initial handshake. |

**Sequence:**

1. The PC scans the available serial ports, looking for the value `STREAM_DECK_INITIAL`.
2. When the PC detects this value, it sends `STREAM_DECK_INITIAL` back to the DECK.

The DECK repeats its initialization message while waiting for the PC response.

### 3.2 Picture Update Handshake and Transfer

The picture update process begins with a handshake between the PC and the DECK.

The purpose of this handshake is to prepare both devices for the upcoming image transfer and reduce the possibility of data loss during communication.

**Handshake sequence:**

1. The PC sends `STREAM_DECK_UPDATE`.
2. The DECK responds with `STREAM_DECK_UPDATE`.
3. After the handshake is completed, the PC begins transferring the six images.

**Picture transfer sequence:**

The PC transfers six images, one for each of the six physical buttons.

For each image:

1. The PC sends `PICTURE_START`.
2. The PC sends the image bytes.
3. The PC sends `PICTURE_END`.
4. The DECK checks whether all image data was received.
5. If the image data was received completely, the DECK sends `PICTURE_LOSSLESS`.
6. If the image data was not received completely, the DECK sends `PICTURE_LOSS`.
7. If `PICTURE_LOSS` is received, the PC resends the image.

This process is repeated until all six images have been transferred.

| Message | Direction | Meaning |
|---|---|---|
| `STREAM_DECK_UPDATE` | PC -> DECK | Initiates the picture update handshake. |
| `STREAM_DECK_UPDATE` | DECK -> PC | Responds to the handshake and indicates readiness for the transfer. |
| `PICTURE_START` | PC -> DECK | Marks the beginning of an image transfer. |
| Image bytes | PC -> DECK | Contains the image data being transferred. |
| `PICTURE_END` | PC -> DECK | Marks the end of the image transfer. |
| `PICTURE_LOSSLESS` | DECK -> PC | Indicates that the image data was received completely. |
| `PICTURE_LOSS` | DECK -> PC | Indicates that the image data was not received completely. The PC must resend it. |
| `STREAM_DECK_UPDATE_COMPLETE` | DECK -> PC | Indicates that all six images have been received. |

Each image is a 131 × 131 pixel RGB565 image, with the high byte sent first for each pixel. The PC sends exactly 34,322 bytes per image, followed by the `PICTURE_END` message. The DECK's image-transfer inactivity timeout is 5 seconds. The PC must wait for the corresponding image result before sending the next image.

`PICTURE_LOSS` indicates that the DECK did not receive the full image payload before its transfer timeout. The PC should resend that image. Other failures are reported with an `ERROR: ...` message and do not indicate that the image should be treated as successfully transferred.

### 3.4 Key Press

| Property | Definition |
|---|---|
| Message format | `KEY_PRESS_(1-6)` |
| Direction | DECK -> PC |
| Purpose | Notify the PC that a physical button was pressed. |

The DECK sends a message identifying which of the six buttons was pressed.

The number identifies the button, from 1 to 6. The PC receives this notification and handles the corresponding configured action.

Messages are newline-terminated. The firmware sends a press notification when a button is pressed; it does not send a release notification.

### 3.5 Rotary Encoder Events

The DECK reports changes from its two rotary encoders and press events from their push buttons.

| Message format | Direction | Meaning |
|---|---|---|
| `POT_1_VALUE_<integer>` | DECK -> PC | Rotary encoder 1 position changed. |
| `POT_2_VALUE_<integer>` | DECK -> PC | Rotary encoder 2 position changed. |
| `POT_1_BUTTON_PRESS` | DECK -> PC | Rotary encoder 1 button pressed. |
| `POT_2_BUTTON_PRESS` | DECK -> PC | Rotary encoder 2 button pressed. |

As with the six matrix buttons, encoder button release events are not sent. The desktop application must recognize these messages to support the rotary controls.

## 4. Pending Protocol Decisions

The following details must be agreed upon before the protocol can be considered fully specified:

- Maximum resend attempts and desktop-side timeout behavior.
- Desktop-side actions assigned to the rotary encoder messages.

Until these decisions are agreed upon, implementations must not assume values or behavior that are not defined in this document.

## 5. Implementation Agreement

The PC application and DECK firmware must implement the same agreed protocol.

If either side requires a change to a message or communication sequence, the change must be discussed and reflected in this document so that both implementations remain compatible.

Only details explicitly defined in this document should be treated as agreed protocol requirements.
