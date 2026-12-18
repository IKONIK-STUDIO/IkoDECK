#pragma once

#include <SPI.h>

class Display {
public:
    void initializeDisplay();
    SPIClass& getDisplaySPI();
private:
    TFT_eSPI tft;
};