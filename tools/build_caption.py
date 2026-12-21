"""Small-size (caption) master demo for the Round direction."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_preview import build
from build_round import NARROW, OPTIONS

TEXT = dict(NARROW, **OPTIONS["1"])
CAPTION = dict(TEXT, W=106, xh=592, nw=344, capw=404, sb=92, ov=12, zero="slash")
if __name__ == "__main__":
    print(build("B", over=TEXT, tag="Text"))
    print(build("B", over=CAPTION, tag="Caption"))
