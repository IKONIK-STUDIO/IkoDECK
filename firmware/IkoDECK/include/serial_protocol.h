#pragma once

#include <Arduino.h>

class ImageManager;
class Display;

class SerialProtocol {
public:
    void initialize();
    void checkSerial(ImageManager& imageManager, Display& display);
    bool isUpdateActive() const;
    bool isInitialized() const;

    void sendKeyPress(uint8_t key);
    void sendPotentiometerValue(uint8_t potNumber, int value);
    void sendPotentiometerButtonPress(uint8_t potNumber);
    void sendErrorMessage(uint8_t errorCode);

private:
    enum class ReceiveState : uint8_t {
        WAITING_FOR_MESSAGE,
        RECEIVING_IMAGE,
        WAITING_FOR_IMAGE_END
    };

    ReceiveState receiveState = ReceiveState::WAITING_FOR_MESSAGE;

    bool initialized = false;
    bool updateActive = false;
    
    uint8_t receivedImageCount = 0;

    char messageBuffer[64];
    size_t messageLength = 0;

    size_t receivedImageBytes = 0;

    unsigned long lastActivityTime = 0;

    void processMessage(const char* message, ImageManager& imageManager, Display& display);

    void processImageData(ImageManager& imageManager);

    void handleTransferTimeout(ImageManager& imageManager);

    void resetReceiveState();
};
