"""Write specimens/small-sizes.html: text vs caption master at 4pt to 8pt, pixel-zoomed."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ff = ""
for k in ("Text", "Caption", "Micro"):
    b = base64.b64encode(open(f"{ROOT}/build/preview/ArbuxPreview{k}-Regular.woff2", "rb").read()).decode()
    ff += f"@font-face{{font-family:'Arbux {k}';src:url(data:font/woff2;base64,{b}) format('woff2')}}"

html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux at tiny sizes</title>
<meta name="claude:search" content="A demo comparing normal, small-size and micro versions of an original rounded sans-serif font at 4 to 8 point. Each sample is drawn at true pixel size on standard and Retina screens, then magnified so individual pixels are visible. It looks like a pixel-zoom legibility test sheet.">
<style>FF
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#fff1ec,#2a1c18);--line:light-dark(#e4e6ea,#2a2e33)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux Text',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(28px,4vw,56px) max(5vw,16px)}.wrap{max-width:1240px;margin:0 auto}
header{background:var(--acc);color:#fff}
h1{font-size:clamp(32px,6vw,52px);line-height:1.05;margin:0 0 10px}header p{margin:0;max-width:64ch;font-size:17px}
h2{font-size:26px;margin:0 0 6px}.sub{color:var(--mute);margin:0 0 18px;max-width:70ch}
.bars{display:grid;gap:10px;max-width:720px}
.bar{display:grid;grid-template-columns:150px minmax(0,1fr) 92px;gap:12px;align-items:center}
.bar i{display:block;height:10px;border-radius:5px;background:var(--acc);margin:3px 0}.bar i.m{background:var(--ink)}.lg{color:var(--mute);font-size:14px}
.bar b{font-weight:700;text-align:right}
.scroll{overflow-x:auto}
table{border-collapse:collapse;min-width:560px;width:100%}h3{font-size:19px;margin:22px 0 4px}
th,td{padding:10px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
th{font-size:14px;color:var(--mute);font-weight:600}
td.sz{font-weight:700;white-space:nowrap}
canvas{image-rendering:pixelated;display:block;background:#fff;border-radius:4px}
.real p{margin:6px 0}
.lbl{display:inline-block;width:110px;color:var(--mute);font-size:14px}
footer{color:var(--mute);font-size:14px;border-top:1px solid var(--line)}
</style></head><body>
<header class="band"><div class="wrap">
<h1>Arbux at tiny sizes</h1>
<p>Below 8pt the font switches itself to a small-size design, and below 6pt to an even bolder micro design. Each has a taller lowercase, wider letters, more space and heavier strokes. Here are both versions, drawn at true pixel size and then magnified so you can see every pixel.</p>
</div></header>

<section class="band"><div class="wrap">
<h2>What the small-size version changes</h2>
<p class="sub">Compared with the normal Round design.</p>
<div class="bars" id="bars"></div>
</div></section>

<section class="band" style="background:var(--soft)"><div class="wrap">
<h2>Pixel by pixel</h2>
<p class="sub">Each sample is drawn at its real pixel size, then enlarged 2 times. A Retina screen has twice the pixels, so its samples are shown at the same physical size with finer detail.</p>
<h3>Standard screen</h3>
<div class="scroll"><table><thead><tr><th>Size</th><th>Normal</th><th>Small-size</th><th>Micro</th></tr></thead><tbody id="g1"></tbody></table></div>
<h3>Retina screen</h3>
<div class="scroll"><table><thead><tr><th>Size</th><th>Normal</th><th>Small-size</th><th>Micro</th></tr></thead><tbody id="g2"></tbody></table></div>
</div></section>

<section class="band"><div class="wrap real">
<h2>At real size on your screen</h2>
<p class="sub">No magnification. Lean back and compare.</p>
<div id="real"></div>
</div></section>

<footer class="band"><div class="wrap">Demo only: no hinting yet. Hinting snaps strokes to whole pixels and will sharpen the standard-screen samples further. In the finished font the switch is automatic through an optical size axis.</div></footer>
<script>
{
const sample='Handgloves Il1 O0 2008';
const pts=[4,5,6,7,8];
const bars=[['Lowercase height',6,12],['Letter width',13,26],['Letter spacing',38,75],['Stroke weight',16,29]];
const $=i=>document.getElementById(i);
$('bars').innerHTML='<div class="bar"><span></span><span class="lg">Small-size (6\u20138pt) / micro (4\u20135pt)</span><span></span></div>'+bars.map(b=>'<div class="bar"><span>'+b[0]+'</span><span><i style="width:'+(b[1]/75*100)+'%"></i><i class="m" style="width:'+(b[2]/75*100)+'%"></i></span><b>+'+b[1]+' / +'+b[2]+'%</b></div>').join('');
function cell(font,pt,dpr){
 const px=pt*4/3, zoom=dpr===1?2:1;
 const c=document.createElement('canvas'), x=c.getContext('2d');
 x.font=(px*dpr)+'px "'+font+'"';
 const w=Math.ceil(x.measureText(sample).width)+4, h=Math.ceil(px*dpr*1.5);
 c.width=w;c.height=h;
 x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#15181c';
 x.font=(px*dpr)+'px "'+font+'"';x.textBaseline='alphabetic';
 x.fillText(sample,2,Math.round(px*dpr*1.1));
 c.style.width=(w*zoom)+'px';c.style.height=(h*zoom)+'px';
 return c;
}
function draw(){
 for(const [id,d] of [['g1',1],['g2',2]]){
  const g=$(id);g.textContent='';
  for(const pt of pts){
   const tr=document.createElement('tr');
   const th=document.createElement('td');th.className='sz';th.textContent=pt+'pt';tr.appendChild(th);
   for(const f of ['Arbux Text','Arbux Caption','Arbux Micro']){const td=document.createElement('td');td.appendChild(cell(f,pt,d));tr.appendChild(td)}
   g.appendChild(tr);
  }
 }
 $('real').innerHTML=pts.map(pt=>'<p><span class="lbl">'+pt+'pt normal</span><span style="font:'+pt+'pt Arbux Text">'+sample+'</span></p><p><span class="lbl">'+pt+'pt small-size</span><span style="font:'+pt+'pt Arbux Caption">'+sample+'</span></p><p><span class="lbl">'+pt+'pt micro</span><span style="font:'+pt+'pt Arbux Micro">'+sample+'</span></p>').join('');
}
Promise.all(['Text','Caption','Micro'].map(k=>document.fonts.load('12px "Arbux '+k+'"'))).then(draw,draw);
}
</script></body></html>"""
html = html.replace("FF", ff, 1)
open(f"{ROOT}/specimens/small-sizes.html", "w").write(html)
print("ok", len(html))
