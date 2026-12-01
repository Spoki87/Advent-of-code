from collections import Counter
from pathlib import Path
from math import prod

input_path = Path(__file__).with_name("input.txt")
lines = input_path.read_text(encoding="utf-8").splitlines()
top_three = Counter(map(int, lines)).most_common(3)

multiply = prod(number for number, _ in top_three)

print(multiply)
