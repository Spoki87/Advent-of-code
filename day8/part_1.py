from pathlib import Path

def get_password(seed, start, length):
    text = seed
    password_index = start - 1
    password_end = password_index + length
    step = 1

    while len(text) < password_end:
        copy_start = step - 1
        letters = text[copy_start:copy_start + step]
        text += letters[::-1]
        step += 1

    return text[password_index:password_end]

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    parameters = {}
    for line in input_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            name, value = line.split(":", 1)
            parameters[name.strip()] = value.strip()

    seed = parameters["Seed"]
    start = int(parameters["Password start"])
    length = int(parameters["Password length"])
    print(get_password(seed, start, length))
