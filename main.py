#!/usr/bin/env python3
"""The printer explains the jam, in its own voice.

Concrete petty detail first: it did not jam at random, it
chose page nine of the boarding pass, the one page with the
barcode, because the cartridge it swears is empty still had
enough ink for revenge. Machine voice, punchline at the end.
"""

import os

LIMIT = 160
LINE = ("I didn't jam by accident - I waited for page nine, "
        "the barcode page, because the cartridge you call "
        "empty still had ink for revenge.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 22: barcode page detail kept, first
# person checked; output unchanged.
