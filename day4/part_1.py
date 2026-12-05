from pathlib import Path

def minimum_instructions(barcode):
    for length in range(1, len(barcode)):
        pattern = ["?"] * length

        for index, color in enumerate(barcode):
            if color == "?":
                continue

            slot = index % length
            if pattern[slot] != "?" and pattern[slot] != color:
                break

            pattern[slot] = color
        else:
            return length

    return len(barcode)

input_path = Path(__file__).with_name("input.txt")
barcodes = input_path.read_text(encoding="utf-8").splitlines()
print(sum(minimum_instructions(barcode) for barcode in barcodes))
