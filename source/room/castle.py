"""A storybook castle of 1886: a tall hall with a stepped gable, a great round tower of three floors with a winding stair, a round turret, a roof terrace behind battlements, a walled court. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import arcy,fill,hood,lancet,rod
import spiral
OAK=(.40,.28,.18);TIL=(.50,.36,.26);STO=(.55,.52,.46);G=0;EXT=16;WOOD='walnut';U=2.9;H0=5.6;H2=2.7;GY=-.45
CX,CT,HT=6.28,2.76,2.5;RI=float(np.hypot(HT,.75));RO=RI+.14;W0=((-1.5556-.35,-1.5556+.35),(-.475,.475))   # the round tower: its middle, half its width at the doorways, its radius inside and out; two windows to a side
_st=lambda a,b:spiral.plan(a,b,CX+1.05,CT+1.05,.85,255,frame='black',mt='limest',hr='brass')
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.7:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(clip=99.,H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='castle',ground=1,gy=GY,lot=[.1,-.8,11.4,10.6],path=[0,0,9.2],foot=[.15,-.9,8.9,7.6],rooms=[
 R('hall','Great hall',-3.6,3.6,-.60,4.60,STO,.35,G,H0),R('library','Library',-7.6,-3.72,-.60,4.60,OAK,.5),R('dining','Round-table room',CX-HT,CX+HT,CT-HT,CT+HT,OAK,-.5),R('stair','Stair hall',1.02,3.6,-5.8,-.72,STO,-.3),
 R('kitchen','Kitchen',-3.6,.90,-5.8,-.72,TIL,.4),R('pantry','Pantry',-5.60,-3.72,-5.8,-.72,TIL,.2),R('mech','Boiler room',-7.6,-5.72,-5.8,-.72,STO,.2),R('laundry','Laundry',3.72,7.0,-5.8,-3.30,TIL,-.35),R('bath','Bathroom',3.72,7.0,-3.18,.08,TIL,-.35),
 R('landing','Gallery over the hall',1.02,3.6,-5.8,-.72,OAK,-.3,U,H2),R('main','Star bedroom',-3.6,.90,-5.8,-.72,OAK,.4,U,H2),R('dress','Dressing room',-5.60,-3.72,-5.8,-.72,OAK,.2,U,H2),R('bathu','Castle bath',-7.6,-5.72,-5.8,-.72,TIL,.2,U,H2),
 R('gallery','Music gallery',3.72,7.0,-5.8,.08,OAK,-.4,U,H2),R('two','Tower bedroom',CX-HT,CX+HT,CT-HT,CT+HT,OAK,.5,U,H2),R('top','Lookout room',CX-HT,CX+HT,CT-HT,CT+HT,OAK,.5,2*U,2.6),
 R('porch','Front steps',-1.3,1.3,4.74,6.1,STO,.2,G,3.0),R('terrace','Roof terrace',-7.48,-3.74,-.58,4.48,STO,.5,U,2.6),R('court','Kitchen court',-3.6,.90,-8.6,-5.94,STO,pi-.3,G,2.8)],
 win=[(0,2,-2.95,-2.05,.95,3.7,2),(0,2,2.05,2.95,.95,3.7,2),(0,2,-1.05,-.15,3.15,5.15,2),(0,2,.15,1.05,3.15,5.15,2),(0,1,.9,1.75,3.75,5.2,2),(0,1,2.6,3.45,3.75,5.2,2),
  (1,2,-6.6,-5.75,.70,2.35,1),(1,2,-5.4,-4.55,.70,2.35,1),(1,1,.5,1.35,.70,2.35,1),(1,1,2.6,3.45,.70,2.35,1),*[(r,2,CX+a,CX+b,.70,2.35,1) for r in(2,14,15) for a,b in W0],*[(r,3,CT+a,CT+b,.70,2.35,1) for r in(2,14,15) for a,b in W0],(15,1,CT-.35,CT+.35,.70,2.25,1),(15,0,CX-.35,CX+.35,.70,2.25,1),
  (3,0,2.4,3.2,.80,2.35,1),(4,0,-3.2,-1.6,1.15,2.15,3),(5,0,-5.0,-4.3,1.4,2.15,1),(6,1,-3.9,-3.1,1.4,2.15,1),(7,3,-5.0,-4.1,1.3,2.15,1),(8,3,-1.95,-1.15,1.3,2.15,1),
  (9,0,2.3,3.1,.75,2.35,1),(10,0,-3.0,-2.15,.65,2.35,1),(10,0,-.75,.10,.65,2.35,1),(11,0,-5.0,-4.3,1.0,2.15,1),(12,1,-3.9,-3.1,1.2,2.2,1),
  (13,3,-5.0,-4.1,.65,2.35,1),(13,3,-3.4,-2.5,.65,2.35,1),(13,3,-1.8,-.9,.65,2.35,1),(13,0,4.9,5.8,.65,2.35,1),
 ],
 doors=[(0,1,1.5,2.9,2.3),(0,2,CT-.6,CT+.6,2.3),(0,3,2.2,3.4,2.3),(0,4,-2.6,-1.7,2.1),(4,5,-3.0,-2.15,2.08),(5,6,-4.6,-3.75,2.08),(3,7,-5.1,-4.25,2.08),(3,8,-2.6,-1.75,2.08),
  (9,10,-5.72,-4.92,2.08),(9,13,-2.6,-1.7,2.1),(10,11,-3.0,-2.15,2.08),(11,12,-5.2,-4.4,2.08),(13,14,CX-.43,CX+.43,2.1),(0,16,-.75,.75,2.35),(11,17,-5.1,-4.2,2.15),(4,18,-.9,0,2.15)],
 over=[(9,0,1.4,3.2,U,5.25)],out={16:(5,),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=3,b=9,x0=1.02,x1=2.02,z0=-4.9,z1=-1.2,ax=1,s=-1,n=15,well=[1.02,2.02,-4.9,-1.5],rail=1),_st(2,14),_st(14,15)],round={2:dict(flat=.75,chords=[(0,CX-.43,CX+.43)]),14:dict(flat=.75,chords=[(1,CT-.6,CT+.6)]),15:dict(flat=.75)})
# a wine cellar under the kitchen and the stair hall, its stair below the one going up
PLAN['rooms'].append(R('cellar','Wine cellar',-3.6,3.6,-5.8,-.72,(.50,.48,.44),.5,-2.7,2.35))
PLAN['stairs'].append(dict(a=19,b=3,x0=1.02,x1=2.02,z0=-4.9,z1=-1.65,ax=1,s=-1,n=13,well=[1.02,2.02,-4.9,-1.95],rail=1,under=1))
XL,XH,XB,XT0=-7.74,3.74,7.14,3.58;ZB,ZM,ZC,ZF=-5.94,-.58,.06,4.74;EV=5.72;SL,SW=1.05,.90;RY=EV+XH*SL;YT=2.80;TT=8.72
def pointed(W,h):return W<1.4 and h>=1.6*W
_t=lambda x,z,sx,r,*q:(x+sx*(r*.74-.14),z+r*.74-.14,r,*q)
TUR=(_t(XL,ZF,-1,.80,GY,4.75,0),_t(-XH,ZF,-1,.46,4.4,7.3,1.7))   # x, z, radius, foot, top, height of the cone
NT=16   # sides of a turret
def ring(cx,cz,R,y):return [np.array((cx+R*np.sin((k+.5)*2*pi/NT),y,cz+R*np.cos((k+.5)*2*pi/NT))) for k in range(NT)]
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+[(3,CT-.6,CT+.6,0,2.3,XH),(2,CX-.43,CX+.43,U,U+2.1,ZC)],EXT);W=s.wall
    for w,a,b,at in((2,-XH,XH,ZF),(3,ZC,ZF,XH),(2,XH,XB,ZC),(3,ZB,ZC,XB),(0,XL,XB,ZB),(1,ZB,ZF,XL),(2,XL,-XH,ZF)):W(w,3,a,b,GY,-.06,at)
    W(2,0,-XH,XH,-.06,EV,ZF);W(3,0,ZC,ZF,-.06,EV,XH);W(2,0,XH,XB,-.06,EV,ZC)
    tw.wall(2,3,GY,-.06);tw.wall(2,0,-.06,U-.12,COL[0]);tw.wall(14,0,U-.12,2*U-.12,COL[0]);tw.wall(15,0,2*U-.12,TT,COL[0]);tw.cone(CX,CT,RO-.22,TT+.05,1.85,32)
    W(3,0,ZB,ZC,-.06,EV,XB);W(0,0,XL,XB,-.06,EV,ZB);W(1,0,ZB,ZM,-.06,EV,XL);W(1,0,ZM,ZF,-.06,YT,XL);W(2,0,XL,-XH,-.06,YT,ZF);W(2,0,XL,-XH,YT,EV,ZM);W(1,0,ZM,ZF,YT,EV,-XH)
    s.gable_z(-XH,XH,ZB,ZF,EV,SL,.22,0,mat=0,cut=[(-1,ZB-.3,ZM),(1,ZB-.3,ZF+.4)])
    s.gable_x(XL,-1.2,ZB,ZM,EV,SW,.10,0,walls=(1,),mat=0);s.gable_x(1.0,XB,ZB,ZC,EV,SW,.12,0,walls=(3,),mat=0)
    for cx,cz,r,y0,y1,h in TUR:
        P=ring(cx,cz,r,y1);l=2*r*np.sin(pi/NT)
        for k in range(NT):
            a,b=P[k-1],P[k];u=unit(b-a);n=unit(((a+b)/2-(cx,y1,cz)));PL.append((EXT,20,tuple(a-np.array(u)*.004),u,(0,-1,0),l+.008,y1-y0,n,COL[0],[]))
        if h:
            Q=ring(cx,cz,r+.16,y1+.20)
            for k in range(NT):
                a,b=Q[k-1],Q[k];m=(a+b)/2;top=np.array((cx,y1+.20+h,cz));dn=m-top;d=np.linalg.norm(dn);u=np.array(unit(b-a));L_=np.linalg.norm(b-a);n=np.cross(u,dn);n=n if n[1]>0 else -n;s.slope(top-u*L_/2,tuple(u),L_,dn,d,n,[(0,d),(L_,d),(L_/2,0)])
        else:
            Q=ring(cx,cz,r,y1-.02);[None for _ in Q]
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B=t.B
    def bar_(t,w,c,y,at,o,W,h,d,rz=0,mat='ext'):
        p=t.pt(w,c,y,at,o);t.B(W,h,d,p,mat,rz=rz) if w in(0,2) else t.B(d,h,W,p,mat,rx=-rz)
    bar=lambda *a,**k:bar_(t,*a,**k)
    def dress(t,w,a,b,lo,hi,at,glass):
        bar=lambda *a,**k:bar_(t,*a,**k)
        s=1 if w>1 else -1;al=w in(0,2);c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at)
        if pointed(W,hi-lo):
            ys=hi-W*.866;fill(t.m,'ext',al,at+s*.012,at-s*.05,a,b,hi,lambda x:arcy(a,b,ys,x),7);hood(bar,w,a,b,ys,at,.035,.11,.09)
            for i in range(int((ys-lo)/.26)+1):   # long and short stones beside the glass
                y=lo+.13+.26*i
                if y+.13>ys+.05:break
                for x,e in((a,-1),(b,1)):l=.20 if i%2 else .12;bar(w,x+e*l/2,y,at,.018,l,.245,.05)
            bar(w,c,(lo+hi)/2,at,-.055,.045,hi-lo,.05);bar(w,c,ys,at,-.055,W,.045,.05)
        else:
            n=max(1,round(W/.55));[bar(w,q,(lo+hi)/2,at,.02,.12,hi-lo+.2,.05) for q in(a-.06,b+.06)];bar(w,c,hi+.07,at,.03,W+.36,.14,.07);[bar(w,a+W*i/n,(lo+hi)/2,at,-.04,.08,hi-lo,.09) for i in range(1,n)]
        bar(w,c,lo-.05,at,.05,W+.30,.10,.14)
    for q in wins:dress(t,*q,glass)
    for r,w,a,b,lo,hi,_ in PLAN['win']:
        if r in(2,14,15):gl=[];y={2:0,14:U,15:2*U}[r];dress(Trim(g,(EXT,100+10*r+w),GY),w,a,b,lo+y,hi+y,(CT-HT-.14,CX-HT-.14,CT+HT+.14,CX+HT+.14)[w],gl);glass.append(('r',r,*gl[0]))
    # the round tower: a foot, stone courses, a crown of battlements on corbels round its pointed roof
    def arc(r0,r1,y0,y1,a0=0.,a1=2*pi,mat='ext',n=64):
        m=t.m if mat=='ext' else t.g(EXT,mat);k=max(1,round(n*(a1-a0)/(2*pi)))
        for i in range(k):spiral.wedge(m,mat,CX,CT,r0,r1,a0+(a1-a0)*i/k,a0+(a1-a0)*(i+1)/k,y0,y1,1)
    def rb(w,h,d,a,r,y,mat='ext'):B(w,h,d,(CX+r*np.cos(a),y,CT+r*np.sin(a)),mat,ry=pi/2-a)
    A0,A1=-np.arcsin((CT-ZC)/(RO+.05)),pi-np.arccos((CX-XH)/(RO+.05));arc(RO-.05,RO+.10,GY,-.10,A0,A1);arc(RO-.05,RO+.05,-.10,-.04,A0,A1)
    for y in(U-.12,2*U-.12):arc(RO-.05,RO+.045,y-.07,y+.07,A0,A1)
    for i in range(36):
        for k in range(3):rb(.15,.13,.10+.08*k,(i+.5)*pi/18,RO+.02+.035*k,TT-.62+.12*k,)
    arc(RO-.05,RO+.26,TT-.30,TT-.16);arc(RO-.02,RO+.22,TT-.16,TT+.42);arc(RO-.06,RO+.26,TT+.42,TT+.49);arc(RO-.45,RO,TT-.02,TT+.06)
    for i in range(14):
        a0=(i-.27)*2*pi/14;a1=(i+.27)*2*pi/14;arc(RO-.02,RO+.22,TT+.49,TT+.98,a0,a1,n=80);arc(RO-.06,RO+.26,TT+.98,TT+1.05,a0-.012,a1+.012,n=80)
    yt=TT+.05+(RO-.22)*1.85;t.lathe([(0,yt-.20),(.12,yt-.18),(.07,yt),(.15,yt+.14),(.07,yt+.30),(.024,yt+.38),(.016,yt+1.6),(0,yt+1.62)],(CX,0,CT),12,'black')
    for i in range(5):B(.70-.12*i,.09,.012,(CX+.02+(.70-.12*i)/2,yt+1.48-.095*i,CT),'black')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for x in(a-.09,b+.09):bar(w,x,(lo+hi)/2,at,.04,.18,hi-lo,.12)
        bar(w,c,hi+.09,at,.04,b-a+.5,.18,.12);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        if w==2 and lo<1 and b-a>1.2:   # over the front door a pointed hood on short columns with a carved star
            fill(t.m,'ext',True,at+.03,at,a-.1,b+.1,hi+.18,lambda x:arcy(a-.1,b+.1,hi+.18,x),9,False) if 0 else None;ys=hi+.18
            for x in(a-.27,b+.27):t.lathe([(0,0),(.13,0),(.13,.10),(.085,.16),(.085,2.18),(.14,2.34),(.14,2.42),(0,2.42)],(x,0,at+.16),12);bar(w,x,2.49,at,.14,.34,.14,.30)
            for x in(-1.3,1.3):B(.30,.72,1.16,(x,.36,at+.66));B(.38,.09,1.24,(x,.76,at+.66));t.lathe([(0,.80),(.10,.80),(.07,.86),(.15,.95),(.17,1.06),(.13,1.17),(0,1.22)],(x,0,at+1.08),12)
    def crown(x0,x1,z0,z1,y,sides=(0,1,2,3),h=.55,skip=()):   # a parapet on little corbels, with raised blocks along the top
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w not in sides:continue
            L_=b-a;n=max(1,round((L_-.5)/.92));bar(w,(a+b)/2,y+h/2,at,-.02,L_+.24,h,.28);bar(w,(a+b)/2,y+h+.03,at,-.02,L_+.30,.07,.36)
            for i in range(n+1):c=a+.20+(L_-.40)*i/n;bar(w,c,y+h+.30,at,-.02,.50,.48,.28);bar(w,c,y+h+.57,at,-.02,.58,.07,.36)
            for c in np.arange(a+.18,b-.05,.42):bar(w,c,y-.10,at,.06,.16,.20,.14);bar(w,c,y-.24,at,.03,.12,.10,.08)
    crown(XL,-XH,ZM,ZF,YT,sides=(1,2),h=.62)
    for cx,cz,r,y0,y1,h in TUR:
        if h:
            t.lathe([(0,y1),(r+.02,y1),(r+.12,y1+.08),(r+.12,y1+.18),(r,y1+.24),(0,y1+.24)],(cx,0,cz),NT);yt=y1+.20+h;t.lathe([(0,yt-.12),(.07,yt-.10),(.05,yt+.02),(.10,yt+.12),(.05,yt+.22),(.018,yt+.30),(.014,yt+1.0),(0,yt+1.02)],(cx,0,cz),10,'black')
            for i in range(4):B(.44-.09*i,.07,.012,(cx+.02+(.44-.09*i)/2,yt+.94-.075*i,cz),'black',rz=0)
            for k in range(8) if r>.6 else range(1,8,2):   # slit windows
                a=k*pi/4;x,z=cx+(r*.985+.004)*np.sin(a),cz+(r*.985+.004)*np.cos(a)
                if np.sin(a)*(1 if cx>4 else -1)+np.cos(a)<.5:continue
                for y in((1.4,4.2,7.0,9.6) if r>.6 else (y1-.8,)):B(.12,.66,.03,(x,y,z),'black',ry=a);B(.26,.08,.07,(x,y-.38,z),ry=a);B(.26,.08,.07,(x,y+.37,z),ry=a)
        else:
            t.lathe([(0,y1),(r+.02,y1),(r+.14,y1+.10),(r+.14,y1+.50),(r-.10,y1+.50),(r-.10,y1+.30),(0,y1+.30)],(cx,0,cz),20)
            for k in range(8):a=(k+.5)*pi/4;B(.36,.42,.24,(cx+(r+.02)*np.sin(a),y1+.71,cz+(r+.02)*np.cos(a)),ry=a)
            for k in(5,6,7,0):
                a=k*pi/4;x,z=cx+(r*.985+.004)*np.sin(a),cz+(r*.985+.004)*np.cos(a)
                if np.sin(a)*(1 if cx>4 else -1)+np.cos(a)<.5:continue
                for y in(1.4,3.9):B(.12,.66,.03,(x,y,z),'black',ry=a);B(.26,.08,.07,(x,y-.38,z),ry=a);B(.26,.08,.07,(x,y+.37,z),ry=a)
        if y0>0:t.lathe([(0,y0-.95),(.06,y0-.92),(.10,y0-.80),(.16,y0-.62),(.20,y0-.60),(.26,y0-.38),(.32,y0-.36),(r-.06,y0-.12),(r+.05,y0-.10),(r+.05,y0+.02),(0,y0+.02)],(cx,0,cz),14)
        else:t.lathe([(0,GY),(r+.14,GY),(r+.14,-.10),(r+.02,-.01),(0,-.01)],(cx,0,cz),16)
        for y in((2.71,5.56,8.5) if r>.9 else ()):t.lathe([(0,y),(r-.02,y),(r+.07,y+.03),(r+.07,y+.12),(r-.02,y+.16),(0,y+.16)],(cx,0,cz),8)
    # stepped gable on the front, plain stone edges elsewhere
    n=8
    for q in(-1,1):
        for i in range(n):
            x=XH*(1-(i+.5)/n);y=EV+SL*XH*(i+1)/n+.16
            B(XH/n+.02,.62,.30,(q*x,y-.29,ZF-.10));B(XH/n+.10,.07,.38,(q*x,y+.05,ZF-.10))
    B(.62,.50,.30,(0,RY+.22,ZF-.10));B(.72,.07,.38,(0,RY+.50,ZF-.10));t.lathe([(0,0),(.12,0),(.07,.08),(.14,.22),(.10,.34),(0,.42)],(0,RY+.53,ZF-.10),12)
    t.rake(0,XH,RY+.12,SL,ZB+.10,.30,.28);t.rakex((ZB+ZM)/2,(ZM-ZB)/2,EV+(ZM-ZB)/2*SW+.12,SW,XL+.10,.30,.28);t.rakex((ZB+ZC)/2,(ZC-ZB)/2,EV+(ZC-ZB)/2*SW+.12,SW,XB-.10,.30,.28)
    # a round star window under the gable's point (carved, no glass)
    P,F,U_=K.lathe([(0,0),(.62,0),(.62,.07),(.50,.07),(.50,.03),(0,.03)],32);t.m.add('ext',np.array(P)[:,[0,2,1]]+np.array((0,7.35,ZF+.01)),F[:,::-1],U_)
    for i in range(6):a=i*pi/3;B(.09,.40,.05,(.24*np.sin(a),7.35+.24*np.cos(a),ZF+.05),rz=-a)
    # stone courses at each floor
    for w,a,b,at,ys in((2,-XH,XH,ZF,(.0,)),(3,ZB,ZC,XB,(.0,2.78)),(0,XL,XB,ZB,(.0,2.78)),(1,ZB,ZM,XL,(.0,2.78)),(1,ZM,ZF-.7,XL,(.0,)),(2,XL+.7,-XH,ZF,(.0,))):
        for y in ys:bar(w,(a+b)/2,y+(.02 if y<1 else 0),at,.035,b-a+.06,.14,.08)
    # chimneys: the great fireplace in the hall, the kitchen
    for x,z,y0,y1 in((.30,-.25,8.4,11.3),(-3.0,-5.72,5.6,9.7)):
        B(.95,y1-y0,.62,(x,(y0+y1)/2,z));B(1.10,.12,.76,(x,y1+.02,z));B(1.02,.10,.68,(x,y0+(y1-y0)*.62,z));[t.lathe([(0,0),(.15,0),(.12,.10),(.12,.50),(.16,.58),(.16,.64),(0,.64)],(x+q*.26,y1+.08,z),8) for q in(-1,1)]
    t.steps(-1.15,1.15,6.1,1,2)
    def low(x0,x1,z0,z1,h=1.0):
        B(x1-x0,h-GY,z1-z0,((x0+x1)/2,(h+GY)/2,(z0+z1)/2));B(x1-x0+.08,.08,z1-z0+.08,((x0+x1)/2,h+.04,(z0+z1)/2));al=x1-x0>z1-z0;L_=max(x1-x0,z1-z0);n=max(1,round((L_-.4)/.9))
        for i in range(n+1):o=(i/n-.5)*(L_-.44);B(.44 if al else z1-z0 if 0 else .30,.30,.30 if al else .44,((x0+x1)/2+(o if al else 0),h+.23,(z0+z1)/2+(0 if al else o)))
    low(-3.62,-3.32,-8.6,ZB,.8);low(.62,.92,-8.6,ZB,.8);low(-3.32,-1.35,-8.62,-8.34,.8);low(-.15,.62,-8.62,-8.34,.8);t.steps(-1.30,-.20,-8.6,-1,2)
    for w,c,y,at in((2,-1.28,2.15,ZF),(2,1.28,2.15,ZF),(0,.35,2.1,ZB),(2,-5.45,U+1.95,ZM)):   # iron lanterns by the doors
        p=t.pt(w,c,y,at,.20);B(.03,.03,.20,t.pt(w,c,y+.24,at,.10),'black',ry=0 if w in(0,2) else pi/2);t.lathe([(0,.24),(.02,.24),(.11,.13),(.11,.11),(0,.11)],p,6,'black');t.lathe([(0,.11),(.085,.11),(.065,-.12),(0,-.12)],p,6,'white');t.lathe([(0,-.12),(.08,-.12),(.03,-.18),(0,-.20)],p,6,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    side=lambda r,w:((RMS[r][4],RMS[r][2],RMS[r][5],RMS[r][3])[w],1 if w<2 else -1,w in(0,2));W_='walnut'
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);b,s,_=side(r,w);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:m=g((r,w),W_);c=((x+p)/2,y+.075,b+s*.009) if al else (b+s*.009,y+.075,(x+p)/2);vic.bx(m,W_,p-x,.15,.018,c,ry=0 if al else pi/2)
                x=k
        if h<3 and q[0] not in('laundry','bath','bathu','pantry','top'):   # beams
            m=g((r,4),W_);al=(x1-x0)<(z1-z0);n=max(2,round((max(x1-x0,z1-z0))/1.15))
            if r in(2,14):
                for i in range(1,5):
                    d=(i-2.5)*.98;z=CT+d;h_=float(np.sqrt((RI-.02)**2-d*d));e=(.93**2-(z-CT-1.05)**2);cuts_=[(CX-h_,CX+h_)] if e<=0 else [(CX-h_,CX+1.05-float(np.sqrt(e))),(CX+1.05+float(np.sqrt(e)),CX+h_)]
                    for u,v in cuts_:
                        if v-u>.05:vic.bx(m,W_,v-u,.15,.13,((u+v)/2,y+h-.075,z),r=.01,seg=.7)
                continue
            for i in range(1,n):
                f=i/n;c=(((x0+x1)/2,y+h-.075,z0+(z1-z0)*f) if al else (x0+(x1-x0)*f,y+h-.075,(z0+z1)/2));vic.bx(m,W_,(x1-x0) if al else .13,.15,.13 if al else (z1-z0),c,r=.01,seg=.7)
    for r,w,a,b,y0,y1,n in PLAN['win']:
        if not pointed(b-a,y1-y0):continue
        at,s,al=side(r,w);y=Y0[r];ys=y+y1-(b-a)*.866;fill(g((r,w),'white'),'white',al,at-s*.015,at-s*.085,a,b,y+y1,lambda x:arcy(a,b,ys,x),8);lancet(None,g((r,w),'black'),g((r,w),'stain'),al,at-s*.088,a,b,y+y0,y+y1,n)
    m=g((0,4),W_);x1,y_=3.6,3.1   # the hall: curved timbers springing from stone corbels
    for z in(.30,2.17,4.05):
        for s in(-1,1):
            P=[(s*(x1-.08-2.0*u**1.35),y_+(H0-.14-y_)*(1-(1-u)**1.7)) for u in np.linspace(0,1,9)]
            for (x,y),(x2,y2) in zip(P[:-1],P[1:]):vic.bx(m,W_,np.hypot(x2-x,y2-y)+.03,.15,.14,((x+x2)/2,(y+y2)/2,z),rz=np.arctan2(y2-y,x2-x),r=.012,seg=.5)
            vic.bx(m,W_,.12,H0-y_,.14,(s*(x1-.06),(H0+y_)/2,z),r=.01,seg=.6);P,F,U_=K.lathe([(0,-.24),(.04,-.22),(.10,-.08),(.14,-.02),(.14,.04),(0,.04)],12);g((0,4),'white').add('white',P+np.array((s*(x1-.10),y_,z)),F,U_)
        vic.bx(m,W_,2*x1,.18,.15,(0,H0-.09,z),r=.012,seg=.6);P,F,U_=K.lathe([(0,-.12),(.05,-.08),(.08,0),(.05,.06),(.05,.10)],10);m.add(W_,P+np.array((0,H0-.27,z)),F,U_)
    for x in(-1.75,0,1.75):vic.bx(m,W_,.12,.12,5.2,(x,H0-.06,2.0),r=.01,seg=.7)
