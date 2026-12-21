"""Small-size masters for the picked Round design: Text, Caption (6-8pt), Micro (4-5pt)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_preview import build
from build_round import PICKED

TEXT = dict(PICKED, optical=True)
CAPTION = dict(TEXT, W=104, xh=592, nw=round(PICKED["nw"] * 1.13), capw=round(PICKED["capw"] * 1.10), sb=88, ov=12)
MICRO = dict(TEXT, W=116, xh=626, asc=735, desc=-185, nw=round(PICKED["nw"] * 1.26),
             capw=round(PICKED["capw"] * 1.18), sb=112, ov=14)


def build_duplexed():
    """Same-width (duplexed) Caption and Micro: clarity from height, weight and shape only."""
    import build_preview as bp
    bp.build("B", over=TEXT, tag="Text")
    ref = dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]))
    capd = dict(TEXT, W=CAPTION["W"], xh=CAPTION["xh"], ov=12)
    micd = dict(TEXT, W=MICRO["W"], xh=MICRO["xh"], asc=MICRO["asc"], desc=MICRO["desc"], ov=14,
                nw=round(PICKED["nw"] * 1.04))
    print(bp.build("B", over=capd, tag="CaptionDup", match=ref))
    print(bp.build("B", over=micd, tag="MicroDup", match=ref))


if __name__ == "__main__":
    for tag, o in (("Text", TEXT), ("Caption", CAPTION), ("Micro", MICRO)):
        print(build("B", over=o, tag=tag))
    build_duplexed()
