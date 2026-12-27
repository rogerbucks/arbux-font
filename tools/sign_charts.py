"""Pictures of the signs in one of Unicode's own charts, for tools/qa_signs.py. Unicode's chart decides what a sign looks like; a published font can differ from it.

A script asks for it with chart="1CF00" in its QA: the first code of its block. We only compare; every stroke in the font is our own drawing.
The chart is fetched into build/charts/ once, and never committed.
"""
import itertools, os, re, subprocess, urllib.request
import numpy as np, skia
from scipy.ndimage import find_objects, label

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/build/charts"
URL = "https://www.unicode.org/Public/18.0.0/charts/PDF/U{}.pdf"
FINE = 16                                                   # dots a point: a sign is 5 to 30 points wide
WIDE, HIGH = 31, 31.5                                       # points: what is cut out for one sign, from its code upwards


def fetch(block):
    path = f"{OUT}/U{block}.pdf"
    if not os.path.exists(path):
        os.makedirs(OUT, exist_ok=True)
        with urllib.request.urlopen(URL.format(block), timeout=60) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
    return path


def cleaned(g):
    """Without the lines of the table, the ring of dots that stands for a letter, and specks."""
    lab, _ = label(g, np.ones((3, 3))); high, wide = g.shape; boxes = find_objects(lab); size = np.bincount(lab.ravel()); dots = []; drop = []
    for i, (y, x) in enumerate(boxes, 1):
        h, w = y.stop - y.start, x.stop - x.start
        if h > .97 * high or w > .97 * wide and h < .06 * high or size[i] < 40:
            drop.append(i)
        elif h < 1.4 * FINE and w < 1.4 * FINE and .6 < h / w < 1.6:
            dots.append((i, size[i], (y.start + y.stop) / 2, (x.start + x.stop) / 2))
    if len(dots) > 11:
        d = np.array(dots); best = np.zeros(len(d), bool)    # the circle that goes through most of the dots: a dot of the sign itself stands off it
        for i, j, k in itertools.combinations(range(len(d)), 3):
            (y0, x0), (y1, x1), (y2, x2) = d[[i, j, k], 2:4]; m = 2 * ((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))
            if abs(m) > FINE ** 2:
                p, q = x1 ** 2 + y1 ** 2 - x0 ** 2 - y0 ** 2, x2 ** 2 + y2 ** 2 - x0 ** 2 - y0 ** 2; x, y = (p * (y2 - y0) - q * (y1 - y0)) / m, (q * (x1 - x0) - p * (x2 - x0)) / m
                r = np.hypot(d[:, 2] - y, d[:, 3] - x); on = abs(r - np.hypot(y0 - y, x0 - x)) < .25 * FINE
                best = on if on.sum() > best.sum() else best
        if best.sum() > 9:
            drop += [int(i) for i in d[best, 0]]
    left = [i for i in range(1, len(size)) if i not in drop]; most = max((size[i] for i in left), default=0)
    drop += [i for i in left if size[i] < max(.12 * most, FINE ** 2) and (boxes[i - 1][1].start == 0 or boxes[i - 1][1].stop == wide)]      # a bit of the sign next door
    return g & ~np.isin(lab, drop)


def outline(g):
    """The picture as a path, y upwards, in dots."""
    path = skia.Path(); high = len(g)
    for y, row in enumerate(g):
        edge = np.flatnonzero(np.diff(np.r_[0, row.astype(np.int8), 0]))
        for a, b in edge.reshape(-1, 2):
            path.addRect(skia.Rect.MakeLTRB(int(a), high - y - 1.02, int(b), high - y))       # a hair of overlap, so that no line shows between two rows
    path.setFillType(skia.PathFillType.kWinding)
    return path


def signs(block, codes):
    """{code: (path, dots in an em)} of the codes that the chart shows."""
    import pypdfium2 as pdfium
    if " " in block:                                        # several blocks
        return {u: v for b in block.split() for u, v in signs(b, codes).items()}
    pdf = fetch(block); doc = pdfium.PdfDocument(pdf); want = set(codes); out = {}
    text = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True, check=True).stdout.split("<page ")[1:]
    for page, t in zip(doc, text):
        words = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', t)]
        labels = [((x0 + x1) / 2, y0, int(w, 16)) for x0, y0, x1, y1, w in words if re.fullmatch("[0-9A-F]{4,5}", w) and y1 - y0 < 8.6 and y0 > 95]
        W, H = page.get_size(); sources = [(a, b) for a, b, _, _, w in words if ":" in w]; own = {ord(w): (x0, y0, x1) for x0, y0, x1, y1, w in words if len(w) == 1 and y0 > 60 and ord(w) > 0x3400}
        if len(own) > 20 and len(labels) < 20 and any(re.fullmatch("[0-9A-F]{5}", w) and y1 - y0 > 9 and y0 > 60 for x0, y0, x1, y1, w in words):      # a list with a source under each character, as for Chinese
            for u, (x0, y0, x1) in own.items():
                if u not in want or u in out:
                    continue
                foot = min([25] + [b - y0 - .3 for a, b in sources if abs(a - x0) < 6 and 15 < b - y0 < 25.3])      # the source stands close under some
                g = page.render(scale=FINE, grayscale=True, crop=(x0 - 1, H - y0 - foot, W - x1 - 1, y0 + 1)).to_numpy().squeeze() < 128
                if (g := cleaned(g)).any():
                    out[u] = (outline(g), 22 * FINE)
            continue
        if len(labels) < 20:                                # not a page with a table
            continue
        for x, y, u in labels:
            if u in want and u not in out:
                g = page.render(scale=FINE, grayscale=True, crop=(x - WIDE / 2, H - y - .6, W - x - WIDE / 2, y - HIGH)).to_numpy().squeeze() < 128
                if (g := cleaned(g)).any():
                    out[u] = (outline(g), 22 * FINE)
    return out
