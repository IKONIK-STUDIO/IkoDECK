#pragma once

#include <Arduino.h>
#include <SPI.h>

class Storage {
public:
    void prepareChipSelect();
    bool initializeStorage(SPIClass& spi);
    bool createImagesDirectory();

    bool createPicture(
        const char* fileName,
        const uint8_t* imageData,
        size_t dataSize
    );

    bool clearImagesDirectory();

    bool checkSDCardIsEmpty();
    bool checkSDCardFileStructure();

    bool readFile(
        const char* path,
        uint8_t*& buffer,
        size_t& fileSize
    );

private:
    bool isInitialized = false;
};
