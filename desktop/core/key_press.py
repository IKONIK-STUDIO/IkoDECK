from tools.config import KEY_PRESS_PREFIX, KEYS
import serial

def parse_key_press(line: str) -> int | None:
    line = line.strip()
    if not line.startswith(KEY_PRESS_PREFIX):
        return
    try:
        key = int(line[len(KEY_PRESS_PREFIX):])
    except ValueError:
        return None
    return key if 1 <= key <= KEYS else None
 
def read_key_press(ser: serial.Serial) -> int | None:
    raw = ser.readline()
    if not raw:
        return None
    line = raw.decode("ascii", errors="replace")
    return prase_key_press(line)

def listen_keys(ser: serial.Serial, on_press) -> None:
    while True:
        key = read_key_press(ser)
        if key is not None:
            on_press(key)