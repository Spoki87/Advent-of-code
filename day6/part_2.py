from collections import defaultdict, deque
from itertools import product
from pathlib import Path

def distances_from(start, neighbors):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for neighbor in neighbors[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances

def orient(position, swap_axes, x_sign, y_sign):
    x, y = position
    if swap_axes:
        x, y = y, x
    return x * x_sign, y * y_sign

def locate_light(neighbors, anchors, target):
    corners = [light for light, connections in neighbors.items() if len(connections) == 2]
    origin, *other_corners = corners
    from_origin = distances_from(origin, neighbors)
    x_corner = min(other_corners, key=from_origin.get)
    edge_length = from_origin[x_corner]
    from_x_corner = distances_from(x_corner, neighbors)

    positions = {}
    for light in (*anchors, target):
        x = (from_origin[light] - from_x_corner[light] + edge_length) // 2
        positions[light] = (x, from_origin[light] - x)

    for orientation in product((False, True), (1, -1), (1, -1)):
        translations = set()
        for light, (anchor_x, anchor_y) in anchors.items():
            x, y = orient(positions[light], *orientation)
            translations.add((anchor_x - x, anchor_y - y))

        if len(translations) == 1:
            (offset_x, offset_y), = translations
            x, y = orient(positions[target], *orientation)
            return x + offset_x, y + offset_y
    raise ValueError("No orientation matches the anchor coordinates.")


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    neighbors = defaultdict(set)

    for line in input_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue

        light_text, connected_text = line.split("-")
        light = int(light_text)
        for connected_light in map(int, connected_text.split(",")):
            neighbors[light].add(connected_light)
            neighbors[connected_light].add(light)

    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    x, y = locate_light(neighbors, anchors, 2026)
    print(f"{x},{y}")
