// Include libraries
#include <TFT_eSPI.h>

// Include the display class declaration
#include "display.h"
#include "config.h"

// Initialize the TFT display and set its rotation
void Display::initializeDisplay() {
    // Keep the display deselected until its SPI initialization begins
    pinMode(TFT_CS, OUTPUT);
    digitalWrite(TFT_CS, HIGH);
    tft.init();
    tft.setRotation(1);
    tft.setSwapBytes(true);
}

void Display::clearScreen(uint8_t color) {
    // Fill the screen with the selected color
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
    // Declare the position variables
    int32_t x;
    int32_t y;

    // Set the position variables
    switch (pictureNum) {
        case 1:
            x = 7; y = 11;
            break;
        
        case 2:
            x = 173; y = 11;
            break;
        
        case 3:
            x = 340; y = 11;
            break;
        
        case 4:
            x = 7; y = 178;
            break;
        
        case 5:
            x = 173; y = 178;
            break;
        
        case 6:
            x = 340; y = 178;
            break;
        
        default:
            return;
    }

    // Draw the image to the given positions
    tft.pushImage(x, y, 131, 131, imageData);
}

// Return the SPI instance used by the display
SPIClass& Display::getDisplaySPI() {
    return tft.getSPIinstance();
}
