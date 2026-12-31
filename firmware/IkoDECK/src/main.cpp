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

// Declare the variables
int lastRotaryEncoder1Position = 0;
int lastRotaryEncoder2Position = 0;
bool lastRotaryEncoder1ButtonPressed = false;
bool lastRotaryEncoder2ButtonPressed = false;
bool lastButtonStates[6] = {false};

void setup() {
    serialProtocol.initialize(); // Initialize the serial communication protocol

    // Initialize the potentiometers and buttons
    rotaryEncoders.initialize();
    buttons.initialize();

    storage.prepareChipSelect(); // Keep the SD card deselected before initializing the shared SPI bus
    display.initializeDisplay(); // Initialize the display

    // Initialize the storage and create the images directory
    if (!storage.initializeStorage(display.getDisplaySPI())) {
       serialProtocol.sendErrorMessage(27);
       return;
    }

    // Create the images directory on the storage
    if (!storage.createImagesDirectory()) {
        serialProtocol.sendErrorMessage(28);
        return;
    }

    display.clearScreen(1); // Fill the screen with black

    // Check the file structure
    if (storage.checkSDCardFileStructure()) {
        imageManager.displayAllImages(display);
    }
}

void loop() {
    serialProtocol.checkSerial(imageManager, display); // Check the serial for new messages

    // Return to the start of the code if the IkoDECK is not initialized or an update is active
    if (serialProtocol.isUpdateActive() || !serialProtocol.isInitialized()) return;

    rotaryEncoders.update(); // Read the position of the encoders

    // Send a serial message if the encoder position changed
    if (rotaryEncoders.getEncoder1Position() != lastRotaryEncoder1Position) {
        serialProtocol.sendPotentiometerValue(1, rotaryEncoders.getEncoder1Position());
        lastRotaryEncoder1Position = rotaryEncoders.getEncoder1Position();
    }
    if (rotaryEncoders.getEncoder2Position() != lastRotaryEncoder2Position) {
        serialProtocol.sendPotentiometerValue(2, rotaryEncoders.getEncoder2Position());
        lastRotaryEncoder2Position = rotaryEncoders.getEncoder2Position();
    }

    // Send a serial message if the encoder position changed
    if (rotaryEncoders.isEncoder1Pressed() != lastRotaryEncoder1ButtonPressed && !lastRotaryEncoder1ButtonPressed) {
        serialProtocol.sendPotentiometerButtonPress(1);
    }
    if (rotaryEncoders.isEncoder2Pressed() != lastRotaryEncoder2ButtonPressed && !lastRotaryEncoder2ButtonPressed) {
        serialProtocol.sendPotentiometerButtonPress(2);
    }
    
    // Send a serial message if the encoder button is pressed
    lastRotaryEncoder1ButtonPressed = rotaryEncoders.isEncoder1Pressed();
    lastRotaryEncoder2ButtonPressed = rotaryEncoders.isEncoder2Pressed();

    buttons.update(); // Update the button states

    // Check if the button states are the same, and send a serial message if not
    for (int buttonNumber = 1; buttonNumber <= 6; buttonNumber++) {
        bool isPressed = buttons.isPressed(buttonNumber);
        int buttonIndex = buttonNumber - 1;

        if (isPressed && !lastButtonStates[buttonIndex]) {
            serialProtocol.sendKeyPress(buttonNumber);
        }

        lastButtonStates[buttonIndex] = isPressed;
    }
}
