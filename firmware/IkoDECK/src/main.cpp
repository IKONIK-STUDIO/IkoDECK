// Include the Arduino library
#include <Arduino.h>

// Include the libraries
#include <SPI.h>
#include <SD.h>
#include <TFT_eSPI.h>

// Include the header files
#include "config.h"
#include "potentiometers.h"
#include "storage.h"
#include "buttons.h"
#include "display.h"

Potentiometers potentiometers;
Display display;
Storage storage;
Buttons buttons;

void setup() {
    Serial.begin(115200);

    potentiometers.initialize();
    display.initializeDisplay();
    storage.initializeStorage(display.getDisplaySPI());
}

void loop() {

}