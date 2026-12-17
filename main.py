#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Save the Burnt Rice: A Three-Step Kitchen Rescue."""

import os

TEXT = """1. Off heat, spoon only pale top rice into a clean bowl; never scrape the crust.
2. Cover with a damp towel for 5 minutes; steam softens grains.
3. Fold in butter and a pinch of salt to mask smoke and keep it fluffy."""

assert len(TEXT) + 1 <= 270


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
