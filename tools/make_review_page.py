"""The review page: every character of every Arbux font on one page, where Roger flags what to change before a release.

    python3 tools/previews.py get                # the preview fonts of the overseas scripts, into preview/
    python3 tools/make_review_page.py            # everything goes in build/review/; about 5 minutes
    python3 tools/make_review_page.py --main     # only the main fonts and the page; keeps the overseas files that are there

The page needs the db capability: a flag is a document in the collection "marks" (docs/releases.md, "The review page").
Which characters a font has is read from the font itself, so nothing can be left out by hand.
"""
import argparse, array, base64, collections, glob, json, multiprocessing, os, re, shutil, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from fontTools import unicodedata as ucd
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
import build_script as bs
import make_gallery as gallery
import make_letter_picker as picker
import webfonts
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = f"{ROOT}/build/review"
PARTS = f"{ROOT}/build/review-parts"             # each script by itself, before several small ones share a file

# key, name, the web fonts it is made of (upright, italic)
FAMILIES = [("sans", "Sans", "variable/ArbuxSans", True), ("narrow", "Narrow", "variable/ArbuxNarrow", True), ("easy", "Easy Read", "variable/ArbuxEasyRead", True),
            ("mono", "Mono", "variable/ArbuxMono", True), ("joined", "Joined", "variable/ArbuxJoined", False), ("math", "Math", "static/ArbuxMath-Regular", False),
            ("micro", "Micro", "static/ArbuxMicro-Regular", False)]
GROUPS = ["Everyday", "Greek and Cyrillic", "Symbols", "Rare letters", "Emoji in colour"]
WEB = {"Music": "Music", "Tiles": "Tiles and cards", "Chess": "Chess", "Computers": "Old computers", "Counting": "Counting signs", "Alchemy": "Alchemy", "FullWidth": "Full-width letters"}
EMOJI = {"smileys": "Smileys", "people": "People", "nature": "Animals and nature", "food": "Food and drink", "travel": "Travel and places", "activities": "Activities",
         "objects": "Objects", "symbols": "Signs", "flags": "Flags"}
COLOUR = (("colour.woff2", "400"), ("colour-weights.woff2", "200 399"), ("colour-weights.woff2", "401 800"))      # Regular has a file of its own, as in web/arbux.css
EVERYDAY = {"Capitals": "Capitals", "Small letters": "Small letters", "Figures": "Figures", "Punctuation and signs": "Punctuation", "Symbols": "Everyday signs",
            "Accented letters": "Accented letters", "Other letters": "Other letters"}
SHAPES = {"ss01": "Clearer b d p q (ss01)", "ss02": "Printed a (ss02)", "zero": "Slashed zero", "case": "Beside capitals", "tnum": "Figures of one width", "pnum": "Figures of their own width",
          "sups": "Raised", "subs": "Lowered", "sinf": "In formulas", "numr": "Top of a fraction", "dnom": "Bottom of a fraction", "dlig": "Joined signs"}
SHOWN = {0x605, 0x6DD, 0x8E2, 0x61C, *range(0x600, 0x605), *range(0x1BCA0, 0x1BCA4), *range(0x13430, 0x13440), 0x180E}      # called controls or shared by scripts, but drawn
LANGUAGES = {"ROM ": ("ro", "Romanian"), "MOL ": ("ro-MD", "Moldovan"), "CAT ": ("ca", "Catalan"), "NLD ": ("nl", "Dutch"), "TRK ": ("tr", "Turkish"), "AZE ": ("az", "Azerbaijani"), "BGR ": ("bg", "Bulgarian")}
IN_CONTEXT = {"CAT ": ["l·l", "L·L"], "NLD ": ["íj́", "ÍJ́"]}       # shapes that change only next to another letter


def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
def css_range(cps): return ",".join(f"U+{a:X}" if a == b else f"U+{a:X}-{b:X}" for a, b in gallery.ranges(sorted(cps)))


def files():
    """{family: {"": [(file on the page, source, code points)], "i": [...]}}. Copies the fonts."""
    out = {}
    for key, _, stem, slanted in FAMILIES:
        out[key] = {}
        for slope in ("", "i") if slanted else ("",):
            found = [stem + ".woff2"] if stem[0] == "/" else sorted(p for p in glob.glob(f"{glob.escape(f'{ROOT}/fonts/{stem}')}*.woff2") if ("-Italic" in os.path.basename(p)) == bool(slope))
            out[key][slope] = []
            for p in found:
                part = re.sub(r"\[.*", "", os.path.basename(p)[len(os.path.basename(stem)):-6]).replace("-Italic", "").strip("-")
                name = "fonts/" + "-".join(x for x in (key, slope, part.lower()) if x) + ".woff2"
                shutil.copy(p, f"{OUT}/{name}"); out[key][slope].append((name, p, part, set(TTFont(p, lazy=True).getBestCmap())))
    return out


def faces(made):
    """@font-face rules. A group file only claims what the everyday file lacks or what web/arbux.css would take from it: the later rule wins."""
    css = []
    for key, slopes in made.items():
        for slope, parts in slopes.items():
            for name, _, part, cps in sorted(parts, key=lambda x: x[2] != ""):
                css.append(f"@font-face{{font-family:R-{key}{slope};src:url({name}) format('woff2');font-weight:200 800;font-display:block;unicode-range:{css_range(cps)}}}")
    colour = "\n".join(f"@font-face{{font-family:R-colour;src:url(fonts/{f}) format('woff2');font-weight:{w};font-display:block}}" for f, w in COLOUR)
    return "\n".join(css) + "\n" + colour + "\n@font-face{font-family:Page;src:url(fonts/sans.woff2) format('woff2');font-weight:200 800;font-display:swap}\n"


def heading(u):
    """A heading for a character of the wide sets: its Unicode block, in plain words."""
    b = re.sub(r"[- ]?\b(Supplement(al)?|Extended|Extensions?|Additional|Miscellaneous)\b([- ][A-I]\b)?|-[A-I]\b", " ", ucd.block(chr(u)))
    return re.sub(r"\s+", " ", b).strip().capitalize().replace("cjk", "Chinese and Japanese").replace("Cjk", "Chinese and Japanese").replace("Ipa", "IPA").replace("greek", "Greek").replace("latin", "Latin")


def place(u, part):
    """(group, set, heading) of a character of the main fonts, or None when nothing can be seen or shown."""
    ch = chr(u); cat = unicodedata.category(ch)
    if part == "" and (cat[0] in "ZC" or gallery.unseen(u) or u in webfonts.HIDDEN): return "Everyday", "Spaces and hidden", "Spaces" if cat == "Zs" else "Hidden characters"
    if part == "": 
        if cat[0] == "M": return "Everyday", "Accents alone", ""
        kind = picker.set_of(ch); return "Everyday", EVERYDAY.get(kind, "Other letters"), ""
    if part in ("Greek", "Cyrillic"): return "Greek and Cyrillic", part, ""
    if part in WEB: return "Symbols", WEB[part], ucd.block(ch).capitalize()
    if part == "Symbols" : return "Symbols", "Common symbols", heading(u)
    if part == "MoreSymbols":
        h = ucd.block(ch)
        kind = ("Arrows" if "Arrow" in h else "Maths alphabets" if "Alphanumeric" in h and "Math" in h else "Maths signs" if "Math" in h else "Letters and numbers in shapes" if "Enclosed" in h or h == "Number Forms"
                else "Lines and shapes" if h in ("Box Drawing", "Block Elements", "Geometric Shapes", "Geometric Shapes Extended", "Braille Patterns") else "Pictures" if "Pict" in h or "Emoticons" in h or "Transport" in h or "Dingbat" in h
                else "Other symbols")
        return "Symbols", kind, heading(u)
    if cat[0] == "M": return "Rare letters", "Rare accents alone", heading(u)
    s = ucd.script(ch)
    return "Rare letters", {"Latn": "Rare Latin and phonetics", "Grek": "Ancient Greek", "Cyrl": "Historic Cyrillic"}.get(s, "Other rare signs"), heading(u)


def name_of(u):
    ch = chr(u)
    try: unicodedata.name(ch); return picker.plain_name(ch)
    except ValueError: pass
    alias = {0x0: "null", 0xD: "carriage return", 0xAD: "soft hyphen"}.get(u); return alias or f"new in Unicode, {ucd.block(ch).lower()}"


def main_sets(made):
    """The sets of the main fonts: [group, name, [[heading, [[text, name, search words]]]]], and the characters of each family."""
    have = {k: set().union(*(cps for *_, cps in s[""])) for k, s in made.items()}
    where = {}
    for key in have:                                        # Sans decides; the other families add what it lacks
        for _, _, part, cps in sorted(made[key][""], key=lambda x: x[2] == ""):       # a group's own file comes first, as in arbux.css
            for u in cps: where.setdefault(u, "" if u in webfonts.EVERYDAY_MARKS else part if key not in ("math", "micro", "joined", "neat", "quick") else "MoreSymbols" if u > 0x2000 else "MoreLetters")
    sets = {}
    for u, part in sorted(where.items()):
        g, s, h = place(u, part); sets.setdefault((g, s), {}).setdefault(h, []).append([chr(u), name_of(u), picker.ALSO.get(chr(u), "")])
    order = ["Capitals", "Small letters", "Figures", "Punctuation", "Everyday signs", "Accented letters", "Other letters", "Accents alone", "Spaces and hidden", "Greek", "Cyrillic", "Common symbols", "Arrows", "Maths signs",
             "Maths alphabets", "Lines and shapes", "Letters and numbers in shapes", "Pictures", "Other symbols", *WEB.values()]
    rank = lambda k: (GROUPS.index(k[0]), order.index(k[1]) if k[1] in order else 99)
    return [[g, s, [[h, items] for h, items in sets[g, s].items()]] for g, s in sorted(sets, key=rank)], have


def other_shapes(made):
    """Shapes a font holds that no character code reaches: {family: [[heading, [[text, name, "", feature or language]]]]}."""
    out = {}
    for key, slopes in made.items():
        found = collections.OrderedDict((SHAPES[t], {}) for t in SHAPES)
        for _, path, part, _ in sorted(slopes[""], key=lambda x: x[2] != ""):
            f = TTFont(path); back = {}
            for u, g in f.getBestCmap().items(): back.setdefault(g, u)
            if "GSUB" not in f: continue
            t = f["GSUB"].table
            def singles(tag, lookups, say, label):
                for i in lookups:
                    for st in t.LookupList.Lookup[i].SubTable:
                        st = getattr(st, "ExtSubTable", st)
                        if hasattr(st, "mapping"):
                            for a in st.mapping:
                                if a in back: found.setdefault(label, {}).setdefault(chr(back[a]), [chr(back[a]), f"{name_of(back[a])}, {label.lower()}", "", say])
                        elif hasattr(st, "ligatures"):
                            for a, ligs in st.ligatures.items():
                                for l in ligs:
                                    if all(g in back for g in [a, *l.Component]):
                                        text = "".join(chr(back[g]) for g in [a, *l.Component]); found.setdefault(label, {}).setdefault(text, [text, f"{text} joined", "", say])
            for r in t.FeatureList.FeatureRecord:
                if r.FeatureTag in SHAPES: singles(r.FeatureTag, r.Feature.LookupListIndex, r.FeatureTag, SHAPES[r.FeatureTag])
            for s in t.ScriptList.ScriptRecord:
                for l in s.Script.LangSysRecord:
                    lang, label = LANGUAGES[l.LangSysTag]
                    singles("locl", [i for n in l.LangSys.FeatureIndex if t.FeatureList.FeatureRecord[n].FeatureTag == "locl" for i in t.FeatureList.FeatureRecord[n].Feature.LookupListIndex], "lang:" + lang, f"In {label}")
                    for text in IN_CONTEXT.get(l.LangSysTag, ()) if part == "" and key in ("sans", "narrow", "easy", "mono") else ():
                        found.setdefault(f"In {label}", {})[text] = [text, f"{text} in {label}", "", "lang:" + lang]
        sets = [[h, list(d.values())] for h, d in found.items() if d]
        if sets: out[key] = sets
    return out


def emoji_sets():
    """Every emoji, from the list the colour font is built from, then the single characters it adds."""
    font = f"{ROOT}/fonts/colour/ArbuxColour-Regular.woff2"; shutil.copy(font, f"{OUT}/fonts/colour.woff2"); shutil.copy(f"{ROOT}/fonts/colour/ArbuxColour[wght].woff2", f"{OUT}/fonts/colour-weights.woff2")
    sets = {k: [] for k in EMOJI}; seen = set()
    for line in open(f"{HERE}/colour_emoji.txt", encoding="utf8"):
        if line[0] == "#": continue
        cps, group, name = line.rstrip("\n").split(";"); cps = [int(c, 16) for c in cps.split()]; seen.update(cps if len(cps) == 1 else ())
        sets[group].append(["".join(map(chr, cps)), name, ""])
    rest = [u for u in sorted(TTFont(font, lazy=True).getBestCmap()) if u not in seen and unicodedata.category(chr(u))[0] not in "ZCM" and not gallery.unseen(u) and u > 0x7F and not 0x1F3FB <= u <= 0x1F3FF]
    return [["Emoji in colour", EMOJI[k], [["", v]]] for k, v in sets.items()] + [["Emoji in colour", "Tiles, cards and the rest", [["", [[chr(u), name_of(u), ""] for u in rest]]]]]


def strokes(job):
    """The pieces each character of one variable font is made of, for the page's Strokes view: these fonts keep every pen stroke as a shape of
    its own, so the pieces come from the font itself. Each point is written at weights 200, 400 and 800, and the page works out the weights between."""
    name, path = job; f = TTFont(path); chars = {chr(u): g for u, g in f.getBestCmap().items() if g != ".notdef"}
    if "GSUB" in f:
        t = f["GSUB"].table
        for r in t.FeatureList.FeatureRecord:
            if r.FeatureTag not in SHAPES: continue
            for i in r.Feature.LookupListIndex:
                for st in t.LookupList.Lookup[i].SubTable:
                    for a, b in getattr(getattr(st, "ExtSubTable", st), "mapping", {}).items():
                        for ch in [c for c, g in chars.items() if g == a and "|" not in c[1:]]: chars[f"{ch}|{r.FeatureTag}"] = b
    ends, on, points, place = [], bytearray(), array.array("h"), {}; at = {}
    for w in (200, 400, 800):
        full = {a.axisTag: a.defaultValue for a in f["fvar"].axes}; full["wght"] = w; at[w] = instancer.instantiateVariableFont(TTFont(path), full, overlap=instancer.OverlapMode.KEEP_AND_DONT_SET_FLAGS)["glyf"]
    for g in sorted(set(chars.values())):
        xy = [at[w][g].getCoordinates(at[w]) for w in (200, 400, 800)]
        if not len(xy[1][0]): continue
        assert len({(len(c), tuple(e)) for c, e, _ in xy}) == 1, g
        place[g] = len(ends); ends.append([len(on), *(e + 1 for e in xy[1][1])]); on += bytes(b & 1 for b in xy[1][2])
        for i in range(len(xy[1][0])): points.extend(round(v) for c, *_ in xy for v in c[i])
    b64 = lambda b: base64.b64encode(bytes(b)).decode()
    json.dump(dict(chars={c: place[g] for c, g in chars.items() if g in place}, ends=ends, on=b64(on), xy=b64(points.tobytes())), open(f"{OUT}/strokes/{name}.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))


def pairs():
    """The letter pairs to look at inside words: [[heading, [[pair, word, word, word]]]], from tools/review_pairs.txt."""
    out = []; seen = set()
    for n, line in enumerate(open(f"{HERE}/review_pairs.txt", encoding="utf8"), 1):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line[0] == "[" : out.append([line[1:-1], []]); continue
        pair, *words = line.split()
        assert words and all(pair in w for w in words) and pair not in seen, f"review_pairs.txt, line {n}: {line}"
        seen.add(pair); out[-1][1].append([pair, *words])
    return out


def lookalikes():
    """Sets of characters that are easily taken for each other: [[heading, [[characters, text]]]], from tools/review_lookalikes.txt."""
    out = []
    for line in open(f"{HERE}/review_lookalikes.txt", encoding="utf8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"): continue
        if line[0] == "[" and line[-1] == "]" and "\t" not in line: out.append([line[1:-1], []])
        else: out[-1][1].append(line.split("\t"))
    return out


def script(job):
    """One overseas script: its font, its characters, and its line in the list."""
    s, path, name, r = job; region = gallery.place(s)[0]; _, d = gallery.data(s, path, r)
    f = TTFont(path, recalcTimestamp=False); listed = {u for b in d["blocks"] for u, *_ in b[1]}
    more = [[u, name_of(u).capitalize(), ""] for u in sorted(f.getBestCmap()) if u not in listed and u != 0x25CC and u > 0x24F and not gallery.unseen(u) and u not in webfonts.HIDDEN and unicodedata.category(chr(u)) in ("Cf", "Zs") and ucd.script(chr(u)) not in ("Zyyy", "Zinh") or u in SHOWN and u in f.getBestCmap() and u not in listed]
    if more: d["blocks"].append(["Signs that steer the text", more])
    f.flavor = "woff2"; f.save(f"{PARTS}/{s}.woff2")
    keep = {k: d[k] for k in ("lang", "dir", "base", "blocks", "marks")}; keep["down"] = bool(d.get("down"))
    json.dump(keep, open(f"{PARTS}/{s}.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    return dict(key=s, name=name, region="Chinese" if s.startswith("chinese") else region, about=gallery.about(s), count=sum(len(b[1]) for b in d["blocks"]), cmap=gallery.ranges(sorted({u for b in d["blocks"] for u, *_ in b[1]})))


def pack(scripts, limit=1_200_000):
    """Puts the scripts in files of about a megabyte, a large script by itself, and says in the list where each one is: fewer files to publish."""
    shutil.rmtree(f"{OUT}/packs", ignore_errors=True); os.makedirs(f"{OUT}/packs"); packs = [[]]; size = 0
    for c in scripts:
        d = json.load(open(f"{PARTS}/{c['key']}.json", encoding="utf8")); d["font"] = base64.b64encode(open(f"{PARTS}/{c['key']}.woff2", "rb").read()).decode(); text = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        if packs[-1] and size + len(text) > limit: packs.append([]); size = 0
        packs[-1].append(f"{json.dumps(c['key'])}:{text}"); size += len(text); c["pack"] = len(packs)
    for i, p in enumerate(packs, 1): open(f"{OUT}/packs/{i}.json", "w", encoding="utf8").write("{" + ",\n".join(p) + "}")


def main():
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0]); a.add_argument("--main", action="store_true"); a.add_argument("--only", nargs="+", help="for a trial: only these scripts"); a.add_argument("--hand", help="a folder with neat.woff2 and quick.woff2: a trial of the handwriting styles, in place of Joined"); a.add_argument("--label", help="the version to show, such as '0.600 draft'; otherwise the version in the fonts"); a.add_argument("--before", help="a folder with the fonts/ of an earlier page, to compare with"); a = a.parse_args()
    if not a.main: shutil.rmtree(OUT, ignore_errors=True); shutil.rmtree(PARTS, ignore_errors=True)
    shutil.rmtree(f"{OUT}/strokes", ignore_errors=True); os.makedirs(f"{OUT}/strokes")
    os.makedirs(f"{OUT}/fonts", exist_ok=True); os.makedirs(PARTS, exist_ok=True)
    if a.hand: at = [f[0] for f in FAMILIES].index("joined"); FAMILIES[at:at + 1] = [("neat", "Neat", f"{a.hand}/neat", False), ("quick", "Quick", f"{a.hand}/quick", False)]
    made = files(); sets, have = main_sets(made); shapes = other_shapes(made); sets += emoji_sets(); every = set().union(*have.values())
    parts = [(os.path.basename(n)[:-6], p, sorted(c)) for slopes in made.values() for v in slopes.values() for n, p, part, c in sorted(v, key=lambda x: x[2] != "") if "fvar" in TTFont(p, lazy=True)]
    with multiprocessing.get_context("fork").Pool(min(4, os.cpu_count())) as pool: pool.map(strokes, sorted([x[:2] for x in parts], key=lambda x: -os.path.getsize(x[1])), chunksize=1)
    pieces, bundles = {}, {}
    for n, _, c in parts:                                   # fewer files to publish: the small ones of a family together, the two large ones together
        to = re.match(r"[a-z]+(-i(?=-|$))?", n)[0] + ("-more" if "more" in n else ""); pieces[n] = [to, gallery.ranges(c)]; bundles.setdefault(to, []).append(n)
    for to, names in bundles.items():
        text = "{" + ",\n".join(f'"{n}":{open(f"{OUT}/strokes/{n}.json", encoding="utf8").read()}' for n in names) + "}"
        for n in names: os.remove(f"{OUT}/strokes/{n}.json")
        open(f"{OUT}/strokes/{to}.json", "w", encoding="utf8").write(text)
    if a.main: scripts = json.load(open(f"{OUT}/list.json", encoding="utf8"))["scripts"]
    else:
        res = gallery.results(); jobs = []
        for s in bs.TAGS:
            path = f"{ROOT}/preview/{bs.family(s).replace(' ', '')}"; path = next((p for p in (f"{path}[opsz,wght].ttf", f"{path}.ttf") if os.path.exists(p)), None); found = gallery.result_of(s, res)
            if not path or not found: sys.exit(f"{s}: {'no font in preview/ (python3 tools/previews.py get)' if not path else 'no results in docs/'}")
            jobs.append((s, path, *found))
        if a.only: jobs = [j for j in jobs if j[0] in a.only]
        with multiprocessing.get_context("fork").Pool(min(4, os.cpu_count())) as pool: scripts = pool.map(script, sorted(jobs, key=lambda j: -os.path.getsize(j[1])), chunksize=1)
        order = [*gallery.WHERE, "Chinese"]; scripts.sort(key=lambda c: (order.index(c["region"]) if c["region"] in order else 99, re.sub(r"\d+", lambda n: n[0].zfill(3), c["name"]))); pack(scripts)
    shutil.rmtree(f"{OUT}/before", ignore_errors=True); os.makedirs(f"{OUT}/before")
    for key, slopes in made.items() if a.before else ():                                   # one file for each family and slope
        for slope, v in slopes.items():
            old = [(css_range(c), f"{a.before}/{os.path.basename(n)}") for n, _, part, c in sorted(v, key=lambda x: x[2] != "")]
            json.dump([[c, base64.b64encode(open(p, "rb").read()).decode()] for c, p in old if os.path.exists(p)], open(f"{OUT}/before/{key}{slope}.json", "w"))
    colour = set(TTFont(f"{OUT}/fonts/colour.woff2", lazy=True).getBestCmap()) - every
    for c in scripts: every.update(u for x, y in c["cmap"] for u in range(x, y + 1))
    version = f"{TTFont(made['sans'][''][0][1], lazy=True)['head'].fontRevision:.3f}"
    meta = dict(version=a.label or version, total=len(every | colour), families=[dict(key=k, name=n, slanted=i, weights=stem.startswith("variable"), has=gallery.ranges(sorted(have[k]))) for k, n, stem, i in FAMILIES],
                sets=[dict(id=slug(f"{s} colour" if g.startswith("Emoji") else s), group=g, name=s, parts=p) for g, s, p in sets], shapes=shapes, pairs=pairs(), lookalikes=lookalikes(), before=bool(a.before), strokes=pieces, scripts=scripts)
    ids = [s["id"] for s in meta["sets"]] + [c["key"] for c in scripts]
    assert len(ids) == len(set(ids)), [i for i, n in collections.Counter(ids).items() if n > 1]
    missed = every - {ord(i[0]) for g, _, p in sets if not g.startswith("Emoji") for _, items in p for i in items} - {u for c in scripts for x, y in c["cmap"] for u in range(x, y + 1)}
    assert not missed, f"not on the page: {missed}"
    json.dump(meta, open(f"{OUT}/list.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    open(f"{OUT}/fonts.css", "w").write(faces(made)); shutil.copy(f"{HERE}/review_page.html", f"{OUT}/index.html")
    size = sum(os.path.getsize(p) for p in glob.glob(f"{OUT}/**/*.*", recursive=True))
    import make_texts; make_texts.main()
    print(f"{len(every | colour):,} characters, {len(sets)} sets, {len(scripts)} scripts, {size / 1e6:.0f} MB in build/review/")


if __name__ == "__main__":
    main()
