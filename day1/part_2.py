from collections import Counter
from pathlib import Path
from math import prod

input_path = Path(__file__).with_name("input.txt")
lines = input_path.read_text(encoding="utf-8").splitlines()
counts = Counter(map(int, lines))
bottom_three = sorted(counts.items(), key=lambda pair: pair[1])[:3]

multiply = prod(number for number, _ in bottom_three)

print(multiply)