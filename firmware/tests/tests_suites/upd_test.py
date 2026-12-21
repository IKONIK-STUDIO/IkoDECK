import time
import serial_connection

from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parents[1] / "test_data"

def upd001():
    # SENDING STREAM DECK UPDATE AFTER INITIALIZATION
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_UPDATE":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def upd002():
    # SENDING 2 STREAM DECK UPDATE MESSAGES AFTER INITIALIZATION
    if serial_connection.initialization():
        for i in range(2):
            serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(2)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message received in an invalid state":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def upd003():
    # SENDING STREAM DECK UPDATE, PICTURE START, STREAM DECK UPDATE AFTER INITIALIZATION
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_UPDATE":
            serial_connection.ser.write(b"PICTURE_START\nSTREAM_DECK_UPDATE")

            if serial_connection.ser.in_waiting > 0:
                serial_connection.closeSerial()
        
                return True
        
        serial_connection.closeSerial()
    return False

def upd004():
    # SENDING STREAM DECK UPDATE AFTER INITIALIZION AND A PICTURE
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_UPDATE":
            serial_connection.ser.write(b"PICTURE_START\n")

            image_path = TEST_DATA_DIR / "image_white.rgb565"
            image_data = image_path.read_bytes()
            serial_connection.ser.write(image_data)

            serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")

            time.sleep(3)
            response = serial_connection.ser.readline()

            serial_connection.closeSerial()
            return (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message received in an invalid state"
        
        serial_connection.closeSerial()
    return False

def upd005():
    # WAITING FOR A TIMEOUT AFTER INITIALIZATION AND STREAM DECK UPDATE
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(7)

        serial_connection.ser.readline()
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()
    
            return True
        
        serial_connection.closeSerial()
    return False

def upd006():
    # SENDING ANOTHER STREAM DECK UPDATE AFTER INITIALIZATION AND A SUCCESFULL PICTURE UPDATE
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(1)

        for i in range(6):
            serial_connection.ser.write(b"PICTURE_START\n")
            
            image_path = TEST_DATA_DIR / "image_white.rgb565"
            image_data = image_path.read_bytes()
            serial_connection.ser.write(image_data)

            serial_connection.ser.write(b"PICTURE_END\n")

            time.sleep(3)

        serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "STREAM_DECK_UPDATE"
    
    serial_connection.closeSerial()
    return False