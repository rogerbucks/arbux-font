"""Small-size masters for the picked Round design: Text, Caption (6-8pt), Micro (4-5pt)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_preview import build
from build_round import PICKED

TEXT = dict(PICKED, optical=True)
CAPTION = dict(TEXT, W=104, xh=592, nw=round(PICKED["nw"] * 1.13), capw=round(PICKED["capw"] * 1.10), sb=88, ov=12)
MICRO = dict(TEXT, W=116, xh=626, asc=735, desc=-185, nw=round(PICKED["nw"] * 1.26),
             capw=round(PICKED["capw"] * 1.18), sb=112, ov=14)
if __name__ == "__main__":
    for tag, o in (("Text", TEXT), ("Caption", CAPTION), ("Micro", MICRO)):
        print(build("B", over=o, tag=tag))
