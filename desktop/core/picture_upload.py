import json
import os
import uuid
from pathlib import Path
from PIL import Image

ALLOWED_EXTENSION = {".png"}
key_size = (131, 131) #160 x 160 px

APP_DATA = Path(os.getenv("APPDATA", Path.home())) / "IkoDECKapp"
IMAGES_DIR = APP_DATA / "images"
LAYOUT_DIR = APP_DATA / "layout"
DEVICE_LAYOUT = LAYOUT_DIR / "ili9488.json"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

def load_key_size() -> tuple[int, int]:
    if not DEVICE_LAYOUT.is_file():
        return key_size

    try:
        with open(DEVICE_LAYOUT, encoding="utf-8") as f:
            data = json.load(f)
        w, h = data["key_size_px"]
        return int[w], int[h]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"Layout file problem ({e}), using default key size")
        return key_size

def upload_picture(source: str | Path) -> Path:
    scr = Path(source)
    if not scr.is_file():
        raise FileNotFoundError(f"File not found at {scr}")
    if scr.suffix.lower() not in ALLOWED_EXTENSION:
        raise ValueError(f"Unsupported file type: {scr.suffix}")

    key_size = load_key_size()

    with Image.open(scr) as img:
        img = img.convert("RGB").resize(key_size, Image.LANCZOS)
        dest = IMAGES_DIR / f"{scr.stem}_{uuid.uuid4().hex[:8]}.png"
        img.save(dest, "PNG")

    return dest

def create_default_layout() -> None:
    LAYOUT_DIR.mkdir(parents=True, exist_ok=True)
    if DEVICE_LAYOUT.exists():
        return

    layout = {
        "version": 1,
        "display": {
            "driver": "ILI9488",
            "resolution": [480, 320],
            "grid": [3, 2],
            "key_size_mm": [20, 20],
        },
        "key_size_px": list(key_size),
    }
    with open(DEVICE_LAYOUT, "w", encoding="utf-8") as f:
        json.dump(layout, f, indent=2)