"""OpenType layout: stylistic sets, ligatures, figures, fractions and case-sensitive punctuation.

Alternate glyphs are unencoded entries in glyphs.G (Unicode None); every builder skips them in the
character map and reaches them through the GSUB code from gsub_fea().

  ss01  Dyslexia-friendly letters: b and d are no longer mirror images (d ends in a tail like l; q always has its foot,
        so p and q differ anyway), so they can't be told apart only by direction.
  ss02  The printed, two-level a. The ordinary a is the handwritten one with a small tail (Roger, 2026-12-29).
  ss03  Show hidden characters: invisible spaces, joiners, direction marks, tags and variation selectors, which can
        carry text that people can't see but an AI reads, show as a small frame with a dot. Never on by default: some
        scripts and emoji need these characters to stay out of sight.
  dlig  fi fl, opt-in (the f's hook runs into the i or l). Not on by default: in fi the i loses its dot,
        and Arbux keeps every letter recognisable on its own.
  tnum  Tabular figures (one width, the same at every weight) for columns of numbers; pnum restores proportional figures.
  sups subs sinf numr dnom frac   Superior / inferior figures and automatic fractions (1/2 -> ½ style).
  zero  A zero with a slash (Sans; the zero of Mono always has one), and locl, letters that one language draws its own way: local_forms.py.
  case  Hyphens, dashes, brackets, guillemets and bullets raised to sit centred on capitals.

Imported at the end of glyphs.py, after extras.py.
"""
import copy
import unicodedata
import accents
import extras
import more_letters
from accents import name_of
from glyphs import G
from skeleton import Dot, S

FIG = extras.FIG
KERN_LIKE = {}          # alternate glyph -> glyph whose kerning class it joins
TNUM = {}               # tabular figure -> proportional figure
SETS = {"ss01": {}, "ss02": {}}
TAILED = set()          # a and its accented letters, Latin and Cyrillic: they end in a small tail. Small copies in other characters don't
CASE = {}


def _sig(strokes):
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(("d", round(s.x, 1), round(s.y, 1), round(s.r, 1)))
        else:
            out.append(tuple(round(v, 1) for pt in s.p.getPoints(s.p.countPoints()) for v in (pt.x(), pt.y())))
    return tuple(out)


def _variant(fn, over):
    def alt(P):
        p2 = copy.copy(P); p2.__dict__.update(over)
        return fn(p2)
    return alt


def _upright_only(fn, alt):
    """ss02 leaves the italics alone: they never had the printed a, and the extra shapes would make their files 4% larger."""
    return lambda P: (fn if getattr(P, "lean", False) else alt)(P)


def _probe():
    """A representative parameter set for finding which glyphs an option changes."""
    from glyphs import P
    return P(W=66, nw=364, capw=418, xh=560, n=1.95, arch_ya=0.55, arch_t0=180, zero="plain")


ALT_OPTIONS = {"ss01": dict(spurs=True), "ss02": dict(a_form="double")}
TAIL_TOO = ("a", "uni0430", "uniFF41", "ordfeminine")      # ª keeps the tail, or it would read as º


def _own_a(name, fn, tail):
    """The a a character shows unless its drawing asks for a form of its own: with a tail for the letter; plain for small copies, which
    have no room for a tail (ⓐ ℀); printed for upright æ, which would read as œ."""
    ae = name != "a" and any(c in unicodedata.normalize("NFKD", chr(G[name][0])) for c in "æӕ") or name == "uni1DD4"

    def own(P):
        if P.a_form != "auto":
            return fn(P)
        p2 = copy.copy(P); p2.a_form = "tail" if tail else "double" if ae and not getattr(P, "lean", False) else "single"
        return fn(p2)
    return own


def tailed(name, lean=False):
    """Does this glyph end in the small tail? In italic also under ss02, which changes upright letters only."""
    base = name.split(".")[0]
    return base in TAILED and (lean or name == base)


def _set_a():
    p = _probe(); one, two = copy.copy(p), copy.copy(p); one.a_form, two.a_form = "single", "double"
    changed = []
    for n in [n for n, (u, f) in G.items() if u is not None]:
        try:
            if _sig(G[n][1](one)[0]) != _sig(G[n][1](two)[0]):
                changed.append(n)
        except Exception:
            continue
    for n in sorted(changed, key=lambda n: n in accents.COMPOSITE):
        tail = n in TAIL_TOO or accents.COMPOSITE.get(n) in TAILED
        if tail:
            TAILED.add(n)
        G[n] = (G[n][0], _own_a(n, G[n][1], tail))


FOOTED = ("q", "uni051B", "uniFF51", "u107A5")            # q ԛ ｑ 𐞥 flick up from a sharp point (Roger, 2026-12-29)


STEMMED = ("uni024B", "uni0239", "uni02A0", "uniA757", "uniA759", "uni24E0", "uni24AC", "u1DF34", "u1DFDF", "u1DFFD")      # and these take a q with a straight stem


def _set_q():
    """The foot belongs to a whole letter q. Letters that add a hook or a stroke to its stem (ɋ ꝗ ʠ), and small copies (ⓠ), keep the stem straight."""
    def own(fn, form):
        def draw(P):
            if P.q_form != "auto":
                return fn(P)
            p2 = copy.copy(P); p2.q_form = form
            return fn(p2)
        return draw
    for n in FOOTED + STEMMED:
        G[n] = (G[n][0], own(G[n][1], "foot" if n in FOOTED else "plain"))


def _make_sets():
    p = _probe()
    names = [n for n, (u, f) in G.items() if u is not None]
    for tag, over in ALT_OPTIONS.items():
        p2 = copy.copy(p); p2.__dict__.update(over)
        changed = []
        for n in names if tag != "ss02" else [n for n in names if n in TAILED]:            # small copies (ⓐ ℀) stay as they are
            uni, fn = G[n]
            try:
                if _sig(fn(p)[0]) != _sig(fn(p2)[0]):
                    changed.append(n)
            except Exception:
                continue
        # bases first, so composites can sit on their alternate base
        changed.sort(key=lambda n: n in accents.COMPOSITE)
        for n in changed:
            alt = f"{n}.{tag}"
            G[alt] = (None, _upright_only(G[n][1], _variant(G[n][1], over)) if tag == "ss02" else _variant(G[n][1], over))
            SETS[tag][n] = alt
            base = accents.COMPOSITE.get(n)
            if base is not None and base in SETS[tag]:
                accents.COMPOSITE[alt] = SETS[tag][base]
                if n in accents.BELOW_ONLY:
                    accents.BELOW_ONLY.add(alt)
            else:
                accents.SPECIAL.add(alt)
            KERN_LIKE[alt] = accents.COMPOSITE.get(n, n)


def _tnum():
    for f in FIG:
        n = f + ".tnum"
        G[n] = (None, G[f][1])
        TNUM[n] = f


def _shifted(fn, dy):
    def g(P):
        st, ls, rs = fn(P)
        return accents._shift(st, 0, dy(P)), ls, rs
    return g


CASE_SHIFT = {
    "hyphen": lambda P: (P.cap - P.xh) / 2, "endash": lambda P: (P.cap - P.xh) / 2, "emdash": lambda P: (P.cap - P.xh) / 2,
    "guillemotleft": lambda P: (P.cap - P.xh) / 2, "guillemotright": lambda P: (P.cap - P.xh) / 2,
    "guilsinglleft": lambda P: (P.cap - P.xh) / 2, "guilsinglright": lambda P: (P.cap - P.xh) / 2,
    "bullet": lambda P: (P.cap - P.xh) / 2, "periodcentered": lambda P: (P.cap - P.xh) / 2,
    "parenleft": lambda P: P.cap * 0.08, "parenright": lambda P: P.cap * 0.08,
    "bracketleft": lambda P: P.cap * 0.08, "bracketright": lambda P: P.cap * 0.08,
    "braceleft": lambda P: P.cap * 0.08, "braceright": lambda P: P.cap * 0.08,
    "multiply": lambda P: (P.cap - P.xh) / 2, "plus": lambda P: (P.cap - P.xh) / 2, "minus": lambda P: (P.cap - P.xh) / 2,
    "equal": lambda P: (P.cap - P.xh) / 2, "less": lambda P: (P.cap - P.xh) / 2, "greater": lambda P: (P.cap - P.xh) / 2,
}


def _case():
    for n, dy in CASE_SHIFT.items():
        if n not in G:
            continue
        alt = n + ".case"
        G[alt] = (None, _shifted(G[n][1], dy))
        CASE[n] = alt
        accents.COMPOSITE[alt] = n          # same horizontal metrics and kerning as the original
        accents.BELOW_ONLY.add(alt)


_set_a()
_set_q()
_make_sets()
_tnum()
_case()


# ---------------------------------------------------------------- hidden characters, and the mark ss03 shows for them
# Characters the fonts hold only so that ss03 can show them. Left out on purpose: the Hangul fillers, which Korean fonts need.
SELECTORS_AND_TAGS = [0x61C, *range(0xFE00, 0xFE10), 0xFEFF, 0xE0001, *range(0xE0020, 0xE0080), *range(0xE0100, 0xE01F0)]
HIDDEN_MARK = "hidden"


def _hidden_mark(P):
    w, r = P.nw * 0.90, P.cap * 0.095
    return [S(w * 0.6, 0).L(0, 0).L(0, P.cap).L(w, P.cap).L(w, 0).L(w * 0.4, 0), Dot(w / 2, P.cap / 2, r)], "S", "S"


G[HIDDEN_MARK] = (None, _hidden_mark)
extras.WSCALE[HIDDEN_MARK] = 0.62
G["uni00AD"] = (0xAD, G["hyphen"][1])          # its own glyph, so that ss03 can tell it from a real hyphen
accents.COMPOSITE["uni00AD"] = "hyphen"; accents.BELOW_ONLY.add("uni00AD")


import local_forms  # noqa: E402  (letters that one language draws its own way, and the slashed zero)
KERN_LIKE.update(local_forms.LIKE)


def small_forms(kind):
    """[(glyph, its raised or lowered form)] for letters and signs; figures have forms of their own."""
    out = {}
    for u in (*range(0x2B0, 0x2E5), *range(0x1D2C, 0x1D6B), *range(0x1D9B, 0x1DC0), *range(0x2070, 0x209D), *range(0x2C7C, 0x2C7E), *range(0xA7F2, 0xA7FA)):
        d = unicodedata.decomposition(chr(u)).split()
        if len(d) == 2 and d[0] == kind and not chr(int(d[1], 16)).isdigit(): out.setdefault(int(d[1], 16), u)
    if kind == "<super>": out.setdefault(0x2D, 0x207B)
    else: out.setdefault(0x2D, 0x208B)
    plain = {u: n for n, (u, _) in extras.G.items() if u is not None}
    return [(plain[a], plain[b]) for a, b in sorted(out.items()) if a in plain and b in plain]


def gsub_fea(glyph_names, mono=False):
    """GSUB feature code for a font that holds glyph_names (alternates missing from a font are skipped)."""
    have = set(glyph_names)
    joins = not mono and {"uniFB01", "uniFB02", "f", "i", "l"} <= have
    latin, cyrillic = local_forms.languages(have, joins)
    L = ["languagesystem DFLT dflt;", "languagesystem latn dflt;", *latin, "languagesystem grek dflt;", "languagesystem cyrl dflt;", *cyrillic, ""]
    L += local_forms.fea(have)

    def single(tag, pairs, name):
        pairs = [(a, b) for a, b in pairs if a in have and b in have]
        if not pairs:
            return
        L.append(f"feature {tag} {{")
        if name:
            L.append(f'  featureNames {{ name "{name}"; }};')
        for a, b in pairs:
            L.append(f"  sub {a} by {b};")
        L.append(f"}} {tag};")

    single("ss01", SETS["ss01"].items(), "Dyslexia-friendly b d p q")
    single("ss02", SETS["ss02"].items(), "Printed a, with two levels")
    single("ss03", [(n, HIDDEN_MARK) for n in ("uni00AD", *sorted(ZERO_WIDTH))], "Show hidden characters")
    if joins:
        # opt-in only (dlig): in fi the hook replaces the i's dot, and single letters must stay recognisable
        # not fi in Turkish and Azeri, where i without its dot is another letter
        both = "  sub f i by uniFB01; sub f l by uniFB02;"
        L += ["feature dlig {", *(f"  script {t}; language dflt;{both}" for t in ("DFLT", "grek", "cyrl", "latn")),
              *(f"  language {x[-4:-1]}" + (" exclude_dflt; sub f l by uniFB02;" if x[-4:-1] in ("TRK", "AZE") else ";") for x in latin), "} dlig;"]
    if not mono:
        single("tnum", [(b, a) for a, b in TNUM.items()] + [("zero.slash", "zero.slash.tnum")], None)
        single("pnum", list(TNUM.items()) + [("zero.slash.tnum", "zero.slash")], None)
    sups = [(f, s) for f, s in zip(FIG, extras.SUP_NAMES)]
    subs = [(f, s) for f, s in zip(FIG, extras.SUB_NAMES)]
    dnom = [(f, s) for f, s in zip(FIG, extras.DNOM_NAMES)]
    # Every raised or lowered letter and sign that Unicode has, so that 21st and xⁿ⁺¹ come out whole (Roger, 2026-12-31, "Connect all the raised letters too")
    raised, lowered = small_forms("<super>"), small_forms("<sub>")
    single("sups", sups + raised, None)
    single("subs", subs + lowered, None)
    single("sinf", subs + lowered, None)
    single("numr", sups, None)
    single("dnom", dnom, None)
    if all(f in have for f in FIG) and all(n in have for n in extras.SUP_NAMES + extras.DNOM_NAMES) and "fraction" in have:
        figs = " ".join(FIG)
        L += [f"@FIG = [{figs}];", f"@NUMR = [{' '.join(extras.SUP_NAMES)}];", f"@DNOM = [{' '.join(extras.DNOM_NAMES)}];",
              "lookup FRAC_NUMR { sub @FIG by @NUMR; } FRAC_NUMR;",
              "lookup FRAC_DNOM { sub @NUMR by @DNOM; } FRAC_DNOM;",
              "feature frac {",
              "  lookup FRAC_NUMR;",
              "  sub slash by fraction;",
              "  sub [fraction @DNOM] @NUMR' lookup FRAC_DNOM;",
              "} frac;"]
    single("case", CASE.items(), None)
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- spaces (empty glyphs with their own widths)
# width(space, metrics) in font units; metrics are the reference metrics {glyph: (advance, lsb, width)}.
SPACES = {
    name_of(0x2002): (0x2002, lambda sp, mt: 500),                  # en space
    name_of(0x2003): (0x2003, lambda sp, mt: 1000),                 # em space
    name_of(0x2004): (0x2004, lambda sp, mt: 333),                  # three-per-em
    name_of(0x2005): (0x2005, lambda sp, mt: 250),                  # four-per-em
    name_of(0x2006): (0x2006, lambda sp, mt: 167),                  # six-per-em
    name_of(0x2007): (0x2007, lambda sp, mt: mt["zero.tnum"][0]),   # figure space: one tabular figure
    name_of(0x2008): (0x2008, lambda sp, mt: mt["period"][0]),      # punctuation space
    name_of(0x2009): (0x2009, lambda sp, mt: 200),                  # thin space
    name_of(0x205F): (0x205F, lambda sp, mt: 222),                  # medium mathematical space (4/18 em)
    name_of(0x200A): (0x200A, lambda sp, mt: 100),                  # hair space
    name_of(0x200B): (0x200B, lambda sp, mt: 0),                    # zero width space
    name_of(0x2060): (0x2060, lambda sp, mt: 0),                    # word joiner
    name_of(0x3000): (0x3000, lambda sp, mt: 1000),                 # full-width space
    name_of(0x1D159): (0x1D159, lambda sp, mt: 300),                # an invisible note head
    **{name_of(u): (u, lambda sp, mt: 0) for u in range(0x1D173, 0x1D17B)},      # where beams, ties, slurs and phrases begin and end
}
ZERO_WIDTH = {name_of(u) for u in (0x200B, 0x2060, *range(0x1D173, 0x1D17B))}
# code points that share an existing glyph (set in build_var.finalize)
SHARED = {0xA0: "space", 0x202F: "space", 0x2010: "hyphen", 0x2011: "hyphen", 0x2012: "endash"}
SHARED.update(more_letters.SHARE)
SHARED.update({u: name_of(0x200B) for u in SELECTORS_AND_TAGS})
