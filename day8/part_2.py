from math import isqrt
from pathlib import Path

PASSWORD_START_OFFSET = 100_000_000_000_000

def letter_at(seed, index):
    seed_length = len(seed)
    while index >= seed_length:
        appended_index = index - seed_length

        step = (isqrt(8 * appended_index + 1) + 1) // 2
        block_start = step * (step - 1) // 2
        offset_in_block = appended_index - block_start

        index = 2 * step - 2 - offset_in_block

    return seed[index]


def get_password(seed, start, length):
    first_index = start - 1
    return "".join(letter_at(seed, index) for index in range(first_index, first_index + length))


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    parameters = {}
    for line in input_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            name, value = line.split(":", 1)
            parameters[name.strip()] = value.strip()

    seed = parameters["Seed"]
    start = int(parameters["Password start"]) + PASSWORD_START_OFFSET
    length = int(parameters["Password length"])
    print(get_password(seed, start, length))
