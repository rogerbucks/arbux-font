"""Compare current width vs the small-size width carried through every size, at Light stroke."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_preview as bp
from build_caption import TEXT, CAPTION

LIGHT = 66
VARIANTS = {
    "Cur": dict(TEXT, W=LIGHT),
    "WideN": dict(TEXT, W=LIGHT, nw=CAPTION["nw"], capw=CAPTION["capw"]),
    "WideS": dict(TEXT, W=LIGHT, nw=CAPTION["nw"], capw=CAPTION["capw"], sb=CAPTION["sb"]),
}
if __name__ == "__main__":
    for k, o in VARIANTS.items():
        bp.build("B", over=o, tag=k)
        bp.build("B", "Bold", W=LIGHT * 1.75, over=o, tag=k)
