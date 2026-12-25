"""Write the unsent text message to /output/entry.txt.

One sentence, typed like a real late-night text: a rule both people
agreed to, a bakery, the last cinnamon roll they used to split, and
two ordered out of habit. The second one is getting cold.
One sentence only, 169 characters, no explanation around it.
"""

import os

TEXT = (
    "hey, I know we said no more late-night texts, but I'm at the "
    "bakery where we used to split the last cinnamon roll and I "
    "ordered two out of habit — yours is getting cold."
)
LIMIT = 240


def main():
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
