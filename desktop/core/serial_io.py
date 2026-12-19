from desktop.core.serial_io import key_size
from pathlib import Path
from PIL import Image
import serial

MAX_RETRIES = 3
KEYS = 6
UPDATE_TOKEN = "STREAM_DECK_UPDATE"
PICTURE_START = "PICTURE_START"
PICTURE_END = "PICTURE_END"
PICTURE_LOSSLESS = "PICTURE_LOSSLESS"
PICTURE_LOSS = "PICTURE_LOSS"

def _write_line(ser: serial.Serial, text: str) -> None:
    ser.write(text.encode("ascii") + b"\n")