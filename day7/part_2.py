from collections import Counter
from fractions import Fraction
from pathlib import Path

def parse_equation(line):
    name, instruction = line.split(" is ")
    terms = Counter({name: 1})
    x = y = 0

    if instruction.startswith("at "):
        x, y = map(int, instruction.removeprefix("at ").split(","))
    elif instruction.startswith("between "):
        terms[name] = 2
        terms.subtract(instruction.removeprefix("between ").split(" and "))
    else:
        offset, origin = instruction.split(" from ")
        terms[origin] -= 1
        x, y = map(int, offset.split(","))

    coefficients = {name: Fraction(weight) for name, weight in terms.items() if weight}
    return coefficients, Fraction(x), Fraction(y)

def reduce_equation(terms, x, y, pivots):
    while terms:
        pivot = min(terms)
        if pivot not in pivots:
            break

        other_terms, other_x, other_y = pivots[pivot]
        factor = terms.pop(pivot)
        for name, weight in other_terms.items():
            remaining = terms.get(name, 0) - factor * weight
            if remaining:
                terms[name] = remaining
            else:
                terms.pop(name, None)

        x -= factor * other_x
        y -= factor * other_y

    return x, y

def find_location(lines, target):
    pivots = {}
    for line in lines:
        if not line.strip():
            continue

        terms, x, y = parse_equation(line.strip())
        x, y = reduce_equation(terms, x, y, pivots)
        if not terms:
            if x or y:
                raise ValueError("The location instructions contradict each other.")
            continue

        pivot = min(terms)
        factor = terms.pop(pivot)
        normalized = {name: weight / factor for name, weight in terms.items()}
        pivots[pivot] = (normalized, x / factor, y / factor)

    terms = {target: Fraction(1)}
    x, y = reduce_equation(terms, Fraction(0), Fraction(0), pivots)
    if terms:
        raise ValueError(f"The instructions do not uniquely locate {target}.")

    return -x, -y

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    instructions = input_path.read_text(encoding="utf-8").splitlines()
    x, y = find_location(instructions, "X")
    print(f"{x},{y}")
