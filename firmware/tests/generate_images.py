# IMPORTS
import random
from pathlib import Path

# VARIABLES
rng = random.Random(123456)
output_dir = Path(__file__).parent / "test_data"

# PICTURE FORMULAS
zero = bytes([0x00, 0x00]) * 131 * 131
white = bytes([0xFF, 0xFF]) * 131 * 131
pattern = (bytes([0xF8, 0x00, 0x07, 0xE0, 0x00, 0x1F]) * (131 * 131 // 3) + bytes([0xF8, 0x00]))
alternating = bytes([0xAA, 0x55]) * 131 * 131
random_picture = bytes(rng.randrange(256) for _ in range(34_322))

# CREATING THE IMAGES
images = {
    "image_zero.rgb565": zero,
    "image_white.rgb565": white,
    "image_pattern.rgb565": pattern,
    "image_alternating.rgb565": alternating,
    "image_random.rgb565": random_picture
}

for filename, data in images.items():
    with open(output_dir / filename, "wb") as file:
        file.write(data)