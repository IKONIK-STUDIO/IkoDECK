#pragma once

#include <Arduino.h>

class ImageManager {
public:
    void beginImageTransfer();
    void receiveImageData();
    void finishImageTransfer();
private:

};