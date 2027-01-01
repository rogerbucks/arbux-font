import math,random,skia,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
F='/tmp/fx/var7/ArbuxJoined[wght].ttf'
import os
face=hb.Face(hb.Blob.from_file_path(F));font=hb.Font(face);tf=TTFont(F);W=400;font.set_variations({'wght':W});gs=tf.getGlyphSet(location={'wght':W});order=tf.getGlyphOrder()
def line(t,w=400):
    global gs
    font.set_variations({'wght':w});gs=tf.getGlyphSet(location={'wght':w})
    b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(font,b);x=0;whole=skia.Path()
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        g=order[i.codepoint];pen=DecomposingRecordingPen(gs);gs[g].draw(pen);pa=skia.Path()
        for op,a in pen.value:
            a=[(q[0]+x+p.x_offset,q[1]+p.y_offset) for q in a if q] if a else a
            if op=='moveTo':pa.moveTo(*a[0])
            elif op=='lineTo':pa.lineTo(*a[0])
            elif op=='qCurveTo':
                for k in range(len(a)-1):
                    c=a[k];e=a[k+1] if k==len(a)-2 else((a[k][0]+a[k+1][0])/2,(a[k][1]+a[k+1][1])/2);pa.quadTo(*c,*e)
            elif op=='closePath':pa.close()
        whole.addPath(pa);x+=p.x_advance
    r=skia.Simplify(whole);return r if r else whole,x
def noise(seed,step):
    v=[random.Random(seed*9973+i).uniform(-1,1) for i in range(400)]
    def f(x):
        x=x/step+50;i=int(x);u=x-i;u=u*u*(3-2*u);return v[i%400]*(1-u)+v[(i+1)%400]*u
    return f
def style(pa,seed,lean,vary,bounce,nib,narrow=1):
    if nib:                                   # a pen that thins on the way up
        o=skia.Path(pa);o.offset(nib*.78,-nib*.62);r=skia.Op(pa,o,skia.kIntersect_PathOp);pa=r if r else pa
    n=[noise(seed*10+k,s) for k,s in enumerate((330,240,900,420))];t=math.tan(math.radians(lean));out=skia.Path()
    def w(x,y):
        h=y/520
        X=x+vary*n[0](x)*.9*(h-.3)+vary*n[1](x)*.7
        Y=y*(1+vary/520*n[3](x)*.9)+bounce*n[2](x)
        return (X+Y*t)*narrow,Y
    # sample the outline finely so that it bends smoothly
    c=skia.PathMeasure(pa,False,4);first=True
    while first or c.nextContour():
        first=False;L=c.getLength();k=max(8,int(L/6))
        for i in range(k):
            q=c.getPosTan(L*i/k)[0];q=w(q.x(),q.y());(out.moveTo if i==0 else out.lineTo)(*q)
        out.close()
    out.setFillType(pa.getFillType());return out

import uharfbuzz as hb2
SF='/tmp/fx/var7/ArbuxSans[opsz,wght].ttf'
def sheet(rows,texts,out,size=66,W0=1900):
    lab=skia.Font(skia.Typeface.MakeFromFile(SF),27);sm=skia.Font(skia.Typeface.MakeFromFile(SF),size);k=size/1000
    H=64+len(texts)*96+14;s=skia.Surface(W0,H*len(rows)+10);c=s.getCanvas();c.clear(0xffffffff);ink=skia.Paint(AntiAlias=True,Color=0xff10131f);blue=skia.Paint(Color=0xff1746d1,AntiAlias=True)
    for r,(name,w,a) in enumerate(rows):
        c.drawString(name,40,r*H+44,lab,blue)
        if r: c.drawLine(40,r*H+4,W0-40,r*H+4,skia.Paint(Color=0xffd8dcee))
        for j,t in enumerate(texts):
            y=r*H+64+j*96+66
            if w is None: c.drawString(t,40,y,sm,ink);continue
            pa,_=line(t,w)
            if a: pa=style(pa,r*7+j+3,*a)
            c.save();c.translate(40,y);c.scale(k,-k);c.drawPath(pa,ink);c.restore()
    s.makeImageSnapshot().save(out)
if __name__=='__main__':
    T=['All human beings are born free and equal','in dignity and rights. Quick brown fox']
    #                                       lean vary bounce nib narrow
    sheet([('Arbux Sans, for comparison',None,None),('Joined today',400,None),
      ('2A  Closest to Arbux: leans 3 degrees, slight variation, pen almost even',430,(3,18,4,9,.98)),
      ('2B  Middle, my pick: leans 6 degrees, clear variation, lighter upstrokes',470,(6,28,8,19,.95)),
      ('2C  Quick hand: leans 8 degrees, narrower, livelier line',470,(8,36,12,19,.88)),
      ('2D  Upright and lively: no lean, clear variation, lighter upstrokes',470,(0,34,11,19,.95))],T,'/tmp/fx/hand2.png')
