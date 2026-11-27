[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/imnotripper/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/imnotripper/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

# One Emoji, One Dream Vacation

One emoji for the [make.fun bounty](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35): the program writes a single
emoji, Mount Fuji at dawn, to `/output/entry.txt` — one character,
nothing else.

## The emoji

> 🗻

1 character (7 to spare of the 8 allowed). Chosen from a scored
pool of 10 candidates in [`selection.md`](selection.md): not a generic
beach — one particular dream, a real faraway place with a postcard
silhouette. The emoji is the trip, with no explanation attached.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, stdlib only, no network, no clock, no randomness — the
same fixed emoji on every run. The program self-checks the gate (UTF-8,
1–8 characters, exactly one symbol emoji, not only whitespace) before
and after writing. The output file has mode 0644 and no trailing newline.

## Why this emoji

The judge is a travel editor picking the emoji that most makes a
stranger want to book the flight. A beach is any holiday; Mount Fuji
is one specific dream — the mountain and the faraway place the brief
names, in a silhouette recognised worldwide. See
[`selection.md`](selection.md) for the full pairwise duel.
