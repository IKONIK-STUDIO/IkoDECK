# IMPORTS
import serial
import time
from config import SERIAL_PORT, BAUD_RATE, READ_TIMEOUT, COMMAND_TIMEOUT

def openSerial():
    global ser

    # OPENING SERIAL PORT
    ser = serial.Serial(
        port = SERIAL_PORT,
        baudrate = BAUD_RATE,
        timeout = READ_TIMEOUT,
        write_timeout = COMMAND_TIMEOUT
    )

def closeSerial():
    ser.close() # CLOSING SERIAL PORT

def initialization():
    openSerial()

    # STREAM DECK INITIALIZATION
    response = ser.readline()
    if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_INITIAL":
        ser.write(b"STREAM_DECK_INITIAL\n")

        time.sleep(2)
        return True
    return False