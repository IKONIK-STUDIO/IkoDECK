#pragma once

#include <SPI.h>

class Storage {
public:
    void initializeStorage(SPIClass& spi);
    void createImagesDirectory();
    void createPicture(const char* fileName, const uint8_t* imageData, size_t dataSize);
    void clearImagesDirectory();

    bool checkSDCardIsEmpty();
    bool checkSDCardFileStructure();
    bool readFile(const char* path, uint8_t*& buffer, size_t& fileSize);
private:
    
};