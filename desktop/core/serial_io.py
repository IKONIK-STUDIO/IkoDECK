from config import MAX_RETRIES, KEYS, UPDATE_TOKEN, PICTURE_START, PICTURE_END, PICTURE_LOSS, PICTURE_LOSSLESS, UPDATE_COMPLETE, EXPECTED_BYTES
from core.picture_upload import load_key_size
from pathlib import Path
from PIL import Image
import serial
import time

def _write_line(ser: serial.Serial, text: str) -> None:
    ser.write(text.encode("ascii") + b"\n")
    ser.flush()


def _read_line(ser: serial.Serial) -> str:
    return ser.readline().decode("ascii", errors="replace").strip()


def image_to_rgb565(path: Path, size: tuple[int, int]) -> bytes:
    """RGB565, high byte first, as the protocol requires."""
    with Image.open(path) as img:
        data = img.convert("RGB").resize(size, Image.LANCZOS).tobytes()

    out = bytearray(len(data) // 3 * 2)
    for i in range(0, len(data), 3):
        r, g, b = data[i], data[i + 1], data[i + 2]
        value = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
        j = i // 3 * 2
        out[j] = value >> 8
        out[j + 1] = value & 0xFF
    return bytes(out)


def send_picture(ser: serial.Serial, payload: bytes) -> None:
    _write_line(ser, PICTURE_START)
    ser.write(payload)
    _write_line(ser, PICTURE_END)


def update_picture(ser: serial.Serial, image_path: list[Path], log=print) -> None:
    if len(image_path) != KEYS:
        raise ValueError(f"Expected {KEYS} pictures, got {len(image_path)}")

    log(f"PC: {UPDATE_TOKEN}")
    _write_line(ser, UPDATE_TOKEN)
    reply = _read_line(ser)
    log(f"DECK: {reply or '(no reply)'}")
    if reply != UPDATE_TOKEN:
        raise RuntimeError(f"DECK did not confirm the update, got {reply!r}")

    key_size = load_key_size()

    for index, path in enumerate(image_path, start=1):
        payload = image_to_rgb565(path, key_size)
        if len(payload) != EXPECTED_BYTES:
            raise RuntimeError(f"Picture {index} is {len(payload)} bytes, DECK expects {EXPECTED_BYTES}")
        log(f"PC: picture {index} ({len(payload)} bytes)")

        for attempt in range(1, MAX_RETRIES + 1):
            send_picture(ser, payload)
            reply = _read_line(ser)
            log(f"DECK: {reply or '(no reply)'}")

            if reply == PICTURE_LOSSLESS:
                break
            if reply.startswith("ERROR:"):
                raise RuntimeError(f"Picture {index} failed: {reply}")
            if reply == PICTURE_LOSS:
                log(f"Picture {index} lost, resending ({attempt}/{MAX_RETRIES})")
            else:
                log(f"Picture {index}: no valid reply, resending ({attempt}/{MAX_RETRIES})")
        else:
            raise RuntimeError(f"Picture {index} failed after {MAX_RETRIES} attempts")

    reply = _read_line(ser)
    log(f"DECK: {reply or '(no reply)'}")
    if reply != UPDATE_COMPLETE:
        raise RuntimeError(f"Expected {UPDATE_COMPLETE}, got {reply!r}")