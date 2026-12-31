"""The curves of rare letters end on their lines, like those of o and O (docs/design-language.md).

Letters drawn as one free curve, such as Ƒ or ꞵ, came out up to 12 units off. settle() stretches such a stroke by a hair, about its
other end, so that its curve ends where every other curve does: P.ov past the line, which is 0 since 2026-12-29. Letters added later are drawn right to begin with:
tools/qa_language.py finds one that is off."""
import copy, math
import skia
import accents, extras
from glyphs import G
from skeleton import Dot

LETTERS = "Ꟙƭʆ𝼌ʅᶋᶘꭍ𝼗𝼜𝼍Ⱳ𝼉ꜫꚌꚍꞵꝨꝩꟐꝮꙆꙇꝢϠԄꙞꜢꞚꝪ𝼀Ꚕꚕᵬᵭꬺꬻꭉꭊ𝼞Ƒƺꬼᵹꝣꟑꭔꬶʓꝼꭈꟙϡԅꙟꭋꭌꜣꞛ𝼑ʮʯꝫꟓꟕѮѯ𞁣ꚉꚈﬅꟗꟖꞾꞼꞺꝭꝛꝘꝓꝍꜧꜦ𝼔ꭚᶃƪѴѵƇƓͺɦꞪƘƳȣᴑᴓꚎꚏꚖꚗꝬꞇꞝꞜꝸꜪⱴϒȢɬꞎ𝼓Ɬ"
NEAR = 16           # a curve that turns within this distance of a line belongs to that line


def lines(P):
    """Height of the middle of a stroke whose edge is on the line, and which way the curve goes past it."""
    w = P.w
    return ((w, -1), (P.desc + w, -1), (P.xh - w, 1), (P.cap - w, 1), (P.asc - w, 1))


def turn(s, up):
    """Height at which a stroke turns over at its top (up = 1) or bottom (-1), or None if it ends there or runs level."""
    pts, flat = [], set()
    for verb, q in s.p:
        q = [(a.x(), a.y()) for a in q]
        if verb == skia.Path.kLine_Verb:
            if abs(q[0][1] - q[1][1]) < 0.5: flat.add(round(q[0][1]))
            pts += [(q[0], False), (q[1], False)]
        elif verb in (skia.Path.kCubic_Verb, skia.Path.kQuad_Verb):
            n = len(q) - 1
            pts += [(tuple(sum(math.comb(n, i) * (1 - t) ** (n - i) * t ** i * a[c] for i, a in enumerate(q)) for c in (0, 1)), True) for t in (j / 32 for j in range(33))]
    if not pts: return None
    end = max(y * up for (_, y), _ in pts) * up
    at = [i for i, ((_, y), curve) in enumerate(pts) if curve and abs(y - end) < 0.3]
    closed = math.dist(pts[0][0], pts[-1][0]) < 1
    return end if at and round(end) not in flat and (closed or at[0] > 0 and at[-1] < len(pts) - 1) else None


def off(strokes, P):
    """(stroke, up, how far its turn is from where it should be) for each curve near a line."""
    for s in strokes:
        if isinstance(s, Dot): continue
        for up in (1, -1):
            y = turn(s, up)
            if y is None: continue
            y -= up * getattr(s, "fine", 0)                           # a finer stroke lies that much further out (s in ExtraBold)
            near = min((abs(y - line - way * P.ov), line + way * P.ov) for line, way in lines(P) if way == up)
            if abs(y - near[1]) <= NEAR + P.ov: yield s, up, near[1] - y


def settled(fn, pen=9e9):
    def draw(P, *rest):
        st, ls, rs = fn(P, *rest)
        P = copy.copy(P); P.W = min(P.W, pen)                       # a crowded letter has a finer pen in ExtraBold (tools/calm.txt)
        for s, up, d in list(off(st, P)):
            if abs(d) < 0.3 or abs(d) > 24: continue
            _, y0, _, y1 = accents._bounds([s]); fixed, end = y0 if up > 0 else y1, turn(s, up)
            if abs(end - fixed) < P.W: s.p.offset(0, d); continue      # a small hook: moved, not stretched
            mt = skia.Matrix(); mt.setScale(1, (end + d - fixed) / (end - fixed), 0, fixed); s.p.transform(mt)
        return st, ls, rs
    return draw


def settle():
    for c in LETTERS:
        n = next((n for n in (accents.name_of(ord(c)),) if n in G), None)
        if n: G[n] = (G[n][0], settled(G[n][1], extras.CALM.get(n, 9e9)))
