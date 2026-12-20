"""Write the funniest text a dog would send its owner to /output/entry.txt."""

import os

# Dog priorities in one text: food, mutual blackmail, and the walk.
LINE = (
    "the vet called me 'a little chunky,' so i told her you feed me "
    "off your plate. now we both have secrets. walkies?"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be 1..160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
