"""Reads the Chinese charts of Unicode, so that tools/han_fit.py can measure where the parts of a rare character stand.

    python3 tools/han_charts.py                 # fetches the charts of all blocks from extension B on into build/charts/ and writes two .npz for each
    python3 tools/han_charts.py chinese_14      # only what the checks of that script need, as GitHub does. Nothing happens when the files are there

Hardly any published font has these characters. The charts show each one in up to eight national forms, in book type (Song, Ming). We only measure
them: every stroke in the font comes from our own drawings in tools/han/parts*.txt. build/ is never committed.
"""
import os, re, subprocess, sys, urllib.request
from multiprocessing import get_context
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from han_fit import middle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/build/charts"
URL = "https://www.unicode.org/Public/18.0.0/charts/PDF/U{}.pdf"
BLOCKS = {"20000": 0x2A6DF, "2A700": 0x2B73F, "2B740": 0x2B81F, "2B820": 0x2CEAF, "2CEB0": 0x2EBEF, "2EBF0": 0x2EE5F, "2F800": 0x2FA1F, "30000": 0x3134F, "31350": 0x323AF, "323B0": 0x3347F}
SCALE, EM = 600 / 72, 175                                   # 600 dots an inch; a character is 21 points wide
WIDE, HIGH = 200, 214                                       # the picture that is kept: a little more than the character
MOST = 3                                                    # forms of one character that are kept
LABEL = re.compile(r"[A-Z][A-Z0-9]{0,5}-[0-9A-Z.]+")


def page(job):
    """[(code, name of the source, picture)] of some pages."""
    import pypdfium2 as pdfium
    block, first, last, want = job; pdf = f"{OUT}/U{block}.pdf"; doc = pdfium.PdfDocument(pdf); out = []
    text = subprocess.run(["pdftotext", "-f", str(first), "-l", str(last), "-bbox", pdf, "-"], capture_output=True, text=True).stdout.split("<page ")[1:]
    for n, t in zip(range(first, last + 1), text):
        words = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', t)]
        codes = [(x0, y0, int(w, 16)) for x0, y0, x1, y1, w in words if y0 > 60 and y1 - y0 > 9 and re.fullmatch("[23][0-9A-F]{4}", w) and int(block, 16) <= int(w, 16) <= BLOCKS[block]]
        if not codes or want and not want & {c for _, _, c in codes}:
            continue
        left = sorted({round(x) for x, _, _ in codes}); im = doc[n - 1].render(scale=SCALE, grayscale=True).to_numpy().squeeze()
        for x0, y0, x1, y1, w in sorted(words, key=lambda v: (round(v[1]), v[0])):
            if not LABEL.fullmatch(w) or y1 - y0 > 7:
                continue
            mid = (x0 + x1) / 2; col = max((x for x in left if x < mid), default=None)
            above = [(y, c) for x, y, c in codes if col is not None and abs(x - col) < 2 and y < y0]
            if above and (not want or max(above)[1] in want):
                a, b = round((mid - 12) * SCALE), round((y0 - 25.8) * SCALE); g = im[b:b + HIGH, a:a + WIDE]
                if g.shape == (HIGH, WIDE):
                    out.append((max(above)[1], w.split("-")[0], 255 - g))
    return out


def pictures(path, rows):
    """Some of the pictures in a chart file, read one after the other: all of extension B together take 5 GB."""
    import zipfile
    from numpy.lib import format
    out, want = [], set(map(int, rows))
    with zipfile.ZipFile(path) as z, z.open("form.npy") as f:
        major = format.read_magic(f); shape = (format.read_array_header_1_0 if major == (1, 0) else format.read_array_header_2_0)(f)[0]; size = shape[1] * shape[2]
        for i in range(max(want, default=-1) + 1):
            b = f.read(size)
            if i in want:
                out.append(np.frombuffer(b, "u1").reshape(shape[1:]))
    return out


def forms(chars):
    """{character: [picture of each of its forms, 0 to 255, moved to the middle of the square]}, for the look-alike check in tools/qa_script.py."""
    out = {}
    for b, end in BLOCKS.items():
        if any(int(b, 16) <= ord(c) <= end for c in chars) and os.path.exists(f"{OUT}/{b}.npz"):
            z = np.load(f"{OUT}/{b}.npz"); code, mid = z["code"], z["mid"]; mine = np.flatnonzero(np.isin(code, [ord(c) for c in chars]))
            for i, form in zip(mine, pictures(f"{OUT}/{b}.npz", mine)):
                dx, dy = np.round(mid[i] - (WIDE / 2, HIGH / 2)).astype(int); y = np.flatnonzero((form > 110).any(1)); top, foot = (y[[0, -1]] - mid[i][1]) / (EM * .0104) + 50 if len(y) else (0, 90)
                if top < 0 and foot < 87 or foot > 97:             # it hangs over the edge of its square: the same rule as seated() in tools/qa_strokes.py
                    dy = round(float(y[0] + y[-1] - HIGH) / 2)
                out.setdefault(chr(code[i]), []).append(np.roll(form, (-dy, -dx), (0, 1)))
    return out


def main(script=None):
    os.makedirs(OUT, exist_ok=True); want = {ord(c) for c in __import__(f"script_{script}").CHARS} if script else set()
    for b, end in BLOCKS.items():
        if script and (os.path.exists(f"{OUT}/{b}_middle.npz") or not any(int(b, 16) <= u <= end for u in want)):
            continue
        pdf = f"{OUT}/U{b}.pdf"
        if not os.path.exists(pdf):
            urllib.request.urlretrieve(URL.format(b), pdf)
        n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout)[1])
        with get_context("spawn").Pool() as pool:
            got = [g for r in pool.map(page, [(b, i, min(i + 7, n), want) for i in range(1, n + 1, 8)], chunksize=1) for g in r]
        seen, keep = {}, []
        for g in got:
            seen[g[0]] = seen.get(g[0], 0) + 1
            if seen[g[0]] <= MOST:
                keep.append(g)
        # every source sets its characters a little higher or lower: `mid` is the middle of its characters, so that they can be laid over each other
        box = lambda g: (lambda y, x: ((x.min() + x.max()) / 2, (y.min() + y.max()) / 2))(*np.nonzero(g > 110)); by = {}
        for _, s, g in keep:
            if len(by.setdefault(s, [])) < 400 and (g > 110).any():
                by[s].append(box(g))
        mid = {s: np.median(v, axis=0) if len(v) > 7 else (WIDE / 2, HIGH / 2) for s, v in by.items()}
        np.savez_compressed(f"{OUT}/{b}.npz", code=np.array([k[0] for k in keep]), source=np.array([k[1] for k in keep]), form=np.array([k[2] for k in keep], "u1"), mid=np.array([mid.get(k[1], (WIDE / 2, HIGH / 2)) for k in keep], "f4"))
        with get_context("fork").Pool() as pool:           # what tools/han_fit.py needs of each picture: the middle of its strokes
            M = pool.starmap(middle, [(k[2] > 110, mid.get(k[1], (WIDE / 2, HIGH / 2)), EM * 1.04) for k in keep], chunksize=50)
        ok = [i for i, m in enumerate(M) if m]; at = lambda n: np.cumsum([0] + [len(M[i][n]) for i in ok])
        np.savez(f"{OUT}/{b}_middle.npz", code=np.array([keep[i][0] for i in ok]), q=np.concatenate([M[i][0] for i in ok]).astype("f4"), e=np.concatenate([M[i][1] for i in ok]).astype("f4"), at=at(0), ends=at(1))
        print(f"{b}: {len(seen)} characters, {len(keep)} forms", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:2])
