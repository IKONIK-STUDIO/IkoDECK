import serial
import time
from config import SERIAL_PORT, BAUD_RATE, READ_TIMEOUT, COMMAND_TIMEOUT

def openSerial():
    global ser
    ser = serial.Serial(
        port = SERIAL_PORT,
        baudrate = BAUD_RATE,
        timeout = READ_TIMEOUT,
        write_timeout = COMMAND_TIMEOUT
    )

def closeSerial():
    ser.close()

def con001():
    openSerial()
    response = ser.readline()

    closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con002():
    openSerial()

    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"STREAM_DECK_INITIAL\n")

        time.sleep(2)
        if ser.in_waiting > 0:
            closeSerial()
            return False
        
        closeSerial()
        return True

    closeSerial()
    return False

def con003():
    openSerial()

    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"HELLO\n")
    
        time.sleep(2)
        if ser.in_waiting > 0:
            closeSerial()
    
            return True

    closeSerial()
    return False

def con004():
    openSerial()
    ser.write(b"HELLO\n")

    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"STREAM_DECK_INITIAL\n")
    
        time.sleep(2)
        if ser.in_waiting > 0:
            closeSerial()
    
            return False

        closeSerial()
        return True

    closeSerial()
    return False

def con005():
    openSerial()

    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"STREAM_DECK_INITIAL\nSTREAM_DECK_INITIAL\n")
        time.sleep(3)

        response = ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            closeSerial()
            return True

    closeSerial()
    return False

def con006():
    openSerial()
    time.sleep(3)
    response = ser.readline()

    closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con007():
    openSerial()
    time.sleep(3)

    for i in range(2):
        response = ser.readline()
    
    closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con008():
    openSerial()

    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"STREAM_DECK_INITIAL\r\n")

        time.sleep(2)
        if ser.in_waiting > 0:
            closeSerial()
            return False
        
        closeSerial()
        return True

    closeSerial()
    return False