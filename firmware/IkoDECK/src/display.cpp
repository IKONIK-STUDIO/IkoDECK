// Include the TFT display library
#include <TFT_eSPI.h>
#include "config.h"

// Include the display class declaration
#include "display.h"

// Initialize the TFT display and set its rotation
void Display::initializeDisplay() {
    // Keep the display deselected until its SPI initialization begins
    pinMode(TFT_CS, OUTPUT);
    digitalWrite(TFT_CS, HIGH);
    tft.init();
    tft.setRotation(1);
}

void Display::clearScreen(uint8_t color) {
    switch (color) {
        case 1:
            tft.fillScreen(TFT_BLACK);
            break;
        
        case 2:
            tft.fillScreen(TFT_WHITE);
            break;
        
        case 3:
            tft.fillScreen(TFT_RED);
            break;

        case 4:
            tft.fillScreen(TFT_GREEN);
            break;

        case 5:
            tft.fillScreen(TFT_BLUE);
            break;

        case 6:
            tft.fillScreen(TFT_YELLOW);
            break;

        case 7:
            tft.fillScreen(TFT_CYAN);
            break;

        case 8:
            tft.fillScreen(TFT_MAGENTA);
            break;
        
        default:
            break;
    }
}

void Display::drawPicture(uint8_t pictureNum, const uint16_t* imageData) {
    int32_t x;
    int32_t y;

    switch (pictureNum) {
        case 1:
            x = 21; y = 20;
            break;
        
        case 2:
            x = 174; y = 20;
            break;
        
        case 3:
            x = 327; y = 20;
            break;
        
        case 4:
            x = 21; y = 169;
            break;
        
        case 5:
            x = 174; y = 169;
            break;
        
        case 6:
            x = 327; y = 169;
            break;
        
        default:
            return;
    }

    tft.pushImage(x, y, 131, 131, imageData);
}

// Return the SPI instance used by the display
SPIClass& Display::getDisplaySPI() {
    return tft.getSPIinstance();
}
