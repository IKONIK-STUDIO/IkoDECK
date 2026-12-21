import serial
import time
from config import SERIAL_PORT, BAUD_RATE, READ_TIMEOUT, COMMAND_TIMEOUT
from serial_connection import initialization, closeSerial, ser

def pro001():
    if initialization():
        ser.write(b"HELLO\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro002():
    if initialization():
        ser.write(b"\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro003():
    if initialization():
        ser.write(b"stream_deck_update\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro004():
    if initialization():
        ser.write(b"STREAM_DECK_UPDAT\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro005():
    if initialization():
        ser.write(b"STREAN_DECK_UPDATE \n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro006():
    if initialization():
        ser.write(b" STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro007():
    if initialization():
        ser.write(b"HELLO\r\n")
        time.sleep(1)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False

def pro008():
    if initialization():
        ser.write(b"HELLO\nHELLO\n")
        time.sleep(1)

        for i in range(2):
            response = ser.readline()

        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True
        
        closeSerial()
    return False