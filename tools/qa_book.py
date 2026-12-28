"""Readability checks on the test book. Compares today's font with the options in book_text.OPTIONS.

1. Misreads: text recognition (Tesseract, dictionary off) reads the book as Chromium draws it at each size.
2. Letter gaps: how much the white space between neighbouring letters varies, weighted by how often the book uses each pair.
3. Page colour: how much the darkness of a line varies along its length.
4. Fit: letters per line and pages.

A machine reader stands in for a person here. It can't measure comfort, reading speed, tiredness or dyslexia.

    python3 tools/book_options.py                          # first, the other fonts to compare
    python3 tools/qa_book.py                               # writes specimens/book/scores.json (about 10 minutes)
    python3 tools/qa_book.py --family Mono                 # writes scores-mono.json
    python3 tools/qa_book.py --sample 17 --standard 8,12 --sharp 5 --out /tmp/x.json   # a quick look
    python3 tools/qa_book.py --ref "Inter=/path/Inter.woff2"   # add another font as a yardstick

Needs tesseract, rapidfuzz, and Node with Playwright. Not part of the full build.
"""
import argparse, collections, functools, io, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import book_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STANDARD = [8, 9, 10, 11, 12, 14, 16]   # px on a standard screen
SHARP = [4, 5, 6, 7, 8]                 # px on a high-resolution (2x) screen, such as a Mac's
PAGE_WORDS = 800
COLUMN = 34                             # em, the widest column the spec recommends
OCR_EM = 36                             # every page is enlarged to this letter size before it is read


def pages():
    """The book's prose as pages of about PAGE_WORDS words. The text of each page is the same for every version."""
    out, cur, n = [], [], 0
    for _, blocks in book_text.chapters():
        for kind, text in blocks:
            if kind != "p":
                continue
            cur.append(text); n += len(text.split())
            if n >= PAGE_WORDS:
                out.append(cur); cur, n = [], 0
    return out + ([cur] if cur else [])


def versions(refs, family):
    v = []
    for o in book_text.OPTIONS:
        up, it = book_text.option_fonts(o, family)
        if not os.path.exists(up):
            sys.exit(f"{o['name']} needs its fonts prepared: run python3 tools/book_options.py first")
        v.append(dict(o, font=up, italic=it))
    return v + [dict(id=name.lower().replace(" ", "-"), name=name, what="Another font, as a yardstick", dw=0, ls=0, ws=0,
                     font=path, italic=None, ref=True) for name, path in refs]


def write_html(path, v, size, pgs):
    face = f"@font-face{{font-family:T;src:url('file://{v['font']}');font-weight:200 800}}"
    if v["italic"]:
        face += f"@font-face{{font-family:T;src:url('file://{v['italic']}');font-weight:200 800;font-style:italic}}"
    # minopsz: the smallest size whose letter shapes this version uses
    shapes = f"font-optical-sizing:none;font-variation-settings:'opsz' {max(size, v['minopsz'])}" if v.get("minopsz") else ""
    body = "".join("<section>" + "".join(book_text.to_html("p", t) for t in p) + "</section>" for p in pgs)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"<!DOCTYPE html><meta charset=utf-8><style>{face}body{{margin:0;background:#fff;color:#000}}"
                f"section{{font:{400 + v['dw']} {size}px/1.6 T;letter-spacing:{v['ls']}em;word-spacing:{v['ws']}em;"
                f"width:{COLUMN}em;box-sizing:content-box;padding:1em;text-rendering:geometricPrecision;{shapes}}}p{{margin:0 0 .6em}}</style>{body}")


def normal(s):
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("—", "-"), ("–", "-"), ("_", "")):
        s = s.replace(a, b)
    # Capital or small, and I or an upright bar, are settled by the sentence, so neither counts as a misread.
    return re.sub(r"\s*-+\s*", "-", re.sub(r"\s+", " ", s.replace("|", "I"))).strip().lower()


def read(png, em):
    im = Image.open(png).convert("L")
    k = OCR_EM / em
    im = im.resize((round(im.width * k), round(im.height * k)), Image.BICUBIC)
    buf = io.BytesIO(); im.save(buf, "PNG", compress_level=1)
    r = subprocess.run(["tesseract", "-", "-", "--psm", "6", "--dpi", "300", "-l", "eng", "-c", "load_system_dawg=0", "-c", "load_freq_dawg=0"],
                       input=buf.getvalue(), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT="1"))
    if r.returncode:
        raise RuntimeError(r.stderr.decode())
    return normal(r.stdout.decode())


def misreads(truth, got, mixups):
    from rapidfuzz.distance import Levenshtein
    ops = Levenshtein.editops(truth, got)
    for o in ops:
        a = truth[o.src_pos] if o.tag != "insert" else ""
        b = got[o.dest_pos] if o.tag != "delete" else ""
        mixups[(a, b)] += 1
    return len(ops)


def evenness(png, em, line):
    """Variation in darkness along the lines: 3em windows, full lines only."""
    ink = 255 - np.asarray(Image.open(png).convert("L"), dtype=np.float32)
    rows, vals, w = ink.sum(1), [], int(3 * em)
    y = em                                          # the page's top padding
    while y + line <= ink.shape[0]:
        band = ink[int(y):int(y + line)].sum(0)
        xs = np.nonzero(band)[0]
        if len(xs) and xs[-1] - xs[0] > 0.8 * COLUMN * em:
            c = np.concatenate([[0], np.cumsum(band[xs[0]:xs[-1] + 1])])
            vals.append((c[w:] - c[:-w])[::max(1, w // 6)])
        y += line * 0.5 if rows[int(y):int(y + line)].sum() == 0 else line
    v = np.concatenate(vals)
    return float(v.std() / v.mean())


@functools.lru_cache(None)
def _instance(font, wght, opsz):
    f = TTFont(font); f.flavor = None
    loc = {a.axisTag: {"wght": wght, "opsz": max(a.minValue, min(a.maxValue, opsz))}.get(a.axisTag, a.defaultValue) for a in f["fvar"].axes} if "fvar" in f else {}
    if loc:
        f = instantiateVariableFont(f, loc)
    b = io.BytesIO(); f.save(b)
    return b.getvalue()


def gaps(v, size, pairs):
    """White space between lowercase neighbours, in em: mean distance between their edges from the line up to x-height."""
    import uharfbuzz as hb
    data, E, CAP = _instance(v["font"], 400 + v["dw"], max(size, v.get("minopsz", 0))), 256, 0.30
    pil = ImageFont.truetype(io.BytesIO(data), E)
    xh = -pil.getbbox("x", anchor="ls")[1]
    face = hb.Face(data); hbf = hb.Font(face); upm = face.upem

    @functools.lru_cache(None)
    def edges(ch):
        im = Image.new("L", (3 * E, xh), 0)
        from PIL import ImageDraw
        ImageDraw.Draw(im).text((E, xh), ch, font=pil, fill=255, anchor="ls")
        a = np.asarray(im) > 127
        has = a.any(1)
        left = np.where(has, a.argmax(1) - E, 9 * E) / E
        right = np.where(has, 3 * E - 1 - a[:, ::-1].argmax(1) + 1 - E, -9 * E) / E
        return left, right

    @functools.lru_cache(None)
    def advance(s):
        b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(hbf, b, {"liga": False})
        return b.glyph_positions[0].x_advance / upm

    g, w = [], []
    for (a, b), n in pairs.items():
        d = np.clip(advance(a + b) + v["ls"] + edges(b)[0] - edges(a)[1], None, CAP)
        g.append(d.mean()); w.append(n)
    g, w = np.array(g), np.array(w)
    mean = (g * w).sum() / w.sum()
    order = np.argsort(g)
    names = ["".join(p) for p in pairs]
    common = [i for i in order if w[i] >= 40]
    return dict(mean=float(mean), vary=float(np.sqrt((w * (g - mean) ** 2).sum() / w.sum()) / mean),
                space=float((advance("  ") + v["ls"] + v["ws"] + mean) / mean),
                tight=[(names[i], round(float(g[i] / mean), 2)) for i in common[:8]],
                loose=[(names[i], round(float(g[i] / mean), 2)) for i in common[::-1][:8]])


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("--sample", type=int, default=4, help="read every Nth page"); ap.add_argument("--skip", type=int, default=2, help="start at this page")
    ap.add_argument("--family", choices=["Sans", "Mono"], default="Sans"); ap.add_argument("--out"); ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--options", help="JSON list of options to try instead of book_text.OPTIONS")
    ap.add_argument("--standard", default=",".join(map(str, STANDARD))); ap.add_argument("--sharp", default=",".join(map(str, SHARP)))
    a = ap.parse_args(argv)
    if a.options:
        book_text.OPTIONS = json.loads(a.options)
    book = pages()                                      # gaps, colour and fit use the whole book
    pgs = book[a.skip::a.sample]                        # text recognition is slow, so it reads some of the pages
    truth = [normal(" ".join(p)) for p in pgs]
    letters = sum(map(len, truth))
    pairs = collections.Counter(p for t in (normal(" ".join(p)) for p in book) for p in zip(t, t[1:]) if all("a" <= c <= "z" for c in p))
    sizes = [("standard", int(s), 1) for s in a.standard.split(",") if s] + [("sharp", int(s), 2) for s in a.sharp.split(",") if s]
    tmp, result = tempfile.mkdtemp(prefix="book-"), []
    vs = versions([r.split("=", 1) for r in a.ref], a.family)
    try:
        runs = []
        for v in vs:
            for screen, size, scale in sizes + [("colour", 16, 2)]:
                stem = f"{tmp}/{v['id']}-{screen}-{size}"
                write_html(stem + ".html", v, size, book if screen == "colour" else pgs)
                runs.append((v, screen, size, scale, stem))
        def draw(k):
            jobs = [dict(html=s + ".html", out=s, scale=sc) for _, _, _, sc, s in runs[k::3]]
            with open(f"{tmp}/jobs{k}.json", "w") as f:
                json.dump(jobs, f)
            subprocess.run(["node", f"{ROOT}/tools/book_render.js", f"{tmp}/jobs{k}.json"], check=True)
        with ThreadPoolExecutor(os.cpu_count()) as pool:
            list(pool.map(draw, range(3)))
            for v in vs:
                r = dict(id=v["id"], name=v["name"], what=v["what"], ref=v.get("ref", False), dw=v["dw"], ls=v["ls"], ws=v["ws"], misreads={}, mixups={}, pages={})
                for v2, screen, size, scale, stem in runs:
                    if v2 is not v:
                        continue
                    png = [f"{stem}-{i:03d}.png" for i in range(len(book if screen == "colour" else pgs))]
                    if screen == "colour":
                        info = json.load(open(stem + ".json"))
                        r["colour"] = float(np.mean(list(pool.map(lambda p: evenness(p, size * scale, info[0]["lineHeight"] * scale), png))))
                        r["per_line"] = sum(i["chars"] for i in info) / sum(i["lines"] for i in info)
                        r["pages_16px"] = sum(i["height"] for i in info) / 900
                        continue
                    mix = collections.Counter()
                    got = list(pool.map(lambda p: read(p, size * scale), png))
                    per = [misreads(t, g, mix) for t, g in zip(truth, got)]
                    key = f"{screen}-{size}"
                    r["misreads"][key] = 1000 * sum(per) / letters          # per 1,000 characters
                    r["pages"][key] = per
                    r["mixups"][key] = [("".join(k[0]) or "nothing", k[1] or "nothing", n) for k, n in mix.most_common(12)]
                    print(f"{v['id']:14} {key:12} {r['misreads'][key]:7.2f} misreads per 1,000", flush=True)
                r["gaps"] = {str(s): gaps(v, s, pairs) for s in (8, 11, 16)}
                g = r["gaps"]["16"]
                print(f"{v['id']:14} gaps vary {g['vary']:.1%}, word gap {g['space']:.1f}x letter gap, colour varies {r['colour']:.1%}, "
                      f"{r['per_line']:.0f} letters per line", flush=True)
                result.append(r)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    with open(a.out or f"{book_text.BOOK}/scores{'-mono' if a.family == 'Mono' else ''}.json", "w") as f:
        json.dump(dict(pages=len(pgs), book_pages=len(book), words=sum(len(t.split()) for t in truth), letters=letters, versions=result), f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
