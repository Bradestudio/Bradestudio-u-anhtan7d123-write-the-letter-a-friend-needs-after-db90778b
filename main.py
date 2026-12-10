"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Program entrypoint (program/v1): writes the letter to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, stdlib only,
no network, no randomness. Gate: 1-700 characters (UTF-8).
"""

import os
import sys

ENTRY = (
    "Hey. I heard what happened, and I'm sorry. "
    "That sick feeling after your first crypto mistake is awful, "
    "and the shame stings even more than the money. "
    "I've been there myself. "
    "It hurts, but it doesn't make you stupid "
    "\u2014 just someone who paid for the lesson."
    "\n\n"
    "Here's the one thing I kept: don't try to win it back tonight. "
    "That urge to chase it is exactly how a small mistake "
    "turns into a big one. "
    "Put the phone down, let the price do whatever it does, "
    "and decide tomorrow how much you can afford to lose."
    "\n\n"
    "You didn't ruin anything. "
    "You're here, and you're wiser than you were yesterday. "
    "That's enough to start again, slower this time. "
    "I'm here whenever you want to talk "
    "\u2014 no judgment, just coffee."
)


def main() -> int:
    text = ENTRY
    n = len(text)
    if not 1 <= n <= 700:
        print(f"letter is {n} characters, must be 1-700", file=sys.stderr)
        return 1
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({n} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
