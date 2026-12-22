#pragma once

#include <SPI.h>
#include <TFT_eSPI.h>

class Display {
public:
    void initializeDisplay();
    void clearScreen(uint8_t color);
    void drawPicture(uint8_t pictureNum, const uint16_t* imageData);

    SPIClass& getDisplaySPI();
private:
    TFT_eSPI tft;
};