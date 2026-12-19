// Include the TFT display library
#include <TFT_eSPI.h>

// Include the display class declaration
#include "display.h"

// Initialize the TFT display and set its rotation
void Display::initializeDisplay() {
    tft.init();
    tft.setRotation(1);
}

// Return the SPI instance used by the display
SPIClass& Display::getDisplaySPI() {
    return tft.getSPIinstance();
}