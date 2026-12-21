"""Write specimens/wide.html: current width vs wide at every size (Light)."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ff = ""
for k in ("Cur", "WideN", "WideS"):
    for wt, num in (("Regular", 400), ("Bold", 700)):
        b = base64.b64encode(open(f"{ROOT}/build/preview/ArbuxPreview{k}-{wt}.woff2", "rb").read()).decode()
        ff += f"@font-face{{font-family:'Arbux {k}';font-weight:{num};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux width comparison</title>
<meta name="claude:search" content="A specimen comparing three widths of an original rounded sans-serif font in a light weight: the current width, wide letters with normal spacing, and wide letters with wide spacing. Samples run from 9 to 72 pixels with a paragraph and a line-length count. It looks like a type specimen sheet.">
<style>FF
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--soft:light-dark(#fff1ec,#2a1c18);--line:light-dark(#e4e6ea,#2a2e33)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux WideN',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,48px) max(4vw,16px)}.wrap{max-width:1240px;margin:0 auto}
header{background:var(--acc);color:#fff}h1{font-size:clamp(32px,6vw,52px);line-height:1.05;margin:0 0 10px}header p{margin:0;max-width:66ch;font-size:17px}
h2{font-size:24px;margin:0 0 6px}.sub{color:var(--mute);margin:0 0 16px;max-width:70ch}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:18px}
.col{background:var(--soft);border-radius:16px;padding:16px;overflow:hidden}
.col h3{font:700 15px/1.3 system-ui,sans-serif;margin:0 0 2px}.col .m{color:var(--mute);font:13px/1.3 system-ui,sans-serif;margin:0 0 10px}
.col p{margin:0 0 6px;white-space:nowrap;overflow:hidden}
.bar{display:grid;grid-template-columns:150px minmax(0,1fr) 70px;gap:10px;align-items:center;margin:6px 0}
.bar i{display:block;height:12px;border-radius:6px;background:var(--acc)}
.para{white-space:normal!important;font-size:17px;line-height:1.6}
.ctl{display:flex;gap:16px;align-items:center;margin-bottom:14px}
.ctl label{display:flex;gap:8px;align-items:center;min-height:44px}
</style></head><body>
<header class="band"><div class="wrap"><h1>What if the wide letters stay wide?</h1>
<p>Three versions in Light. The current width, the small-size width carried to every size, and the same with the small-size spacing too. If letters are the same width at every size, zooming never re-wraps, so you'd get the easy reading and the steady layout together.</p></div></header>
<section class="band"><div class="wrap">
<h2>Characters per line</h2><p class="sub">How much text fits in the same 600px box at 16px. Wider letters fit less.</p>
<div id="bars"></div>
</div></section>
<section class="band"><div class="wrap">
<div class="ctl"><label><input type="checkbox" id="bold"> Bold</label></div>
<div class="cols" id="cols"></div>
</div></section>
<script>
{
const V=[['Cur','Current width','As now, slimmed twice'],['WideN','Wide letters','Small-size width at every size, normal spacing'],['WideS','Wide letters and spacing','Small-size width and spacing at every size']];
const sizes=[9,11,13,16,20,24,32,48,72];
const s='Handgloves 2008 Il1 O0';
const para='Good type is invisible. When letters are open, evenly spaced and clearly different from one another, the eye stops working out shapes and simply reads. That matters most for people with low vision, for readers with dyslexia, and for everyone squinting at a phone.';
const $=i=>document.getElementById(i);
function draw(){
 const w=$('bold').checked?700:400;
 $('cols').innerHTML=V.map(v=>'<div class="col"><h3>'+v[1]+'</h3><p class="m">'+v[2]+'</p>'+sizes.map(z=>'<p style="font:'+w+' '+z+'px/1.25 \'Arbux '+v[0]+'\'">'+s+'</p>').join('')+'<p class="para" style="font-family:\'Arbux '+v[0]+'\';font-weight:'+w+'">'+para+'</p></div>').join('');
 const c=document.createElement('canvas').getContext('2d');
 const counts=V.map(v=>{c.font=w+' 16px "Arbux '+v[0]+'"';const cw=c.measureText(para).width/para.length;return Math.floor(600/cw)});
 const mx=Math.max(...counts);
 $('bars').innerHTML=V.map((v,i)=>'<div class="bar"><span>'+v[1]+'</span><i style="width:'+(counts[i]/mx*100)+'%"></i><b>'+counts[i]+'</b></div>').join('');
}
$('bold').addEventListener('change',draw);
Promise.all(['Cur','WideN','WideS'].flatMap(k=>[400,700].map(w=>document.fonts.load(w+' 16px "Arbux '+k+'"')))).then(draw,draw);
}
</script></body></html>"""
open(f"{ROOT}/specimens/wide.html", "w").write(html.replace("FF", ff, 1))
print("ok")
