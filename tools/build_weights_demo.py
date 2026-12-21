"""Static stroke-weight steps of every small-size design, for the zoom demo's weight slider."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_preview as bp
from build_caption import TEXT, CAPTION, MICRO, PICKED

WEIGHTS = [58, 66, 74, 82, 90]
if __name__ == "__main__":
    for W in WEIGHTS:
        bp.build("B", over=dict(TEXT, W=W), tag=f"Text{W}")
        ref = dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]))
        cw, mw = round(W * CAPTION["W"] / TEXT["W"]), round(W * MICRO["W"] / TEXT["W"])
        bp.build("B", over=dict(CAPTION, W=cw), tag=f"Caption{W}")
        bp.build("B", over=dict(MICRO, W=mw), tag=f"Micro{W}")
        bp.build("B", over=dict(TEXT, W=cw, xh=CAPTION["xh"], ov=12), tag=f"CaptionDup{W}", match=ref)
        bp.build("B", over=dict(TEXT, W=mw, xh=MICRO["xh"], asc=MICRO["asc"], desc=MICRO["desc"], ov=14,
                                nw=round(PICKED["nw"] * 1.04)), tag=f"MicroDup{W}", match=ref)
        print("weight", W, "done")
