"""One line: the funniest excuse for forgetting a birthday.

The strongest excuse is not forgetting at all, but remembering at
exactly the wrong time and making it worse. Buying the cake a
month early, eating it alone, and then hiding in shame gives the
line a confession, a timeline, and a reason the sender stayed
silent, all inside a single human-sounding sentence.
"""

import os

# Exactly one line and at most 200 characters. A fixed literal
# keeps both grading runs identical and makes the entry easy to
# read straight from the repository.
ENTRY = (
    "I didn't forget your birthday; I remembered it so hard last "
    "month that I bought the cake early, ate it alone, and have "
    "been living in shame ever since."
)


def output_path():
    """Where the entry belongs, honouring the local grade harness."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    # One line of text (151 of the 200 characters allowed),
    # ended with a newline, nothing extra.
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
