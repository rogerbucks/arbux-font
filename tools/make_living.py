#!/usr/bin/env python3
"""Which rarer letters do living languages use? Writes tools/living_letters.txt, the letters that Easy Read and Narrow have beyond the first
character set (Roger, 2026-12-29).

    pip install hyperglot; python3 tools/make_living.py        # after make_texts.py; run it again only to update the list

Two sources: Hyperglot (rosettatype.com), which lists the letters of some 700 living languages, and the languages of the review page's text.
Historic spellings, transliteration, ancient Greek accents and full-width letters stay out. Only the list is kept, not the sources."""
import collections, glob, json, os, sys, unicodedata
import hyperglot, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import webfonts
from build_narrow import _Every

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    who = collections.defaultdict(set)

    def add(text, language):
        for c in {*text, *unicodedata.normalize("NFC", text.upper()), *text.lower()}: who[ord(c)].add(language)
    for f in glob.glob(f"{os.path.dirname(hyperglot.__file__)}/data/*.yaml"):
        d = yaml.safe_load(open(f, encoding="utf8")) or {}
        for o in d.get("orthographies") or []:
            if d.get("status", "living") == "living" and o.get("status") in ("primary", "secondary") and o.get("script") in ("Latin", "Cyrillic", "Greek"):
                add(" ".join(str(o.get(k) or "") for k in ("base", "auxiliary", "marks")), d["name"])
    texts = f"{HERE}/../build/review/texts"; names = {t["c"]: t["n"] for t in json.load(open(f"{texts}/list.json", encoding="utf8"))["langs"]}
    for f in glob.glob(f"{texts}/[0-9]*.json"):
        for code, lines in json.load(open(f, encoding="utf8")).items(): add("".join(t for _, t in lines), names[code])
    have = _Every().getBestCmap(); first = webfonts.first(_Every())
    out = sorted(u for u in who if u in have and u not in first and not 0x1F00 <= u < 0x2000 and not 0xFF00 <= u < 0xFFF0 and u != 0x2024)
    with open(f"{HERE}/living_letters.txt", "w", encoding="utf8") as f:
        f.write("# Letters of living languages that Easy Read and Narrow have beyond the first character set. Written by tools/make_living.py: code; letter; some languages\n")
        for u in out: f.write(f"{u:04X}; {'◌' if unicodedata.combining(chr(u)) else ''}{chr(u)}; {', '.join(sorted(who[u], key=lambda n: (len(n), n))[:3])}\n")
    print(len(out), "letters")


if __name__ == "__main__": main()
