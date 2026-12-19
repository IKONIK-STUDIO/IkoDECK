#include <Arduino.h>
#include <SD.h>
#include <SPI.h>
#include <cstdlib>

#include "storage.h"
#include "serial_protocol.h"
#include "config.h"

extern SerialProtocol serialProtocol;

bool Storage::initializeStorage(SPIClass& spi) {
    if (!SD.begin(SD_CS, spi)) {
        serialProtocol.sendErrorMessage(17);

        isInitialized = false;
        return false;
    }

    isInitialized = true;

    return true;
}

bool Storage::createImagesDirectory() {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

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

    if (!SD.mkdir("/images")) {
        serialProtocol.sendErrorMessage(19);
        return false;
    }

    return true;
}

bool Storage::createPicture(const char* fileName, const uint8_t* imageData, size_t dataSize) {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

    if (fileName == nullptr || imageData == nullptr || dataSize == 0) {
        serialProtocol.sendErrorMessage(20);
        return false;
    }

    String path = "/images/";
    path += fileName;
    path += ".rgb565";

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

    size_t bytesWritten = image.write(imageData, dataSize);
    image.close();

    if (bytesWritten != dataSize) {
        SD.remove(path.c_str());
        serialProtocol.sendErrorMessage(23);
        return false;
    }

    return true;
}

bool Storage::clearImagesDirectory() {
    if (!isInitialized) {
        serialProtocol.sendErrorMessage(18);
        return false;
    }

    File root = SD.open("/images");

    if (!root || !root.isDirectory()) {
        serialProtocol.sendErrorMessage(24);
        return false;
    }

    File entry = root.openNextFile();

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

bool Storage::checkSDCardFileStructure() {
    if (!isInitialized) return false;

    File directory = SD.open("/images");

    if (!directory || !directory.isDirectory()) {
        serialProtocol.sendErrorMessage(27);
        return false;
    }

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

bool Storage::readFile(const char* path, uint8_t*& buffer, size_t& fileSize) {
    buffer = nullptr;
    fileSize = 0;

    if (!isInitialized || path == nullptr) return false;

    File file = SD.open(path, FILE_READ);

    if (!file) {
        serialProtocol.sendErrorMessage(28);
        return false;
    }

    fileSize = file.size();

    if (fileSize == 0) {
        file.close();
        serialProtocol.sendErrorMessage(29);
        return false;
    }

    buffer = static_cast<uint8_t*>(malloc(fileSize));

    if (buffer == nullptr) {
        file.close();
        fileSize = 0;

        serialProtocol.sendErrorMessage(30);
        return false;
    }

    size_t bytesRead = file.read(buffer, fileSize);
    file.close();

    if (bytesRead != fileSize) {
        free(buffer);
        buffer = nullptr;
        fileSize = 0;

        serialProtocol.sendErrorMessage(32);
        return false;
    }

    return true;
}