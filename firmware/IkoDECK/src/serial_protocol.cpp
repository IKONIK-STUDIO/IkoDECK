// Include Arduino Library
#include "Arduino.h"

// Include the header file
#include "serial_protocol.h"
#include "config.h"
#include "image_manager.h"

ImageManager imageManager;

void SerialProtocol::initialize() {
    Serial.begin(SERIAL_BAUD_RATE); // Initialize the serial communication with the specified baud rate
    while (!Serial); // Wait for the serial port to be ready

    // Wait for the Stream Deck to send the initialization message
    while (!isInitialized) {
        Serial.println("STREAM_DECK_INITIAL"); // Send the initialization message to the Stream Deck

        // Wait for a response from the Stream Deck
        if (Serial.available()) {
            String message = Serial.readStringUntil('\n'); // Read the incoming message from the Stream Deck

            if (message == "STREAM_DECK_INITIAL") isInitialized = true; // If the Stream Deck responds with the initialization message, set isInitialized to true
        }
    }
}

void SerialProtocol::sendKeyPress(uint8_t key) {
    // Send a key press event over the serial connection
    Serial.print("KEY_PRESS_");
    Serial.println(key);
}

void SerialProtocol::sendPotentiometerValue(uint8_t potNumber, int value) {
    // Send a potentiometer value event over the serial connection
    Serial.print("POT_");
    Serial.print(potNumber);
    Serial.print("_VALUE_");
    Serial.println(value);
}

void SerialProtocol::sendPotentiometerButtonPress(uint8_t potNumber) {
    // Send a potentiometer button press event over the serial connection
    Serial.print("POT_");
    Serial.print(potNumber);
    Serial.println("_BUTTON_PRESS");
}

void SerialProtocol::checkSerial() {
    if (Serial.available()) {
        String message = Serial.readStringUntil('\n');

        if (message == "STREAM_DECK_UPDATE") {
            Serial.println("STREAM_DECK_UPDATE");

            imageManager.beginImageTransfer();
        }
    }
}