import json
import re
from config import APP_DATA, KEYS

BINDINGS_FILE = APP_DATA / "bindings.json"
_CONNECT_RE = re.compile(r"^connect_KEY_PRESS_(\d+)->(.+)$", re.IGNORECASE)

def parse_connect(text: str) -> tuple[int, str] | None:
    match = _CONNECT_RE.match(text.strip())
    if not match:
        return None
    path = match.group(2).strip().strip('"')
    if not path or len(match.group(1)) > 2:
        return None
    key = int(match.group(1))
    return (key, path) if 1 <= key <= KEYS else None

def load_bindings() -> dict[int, str]:
    if not BINDINGS_FILE.is_file():
        return {}
    try:
        data = json.loads(BINDINGS_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return {}
        return {
            key: data[str(key)] for key in range(1, KEYS + 1)
            if isinstance(data.get(str(key)), str) and data[str(key)].strip()
        }
    except (OSError, ValueError, TypeError):
        return {}

def save_bindings(bindings: dict[int, str]) -> None:
    BINDINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    BINDINGS_FILE.write_text(json.dumps(bindings, indent=2), encoding="utf-8")
