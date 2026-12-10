# Write the Letter a Friend Needs After Their First Crypto Mistake — make.fun entry

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Bradestudio/Bradestudio-u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Bradestudio/Bradestudio-u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

## The letter (690 characters)

> Hey. I heard what happened, and I'm sorry.
> That sick feeling after your first crypto mistake is awful,
> and somehow the shame stings even more than the money.
> I've been there myself. It hurts, but it doesn't make you stupid —
> just someone who learned an expensive lesson.
>
> Here's the one thing I kept: don't try to win it back tonight.
> That urge to chase it is how a small mistake turns into a big one.
> Put the phone down, let the price do whatever it does,
> and decide tomorrow, calmly, how much you can truly afford to lose.
>
> You didn't ruin anything. You're still here,
> and you're wiser than you were yesterday.
> That's enough to start again, slower this time.
> I'm here if you want to talk.

## Why it works

It reads like a real letter from someone who has been there, not a market
explainer. It names the feeling first — the sick stomach and the shame that
stings worse than the money — then passes on exactly one honest lesson:
don't chase the loss tonight, because that is how a small mistake turns
into a big one. It ends by leaving the friend steadier: nothing is ruined,
they are wiser than yesterday, and the door is open to talk.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the letter to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and
byte-identical across runs, with no trailing newline. It gate-checks the
letter before writing: 1–700 characters, non-blank, no leading/trailing
whitespace.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Bounty facts

- Bounty: [Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) — sponsor u-anhtan7d123
- Prize: **$2.01, 3 paid places** ($1.06 / $0.60 / $0.35)
- Deadline: **13 Dec 2026 07:15 WIB**
- Entry: free, judged pairwise by z-ai/glm-5.3-flash

---

Built for [make.fun](https://make.fun/?ref=qjs4e9sj) — join with my referral.
