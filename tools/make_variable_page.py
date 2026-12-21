"""Write specimens/variable.html: live demo of the real Arbux Sans variable font (wght + opsz)."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b64 = base64.b64encode(open(f"{ROOT}/build/var/ArbuxSans[opsz,wght].woff2", "rb").read()).decode()

html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux Sans variable font</title>
<meta name="claude:search" content="A live demo of an original rounded sans-serif variable font. Sliders change stroke weight and text size smoothly; small sizes automatically switch to taller, heavier, more open letter shapes. Includes a size waterfall from 5 to 72 pixels and a zoomable mind-map whose labels stay readable as you zoom out.">
<style>
@font-face{font-family:'Arbux Sans';src:url(data:font/woff2;base64,B64) format('woff2');font-weight:200 800}
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#fff1ec,#2a1c18);--line:light-dark(#d9dce1,#353a40);--node:light-dark(#ffffff,#1d2126)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux Sans',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,48px) max(4vw,16px)}.wrap{max-width:1240px;margin:0 auto}
header{background:var(--acc);color:#fff}
h1{font-size:clamp(32px,6vw,56px);line-height:1.05;margin:0 0 10px;font-weight:700}header p{margin:0;max-width:66ch;font-size:17px}
h2{font-size:24px;margin:0 0 6px;font-weight:600}
.ctl{display:flex;flex-wrap:wrap;gap:6px 20px;align-items:center;margin:0 calc(-1*max(4vw,16px)) 16px;padding:8px max(4vw,16px);position:sticky;top:0;z-index:5;background:var(--bg);box-shadow:0 6px 12px -10px rgba(0,0,0,.4)}
.ctl label{display:flex;gap:8px;align-items:center;flex:1 1 260px;font-size:15px}
input[type=range]{flex:1;accent-color:var(--acc);min-height:44px}
button{font:inherit;font-size:15px;min-height:40px;padding:4px 16px;border-radius:10px;border:0;background:var(--acc);color:#fff;cursor:pointer}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.read{font-weight:700;min-width:9ch}
.note{color:var(--mute);font-size:15px;margin:0 0 14px;max-width:72ch}
#sample{font-size:16px;max-width:60ch;margin:0 0 8px;overflow-wrap:anywhere}
.fall div{white-space:nowrap;overflow:hidden;text-overflow:clip;line-height:1.35;padding:2px 0;border-top:1px solid var(--line)}
.fall b{display:inline-block;width:8.5em;color:var(--mute);font:600 13px/1 'Arbux Sans',sans-serif;font-optical-sizing:none;font-variation-settings:'opsz' 16}
.view{position:relative;height:min(420px,55vh);overflow:hidden;border-radius:16px;background:var(--soft)}
.view svg{position:absolute;inset:0;width:100%;height:100%}
.node{position:absolute;background:var(--node);border:1px solid var(--line);border-radius:8px;line-height:1.25;color:var(--ink);overflow:hidden}
.node.rw{outline:3px solid var(--acc)}
.stat{font-weight:700}
section+section{padding-top:0}
footer{color:var(--mute);font-size:14px}
</style></head><body>
<header class="band"><div class="wrap">
<h1>Arbux Sans, live</h1>
<p>This is the real variable font, not a mock-up. Weight and size change smoothly. Below 16px the letters automatically become taller, a little heavier and more open, and from 10px down they get extra breathing room. This is the D design you picked.</p>
</div></header>
<section class="band"><div class="wrap">
<div class="ctl">
<label for="w">Weight <input id="w" type="range" min="200" max="800" step="1" value="400"></label><span class="read" id="wr"></span>
<label for="s">Size <input id="s" type="range" min="4" max="96" step="0.5" value="16"></label><span class="read" id="sr"></span>
<label style="flex:0 0 auto"><input type="checkbox" id="auto" checked> Small-size shapes</label>
</div>
<h2>Sample</h2>
<p class="note">Turn off "Small-size shapes" at 6 to 10px to see what the font does for you automatically.</p>
<p id="sample">Reading speed improves with open letter shapes. Zero and capital O never look alike: 0O, and neither do 1, l and I. Typography, AVA, Lol, rhythm, minimum. The quick brown fox jumps over the lazy dog. 0123456789.</p>
</div></section>
<section class="band"><div class="wrap">
<h2>Western European letters (new)</h2>
<p class="note">Every accented letter is built from its base letter, so it shares the base letter's spacing and kerning at every weight and size.</p>
<p class="acc" style="font-size:34px;line-height:1.5;overflow-wrap:anywhere;margin:0 0 8px">ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿĀāĂăĄąĆćĈĉĊċČčĎďĐđĒēĔĕĖėĘęĚěĜĝĞğĠġĢģĤĥĦħĨĩĪīĬĭĮįİıĲĳĴĵĶķĸĹĺĻļĽľĿŀŁłŃńŅņŇňŊŋŌōŎŏŐőŒœŔŕŖŗŘřŚśŜŝŞşŠšŢţŤťŦŧŨũŪūŬŭŮůŰűŲųŴŵŶŷŸŹźŻżŽž</p>
<p class="acc" style="font-size:22px;margin:0">Ærøskøbing, Œuvre, Straße, Þórður, Łódź, Dvořák, Đakovo, São João, Çağrı, Ångström, Słońce, Győr, Ţară, Žluťoučký kůň.</p>
</div></section>
<section class="band"><div class="wrap">
<h2>Size waterfall</h2>
<p class="note">Same text at every size, using the weight above. Sizes are in CSS pixels; points are three quarters of that.</p>
<div class="fall" id="fall"></div>
</div></section>
<section class="band"><div class="wrap">
<h2>Zooming map</h2>
<p class="note">Drag to zoom. The browser picks the right small-size shapes from the on-screen size automatically. <span class="stat" id="st"></span></p>
<div class="ctl" style="position:static;box-shadow:none;margin-bottom:8px">
<label for="z">Zoom <input id="z" type="range" min="0" max="1000" value="560"></label><span class="read" id="zr" style="min-width:16ch"></span>
<button id="play" type="button">Play zoom</button></div>
<div class="view" id="v"></div>
</div></section>
<footer class="band"><div class="wrap">Arbux Sans, early build: Latin with Western European accents, figures and basic punctuation. Italics, Greek, Cyrillic and symbols come next. SIL Open Font License 1.1.</div></footer>
<script>
{
const $=i=>document.getElementById(i);
const FALL=[5,6,7,8,9,10,12,14,16,20,24,32,48,72];
const TXT='Handgloves 0O 1lI Typo AVA, the quick brown fox jumps over the lazy dog.';
FALL.forEach(px=>{const d=document.createElement('div');d.innerHTML='<b>'+px+'px \u00b7 '+(px*.75)+'pt</b>';const s=document.createElement('span');s.textContent=TXT;s.style.fontSize=px+'px';d.appendChild(s);$('fall').appendChild(d)});
const WN=[[200,'ExtraLight'],[300,'Light'],[400,'Regular'],[500,'Medium'],[600,'SemiBold'],[700,'Bold'],[800,'ExtraBold']];
function name(w){let b=WN[0];for(const x of WN)if(Math.abs(x[0]-w)<Math.abs(b[0]-w))b=x;return w+(w===b[0]?' '+b[1]:'')}
function upd(){const w=+$('w').value,s=+$('s').value,a=$('auto').checked;
 $('wr').textContent=name(w);$('sr').textContent=s+'px \u00b7 '+(s*.75).toFixed(1)+'pt';
 const sm=$('sample');sm.style.fontWeight=w;sm.style.fontSize=s+'px';sm.style.fontOpticalSizing=a?'auto':'none';sm.style.fontVariationSettings=a?'normal':"'opsz' 16";
 $('fall').style.fontWeight=w;document.querySelectorAll('.acc').forEach(a=>a.style.fontWeight=w);document.querySelectorAll('.node').forEach(n=>n.style.fontWeight=w)}
for(const i of ['w','s','auto'])$(i).addEventListener('input',upd);
const labels=['Reading speed improves with open letter shapes','Low vision readers need taller lowercase letters','Spacing that is too tight slows every reader','Kerning fixes awkward gaps between pairs','Dyslexia style guides ask for wider spacing','Zero and capital O must never be confused','Small sizes need heavier and simpler shapes','Hinting snaps strokes to the pixel grid','Variable fonts blend weights smoothly','Large headings look better slightly tighter','Greek and Cyrillic come after the Latin set','Symbols and arrows match the stroke style'];
const W=168,H=64,GX=210,GY=112,FS=14,cols=4;
const nodes=labels.map((t,i)=>({t,x:(i%cols-(cols-1)/2)*GX,y:(Math.floor(i/cols)-1)*GY}));
const edges=[[0,1],[1,2],[2,6],[0,4],[4,5],[5,9],[3,7],[7,11],[6,10],[8,9],[10,11],[1,5]];
const v=$('v'),svg=document.createElementNS('http://www.w3.org/2000/svg','svg');v.appendChild(svg);
const els=nodes.map(n=>{const d=document.createElement('div');d.className='node';const s=document.createElement('span');s.style.display='block';s.textContent=n.t;d.appendChild(s);v.appendChild(d);return d});
const zOf=x=>0.12*Math.pow(6/0.12,x/1000);let base=null;
function lay(z){const cw=v.clientWidth,ch=v.clientHeight,px=FS*z,pad=7*z;let s='';
 for(const [a,b] of edges){const A=nodes[a],B=nodes[b];s+='<line x1="'+(cw/2+A.x*z)+'" y1="'+(ch/2+A.y*z)+'" x2="'+(cw/2+B.x*z)+'" y2="'+(ch/2+B.y*z)+'" stroke="var(--line)" stroke-width="'+Math.max(1,2*z)+'"/>'}
 svg.innerHTML=s;
 return els.map((d,i)=>{const n=nodes[i];Object.assign(d.style,{width:W*z+'px',minHeight:H*z+'px',padding:pad+'px',left:(cw/2+n.x*z-W*z/2)+'px',top:(ch/2+n.y*z-H*z/2)+'px',borderRadius:8*z+'px',fontSize:px+'px'});return Math.round(d.firstChild.offsetHeight/(px*1.25))})}
function draw(){const z=zOf(+$('z').value),px=FS*z;if(!base)base=lay(1);const L=lay(z);let c=0;L.forEach((l,i)=>{const r=l!==base[i];els[i].classList.toggle('rw',r);if(r)c++});
 $('zr').textContent=Math.round(z*100)+'% \u00b7 '+(px*.75).toFixed(1)+'pt ('+(px<10?px.toFixed(1):Math.round(px))+'px)';
 $('st').textContent=c?c+' of 12 labels re-wrapped (orange).':'No labels re-wrapped.'}
$('z').addEventListener('input',draw);
let raf=0;$('play').addEventListener('click',()=>{if(raf){cancelAnimationFrame(raf);raf=0;$('play').textContent='Play zoom';return}
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){$('z').value=$('z').value>500?150:800;draw();return}
 $('play').textContent='Stop';let t0=null;const step=t=>{t0??=t;$('z').value=Math.round(500+480*Math.sin(((t-t0)/9000%1)*2*Math.PI));draw();raf=requestAnimationFrame(step)};raf=requestAnimationFrame(step)});
new ResizeObserver(()=>{base=null;draw()}).observe(v);
document.fonts.load('16px "Arbux Sans"').then(()=>{upd();base=null;draw()},()=>{upd();draw()});
}
</script></body></html>"""
open(f"{ROOT}/specimens/variable.html", "w").write(html.replace("B64", b64, 1))
print("ok", len(html))
