# World's Worst Alarm Clock: Wake the Cat

![make.fun](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)
![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/ukyo9k/worst-alarm-clock-cat-dec17/rank.svg)
![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/ukyo9k/worst-alarm-clock-cat-dec17/reward.svg)

Bounty: https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3

Bounty page: https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3

A caption-free cartoon: a frantic twin-bell alarm clock stands sinking into
the belly of a huge orange cat, ringing its bells, clashing a cymbal in one
hand and blasting an air horn at the cat's ear with the other, sweating and
shouting — while the cat sleeps blissfully on its pillow, tongue out, sleep
bubbles drifting up. The spilled coffee and the useless feather on the rug
have already failed. No text anywhere; the clock face carries dots instead
of numerals.

The artwork is original and drawn programmatically: `draw.py` renders the
scene with PIL at 2x and downscales it to the 1024x1024 `asset.png` shipped
in this repo.

## Run

```sh
python3 main.py
```

Stdlib only. Writes the image to `/output/entry.png`, falling back to
`./output/entry.png` when `/output` is not writable. Deterministic: every
run produces identical bytes.
