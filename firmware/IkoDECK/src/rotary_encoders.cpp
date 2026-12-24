#include <Arduino.h>

#include "rotary_encoders.h"
#include "config.h"

#define ENCODER_BUTTON_DEBOUNCE_MS 25

void RotaryEncoders::initialize() {
    pinMode(ENCODER_1_A_PIN, INPUT);
    pinMode(ENCODER_1_B_PIN, INPUT);

    pinMode(ENCODER_2_A_PIN, INPUT);
    pinMode(ENCODER_2_B_PIN, INPUT);

    pinMode(ENCODER_1_BUTTON_PIN, INPUT_PULLUP);
    pinMode(ENCODER_2_BUTTON_PIN, INPUT_PULLUP);

    encoder1LastState = (digitalRead(ENCODER_1_A_PIN) << 1) | digitalRead(ENCODER_1_B_PIN);
    encoder2LastState = (digitalRead(ENCODER_2_A_PIN) << 1) | digitalRead(ENCODER_2_B_PIN);

    encoder1ButtonLastReading = digitalRead(ENCODER_1_BUTTON_PIN) == LOW;
    encoder2ButtonLastReading = digitalRead(ENCODER_2_BUTTON_PIN) == LOW;
    encoder1ButtonPressed = encoder1ButtonLastReading;
    encoder2ButtonPressed = encoder2ButtonLastReading;
    encoder1ButtonLastChangeTime = millis();
    encoder2ButtonLastChangeTime = millis();
}

void RotaryEncoders::update() {
    updateEncoder(
        ENCODER_1_A_PIN,
        ENCODER_1_B_PIN,
        encoder1LastState,
        encoder1Transition,
        encoder1Position
    );

    updateEncoder(
        ENCODER_2_A_PIN,
        ENCODER_2_B_PIN,
        encoder2LastState,
        encoder2Transition,
        encoder2Position
    );

    // Accept button states only after the input remains stable
    bool encoder1ButtonReading = digitalRead(ENCODER_1_BUTTON_PIN) == LOW;
    bool encoder2ButtonReading = digitalRead(ENCODER_2_BUTTON_PIN) == LOW;

    if (encoder1ButtonReading != encoder1ButtonLastReading) {
        encoder1ButtonLastReading = encoder1ButtonReading;
        encoder1ButtonLastChangeTime = millis();
    }

    if (encoder2ButtonReading != encoder2ButtonLastReading) {
        encoder2ButtonLastReading = encoder2ButtonReading;
        encoder2ButtonLastChangeTime = millis();
    }

    if (millis() - encoder1ButtonLastChangeTime >= ENCODER_BUTTON_DEBOUNCE_MS) {
        encoder1ButtonPressed = encoder1ButtonLastReading;
    }

    if (millis() - encoder2ButtonLastChangeTime >= ENCODER_BUTTON_DEBOUNCE_MS) {
        encoder2ButtonPressed = encoder2ButtonLastReading;
    }
}

void RotaryEncoders::updateEncoder(uint8_t pinA, uint8_t pinB, uint8_t &lastState, int8_t &transition, int &position) {
    static const int8_t transitionTable[16] = {
        0, -1, 1, 0,
        1, 0, 0, -1,
        -1, 0, 0, 1,
        0, 1, -1, 0
    };

    uint8_t currentState = (digitalRead(pinA) << 1) | digitalRead(pinB);

    uint8_t index = (lastState << 2) | currentState;

    transition += transitionTable[index];

    if (transition >= 4) {
        position++;
        transition = 0;
    }
    else if (transition <= -4) {
        position--;
        transition = 0;
    }

    lastState = currentState;
}

int RotaryEncoders::getEncoder1Position() {return encoder1Position;}

int RotaryEncoders::getEncoder2Position() {return encoder2Position;}

bool RotaryEncoders::isEncoder1Pressed() {return encoder1ButtonPressed;}

bool RotaryEncoders::isEncoder2Pressed() {return encoder2ButtonPressed;}
