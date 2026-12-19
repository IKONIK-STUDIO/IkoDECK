#pragma once

#include <SPI.h>
#include <TFT_eSPI.h>

class Display {
public:
    void initializeDisplay();
    SPIClass& getDisplaySPI();
private:
    TFT_eSPI tft;
};