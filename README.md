# sent-to-boss-cat

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/warcomander/sent-to-boss-cat/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/warcomander/sent-to-boss-cat/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

**Sent to Boss** — a make.fun entry for "Deny everything: the cat on
the keyboard".

A tuxedo cat sprawls across the keyboard with one paw still on the
giant red ENTER key and the other paw raised in a "not me" wave,
while the monitor behind it shows the gibberish it typed and the
verdict: SENT TO BOSS. Wide innocent eyes, flattened ears, and sweat
drops complete the denial. See `SCENE.md` for the full breakdown.

## Running it

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It decodes
`picture.b64` (the 1024x1024 JPEG, stored as base64 text), checks the
JPEG start/end markers, the 1 MiB size cap, and the picture
dimensions, then writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png`,
or `/output/entry.png` when that variable is not set.

## Files

- `main.py` — decoder and validator, stdlib only
- `picture.b64` — the picture as base64 text
- `SCENE.md` — what is in the frame and why
- `LICENSE` — MIT
