import time
import serial
from serial.tools import list_ports

HANDSHAKE = "STREAM_DECK_INITIAL"
BAUD = 115200

def find_deck(timeout=5):
    ports = sorted(list_ports.comports(), key = lambda p: p.vid is None)
    for port in ports:
        try:
            with serial.Serial(port.device, BAUD, timeout=0.2) as ser:
                time.sleep(2)
                ser.reset_input_buffer()
                end = time.time() + timeout
                buf = b""
                while time.time() < end:
                    buf += ser.read(ser.in_waiting or 1)
                    if HANDSHAKE.encode() in buf:
                        ser.write((HANDSHAKE + "\n").encode())
                        return port.device
        except (serial.SerialException, OSError):
            continue
    return None

if __name__ == "__main__":
    port = find_deck()
    if port:
        print(f"Possible IkoDECK found on {port}")
    else:
        print("No IkoDECK found, Please check the cable (It must support data transware) , and the drivers")



         