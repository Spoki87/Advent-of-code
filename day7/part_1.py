from fractions import Fraction
from functools import lru_cache
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
instructions = {}

for line in input_path.read_text(encoding="utf-8").splitlines():
    if line.strip():
        name, instruction = line.strip().split(" is ")
        instructions[name] = instruction

@lru_cache(maxsize=None)
def coordinates(name):
    instruction = instructions[name]

    if instruction.startswith("at "):
        x, y = instruction.removeprefix("at ").split(",")
        return Fraction(x), Fraction(y)

    if instruction.startswith("between "):
        first, second = instruction.removeprefix("between ").split(" and ")
        first_x, first_y = coordinates(first)
        second_x, second_y = coordinates(second)
        return (first_x + second_x) / 2, (first_y + second_y) / 2

    offset, origin = instruction.split(" from ")
    dx, dy = map(int, offset.split(","))
    x, y = coordinates(origin)
    return x + dx, y + dy

x, y = coordinates("SHOVEL")
print(f"{x},{y}")
