from collections import defaultdict
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
lines = input_path.read_text(encoding="utf-8").splitlines()
neighbors = defaultdict(set)

for line in lines:
    if not line.strip():
        continue

    light_text, connected_text = line.split("-")
    light = int(light_text)
    for connected_light in map(int, connected_text.split(",")):
        neighbors[light].add(connected_light)
        neighbors[connected_light].add(light)

layer = {light for light, connections in neighbors.items() if len(connections) < 4}
visited = layer.copy()

while True:
    next_layer = set()
    for light in layer:
        next_layer.update(neighbors[light] - visited)

    if not next_layer:
        break

    visited.update(next_layer)
    layer = next_layer

print(next(iter(layer)))
