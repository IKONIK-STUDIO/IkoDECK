import time
import serial_connection

from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parents[1] / "test_data"

def str001():
    # SENDING 60 PICTURES FOR STRESS TEST
    if serial_connection.initialization():
        for j in range(10):
            serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
            time.sleep(1)

            for i in range(6):
                serial_connection.ser.write(b"PICTURE_START\n")

                image_path = TEST_DATA_DIR / "image_white.rgb565"
                image_data = image_path.read_bytes()
                serial_connection.ser.write(image_data)

                serial_connection.ser.write(b"PICTURE_END\n")

                time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"
    
    serial_connection.closeSerial()
    return False

def str002():
    # SENDING 300 PICTURES FOR STRESS TEST
    if serial_connection.initialization():
        for j in range(50):
            serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
            time.sleep(1)
    
            for i in range(6):
                serial_connection.ser.write(b"PICTURE_START\n")
                
                image_path = TEST_DATA_DIR / "image_white.rgb565"
                image_data = image_path.read_bytes()
                serial_connection.ser.write(image_data)
    
                serial_connection.ser.write(b"PICTURE_END\n")
    
                time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"
    
    serial_connection.closeSerial()
    return False

def str003():
    # SENDING 600 PICTURES FOR STRESS TEST
    if serial_connection.initialization():
        for j in range(100):
            serial_connection.ser.write(b"STREAM_DECK_UPDATE\n")
            time.sleep(1)
    
            for i in range(6):
                serial_connection.ser.write(b"PICTURE_START\n")
                
                image_path = TEST_DATA_DIR / "image_white.rgb565"
                image_data = image_path.read_bytes()
                serial_connection.ser.write(image_data)
    
                serial_connection.ser.write(b"PICTURE_END\n")
    
                time.sleep(3)

        response = serial_connection.ser.readline()
        serial_connection.closeSerial()
        
        return (response.decode("utf-8", errors="replace").strip()) == "PICTURE_LOSSLESS"
    
    serial_connection.closeSerial()
    return False