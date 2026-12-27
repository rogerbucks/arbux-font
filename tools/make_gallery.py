"""The preview gallery for Roger: one page with a list of every overseas script, and a page for each at its own address (#hindi).

    python3 tools/make_gallery.py --fonts build/scripts --links links.json      # everything goes in build/gallery/

--fonts takes one or more folders of preview fonts; the first folder that has a script wins. Scripts without a font are left out.
--links is a JSON file {script: address of its reader test}, with "small" for the page that
the smaller scripts share and "on small" for the list of scripts that are on it now.
Everything else is read from the repo: characters and their descriptions (docs/scripts/), results and weak spots
(docs/overseas-scripts.md and docs/overseas/), sample words (make_reader_page.py). A new script says where it belongs with GALLERY in its module, or a line in WHERE. How to publish: docs/overseas-scripts.md.
"""
import argparse, base64, collections, glob, importlib, io, json, multiprocessing, os, re, shutil, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
import uharfbuzz as hb
from fontTools import unicodedata as ucd
from fontTools.ttLib import TTFont
import build_script as bs
import make_reader_page as reader
import qa_script as qa
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f"{bs.bv.ROOT}/build/gallery"
WEIGHT = 400

# Part of the world: {script: (the languages it writes, or None to take them from the first line of its module;
#                              its own name or another real word, or None for its first letters)}
WHERE = {
    "Europe and the Caucasus": {
        "armenian": ("Armenian", "Հայերեն"), "georgian": ("Georgian, with its two older alphabets", "ქართული"), "elbasan": (None, None), "todhri": (None, None),
        "shavian": (None, "𐑖𐑱𐑝𐑾𐑯")},
    "Middle East": {
        "hebrew": ("Hebrew and Yiddish", "עברית"), "arabic": ("Arabic, Persian, Urdu and many more languages", "العربية"), "mandaic": (None, "ࡌࡀࡍࡃࡀࡉࡀ"), "yezidi": (None, None)},
    "Central Asia": {},
    "South Asia": {
        "hindi": ("Hindi, Marathi, Nepali and Sanskrit (the Devanagari script)", "हिन्दी"), "bengali": ("Bengali and Assamese", "বাংলা"), "punjabi": ("Punjabi in India (the Gurmukhi script)", "ਪੰਜਾਬੀ"),
        "gujarati": ("Gujarati, in western India", "ગુજરાતી"), "odia": ("Odia, in eastern India", "ଓଡ଼ିଆ"), "tamil": ("Tamil, in southern India and Sri Lanka", "தமிழ்"),
        "telugu": ("Telugu, in southern India", "తెలుగు"), "kannada": ("Kannada, in southern India", "ಕನ್ನಡ"), "malayalam": ("Malayalam, in Kerala", "മലയാളം"), "sinhala": ("Sinhala, in Sri Lanka", "සිංහල"),
        "thaana": (None, "ދިވެހި"), "olchiki": (None, "ᱚᱞ ᱪᱤᱠᱤ"), "sorasompeng": (None, "𑃐𑃦𑃝𑃤"), "wancho": (None, "𞋒𞋀𞋉𞋃𞋕"), "toto": (None, "𞊒𞊪𞊒𞊪"), "nagmundari": (None, None),
        "warangciti": (None, None), "sunuwar": (None, None), "limbu": (None, "ᤛᤡᤖᤡᤈᤨᤅ"), "meeteimayek": (None, "ꯃꯤꯇꯩ ꯃꯌꯦꯛ"), "lepcha": (None, "ᰛᰩᰵ"), "saurashtra": (None, "ꢱꣃꢬꢵꢰ꣄ꢜ꣄ꢬ"),
        "sylotinagri": (None, "ꠍꠤꠟꠐꠤ"), "gunjala": (None, None), "masaram": (None, None), "chakma": (None, "𑄌𑄋𑄴𑄟𑄳𑄦"), "tangsa": (None, None)},
    "South-east Asia": {
        "thai": ("Thai", "ไทย"), "lao": ("Lao", "ລາວ"), "lisu": (None, "ꓡꓲꓸꓢꓴ"), "mro": (None, "𖩃𖩓𖩑"), "paucinhau": (None, None), "kayahli": (None, "ꤊꤢꤛꤢꤟ"), "rohingya": (None, "𐴌𐴟𐴇𐴥𐴝𐴚𐴒𐴙𐴝"),
        "newtailue": (None, "ᦟᦹᧉ"), "taile": (None, "ᥖᥭᥰ"), "taiviet": (None, "ꪼꪕꪒꪾ"), "cham": (None, "ꨌꩌ"), "pahawh": (None, None), "nyiakeng": (None, None)},
    "Islands of Asia": {
        "sundanese": (None, "ᮞᮥᮔ᮪ᮓ"), "batak": (None, "ᯅᯖᯂ᯲"), "rejang": (None, "ꤽꥍꤺꥏ"), "buginese": (None, "ᨒᨚᨈᨑ"), "tagalog": (None, "ᜊᜌ᜔ᜊᜌᜒᜈ᜔"),
        "hanunoo": (None, "ᜱᜨᜳᜨᜳᜢ"), "buhid": (None, "ᝊᝓᝑᝒᝇ"), "tagbanwa": (None, "ᝦᝪᝯ")},
    "East Asia": {"korean": ("Korean", "한국어")},
    "Africa": {
        "tifinagh": (None, "ⵜⵉⴼⵉⵏⴰⵖ"), "nko": (None, "ߒߞߏ"), "adlam": (None, "𞤀𞤣𞤤𞤢𞤥"), "vai": (None, "ꕙꔤ"), "bassavah": (None, "𖫔𖫧𖫳𖫞𖫧𖫳"), "osmanya": (None, "𐒈𐒝𐒑𐒛𐒐𐒘"), "medefaidrin": (None, None)},
    "Americas": {"cherokee": ("The Cherokee language, in the United States", "ᏣᎳᎩ"), "osage": (None, "𐓏𐓘𐓻𐓘𐓻𐓟"), "deseret": (None, "𐐔𐐯𐑅𐐨𐑉𐐯𐐻")},
}
ELSEWHERE = "Not sorted yet"
CLOSER = {"burmese": "South-east Asia", "khmer": "South-east Asia", "tibetan": "East Asia"}      # their modules only say "Asia"
SEAT = {"signwriting": "\U0001D9FF", "duployan": "\U0001BC03", "chinesemarks": "\U00016FF2"}      # the sign that carries the marks: a head for the parts of a face, a level line for the mark that crosses it
HEADING = {"duployan": "\U0001BC08\U0001BC3B\U0001BC29\U0001BC1A \U0001BC02\U0001BC11\U0001BC0B\U0001BC08"}      # test letters that show more than the first four would: here, how they join
LEFT = bs.RTL | {"cypriot", "meroitic", "indicsiyaq", "ottomansiyaq"}      # written from right to left; Unicode, and so the browser, turns the last four round though their modules don't say so
DOWN = {"mongolian", "phagspa"}      # written from top to bottom, in lines from left to right
PLACE = {s: (r, *v) for r, d in WHERE.items() for s, v in d.items()}


def place(script):
    """(part of the world, languages or None, a real word or None), from the script's own module first: GALLERY = ("Africa", None, "ꕙꔤ")."""
    told = getattr(importlib.import_module(f"script_{script}"), "GALLERY", None) or PLACE.get(script, (ELSEWHERE, None, None))
    return (CLOSER.get(script, told[0]), *told[1:])


PASSAGES = json.load(open(f"{HERE}/gallery_passages.json", encoding="utf8"))      # Article 1 of the Universal Declaration of Human Rights
PASSAGES["odia"] = [["Odia", "or", reader.OD]]
SAID = {"letters", "bold", "alike", "text", "small", "mixed", "caps", "capsbold", "rest"}      # reader-test parts that the gallery shows in another way
DECLARATION = {"Latn", "Grek", "Cyrl", "Zyyy", "Zinh", "Zzzz", "Zsye", "Zsym"}


def plain(t): return re.sub(r"\s+", " ", re.sub(r"\*\*|`", "", t)).strip()
def key(t): return re.sub(r"[^a-z0-9]", "", t.lower())


def results():
    """docs/overseas-scripts.md and docs/overseas/ as {name: dict(count, reading, weak, notes, failed)}, from the table and from the longer notes."""
    docs = f"{bs.bv.ROOT}/docs"; text = "\n\n".join(open(f, encoding="utf8").read() for f in [f"{docs}/overseas-scripts.md", *sorted(glob.glob(f"{docs}/overseas/*.md"))]); out = {}
    for name, count, reading, weak in re.findall(r"^\| ([^|\n]+?), 20\d\d-\d\d-\d\d \| ([^|\n]+) \| ([^|\n]+) \| ([^|\n]+) \|$", text, re.M):
        weak = plain(weak); before = out.get(name, {}).get("weak", []); out[name] = dict(count=plain(count), reading=plain(reading).capitalize(), weak=[] if weak.startswith("None found") else [weak], notes=[] if weak in ("None found", "None found.") else [weak])
        out[name]["weak"] += before; out[name]["notes"] += before      # a script can have a second row, in gallery.md, with what its own file leaves out
    for name, body in re.findall(r"^\*\*([^*\n]+?): for review, [^*]*\*\*(.*?)(?=^\*\*[^*\n]+: for review|^##? |\Z)", text, re.M | re.S):
        points = [plain(b) for b in re.findall(r"^- (.*?)(?=^- |\n\n|\Z)", body, re.M | re.S)]
        first = lambda w: next((p for p in points if p.startswith(w)), "")
        weak = [p for p in points if re.search(r"weak|not all match|closer than|look-alike|easy to swap|no reading or shape check|not tested|names? alone|less evidence|with care", p, re.I)]
        n = re.search(r"([\d,]+) characters", body)
        out[name] = dict(count=n[1], reading=first("Reading") or first("Regular misreads"), weak=weak, notes=points)
    return out


def result_of(script, found):
    """(name, result) of a script in results(), or None."""
    short = bs.family(script)[6:-8]; res = {key(n): (n, r) for n, r in found.items()}
    return res.get(key(short)) or res.get(script) or next((v for v in res.values() if all(any(key(n).startswith(key(w)) for n in v[0].split()) for w in short.split())), None)      # "Inscr Pahlavi" is Inscriptional Pahlavi


def misses(script):
    """{check: what is missed} from docs/known-misses/, the list that GitHub's checks keep to."""
    path = f"{bs.bv.ROOT}/docs/known-misses/{script}.txt"; out = {}
    for line in open(path, encoding="utf8") if os.path.exists(path) else ():
        if line.strip() and not line.startswith("#"):
            check, _, why = (x.strip() for x in line.split("|", 2)); out[check] = re.sub(r"^Listed [^;]*; more in \S+\.md\.\s*", "", why)
    return out


def checks(script, r):
    """The checks as [name, state, words]. The state is ok, look (passed with a remark, or not passed) or wait."""
    said = re.sub(r"Checks (\d) and (\d)\b([^.:]*not passed)", r"Check \1\3. Check \2\3", " ".join([r["reading"], *r["notes"]])); no = lambda n: re.search(rf"Check {n}\b(?! finds the right)", said)
    look = lambda bad, good, words: ["look", words] if bad else ["ok", good]
    fail2 = "not passed" in r["reading"]; care = "read this with care" in r["reading"]
    fail = lambda n: re.search(rf"Check {n}\b[^.]*not passed", said)
    rows = [["Every character is there", *look(no(1), "Passed", "Some are missing")],
            ["A computer can read it", *(["wait", "Not tested"] if r["reading"].lower().startswith("none") else look(fail2 or care, "Passed", "Not passed" if fail2 else "Passed, but a weak test"))],
            ["Shapes match trusted fonts", *(["wait", "No published font to compare with"] if "No published font has these codes" in said else look(no(3), "Passed", "Not passed" if fail(3) else "Passed, with a remark"))],
            ["Real text joins and stacks", *look(no(4), "Passed", "Not passed" if fail(4) else "Passed, with a remark")],
            ["Matches its description", *(["wait", "No description written yet"] if not os.path.exists(f"{bs.bv.ROOT}/docs/scripts/{script}.txt") else
                                          look(re.search(r"not all match|differ\b[^.]*from the description", said, re.I), "Passed", "Some forms differ"))],
            ["Clean when zoomed in", *(["wait", "Small dents when zoomed far in"] if re.search(r"zoom faults? left|\bzoom: [^:]*not passed", said, re.I) else ["ok", "Passed"])],
            ["Native readers approve", "wait", "Waiting for readers"]]
    missed = misses(script); worse = dict(complete=(0, "look", "Some are missing"), reading=(1, "look", "Not passed"), signs=(1, "look", "Not passed"), shape=(2, "look", "Not passed"),
                                          text=(3, "look", "Not passed"), description=(4, "look", "Some forms differ"), zoom=(5, "wait", "Small dents when zoomed far in"))
    for check, (i, state, words) in worse.items():
        if check in missed and rows[i][1] == "ok":              # the notes in docs/ don't mention every miss
            rows[i][1:] = [state, words]
    return rows


def described(script):
    """{code point: words} from the description file."""
    path = f"{bs.bv.ROOT}/docs/scripts/{script}.txt"; out, at = {}, -1
    for line in open(path, encoding="utf8") if os.path.exists(path) else ():
        cells = [c.strip() for c in line.split(" | ")]
        if cells[0] == "code":
            at = len(cells) - 1 if cells[-1] == "description" else -1
        elif at > 0 and re.fullmatch(r"U\+[0-9A-F]+", cells[0]) and len(cells) == at + 1:
            out[int(cells[0][2:], 16)] = cells[at]
    return out


def picture(path, word, rtl, down=False):
    """The word as an SVG path, so that the list of scripts needs no fonts. None if the font can't show all of it."""
    font = hb.Font(hb.Face(hb.Blob.from_file_path(path))); font.set_variations({"wght": WEIGHT, "opsz": 72})
    buf = hb.Buffer(); buf.add_str(word); buf.guess_segment_properties()
    if rtl:
        buf.direction = "rtl"
    hb.shape(font, buf); d, box, x = [], [], 0
    if any(g.codepoint == 0 for g in buf.glyph_infos):
        return None
    def to(c, *p):
        q = [(round(x + pos.x_offset + a), round(-pos.y_offset - b)) for a, b in zip(p[::2], p[1::2])]; box.extend(q); d.append(c + " ".join(f"{a} {b}" for a, b in q))
    pen = hb.DrawFuncs(); pen.set_move_to_func(lambda a, b, _: to("M", a, b)); pen.set_line_to_func(lambda a, b, _: to("L", a, b))
    pen.set_quadratic_to_func(lambda a, b, e, f, _: to("Q", a, b, e, f)); pen.set_cubic_to_func(lambda a, b, e, f, g, h, _: to("C", a, b, e, f, g, h)); pen.set_close_path_func(lambda _: d.append("Z"))
    for g, pos in zip(buf.glyph_infos, buf.glyph_positions):
        font.draw_glyph(g.codepoint, pen); x += pos.x_advance
    if down:                                                # a quarter turn to the right: the font holds these letters on their side
        turn = lambda m: f"{-int(m[2])} {m[1]}"; d = [re.sub(r"(-?\d+) (-?\d+)", turn, c) for c in d]; box = [(-y, x) for x, y in box]
    xs, ys = zip(*box); return [f"{min(xs)} {min(ys)} {max(xs) - min(xs)} {max(ys) - min(ys)}", "".join(d)]


def sample(text, most=600):
    """The first words of the test letters. A large script has thousands, which the page would repeat at every size; all of them are in the list of letters."""
    return text if len(text) <= most else text[:most].rsplit(" ", 1)[0]


def unseen(u):
    """Marks that never show anything: they only pick a form or join signs, so they are not letters to look at."""
    return u == 0x034F or 0xFE00 <= u <= 0xFE0F or 0xE0000 <= u <= 0xE0FFF


def data(script, path, r):
    """Everything the page of one script shows."""
    c = qa.config(script); cmap = sorted(TTFont(path, lazy=True).getBestCmap()); words = described(script)
    main = collections.Counter(ucd.script(u) for u in map(chr, cmap)); main = next((s for s, _ in main.most_common() if s not in DECLARATION), "Zyyy")       # Zyyy: signs that belong to no one script
    shown = [u for u in cmap if unicodedata.category(chr(u)) not in ("Zs", "Cf", "Cc") and u != 0x25CC and not unseen(u) and (u > 0x24F or main == "Latn")]
    groups = collections.defaultdict(list)
    for u in shown:
        ch = chr(u); block = ucd.block(ch)
        if block == "Hangul Syllables":                     # thousands of names that only repeat the sound
            groups[block].append([u, "", ""]); continue
        name = unicodedata.name(ch, "").capitalize(); groups[block].append([u, name or "New in Unicode", words.get(u, "")])
    parts = {p[0]: p for p in reader.SCRIPTS.get(script, dict(parts=[]))["parts"]}
    texts = PASSAGES.get(script); real = bool(texts)
    lang = reader.SCRIPTS[script]["lang"] if script in reader.SCRIPTS else reader.SMALL.get(script, "und")
    letters = c["letters"]; base = SEAT[script] if script in SEAT else "\u25cc" if 0x25CC in cmap else c.get("ref") or letters[1]
    return main, dict(lang=lang, dir="rtl" if script in LEFT else "ltr", base=base, real=real, texts=texts or [["Sample letters", lang, sample(c["pointed"])]],
                      blocks=sorted(([b, g] for b, g in groups.items()), key=lambda b: -len(b[1])), marks=[u for u in shown if unicodedata.category(chr(u))[0] == "M"],
                      more=[[p[1], p[4]] for k, p in parts.items() if k not in SAID], alike=[p[4] for k, p in parts.items() if k == "alike"],
                      cmap=ranges(cmap), checks=checks(script, r), reading=r["reading"], weak=r["weak"], notes=[n for n in r["notes"] if n not in r["weak"] and n != r["reading"]])


def ranges(cps):
    out = []
    for u in cps:
        if out and out[-1][1] == u - 1:
            out[-1][1] = u
        else:
            out.append([u, u])
    return out


def about(script):
    """The languages, from the first line of the script's module when WHERE has none."""
    told = place(script)[1]
    if told:
        return told
    line = importlib.import_module(f"script_{script}").__doc__.split("\n")[0]
    m = re.search(r"(?:original drawings for|the Fraser script, for) (.*?)(?:\. |\.$|$)", line)
    return m[1][0].upper() + m[1][1:] if m else ""


def woff2(path):
    """The font as text, to go in the script's own file: one file a script keeps the number to publish small."""
    f = TTFont(path, recalcTimestamp=False); f.flavor = "woff2"; b = io.BytesIO(); f.save(b); return base64.b64encode(b.getvalue()).decode()


def one(job):
    """The page data and font of one script, and its card in the list."""
    s, path, name, r, links = job; region, _, word = place(s); rtl = s in LEFT
    if region not in WHERE:
        print(f"Note: {s} is listed under '{region}', which is not in WHERE")
    listed = {"reading": "Reading", "signs": "Matching", "shape": "Shapes", "text": "Real text", "description": "Description", "zoom": "Zoomed in", "complete": "Missing"}
    code, d = data(s, path, r); d["notes"] += [f"{listed[c]}: {why}" for c, why in misses(s).items() if why]; pic = picture(path, word, rtl, s in DOWN) if word else None
    if word and not pic:
        print(f"Note: the font can't show the word for {s}")
    if not pic:
        word = HEADING.get(s) or "".join(qa.config(s)["letters"][:4]); pic = picture(path, word, rtl, s in DOWN)
    told = {k: d.pop(k) for k in ("checks", "reading", "weak", "notes")}; d["word"] = word; d.update({"down": True} if s in DOWN else {}); d["font"] = woff2(path); json.dump(d, open(f"{OUT}/scripts/{s}.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    test = links.get(s) or (f"{links['small']}#{s}" if s in links.get("on small", ()) else "")
    return code, dict(key=s, name=name, region=region, about=about(s), count=int(re.match(r"[\d,]+", r["count"])[0].replace(",", "")), box=pic[0], path=pic[1], look=[c[0] for c in told["checks"] if c[1] == "look"], test=test), told


def to_do(drawn):
    """Scripts of which neither the main fonts nor the previews in the gallery cover half."""
    have = set()
    for p in glob.glob(f"{bs.bv.ROOT}/fonts/variable/ArbuxSans*.woff2"):
        have |= set(TTFont(p, lazy=True).getBestCmap())
    for p in drawn:
        have |= set(TTFont(p, lazy=True).getBestCmap())
    every = collections.defaultdict(list)
    for u in range(0x40000):
        s = ucd.script(chr(u))
        if s not in DECLARATION:
            every[s].append(u)
    return sorted(ucd.script_name(s).replace("_", " ") for s, us in every.items() if len(have.intersection(us)) < len(us) / 2)


def main():
    a = argparse.ArgumentParser(); a.add_argument("--fonts", nargs="+", default=[bs.OUT]); a.add_argument("--links"); a = a.parse_args()
    links = json.load(open(a.links)) if a.links else {}; res = results(); jobs, left = [], []
    os.makedirs(f"{OUT}/scripts", exist_ok=True)
    shutil.copy(f"{bs.bv.ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2", f"{OUT}/ArbuxSans.woff2")
    for s in bs.TAGS:
        fam = bs.family(s); file = fam.replace(" ", "")
        path = next((p for d in a.fonts for p in (f"{d}/{file}[opsz,wght].ttf", f"{d}/{file}.ttf") if os.path.exists(p)), None)
        found = result_of(s, res)
        if s in links.get("hold", ()):
            left.append(f"{s} (on hold in the links file)"); continue
        if not path or not found:
            left.append(f"{s} ({'no font' if not path else 'no results in docs/'})"); continue
        jobs.append((s, path, *found, links))
    with multiprocessing.get_context("fork").Pool(min(4, os.cpu_count())) as pool:
        made = pool.map(one, jobs, chunksize=1)
    cards = [c for _, c, _ in made]
    json.dump({c["key"]: told for _, c, told in made}, open(f"{OUT}/results.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))      # apart from the fonts, so that a new result is a small update
    order = [*WHERE, *sorted({c["region"] for c in cards} - {*WHERE, ELSEWHERE}), ELSEWHERE]; cards.sort(key=lambda c: (order.index(c["region"]), re.sub(r"\d+", lambda n: n[0].zfill(3), c["name"]))); rest = to_do([j[1] for j in jobs])
    page = open(f"{HERE}/gallery.html", encoding="utf8").read()
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("},{", "},\n{")
    page = page.replace("/*CARDS*/[]", js(cards)).replace("/*REST*/[]", js(rest)); open(f"{OUT}/index.html", "w", encoding="utf8").write(page)
    print(f"{len(cards)} scripts, {len(rest)} still to draw, index {len(page.encode()) // 1024} KB, in {OUT}")
    if left:
        print("Left out: " + ", ".join(left))


if __name__ == "__main__":
    main()
