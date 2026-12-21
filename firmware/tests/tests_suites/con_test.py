# IMPORTS
import time
import serial_connection

def con001():
    # WAITING FOR AN INITIALIZATION MESSAGE
    serial_connection.openSerial()
    response = serial_connection.ser.readline()

    serial_connection.closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con002():
    # WAITING FOR AND INITALIZATION MESSAGE AND SENDING BACK ONE
    serial_connection.openSerial()

    response = serial_connection.ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        serial_connection.ser.write(b"STREAM_DECK_INITIAL\n")

        time.sleep(2)
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()
            return False
        
        serial_connection.closeSerial()
        return True

    serial_connection.closeSerial()
    return False

def con003():
    # WAITING FOR AN INITIALIZATION MESSAGE THEN SENDING BACK A WRONG ONE
    serial_connection.openSerial()

    response = serial_connection.ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        serial_connection.ser.write(b"HELLO\n")
    
        time.sleep(2)
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()
    
            return True

    serial_connection.closeSerial()
    return False

def con004():
    # SENDING A WRONG INITIALIZATION MESSAGE BEFORE THE REAL ONE ARRIVES
    serial_connection.openSerial()
    serial_connection.ser.write(b"HELLO\n")

    response = serial_connection.ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        serial_connection.ser.write(b"STREAM_DECK_INITIAL\n")
    
        time.sleep(2)
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()
    
            return False

        serial_connection.closeSerial()
        return True

    serial_connection.closeSerial()
    return False

def con005():
    # WAITING FOR AN INITIALIZATION MESSAGE THEN SENDING 2 BACK
    serial_connection.openSerial()

    response = serial_connection.ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        serial_connection.ser.write(b"STREAM_DECK_INITIAL\nSTREAM_DECK_INITIAL\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Unknown message":
            serial_connection.closeSerial()
            return True

    serial_connection.closeSerial()
    return False

def con006():
    # WAITING FOR AN INITIALIZATION MESSAGE LATER
    serial_connection.openSerial()
    time.sleep(3)
    response = serial_connection.ser.readline()

    serial_connection.closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con007():
    # WAITING FOR MULTIPLE INITIALIZATION MESSAGES
    serial_connection.openSerial()
    time.sleep(3)

    for i in range(2):
        response = serial_connection.ser.readline()
    
    serial_connection.closeSerial()
    return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL"

def con008():
    # WAITING FOR AN INITIALIZATION MESSAGE AND SENDING ONE BACK THE WINDOWS WAY
    serial_connection.openSerial()

    response = serial_connection.ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        serial_connection.ser.write(b"STREAM_DECK_INITIAL\r\n")

        time.sleep(2)
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()
            return False
        
        serial_connection.closeSerial()
        return True

    serial_connection.closeSerial()
    return False