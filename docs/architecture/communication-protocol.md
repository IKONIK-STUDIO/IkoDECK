
# IkoDECK Communication Protocol

**Status:** Draft  
**Scope:** Communication between the IkoDECK desktop application (PC) and the IkoDECK ESP32 device (DECK).

## 1. Purpose

This document describes the currently defined communication between the IkoDECK desktop application and the ESP32 device.

It records the messages and communication sequences agreed upon so far. Details that have not yet been decided are explicitly marked as pending and must not be treated as finalized requirements.

## 2. Communication Overview

The protocol uses a serial connection between the PC and the DECK.

The two sides have different responsibilities:

- **PC:** Discovers the device, initiates communication, sends display images, and receives button-press notifications.
- **DECK:** Responds to initialization, receives display images, checks whether image data was received completely, and reports physical button presses.

The exact serial communication settings have not yet been specified.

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

The exact timing, message framing, and behavior when initialization fails have not yet been specified.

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

The exact image encoding and the method used by the DECK to determine whether all data arrived have not yet been specified.

### 3.4 Key Press

| Property | Definition |
|---|---|
| Message format | `KEY_PRESS_(1-6)` |
| Direction | DECK -> PC |
| Purpose | Notify the PC that a physical button was pressed. |

The DECK sends a message identifying which of the six buttons was pressed.

The number identifies the button, from 1 to 6. The PC receives this notification and handles the corresponding configured action.

The exact message representation and timing requirements have not yet been specified.

## 4. Pending Protocol Decisions

The following details must be agreed upon before the protocol can be considered fully specified:

- Serial communication settings, including baud rate.
- Exact message framing and how the receiver identifies message boundaries.
- How the length of the image data is determined.
- Exact representation of each message on the serial connection, including whether messages use line endings or another delimiter.
- Image format and requirements for the transferred image data.
- How the DECK determines that all image data has arrived.
- Maximum resend attempts and timeout behavior.
- Whether the PC waits for confirmation after each image before sending the next one.
- Exact representation of `KEY_PRESS_(1-6)`.

Until these decisions are agreed upon, implementations must not assume values or behavior that are not defined in this document.

## 5. Implementation Agreement

The PC application and DECK firmware must implement the same agreed protocol.

If either side requires a change to a message or communication sequence, the change must be discussed and reflected in this document so that both implementations remain compatible.

Only details explicitly defined in this document should be treated as agreed protocol requirements.