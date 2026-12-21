import time
import serial_connection

from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parents[1] / "test_data"

def img001():
    if serial_connection.initialization():
        serial_connection.ser.write(b"PICTURE_START\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        if (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message received in an invalid state":
            serial_connection.closeSerial()
            return True
        
        serial_connection.closeSerial()
    return False

def img002():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        serial_connection.ser.readline()
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()

            return False
        
        serial_connection.closeSerial()
        return True
    
    return False

def img003():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\nPICTURE_START\n")
        time.sleep(1)

        serial_connection.ser.readline()
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()

            return False

        serial_connection.closeSerial()
        return True

    return False

def img004():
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

        serial_connection.ser.write(b"PICTURE_START\n")
        time.sleep(1)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "ERROR: Message received in an invalid state"
    
    serial_connection.closeSerial()
    return False

def img005():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(8)

        serial_connection.ser.readline()
        if serial_connection.ser.in_waiting > 0:
            serial_connection.closeSerial()

            return False

        serial_connection.closeSerial()
        return True

    return False

def img006():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        image_path = TEST_DATA_DIR / "image_white.rgb565"
        image_data = image_path.read_bytes()
        serial_connection.ser.write(image_data)

        serial_connection.ser.write(b"PICTURE_END\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"

    return False

def img007():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        image_path = TEST_DATA_DIR / "image_zero.rgb565"
        image_data = image_path.read_bytes()
        serial_connection.ser.write(image_data)

        serial_connection.ser.write(b"PICTURE_END\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"

    return False

def img008():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        image_path = TEST_DATA_DIR / "image_random.rgb565"
        image_data = image_path.read_bytes()
        serial_connection.ser.write(image_data)

        serial_connection.ser.write(b"PICTURE_END\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"

    return False

def img009():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        image_path = TEST_DATA_DIR / "image_pattern.rgb565"
        image_data = image_path.read_bytes()
        serial_connection.ser.write(image_data)

        serial_connection.ser.write(b"PICTURE_END\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"

    return False

def img010():
    if serial_connection.initialization():
        serial_connection.ser.write(b"STREAM_DECK_UPDATE\nPICTURE_START\n")
        time.sleep(1)

        image_path = TEST_DATA_DIR / "image_alternating.rgb565"
        image_data = image_path.read_bytes()
        serial_connection.ser.write(image_data)

        serial_connection.ser.write(b"PICTURE_END\n")
        time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"

    return False