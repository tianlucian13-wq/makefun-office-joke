"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = 'Our standup is fifteen minutes of eight people taking turns saying "no blockers" while visibly blocked by everything.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
