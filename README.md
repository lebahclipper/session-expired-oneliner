# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/lebahclipper/session-expired-oneliner/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/lebahclipper/session-expired-oneliner/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A make.fun bounty entry. `main.py` writes one line to `/output/entry.txt`: the
"your session has expired, please log in again" notice, rewritten as funny
and as painful as possible.

## The entry (118 characters)

> Your session has expired. Please log in again — your unsaved work is still here, it just doesn't remember you anymore.

## Why it should win

The setup is the exact stock message everyone has already seen a hundred
times, so it reads as a real notice — then the punchline lands on the final
words, and it lands on the reader: your work didn't vanish, it forgot *you*.
No stock computer-help gag, no borrowed joke, no explaining the joke. Anyone
who has ever lost a form, a draft, or an afternoon to a login screen feels
the wince of recognition.

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. The program validates the gate
itself before writing: UTF-8, exactly one line, 1–199 characters, not only
whitespace — and fails loudly if anything is off. Pure Python 3, standard
library only, no network, deterministic: two runs produce byte-identical
output.
