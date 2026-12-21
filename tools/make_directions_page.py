"""Write specimens/directions.html: the three design directions, fonts inlined."""
import base64, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_preview import DIRECTIONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
faces = []
for k, d in DIRECTIONS.items():
    for wt, num in (("Regular", 400), ("Bold", 700)):
        b = base64.b64encode(open(f"{ROOT}/build/preview/ArbuxPreview{k}-{wt}.woff2", "rb").read()).decode()
        faces.append(f"@font-face{{font-family:'Arbux {k}';font-weight:{num};"
                     f"src:url(data:font/woff2;base64,{b}) format('woff2')}}")

INFO = {
    "A": ("Soft", "Classic humanist shapes with gently squared curves. Two-storey a, slashed zero. The calmest of the three for long reading."),
    "B": ("Round", "Wider, rounder and friendlier, with a taller lowercase. One-storey a and a dotted zero. Feels warm and approachable in UI."),
    "C": ("Clear", "Squarer curves and roomier spacing. b, d, p and q differ in shape, not just direction, to help dyslexic readers."),
}
cards = "".join(
    f"""<article class="card" style="font-family:'Arbux {k}',sans-serif">
<h2><span class="tag">{k}</span> {INFO[k][0]}</h2>
<p class="big">Ag Il1 O0</p>
<p class="pan">The quick brown fox jumps over the lazy dog.</p>
<p class="pan"><b>Sphinx of black quartz, judge my vow.</b></p>
<p class="why">{INFO[k][1]}</p>
</article>""" for k in DIRECTIONS)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux design directions</title>
<meta name="claude:search" content="A type specimen comparing three early design directions for an original rounded humanist sans-serif font. Readers switch between directions, compare them against common system fonts at sizes from 8 to 72 pixels, and check easily confused characters such as I, l and 1 or O and 0. It looks like a type foundry specimen sheet.">
<style>
{''.join(faces)}
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#fff1ec,#2a1c18);--line:light-dark(#e4e6ea,#2a2e33)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux A',system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(28px,4vw,56px) max(5vw,16px)}}
.wrap{{max-width:1240px;margin:0 auto}}
header{{background:var(--acc);color:#fff}}
header h1{{font:700 clamp(32px,6vw,52px)/1.05 'Arbux B',sans-serif;margin:0 0 10px}}
header p{{margin:0;max-width:62ch;font-size:17px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}}
.card{{background:var(--soft);border-radius:18px;padding:22px}}
.card h2{{margin:0;font-size:24px;display:flex;gap:10px;align-items:center}}
.tag{{background:var(--acc);color:#fff;border-radius:999px;width:34px;height:34px;display:grid;place-items:center;font-size:18px}}
.big{{font-size:clamp(56px,9vw,92px);line-height:1.1;margin:10px 0}}
.pan{{font-size:19px;margin:4px 0}}
.why{{color:var(--mute);font-size:15px;margin-top:12px}}
h3{{font:700 26px/1.2 'Arbux B',sans-serif;margin:0 0 6px}}
.sub{{color:var(--mute);margin:0 0 18px;max-width:70ch}}
.ctl{{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin-bottom:18px}}
.ctl label{{display:flex;gap:6px;align-items:center;min-height:44px}}
select,button{{font:inherit;font-size:16px;min-height:44px;padding:6px 12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}}
.seg button[aria-pressed=true]{{background:var(--acc);color:#fff;border-color:var(--acc)}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.ladder{{display:grid;grid-template-columns:52px minmax(0,1fr) minmax(0,1fr);gap:4px 16px;align-items:baseline}}
.ladder .h{{color:var(--mute);font-size:13px;border-bottom:1px solid var(--line);padding-bottom:4px}}
.ladder .n{{color:var(--mute);font-size:13px;font-family:system-ui,sans-serif}}
.ladder div{{overflow:hidden;white-space:nowrap;text-overflow:clip}}
.conf{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px}}
.conf div{{border:1px solid var(--line);border-radius:14px;padding:14px}}
.conf p{{margin:0;font-size:40px;line-height:1.2;letter-spacing:.02em}}
.conf small{{color:var(--mute);font-family:system-ui,sans-serif;font-size:13px}}
.read{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:28px}}
.read p{{max-width:66ch;margin:0 0 12px}}
.read h4{{margin:0 0 8px;font-size:14px;color:var(--mute);font-family:system-ui,sans-serif;font-weight:600}}
footer{{color:var(--mute);font-size:14px;border-top:1px solid var(--line)}}
</style></head><body>
<header class="band"><div class="wrap">
<h1>Pick a direction for Arbux Sans</h1>
<p>Three original, rounded and warm takes on the same humanist skeleton. Look at them big, small and in a paragraph, then tell me which one feels right, or what to mix.</p>
</div></header>

<section class="band"><div class="wrap grid">{cards}</div></section>

<section class="band" style="background:var(--soft)"><div class="wrap">
<h3>Every size from 8px to 72px</h3>
<p class="sub">The left column is Arbux, the right is a familiar font for comparison. Small sizes are where readable fonts win or lose.</p>
<div class="ctl">
<div class="seg" role="group" aria-label="Direction">
<button id="dA" aria-pressed="true" data-d="A">A Soft</button>
<button id="dB" aria-pressed="false" data-d="B">B Round</button>
<button id="dC" aria-pressed="false" data-d="C">C Clear</button>
</div>
<label>Compare with <select id="cmp">
<option value="Verdana,sans-serif">Verdana</option>
<option value="system-ui,sans-serif">System UI</option>
<option value="Arial,Helvetica,sans-serif">Arial / Helvetica</option>
<option value="Georgia,serif">Georgia</option>
</select></label>
<label><input type="checkbox" id="bold"> Bold</label>
</div>
<div class="ladder" id="ladder"></div>
</div></section>

<section class="band"><div class="wrap">
<h3>Characters people mix up</h3>
<p class="sub">Each set should read as different shapes at a glance. Uses the direction picked above.</p>
<div class="conf" id="conf"></div>
</div></section>

<section class="band" style="background:var(--soft)"><div class="wrap">
<h3>Reading a paragraph</h3>
<p class="sub">Body text at 17px, the size most screens use for reading.</p>
<div class="read" id="read"></div>
</div></section>

<footer class="band"><div class="wrap">Early preview: basic Latin letters, figures and core punctuation only. Kerning, accents, Greek, Cyrillic, symbols, italics and Mono come in the full build. Fonts are original designs, licensed under the SIL Open Font License 1.1.</div></footer>

<script>
{{
const sizes=[8,9,10,11,12,13,14,16,18,20,24,28,32,40,48,56,64,72];
const sample='Handgloves Il1 O0 rn m';
const sets=[['Il1|!','capital I, small l, one, bar'],['O0oQ','capital O, zero, small o, Q'],['rn m cl d','r+n vs m, c+l vs d'],['bdpq','mirror letters'],['5S 8B 2Z 6b','figures vs letters'],['ilj ft','thin letters']];
const para='Good type is invisible. When letters are open, evenly spaced and clearly different from one another, the eye stops working out shapes and simply reads. That matters most for people with low vision, for readers with dyslexia, and for everyone squinting at a phone on a bright day. Arbux aims to stay calm at 72 pixels and still clear at 9.';
let d='A';
const $=i=>document.getElementById(i);
function draw(){{
 const f="'Arbux "+d+"',sans-serif", c=$('cmp').value, w=$('bold').checked?700:400;
 const cname=$('cmp').selectedOptions[0].textContent;
 $('ladder').innerHTML='<span class="h">px</span><span class="h">Arbux '+d+'</span><span class="h">'+cname+'</span>'+sizes.map(s=>'<span class="n">'+s+'</span><div style="font:'+w+' '+s+'px/1.3 '+f+'">'+sample+'</div><div style="font:'+w+' '+s+'px/1.3 '+c+'">'+sample+'</div>').join('');
 $('conf').innerHTML=sets.map(x=>'<div><p style="font-family:'+f+';font-weight:'+w+'">'+x[0]+'</p><small>'+x[1]+'</small></div>').join('');
 $('read').innerHTML='<div><h4>Arbux '+d+'</h4><p style="font:'+w+' 17px/1.6 '+f+'">'+para+'</p></div><div><h4>'+cname+'</h4><p style="font:'+w+' 17px/1.6 '+c+'">'+para+'</p></div>';
}}
document.querySelectorAll('.seg button').forEach(b=>b.addEventListener('click',()=>{{d=b.dataset.d;document.querySelectorAll('.seg button').forEach(x=>x.setAttribute('aria-pressed',x===b));draw();}}));
$('cmp').addEventListener('change',draw);$('bold').addEventListener('change',draw);
draw();
}}
</script>
</body></html>"""
os.makedirs(f"{ROOT}/specimens", exist_ok=True)
open(f"{ROOT}/specimens/directions.html", "w").write(html)
print(f"{ROOT}/specimens/directions.html", len(html))
