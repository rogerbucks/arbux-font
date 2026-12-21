"""Round direction, narrower, with three options each for 0, 8 and n."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_preview import build, DIRECTIONS

NARROW = dict(nw=289, capw=354, W=90, xh=560)  # 5% narrower again, per Roger
PICKED = dict(NARROW, zero="plain", eight="stacked", arch_ya=0.55, arch_t0=180)
OPTIONS = {
    "1": dict(zero="slash", eight="stacked", arch_ya=0.55, arch_t0=180),
    "2": dict(zero="rslash", eight="cross", arch_ya=0.42, arch_t0=160),
    "3": dict(zero="plain", eight="square", arch_ya=0.30, arch_t0=146),
}
if __name__ == "__main__":
    pick = dict(PICKED, optical=True)
    print(build("B", over=pick, tag="Pick"))
    print(build("B", "Bold", W=NARROW["W"] * 1.62, over=pick, tag="Pick"))
    print(build("B", over=PICKED, tag="Old"))
    print(build("B", "Bold", W=NARROW["W"] * 1.62, over=PICKED, tag="Old"))
    for k, o in OPTIONS.items():
        over = dict(NARROW, **o)
        print(build("B", over=over, tag="R" + k))
        print(build("B", "Bold", W=NARROW["W"] * 1.62, over=over, tag="R" + k))
