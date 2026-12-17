import os, sys

ENTRY = "day 7 without water: i'm so dry the dust on my leaves just asked ME for a drink. bring a glass — or a tiny coffin."

if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
else:
    sys.stdout.write(ENTRY)
