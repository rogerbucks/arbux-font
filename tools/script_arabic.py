"""Arabic: every character of the Arabic script, from about thirty shapes (arabic_shapes.py) and their signs (arabic_signs.py).

Which shape and which signs a letter has comes from docs/scripts/arabic.txt, written before anything was drawn. Letters join: each has up
to four forms, chosen by the font as you type. Joined edges meet exactly, at every weight and size.
"""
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
    shape, e = BARE[name]; text = sg.LETTER[int(name[1:].lstrip("ni").split(".")[0], 16)][1]
    return shape + e + ("+" if "b:" in text or ("i:" in text and e == ".init") else "")


GROUPS = {}


def height(P): return P.xh


def features():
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
    L += [f"  pos base {n} " + " ".join(f"{pt(*a[c])} mark @{c}" for c in cls) + ";" for n, a in at.items()]
    L.append(" } MARKS;\n} mark;\nfeature mkmk {")
    for c, names in cls.items():
        L.append(f" lookup STACK_{c} {{\n  lookupflag MarkAttachmentType [{' '.join(names)}];")
        L += [f"  pos mark {n} {pt(0, box[n][3] + gap if c == 'top' else box[n][1] - gap)} mark @{c};" for n in names] + [f" }} STACK_{c};"]
    return "\n".join(L + ["} mkmk;"]) + "\n"


# ---------------------------------------------------------------- vowel marks
def mark(u, c, fn):
    def draw(P):
        k = K(P); st = fn(k); b = ink(k, st)
        return sg._shift(st, -(b[0] + b[2]) / 2, -(b[1] if c == "top" else b[3]))
    MARKS[nm(u)] = (u, c, draw)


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


def double(k): return sg.sw(k) + k.P.xh * 0.075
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
FEATURES = features()
