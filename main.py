#!/usr/bin/env python3
"""Entry point for news-image-20261126 (account b104, numbers variant).

The front page is rendered at build time by gen.py (Pillow) and shipped
in this repository as entry.png. This program is deliberately tiny and
uses only the Python standard library: it copies entry.png into the
output directory the grader provides.

Layout V100: masthead + DATE CHECK; three hero bands stacked on the
right 45%; on the left 55% a 2x5 card grid, a 3-column ALSO list and a
world-map strip; a timeline strip and a footer close the page.

The day summed up is Thursday 26 November 2026:
  hero 1 — Macy's 100th Thanksgiving parade postponed, first time
           ever for weather (gusts to 60 mph, rescheduled Sat 28 Nov);
  hero 2 — IRGC claims two tankers hit by mines in the Strait of
           Hormuz, one a supertanker carrying 2 million barrels;
  hero 3 — Trump tariffs: global markets rebound as the salvo looks
           milder than feared (STOXX 600 +1.6%, MSCI +0.4%).

Fifty stories in all (3 hero + 10 cards + 37 ALSO) across 10+ regions.
Every story carries a literal tag: C = confirmed, R = reported,
CL = claim. A DATE CHECK band names what is in (26 Nov) and what is
deliberately left out (COP31 22 Nov, Shenzhou-24 25 Nov, the Cairo
tanker 25 Nov, the Cartagena hostages 25 Nov, and more).

The program writes exactly the bytes of entry.png, so its two runs
are byte-identical by construction. No network, no randomness, no
clock: the same repository always produces the same output bytes.
"""

import hashlib
import os
import shutil
import sys


ENTRY_NAME = "entry.png"

# The grader gives us a writable output directory through this variable;
# "out" is the local fallback used when running the program by hand.
DEFAULT_OUTPUT_DIR = "out"

# One mebibyte: the competition caps the entry at 1024x1024 px and
# 1 MiB. The shipped file is checked against both limits here so a
# bad render fails loudly instead of silently entering the gate.
MAX_BYTES = 1048576
MAX_SIDE = 1024


def here():
    """Directory holding this file (the repository root at grading)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Writable directory the entry must land in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def png_dimensions(path):
    """Read width and height straight from the PNG header bytes."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33:
        raise ValueError("entry.png is too short to be a PNG")
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def sha256_of(path):
    """Hex digest of a file, read in bounded chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None):
    """Copy entry.png to the output directory and report its digest."""
    source = os.path.join(here(), ENTRY_NAME)
    if not os.path.isfile(source):
        print("missing " + ENTRY_NAME, file=sys.stderr)
        return 1
    width, height = png_dimensions(source)
    if width > MAX_SIDE or height > MAX_SIDE:
        print("entry.png too large: %dx%d" % (width, height),
              file=sys.stderr)
        return 1
    if os.path.getsize(source) > MAX_BYTES:
        print("entry.png over 1 MiB", file=sys.stderr)
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, ENTRY_NAME)
    shutil.copyfile(source, target)
    print("%s %dx%d %s" % (ENTRY_NAME, width, height,
                           sha256_of(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
