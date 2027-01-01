"""The iron gate between the entry passage and the patio of an Andalusian house: you see right through it (own design)."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
def scr_(o,x,y,r,h,s):   # an S of bent iron: a curl at each end, joined by a long bend
    A=[];yt=y+h/2-r
    for i in range(13):
        t=i/12;q=r*(.30+.70*t);a=(1-t)*7.2;A.append((x+s*q*cos(a),yt+q*sin(a),0))   # from the eye of the curl out to its side, going down
    P=A+[(2*x-p[0],2*y-p[1],0) for p in A[::-1]];T(o,'matte',P,.0055,4,(1,1,1))
def cnl_(o,s,g,c,H):
    f=.034;bx=lambda w,h,x,y,d=.034:b_(o,'matte',w,h,d,x,y,0,(1,1,1),.002)
    for e in(-1,1):bx(f,H,c+e*(g/2-f/2),H/2)
    for y in(.03,.30,.98,1.16,H-.30,H-.02):bx(g-2*f,.026 if 0<y<H-.03 else .04,c,y,.028)
    for z in(.006,-.006):b_(o,'matte',g-2*f,.25,.004,c,.165,z,(.92,.92,.92),0)
    k=max(1,round((g-2*f)/.20));w=(g-2*f)/k;x0=c-(g-2*f)/2
    for i in range(1,k):bx(.013,H-.34,x0+w*i,.30+(H-.34)/2-.01,.013)
    for i in range(k):
        x=x0+w*(i+.5)
        for y in(1.07,H-.16):ring(o,'matte',.062,.0055,(x,y,0),(1,1,1),16,pi/2,4);[bx(w/2-.068,.011,x+e*(w/4+.031),y,.011) for e in(-1,1)]
        for y,hh in((.64,.30),(1.305,.25),(1.615,.25)):scr_(o,x,y,w*.27,hh*1.12,1 if i%2 else -1)
        S(o,'brass',.012,(x,.64,0),(1,1,1),1,8)
    for z in(-1,1):
        X=c+s*(g/2-.05);b_(o,'brass',.036,.15,.006,X,1.07,z*.019,(1,1,1),.001);T(o,'brass',[(X,1.10,z*.02),(X,1.10,z*.055),(X-s*.09,1.10,z*.058)],.007,7,(1,1,1))
_TC=['#26282a','#26493b','#5b2a24','#2c4660','#e9e6dd','#8a6a3a']
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drcnl'+x_+('_o' if o_ else ''),'Iron patio gate' if not(j_ or o_) else '','iron gate grille cancela wrought see-through Seville Córdoba patio doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),cnl_),_TC))
