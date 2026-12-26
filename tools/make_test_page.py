"""Write specimens/test.html: the full Arbux test page.

- Every family and style: Arbux Sans, Arbux Sans Italic, Arbux Mono (+ Italic), Arbux Micro.
- Weight and optical size controls, editable sample text.
- Waterfall from 3pt to 72pt.
- Common formatting challenges side by side in Regular, Bold, Italic and Mono.
- Book tab: the whole of Alice's Adventures in Wonderland, today's font and the options, 3pt to 72pt, phone and
  desktop widths. Scores tab: the readability checks (tools/qa_book.py). Both are written by book_tab.py.
- Every character in the fonts, grouped by Unicode block, each with its code point and Unicode
  name, exposed to screen readers (the glyph itself is hidden from them; the name is read).
"""
import base64, html, json, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
import book_tab
import build_var as bv
import webfonts
from webfonts import parts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = f"{ROOT}/build/var"


def font_file(path):
    """The font just built, or the released one in fonts/ when there is no build here."""
    released = f"{ROOT}/fonts/" + ("static/" if "/static/" in path else "variable/") + os.path.basename(path)
    return path if os.path.exists(path) else released


FONTS = [("Arbux Sans", f"{V}/ArbuxSans[opsz,wght].woff2", "normal", "200 800"),
         ("Arbux Sans", f"{V}/ArbuxSans-Italic[opsz,wght].woff2", "italic", "200 800"),
         ("Arbux Mono", f"{V}/ArbuxMono[opsz,wght].woff2", "normal", "200 800"),
         ("Arbux Mono", f"{V}/ArbuxMono-Italic[opsz,wght].woff2", "italic", "200 800"),
         ("Arbux Micro", f"{V}/static/ArbuxMicro-Regular.woff2", "normal", "400")]

def more_files(path):
    """The web files with the less common characters (tools/webfonts.py)."""
    return [p for _, p in parts(path)]


BLOCKS = [
    (0x20, 0x7F, "Basic Latin"),
    (0xA0, 0x100, "Latin-1 Supplement"),
    (0x100, 0x180, "Latin Extended-A"),
    (0x180, 0x250, "Latin Extended-B"),
    (0x250, 0x2B0, "IPA Extensions"),
    (0x2B0, 0x300, "Spacing Modifier Letters"),
    (0x300, 0x370, "Combining Accents"),
    (0x370, 0x400, "Greek"),
    (0x400, 0x530, "Cyrillic"),
    (0x1AB0, 0x1B00, "Combining Accents Extended"),
    (0x1C80, 0x1C90, "Cyrillic Extended-C"),
    (0x1D00, 0x1D80, "Phonetic Extensions"),
    (0x1D80, 0x1DC0, "Phonetic Extensions Supplement"),
    (0x1DC0, 0x1E00, "Combining Accents Supplement"),
    (0x1E00, 0x1F00, "Latin Extended Additional"),
    (0x1F00, 0x2000, "Greek Extended"),
    (0x2000, 0x2070, "General Punctuation"),
    (0x2070, 0x20A0, "Superscripts and Subscripts"),
    (0x20A0, 0x20D0, "Currency Symbols"),
    (0x20D0, 0x2100, "Combining Marks for Symbols"),
    (0x2100, 0x2150, "Letterlike Symbols"),
    (0x2150, 0x2190, "Number Forms"),
    (0x2190, 0x2200, "Arrows"),
    (0x2200, 0x2300, "Mathematical Operators"),
    (0x2300, 0x2400, "Miscellaneous Technical"),
    (0x2400, 0x2460, "Control Pictures and OCR"),
    (0x2460, 0x2500, "Enclosed Alphanumerics"),
    (0x2500, 0x2580, "Box Drawing"),
    (0x2580, 0x25A0, "Block Elements"),
    (0x25A0, 0x2600, "Geometric Shapes"),
    (0x2600, 0x2700, "Miscellaneous Symbols"),
    (0x2700, 0x27C0, "Dingbats"),
    (0x27C0, 0x2800, "Mathematical brackets"),
    (0x2800, 0x2900, "Braille Patterns"),
    (0x2900, 0x2980, "Supplemental Arrows-B"),
    (0x2980, 0x2A00, "Miscellaneous Mathematical Symbols-B"),
    (0x2A00, 0x2B00, "Supplemental Mathematical Operators"),
    (0x2B00, 0x2C00, "Miscellaneous Symbols and Arrows"),
    (0x2C60, 0x2C80, "Latin Extended-C"),
    (0x2DE0, 0x2E00, "Cyrillic Extended-A"),
    (0x2E00, 0x2E80, "Supplemental Punctuation"),
    (0xA640, 0xA6A0, "Cyrillic Extended-B"),
    (0xA700, 0xA720, "Modifier Tone Letters"),
    (0xA720, 0xA800, "Latin Extended-D"),
    (0xAB30, 0xAB70, "Latin Extended-E"),
    (0xFB00, 0xFB50, "Alphabetic Presentation Forms"),
    (0xFE20, 0xFE30, "Combining Half Marks"),
    (0xFF00, 0xFFF0, "Full-width Letters"),
    (0x10140, 0x10190, "Ancient Greek Numbers"),
    (0x101A0, 0x101A1, "Ancient Symbols"),
    (0x10780, 0x107C0, "Latin Extended-F"),
    (0x1D100, 0x1D200, "Musical Symbols"),
    (0x1D200, 0x1D250, "Ancient Greek Musical Notation"),
    (0x1D400, 0x1D800, "Mathematical Alphabets"),
    (0x1DF00, 0x1E000, "Latin Extended-G"),
    (0x1E030, 0x1E090, "Cyrillic Extended-D"),
    (0x1F000, 0x1F030, "Mahjong Tiles"),
    (0x1F030, 0x1F0A0, "Domino Tiles"),
    (0x1F0A0, 0x1F100, "Playing Cards"),
    (0x1F100, 0x1F200, "Enclosed Alphanumeric Supplement"),
    (0x1F650, 0x1F680, "Ornamental Dingbats"),
    (0x1F700, 0x1F780, "Alchemical Symbols"),
    (0x1F780, 0x1F800, "Geometric Shapes Extended"),
    (0x1F800, 0x1F900, "Supplemental Arrows-C"),
    (0x1FB00, 0x1FC00, "Symbols for Legacy Computing"),
]


def main():
    everyday = set(TTFont(font_file(FONTS[0][1])).getBestCmap())
    more = [set(TTFont(font_file(p)).getBestCmap()) for p in more_files(FONTS[0][1])]
    cmap = everyday.union(*more)
    groups = []
    for lo, hi, title in BLOCKS:
        cps = [u for u in sorted(cmap) if lo <= u < hi and u != 0x20 and unicodedata.category(chr(u)) not in ("Zs", "Cf")]
        if cps:
            groups.append((title, [(u, unicodedata.name(chr(u), f"U+{u:04X}").title()) for u in cps]))
    total = sum(len(c) for _, c in groups)

    ff = ""
    for fam, path, style, weight in FONTS:
        b = base64.b64encode(open(font_file(path), "rb").read()).decode()
        ff += f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b}) format('woff2');font-style:{style};font-weight:{weight}}}\n"
        if "Micro" not in fam:
            for file, codes in zip(more_files(path), more):
                b = base64.b64encode(open(font_file(file), "rb").read()).decode()
                ff += (f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b}) format('woff2');font-style:{style};"
                       f"font-weight:{weight};unicode-range:{webfonts.unicode_range(codes)}}}\n")
    trial_ff, ready = book_tab.trial_faces()
    opts = book_tab.options(ready)

    chars = []
    for title, cps in groups:
        gid = title.lower().replace(" ", "-")
        items = "".join(
            f'<li><span class="g" aria-hidden="true">{"\u25cc" if 0x300 <= u < 0x370 else ""}{html.escape(chr(u))}</span>'
            f'<span class="cp" aria-hidden="true">{u:04X}</span>'
            f'<span class="sr">U+{u:04X} {html.escape(n)}</span></li>' for u, n in cps)
        chars.append(f'<section class="blk" aria-labelledby="{gid}"><h3 id="{gid}">{html.escape(title)} '
                     f'<span class="n">({len(cps)})</span></h3><ul class="chars" role="list">{items}</ul></section>')

    PT = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 36, 42, 48, 60, 72]
    # fill the short placeholders first: base64 font data could contain them by chance
    page = TEMPLATE.replace("TOTAL", str(total)).replace("Build VERSION", f"Build {bv.VERSION:.3f}").replace("PTS", json.dumps(PT)) \
        .replace("<!--CHARS-->", "\n".join(chars)) \
        .replace("<!--CHALLENGES-->", book_tab.challenges_html()).replace("<!--SCORES-->", book_tab.scores_html()) \
        .replace("<!--BOOK-->", book_tab.book_panel(opts)).replace("/*BOOKCSS*/", book_tab.CSS) \
        .replace("/*BOOKJS*/", book_tab.JS.replace("/*VERS*/[]", json.dumps(opts))).replace("/*FF*/", ff + trial_ff, 1)
    open(f"{ROOT}/specimens/test.html", "w").write(page)
    print("ok", len(page), total, "characters")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux test page</title>
<meta name="claude:search" content="A full test page for the Arbux font family: Arbux Sans, Sans Italic, Mono, Mono Italic and the Micro pixel font. Controls for family, italic, weight and optical size, editable sample text, a size waterfall from 3 to 72 points, common formatting challenges side by side, and every character in the fonts with its Unicode code point and name for screen readers. A Book tab shows the whole of Alice's Adventures in Wonderland in today's font or a trial version, at any size, in phone or desktop width. A Scores tab ranks the versions by automatic readability checks.">
<style>
/*FF*/
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#f6f7f9,#1c1f23);--line:light-dark(#d9dce1,#353a40)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux Sans',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(20px,3vw,40px) max(4vw,16px)}.wrap{max-width:1240px;margin:0 auto}
h1{font-weight:700}
h2{font-size:26px;margin:0 0 8px;font-weight:600}h3{font-size:19px;margin:22px 0 8px;font-weight:600}h3 .n{color:var(--mute);font-weight:400}
.ctl{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;margin:0 calc(-1*max(4vw,16px));padding:8px max(4vw,16px);position:sticky;top:0;z-index:5;background:var(--bg);box-shadow:0 6px 12px -10px rgba(0,0,0,.4)}
.ctl label{display:flex;gap:8px;align-items:center;font-size:15px}
.ctl .grow{flex:1 1 200px}
select,input[type=text]{font:inherit;font-size:15px;min-height:40px;padding:4px 10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
input[type=range]{flex:1;accent-color:var(--acc);min-height:44px}
input[type=checkbox]{accent-color:var(--acc);width:20px;height:20px}
.read{font-weight:700;min-width:6ch}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.note{color:var(--mute);font-size:15px;margin:4px 0 12px;max-width:75ch}
#sample{width:100%;font:inherit;font-size:16px;min-height:44px}
.fall .row{display:grid;grid-template-columns:7.5em 1fr;gap:10px;align-items:baseline;border-top:1px solid var(--line);padding:3px 0}
.fall .lab{color:var(--mute);font:600 13px/1.2 'Arbux Sans',sans-serif;font-style:normal;font-variation-settings:'opsz' 16}
.fall .txt{white-space:nowrap;overflow:hidden;text-overflow:clip;line-height:1.3}
.fall .cmp{display:none;color:var(--mute)}.cmpon .fall .cmp{display:block;font-family:system-ui,sans-serif!important}
.para{max-width:68ch}
.chars{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:4px}
.chars li{background:var(--soft);border-radius:8px;padding:6px 2px 4px;text-align:center;display:flex;flex-direction:column;align-items:center}
.chars .g{font-size:30px;line-height:1.2;min-height:1.2em}
.chars .cp{font:11px/1 ui-monospace,monospace;color:var(--mute)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
footer{color:var(--mute);font-size:14px}
.feat .frow{display:grid;grid-template-columns:minmax(10em,16em) 1fr 1fr;gap:6px 18px;align-items:baseline;border-top:1px solid var(--line);padding:6px 0;font-size:22px}
.feat .lab{color:var(--mute);font:600 14px/1.3 'Arbux Sans',sans-serif}
@media (max-width:640px){.feat .frow{grid-template-columns:1fr}}
/*BOOKCSS*/</style></head><body>
<header class="top"><h1>Arbux</h1><div class="tabs" role="tablist" aria-label="Test page">
<button role="tab" id="t-samples" data-t="samples" aria-controls="p-samples" aria-selected="true">Samples</button>
<button role="tab" id="t-book" data-t="book" aria-controls="p-book" aria-selected="false" tabindex="-1">Book</button>
<button role="tab" id="t-scores" data-t="scores" aria-controls="p-scores" aria-selected="false" tabindex="-1">Scores</button>
</div></header>
<main>
<div id="p-samples" role="tabpanel" aria-labelledby="t-samples">
<div class="band" style="padding-bottom:0"><div class="wrap"><p class="note">Every family, style, weight and size, plus all TOTAL characters. Pick a family and style at the top; everything on the page follows. Screen readers announce each character by its Unicode name.</p></div></div>
<section class="band" style="padding-top:0" aria-labelledby="h-ctl"><div class="wrap">
<h2 id="h-ctl" class="sr">Controls</h2>
<div class="ctl" role="group" aria-label="Font controls">
<label>Family <select id="fam"><option>Arbux Sans</option><option>Arbux Mono</option><option>Arbux Micro</option></select></label>
<label><input type="checkbox" id="ital"> Italic</label>
<label class="grow" for="w">Weight <input id="w" type="range" min="200" max="800" step="1" value="400"></label><span class="read" id="wr" aria-live="polite"></span>
<label><input type="checkbox" id="auto" checked> Auto optical size</label>
<label class="grow" for="oz">Optical size <input id="oz" type="range" min="5" max="72" step="1" value="16" disabled></label><span class="read" id="ozr"></span>
<label><input type="checkbox" id="cmp"> Compare with system font</label>
<span role="group" aria-label="Typographic features" style="display:flex;flex-wrap:wrap;gap:4px 16px">
<label><input type="checkbox" class="fea" value="ss01"> Dyslexia b d p q (ss01)</label>
<label><input type="checkbox" class="fea" value="ss02"> Single-storey a (ss02)</label>
<label><input type="checkbox" class="fea" value="ss03"> Show hidden characters (ss03)</label>
<label><input type="checkbox" class="fea" value="tnum"> Tabular figures</label>
<label><input type="checkbox" class="fea" value="case"> Capital punctuation</label>
<label><input type="checkbox" class="fea" value="dlig"> fi fl ligatures (dlig, opt-in)</label>
</span>
</div>
<label for="sample" class="note" style="display:block;margin-top:14px">Sample text (edit to test your own)</label>
<input type="text" id="sample" value="Reading speed improves with open letter shapes. 0O 1lI Handgloves 1,048.95 Ærøskøbing Straße Dvořák Съешь ещё αλεπού → ✓ ★">
</div></section>
<section class="band" aria-labelledby="h-fall"><div class="wrap">
<h2 id="h-fall">Sizes from 3pt to 72pt</h2>
<p class="note">Points as set in CSS (1pt = 1.33px). Arbux Micro is a pixel font: it is only crisp at 6pt (8px) and whole multiples.</p>
<div class="fall" id="fall"></div>
</div></section>
<section class="band" aria-labelledby="h-chal"><div class="wrap">
<h2 id="h-chal">Formatting challenges, side by side</h2>
<p class="note">The spots where fonts usually go wrong, in four styles. These stay the same whatever is picked above.</p>
<!--CHALLENGES-->
</div></section>
<section class="band" aria-labelledby="h-fea"><div class="wrap">
<h2 id="h-fea">Features: off, then on</h2>
<p class="note">Each row shows the same text without, then with, the OpenType feature. In CSS: <code>font-feature-settings: "ss01"</code> and so on.</p>
<div class="feat" id="feat">
<div class="frow"><span class="lab">Dyslexia letters <code>ss01</code></span><span>bad dog, quip pod: bdpq</span><span style="font-feature-settings:'ss01'">bad dog, quip pod: bdpq</span></div>
<div class="frow"><span class="lab">Single-storey a <code>ss02</code></span><span>a cat ate an apple, ä á</span><span style="font-feature-settings:'ss02'">a cat ate an apple, ä á</span></div>
<div class="frow"><span class="lab">Hidden characters <code>ss03</code></span><span>pay&#x200B;pal.com, pay&#x202E;maS&#x202C;</span><span style="font-feature-settings:'ss03'">pay&#x200B;pal.com, pay&#x202E;maS&#x202C;</span></div>
<div class="frow"><span class="lab">Ligatures <code>dlig</code> (opt-in)</span><span>fifty flowers in the office</span><span style="font-feature-settings:'dlig'">fifty flowers in the office</span></div>
<div class="frow"><span class="lab">Fractions <code>frac</code></span><span>1/2 3/4 15/32 cup</span><span style="font-feature-settings:'frac'">1/2 3/4 15/32 cup</span></div>
<div class="frow"><span class="lab">Superscript <code>sups</code> / inferior <code>sinf</code></span><span>x2 + y3, H2O, CO2</span><span>x<span style="font-feature-settings:'sups'">2</span> + y<span style="font-feature-settings:'sups'">3</span>, H<span style="font-feature-settings:'sinf'">2</span>O, CO<span style="font-feature-settings:'sinf'">2</span></span></div>
<div class="frow"><span class="lab">Tabular figures <code>tnum</code></span><span>1111.11<br>8888.88</span><span style="font-feature-settings:'tnum'">1111.11<br>8888.88</span></div>
<div class="frow"><span class="lab">Capital punctuation <code>case</code></span><span>(HELLO) A-Z «OK» [X] H–M</span><span style="font-feature-settings:'case'">(HELLO) A-Z «OK» [X] H–M</span></div>
<div class="frow"><span class="lab">Built in</span><span>¹ ² ³ ¼ ½ ¾ ⅓ ⅞ ª º № ‰ ′ ″</span><span>∞ √ ∑ ∆ ∏ ∫ ∂ ◊ Ω µ ẞ</span></div>
</div>
</div></section>
<section class="band" aria-labelledby="h-para"><div class="wrap">
<h2 id="h-para">Paragraphs</h2>
<div class="para" id="para">
<p style="font-size:12pt">Good type disappears: the reader sees words, not letters. Open shapes, generous spacing and a tall x-height help readers with low vision and dyslexia, and they help everyone else too. <em>Italic is used for emphasis</em>, and <strong>bold for strong emphasis</strong>. Numbers line up: 1,048.95 — 3,141 — 2026-12-21.</p>
<p style="font-size:9pt">At small sizes the letters become taller, heavier and more open automatically, and spacing opens up from 10px down, so text stays readable when you zoom out of a map.</p>
<p style="font-size:14pt" lang="vi">Tiếng Việt: Người ở đây được những ước mơ ẩm ướt và hạnh phúc.</p>
<p style="font-size:14pt" lang="kk">Қазақ тілі: Әр адамның өз ұлттық мәдениеті бар. Ғылым, Үкімет, Һ, Ң, Ө.</p>
<p style="font-size:14pt" lang="ro">Română: Știința și țara își așteaptă răspunsul.</p>
<p style="font-size:16pt">Η γρήγορη καφέ αλεπού πηδάει πάνω από τον τεμπέλη σκύλο. Съешь же ещё этих мягких французских булок, да выпей же чаю.</p>
</div>
</div></section>
<section class="band" aria-labelledby="h-chars"><div class="wrap">
<h2 id="h-chars">All characters (TOTAL)</h2>
<p class="note">Shown in the current family, style and weight. Each tile gives the code point; screen readers read the full Unicode name.</p>
<div id="charwrap">
<!--CHARS-->
</div>
</div></section>
<footer class="band"><div class="wrap">Arbux Sans, Arbux Mono and Arbux Micro. Build VERSION for review: complete character set, stylistic sets and typesetting features. SIL Open Font License 1.1.</div></footer>
</div>
<div id="p-book" role="tabpanel" aria-labelledby="t-book" hidden>
<!--BOOK-->
</div>
<div id="p-scores" role="tabpanel" aria-labelledby="t-scores" hidden><div class="band"><div class="wrap">
<!--SCORES-->
</div></div></div>
</main>
<script>
{
const $=i=>document.getElementById(i);const PT=PTS;
const WN=[[200,'ExtraLight'],[300,'Light'],[400,'Regular'],[500,'Medium'],[600,'SemiBold'],[700,'Bold'],[800,'ExtraBold']];
PT.forEach(pt=>{const r=document.createElement('div');r.className='row';
 r.innerHTML='<span class="lab">'+pt+'pt · '+(pt*4/3).toFixed(pt<9?1:0)+'px</span>';
 const c=document.createElement('div');const t=document.createElement('div');t.className='txt';t.style.fontSize=pt+'pt';
 const s=document.createElement('div');s.className='txt cmp';s.style.fontSize=pt+'pt';s.setAttribute('aria-hidden','true');
 c.appendChild(t);c.appendChild(s);r.appendChild(c);$('fall').appendChild(r)});
function upd(){const fam=$('fam').value,micro=fam==='Arbux Micro';
 const w=micro?400:+$('w').value,it=$('ital').checked&&!micro,auto=$('auto').checked;
 $('w').disabled=micro;$('ital').disabled=micro;$('oz').disabled=auto||micro;
 const n=WN.reduce((b,x)=>Math.abs(x[0]-w)<Math.abs(b[0]-w)?x:b);$('wr').textContent=w+(w===n[0]?' '+n[1]:'');
 $('ozr').textContent=auto?'auto':$('oz').value;
 const css={fontFamily:"'"+fam+"',system-ui,sans-serif",fontWeight:w,fontStyle:it?'italic':'normal',
  fontOpticalSizing:auto?'auto':'none',fontVariationSettings:auto?'normal':"'opsz' "+$('oz').value,
  fontFeatureSettings:[...document.querySelectorAll('.fea')].map(c=>'"'+c.value+'" '+(c.checked?1:0)).join(',')};
 for(const el of [...document.querySelectorAll('.fall .txt:not(.cmp)'),$('para'),$('charwrap')])Object.assign(el.style,css);
 const fc={fontFamily:css.fontFamily,fontWeight:w,fontStyle:css.fontStyle};
 document.querySelectorAll('.feat .frow>span:not(.lab)').forEach(e=>Object.assign(e.style,fc));
 document.querySelectorAll('.fall .txt').forEach(t=>t.textContent=$('sample').value);
 document.body.classList.toggle('cmpon',$('cmp').checked)}
for(const i of ['fam','ital','w','auto','oz','cmp','sample'])$(i).addEventListener('input',upd);
document.querySelectorAll('.fea').forEach(c=>c.addEventListener('input',upd));
upd();
}
/*BOOKJS*/
</script>
<!-- puts the controls back after the published page is updated -->
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(e.id)was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script></body></html>"""

if __name__ == "__main__":
    main()
