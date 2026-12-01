"""Your Fridge's Worst Advice — as told by the toaster."""

import os

ENTRY = "If your toast isn't black, it isn't done — crank me to max and go take a shower, the smoke alarm will tell you when it's ready."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
