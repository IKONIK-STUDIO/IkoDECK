import time
import serial
from serial.tools import list_ports
from tools.config import HANDSHAKE, BAUD, SCAN_TIMEOUT

def find_deck(timeout=SCAN_TIMEOUT) -> serial.Serial | None:
    ports = sorted(list_ports.comports(), key = lambda p: p.vid is None)
    for port in ports:
        ser = None
        try:
            ser = serial.Serial(port.device, BAUD, timeout=0.2)
            time.sleep(2)
            ser.reset_input_buffer()
            end = time.time() + timeout
            buf = b""
            while time.time() < end:
                buf += ser.read(ser.in_waiting or 1)
                if HANDSHAKE.encode() in buf:
                    ser.write((HANDSHAKE + "\n").encode())
                    ser.flush()
                    return ser
        except (serial.SerialException, OSError):
            pass
        if ser is not None:
            ser.close()
    return None

if __name__ == "__main__":
    ser = find_deck()
    if ser:
        print(f"IkoDECK found on {ser.port}")
        ser.close()
    else:
        print("No IkoDECK found, Please check the cable (It must support data transware) , and the drivers")