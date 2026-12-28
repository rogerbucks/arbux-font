"""Slim a built Arbux variable font for the web (WOFF2): about half the size, same shapes, advances and shaping.

Ported from the trial in the "Make Arbux fonts smaller and faster" work. Three savings:

1. Implied on-curve points: an on-curve point that sits (within IMP units, in every master) at the midpoint of
   its two off-curve neighbours is dropped; TrueType puts it back exactly there.
2. Shared contours become components: accented letters, aliases (Greek/Cyrillic look-alikes), alternates and
   case forms reuse their base letter's contours as a component instead of a copy. Contours that recur but
   belong to no single glyph go into helper glyphs (_c0, _c1 …, unencoded, zero width).
3. gvar deltas are rebuilt from the unrounded master coordinates and IUP-optimised (tolerance TOL units).

Glyph positions use the same rule as the build: each glyph's side bearing is its glyf xMin.
GPOS, GSUB, cmap and advances come from the normal build unchanged; HVAR gets an entry for the helpers.

Inputs: the variable TTF from build_var / build_mono, the RAW master coordinates those builds keep
(build_var.RAW / build_mono.RAW, unrounded), and the master TTFs (advances per master).
"""
import array, collections, io, os
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent, GlyphCoordinates
from fontTools.ttLib.tables.TupleVariation import TupleVariation
from fontTools.ttLib.tables import ttProgram, otTables as ot
from fontTools.varLib.models import VariationModel, normalizeLocation
from fontTools.varLib.iup import iup_delta_optimize
from fontTools.misc.roundTools import otRound
from build_var import place

TOL = 0.15      # IUP tolerance, units
IMP = 0.25      # implied on-curve tolerance, units
HELPERS = 1     # make helper glyphs for shared contours of at least this many points


def _rnd(a):
    return np.floor(a + 0.5)


def _contours(raw, locs):
    """{glyph: [(points[masters, n, 2], on-curve flags)]} from the unrounded master drawings."""
    C = {}
    first = raw[locs[0]]
    for n, (_, ends, types) in first.items():
        out, s = [], 0
        if ends:
            A = np.array([raw[l][n][0] for l in locs], float)
            for e in ends:
                out.append((A[:, s:e + 1], tuple(t & 1 for t in types[s:e + 1])))
                s = e + 1
        C[n] = out
    return C


def _implied(c, tol):
    A, t = c
    n = len(t)
    if n < 4:
        return c
    keep = [True] * n
    for i in range(n):
        p, q = (i - 1) % n, (i + 1) % n
        if t[i] and not t[p] and not t[q] and np.abs(A[:, i] - (A[:, p] + A[:, q]) / 2).max() <= tol:
            keep[i] = False
    if not any(keep):
        return c
    k = [i for i in range(n) if keep[i]]
    return A[:, k], tuple(t[i] for i in k)


def _key(c):
    """A contour's shape in every master, independent of where it sits."""
    return tuple(np.round((c[0] - c[0][:, :1]).ravel() * 50.0007).astype(int)), c[1]


def _decompose(C, order_all, helpers):
    """Split glyphs into simple ones and composites made of other glyphs' contours (plus helper glyphs)."""
    ids = {}
    K = {n: [ids.setdefault(_key(c), len(ids)) for c in cs] for n, cs in C.items()}
    simple, comp, H = [], {}, []
    byc = collections.defaultdict(list)

    def cover(n, avail, out):
        if not avail:
            return out
        i = min(avail)
        for b in sorted(byc[K[n][i]], key=lambda b: -sum(c[0].shape[1] for c in C[b])):
            if len(K[b]) > len(avail):
                continue
            for bi, kk in enumerate(K[b]):
                if kk != K[n][i]:
                    continue
                off = C[n][i][0][:, 0] - C[b][bi][0][:, 0]
                used, ok = [], True
                for bj, kb in enumerate(K[b]):
                    f = next((j for j in avail if j not in used and K[n][j] == kb and
                              np.abs(C[n][j][0][:, 0] - C[b][bj][0][:, 0] - off).max() < .02), None)
                    if f is None:
                        ok = False
                        break
                    used.append(f)
                if ok:
                    r = cover(n, avail - set(used), out + [(b, off)])
                    if r is not None:
                        return r
        return None

    def add(n):
        simple.append(n)
        for k in set(K[n]):
            byc[k].append(n)

    order = sorted([n for n in C if C[n]], key=lambda n: (len(C[n]), order_all.index(n)))
    cnt = collections.Counter(k for n in order for k in K[n])
    for n in order:
        r = cover(n, frozenset(range(len(K[n]))), []) if n != ".notdef" else None
        if r is None and helpers and len(K[n]) > 1:
            shared = [i for i in range(len(K[n])) if cnt[K[n][i]] > 1]
            if sum(C[n][i][0].shape[1] for i in shared) >= helpers:
                rest = [i for i in range(len(K[n])) if i not in shared]
                groups = [[i] for i in shared if not byc[K[n][i]] or all(len(K[b]) > 1 for b in byc[K[n][i]])]
                if rest:
                    groups.append(rest)
                for gr in groups:
                    if len(gr) == 1 and any(len(K[b]) == 1 for b in byc[K[n][gr[0]]]):
                        continue
                    h = f"_c{len(H)}"
                    H.append(h)
                    C[h] = [C[n][i] for i in gr]
                    K[h] = [K[n][i] for i in gr]
                    add(h)
                r = cover(n, frozenset(range(len(K[n]))), [])
        if r is None:
            add(n)
        else:
            comp[n] = r
    return simple, comp, H


def slim(vf_path, raw, master, out_woff2, out_ttf=None, tol=TOL, imp=IMP, helpers=HELPERS):
    """Write a slimmed WOFF2 (post format 3, no glyph names) of vf_path, and optionally a slimmed desktop TTF
    that keeps its glyph names. Returns the WOFF2 size in bytes and a summary."""
    f = TTFont(vf_path)
    locs = list(raw)
    axes = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in f["fvar"].axes}
    tags = [a.axisTag for a in f["fvar"].axes]
    model = VariationModel([normalizeLocation(dict(zip(("wght", "opsz", "GRAD"), l)), axes) for l in locs], tags)
    nm = len(locs)
    masters = [TTFont(master % place(l)) for l in locs]
    adv = {n: [m["hmtx"][n][0] for m in masters] for n in f.getGlyphOrder()}
    C = _contours(raw, locs)
    C = {n: [_implied(c, imp) for c in cs] for n, cs in C.items()}
    order_all = f.getGlyphOrder()
    simple, comp, H = _decompose(C, order_all, helpers)
    base = locs.index((400, 16))
    glyf, gvar, hm = f["glyf"], f["gvar"], f["hmtx"]
    if H:
        f.setGlyphOrder(order_all + H)
        glyf.glyphOrder = f.getGlyphOrder()
    for h in H:
        adv[h] = [0] * nm
    sup = model.supports
    V = {n: gvar.variations.get(n, []) for n in order_all}

    def phantoms(n):
        ph = np.zeros((nm, 4, 2))
        ph[:, 1, 0] = adv[n]
        return ph

    for n in simple:
        A = np.concatenate([c[0] for c in C[n]], 1)
        t = [x for c in C[n] for x in c[1]]
        ends = list(np.cumsum([len(c[1]) for c in C[n]]) - 1)
        A = np.concatenate([A, phantoms(n)], 1)
        co = _rnd(A[base])
        D = model.getDeltas(list(A))
        g = Glyph()
        g.numberOfContours = len(ends)
        g.endPtsOfContours = [int(e) for e in ends]
        g.coordinates = GlyphCoordinates([(int(x), int(y)) for x, y in co[:-4]])
        g.flags = array.array("B", t)
        g.flags[0] |= 0x40                                 # OVERLAP_SIMPLE
        g.program = ttProgram.Program(); g.program.fromBytecode([])
        glyf.glyphs[n] = g
        g.recalcBounds(glyf)
        hm.metrics[n] = (adv[n][base], g.xMin)
        cl = [tuple(map(float, p)) for p in co]
        vs = []
        for s, d in zip(sup[1:], D[1:]):
            o = iup_delta_optimize([tuple(map(float, p)) for p in d], cl, g.endPtsOfContours, tolerance=tol)
            o = [None if p is None else (otRound(p[0]), otRound(p[1])) for p in o]
            if all(p is None or p == (0, 0) for p in o):
                continue
            v = TupleVariation(s, o)
            if None in o:                                  # keep whichever encoding is smaller
                w = TupleVariation(s, [(otRound(x), otRound(y)) for x, y in d])
                size = lambda q: sum(map(len, q.compile(tags)))
                if size(w) < size(v):
                    v = w
            vs.append(v)
        V[n] = vs
    for n, cs in comp.items():
        A = np.concatenate([np.stack([o for _, o in cs], 1), phantoms(n)], 1)
        D = model.getDeltas(list(A))
        co = _rnd(A[base])
        g = Glyph()
        g.numberOfContours = -1
        g.components = []
        for i, (b, _) in enumerate(cs):
            c = GlyphComponent()
            c.glyphName = b
            c.x, c.y = map(int, co[i])
            c.flags = 0x0002 | (0x0400 if i == 0 else 0)     # ARGS_ARE_XY_VALUES, OVERLAP_COMPOUND
            g.components.append(c)
        glyf.glyphs[n] = g
        vs = []
        for s, d in zip(sup[1:], D[1:]):
            o = [(otRound(x), otRound(y)) for x, y in d]
            o = [None if p == (0, 0) else p for p in o]
            if all(p is None for p in o):
                continue
            vs.append(TupleVariation(s, o))
        V[n] = vs
    for n in comp:
        g = glyf.glyphs[n]
        g.recalcBounds(glyf)
        hm.metrics[n] = (adv[n][base], g.xMin)
    for h in H:
        V.setdefault(h, [])
    gvar.variations = V
    if H and "HVAR" in f:
        hv = f["HVAR"].table
        if hv.AdvWidthMap is None:                         # direct map: glyph id -> (0, id); helpers vary not
            m = ot.VarIdxMap()
            m.mapping = {n: i for i, n in enumerate(order_all)}
            hv.AdvWidthMap = m
        for h in H:
            hv.AdvWidthMap.mapping[h] = 0xFFFFFFFF
    f["maxp"].recalc(f)
    if out_ttf:
        f.save(out_ttf)
    f["post"].formatType = 3.0
    f.flavor = "woff2"
    buf = io.BytesIO(); f.save(buf)
    data = buf.getvalue()
    open(out_woff2, "wb").write(data)
    return len(data), dict(simple=len(simple), composite=len(comp), helpers=len(H))
