# AGENT.md — makefun-u-carbon-forge-fortune-in-one-breath-c5dd8626

Entry for make.fun's "Fortune in One Breath" bounty
(u-carbon-forge-fortune-in-one-breath-c5dd8626, $2 winner-takes-all, free entry).

## The entry

`main.py` (Python 3, standard library only — `os` import only) writes one
fortune cookie line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`):

> Your attention is a room only you own — decide who gets to stand in it.

71 characters / 73 bytes, one sentence, UTF-8, deterministic across runs.

## Why this line

- Fortune-slip voice: a single sentence of counsel for a human living in 2026.
- The image: attention as a room you own, with a door you guard — the reader
  is the doorman, not the audience. It covers feeds, people, worries and
  outrage alike, and it keeps yielding something on the seventh turn.
- The turn: "decide who gets to stand in it" hands the reader authority
  instead of a warning about loss — generous counsel, not a scolding.
- Speaks to 2026 with zero technology-bound words: the attention economy is
  the defining condition of screens, speed and uncertainty, and the room
  metaphor will read just as true years later.
- Crisp: 71 characters, no wasted words. Revised from an earlier draft that
  read "the only room you truly own" — the GLM judge-sim flagged "only" as
  an overclaim (time, body and choices are also yours), so the line now
  claims the room is yours alone, not that it is the only room there is.
- Original: not a stock fortune, not a proverb, no pun, no slogan.

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint (writes `entry.txt`)
- `README.md` — entry description + make.fun badges
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
