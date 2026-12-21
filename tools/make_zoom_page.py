"""Write specimens/zoom.html: wider vs same-width small sizes in a zooming map."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ff = ""
for k in ("Text", "Caption", "Micro", "WideText", "WideCaption", "WideMicro", "AiryText", "AiryCaption", "AiryMicro", "AiryKText", "AiryKCaption", "AiryKMicro"):
    for wt in (58, 66, 74, 82, 90):
        b = base64.b64encode(open(f"{ROOT}/build/preview/ArbuxPreview{k}{wt}-Regular.woff2", "rb").read()).decode()
        ff += f"@font-face{{font-family:'Arbux {k}{wt}';src:url(data:font/woff2;base64,{b}) format('woff2')}}"

html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux zoom test</title>
<meta name="claude:search" content="An interactive demo of a zoomable knowledge map labelled in an original rounded sans-serif font. A zoom slider shrinks and enlarges four identical maps: wide letters with spacing that grows gradually as text shrinks, wide letters at every size, and wide letters with generous spacing at every size. A stroke slider changes letter weight. Labels that re-wrap while zooming are highlighted. It looks like a mind-map or graph canvas.">
<style>FF
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#fff1ec,#2a1c18);--line:light-dark(#d9dce1,#353a40);--node:light-dark(#ffffff,#1d2126)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux Text74',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,48px) max(4vw,16px)}.wrap{max-width:1240px;margin:0 auto}
header{background:var(--acc);color:#fff}
h1{font-size:clamp(32px,6vw,52px);line-height:1.05;margin:0 0 10px}header p{margin:0;max-width:66ch;font-size:17px}
.ctl{display:flex;flex-wrap:wrap;gap:6px 20px;align-items:center;margin:0 calc(-1*max(4vw,16px)) 16px;padding:8px max(4vw,16px);position:sticky;top:0;z-index:5;background:var(--bg);box-shadow:0 6px 12px -10px rgba(0,0,0,.4)}
.ctl label{display:flex;gap:8px;align-items:center;flex:1 1 320px;font-size:15px}
input[type=range]{flex:1;accent-color:var(--acc);min-height:44px}
button{font:inherit;font-size:15px;min-height:40px;padding:4px 16px;border-radius:10px;border:0;background:var(--acc);color:#fff;cursor:pointer}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.read{font-weight:700;min-width:13ch}
.panes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:18px}
.pane h2{font-size:21px;margin:0}
.pane p{margin:2px 0 10px;color:var(--mute);font-size:15px}
.stat{font-weight:700;color:var(--ink)}
.stat.bad{color:var(--acc)}
.view{position:relative;height:min(360px,45vh);overflow:hidden;border-radius:16px;background:var(--soft)}
.view svg{position:absolute;inset:0;width:100%;height:100%}
.node{position:absolute;background:var(--node);border:1px solid var(--line);border-radius:8px;line-height:1.25;color:var(--ink);overflow:hidden}
.node.rw,.fr .node{outline:3px solid var(--acc);outline-offset:0}
.t{display:block;position:relative}.l1{display:block}.l2{position:absolute;left:0;top:0;width:100%}.ln{display:block;white-space:nowrap;transform-origin:0 50%}.greek{display:block;background:var(--mute);opacity:.55;border-radius:99px}
.key{display:flex;flex-wrap:wrap;gap:8px 20px;color:var(--mute);font-size:14px;margin-top:14px}
.key b{color:var(--ink)}
footer{color:var(--mute);font-size:14px}
</style></head><body>
<header class="band"><div class="wrap">
<h1>Zooming: letter width and spacing</h1>
<p>The same map four ways. Drag the zoom slider or press Play. Each label's box shrinks with the zoom, just as in your app. Labels outlined in orange have re-wrapped onto a different number of lines than at 100%.</p>
</div></header>
<section class="band"><div class="wrap">
<div class="ctl">
<label for="z">Zoom <input id="z" type="range" min="0" max="1000" value="560"></label>
<span class="read" id="zr"></span>
<label for="w" style="flex:1 1 180px">Stroke <input id="w" type="range" min="0" max="4" step="1" value="1"></label>
<span class="read" id="wr" style="min-width:8ch"></span>
<label for="sp" style="flex:1 1 180px">Spacing <input id="sp" type="range" min="0" max="6" step="0.5" value="3"></label><span class="read" id="spr" style="min-width:6ch"></span>
<label for="sx" style="flex:1 1 180px">Small extra <input id="sx" type="range" min="0" max="13" step="0.5" value="8.5"></label><span class="read" id="sxr" style="min-width:6ch"></span>
<label for="tg" style="flex:1 1 180px">D large tighten <input id="tg" type="range" min="-6" max="0" step="0.5" value="-2"></label><span class="read" id="tgr" style="min-width:6ch"></span>
<label style="flex:0 0 auto"><input type="checkbox" id="frame"> Bold frames on all</label>
<button id="play" type="button">Play zoom</button>
</div>
<div class="panes">
<div class="pane"><h2>A. Wide, spacing grows as you zoom out</h2><p>B's letters with a little extra spacing at every size, opening up gradually as text shrinks below 16px. Tune both amounts with the sliders. <span class="stat" id="sa"></span></p><div class="view" id="va"></div></div>
<div class="pane"><h2>B. Wide at every size</h2><p>Wide letters everywhere. As text shrinks it blends smoothly into taller, bolder small-size shapes. <span class="stat" id="sb"></span></p><div class="view" id="vb"></div></div>
<div class="pane"><h2>C. Wide and airy at every size</h2><p>A's widest letters and spacing, kept at every size. <span class="stat" id="sc"></span></p><div class="view" id="vc"></div></div>
<div class="pane"><h2>D. C, tuned above 10px</h2><p>C's letters, with stronger kerning on awkward pairs and spacing that tightens gradually from 10px up to 16px and above. Tune it with the "D large tighten" slider. <span class="stat" id="sd"></span></p><div class="view" id="vd"></div></div>
</div>
<div class="key"><span>All three blend shapes smoothly from 16px down to 5px. A also opens its spacing gradually over the same range. D tightens only between 10px and 16px, so below 10px it matches C.</span></div>
</div></section>
<footer class="band"><div class="wrap">The demo fakes the finished font's smooth size axis by fading between two neighbouring designs. The real font redraws each letter continuously, so it will look smoother still. The stroke slider steps between five weights here; in the finished font weight is a smooth axis too. Labels are sample text.</div></footer>
<script>
{
const labels=['Reading speed improves with open letter shapes','Low vision readers need taller lowercase letters','Spacing that is too tight slows every reader','Kerning fixes awkward gaps between pairs','Dyslexia style guides ask for wider spacing','Zero and capital O must never be confused','Small sizes need heavier and simpler shapes','Hinting snaps strokes to the pixel grid','Variable fonts blend weights smoothly','Large headings look better slightly tighter','Greek and Cyrillic come after the Latin set','Symbols and arrows match the stroke style'];
const W=168,H=64,GX=210,GY=112,FS=14,cols=4;
const nodes=labels.map((t,i)=>({t,x:(i%cols-(cols-1)/2)*GX,y:(Math.floor(i/cols)-1)*GY}));
const edges=[[0,1],[1,2],[2,6],[0,4],[4,5],[5,9],[3,7],[7,11],[6,10],[8,9],[10,11],[1,5]];
const $=i=>document.getElementById(i);
const zOf=v=>0.12*Math.pow(6/0.12,v/1000);
function blend(px,p){const w=wt();if(px>=16)return [p+'Text'+w,null,0];if(px>=10)return [p+'Text'+w,p+'Caption'+w,(16-px)/6];if(px>=5)return [p+'Caption'+w,p+'Micro'+w,(10-px)/5];return [p+'Micro'+w,null,0]}
const TRACK=0.128;
const PF=m=>m==='c'?'Arbux Airy':m==='d'?'Arbux AiryK':'Arbux Wide';
function tight(px){const t=+$('tg').value/100;return px>=16?t:px<=10?0:t*(px-10)/6}
function track(px){const b=+$('sp').value/100,e=b+(+$('sx').value/100);return px>=16?b:px<=5?e:b+(e-b)*(16-px)/11}
function font(mode,px){const w=wt(),p=mode==='b'?'Arbux Wide':'Arbux ';if(px>=11)return p+'Text'+w;if(px>=8)return p+'Caption'+w;return p+'Micro'+w}
function computeBreaks(){const c=document.createElement('canvas').getContext('2d');c.font=FS+'px "Arbux Text'+wt()+'"';const inner=W-14;breaks=nodes.map(n=>{const ws=n.t.split(' '),L=[];let cur='';for(const w of ws){const t=cur?cur+' '+w:w;if(c.measureText(t).width>inner&&cur){L.push(cur);cur=w}else cur=t}L.push(cur);return L})}
const views={a:{el:$('va'),st:$('sa'),base:[]},b:{el:$('vb'),st:$('sb'),base:[]},c:{el:$('vc'),st:$('sc'),base:[]},d:{el:$('vd'),st:$('sd'),base:[]}};
const WTS=[58,66,74,82,90],WN=['Lightest','Light','Medium','Heavier','Current'];
const wt=()=>WTS[+$('w').value];
let breaks=[];
for(const k in views){const v=views[k];
 v.svg=document.createElementNS('http://www.w3.org/2000/svg','svg');v.el.appendChild(v.svg);
 v.n=nodes.map(n=>{const d=document.createElement('div');d.className='node';v.el.appendChild(d);return d});}
function lines(d,px){return Math.round(d.firstChild.offsetHeight/(px*1.25))}
function layout(v,mode,z,measureOnly){
 const cw=v.el.clientWidth,ch=v.el.clientHeight,px=FS*z,pad=7*z;
 const f=font(mode,px);
 let svg='';
 for(const [a,b] of edges){const A=nodes[a],B=nodes[b];svg+='<line x1="'+(cw/2+A.x*z)+'" y1="'+(ch/2+A.y*z)+'" x2="'+(cw/2+B.x*z)+'" y2="'+(ch/2+B.y*z)+'" stroke="var(--line)" stroke-width="'+Math.max(1,2*z)+'"/>';}
 if(!measureOnly)v.svg.innerHTML=svg;
 const out=[];v.sq=0;
 nodes.forEach((n,i)=>{const d=v.n[i];
  d.style.width=(W*z)+'px';d.style.minHeight=(H*z)+'px';d.style.padding=pad+'px';
  d.style.left=(cw/2+n.x*z-W*z/2)+'px';d.style.top=(ch/2+n.y*z-H*z/2)+'px';
  d.style.borderRadius=(8*z)+'px';
  if(!d.firstChild||d.firstChild.className!=='t'){d.textContent='';const s=document.createElement('span');s.className='t';d.appendChild(s)}
  d.style.font=px+'px/1.25 "'+f+'",sans-serif';
  const t=d.firstChild;
  if(mode!=='x'){const [fa,fb,tt]=blend(px,PF(mode));d.style.font=px+'px/1.25 "'+fa+'",sans-serif';d.style.letterSpacing=mode==='a'?track(px)+'em':mode==='d'?tight(px)+'em':'0';t.innerHTML='';const l1=document.createElement('span');l1.className='l1';l1.textContent=n.t;t.appendChild(l1);if(fb&&tt>0){const l2=document.createElement('span');l2.className='l2';l2.textContent=n.t;l2.style.fontFamily='"'+fb+'"';l2.style.opacity=tt;t.appendChild(l2)}}
  else if(mode==='x'){t.innerHTML='';let sq=0;for(const ln of breaks[i]){const l=document.createElement('span');l.className='ln';l.textContent=ln;t.appendChild(l);const inner=W*z-2*pad,lw=l.scrollWidth;if(lw>inner){l.style.transform='scaleX('+(inner/lw)+')';sq=1}}v.sq=(v.sq||0)+sq}else{t.textContent=n.t}
  out.push(lines(d,px));
 });
 return out;
}
function draw(){
 const z=zOf(+$('z').value),px=FS*z;
 $('zr').textContent=Math.round(z*100)+'% \u00b7 '+(px*.75).toFixed(1)+'pt ('+(px<10?px.toFixed(1):Math.round(px))+'px)';
 for(const k in views){const v=views[k];
  const L=layout(v,k,z);
  let c=0;L.forEach((l,i)=>{const rw=l!==null&&v.base[i]!==undefined&&l!==v.base[i];v.n[i].classList.toggle('rw',rw);if(rw)c++});
  const [fa,fb,tt]=blend(px,PF(k)),xr=n=>n.includes('Micro')?.626:n.includes('Caption')?.592:.56,xh=px*(xr(fa)*(1-tt)+(fb?xr(fb)*tt:0));
  v.st.textContent='Font '+(px*.75).toFixed(1)+'pt, lowercase '+xh.toFixed(1)+'px tall. '+(c?c+' of 12 labels re-wrapped.':(k==='c'&&v.sq?'No re-wraps; '+v.sq+' labels narrowed slightly.':'No labels re-wrapped.'));
  v.st.classList.toggle('bad',c>0);
 }
}
function base(){computeBreaks();for(const k in views){views[k].base=layout(views[k],k,1,true)}}
let raf=0;
$('play').addEventListener('click',()=>{
 if(raf){cancelAnimationFrame(raf);raf=0;$('play').textContent='Play zoom';return}
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){$('z').value=$('z').value>500?150:800;draw();return}
 $('play').textContent='Stop';let t0=null;
 const step=t=>{t0??=t;const ph=((t-t0)/9000)%1;$('z').value=Math.round(500+480*Math.sin(ph*2*Math.PI));draw();raf=requestAnimationFrame(step)};
 raf=requestAnimationFrame(step);
});
$('z').addEventListener('input',draw);
const spl=()=>{$('tgr').textContent=$('tg').value+'%';$('spr').textContent='+'+$('sp').value+'%';$('sxr').textContent='+'+$('sx').value+'%'};spl();
for(const i of ['sp','sx','tg'])$(i).addEventListener('input',()=>{spl();base();draw()});
$('frame').addEventListener('change',()=>document.body.classList.toggle('fr',$('frame').checked));
$('w').addEventListener('input',()=>{$('wr').textContent=WN[+$('w').value];document.body.style.fontFamily='"Arbux Text'+wt()+'",system-ui,sans-serif';base();draw()});
$('wr').textContent=WN[1];document.body.style.fontFamily='"Arbux Text'+wt()+'",system-ui,sans-serif';
const ro=new ResizeObserver(()=>{base();draw()});
Promise.all(['Text','Caption','Micro','WideText','WideCaption','WideMicro','AiryText','AiryCaption','AiryMicro','AiryKText','AiryKCaption','AiryKMicro'].flatMap(k=>[58,66,74,82,90].map(w=>document.fonts.load('12px "Arbux '+k+w+'"')))).then(()=>{base();draw();ro.observe($('va'))},()=>{base();draw()});
}
</script></body></html>"""
html = html.replace("FF", ff, 1)
open(f"{ROOT}/specimens/zoom.html", "w").write(html)
print("ok", len(html))
