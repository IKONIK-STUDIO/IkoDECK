// Include Arduino Library
#include <Arduino.h>

// Include the libraries
#include <SD.h>

// Include the header file
#include "storage.h"
#include "config.h"

void Storage::initializeStorage(SPIClass& spi) {
    // Initialize the SD card with the provided SPI instance and chip select pin
    if (!SD.begin(SD_CS, spi)) Serial.println("ERROR: MicroSD initialization failed!");
}

void Storage::createImagesDirectory() {
    SD.mkdir("/images"); // Create the "images" directory on the SD card
}

void Storage::createPicture(const char* fileName, const uint8_t* imageData, size_t dataSize) {
    // Construct the full path for the image file
    String path = "/images/";
    path += fileName;
    path += ".png";

    File image = SD.open(path.c_str(), FILE_WRITE); // Open the image file for writing

    // Check if the file was opened successfully
    if (!image) {
        Serial.println("ERROR: Failed to create PNG!");
        return;
    }

    image.write(imageData, dataSize); // Write the image data to the file
    image.close(); // Close the file after writing
}

void Storage::clearImagesDirectory() {
    File root = SD.open("/images"); // Open the "images" directory on the SD card

    // Check if the directory was opened successfully and if it is a directory
    if (!root || !root.isDirectory()) {
        Serial.println("ERROR: Failed to open images directory!");
        return;
    }

    File entry = root.openNextFile(); // Open the first file in the "images" directory

    // Loop through all files in the "images" directory and remove them
    while (entry) {
        String filename = "/images/" + String(entry.name()); // Construct the full path for the file

        // Check if the entry is a file (not a directory) and remove it
        if (!entry.isDirectory()) {
            entry.close();
            SD.remove(filename.c_str());
        } else {
            entry.close();
        }

        entry = root.openNextFile(); // Open the next file in the "images" directory
    }

    root.close(); // Close the "images" directory after clearing all files
}

bool Storage::checkSDCardIsEmpty() {
    File root = SD.open("/"); // Open the root directory of the SD card

    // Check if the root directory was opened successfully and if it is a directory
    if (!root || !root.isDirectory()) {
        Serial.println("ERROR: Failed to open root directory!");
        return;
    }

    File entry = root.openNextFile(); // Open the first file in the root directory

    // Check if there is any file in the root directory
    if (entry) {
        // Check if the entry is a directory and if its name is "images"
        if (entry.isDirectory()) return false;
        else Serial.println("ERROR: Wrong file structure! The first entry in the root directory is not the 'images' directory.");
        
        // Close the entry file after checking
        entry.close();
    }

    root.close(); // Close the root directory
}

bool Storage::checkSDCardFileStructure() {
    File root = SD.open("/"); // Open the root directory of the SD card
    File entry = root.openNextFile(); // Open the first file in the root directory

    if (entry.name() == "images") {
        // Loop through the images directory and check if all files are PNG files
        for (int i = 0; i < 6; i++) {
            File image = entry.openNextFile(); // Open the next file in the "images" directory
            String filename = image.name(); // Get the name of the file
            
            // Check if the file name ends with ".png"
            if (!filename.endsWith(".png")) {
                Serial.println("ERROR: Found a non-PNG file in the images directory: " + filename);
                return false;
            }
        }
    } else {
        Serial.println("ERROR: The first entry in the root directory is not the 'images' directory.");
        return false;
    }

    entry.close(); // Close the entry file
    root.close(); // Close the root directory

    return true; // Return true if all checks passed
}

bool Storage::readFile(const char* path, uint8_t*& buffer, size_t& fileSize) {
    File file = SD.open(path, FILE_READ); // Open the file for reading

    // Check if the file was opened successfully
    if (!file) {
        Serial.println("ERROR: Failed to open file!");
        return false;
    }

    fileSize = file.size(); // Get the size of the file

    buffer = new uint8_t[fileSize]; // Allocate memory for the buffer to hold the file data

    // Check if memory allocation was successful
    if (!buffer) {
        Serial.println("ERROR: Memory allocation failed!");
        file.close();
        return false;
    }

    size_t bytesRead = file.read(buffer, fileSize); // Read the file data into the buffer

    file.close(); // Close the file after reading

    // Check if the entire file was read successfully
    if (bytesRead != fileSize) {
        Serial.println("ERROR: Failed to read entire file!");
        delete[] buffer;
        buffer = nullptr;
        return false;
    }

    return true; // Return true if the file was read successfully
}