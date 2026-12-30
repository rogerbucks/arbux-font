#!/usr/bin/env python3
"""The Universal Declaration of Human Rights in more than 500 languages, for the review page (tools/make_review_page.py): the letters in running text.

    python3 tools/make_texts.py        # after make_review_page.py: writes build/review/texts/

The translations come from the npm package udhr (MIT), which holds the texts of the Unicode project "UDHR in Unicode". The text itself has no
copyright notice from the United Nations. They are fetched when needed and never committed.
texts/list.json: the languages, and for each character the words it stands in. texts/<n>.json: the texts, about a megabyte a file."""
import collections, glob, html, io, json, os, re, subprocess, sys, tarfile, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = f"{ROOT}/build/review"
PACKAGE = "udhr@6.0.0"


def fetch():
    to = f"{ROOT}/build/texts"; got = glob.glob(f"{to}/*.tgz")
    if not got:
        os.makedirs(to, exist_ok=True); subprocess.run(["npm", "pack", PACKAGE, "--pack-destination", to], check=True, capture_output=True); got = glob.glob(f"{to}/*.tgz")
    with tarfile.open(got[0]) as t: return {m.name.split("/", 1)[1]: t.extractfile(m).read().decode() for m in t if m.isfile()}


def paragraphs(page):
    """[(kind, text)] of a declaration: h for a heading, p for a paragraph."""
    body = page[page.index("<body"):]; out = []
    for tag, t in re.findall(r"<(h[1-6]|p|li)\b[^>]*>(.*?)</\1>", body, re.S):
        t = " ".join(unicodedata.normalize("NFC", html.unescape(re.sub(r"<[^>]+>", " " if "<br" in t else "", t)).replace("\x92", "’")).split())      # one stray Windows apostrophe in two texts
        if t: out.append(["t" if tag == "h1" else "h" if tag[0] == "h" else "p", t])
    return out


def ranges(codes):
    out = []
    for c in sorted(codes):
        if out and c == out[-1][1] + 1: out[-1][1] = c
        else: out.append([c, c])
    return out


def main():
    files = fetch(); info = re.findall(r"\{\s*bcp47: (.*?)\n  \}", files["index.js"], re.S)
    page = json.load(open(f"{OUT}/list.json", encoding="utf8")); main_has = {u for f in page["families"] for a, b in f["has"] for u in range(a, b + 1)}
    script = {u: c["key"] for c in reversed(page["scripts"]) for a, b in c["cmap"] for u in range(a, b + 1)}; named = {c["key"]: c["name"] for c in page["scripts"]}
    texts = []
    for i in info:
        i = "bcp47: " + i; get = lambda k: (re.search(rf"\b{k}: (?:'((?:[^'\\]|\\.)*)'|\"([^\"]*)\")", i) or [None, "", ""]); v = lambda k: (lambda m: (m[1] or m[2] or "").replace("\\'", "'"))(get(k))
        path = f"declaration/{v('code')}.html"
        if path not in files: continue
        p = paragraphs(files[path])
        if len(p) < 3: continue
        used = collections.Counter(c for _, t in p for c in t if not c.isspace())
        letters = collections.Counter({k: n for c, n in used.items() if unicodedata.category(c)[0] in "LM" for k in [None if ord(c) in main_has else script.get(ord(c), "?")]})
        main_key = max(letters, key=letters.get) if letters else None
        kind = named.get(main_key) if main_key else ("Greek" if any("GREEK SMALL" in unicodedata.name(c, "") for c, _ in used.most_common(8)) else "Cyrillic" if sum(n for c, n in used.items() if "CYRILLIC" in unicodedata.name(c, "")) > sum(used.values()) / 2 else "Latin")
        if kind and kind.startswith("Chinese"): kind = "Japanese" if any("HIRAGANA" in unicodedata.name(c, "") for c in used) else "Chinese"
        no = sorted(c for c in used if ord(c) not in main_has and ord(c) not in script)
        texts.append(dict(code=v("code"), name=re.sub(r"^\((.*)\)$", r"\1", v("name")).replace("Minjiang, ", "Chinese, Minjiang, ").replace("Cherokee (cased)", "Cherokee (small letters)").replace("Cherokee (uppercase)", "Cherokee (all capitals)"), dir=v("direction"), lang=v("bcp47"), kind=kind or "Other", font=main_key if main_key != "?" else None, also=sorted({script[ord(c)] for c in used if ord(c) not in main_has and ord(c) in script}), none="".join(no), p=p, used=used))
    # Order inside a writing system: the language that adds most new characters first, so that a few texts show nearly all of them
    seen = set(); by = collections.defaultdict(list)
    for t in texts: by[t["kind"]].append(t)
    order = [k for k in ("Latin", "Greek", "Cyrillic") if k in by] + sorted(k for k in by if k not in ("Latin", "Greek", "Cyrillic"))
    done = []
    for k in order:
        left = sorted(by[k], key=lambda t: (t["code"] != "eng", t["name"])); first = True
        while left:
            t = left[0] if first and k == "Latin" else max(left, key=lambda t: len(set(t["used"]) - seen)); first = False
            t["new"] = sorted(set(t["used"]) - seen); left.remove(t); seen |= set(t["used"]); done.append(t)
    where = collections.defaultdict(list)                     # character -> up to four words, each from another language, short ones first
    for n, t in enumerate(done):
        best = {}
        for _, line in t["p"]:
            for w in line.split():
                if len(w) > 16: w = None
                if w:
                    for c in set(w):
                        if c not in best or abs(len(w) - 7) < abs(len(best[c]) - 7): best[c] = w
            for m in re.finditer(r"\S{17,}", line):
                w = m[0]
                for j, c in enumerate(w):
                    if c not in best:
                        a = max(0, j - 5); b = j + 6
                        while a > 0 and unicodedata.category(w[a])[0] == "M": a -= 1
                        while b < len(w) and unicodedata.category(w[b])[0] == "M": b += 1
                        best[c] = w[a:b]
        for c, w in best.items(): where[c].append((n, w))
    def pick(l):
        out, had = [], set()
        for n, w in sorted(l, key=lambda x: (abs(len(x[1]) - 7), x[0])):
            if w not in had and n not in {o[0] for o in out}: out.append([n, w]); had.add(w)
            if len(out) == 4: break
        return out
    os.makedirs(f"{OUT}/texts", exist_ok=True)
    for p in glob.glob(f"{OUT}/texts/*"): os.remove(p)
    packs = [{}]; size = 0
    for t in done:
        s = sum(len(x[1].encode()) for x in t["p"])
        if packs[-1] and size + s > 1_000_000: packs.append({}); size = 0
        packs[-1][t["code"]] = t["p"]; size += s; t["pack"] = len(packs)
    for i, p in enumerate(packs, 1): json.dump(p, open(f"{OUT}/texts/{i}.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    both = {ord(c) for c in seen}
    json.dump(dict(langs=[dict(c=t["code"], n=t["name"], l=t["lang"], d=t["dir"], k=t["kind"], f=t["font"], a=t["also"], x="".join(t["new"]), p=t["pack"], **({"none": t["none"]} if t["none"] else {})) for t in done], where={c: pick(l) for c, l in sorted(where.items())}),
              open(f"{OUT}/texts/list.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    lost = "".join(sorted({c for t in done for c in t["none"]}))
    print(f"{len(done)} languages, {len(order)} writing systems, {len(seen):,} characters ({len(both & main_has):,} of the {len(main_has):,} in the main fonts), {len(packs)} files. In no Arbux font: {len(lost)} {lost[:80]!r}")


if __name__ == "__main__":
    main()
