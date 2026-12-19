from core.auto_find_deck import find_deck
from pathlib import Path
import json

port = find_deck()
if port:
    ...

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
print(LOG_DIR.resolve())
def terminal_dump(data):
    print("===========DUMP===========")
    print(json.dumps(data, indent = 2, default=str))
    print("--DUMP END--")
    print("==========================")

terminal_dump({"ports": port, "status": "test"})