// Include Arduino Library
#include <Arduino.h>

// Include the header files
#include "rotary_encoders.h"
#include "storage.h"
#include "buttons.h"
#include "display.h"
#include "serial_protocol.h"
#include "image_manager.h"

// Create instances of the classes
RotaryEncoders rotaryEncoders;
Display display;
Storage storage;
Buttons buttons;
SerialProtocol serialProtocol;
ImageManager imageManager(storage);

void setup() {
    serialProtocol.initialize(); // Initialize the serial communication protocol

    // Initialize the potentiometers and buttons
    rotaryEncoders.initialize();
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
    
}