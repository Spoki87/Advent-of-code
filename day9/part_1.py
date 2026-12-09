from collections import deque
from pathlib import Path

CONNECTIONS = {
    "|": "UD",
    "-": "LR",
    "F": "DR",
    "7": "DL",
    "L": "UR",
    "J": "UL",
    "#": "",
}

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = ((-1, 0, "U", "D"), (1, 0, "D", "U"), (0, -1, "L", "R"), (0, 1, "R", "L"))

def repair_board(board):
    options = {}
    pending = deque()
    for row, line in enumerate(board):
        for col, tile in enumerate(line):
            position = (row, col)
            if tile == ".":
                options[position] = set(PRINT_TIMES)
                pending.append(position)
            else:
                options[position] = {tile}

    while pending:
        row, col = pending.popleft()
        position = (row, col)
        possible_shapes = options[position]
        for dr, dc, direction, opposite in DIRECTIONS:
            neighbor_shapes = options.get((row + dr, col + dc), {"#"})
            neighbor_connections = {opposite in CONNECTIONS[shape] for shape in neighbor_shapes}
            possible_shapes = {
                shape for shape in possible_shapes
                if (direction in CONNECTIONS[shape]) in neighbor_connections
            }

        if possible_shapes == options[position]:
            continue
        if not possible_shapes:
            raise ValueError(f"No trace fits at row {row + 1}, column {col + 1}.")

        options[position] = possible_shapes
        for dr, dc, _, _ in DIRECTIONS:
            neighbor = (row + dr, col + dc)
            if len(options.get(neighbor, ())) > 1:
                pending.append(neighbor)

    return options

def print_time(options):
    total = 0
    for (row, col), shapes in options.items():
        if len(shapes) == 1:
            (shape,) = shapes
            total += PRINT_TIMES.get(shape, 0) * (1 + row + 1000 * col)
    return total

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    board = input_path.read_text(encoding="utf-8").splitlines()
    print(print_time(repair_board(board)))
