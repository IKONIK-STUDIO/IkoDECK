// Include Arduino Library
#include <Arduino.h>

// Include libraries
#include <cstring>
#include <cstdio>
#include <cstdlib>

// Include the project header files
#include "image_manager.h"
#include "storage.h"

// Store the storage object used for image files
ImageManager::ImageManager(Storage& storage): storage(storage) {}

// Reset image transfer state for a new update
void ImageManager::beginUpdate() {
    abortImageTransfer();

    picNumber = 1;
    lastError = ImageError::NONE;
}

// Prepare memory for the next image transfer
ImageError ImageManager::beginImageTransfer() {
    abortImageTransfer();

    // Check that another image is allowed in this update
    if (picNumber > TOTAL_IMAGES) {
        lastError = ImageError::INVALID_IMAGE_NUMBER;
        return lastError;
    }

    // Allocate a buffer for the complete image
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

// Validate and append a chunk of incoming image data
ImageError ImageManager::receiveImageData(const uint8_t* data, size_t length) {
    if (!isReceiving || imageData == nullptr || data == nullptr) {
        lastError = ImageError::INVALID_IMAGE_DATA;
        return lastError;
    }

    // Make sure the new chunk fits in the image buffer
    if (length > IMAGE_DATA_SIZE - dataSize) {
        lastError = ImageError::IMAGE_SIZE_EXCEEDED;
        abortImageTransfer();
        return lastError;
    }

    // Copy the chunk after the data already received
    memcpy(imageData + dataSize, data, length);
    dataSize += length;

    return ImageError::NONE;
}

// Check and save the completed image
ImageError ImageManager::finishImageTransfer() {
    if (!isReceiving || imageData == nullptr) {
        lastError = ImageError::INVALID_IMAGE_DATA;
        return lastError;
    }

    // Reject an image that does not contain the expected number of bytes
    if (dataSize != IMAGE_DATA_SIZE) {
        lastError = ImageError::IMAGE_SIZE_INCOMPLETE;
        abortImageTransfer();
        return lastError;
    }

    // Generate the file name for the current image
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

// Discard the current transfer and release its buffer
void ImageManager::abortImageTransfer() {
    releaseImageMemory();

    dataSize = 0;
    isReceiving = false;
}

void ImageManager::displayAllImages(Display& display) {
    // Declare the variables
    char fileName[32];
    uint8_t* buffer = nullptr;
    uint16_t* pixelData = nullptr;
    size_t fileSize = 0;

    display.clearScreen(1); // Fill the screen with black

    // Do it 6 times for the 6 pictures
    for (int j = 0; j < 6; j++) {
        // Set the filename
        snprintf(
            fileName,
            sizeof(fileName),
            "/images/img%u.rgb565",
            static_cast<unsigned>(j + 1)
        );

        // Read the file to buffer
        if (!storage.readFile(fileName, buffer, fileSize)) return;

        // Free the buffer if image is corrupted
        if (fileSize != IMAGE_DATA_SIZE) {
            free(buffer);
            return;
        }

        pixelData = static_cast<uint16_t*>(malloc(IMAGE_DATA_SIZE)); // Memory allocation

        // Free the memory if it didn't allocate
        if (pixelData == nullptr) {
            free(buffer);
            return;
        }

        // Copy the file from buffer to pixelData
        for (size_t i = 0; i < IMAGE_DATA_SIZE / 2; i++) {
            uint16_t pixel = (static_cast<uint16_t>(buffer[i * 2]) << 8) | buffer[i * 2 + 1];

            pixelData[i] = pixel;
        }

        display.drawPicture(j + 1, pixelData); // Draw the picture on screen
        
        // Free the memory
        free(pixelData);
        pixelData = nullptr;

        free(buffer);
        buffer = nullptr;
    }
}

// Free the image buffer when it has been allocated
void ImageManager::releaseImageMemory() {
    if (imageData != nullptr) {
        free(imageData);
        imageData = nullptr;
    }
}

// Return the most recent image transfer error
ImageError ImageManager::getLastError() const {return lastError;}