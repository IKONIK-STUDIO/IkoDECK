// Include Arduino Library
#include <Arduino.h>

// Include libraries
#include <cstring>

// Include the project header files
#include "serial_protocol.h"
#include "config.h"
#include "image_manager.h"
#include "display.h"

// Start serial communication and announce the device
void SerialProtocol::initialize() {
    Serial.begin(SERIAL_BAUD_RATE);

    lastActivityTime = millis();

    Serial.println("STREAM_DECK_INITIAL");
}

// Send a button press message to the PC
void SerialProtocol::sendKeyPress(uint8_t key) {
    Serial.print("KEY_PRESS_");
    Serial.println(key);
}

// Send a potentiometer value to the PC
void SerialProtocol::sendPotentiometerValue(uint8_t potNumber, int value) {
    Serial.print("POT_");
    Serial.print(potNumber);
    Serial.print("_VALUE_");
    Serial.println(value);
}

// Send a potentiometer button press message to the PC
void SerialProtocol::sendPotentiometerButtonPress(uint8_t potNumber) {
    Serial.print("POT_");
    Serial.print(potNumber);
    Serial.println("_BUTTON_PRESS");
}

// Read and process incoming serial data
void SerialProtocol::checkSerial(ImageManager& imageManager, Display& display) {
    // Repeat the initialization message until the PC responds
    if (!initialized && millis() - lastActivityTime >= 1000) {
        Serial.println("STREAM_DECK_INITIAL");
        lastActivityTime = millis();
    }

    // Read image bytes separately from line-based messages
    if (receiveState == ReceiveState::RECEIVING_IMAGE) {
        processImageData(imageManager);
        handleTransferTimeout(imageManager);
        return;
    }

    // Check whether the active image transfer has timed out
    handleTransferTimeout(imageManager);

    // Read incoming line-based messages
    while (Serial.available()) {
        char incomingByte = Serial.read();

        lastActivityTime = millis();

        if (incomingByte == '\n') {
            // Process a message after its line ending arrives
            messageBuffer[messageLength] = '\0';

            processMessage(messageBuffer, imageManager, display);

            messageLength = 0;

            if (receiveState == ReceiveState::RECEIVING_IMAGE) {
                processImageData(imageManager);
                return;
            }

            continue;
        }

        if (incomingByte == '\r') continue;

        // Reject messages that exceed the input buffer
        if (messageLength >= sizeof(messageBuffer) - 1) {
            messageLength = 0;
            sendErrorMessage(1);
            continue;
        }

        messageBuffer[messageLength++] = incomingByte;
    }
}

bool SerialProtocol::isUpdateActive() const {return updateActive;}

bool SerialProtocol::isInitialized() const {return initialized;}

// Handle one complete command from the PC
void SerialProtocol::processMessage(const char* message, ImageManager& imageManager, Display& display) {
    // Complete the device initialization handshake
    if (!initialized) {
        if (strcmp(message, "STREAM_DECK_INITIAL") == 0) {
            initialized = true;
        }

        return;
    }

    // Start a new image update session
    if (strcmp(message, "STREAM_DECK_UPDATE") == 0) {
        if (receiveState != ReceiveState::WAITING_FOR_MESSAGE) {
            sendErrorMessage(2);
            return;
        }

        imageManager.beginUpdate();

        receivedImageCount = 0;
        updateActive = true;

        Serial.println("STREAM_DECK_UPDATE");
        return;
    }

    // Begin receiving the next image
    if (strcmp(message, "PICTURE_START") == 0) {
        if (!updateActive || receiveState != ReceiveState::WAITING_FOR_MESSAGE) {
            sendErrorMessage(2);
            return;
        }

        ImageError error = imageManager.beginImageTransfer();

        if (error != ImageError::NONE) {
            sendErrorMessage(static_cast<uint8_t>(error) + 10);
            return;
        }

        receivedImageBytes = 0;
        receiveState = ReceiveState::RECEIVING_IMAGE;
        lastActivityTime = millis();

        return;
    }

    // Finish receiving and save the current image
    if (strcmp(message, "PICTURE_END") == 0) {
        if (receiveState != ReceiveState::WAITING_FOR_IMAGE_END) {
            sendErrorMessage(3);
            resetReceiveState();
            imageManager.abortImageTransfer();
            return;
        }

        ImageError error = imageManager.finishImageTransfer();

        if (error == ImageError::NONE) {
            Serial.println("PICTURE_LOSSLESS");

            receivedImageCount++;

            if (receivedImageCount >= TOTAL_IMAGES) {
                receivedImageCount = 0;

                imageManager.displayAllImages(display);

                updateActive = false;

                Serial.println("STREAM_DECK_UPDATE_COMPLETE");
            }
        } else {
            if (error == ImageError::IMAGE_SIZE_INCOMPLETE) {
                Serial.println("PICTURE_LOSS");
            }

            sendErrorMessage(static_cast<uint8_t>(error) + 10);
        }

        resetReceiveState();
        return;
    }

    // Report commands that are not recognized
    sendErrorMessage(4);
}

// Read available image data in bounded chunks
void SerialProtocol::processImageData(ImageManager& imageManager) {
    uint8_t buffer[512];

    while (Serial.available() > 0 && receivedImageBytes < IMAGE_DATA_SIZE) {
        size_t remainingBytes = IMAGE_DATA_SIZE - receivedImageBytes;

        size_t availableBytes = static_cast<size_t>(Serial.available());

        // Limit each read to the buffer size and remaining image data
        size_t bytesToRead = availableBytes < sizeof(buffer) ? availableBytes : sizeof(buffer);

        bytesToRead = min(bytesToRead, remainingBytes);

        size_t bytesRead = Serial.read(buffer, bytesToRead);

        if (bytesRead == 0) break;

        // Pass each received chunk to the image manager
        ImageError error = imageManager.receiveImageData(buffer, bytesRead);

        if (error != ImageError::NONE) {
            sendErrorMessage(static_cast<uint8_t>(error) + 10);

            imageManager.abortImageTransfer();
            resetReceiveState();

            return;
        }

        receivedImageBytes += bytesRead;
        lastActivityTime = millis();
    }

    // Wait for the end command after receiving the complete image
    if (receivedImageBytes == IMAGE_DATA_SIZE) {
        receiveState = ReceiveState::WAITING_FOR_IMAGE_END;
        messageLength = 0;
    }
}

// Handle a timeout during the current image transfer
void SerialProtocol::handleTransferTimeout(ImageManager& imageManager) {
    if (receiveState == ReceiveState::WAITING_FOR_MESSAGE) return;

    if (millis() - lastActivityTime >= SERIAL_IMAGE_TIMEOUT_MS) {
        bool imageDataIncomplete = receiveState == ReceiveState::RECEIVING_IMAGE && receivedImageBytes < IMAGE_DATA_SIZE;

        imageManager.abortImageTransfer();

        if (imageDataIncomplete) {
            // Keep the current image active so the PC can retry it.
            Serial.println("PICTURE_LOSS");
        } else {
            updateActive = false;
            receivedImageCount = 0;
        }

        sendErrorMessage(5);

        resetReceiveState();
    }
}

// Send a user-readable message for the given error code
void SerialProtocol::sendErrorMessage(uint8_t errorCode) {
    Serial.print("ERROR: ");

    switch (errorCode) {
        case 1:
            Serial.println("Message too long");
            break;

        case 2:
            Serial.println("Message received in an invalid state");
            break;

        case 3:
            Serial.println("Invalid PICTURE_END");
            break;

        case 4:
            Serial.println("Unknown message");
            break;

        case 5:
            Serial.println("Image transfer timeout");
            break;
        
        case 6:
            Serial.println("Images directory missing or inaccessible");
            break;
        
        case 7:
            Serial.println("Failed to open file");
            break;
        
        case 8:
            Serial.println("Empty file");
            break;
        
        case 9:
            Serial.println("Memory allocation failed");
            break;

        case 10:
            Serial.println("File read failed");
            break;

        case 11:
            Serial.println("Memory allocation failed");
            break;

        case 12:
            Serial.println("Invalid image data");
            break;

        case 13:
            Serial.println("Image size exceeded the allowed limit");
            break;

        case 14:
            Serial.println("Incomplete image received");
            break;

        case 15:
            Serial.println("SD card storage error");
            break;

        case 16:
            Serial.println("Invalid image number");
            break;

        case 17:
            Serial.println("SD initialization failed");
            break;

        case 18:
            Serial.println("SD card not initialized");
            break;

        case 19:
            Serial.println("Directory creation failed");
            break;

        case 20:
            Serial.println("Invalid file data");
            break;

        case 21:
            Serial.println("File removal failed");
            break;

        case 22:
            Serial.println("File creation failed");
            break;

        case 23:
            Serial.println("File write failed");
            break;

        case 24:
            Serial.println("Failed to open images directory");
            break;

        case 25:
            Serial.println("Nested directory found");
            break;
        
        case 26:
            Serial.println("File removal failed");
            break;
        
        case 27:
            Serial.println("Fatal error sd initialization");
            break;
        
        case 28:
            Serial.println("Fatal error images directory");
            break;

        default:
            Serial.println("Unknown error code");
            break;
    }
}

// Reset receive tracking before processing the next command
void SerialProtocol::resetReceiveState() {
    receiveState = ReceiveState::WAITING_FOR_MESSAGE;

    receivedImageBytes = 0;
    messageLength = 0;

    lastActivityTime = millis();
}
