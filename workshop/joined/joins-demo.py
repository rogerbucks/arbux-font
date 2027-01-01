import sys,math;sys.path.insert(0,'/tmp/fx/bj')
import bj3 as B, skia
from bj3 import Stroke as S, Hand, direction, vs
B.accents.box_all()
LOOP=None
ol,oj,oland=Hand.letter,Hand.join,Hand.land
def land(self,cls,high):
    if cls=='cross' and not high: return (0,self.X),(24 if self.nxt=='z' else 48)
    return oland(self,cls,high)
def join(self,c,cls,edge,a,st):
    if c not in 'gjyq': return oj(self,c,cls,edge,a,st)
    X,N,R,D=self.X,self.N,self.R,self.D
    go=edge+self.low[cls]+(16 if c=='q' else 0); (lx,ly),ang=self.land(cls,False); b=(go+lx,ly); u,v=direction(ang)
    if c=='q':
        s=st[-1]; s.parts=[]; start=(edge,D); d=math.dist(start,b); p,q=direction(62)
        c1,c2=(start[0]+p*d*.35,start[1]+q*d*.35),(b[0]-u*d*.35,b[1]-v*d*.35); ease=.5; first=.95; k0=None
    else:
        k=next(i for i,s in enumerate(st) if s!='dot' and s.path()[0][-1][1]<D*.5); e=edge
        w,low=(1.55,.74) if LOOP=='full' else (1.0,.80)
        L=(e-R*w,D*low); bx=e-R*w*.50; s=S((e,X),(e,D*.45),((e,D*.84),(e-R*w*.16,D),(bx,D)),((e-R*w*.82,D),(L[0],D*(low+.17)),L)); s.into=''
        st[k]=s; start=L; d=math.dist(L,b)
        c1,c2=(L[0]+R*.02,L[1]-D*(.42 if LOOP=='full' else .30)),(b[0]-u*d*.46,b[1]-v*d*.46); ease=.35; first=1
        st.append(st.pop(k)) if False else None
    s.joins=True; s.parts.append(("C",start,c1,c2,b,6)); parts=len(s.parts); light=.62; thin=max(B.JOIN,B.JOIN_MIN/(2*self.w)); soft=lambda z:z*z*(3-2*z)
    def narrow(t):
        q=t*parts-(parts-1)
        if q<light: return first+(thin-first)*soft(min(1,max(0,(q+ease)/(light+ease))))
        return thin+(.66-thin)*soft((q-light)/(1-light))
    s.narrow=narrow; return go
Hand.land,Hand.join=land,join
def word(hand,t,new):
    """[(contours, x)] of a word; new: the joins of the demo too"""
    x=0; out=[]; last={}
    for i,c in enumerate(t):
        n=t[i+1:i+2]; cls=B.ENTRY.get(n) if n else None; hand.nxt=n
        on=bool(n) and (c not in B.BREAK or new and c in 'gjyq' and not(c=='q' and n!='u')) and not(cls=='cross' and c not in B.TOP and not new)
        last[c]=last.get(c,0)+1; v=(i%3)+1
        cs,go=hand.draw(c,cls if on else None,version=v)
        if not i: x=hand.left[B.ENTRY[c]]
        f=hand.stray(c,v)
        for k in cs:
            if k[0]==B.DOT:
                d=f(k[1],hand.A-12); q=B.shifted(B.spot(x+k[1]+B.TAN*(hand.A-12),hand.A-12+hand.w,hand.w*1.3),d)[0]
            else: q=B.place([k],x,hand.w)[0]
            out.append(q)
        x+=go+(0 if on or not n else hand.left[cls])
        if not on and n: x+=next((r for (a,b),r in B.NEAR.items() if c in a and n in b),0)
    return out,x
def path(cs):
    p=skia.Path(); 
    for c in cs:
        for o in c:
            if o[0]=='M': p.moveTo(*o[1])
            elif o[0]=='L': p.lineTo(*o[1])
            elif o[0]=='Q': p.quadTo(*o[1],*o[2])
            else: raise SystemExit(o)
        p.close()
    return p
tf=skia.Typeface.MakeFromFile('/home/user/arbux-font/build/var/ArbuxSans[opsz,wght].ttf')
def main(out):
    global LOOP
    rows=['going','enjoy','eyes','quick','next','lazy']; W,H=2000,2*(6*215+90)+110; s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0xffffffff); ink=skia.Paint(AntiAlias=True,Color=0xff14172b); soft=skia.Paint(AntiAlias=True,Color=0xff5a6078); blue=skia.Paint(AntiAlias=True,Color=0xff1746d1)
    big,small=skia.Font(tf,40),skia.Font(tf,30); xs=(60,720,1380)
    for x,t in zip(xs,('Today','1: Small loop','2: Full loop')): c.drawString(t,x,60,big,soft if t=='Today' else blue)
    y=100
    for style,name in ((0,'Neat'),(100,'Quick')):
        B.use(style); B.WAVY.add('x'); hand=Hand(400); hand.low['cross']=325*B.NARROW; c.drawRect(skia.Rect(40,y,W-40,y+3),skia.Paint(Color=0xffd5daea)); c.drawString(name,60,y+52,big,ink); y+=60
        for r in rows:
            one=not set(r[:-1])&set('gjy')
            for j,x in enumerate(xs):
                if j==2 and one: c.drawString('only one way',x,y+125,small,soft); continue
                LOOP='full' if j==2 else 'small'
                cs,adv=word(hand,r,j>0); p=path(cs); k=.19; c.save(); c.translate(x,y+140); c.scale(k,-k); c.drawPath(p,ink); c.restore()
            y+=215
        y+=30
    s.makeImageSnapshot().save(out,skia.kPNG)
if __name__=='__main__': main('/tmp/fx/demo.png')
