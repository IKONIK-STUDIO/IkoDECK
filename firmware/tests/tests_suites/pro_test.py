import time
import serial_connection

def pro001():
    if serial_connection.initialization():
        serial_connection.ser.write(b"HELLO\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro002():
    if serial_connection.initialization():
        serial_connection.ser.write(b"\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro003():
    if serial_connection.initialization():
        serial_connection.ser.write(b"stream_deck_update\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro004():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDAT\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro005():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAN_DECK_UPDATE \n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro006():
    if serial_connection.initialization():
        serial_connection.ser.write(b" STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro007():
    if serial_connection.initialization():
        serial_connection.ser.write(b"HELLO\r\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro008():
    if serial_connection.initialization():
        serial_connection.ser.write(b"HELLO\nHELLO\n")
        time.sleep(1)

        for i in range(2):
            response = serial_connection.ser.readline()

        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False
