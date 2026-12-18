// Include the Arduino library
#include <Arduino.h>

// Include the libraries
#include <SPI.h>
#include <SD.h>
#include <TFT_eSPI.h>

// Include the header files
#include "potentiometers.h"

Potentiometers potentiometers;

void setup() {
    potentiometers.initialize();
}

void loop() {

}