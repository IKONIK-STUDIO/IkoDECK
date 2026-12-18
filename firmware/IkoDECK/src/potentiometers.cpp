#include <Arduino.h> // Include the Arduino library for ESP32

#include "potentiometers.h" // Include the header file for potentiometer functions
#include "config.h" // Include the configuration header file for pin definitions

void Potentiometers::initialize() {
    // Initialize potentiometers pin
    pinMode(POT_1_PIN, INPUT);
    pinMode(POT_2_PIN, INPUT);

    // Initialize potentiometers button pin
    pinMode(POT_1_BUTTON_PIN, INPUT_PULLUP);
    pinMode(POT_2_BUTTON_PIN, INPUT_PULLUP);
}

void Potentiometers::update() {
    // Update potentiometer values
    pot1Value = analogRead(POT_1_PIN);
    pot2Value = analogRead(POT_2_PIN);

    // Update potentiometer button values
    pot1ButtonPressed = digitalRead(POT_1_BUTTON_PIN) == LOW;
    pot2ButtonPressed = digitalRead(POT_2_BUTTON_PIN) == LOW;
}

int Potentiometers::getPot1Value() {
    return pot1Value; // Return pot1Value
}

int Potentiometers::getPot2Value() {
    return pot2Value; // Return pot2value
}

bool Potentiometers::isPot1ButtonPressed() {
    return pot1ButtonPressed; // Return pot1ButtonPressed
}

bool Potentiometers::isPot2ButtonPressed() {
    return pot2ButtonPressed; // Return pot2ButtonPressed
}