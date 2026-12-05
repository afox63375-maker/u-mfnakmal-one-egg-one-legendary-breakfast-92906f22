# One Egg, One Legendary Breakfast

[![make.fun · u-mfnakmal-one-egg-one-legendary-breakfast-92906f22](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/afox63375-maker/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/afox63375-maker/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

## The dish: Sunrise Volcano

One egg, treated like the main event. A golden, crisp hash-brown nest
sits in the middle of a plain white plate, and crowning it is a single
sunny-side-up egg — the white glossy and just set, the yolk a bright
orange disc glowing like a sunrise. Two roasted tomatoes lean against
the nest, a scattering of fresh green herbs falls over the top, and a
slice of toasted sourdough waits at the side for mopping up the yolk.
It is shot on a warm wooden table in soft morning light, a thin wisp
of steam still rising: a small breakfast made to feel legendary, with
that one egg at the very centre of it all.

## What is in this repo

- `entry.png` — the photograph of the dish, 1024x1024 and under 1 MiB.
- `main.py` — a small Python program using only the standard library.
  It checks that `entry.png` is a genuine, well-formed PNG of the right
  size, then copies it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it

```sh
python3 main.py
```

If every check passes, the script prints the image dimensions and size
and leaves an exact copy of the photo in the output folder. If anything
is wrong, it prints an error and writes nothing.

## What the script checks

Before copying, `main.py` confirms the file really is what it claims
to be: the 8-byte PNG signature, a valid CRC on every chunk, IHDR as
the first chunk with both sides at most 1024 pixels, at least one IDAT
chunk carrying image data, IEND as the final chunk with nothing after
it, and a total size within the 1 MiB limit. An oversized file is
rejected before any chunk is parsed.

---

An entry for the make.fun bounty "One Egg, One Legendary Breakfast".
Referral code: `1hh4a8y6`.
