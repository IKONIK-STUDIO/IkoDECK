#pragma once

// TFT Display - ILI9488

#define TFT_SCLK 18 // ESP32 GPIO18
#define TFT_MOSI 23 // ESP32 GPIO23
#define TFT_MISO -1 // Not used
#define TFT_CS 17 // ESP32 GPIO17
#define TFT_DC 4 // ESP32 GPIO4
#define TFT_RST 22 // ESP32 GPIO22

// MicroSD Module

#define SD_SCLK 18 // ESP32 GPIO18
#define SD_MOSI 23 // ESP32 GPIO23
#define SD_MISO 19 // ESP32 GPIO19
#define SD_CS 16 // ESP32 GPIO16

// Button Matrix

#define BUTTON_ROW_1 32 // ESP32 GPIO32
#define BUTTON_ROW_2 33 // ESP32 GPIO33

#define BUTTON_COL_1 25 // ESP32 GPIO25
#define BUTTON_COL_2 26 // ESP32 GPIO26
#define BUTTON_COL_3 27 // ESP32 GPIO27

// Rotary Potentiometers

#define POT_1_PIN 34 // ESP32 GPIO34
#define POT_2_PIN 35 // ESP32 GPIO35

#define POT_1_BUTTON_PIN 13 // ESP32 GPIO13
#define POT_2_BUTTON_PIN 14 // ESP32 GPIO14