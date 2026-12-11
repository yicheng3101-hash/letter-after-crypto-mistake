#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to a friend who has just made their first
crypto mistake: one honest lesson, real encouragement, within the
700-character cap. Stdlib only.

Short cut (4 words): Nobody screenshots their losses.
"""

import os

LETTER = "Hey. I know that feeling \u2014 the green screenshots in the group chat, your thumb on Buy at 1 a.m., then the drop, and the quiet shame of checking the price every ten minutes. I did the same thing. I bought a coin because three people I barely know posted their wins, and none of them ever posted what they lost. Here's the one thing I kept: nobody screenshots their losses. A feed full of green is advertising, not evidence. Next time, before you buy, ask one real person one question \u2014 what would make you sell? You're not stupid. You're new, and new is fixable. Dinner's on me Friday. No phones at the table."

def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 700 characters.
    # The letter is one plain-text file, no trailing newline added.
    assert 1 <= len(LETTER) <= 700, f"letter is {len(LETTER)} characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
