from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
line = input_path.read_text(encoding="utf-8").strip()

colors = ["r", "o", "y", "g", "b", "v"]
position = 0
distance = 0

for i in line:
    target_position = colors.index(i)

    while True:
        position = (position + 1) % len(colors)
        distance += 1
        if position == target_position:
            break

print(distance)
