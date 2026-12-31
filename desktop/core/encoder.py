import re

_VALUE_RE = re.compile(r"^POT_([12])_VALUE_(-?\d+)$")
_PRESS_RE = re.compile(r"^POT_([12])_BUTTON_PRESS$")


def parse_encoder(line: str):
    """Returns ('value', n, position), ('press', n, None), or None if the line is not an encoder message."""
    line = line.strip()
    match = _VALUE_RE.match(line)
    if match:
        return "value", int(match.group(1)), int(match.group(2))
    match = _PRESS_RE.match(line)
    if match:
        return "press", int(match.group(1)), None
    return None