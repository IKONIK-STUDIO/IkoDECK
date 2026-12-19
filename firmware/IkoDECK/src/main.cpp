// Inlclude Arduino Library
#include <Arduino.h>

// Include the header files
#include "potentiometers.h"
#include "storage.h"
#include "buttons.h"
#include "display.h"
#include "serial_protocol.h"
#include "image_manager.h"

// Create instances of the classes
Potentiometers potentiometers;
Display display;
Storage storage;
Buttons buttons;
SerialProtocol serialProtocol;
ImageManager imageManager(storage);

void setup() {
    serialProtocol.initialize(); // Initialize the serial communication protocol

    // Initialize the potentiometers and buttons
    potentiometers.initialize();
    buttons.initialize();

    display.initializeDisplay(); // Initialize the display

    // Initialize the storage and create the images directory
    if (!storage.initializeStorage(display.getDisplaySPI())) {
        Serial.println("ERROR: FATAL_ERROR_SD_INITIALIZATION");
        return;
    }

    // Create the images directory on the storage
    if (!storage.createImagesDirectory()) {
        Serial.println("ERROR: FATAL_ERROR_IMAGES_DIRECTORY");
        return;
    }
}

void loop() {
    serialProtocol.checkSerial(imageManager); // Check for incoming serial messages and handle image transfer

    // Update the state of buttons and potentiometers
    buttons.update();
    potentiometers.update();
}