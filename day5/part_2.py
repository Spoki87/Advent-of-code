from pathlib import Path

def press_button(value, button):
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(format(value, "o"))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))

    return int(str(value) + button)

input_path = Path(__file__).with_name("input.txt")
buttons = [token[1:-1] for token in input_path.read_text(encoding="utf-8").split()]

reached = {0}
pending = [0]

while pending:
    value = pending.pop()
    for button in buttons:
        next_value = press_button(value, button)
        if next_value > 9999 or next_value in reached:
            continue

        reached.add(next_value)
        pending.append(next_value)

print(sum(reached))
