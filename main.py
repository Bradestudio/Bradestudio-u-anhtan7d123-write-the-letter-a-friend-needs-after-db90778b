"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun entry: writes the letter to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Deterministic, stdlib only, no network, no clock.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry. That sick feeling after "
    "your first crypto mistake is awful, and somehow the shame stings even "
    "more than the money. I've been there myself. It hurts, but it doesn't "
    "make you stupid \u2014 just someone who learned an expensive lesson."
    "\n\n"
    "Here's the one thing I kept: don't try to win it back tonight. That "
    "urge to chase it is how a small mistake turns into a big one. Put the "
    "phone down, let the price do whatever it does, and decide tomorrow, "
    "calmly, how much you can truly afford to lose."
    "\n\n"
    "You didn't ruin anything. You're still here, and you're wiser than you "
    "were yesterday. That's enough to start again, slower this time. I'm "
    "here if you want to talk."
)


def main():
    letter = LETTER
    if not letter or letter != letter.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if not 1 <= len(letter) <= 700:
        raise SystemExit("entry must be 1-700 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(letter)
    with open(path, "rb") as f:
        written = f.read()
    if written != letter.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the letter")


if __name__ == "__main__":
    main()
