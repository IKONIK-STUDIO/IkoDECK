#pragma once

#include <Arduino.h>

class SerialProtocol {
public:
    void initialize();
    void sendKeyPress(uint8_t key);
    void sendPotentiometerValue(uint8_t potNumber, int value);
    void sendPotentiometerButtonPress(uint8_t potNumber);
    void checkSerial();
private:
    bool isInitialized = false;
};