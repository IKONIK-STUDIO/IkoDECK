#include <Arduino.h>
#include <cstring>
#include <cstdio>
#include <cstdlib>

#include "image_manager.h"
#include "storage.h"

ImageManager::ImageManager(Storage& storage): storage(storage) {}

void ImageManager::beginUpdate() {
    abortImageTransfer();

    picNumber = 1;
    lastError = ImageError::NONE;
}

ImageError ImageManager::beginImageTransfer() {
    abortImageTransfer();

    if (picNumber > TOTAL_IMAGES) {
        lastError = ImageError::INVALID_IMAGE_NUMBER;
        return lastError;
    }

    imageData = static_cast<uint8_t*>(malloc(IMAGE_DATA_SIZE));

    if (imageData == nullptr) {
        lastError = ImageError::MEMORY_ALLOCATION;
        return lastError;
    }

    dataSize = 0;
    isReceiving = true;
    lastError = ImageError::NONE;

    return ImageError::NONE;
}

ImageError ImageManager::receiveImageData(const uint8_t* data, size_t length) {
    if (!isReceiving || imageData == nullptr || data == nullptr) {
        lastError = ImageError::INVALID_IMAGE_DATA;
        return lastError;
    }

    if (length > IMAGE_DATA_SIZE - dataSize) {
        lastError = ImageError::IMAGE_SIZE_EXCEEDED;
        abortImageTransfer();
        return lastError;
    }

    memcpy(imageData + dataSize, data, length);
    dataSize += length;

    return ImageError::NONE;
}

ImageError ImageManager::finishImageTransfer() {
    if (!isReceiving || imageData == nullptr) {
        lastError = ImageError::INVALID_IMAGE_DATA;
        return lastError;
    }

    if (dataSize != IMAGE_DATA_SIZE) {
        lastError = ImageError::IMAGE_SIZE_INCOMPLETE;
        abortImageTransfer();
        return lastError;
    }

    char fileName[16];

    snprintf(
        fileName,
        sizeof(fileName),
        "img%u",
        static_cast<unsigned>(picNumber)
    );

    if (!storage.createPicture(fileName, imageData, dataSize)) {
        lastError = ImageError::STORAGE_ERROR;
        abortImageTransfer();
        return lastError;
    }

    abortImageTransfer();

    picNumber++;
    lastError = ImageError::NONE;

    return ImageError::NONE;
}

void ImageManager::abortImageTransfer() {
    releaseImageMemory();

    dataSize = 0;
    isReceiving = false;
}

void ImageManager::releaseImageMemory() {
    if (imageData != nullptr) {
        free(imageData);
        imageData = nullptr;
    }
}

ImageError ImageManager::getLastError() const {return lastError;}