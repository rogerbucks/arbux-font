#!/usr/bin/env python3
"""Faults that only show when a letter is zoomed far in. The other checks work at reading size and miss them.
  dent    a small step in the outline where two strokes should run on into each other
  ring    a stroke that pokes into the hole of a ring (scripts whose rings are drawn with tools/loops.py)
Usage: python3 tools/qa_zoom.py <script> [picture.png]      exit 1 when anything is found that KNOWN doesn't list
"""
import importlib, math, sys
import skia
from fontTools.pens.basePen import BasePen
import build_script as b
import varstroke as vs

WEIGHTS = ((400, 16), (800, 16), (800, 72), (200, 16))
SHARP = 8           # units: a corner turns within this length
DENT = (14, 58)     # degrees: how far a dent turns inwards. Real branches turn further
NEAR = 46           # units: a dent has an outward turn this close to it
DEEP = 3            # units: shallower ones can't be seen
OUT = 24            # degrees: how far that outward turn goes
KNOWN = {           # script: letters looked at zoomed in and accepted, with the reason
    "thai": {"uni0E0E": "where the tail leaves the stem in light", "uni0E5B": "where the curl leaves its ring", "uni0E36": "a ring on a dome"},
    "lao": {"uni0E86": "the inside of the notch in bold", "uni0E8C": "the same", "uni0E91": "the same", "uni0EA0": "the inside of the hook in bold"},
    "hindi": {**{f"uni{u:04X}": "a very small sign" for u in [*range(0xA8E0, 0xA8F2), 0x1CFA]}, **{n: "half letters that end where ra leaves them" for n in ("uni0916.ra.half", "uni0936_uni0930.half")},
              "uniA8FD": "where the hook leaves the end of the headline", **{n: "between two curls" for n in ("uni0960", "uni0961", "uniA8F7")}, **{n: "where two hooks part in light" for n in ("uni0975", "uniA8FE", "uni094F", "uniA8FF")},
              **{n: "the corner where the bowl leaves the bar" for n in ("uni091C", "uni095B", "uni0979", "uni091C.half", "uni095B.half")},
              **{n: "a small curl, shallow" for n in ("uni092D.ra", "uni092D.ra.half", "ra_uu")}, "uni091D.ra": "where ra meets the tail in bold", "uni091D.ra.half": "the same"},
    "bengali": {("" if "_u" in n or "_r" in n else "uni") + n.replace("_0", "_uni0"): why for why, group in {
        "the corners of da in bold": "0988 09A6 09F8 09A6_09AC 09A6_09A7 09A6_09AD 09A6_09AE 09A6_0997 09A6_0998 09AC_09A6 09A8_09A6 09A6_09A6 ha_ri ra_uu 09A6_09B0 09A8_09A6_09B0 09A6_09A7_09B0 09A6.half",
        "where a curl turns back": "09E1 ga_u ha_u 09C2",
        "between the three bowls of nya": "099E 099C_099E 099E_099A 099E_099B 099E_099C 099E_099D 09B7_09A3 099E_09B0 099E.half",
        "the end of the inner curl of tta and ddha": "099F 09A2 09DD 099F_09AC 09B7_099F 09B8_099F 0995_099F 09B2_099F 09A8_099F 09A3_099F 099F_09B0 09A2_09B0 09B7_099F_09B0 09A8_099F_09B0 09B8_099F_09B0 099F.half 09A2.half",
        "where the ring of dha ends beside its triangle": "09A7 0997_09A7 09A7_09AC 09A7_09A8 09A8_09A7 09AC_09A7 09A7_09B0 09A8_09A7_09B0 09A7.half",
        "where the first stroke leaves the headline": "09AB 09AF 09B7 09DF 09AB_09B2 0999_099A 0999_0996 0999_0998 0999_09AE 09B8_09A4_09B0 09AF_09B0 09B7_09B0 09B8_09B0 09AB_09B0 0999_09B0 0999_0995_09B0 09AB.half 09AF.half",
        "where two joined letters meet": "09AC_09AD 09A5_09AC 09AD_09B0 099C_099D 0995_09B8 09B9_09AC 0995_09A4 09A4_09A5 099C_099C 09B9_09A8 09B9_09B2 09A8_09A4_09B0 0995.half 099D.half 09B9.half",
        "small first letters stacked on another, in bold": "09AE_09A8 09AE_09AC 09AE_09AD 09AE_09A4 09B2_0995 09B2_09AC 09B2_09B2 09B2_09AA 09B2_0997 09AE_09AD_09B0",
        "where ma joins the letter before it": "0995_09AE 0997_09AE 09A7_09AE 09AE_09AE 09B2_09AE 09B9_09AE 0995_09B7_09AE",
    }.items() for n in group.split()},
    "odia": {("" if n.startswith("u") else "uni") + n.replace("_0", "_uni0"): why for why, group in {
        "the corner where a stroke turns back, in bold": "0B0A 0B0B 0B60 0B16 0B1D 0B19_0B16 0B2E_0B2A 0B6F 0B40 0B42",
        "the inside of a small curl": "0B0F 0B10 0B24 0B2D",
        "where the bowl leaves the slanting stroke": "0B2F 0B5F 0B15_0B37 0B28_0B26 0B28_0B27",
        "where the curve meets its stem in light": "0B73 0B74 0B2E_0B2B",
        "between two close strokes of a joined letter": "0B1E_0B1C",
        "a very small letter or sign": "0B23.low 0B18.low 0B19.low 0B2D.low 0B2F.low 0B1E.low 0B62 0B63",
    }.items() for n in group.split()},
    "tamil": {"uni0BF2": "where the arch leaves its short leg", "uni0BF9": "where the curve meets the small ring above", "u11FD4": "a small sign on top of ka, in bold"},
    "sinhala": {"uni0D85": "where the leaf starts at the upright, in bold", "uni0D86": "where the leaf starts at the upright, in bold", "uni0D87": "where the leaf starts at the upright, in bold", "uni0D88": "where the leaf starts at the upright, in bold", "uni0D9D": "the small arch in the foot line", "uni0DA4": "where a second letter's brow leaves the first letter's sweep", "uni0DAB": "where the arch leaves the ring", "uni0DC4": "where the curl meets the sweep", "uni0DC5": "where the brow leaves the ring", "uni0DE8": "where the arch leaves the coil", "uni0DE9": "where the arch leaves the coil", "uni0DEF": "where the arch leaves the coil", "uni0DB1": "where the first curl meets the sweep, in bold", "uni0DB1_uni0DAE": "where the first curl meets the sweep, in bold", "uni0DB1_uni0DAF": "where the first curl meets the sweep, in bold", "uni0DB1_uni0DAF.short": "where the first curl meets the sweep, in bold", "uni0DB1_uni0DB0": "where the first curl meets the sweep, in bold", "uni0DB1_uni0DC0": "where the first curl meets the sweep, in bold", "uni0D9A_uni0DC2": "where a second letter's brow leaves the first letter's sweep", "uni0D9A_uni0DC0": "where a second letter's brow leaves the first letter's sweep", "uni0DAD_uni0DC0": "where a second letter's brow leaves the first letter's sweep", "uni0DAF_uni0DC0": "where a second letter's brow leaves the first letter's sweep", "uni0DA4_uni0DA0": "where a second letter's brow leaves the first letter's sweep", "uni0DD6": "the corner at the foot of the stem, in bold", "uni0DD6.small": "the corner at the foot of the stem, in bold", "uni0DD6.flat": "the corner at the foot of the stem, in bold", "u111E7": "old number: where its parts meet", "u111EA": "old number: where its parts meet", "u111EB": "old number: where its parts meet", "u111ED": "old number: where its parts meet", "u111F0": "old number: where its parts meet", "u111F2": "old number: where its parts meet", "u111F4": "old number: where its parts meet"},
    "malayalam": {"uni0D54": "the corner where the last stroke meets the foot line, in bold", "uni0D17_uni0D32": "the waist between the two letters", "uni0D2F_uni0D2F": "where the letter meets the stem below, in bold",
                  "uni0D19_uni0D15": "where the upper round meets the ring", "uni0D1C_uni0D1C": "where the two letters meet, in light", "uni0D5E": "round strokes under a bar, in bold: an old fraction",
                  "uni0D5B": "a round stroke under a bar, in bold: an old fraction", "uni0D42": "where the neck enters the ring"},
    "kannada": {**{n: "the inside of a small curl in bold" for n in ("uni0CA3_aa", "uni0CA3_e", "uni0CA3_o", "uni0CA3_au", "uni0CA3_no", "uni0C96", *(f"uni0C96_{v}" for v in "aa i u uu e o au no".split()))},
                **{n: "a very small second letter" for n in ("uni0C9C.low", "uni0CA3.low", "uni0CB1.low", "uni0CDE.low", "uni0C96.low", "uni0C99.low")},
                "uni0C9E_no": "where the letter's arm meets the bar", "uni0C85": "the corner where the inner bar leaves the bowl, in bold", "uni0CE1": "where the bar leaves the bowl, in bold",
                "uni0CF1": "the four corners of the hourglass"},
    "telugu": {**{n: "the corner where the inner bar leaves the bowl, in bold" for n in ("uni0C31", "uni0C05", *(f"uni0C31_{v}" for v in "aa i ii u uu e ee o oo au no".split()))},
               **{n: "where the bar runs over the letter's arm, in bold" for n in ("uni0C2A_uu", "uni0C2B_uu", "uni0C35_uu", "uni0C32_e", "uni0C32_ee", "uni0C32_au")},
               **{n: "a very small second letter" for n in ("uni0C2C.side", "uni0C2D.side", "uni0C15.side", "uni0C33.side", "uni0C23.low", "uni0C31.low", "uni0C34.low")},
               "uni0C61": "where two humps meet, in a rare letter", "uni0C6E": "where the bar leaves the cup, in bold"},
    "gujarati": {"uni0AA4_uni0AB0.half": "a half letter that ends where ra leaves it", "uni0AA8_uni0AA8": "the inside of a small curl in bold", "uni0AA8_uni0AA8.f": "the same",
                 "uni0AA6_uni0AAD": "where bha's curl passes its hoop, in a rare joined form", "uni0AFA": "a very small sign"},
    "punjabi": {"uni0A48": "where two strokes meet on the headline in bold", "uni0A28.low": "a very small second letter", "uni0A2E.low": "the same"},
}


def flat(pp, step=2.0):
    """Every contour as points `step` units apart."""
    path = skia.Path()

    class Pen(BasePen):
        def _moveTo(self, a): path.moveTo(*a)
        def _lineTo(self, a): path.lineTo(*a)
        def _curveToOne(self, a, c, d): path.cubicTo(*a, *c, *d)
        def _qCurveToOne(self, a, d): path.quadTo(*a, *d)
        def _closePath(self): path.close()
    pp.draw(Pen(None)); m = skia.PathMeasure(path, True, 4.0); out = []
    while True:
        n = int(m.getLength() / step)
        if n > 8:
            out.append([(q.x(), q.y()) for q in (m.getPosTan(i * m.getLength() / n)[0] for i in range(n))])
        if not m.nextContour():
            return path, out


def dents(pts, step=2.0):
    """Points where the outline turns sharply inwards by a little, right beside an outward turn. Contours run with ink on their left or right:
    the caller has made every outer contour anticlockwise."""
    n = len(pts); s = int(SHARP / step); near = int(NEAR / step); found = []
    way = [math.atan2(pts[(i + 1) % n][1] - pts[i][1], pts[(i + 1) % n][0] - pts[i][0]) for i in range(n)]
    turn = [math.degrees(math.remainder(way[(i + 1) % n] - way[i], 2 * math.pi)) for i in range(n)]
    total = [sum(turn[(i + j) % n] for j in range(s)) for i in range(n)]
    for i in range(n):
        t = -total[i]
        if DENT[0] < t < DENT[1] and all(-total[(i + j) % n] <= t for j in range(-s, s + 1)):
            best = max(sum(turn[(i + d * j) % n] for j in range(s, m)) for d in (1, -1) for m in range(s + 1, near)) if n > 2 * near else 0
            (x, y), (ax, ay), (bx, by) = (pts[(i + s // 2 + d) % n] for d in (0, -s * 2, s * 2))
            deep = abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / (math.hypot(bx - ax, by - ay) or 1)
            if best > OUT and deep > DEEP:
                found.append((pts[(i + s // 2) % n], round(t)))
    return found


def letter(mod, n, wght, opsz):
    """(faults, path) of one letter or sign."""
    p = b.params(wght, opsz, mod, n); st = mod.LETTERS[n][1](p)[0] if n in mod.LETTERS else mod.MARKS[n][2](p)
    pp = vs.union(b.outline(mod, n, st, p, wght, opsz)); path, cs = flat(pp); out = []
    for c in cs:
        # ink lies on the left of every contour when outer ones run anticlockwise and holes clockwise
        area = sum(a[0] * z[1] - z[0] * a[1] for a, z in zip(c, c[1:] + c[:1])) / 2
        x, y = c[0]; hole = sum(1 for o in cs if o is not c and _inside(x, y, o)) % 2
        c = c if (area > 0) != bool(hole) else c[::-1]
        out += [("dent", q, t) for q, t in dents(c)]
    for r in st:
        if hasattr(r, "ring"):
            cx, cy, ro, lw = r.ring; hr = ro - lw
            bad = sum(path.contains(cx + hr * f * math.cos(a / 18 * math.pi), cy + hr * f * math.sin(a / 18 * math.pi)) for a in range(36) for f in (0.5, 0.86))
            if bad:
                out.append(("ring", (cx, cy), bad))
    return out, path


def _inside(x, y, c):
    r = False
    for (x0, y0), (x1, y1) in zip(c, c[1:] + c[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            r = not r
    return r


def _run(n): return _job(n)


def main(script, picture=None):
    mod = importlib.import_module(f"script_{script}"); rows = []
    # scripts name a character above FFFF either uni1B127 or u1B127, so both are looked for
    known = {**KNOWN.get(script, {}), **{n: why for why, cs in getattr(mod, "ACCEPTED", {}).items() for c in cs for n in ((c,) if len(c) > 1 else (f"uni{ord(c):04X}", f"u{ord(c):04X}"))}}
    code = {n: v[0] for n, v in {**mod.LETTERS, **mod.MARKS}.items()}
    known.update({n: known[n.split(".")[0]] for n in code if n.rstrip("0123456789").endswith((".fina", ".medi", ".init", ".isol", ".bow", ".vert")) and n.split(".")[0] in known})      # the joined and the vertical forms of a letter
    global _job
    _job = lambda n: [(n, w, o, bad) for w, o in sizes for bad in [letter(mod, n, w, o)[0]] if bad]
    sizes = list(dict.fromkeys((w, o if len(getattr(mod, "SIZES", (1, 2))) > 1 else 16) for w, o in WEIGHTS))      # a font without sizes is the same at every size
    from multiprocessing import get_context
    with get_context("fork").Pool() as pool:
        rows = [(n, w, o, bad, None) for r in pool.map(_run, code, chunksize=20) for n, w, o, bad in r]
    new = [r for r in rows if r[0] not in known]
    for n in dict.fromkeys(r[0] for r in new):
        print(f"{n} {chr(code[n]) if code[n] else ''}  " + "  ".join(f"{w}/{o}: " + ", ".join(f"{k} {t} at {q[0]:.0f},{q[1]:.0f}" for k, q, t in bad[:3]) for m, w, o, bad, _ in new if m == n))
    if picture and new:
        seen = {}
        for r in new:
            if r[0] not in seen or len(r[3]) > len(seen[r[0]][3]):
                seen[r[0]] = r
        cell = 260; cols = 8; k = 0.21; s = skia.Surface(cell * cols, cell * -(-min(400, len(seen)) // cols)); c = s.getCanvas(); c.clear(skia.ColorWHITE)
        for i, (n, w, o, bad, _) in enumerate(list(seen.values())[:400]):
            path = letter(mod, n, w, o)[1]
            c.save(); c.translate(i % cols * cell + 60, i // cols * cell + 200); c.scale(k, -k); c.drawPath(path, skia.Paint(AntiAlias=True))
            for kind, q, _ in bad:
                c.drawCircle(*q, 42, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color=0xffe02020 if kind == "dent" else 0xff2060e0))
            c.restore()
        s.makeImageSnapshot().save(picture, skia.kPNG)
    letters = len({r[0] for r in new}); print(f"{script}: {len(code)} drawings, {letters} with a fault when zoomed in, {sum(n in known for n in code)} accepted")
    return 1 if letters else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
