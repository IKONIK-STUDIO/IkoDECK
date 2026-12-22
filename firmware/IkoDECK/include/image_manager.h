#pragma once

#include <Arduino.h>

#include "display.h"

class Storage;
class Display;

constexpr size_t IMAGE_WIDTH = 131;
constexpr size_t IMAGE_HEIGHT = 131;
constexpr size_t IMAGE_BYTES_PER_PIXEL = 2;

constexpr size_t IMAGE_DATA_SIZE = IMAGE_WIDTH * IMAGE_HEIGHT * IMAGE_BYTES_PER_PIXEL;

constexpr uint8_t TOTAL_IMAGES = 6;

enum class ImageError : uint8_t {
    NONE,
    MEMORY_ALLOCATION,
    INVALID_IMAGE_DATA,
    IMAGE_SIZE_EXCEEDED,
    IMAGE_SIZE_INCOMPLETE,
    STORAGE_ERROR,
    INVALID_IMAGE_NUMBER
};

class ImageManager {
public:
    explicit ImageManager(Storage& storage);

    void beginUpdate();

    ImageError beginImageTransfer();
    ImageError receiveImageData(const uint8_t* data, size_t length);
    ImageError finishImageTransfer();

    void abortImageTransfer();

    void displayAllImages(Display& display);

    ImageError getLastError() const;

private:
    Storage& storage;

    uint8_t* imageData = nullptr;
    size_t dataSize = 0;

    uint8_t picNumber = 1;

    bool isReceiving = false;

    ImageError lastError = ImageError::NONE;

    void releaseImageMemory();
};