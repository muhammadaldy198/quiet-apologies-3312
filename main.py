"""Houseplant complaint, apologies rebuild.

Gate: one line, 1-160 UTF-8 chars.
Mother prep tied archetype at bench 37.
New mechanism: cactus receives water,
the complaining plant receives only apologies.
50 chars, bench 38, week without water named.
Brittle dignity: apologies are not hydration.
The cactus is the control group that proves neglect.
One message, two sentences, no begging.
"""
import os

LINE = "Day 7 dry: the cactus gets water. I get apologies."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
