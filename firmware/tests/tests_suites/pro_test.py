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

def pro009():
    if serial_connection.initialization():
        serial_connection.ser.write(b"HEL")
        serial_connection.ser.write(b"LO\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro010():
    if serial_connection.initialization():
        serial_connection.ser.write(b"HELLO")
        serial_connection.ser.write(b"HELLO\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def pro011():
    if serial_connection.initialization():
        data = bytes([0xFF]) * 62
        serial_connection.ser.write(f"{data}\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True

        serial_connection.closeSerial()
    return False

def pro012():
    if serial_connection.initialization():
        data = bytes([0xFF]) * 63
        serial_connection.ser.write(f"{data}\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True

        serial_connection.closeSerial()
    return False

def pro013():
    if serial_connection.initialization():
        data = bytes([0xFF]) * 64
        serial_connection.ser.write(f"{data}\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message too long":
            serial_connection.closeSerial()
            return True

        serial_connection.closeSerial()
    return False

def pro014():
    if serial_connection.initialization():
        data = bytes([0xFF]) * 100
        serial_connection.ser.write(f"{data}\n")
        time.sleep(2)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message too long":
            serial_connection.closeSerial()
            return True

        serial_connection.closeSerial()
    return False

def pro015():
    if serial_connection.initialization():
        data = bytes([0xFF]) * 1000
        serial_connection.ser.write(f"{data}\n")
        time.sleep(4)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message too long":
            serial_connection.closeSerial()
            return True

        serial_connection.closeSerial()
    return False