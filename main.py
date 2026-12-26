"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the entry sentence to /output/entry.txt (the bounty gate
allows 1-240 UTF-8 characters, one single sentence).
"""

import os

ENTRY = (
    "I'll be in bed by ten tonight, I tell myself at 7am after "
    "snoozing twice, pillow crease still on my cheek, exactly like "
    "yesterday morning."
)


def main():
    # Gate self-check: UTF-8 text, 1-240 characters, not only space.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
