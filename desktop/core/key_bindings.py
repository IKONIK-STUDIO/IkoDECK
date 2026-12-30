import json
import os
import re
from pathlib import Path
from config import KEYS

BINDINGS_FILE = Path(os.getenv("APPDATA", Path.home())) / "IkoDECKapp" / "bindings.json"
_CONNECT_RE = re.compile(r"^connect_KEY_PRESS_(\d+)->(.+)$", re.IGNORECASE)

def parse_connect(text: str) -> tuple[int, str] | None:
    match = _CONNECT_RE.match(text.strip())
    if not match:
        return None
    path = match.group(2).strip().strip('"')
    return int(match.group(1)), path

def load_bindings() -> dict[int, str]:
    if not BINDINGS_FILE.is_file():
        return
    try:
        data = json.loads(BINDINGS_FILE.read_text(encoding="utf-8"))
        return {int(k): str(v) for k, v in data.items()}
    except (json.JSONDecodeError, ValueError, TypeError):
        return {}

def save_bindings(bindings: dict[int, str]) -> None:
    BINDINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    BINDINGS_FILE.write_text(json.dumps(bindings, indent=2), encoding="utf-8")