import json
import uuid
from pathlib import Path

from PIL import Image

from config import ALLOWED_EXTENSION, IMAGES_DIR, LAYOUT_DIR, DEVICE_LAYOUT

# Must match the firmware: 131 x 131 px, RGB565 = 34,322 bytes per picture
DEFAULT_KEY_SIZE = (131, 131)


def load_key_size() -> tuple[int, int]:
    """Return (width, height) from the layout file, or the default if it is missing or broken."""
    if not DEVICE_LAYOUT.is_file():
        return DEFAULT_KEY_SIZE
    try:
        with open(DEVICE_LAYOUT, encoding="utf-8") as f:
            data = json.load(f)
        w, h = data["key_size_px"]
        w, h = int(w), int(h)
        if w <= 0 or h <= 0:
            raise ValueError("key size must be positive")
        return w, h
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"Layout file problem ({e}), using default key size")
        return DEFAULT_KEY_SIZE


def upload_picture(source: str | Path) -> Path:
    """Copy an image into IMAGES_DIR, resized to the key size. Returns the new file path."""
    src = Path(source)
    if not src.is_file():
        raise FileNotFoundError(f"File not found at {src}")
    if src.suffix.lower() not in ALLOWED_EXTENSION:
        raise ValueError(f"Unsupported file type: {src.suffix}")

    key_size = load_key_size()
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    with Image.open(src) as img:
        img = img.convert("RGB").resize(key_size, Image.LANCZOS)
        dest = IMAGES_DIR / f"{src.stem}_{uuid.uuid4().hex[:8]}.png"
        img.save(dest, "PNG")

    return dest


def create_default_layout() -> None:
    """Create the layout file if it does not exist yet."""
    LAYOUT_DIR.mkdir(parents=True, exist_ok=True)
    if DEVICE_LAYOUT.exists():
        return
    layout = {
        "version": 1,
        "display": {
            "driver": "ILI9488",
            "resolution_px": [480, 320],
            "grid": [3, 2],
            "key_size_mm": [20, 20],
        },
        "key_size_px": list(DEFAULT_KEY_SIZE),
    }
    with open(DEVICE_LAYOUT, "w", encoding="utf-8") as f:
        json.dump(layout, f, indent=2)