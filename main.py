#!/usr/bin/env python3
"""Write a Wi-Fi router's nightly confession to the entry file.

The joke: it is not broken, it is off the clock.
"""

from pathlib import Path

line = "I don't die every night; I clock out, because you only touch me when something's wrong."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
