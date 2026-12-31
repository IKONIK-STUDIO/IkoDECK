// Include the Arduino library
#include <Arduino.h>

// Include the header files
#include "buttons.h"
#include "config.h"

// Define the debounce interval in milliseconds
#define BUTTON_DEBOUNCE_MS 25

// Define the button matrix rows and columns
const int rows[2] = {
    BUTTON_ROW_1,
    BUTTON_ROW_2
};

const int cols[3] = {
    BUTTON_COL_1,
    BUTTON_COL_2,
    BUTTON_COL_3
};

void Buttons::initialize() {
    // Initialize button states
    for (int i = 0; i < 6; i++) {
        buttonStates[i] = false;
        lastReadStates[i] = false;
        lastChangeTimes[i] = 0;
    }

    // Configure rows as outputs
    for (int i = 0; i < 2; i++) {
        digitalWrite(rows[i], HIGH);
        pinMode(rows[i], OUTPUT);
    }

    // Configure columns as inputs with pull-up resistors
    for (int i = 0; i < 3; i++) {
        pinMode(cols[i], INPUT_PULLUP);
    }
}

void Buttons::update() {
    for (int row = 0; row < 2; row++) {
        digitalWrite(rows[row], LOW); // Activate the current row
        delayMicroseconds(5); // Short delay to allow the row to settle

        for (int col = 0; col < 3; col++) {
            int buttonIndex = row * 3 + col; // Calculate button index (0-5)
            bool reading = (digitalRead(cols[col]) == LOW); // Read the column

            // Detect a change in the raw reading
            if (reading != lastReadStates[buttonIndex]) {
                lastChangeTimes[buttonIndex] = millis();
                lastReadStates[buttonIndex] = reading;
            }

            // Accept the state after the debounce interval
            if (millis() - lastChangeTimes[buttonIndex] >= BUTTON_DEBOUNCE_MS) {
                buttonStates[buttonIndex] = lastReadStates[buttonIndex];
            }
        }

        digitalWrite(rows[row], HIGH); // Deactivate the current row
    }
}

// Return the current button state
bool Buttons::isPressed(int buttonNumber) {
    if (buttonNumber < 1 || buttonNumber > 6) return false; // Valid button numbers: 1-6

    return buttonStates[buttonNumber - 1];
}
