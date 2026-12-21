"""Stroke-weight steps for the zoom demo.

Old*: narrow text design that switches to wider small-size designs (re-wraps).
Wide*: wide letters at every size; small-size and micro designs keep exactly the same widths.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_preview as bp
from build_caption import TEXT, CAPTION, MICRO

WEIGHTS = [58, 66, 74, 82, 90]
WIDE = dict(TEXT, nw=CAPTION["nw"], capw=CAPTION["capw"])
AIRY = dict(TEXT, nw=MICRO["nw"], capw=MICRO["capw"], sb=MICRO["sb"])
# D: airy letters with stronger optical kerning (pairs tighten more, smaller pairs kept)
AIRYK = dict(AIRY, kern_factor=1.0, kern_min=10)
if __name__ == "__main__":
    for W in WEIGHTS:
        cw, mw = round(W * CAPTION["W"] / TEXT["W"]), round(W * MICRO["W"] / TEXT["W"])
        bp.build("B", over=dict(TEXT, W=W), tag=f"Text{W}")
        bp.build("B", over=dict(CAPTION, W=cw), tag=f"Caption{W}")
        bp.build("B", over=dict(MICRO, W=mw), tag=f"Micro{W}")
        bp.build("B", over=dict(WIDE, W=W), tag=f"WideText{W}")
        ref = dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]), space=bp.LAST["space"])
        bp.build("B", over=dict(WIDE, W=cw, xh=CAPTION["xh"], ov=12), tag=f"WideCaption{W}", match=ref)
        bp.build("B", over=dict(WIDE, W=mw, xh=MICRO["xh"], asc=MICRO["asc"], desc=MICRO["desc"], ov=14),
                 tag=f"WideMicro{W}", match=ref)
        bp.build("B", over=dict(AIRY, W=W), tag=f"AiryText{W}")
        ref = dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]), space=bp.LAST["space"])
        bp.build("B", over=dict(AIRY, W=cw, xh=CAPTION["xh"], ov=12), tag=f"AiryCaption{W}", match=ref)
        bp.build("B", over=dict(AIRY, W=mw, xh=MICRO["xh"], asc=MICRO["asc"], desc=MICRO["desc"], ov=14),
                 tag=f"AiryMicro{W}", match=ref)
        bp.build("B", over=dict(AIRYK, W=W), tag=f"AiryKText{W}")
        ref = dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]), space=bp.LAST["space"])
        bp.build("B", over=dict(AIRYK, W=cw, xh=CAPTION["xh"], ov=12), tag=f"AiryKCaption{W}", match=ref)
        bp.build("B", over=dict(AIRYK, W=mw, xh=MICRO["xh"], asc=MICRO["asc"], desc=MICRO["desc"], ov=14),
                 tag=f"AiryKMicro{W}", match=ref)
        print("weight", W, "done")
