"""The Houseplant's Complaint, One Line — a text from a thirsty plant."""

import os


def line():
    """Return the entry line."""
    # A week without water, and the plant starts researching emancipation.
    return "It's been a week. I'm drinking my own condensation and Googling 'how to file for plant emancipation'."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
