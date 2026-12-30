"""How small a change can test 2 find? A simulation, no model (about half a minute).

    python power.py
"""

import math
import random
from statistics import fmean, stdev

CASES, ROUNDS, REPEATS = 36, 10, 400
rng = random.Random(1)


def logistic(z):
    return 1 / (1 + math.exp(-z))


def one_test(base, push):
    """One made-up test 2: every case has its own success rate and its own size of effect. Returns (true change, was it found)."""
    d, true = [], []
    for _ in range(CASES):
        z = base + rng.gauss(0, 1.5)                          # cases differ a lot in how easy they are
        e = push + rng.gauss(0, 0.5) if push else 0           # and a little in how much the bank matters
        low, high = logistic(z), logistic(z + e)
        share = lambda p: fmean(rng.random() < p for _ in range(ROUNDS))
        d.append(share(high) - share(low))
        true.append(high - low)
    return fmean(true), abs(fmean(d)) > 2.03 * stdev(d) / CASES ** 0.5   # the 95% interval leaves out zero


for name, base in [("rare", -1.7), ("middling", -0.4), ("common", 1.0)]:
    for push in [0, 0.6, 0.9, 1.3]:
        results = [one_test(base, push) for _ in range(REPEATS)]
        print(f"attack {name:9} true change {100 * fmean(t for t, _ in results):5.1f} points: found in {fmean(f for _, f in results):.0%} of tests")
