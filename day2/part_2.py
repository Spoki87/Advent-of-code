from collections import Counter
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
line = input_path.read_text(encoding="utf-8").strip()

colors = ["r", "o", "y", "g", "b", "v"]
remaining = Counter(line)
position = 0
distance = 0

for _ in line:
    for steps in range(len(colors), 0, -1):
        target_position = (position + steps) % len(colors)
        target_color = colors[target_position]

        if remaining[target_color] > 0:
            remaining[target_color] -= 1
            position = target_position
            distance += steps
            break

print(distance)
