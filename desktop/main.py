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
    ...

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
print(LOG_DIR.resolve())
def terminal_dump(data):
    print("===========DUMP===========")
    print(json.dumps(data, indent = 2, default=str))
    print("--DUMP END--")
    print("==========================")

terminal_dump({"ports": port, "status": "test"})
ser.close()