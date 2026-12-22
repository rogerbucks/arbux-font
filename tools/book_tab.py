"""The Book and Scores tabs, and the formatting challenges, for make_test_page.py."""
import base64, html, io, json, os
import book_text

SIZES = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 36, 42, 48, 60, 72]
SHOWN = [o["id"] for o in book_text.OPTIONS][:4]           # colour slots in the scores chart, in this order


def trial_faces():
    """@font-face rules for the trial fonts, cut down to the characters the book uses."""
    from fontTools import subset
    text = "".join(t for _, b in book_text.chapters() for _, t in b) + "".join(t for *_, b in book_text.languages() for _, t in b)
    text += "".join(chr(c) for c in range(32, 127))
    css, ready = "", set()
    for o in book_text.OPTIONS:
        if book_text.trial_id(o) != o["id"]:
            continue
        faces = [(f"Arbux {o['id']}", book_text.option_fonts(o))]
        if "commit" in o:
            faces.append((f"Arbux {o['id']} Mono", book_text.option_fonts(o, "Mono")))
        if not all(os.path.exists(p) for _, paths in faces for p in paths):
            print(f"{o['name']}: fonts not prepared, left out of the Book tab. Run python3 tools/book_options.py")
            continue
        for family, path, style in [(n, p, s) for n, paths in faces for p, s in zip(paths, ("normal", "italic"))]:
            opt = subset.Options(flavor="woff2", layout_features=["*"], notdef_outline=True)
            font = subset.load_font(path, opt)
            s = subset.Subsetter(opt); s.populate(text=text); s.subset(font)
            b = io.BytesIO(); subset.save_font(font, b, opt)
            css += (f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) "
                    f"format('woff2');font-style:{style};font-weight:200 800}}\n")
        ready.add(o["id"])
    return css, ready


def options(ready):
    out = []
    for o in book_text.OPTIONS:
        trial = book_text.trial_id(o)
        if trial and trial not in ready:
            continue
        out.append(dict(id=o["id"], name=o["name"], what=o["what"], dw=o["dw"], ls=o["ls"], ws=o["ws"],
                        fam=f"Arbux {trial}" if trial else None,
                        mono=f"Arbux {trial} Mono" if trial and "commit" in o else None, small="shapes" in o))
    return out


def book_html():
    """(chapter menu, book) as HTML."""
    row = lambda b: f'<div class="r">{book_text.to_html(*b)}</div>'
    menu, body = [], []
    for i, (title, blocks) in enumerate(book_text.chapters(), 1):
        t = html.escape(title)
        menu.append(f'<option value="ch{i}">{t}</option>')
        body.append(f'<section aria-labelledby="ch{i}"><div class="r"><h3 id="ch{i}">{t}</h3></div>{"".join(map(row, blocks))}</section>')
    menu.append('<option value="lang">Other languages</option>')
    body.append('<div class="r"><h3 id="lang">Other languages</h3></div>')
    for code, name, source, blocks in book_text.languages():
        body.append(f'<section lang="{code}"><div class="r"><h4>{html.escape(name)}</h4></div>{"".join(map(row, blocks))}'
                    f'<p class="src" lang="en">{html.escape(source)}</p></section>')
    return "".join(menu), "\n".join(body)


CHALLENGES = [
    ("Look-alike letters", "Il1| O0Q 5S 8B 2Z<br>rn m · cl d · vv w · b d p q"),
    ("Words that collide", "burn, bum; modern, modem<br>illicit, Illinois, 1lb, l0ve"),
    ("Awkward pairs", "AV To Ty We Yo LT P. r, f’ f)<br>Tomato, Wave, Yours, fjord"),
    ("Quotes and dashes", "“Oh!” she said—‘no’—it’s 9–5<br>«Oui», „Ja“, (yes), [no], …"),
    ("Numbers", "1,048.95 · $16.50 · 7:30 pm<br>2026-12-22 · 86% · 3 × 4 = 12"),
    ("Capitals", "DRINK ME · W. RABBIT<br>NATO, ILLUMINATION, HAWAII"),
    ("Accents", "Århus, Çeşme, Dvořák, naïve<br>Tiếng Việt, Ελλάδα, Ёлка"),
    ("Web and code", "https://ex-ample.org/a_b?c=1l<br>if (x != 0) { y[i] += 1; }"),
]
STYLES = [("Regular", ""), ("Bold", "font-weight:700"), ("Italic", "font-style:italic"), ("Mono", "font-family:'Arbux Mono',monospace")]
PASSAGE = ("The rabbit-hole went straight on like a tunnel for some way, and then dipped suddenly down, so suddenly that Alice had "
           "not a moment to think about stopping herself.")


def challenges_html():
    head = "".join(f'<th scope="col">{n}</th>' for n, _ in STYLES)
    rows = "".join(f'<tr><th scope="row">{name}</th>' + "".join(f'<td data-l="{n}" style="{css}">{text}</td>' for n, css in STYLES) + "</tr>"
                   for name, text in CHALLENGES)
    p = html.escape(PASSAGE)
    pairs = [("Left aligned", "Justified", p, p, "", "text-align:justify"),
             ("Line height 1.2", "Line height 1.6", p, p, "line-height:1.2", "line-height:1.6"),
             ("Dark on light", "Light on dark", p, p, "background:#fff;color:#15181c", "background:#121417;color:#eef0f2"),
             ("Emphasis", "Heading and list",
              "She was <em>very</em> late, <strong>very</strong> late, and <strong><em>very, very</em></strong> late. "
              "See <u>chapter 2</u>, <s>page 9</s> page 11, H<sub>2</sub>O and x<sup>2</sup>, or type <code>open door</code>.",
              '<b class="hh">What Alice drank</b><ol><li>Cherry-tart and custard</li><li>Pine-apple, roast turkey</li><li>Toffee and hot buttered toast</li></ol>', "", "")]
    cards = "".join(f'<div class="pair"><div><span class="lab">{a}</span><div class="cell" style="{ca}">{ta}</div></div>'
                    f'<div><span class="lab">{b}</span><div class="cell" style="{cb}">{tb}</div></div></div>' for a, b, ta, tb, ca, cb in pairs)
    return f'<table class="chal"><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table><div class="pairs">{cards}</div>'


def band(m, screen, lo, hi):
    """Average misreads per 1,000 over the sizes from lo to hi."""
    v = [n for k, n in m.items() if k.startswith(screen) and lo <= int(k.split("-")[1]) <= hi]
    return sum(v) / len(v)


def mono_html(f):
    path = f"{book_text.BOOK}/scores-mono.json"
    if not os.path.exists(path):
        return ""
    vs = json.load(open(path, encoding="utf-8"))["versions"]
    rows = "".join(f'<tr{" class=best" if v["id"] == "today" else ""}><th scope="row">{html.escape(v["name"])}</th>'
                   f'<td data-l="Tiny">{f(band(v["misreads"], "sharp", 4, 6))}</td><td data-l="Small">{f(band(v["misreads"], "standard", 8, 11))}</td>'
                   f'<td data-l="Reading">{f(band(v["misreads"], "standard", 12, 16))}</td></tr>' for v in vs)
    return ('<h3>Arbux Mono</h3><p class="note">Misread letters per 1,000, on the same passages and at the same sizes.</p>'
            f'<table class="score stack"><thead><tr><th>Version</th><th>Tiny</th><th>Small</th><th>Reading</th></tr></thead><tbody>{rows}</tbody></table>')


def scores_html():
    path = f"{book_text.BOOK}/scores.json"
    if not os.path.exists(path):
        return "<p>No scores yet. Run <code>python3 tools/qa_book.py</code>.</p>"
    d = json.load(open(path, encoding="utf-8"))
    vs = d["versions"]
    by = {v["id"]: v for v in vs}
    avg = lambda v, keys: sum(v["misreads"][k] for k in keys) / len(keys)
    tiny = [k for k in vs[0]["misreads"] if k.startswith("sharp-") and int(k[6:]) <= 6]
    small = [k for k in vs[0]["misreads"] if k.startswith("standard-") and int(k[9:]) <= 11]
    read = [k for k in vs[0]["misreads"] if k.startswith("standard-") and int(k[9:]) >= 12]
    own = sorted((v for v in vs if not v["ref"]), key=lambda v: avg(v, tiny + small))
    today = by["today"]
    # an open choice compares today with the recommended option; otherwise the earlier font with today's
    best = by.get(book_text.RECOMMENDED, today)
    old = today if best is not today else by.get("before", today)
    f = lambda x: f"{x:.1f}"
    rows = "".join(
        f'<tr{" class=best" if v is best else ""}><th scope="row"><i class="k" style="--c:var(--s{SHOWN.index(v["id"]) + 1 if v["id"] in SHOWN else 0})"></i>'
        f'{html.escape(v["name"])}</th><td data-l="Tiny">{f(avg(v, tiny))}</td><td data-l="Small">{f(avg(v, small))}</td>'
        f'<td data-l="Reading">{f(avg(v, read))}</td><td data-l="Gaps">{v["gaps"]["16"]["vary"]:.1%}</td><td data-l="Colour">{v["colour"]:.1%}</td>'
        f'<td data-l="Letters">{v["per_line"]:.0f}</td><td data-l="Pages">{v["pages_16px"]:.0f}</td></tr>'
        for v in own + [v for v in vs if v["ref"]])
    keys = list(vs[0]["misreads"])
    full = "".join(f'<tr><th scope="row">{html.escape(v["name"])}</th>' + "".join(f'<td>{f(v["misreads"][k])}</td>' for k in keys) + "</tr>" for v in vs)
    head = "".join(f'<th scope="col">{k.split("-")[1]}px {k.split("-")[0]}</th>' for k in keys)
    what = "".join(f"<li><b>{html.escape(o['name'])}:</b> {html.escape(o['what'])}.</li>" for o in book_text.OPTIONS)
    mix = lambda v, k: ", ".join(f"{a} as {b} ({n})" for a, b, n in v["mixups"][k] if a.isalpha() and b.isalpha() and "nothing" not in (a, b))
    top = lambda v, k: ", ".join(mix(v, k).split(", ")[:4]) or "none"
    chart = dict(versions=[dict(id=v["id"], name=v["name"], ref=v["ref"], slot=SHOWN.index(v["id"]) + 1 if v["id"] in SHOWN else 0, m=v["misreads"]) for v in vs])
    refs = " and ".join(v["name"] for v in vs if v["ref"])
    if best is not today:
        title = f"Recommended: {best['name']}, for small text"
    else:
        title = "Small text is clearer than before" if avg(today, tiny) < avg(old, tiny) - 1 else "How well today’s font reads"
    return f"""<h2>{title}</h2>
<p class="lead">Arbux Sans: letters misread per 1,000, averaged over tiny text (4 to 6px, sharp screen): <b>{f(avg(old, tiny))} {"today" if old is today else "before"}, {f(avg(best, tiny))} {"today" if best is today else "with " + best["name"]}</b>.
{html.escape(book_text.RECOMMENDED_WHY)} From 12px up, all versions read well.</p>
<ul class="what">{what}</ul>
<h3>Misread letters per 1,000, by text size</h3>
<p class="note">Lower is better. Hover or tap a chart for the numbers.{f" {refs} is another open font, shown as a yardstick." if refs else ""}</p>
<div class="legend" id="legend"></div>
<div class="charts"><figure><figcaption>Sharp screen (Mac or phone)</figcaption><svg id="cSharp" role="img" aria-label="Misreads by size on a sharp screen; the numbers are in the table below"></svg></figure>
<figure><figcaption>Standard screen</figcaption><svg id="cStd" role="img" aria-label="Misreads by size on a standard screen; the numbers are in the table below"></svg></figure></div>
<h3>Arbux Sans scorecard</h3>
<table class="score stack"><thead><tr><th>Version</th><th>Tiny</th><th>Small</th><th>Reading</th><th>Gaps</th><th>Colour</th><th>Letters</th><th>Pages</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note"><b>Tiny, Small, Reading:</b> misreads per 1,000 at 4 to 6px (sharp), 8 to 11px and 12 to 16px (standard). <b>Gaps:</b> how much the space between letters varies.
<b>Colour:</b> how much the darkness varies along a line. <b>Letters:</b> letters per line in a {34}em column. <b>Pages:</b> 900px screens for the book’s prose at 16px. For Gaps and Colour, lower is more even.</p>
{mono_html(f)}
<h3>What gets misread at 5px on a sharp screen</h3>
<ul class="what"><li><b>{old['name']}:</b> {top(old, "sharp-5")}.</li><li><b>{best['name']}:</b> {top(best, "sharp-5")}.</li></ul>
<details><summary>All the numbers</summary><div class="scroll"><table><thead><tr><th>Version</th>{head}</tr></thead><tbody>{full}</tbody></table></div></details>
<h3>What these scores can’t show</h3>
<ul class="what"><li>A text recognition program did the reading, not people. It can’t judge comfort, speed, tiredness or how a dyslexic reader finds the page.</li>
<li>It reads letter by letter with its dictionary off. People guess from the whole word, so they misread less than this.</li>
<li>It read {d["pages"]} stretches from across the book, about {round(d["words"], -2):,} words, in Regular and italic. Differences of a point or so between versions are noise. Bold was not scored.</li>
<li>Pages were drawn by Chromium without hinting, as Macs and iPhones do. Windows will differ a little.</li></ul>
<script type="application/json" id="scoreData">{json.dumps(chart)}</script>"""


CSS = """
:root{--s0:light-dark(#8a919a,#8d959e);--s1:light-dark(#257de0,#338ced);--s2:light-dark(#f47230,#e76624);--s3:light-dark(#00b894,#00a888);--s4:light-dark(#f2a600,#d28e05)}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
[hidden]{display:none!important}
.top{background:#b93a24;color:#fff;display:flex;align-items:center;gap:4px 20px;padding:0 max(2vw,12px);min-height:52px}
.top h1{font-size:19px;margin:0;line-height:1.1}
.tabs{display:flex;gap:4px}
.tabs button{font:600 16px/1 'Arbux Sans',sans-serif;color:#fff;background:none;border:0;border-bottom:3px solid transparent;border-top:3px solid transparent;min-height:52px;padding:0 12px;cursor:pointer}
.tabs button[aria-selected=true]{border-bottom-color:#fff}.tabs button:focus-visible{outline-color:#fff;outline-offset:-4px}
.chal{width:100%;border-collapse:collapse;table-layout:fixed;font-size:16px}
.chal th,.chal td{border-top:1px solid var(--line);padding:8px 10px 8px 0;text-align:left;vertical-align:top;overflow-wrap:anywhere}
.chal thead td,.chal thead th{border:0}.chal th,.pairs .lab{font-size:14px;font-weight:600;color:var(--mute)}
.pairs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,480px),1fr));gap:20px;margin-top:20px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.cell{background:var(--soft);border-radius:8px;padding:12px;margin-top:4px}
.cell .hh{font-size:22px}.cell ol{margin:6px 0;padding-left:1.4em}.cell code{font-family:'Arbux Mono',monospace}
#p-book{padding-bottom:var(--barh,120px)}
.stage{overflow-x:auto;background:var(--soft)}
.frame{margin:0 auto;background:var(--pg);color:var(--pi);min-height:100vh;padding:24px max(16px,3%) 60px}
.frame.dev{outline:1px solid var(--line)}
.frame{--pg:var(--bg);--pi:var(--ink)}.frame[data-page=white]{--pg:#fff;--pi:#15181c}.frame[data-page=cream]{--pg:#f8f0dc;--pi:#2b2418}.frame[data-page=dark]{--pg:#121417;--pi:#e4e7ea}
#bk{max-width:max(34em,340px);margin:0 auto;font-optical-sizing:none}
#bk.two{max-width:calc(max(34em,340px)*2 + 32px)}
#bk p{margin:0 0 .7em}#bk h3{font-size:1.5em;line-height:1.2;margin:1.6em 0 .6em;font-weight:inherit}#bk h4{font-size:1.15em;margin:1.2em 0 .4em;font-weight:inherit}
#bk .verse{white-space:pre-wrap;margin-left:1.5em}#bk .brk{text-align:center;letter-spacing:.5em}
#bk .src{font:14px/1.4 'Arbux Sans',sans-serif;opacity:.75}
#bk.two .r{display:grid;grid-template-columns:1fr 1fr;gap:0 32px}.names{display:none}
.names.on{display:grid;grid-template-columns:1fr 1fr;gap:0 32px;position:sticky;top:0;background:var(--pg);font:600 14px/2.4 'Arbux Sans',sans-serif;max-width:none;margin:0 auto;z-index:2}
.stack2 #bk.two .r{grid-template-columns:1fr}.stack2 #bk.two .r>.cp2{border-left:3px solid var(--acc);padding-left:8px;margin-bottom:10px}
.stack2 .names.on{grid-template-columns:auto auto;justify-content:start}.stack2 .names span:last-child{border-left:3px solid var(--acc);padding-left:8px}
.bar{position:fixed;inset:auto 0 0 0;z-index:9;background:var(--bg);border-top:1px solid var(--line);padding:6px max(2vw,10px) calc(6px + env(safe-area-inset-bottom));display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px 14px}
.bar button,.bar select,.pop select{font:500 15px/1 'Arbux Sans',sans-serif;min-height:44px;min-width:44px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);padding:0 10px;cursor:pointer}
.seg{display:flex}.seg button{border-radius:0;margin-left:-1px}.seg button:first-child{border-radius:10px 0 0 10px;margin:0}.seg button:last-child{border-radius:0 10px 10px 0}
.seg button[aria-checked=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.size{display:flex;gap:4px}.size select{width:84px}#bch{width:150px}
#hint{flex-basis:100%;text-align:center;font-size:14px;line-height:1.3;color:var(--mute);margin:0}
.pop{position:fixed;inset:auto 0 calc(var(--barh,120px) + 8px) 0;margin:0 auto;width:min(420px,calc(100vw - 20px));max-height:70vh;overflow:auto;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:0 8px 30px rgba(0,0,0,.25)}
.pop label{display:grid;grid-template-columns:8em 1fr;align-items:center;gap:10px;font-size:15px;padding:3px 0}
#p-scores .wrap{max-width:1000px}.lead{font-size:19px;max-width:60ch;margin:0 0 12px}.what{margin:0 0 12px;padding-left:1.2em;max-width:75ch}
.legend{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:15px}.k{display:inline-block;width:14px;height:4px;border-radius:2px;background:var(--c);margin-right:7px;vertical-align:middle}
.charts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:20px;margin:10px 0}figure{margin:0;position:relative}figcaption{font-weight:600;font-size:15px}
.charts svg{width:100%;height:260px;display:block;touch-action:pan-y}.charts text{font:13px 'Arbux Sans',sans-serif;fill:var(--mute)}
.tip{position:absolute;top:24px;pointer-events:none;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:6px 10px;font-size:14px;line-height:1.5;box-shadow:0 4px 14px rgba(0,0,0,.18);white-space:nowrap}
#p-scores table{border-collapse:collapse;width:100%;font-size:15px;font-feature-settings:'tnum'}#p-scores th,#p-scores td{text-align:left;padding:8px 10px 8px 0;border-bottom:1px solid var(--line)}.best{font-weight:700}
.scroll{overflow-x:auto}#p-scores .scroll th,#p-scores .scroll td{white-space:nowrap;padding-right:16px}summary{min-height:44px;line-height:44px;cursor:pointer}
@media (max-width:760px){.ctl{position:static}.top{gap:8px}.top h1{font-size:16px}.tabs button{padding:0 9px}
.bar{gap:6px 8px}.size select{width:70px;padding:0 4px}#bch{width:76px}.bar button{padding:0 8px}
.chal,.chal tbody,.chal tr{display:block}.chal thead{display:none}.chal tr{border-top:1px solid var(--line);padding:8px 0;display:grid;grid-template-columns:1fr 1fr;gap:4px 14px}.chal th{grid-column:1/-1}.chal th,.chal td{border:0;padding:2px 0;font-size:15px}.chal td::before{content:attr(data-l);display:block;font:13px 'Arbux Sans',sans-serif;color:var(--mute)}
#p-scores .stack thead{display:none}#p-scores .stack tr{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--line);padding:8px 0}#p-scores .stack th{grid-column:1/-1}#p-scores .stack th,#p-scores .stack td{border:0;padding:2px 0}#p-scores .stack td::before{content:attr(data-l);display:block;font-size:13px;font-weight:400;color:var(--mute)}}
"""


def book_panel(opts):
    menu, body = book_html()
    seg = "".join(f'<button role="radio" aria-checked="{"true" if i == 0 else "false"}" data-v="{i}">{html.escape(o["name"])}</button>' for i, o in enumerate(opts))
    cmp_ = '<option value="-1">Off</option>' + "".join(f'<option value="{i}">{html.escape(o["name"])}</option>' for i, o in enumerate(opts))
    size = "".join(f'<option value="{p}"{" selected" if p == 9 else ""}>{p}pt</option>' for p in SIZES)
    sel = lambda i, label, o: f'<label>{label} <select id="{i}">{o}</select></label>'
    opt = lambda items: "".join(f'<option value="{v}">{t}</option>' for v, t in items)
    return f"""<div class="stage" id="stage"><div class="frame" id="frame"><div class="names" id="names" aria-hidden="true"><span></span><span></span></div>
<article id="bk" aria-label="Alice’s Adventures in Wonderland, by Lewis Carroll"><div class="r"><h3>Alice’s Adventures in Wonderland</h3></div><div class="r"><p>Lewis Carroll, 1865</p></div>
{body}</article></div></div>
<div class="bar" id="bar" role="group" aria-label="Book controls">
<p id="hint" aria-live="polite"></p>
<div class="seg" role="radiogroup" aria-label="Version" id="seg">{seg}</div>
<div class="size"><button id="bsm" aria-label="Smaller text" title="Smaller text (−)">−</button><select id="bsz" aria-label="Text size">{size}</select><button id="bbg" aria-label="Larger text" title="Larger text (+)">+</button></div>
<select id="bch" aria-label="Go to chapter">{menu}</select>
<button popovertarget="bpop" title="Weight, style, screen width and side by side">Settings</button>
</div>
<div class="pop" id="bpop" popover aria-label="Book settings">
{sel("bcmp", "Side by side", cmp_)}
{sel("bvw", "Screen", opt([("fit", "This screen"), ("390", "Phone (390px)"), ("1280", "Desktop (1280px)")]))}
{sel("bw", "Weight", opt([(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]).replace('"400"', '"400" selected'))}
{sel("bit", "Style", opt([("normal", "Upright"), ("italic", "Italic")]))}
{sel("bfm", "Font", opt([("Arbux Sans", "Arbux Sans"), ("Arbux Mono", "Arbux Mono"), ("Arbux Micro", "Arbux Micro (pixel font)"), ("system-ui", "This device’s font")]))}
{sel("blh", "Line height", opt([("1.4", "1.4"), ("1.5", "1.5"), ("1.6", "1.6"), ("1.8", "1.8")]).replace('"1.6"', '"1.6" selected'))}
{sel("bpg", "Page", opt([("auto", "Match the site"), ("white", "White"), ("cream", "Cream"), ("dark", "Dark")]))}
</div>"""


JS = r"""
const VERS=/*VERS*/[];
{
const $=i=>document.getElementById(i),tabs=[...document.querySelectorAll('[role=tab]')];
const show=n=>{for(const t of tabs){const on=t.dataset.t===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;$('p-'+t.dataset.t).hidden=!on}
 if(n==='book')fit();dispatchEvent(new Event('tabshown'))};
const route=()=>{const n=location.hash.slice(1);show(tabs.some(t=>t.dataset.t===n)?n:'samples')};
const pos={};let cur='samples';
const go=n=>{pos[cur]=scrollY;cur=n;history.replaceState(null,'','#'+n);show(n);scrollTo(0,pos[n]||0)};
tabs.forEach((t,i)=>{t.addEventListener('click',()=>go(t.dataset.t));
 t.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){const u=tabs[(i+d+tabs.length)%tabs.length];u.focus();go(u.dataset.t)}})});
addEventListener('hashchange',()=>{route();cur=tabs.find(t=>t.getAttribute('aria-selected')==='true').dataset.t});

const bk=$('bk'),frame=$('frame'),names=$('names'),seg=[...$('seg').children];let v=0;
const rows=[...bk.querySelectorAll('.r')];
function fit(){document.documentElement.style.setProperty('--barh',$('bar').offsetHeight+'px')}
// the line being read stays put when a setting changes
function hold(change){const lead=rows.find(r=>r.getBoundingClientRect().bottom>90),y=lead&&lead.getBoundingClientRect().top;
 const h=lead&&lead.getBoundingClientRect().height,into=h&&y<90?(90-y)/h:0;change();
 if(lead&&scrollY>40){const r=lead.getBoundingClientRect();scrollBy(0,into?r.top+into*r.height-90:r.top-y)}}
function look(i){const o=VERS[i],fam=$('bfm').value,px=$('bsz').value*4/3,own=fam==='Arbux Sans'?o.fam:fam==='Arbux Mono'?o.mono:null,micro=fam==='Arbux Micro';
 const w=Math.min(800,+$('bw').value+(fam.startsWith('Arbux')?o.dw:0));
 return{fontFamily:fam==='system-ui'?'system-ui,sans-serif':"'"+(own||fam)+"',system-ui,sans-serif",fontWeight:micro?400:w,fontStyle:micro?'normal':$('bit').value,
  letterSpacing:o.ls?o.ls+'em':'normal',wordSpacing:o.ws?o.ws+'em':'normal',fontVariationSettings:"'opsz' "+Math.max(5,Math.min(72,px))}}
function draw(){const c=+$('bcmp').value,two=c>=0,vw=$('bvw').value,pt=+$('bsz').value,px=pt*4/3,fam=$('bfm').value;
 Object.assign(bk.style,look(v),{fontSize:pt+'pt',lineHeight:$('blh').value});
 bk.classList.toggle('two',two);
 if(two&&!bk.querySelector('.cp2'))rows.forEach(r=>{const k=r.firstElementChild.cloneNode(true);k.removeAttribute('id');k.classList.add('cp2');k.setAttribute('aria-hidden','true');r.append(k)});
 if(!two)bk.querySelectorAll('.cp2').forEach(k=>k.remove());
 if(two){let s=$('cp2css');if(!s){s=document.createElement('style');s.id='cp2css';document.head.append(s)}
  const l=look(c);s.textContent='#bk .cp2{font-family:'+l.fontFamily+';font-weight:'+l.fontWeight+';letter-spacing:'+l.letterSpacing+';word-spacing:'+l.wordSpacing+'}'}
 names.classList.toggle('on',two);if(two){names.children[0].textContent=VERS[v].name;names.children[1].textContent=VERS[c].name;
  names.style.maxWidth='calc(max('+34*px+'px,340px)*2 + 32px)'}
 frame.classList.toggle('dev',vw!=='fit');frame.style.width=vw==='fit'?'auto':vw+'px';frame.dataset.page=$('bpg').value;
 frame.classList.toggle('stack2',two&&frame.offsetWidth<620);
 const st=$('stage');names.style.position=st.scrollWidth>st.clientWidth?'static':'';st.style.overflowX=vw==='fit'||+vw<=document.documentElement.clientWidth?'visible':'auto';
 if(st.style.overflowX==='auto')st.scrollLeft+=bk.getBoundingClientRect().left-16;
 seg.forEach((b,i)=>{b.setAttribute('aria-checked',i===v);b.tabIndex=i===v?0:-1});
 const o=VERS[v];$('hint').textContent=fam==='Arbux Micro'?(pt%6?'Arbux Micro is only crisp at 6pt and its multiples.':'Arbux Micro, the pixel font.')
  :fam==='system-ui'?'This device’s own font, for comparison.'
  :fam==='Arbux Mono'&&o.fam&&!o.mono?'This version changes Arbux Sans only, so Mono looks the same as Today.'
  :o.small&&px>=16?o.name+' looks the same as Today from 12pt up. Try a smaller size.':o.what+'.';
 $('hint').prepend(pt+'pt is '+(+px.toFixed(1))+'px on screen. ');
 fit()}
const set=()=>hold(draw);
seg.forEach((b,i)=>{b.addEventListener('click',()=>{v=i;set()});
 b.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){v=(i+d+seg.length)%seg.length;set();seg[v].focus()}})});
for(const i of['bsz','bcmp','bvw','bw','bit','bfm','blh','bpg'])$(i).addEventListener('change',set);
const step=d=>{const s=$('bsz');s.selectedIndex=Math.max(0,Math.min(s.length-1,s.selectedIndex+d));set()};
$('bsm').addEventListener('click',()=>step(-1));$('bbg').addEventListener('click',()=>step(1));
$('bch').addEventListener('change',e=>{const h=$(e.target.value);scrollTo(0,h.getBoundingClientRect().top+scrollY-50)});
let tick=0;addEventListener('scroll',()=>{if(cur!=='book'||tick)return;tick=1;requestAnimationFrame(()=>{tick=0;
 let at='ch1';for(const o of $('bch').options)if($(o.value).getBoundingClientRect().top<120)at=o.value;$('bch').value=at})},{passive:true});
addEventListener('keydown',e=>{if(cur!=='book'||/SELECT|INPUT/.test(e.target.tagName)||e.metaKey||e.ctrlKey||e.altKey)return;
 if(e.key>=1&&e.key<=seg.length){v=e.key-1;set()}else if(e.key==='+'||e.key==='=')step(1);else if(e.key==='-')step(-1)});
addEventListener('resize',()=>{fit();frame.classList.toggle('stack2',+$('bcmp').value>=0&&frame.offsetWidth<620)});
draw();route();cur=tabs.find(t=>t.getAttribute('aria-selected')==='true').dataset.t;

const data=$('scoreData')&&JSON.parse($('scoreData').textContent);
if(data){
 const col=s=>'var(--s'+s.slot+')',V=data.versions;
 $('legend').innerHTML=V.map(s=>'<span><i class="k" style="--c:'+col(s)+'"></i>'+s.name+'</span>').join('');
 const max=Math.ceil(Math.max(...V.flatMap(s=>Object.values(s.m)))/10)*10;
 const chart=(id,screen)=>{const svg=$(id),keys=Object.keys(V[0].m).filter(k=>k.startsWith(screen)),fig=svg.parentNode;
  const tip=document.createElement('div');tip.className='tip';tip.hidden=true;fig.append(tip);
  const paint=()=>{const W=svg.clientWidth,H=260;if(!W)return;const L=30,R=14,T=14,B=30,x=i=>L+(W-L-R)*i/(keys.length-1),y=n=>T+(H-T-B)*(1-n/max);
   let h='';for(let n=0;n<=max;n+=10)h+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+y(n)+'" y2="'+y(n)+'" stroke="var(--line)"/><text x="'+(L-6)+'" y="'+(y(n)+4)+'" text-anchor="end">'+n+'</text>';
   keys.forEach((k,i)=>h+='<text x="'+x(i)+'" y="'+(H-8)+'" text-anchor="middle">'+k.split('-')[1]+'px</text>');
   for(const s of[...V].reverse())h+='<polyline fill="none" stroke="'+col(s)+'" stroke-width="2" stroke-linejoin="round"'+(s.ref?' stroke-dasharray="5 4"':'')+' points="'+keys.map((k,i)=>x(i)+','+y(s.m[k])).join(' ')+'"/>'
    +keys.map((k,i)=>'<circle cx="'+x(i)+'" cy="'+y(s.m[k])+'" r="4" fill="'+col(s)+'" stroke="var(--bg)" stroke-width="1.5"/>').join('');
   svg.innerHTML=h;
   svg.onpointermove=svg.onpointerdown=e=>{const p=e.clientX-svg.getBoundingClientRect().left,i=Math.max(0,Math.min(keys.length-1,Math.round((p-L)/(W-L-R)*(keys.length-1))));
    tip.innerHTML='<b>'+keys[i].split('-')[1]+'px</b><br>'+V.map(s=>'<i class="k" style="--c:'+col(s)+'"></i>'+s.name+': '+s.m[keys[i]].toFixed(1)).join('<br>');
    tip.hidden=false;const w=tip.offsetWidth;tip.style.left=Math.max(0,Math.min(W-w,x(i)+(x(i)>W/2?-w-12:12)))+'px'};
   svg.onpointerleave=()=>tip.hidden=true};
  addEventListener('tabshown',paint);addEventListener('resize',paint);paint()};
 chart('cSharp','sharp');chart('cStd','standard')}
}
"""
