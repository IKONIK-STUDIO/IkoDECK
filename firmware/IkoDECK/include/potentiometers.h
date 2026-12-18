#pragma once

class Potentiometers {
public:
    void initialize();
    void update();

    int getPot1Value();
    int getPot2Value();

    bool isPot1ButtonPressed();
    bool isPot2ButtonPressed();

private:
    int pot1Value;
    int pot2Value;

    bool pot1ButtonPressed;
    bool pot2ButtonPressed;
};