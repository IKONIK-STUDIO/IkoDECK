#include <Arduino.h>
#include <TFT_eSPI.h>
#include "display.h"

void Display::initializeDisplay() {
    tft.init();
    tft.setRotation(1);
}

SPIClass& Display::getDisplaySPI() {
    return tft.getSPIinstance();
}