from datetime import datetime
from pathlib import Path
import json

LOG_DIR = Path(__file__).resolve().parent / "logs"


def terminal_dump(data) -> None:
    print("===========DUMP===========")
    print(json.dumps(data, indent = 2, default=str))
    print("--DUMP END--")
    print("==========================")

def dump_to_file(label: str, data) -> Path:
    LOG_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path = LOG_DIR / f"dump_{stamp}.txt"
    with open(path, "a", encodeing="utf-8") as f:
        f.write(f"--- {label} ---\n{data}\n\n")
    print(f"Saved to {path}")
    return path