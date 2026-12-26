"""One-line ramen recipe entry.

Writes exactly one sentence (<=200 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable (local runs).
"""

import os

# Final line (NOTES.md round-2 rewrite): scallion already flavours the
# broth, so the repeated scallion topping goes; egg and chashu remain as
# the classic toppings. 198 characters, one sentence: broth build, tare
# quantity, noodle type and time, toppings, and the mayu trick in plain
# words (garlic fried until nearly black).
LINE = (
    "Simmer chicken wings, ginger and scallion 45min, season with 2tbsp "
    "soy-mirin tare, boil thin noodles 90sec, top with 6½-min egg and "
    "chashu, spoon over garlic fried in chicken fat until nearly black."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
