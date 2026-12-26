"""Arabic: every character of the Arabic script, from about thirty shapes (arabic_shapes.py) and their signs (arabic_signs.py).

Which shape and which signs a letter has comes from docs/scripts/arabic.txt, written before anything was drawn. Letters join: each has up
to four forms, chosen by the font as you type. Joined edges meet exactly, at every weight and size.
"""
import sys
from description import read
from arabic_shapes import K, SHAPES
import arabic_signs as sg
from arabic_signs import letter, put, ink, thin, SIGNS

FACTS, TABLE = read("arabic")
LETTERS, MARKS, COMPOSED, SIDES, KERNED = {}, {}, {}, {}, []
FORM = {"": (False, False), ".fina": (True, False), ".medi": (True, True), ".init": (False, True), ".lig": (True, False), ".linit": (False, True), ".lmedi": (True, True)}
BARE = {}                                                  # glyph: (shape, form), for spacing without the dots
sg.LETTER.update({u: (shape, text) for u, _, shape, text in TABLE}); sg.JOINS.update({s: f["joins"] for s, f in FACTS.items()})


def nm(u): return f"uni{u:04X}" if u < 0x10000 else f"u{u:X}"


def add(name, cp, fn, bare=None):
    LETTERS[name] = (cp, fn)
    if bare:
        BARE[name] = bare


def form(u, end):
    r, l = FORM[end]; lig = end in (".lig", ".linit", ".lmedi")

    def fn(P):
        g, st = letter(K(P), u, r, l, lig)
        return st, dict(xl=g.xl, xr=g.xr, top=g.top, bot=g.bot)
    return fn


ENDS = {"both": ("", ".fina", ".medi", ".init"), "right": ("", ".fina"), "none": ("",)}
for _u, _, _shape, _text in TABLE:
    for _e in ENDS[FACTS[_shape]["joins"]] + ((".lig",) if _shape == "alef" else (".linit", ".lmedi") if _shape == "lam" else ()):
        add(nm(_u) + _e, _u if not _e else None, form(_u, _e), (_shape, _e))


def bare(name, P):
    """The letter without its signs: what its side spaces are measured on."""
    k = K(P)
    if name not in BARE:
        return LETTERS[name][1](P)[0]
    shape, e = BARE[name]; r, l = FORM[e]
    return ((sg.alef_after_lam(k) if shape == "alef" else sg.lam_before_alef(k, r)) if e in (".lig", ".linit", ".lmedi") else SHAPES[shape](k, r, l)).st


def zone(name, P):
    """Where the eye reads the side of a letter: from a little under the line to just above the teeth."""
    return (-P.xh * 0.25, P.xh * 0.75), 1.0


def kern_group(name):
    """Letters that share a shape kern alike, apart from those with something under the line."""
    if name not in BARE or BARE[name][1] in (".medi", ".lig", ".linit", ".lmedi"):
        return None
    if name in WIDE:
        return name if name.split(".")[0] in OWN_KERN else None
    shape, e = BARE[name]; text = sg.LETTER[int(name[1:].lstrip("ni").split(".")[0], 16)][1]
    return shape + e + ("+" if "b:" in text or ("i:" in text and e == ".init") else "")


GROUPS, WIDE = {}, set()
OWN_KERN = {f"uni{u:04X}" for u in (0x622, 0x623, 0x624, 0x625, 0x629, 0x62B, 0x62A, 0x630, 0x632, 0x688, 0x691, 0x698)}      # common letters under a wide sign: kerned one by one
KERN_TO = ("alef", "alef")                                # the gap between two alefs is the one to match
METRICS = (1150, -600)                                     # taller lines than Latin: vowel marks stand above and below


def height(P): return P.xh


def joining_rules():
    """Joining forms, then lam with alef."""
    has = lambda e: [n[:-len(e)] for n in LETTERS if n.endswith(e)]; L = []
    for tag in ("init", "medi", "fina"):
        L += [f"feature {tag} {{"] + [f" sub {n} by {n}.{tag};" for n in has("." + tag)] + [f"}} {tag};"]
    lams, alefs = has(".lmedi"), has(".lig"); L.append("lookup LAM {")
    L += [f" sub {n}.init by {n}.linit;\n sub {n}.medi by {n}.lmedi;" for n in lams] + ["} LAM;", "lookup ALEF {"] + [f" sub {n}.fina by {n}.lig;" for n in alefs] + ["} ALEF;"]
    L += ["feature rlig {", " lookupflag IgnoreMarks;", f" sub [{' '.join(f'{n}.init {n}.medi' for n in lams)}]' lookup LAM [{' '.join(n + '.fina' for n in alefs)}]' lookup ALEF;", "} rlig;"]
    return "\n".join(L) + "\n"


def mark_code(at, box, P):
    """GPOS: marks above and below, each further mark stacked on the one before."""
    gap = P.xh * 0.055; pt = lambda x, y: f"<anchor {round(x)} {round(y)}>"; L = []; cls = {}
    for n, (_, c, _) in MARKS.items():
        cls.setdefault(c, []).append(n); L.append(f"markClass {n} {pt(0, 0)} @{c};")
    L.append("feature mark {\n lookup MARKS {")
    L += [f"  pos base {n} " + " ".join(f"{pt(*(a[c] if c in a else (a['top'][0], 0)))} mark @{c}" for c in cls) + ";" for n, a in at.items()]
    L.append(" } MARKS;\n} mark;\nfeature mkmk {")
    for c, names in cls.items():
        L.append(f" lookup STACK_{c} {{\n  lookupflag MarkAttachmentType [{' '.join(names)}];")
        L += [f"  pos mark {n} {pt(0, 0 if c == 'over' else box[n][3] + gap if c == 'top' else box[n][1] - gap)} mark @{c};" for n in names] + [f" }} STACK_{c};"]
    return "\n".join(L + ["} mkmk;"]) + "\n"


# ---------------------------------------------------------------- vowel marks
VFN = {}                                                   # the drawing before it is moved to its anchor


def mark(u, c, fn):
    def draw(P):
        k = K(P); st = fn(k); b = ink(k, st)
        return sg._shift(st, -(b[0] + b[2]) / 2, -(b[3] if c == "bot" else b[1]))
    MARKS[nm(u)] = (u, c, draw); VFN[u] = fn


def pair(k, st, dy):
    """Two of the same, one above the other."""
    return st + sg._shift([_copy(s) for s in st], 0, dy)


def _copy(s):
    import skia
    from skeleton import S, Dot
    if isinstance(s, Dot):
        return Dot(s.x, s.y, s.r)
    q = S(0, 0); q.p = skia.Path(s.p); q.wf = s.wf
    return q


def double(k): return sg.sw(k) + k.P.xh * 0.068 - 0.40 * k.more
def shadda(k):
    from skeleton import S
    a = 13 * sg.e(k) + 0.3 * k.more; h = 15 * sg.e(k)
    return thin(k, [S(-a, h).C(-a, -h * 0.25, 0, -h * 0.25, 0, h * 0.8), S(0, h * 0.8).C(0, -h * 0.25, a, -h * 0.25, a, h)])


for _u, _c, _f in ((0x64B, "top", lambda k: pair(k, SIGNS["fatha"](k), double(k))), (0x64C, "top", lambda k: SIGNS["damma"](k) + sg._shift(SIGNS["damma"](k), 24 * sg.e(k) + 0.5 * k.more, 0)),
                   (0x64D, "bot", lambda k: pair(k, SIGNS["fatha"](k), double(k))), (0x64E, "top", SIGNS["fatha"]), (0x64F, "top", SIGNS["damma"]), (0x650, "bot", SIGNS["fatha"]), (0x651, "top", shadda),
                   (0x652, "top", SIGNS["ring"]), (0x653, "top", SIGNS["madda"]), (0x654, "top", SIGNS["hamza"]), (0x655, "bot", SIGNS["hamza"]), (0x656, "bot", SIGNS["small alef"]), (0x670, "top", SIGNS["small alef"])):
    mark(_u, _c, _f)


def tatweel(P):
    from skeleton import S
    k = K(P); w = k.u * 0.5
    return [S(0, k.b).L(w, k.b)], dict(xl=0, xr=w, top=(w / 2, k.P.xh * 0.40), bot=(w / 2, -k.P.xh * 0.1))


add("uni0640", 0x640, tatweel)


# ---------------------------------------------------------------- everything else (arabic_more.py)
ALIAS, EMPTY = {}, []                                      # codes that share another code's glyph; codes that show nothing


def ends(k, st, xl=None, xr=None, x=None):
    b = ink(k, st); x = (b[0] + b[2]) / 2 if x is None else x; g = k.P.xh * 0.06
    return st, dict(xl=xl, xr=xr, top=(x, b[3] + g), bot=(x, min(0, b[1]) - g))


def free(fn): return lambda P: (lambda k: ends(k, fn(k)))(K(P))


def figure(d):
    """Digits all take the same width, so columns line up."""
    def fn(P):
        k = K(P); w = (k.u * 0.74 + k.more * 0.35) / 2 + P.w + P.sb * 0.62
        return ends(k, sg.digit(k, d), -w, w, 0)
    return fn


def ready(text):
    def fn(P):
        k = K(P); st, l, r = sg.word(k, text, edges=True)
        return ends(k, st, l, r)
    return fn


def set_marks(marks, stretch):
    def fn(P):
        from skeleton import S
        k = K(P); w = k.u * 0.62; st = [S(0, k.b).L(w, k.b)] if stretch else []; up, low = P.xh * 0.40, -P.xh * 0.1
        for u in marks:
            c, f = sg.VOWELS[u]; q = put(k, sg.centred(k, f(k)), w / 2, up if c == "top" else low, c == "top"); b = ink(k, q); st = st + q
            up, low = (b[3] + P.xh * 0.055, low) if c == "top" else (up, b[1] - P.xh * 0.055)
        return ends(k, st, 0 if stretch else None, w if stretch else None)
    return fn


def on_line(what):
    def fn(P):
        from skeleton import S
        k = K(P); w = k.u * 0.70 + k.more; st = [S(0, k.b).L(w, k.b)]
        if what == "waw":
            q = letter(k, 0x648, False, False)[1]; b = ink(k, q); st += sg._shift(q, w / 2 - (b[0] + b[2]) / 2, 0)
        elif what == "hamza":
            st += put(k, sg.centred(k, thin(k, sg.hamza_at(k, 0, 0, 34 * sg.e(k) + 0.6 * k.more), 1.1)), w / 2, -P.xh * 0.08)
        else:
            st += put(k, SIGNS[what](k), w / 2, -P.xh * 0.10, False)
        return ends(k, st, 0, w)
    return fn


def tail(P):
    from skeleton import S
    k = K(P); c, h = k.u * 0.40, P.xh * 0.40; w = k.u * 0.62
    return ends(k, [S(w, k.b).L(c, k.b).arc(c, k.b + h * 0.92, c, h * 0.92, -90, -180, 2.2).L(0, k.b + h)], None, w)


import arabic_more                                          # noqa: E402

sg.VOWELS.update({u: (c, VFN[u]) for _, (u, c, _) in MARKS.items() if c in ("top", "bot")})
arabic_more.register(sys.modules[__name__])
sg.VOWELS.update({u: (c, VFN[u]) for _, (u, c, _) in MARKS.items() if c in ("top", "bot")})


def finish(path, woff2):
    """Codes that share a glyph, and codes that show nothing."""
    import os
    from fontTools.ttLib import TTFont
    f = TTFont(path)
    from fontTools.ttLib.tables._g_l_y_f import Glyph
    g = Glyph(); g.numberOfContours = 0; order = f.getGlyphOrder() + ["empty"]; f["glyf"].glyphs["empty"] = g; f["gvar"].variations["empty"] = []; f["hmtx"].metrics["empty"] = (0, 0); f.setGlyphOrder(order); f["glyf"].glyphOrder = order
    if "HVAR" in f and f["HVAR"].table.AdvWidthMap is not None:
        f["HVAR"].table.AdvWidthMap.mapping["empty"] = 0xFFFFFFFF
    for t in f["cmap"].tables:
        t.cmap.update({u: n for u, n in [*ALIAS.items(), *((u, "empty") for u in EMPTY)] if u < 0x10000 or t.format == 12})
    f["maxp"].recalc(f); f["OS/2"].recalcUnicodeRanges(f); f["OS/2"].recalcAvgCharWidth(f); f.save(path); f["post"].formatType = 3.0; f.flavor = "woff2"; f.save(woff2)
    return os.path.getsize(woff2)


FEATURES = joining_rules()

ACCEPTED = {"small knobs drawn on purpose": ["uni0876", "uni0876.fina", "uni0876.lig", "uni0879", "uni06DD", "u10ED0"], "where two strokes meet, inside a small phrase": ["uniFBC3", "uniFBC5",
            "uniFBC6", "uniFBC7", "uniFBC8", "uniFBC9", "uniFBCA", "uniFBCC", "uniFBCD", "uniFBCE", "uniFBCF", "uniFBD1", "uniFBD2", "uniFD40", "uniFD44", "uniFD46", "uniFD47", "uniFD48", "uniFD49",
            "uniFD4A", "uniFD4C", "uniFD4D", "uniFD4F", "uniFD90", "uniFD91", "uniFDC8", "uniFDCB", "uniFDCC", "uniFDCD", "uniFDCE", "uniFDCF", "uniFDFB", "uniFDFE", "uniFDFF", "u10ED1", "u10ED2",
            "u10ED3", "u10ED6", "uni0898", "uni08DA", "uni08DB", "uni08DD", "uni08DF", "uni0899", "uni089A", "u10EFD"], "where two strokes meet": ["uni06C1.medi", "uni06C2.medi", "uni06C5",
            "uni06C5.fina", "uni0874.fina", "uni0875.fina", "uni0877.lig", "uni087D.fina", "uni0880.fina", "uni0881.lig", "uni088E", "uni08AA", "uni08AA.fina", "uni08AC", "uni08AC.fina", "uni060F",
            "uni0890", "uni08C9", "u10ECA", "u10E60", "u10E6E", "u10E71", "u10E76", "uni0662", "uni0663", "uni0666", "u1EE82", "u1EE87", "u1EE97", "uni0883", "uni0612", "uni06D9", "uni06DA",
            "uni06E1", "uni08CA", "uni08E5", "uni08EC", "uni08FB", "uni08FC", "uni08EF", "u10EF2"]}      # looked at zoomed in (qa_zoom.py)
