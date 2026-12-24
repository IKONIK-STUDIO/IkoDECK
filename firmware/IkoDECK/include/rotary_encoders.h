#pragma once

#include <Arduino.h>

class RotaryEncoders {
public:
    void initialize();
    void update();

    int getEncoder1Position();
    int getEncoder2Position();

    bool isEncoder1Pressed();
    bool isEncoder2Pressed();

private:
    int encoder1Position;
    int encoder2Position;

    bool encoder1ButtonPressed;
    bool encoder2ButtonPressed;
    bool encoder1ButtonLastReading;
    bool encoder2ButtonLastReading;

    unsigned long encoder1ButtonLastChangeTime;
    unsigned long encoder2ButtonLastChangeTime;

    uint8_t encoder1LastState;
    uint8_t encoder2LastState;
    
    int8_t encoder1Transition;
    int8_t encoder2Transition;

    void updateEncoder(
        uint8_t pinA,
        uint8_t pinB,
        uint8_t &lastState,
        int8_t &transition,
        int &position
    );
};
