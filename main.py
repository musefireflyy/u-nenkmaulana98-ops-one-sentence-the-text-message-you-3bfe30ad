"""Entry for make.fun: One Sentence: The Text Message You Wish You Had Sent.

Writes the unsent text to /output/entry.txt.
No input, no network, no dependencies: one hardcoded line.
"""

import os

# The kitchen floor at 2am is the memory; the good news is the ache.
LINE = "hey, i got the job we used to talk about on your kitchen floor at 2am, and you're still the first person i wanted to tell"


def check_gate(text):
    # The sealed gate wants 1 to 240 UTF-8 characters, not only white space.
    assert 1 <= len(text) <= 240, len(text)
    assert text.strip(), "blank"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(check_gate(LINE))


if __name__ == "__main__":
    main()
