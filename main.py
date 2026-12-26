import os

# Cold pan, low heat: the crust crisps at the same pace the grated
# cheese melts, and the Dijon keeps the richness from going flat.
LINE = (
    "Butter two sourdough slices outside, fill with grated Gruyere, sharp "
    "cheddar and a smear of Dijon, press in a cold pan on low 4 minutes a "
    "side, rest 1 minute so the cheese sets into pulls."
)
LIMIT = 200


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
