"""The Pillow's Alibi — one funny line, spoken in the pillow's defense."""

import os

LINE = (
    "Your Honor, he was Googling his ex at 3 a.m. — "
    "I didn't make him late, I held him in protective custody."
)


def write_entry() -> None:
    """Write the line where the grader reads it, with a local fallback."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
