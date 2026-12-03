from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
grid = input_path.read_text(encoding="utf-8").splitlines()

height = len(grid)
width = len(grid[0]) if grid else 0
squares = 0

for row in range(height):
    for col in range(width):
        if grid[row][col] != "#":
            continue

        max_side = min(height - 1 - row, width - 1 - col)
        for side in range(1, max_side + 1):
            if (
                grid[row][col + side] == "#"
                and grid[row + side][col] == "#"
                and grid[row + side][col + side] == "#"
            ):
                squares += 1

print(squares)
