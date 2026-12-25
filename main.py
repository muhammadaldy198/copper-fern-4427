"""Write the single entry line for the grader."""

import os

LINE = (
    "While you waited by the tree, Dad clicked 'accept all "
    "cookies'; the mince pie was the only cookie in the house, "
    "so I accepted it."
)


def main():
    # Gate: one line, at most 160 characters.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
