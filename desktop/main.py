from core.terminal_dump import terminal_dump
from core.picture_upload import upload_picture
from core.serial_io import update_picture
from core.auto_find_deck import find_deck
from pathlib import Path
import json
import serial

ser = serial.Serial("COM3", 115200, timeout=2)

images = [
    upload_picture(r"C:\Users\Maci\Pictures\key1.png"),
    upload_picture(r"C:\Users\Maci\Pictures\key2.png"),
    upload_picture(r"C:\Users\Maci\Pictures\key3.png"),
    upload_picture(r"C:\Users\Maci\Pictures\key4.png"),
    upload_picture(r"C:\Users\Maci\Pictures\key5.png"),
    upload_picture(r"C:\Users\Maci\Pictures\key6.png"),
]

update_picture(ser, images)
print("All pictures sent")


port = find_deck()
if port:
    pass

terminal_dump()

terminal_dump({"ports": port, "status": "test"})
ser.close()