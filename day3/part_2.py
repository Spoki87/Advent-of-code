from itertools import combinations
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
grid = input_path.read_text(encoding="utf-8").splitlines()

tree_positions = [
    (row, col)
    for row, line in enumerate(grid)
    for col, cell in enumerate(line)
    if cell == "#"
]
trees = set(tree_positions)
squares = 0

for (row1, col1), (row2, col2) in combinations(tree_positions, 2):
    row_shift = row2 - row1
    col_shift = col2 - col1

    if col_shift <= 0:
        continue

    corner3 = (row1 + col_shift, col1 - row_shift)
    corner4 = (row2 + col_shift, col2 - row_shift)

    if corner3 in trees and corner4 in trees:
        squares += 1

print(squares)
