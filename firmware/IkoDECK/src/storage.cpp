// Include the Arduino Library
#include <Arduino.h>

// Include libraries
#include <SD.h>
#include <SPI.h>
#include <sd_diskio.h>
#include <cstdlib>

// Include the project header files
#include "storage.h"
#include "serial_protocol.h"
#include "config.h"

// Use the serial protocol instance to report storage errors
extern SerialProtocol serialProtocol;

// Initialize the SD card using the shared SPI bus
// Keep the SD card inactive while the display starts using the shared bus
void Storage::prepareChipSelect() {
    pinMode(SD_CS, OUTPUT);
    digitalWrite(SD_CS, HIGH);
}

bool Storage::initializeStorage(SPIClass& spi) {
    // Ensure the SPI bus is ready before checking the card
    if (!spi.begin()) {
        return false;
    }

    // Check card communication separately from filesystem mounting
    uint8_t diagnosticDrive = sdcard_init(SD_CS, &spi, 4000000);
    if (diagnosticDrive == 0xFF) {
        return false;
    }

    // Check that the card's FAT filesystem can be mounted
    bool diagnosticMount = sdcard_mount(diagnosticDrive, "/sd_diag", 1, false);
    if (diagnosticMount) {
        sdcard_unmount(diagnosticDrive);
    }
    // Release the temporary diagnostic mount before normal SD initialization
    sdcard_uninit(diagnosticDrive);

    if (!diagnosticMount) {
        return false;
    }

    // Initialize the SD library for the rest of the storage operations
    if (!SD.begin(SD_CS, spi)) {
        serialProtocol.sendErrorMessage(17);

        isInitialized = false;
        return false;
    }

    isInitialized = true;

    return true;
}

// Create the images directory if it does not already exist
bool Storage::createImagesDirectory() {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

    // Reuse the directory when it already exists
    if (SD.exists("/images")) {
        File directory = SD.open("/images");

        if (directory && directory.isDirectory()) {
            directory.close();
            return true;
        }

        if (directory) {
            directory.close();
        }

        return false;
    }

    // Create the directory when it is missing
    if (!SD.mkdir("/images")) {
        serialProtocol.sendErrorMessage(19);
        return false;
    }

    return true;
}

// Save an image as an RGB565 file in the images directory
bool Storage::createPicture(const char* fileName, const uint8_t* imageData, size_t dataSize) {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

    // Validate the image data before writing
    if (fileName == nullptr || imageData == nullptr || dataSize == 0) {
        serialProtocol.sendErrorMessage(20);
        return false;
    }

    // Build the target path and file name
    String path = "/images/";
    path += fileName;
    path += ".rgb565";

    // Replace an existing image file
    if (SD.exists(path.c_str())) {
        if (!SD.remove(path.c_str())) {
            serialProtocol.sendErrorMessage(21);
            return false;
        }
    }

    File image = SD.open(path.c_str(), FILE_WRITE);

    if (!image) {
        serialProtocol.sendErrorMessage(22);
        return false;
    }

    // Write the image data to the SD card
    size_t bytesWritten = image.write(imageData, dataSize);
    image.close();

    // Remove the incomplete file if the write did not finish
    if (bytesWritten != dataSize) {
        SD.remove(path.c_str());
        serialProtocol.sendErrorMessage(23);
        return false;
    }

    return true;
}

// Remove all files from the images directory
bool Storage::clearImagesDirectory() {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

    // Open the images directory for iteration
    File root = SD.open("/images");

    if (!root || !root.isDirectory()) {
        serialProtocol.sendErrorMessage(24);
        return false;
    }

    File entry = root.openNextFile();

    // Remove each file and reject nested directories
    while (entry) {
        String path = "/images/";
        path += entry.name();

        bool isDirectory = entry.isDirectory();
        entry.close();

        if (isDirectory) {
            root.close();
            serialProtocol.sendErrorMessage(25);
            return false;
        }

        if (!SD.remove(path.c_str())) {
            root.close();
            serialProtocol.sendErrorMessage(26);
            return false;
        }

        entry = root.openNextFile();
    }

    root.close();

    return true;
}

// Check whether the SD card root directory is empty
bool Storage::checkSDCardIsEmpty() {
    if (!isInitialized) return false;

    File root = SD.open("/");

    if (!root || !root.isDirectory()) return false;

    File entry = root.openNextFile();
    bool isEmpty = !entry;

    if (entry) entry.close();

    root.close();

    return isEmpty;
}

// Check the files stored in the images directory
bool Storage::checkSDCardFileStructure() {
    if (!isInitialized) return false;

    File directory = SD.open("/images");

    if (!directory || !directory.isDirectory()) {
        serialProtocol.sendErrorMessage(6);
        return false;
    }

    // Count RGB565 files and reject other entries
    int imageCount = 0;
    File entry = directory.openNextFile();

    while (entry) {
        if (entry.isDirectory()) {
            entry.close();
            directory.close();
            return false;
        }

        String filename = entry.name();

        if (!filename.endsWith(".rgb565")) {
            entry.close();
            directory.close();
            return false;
        }

        imageCount++;

        entry.close();
        entry = directory.openNextFile();
    }

    directory.close();

    return imageCount == 6;
}

// Read a file from the SD card into a newly allocated buffer
bool Storage::readFile(const char* path, uint8_t*& buffer, size_t& fileSize) {
    // Initialize the output values before opening the file
    buffer = nullptr;
    fileSize = 0;

    if (!isInitialized || path == nullptr) return false;

    File file = SD.open(path, FILE_READ);

    if (!file) {
        serialProtocol.sendErrorMessage(7);
        return false;
    }

    fileSize = file.size();

    if (fileSize == 0) {
        file.close();
        serialProtocol.sendErrorMessage(8);
        return false;
    }

    // Allocate enough memory for the complete file
    buffer = static_cast<uint8_t*>(malloc(fileSize));

    if (buffer == nullptr) {
        file.close();
        fileSize = 0;

        serialProtocol.sendErrorMessage(9);
        return false;
    }

    // Read the file and release the file handle
    size_t bytesRead = file.read(buffer, fileSize);
    file.close();

    if (bytesRead != fileSize) {
        free(buffer);
        buffer = nullptr;
        fileSize = 0;

        serialProtocol.sendErrorMessage(10);
        return false;
    }

    // Return the buffer and file size to the caller
    return true;
}
