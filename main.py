#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- entry program.

Writes a single one-line dog-voiced Yelp review to /output/entry.txt.
The review, stars and all, is the whole entry: no extra output, no
trailing newline, one line only.
"""
import os

ENTRY = "The mailman comes daily, smells like other dogs' houses, and leaves without one treat. \u2605\u2606\u2606\u2606\u2606 \u2014 I barked at him for your protection and I'd do it again tomorrow."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
