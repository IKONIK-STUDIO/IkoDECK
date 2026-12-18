#pragma once

class Buttons {
public:
    void initialize();
    void update();

    bool isPressed(int buttonNumber);

private:
    bool buttonStates[6];
    bool lastReadStates[6];

    unsigned long lastChangeTimes[6];
};