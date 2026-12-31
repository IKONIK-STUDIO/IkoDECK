#pragma once

// SERIAL
#define SERIAL_BAUD_RATE 115200
#define SERIAL_IMAGE_TIMEOUT_MS 5000

// TFT Display - ILI9488
#define TFT_SCLK 18 // GPIO18
#define TFT_MOSI 23 // GPIO23
#define TFT_MISO 19 // GPIO19
#define TFT_CS 17 // GPIO17
#define TFT_DC 4 // GPIO4
#define TFT_RST 22 // GPIO22

// MicroSD Module
#define SD_SCLK 18 // GPIO18
#define SD_MOSI 23 // GPIO23
#define SD_MISO 19 // GPIO19
#define SD_CS 16 // GPIO16

// Button Matrix
#define BUTTON_ROW_1 32 // GPIO32
#define BUTTON_ROW_2 33 // GPIO33

#define BUTTON_COL_1 25 // GPIO25
#define BUTTON_COL_2 26 // GPIO26
#define BUTTON_COL_3 27 // GPIO27

// Rotary Encoders
#define ENCODER_1_A_PIN 34 // GPIO34
#define ENCODER_1_B_PIN 35 // GPIO35
#define ENCODER_1_BUTTON_PIN 13 // GPIO13

#define ENCODER_2_A_PIN 36 // GPIO36
#define ENCODER_2_B_PIN 39 // GPIO39
#define ENCODER_2_BUTTON_PIN 21 // GPIO21

#define ENCODER_BUTTON_DEBOUNCE_MS 25