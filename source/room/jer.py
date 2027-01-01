"""A courtyard house of golden limestone as built in the Old City of Jerusalem in the 1800s: thick walls, a stone vault over every room and low domes on the flat roof, an open court with a cistern, and an outside stair up to a gallery and a terrace. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
SLB=(.60,.53,.44);TIL=(.60,.52,.44);STO=(.60,.54,.45);G=0;EXT=18;U=3.8;H1,H2=3.4,3.2;GY=-.30
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-6.3,6.3,-7.6,7.0;CL,CR,CB,CF=-2.9,2.9,-2.7,3.46;GAL=-1.4;SX0,SX1,SZ1,NT=1.86,2.86,3.2,19
pair=lambda r,w,c,lo,hi:[(r,w,c-.72,c-.08,lo,hi,1),(r,w,c+.08,c+.72,lo,hi,1)]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='jer',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,12,11],path=[0,0,10],foot=[0,-.3,7.0,8.2],rooms=[
 R('entry','Entry passage',-1.18,1.18,3.6,ZF_,SLB,pi),R('kitchen','Kitchen',A,-1.3,3.6,ZF_,TIL,.6),R('study','Study',1.3,B_,3.6,ZF_,TIL,-.6),R('dining','Dining room',A,-3.04,CB,3.48,TIL,pi/2),
 R('wash','Laundry and bathroom',3.04,B_,CB,-.6,TIL,-.3),R('mech','Furnace room',3.04,B_,-.48,3.48,STO,.3),R('salon','Vaulted salon',A,1.5,ZB_,-2.84,TIL,pi),R('guest','Guest bedroom',1.62,B_,ZB_,-2.84,TIL,-.5),
 R('hall','Upstairs hall',A,B_,-4.2,-2.84,TIL,pi/2,U,H2),R('main','Main bedroom',A,-2.2,ZB_,-4.32,TIL,.5,U,H2),R('closet','Dressing closet',-2.08,-.5,ZB_,-4.32,TIL,.2,U,H2),R('bath','Vaulted bath',-.38,1.8,ZB_,-4.32,TIL,0,U,H2),
 R('two','Second bedroom',1.92,B_,ZB_,-4.32,TIL,-.5,U,H2),R('three','Third bedroom',A,-3.04,CB,3.48,TIL,.5,U,H2),R('upper','Upper salon over the street',A,2.9,3.6,ZF_,TIL,.4,U,H2),
 R('court','Stone court',CL,CR,CB,CF,SLB,pi,G,3.8),R('terrace','Roof terrace',3.04,B_,CB,ZF_,SLB,.5,U,2.6),R('gallery','Gallery over the court',CL,CR,CB,GAL,SLB,pi,U,2.6),R('stoop','Front step',-1.5,1.5,7.14,8.1,SLB,.1,G,3.0)],
 win=[*pair(1,2,-3.8,1.0,2.4),*pair(2,2,3.8,1.0,2.4),(3,3,-1.3,-.6,.9,2.4,1),*pair(6,0,-4.35,.9,2.4),*pair(6,0,-.45,.9,2.4),*pair(7,0,3.96,.9,2.4),
  (8,2,.7,1.4,.8,2.3,1),*pair(9,0,-4.25,.8,2.25),(11,0,.38,1.04,1.35,2.3,1),*pair(12,0,4.11,.8,2.25),(13,3,-1.5,-.8,.8,2.3,1),(13,3,1.58,2.28,.8,2.3,1),
  *pair(14,2,-4.77,.8,2.25),(14,2,-2.5,-.9,.62,2.42,1),*pair(14,2,1.37,.8,2.25),(14,0,-2.05,-1.35,.8,2.3,1),(14,0,1.02,1.72,.8,2.3,1)],
 doors=[(0,1,4.85,5.75,2.2),(0,2,4.85,5.75,2.2),(0,15,-.80,.80,2.6),(0,18,-.62,.62,2.45),(1,3,-5.1,-4.2,2.15),(2,5,3.4,4.2,2.1),(3,15,1.45,2.35,2.35),(3,6,-5.1,-4.2,2.15),(4,15,-2.5,-1.7,2.15),(6,7,-5.7,-4.8,2.15),(6,15,-1.15,.25,2.6),
  (8,9,-3.6,-2.7,2.15),(8,11,.64,1.44,2.1),(8,12,2.7,3.6,2.15),(8,13,-5.7,-4.8,2.15),(8,16,4.75,5.75,2.35),(8,17,-1.55,-.55,2.35),(9,10,-5.55,-4.75,2.1),(13,14,-5.1,-4.2,2.15),(14,16,4.85,5.75,2.3)],
 way=[(17,16,-2.6,-1.5,2.2)],out={15:(5,),16:(5,),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=15,b=17,x0=SX0,x1=SX1,z0=GAL,z1=SZ1,ax=1,s=-1,n=NT,well=[SX0,SX1,GAL,SZ1],own=1,lo=2,mt='black')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Cool cellar',1.5,6.3,-2.7,4.7,Bs.ST,-.4,'plain'),('mech','Storeroom and pump room',-4.6,1.38,-2.7,2.0,Bs.CO,.6,'plain')],[(0,1,-1.6,-.7,2.05)],dict(b=5,x0=5.30,x1=6.30,z0=.35,z1=3.65,ax=1,s=-1,n=12,well=[5.30,6.30,.35,3.25],rail=1,frame='black',tread='oak'),('mech','stor','Pantry'))
BAYS=dict(kitchen=(1,1),study=(1,1),salon=(2,1),dining=(1,2),hall=(6,1),closet=(1,2),three=(1,2),upper=(3,1))   # how many vaults cover a room, across and deep
X=6.44;ZB,ZF=-7.74,7.14;XU=3.04;RY=U+H2+.30;RT=RY+.50;PT=U+1.02
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;I=.14
    # street, sides and back
    W(2,0,-X,XU,GY,RT,ZF);W(2,0,XU,X,GY,PT,ZF);W(0,0,-X,X,GY,RT,ZB);W(1,0,ZB,ZF,GY,RT,-X);W(3,0,ZB,CB,GY,RT,X);W(3,0,CB,ZF,GY,PT,X)
    # round the court
    W(2,0,CL,CR,-.02,RT,CB);W(2,0,CR,X,U-.02,RT,CB);W(3,0,CB,CF,-.02,RT,CL);W(0,0,CL,XU,-.02,RT,CF)
    W(1,0,CB,GAL,-.02,U-.02,CR);W(1,0,GAL,CF,-.02,PT,CR);W(3,0,CF,ZF,U-.02,RT,XU)
    # the terrace's low walls from inside
    W(0,0,XU,B_,U-.02,PT,ZF_);W(1,0,CB,ZF_,U-.02,PT,B_);W(3,0,GAL,CF,U-.02,PT,XU)
    # flat roof behind its parapet: the back range, the left wing, the front range
    for o,L,d in(((-X+I,RY,ZB+I),2*(X-I),CB-ZB-2*I),((-X+I,RY,CB-I),CL-I+X-I,CF-CB+2*I),((-X+I,RY,CF+I),XU+X-2*I,ZF-CF-2*I)):s.PL.append((EXT,20,o,(1,0,0),(0,0,1),L,d,(0,1,0),COL[2],[]))
    W(2,0,-X+I,X-I,RY,RT,ZB+I);W(3,0,ZB+I,ZF-I,RY,RT,-X+I);W(1,0,ZB+I,CB-I,RY,RT,X-I);W(0,0,CL-I,X-I,RY,RT,CB-I);W(0,0,-X+I,XU-I,RY,RT,ZF-I);W(1,0,CB-I,CF+I,RY,RT,CL-I);W(2,0,CL-I,XU-I,RY,RT,CF+I);W(1,0,CF+I,ZF-I,RY,RT,XU-I)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='limest'
    def vb(w,u,y,at,o,W,h,d,mat,a=0):   # a box standing on wall w at u,y, turned by a in the plane of the wall
        p=t.pt(w,u,y,at,o)
        if w in(0,2):B(W,h,d,p,mat,rz=a)
        else:B(d,h,W,p,mat,rx=-a)
    def arch(w,a,b,hi,at,mat=ST,ring=True,dp=-.12,o=.0,th=.17,seg=9):   # fills the corners over a round head and lays wedge stones round it, cream and rose in turn
        r=(b-a)/2;c=(a+b)/2;ys=hi-r;s=1 if w>1 else -1;f=lambda u:ys+np.sqrt(max(r*r-(u-c)**2,0));al=w in(0,2);fill(g(EXT,mat),mat,al,at+s*o,at+s*dp,a,b,hi,f,9)
        if ring:
            for i in range(seg):
                q=pi*(i+.5)/seg;R_=r+th/2;L=pi*(r+th*.55)/seg-.012;vb(w,c+R_*np.cos(q),ys+R_*np.sin(q),at,.012,th,L,.05+.002*(i%2),'terra' if 0 else ('parst','pink')[0] if i%2==0 else ST,q)
        return ys
    def oculus(w,c,y,at,r=.13):   # a small round opening with a stone ring
        n=10
        for i in range(n):q=2*pi*i/n;vb(w,c+(r+.045)*np.cos(q),y+(r+.045)*np.sin(q),at,.012,.09,2*pi*(r+.05)/n+.004,.05,ST,q)
        for a in(0,pi/4,pi/2,3*pi/4):vb(w,c,y,at,.002,2*r*.94,.72*r,.012,'black',a)
    lone=lambda w,a,b,lo,hi,at:not any(ww==w and abs(p-at)<.03 and abs(lo-l2)<.03 and (abs(a2-b-.16)<.02 or abs(a-b2-.16)<.02) for ww,a2,b2,l2,h2,p in wins)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;t.sash(glass,w,a,b,lo,hi,at,1);box=b-a>1.3
        for q in(a+.02,b-.02,c):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,'oak')
        for y in(lo+.02,(lo+hi)/2-.1,hi-.02):bar(w,c,y,at,-.07,b-a,.045,.035,'oak')
        if box:continue
        arch(w,a,b,hi,at);bar(w,c,lo-.045,at,.03,b-a+.16,.09,.12,ST)
        if w==0 and at<-7 or w==2 and at>7:   # flat iron bars before the street windows
            if lo<U:
                for u in np.linspace(a+.06,b-.06,5):bar(w,u,(lo+hi)/2,at,.028,.016,hi-lo,.016,'black')
                for y in(lo+.12,lo+(hi-lo)*.5,hi-.34):bar(w,c,y,at,.034,b-a-.02,.03,.010,'black')
        if lone(w,a,b,lo,hi,at):
            if lo>U or abs(at-CL)<.03 or abs(at-CB)<.03:oculus(w,c,hi+.36,at) if hi+.36<(RT if lo>U else U-.3) else None
    done=set()
    for w,a,b,lo,hi,at in wins:   # over each pair: the slim column between, a hood and a round opening
        m=[(a2,b2) for ww,a2,b2,l2,h2,p in wins if ww==w and abs(p-at)<.03 and abs(lo-l2)<.03 and abs(a2-b-.16)<.02]
        if not m:continue
        c=(b+m[0][0])/2;r=(b-a)/2;ys=hi-r
        bar(w,c,(lo+ys)/2,at,.022,.15,ys-lo,.05,ST);t.lathe([(0,0),(.055,0),(.055,.05),(.038,.08),(.034,ys-lo-.16),(.050,ys-lo-.09),(.062,ys-lo),(0,ys-lo)],t.pt(w,c,lo,at,.055),8,'stonef');bar(w,c,ys+.03,at,.05,.20,.07,.13,ST)
        oculus(w,c,hi+.20,at);R0=.98;bar(w,c,lo-.10,at,.02,1.72,.05,.09,ST)
        for i in range(13):   # one wide relieving arch over the two
            q=pi*(i+.5)/13;vb(w,c+(R0+.075)*np.cos(q),ys-.10+(R0+.075)*np.sin(q)*.92,at,.016,.15,.235,.055+.002*(i%2),'parst' if i%2==0 else ST,q)
        for e in(-1,1):bar(w,c+e*(R0+.075),ys-.16,at,.03,.22,.09,.09,ST)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.18,'stonef')
        front=at>ZF-.1 and lo<U
        if front:continue
        arch(w,a,b,hi,at,seg=11 if b-a>1.2 else 9)
        for u in(a-.085,b+.085):bar(w,u,lo+(hi-(b-a)/2-lo)/2,at,.012,.17,hi-(b-a)/2-lo,.05,ST)
    # the street door: a deep pointed frame of cream and rose stones, a stone seat on each side, a plain panel above
    z=ZF;a,b,hi=-.62,.62,2.45;arch(2,a,b,hi,z,ring=False,dp=-.13,o=.03);ys=hi-.62
    for k,(R0,o,th) in enumerate(((.62,.05,.19),(.86,.035,.12))):
        n=13 if k==0 else 17
        for i in range(n):q=pi*(i+.5)/n;vb(2,(R0+th/2)*np.cos(q),ys+(R0+th/2)*np.sin(q),z,o/2+.01,th,pi*(R0+th*.55)/n-.012,o+.05+.002*(i%2),('parst' if i%2==0 else ST) if k==0 else ST,q)
        for e in(-1,1):bar(2,e*(R0+th/2),ys/2,z,o/2+.01,th,ys,o+.05,ST)
    for u in(-1.08,1.08):t.lathe([(0,0),(.10,0),(.10,.10),(.065,.16),(.06,1.72),(.085,1.80),(.10,1.92),(0,1.92)],(u,0,z+.09),10,'stonef')
    bar(2,0,3.02,z,.02,2.30,.09,.10,ST);bar(2,0,3.28,z,.01,1.0,.34,.04,'stonef')
    for q in(-1,1):B(.44,.40,.44,(q*1.24,.20,z+.25),ST);B(.50,.07,.50,(q*1.24,.435,z+.25),'stonef')
    for q in(-1,1):   # lanterns on iron arms
        x=q*1.62;B(.025,.025,.30,(x,2.62,z+.15),'black');B(.02,.16,.02,(x,2.54,z+.28),'black');B(.17,.03,.17,(x,2.45,z+.28),'black');B(.10,.05,.10,(x,2.49,z+.28),'black');B(.13,.26,.13,(x,2.31,z+.28),'brass');B(.17,.03,.17,(x,2.17,z+.28),'black')
        for a_ in(-1,1):
            for b_ in(-1,1):B(.016,.28,.016,(x+a_*.073,2.31,z+.28+b_*.073),'black')
    # the wooden window box over the street, screened with small turned bars, on carved stone brackets
    x0,x1,y0,y1=-2.62,-.78,U+.42,U+2.62;zb=z+.62;W_='walnut';c=(x0+x1)/2;L=x1-x0;D_=zb-z
    B(L+.10,.10,D_+.06,(c,y0-.05,z+D_/2),W_);B(L+.14,.08,D_+.10,(c,y1+.04,z+D_/2),W_);B(L+.30,.045,D_+.24,(c,y1+.10,z+D_/2+.02),W_)
    for i in range(12):B(.03,.14,.02,(x0-.10+(L+.20)*(i+.5)/12,y1+.01,zb+.13),W_)
    for x in(x0+.05,c-L/6,c+L/6,x1-.05):B(.08,y1-y0,.08,(x,(y0+y1)/2,zb-.04),W_)
    for x in(x0+.04,x1-.04):B(.08,y1-y0,.08,(x,(y0+y1)/2,z+.04),W_)
    B(L-.02,.62,.035,(c,y0+.31,zb-.04),W_)
    for x in(x0+.03,x1-.03):B(.035,.62,D_-.02,(x,y0+.31,z+D_/2),W_)
    for j in range(3):B(L/3-.22,.40,.02,(x0+L*(j+.5)/3,y0+.31,zb-.015),'oak')
    for y in(y0+.64,y0+1.62):B(L,.06,.07,(c,y,zb-.04),W_);[B(.07,.06,D_,(x,y,z+D_/2),W_) for x in(x0+.04,x1-.04)]
    def lat(al,at,u0,u1,v0,v1):   # a screen of thin bars with a bead at each crossing
        n=max(3,round((u1-u0)/.095));k=max(3,round((v1-v0)/.095));P=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u))
        for i in range(1,n):B(*((.016,v1-v0,.016)),P(u0+(u1-u0)*i/n,(v0+v1)/2),W_)
        for j in range(1,k):B(*((u1-u0,.016,.016) if al else (.016,.016,u1-u0)),P((u0+u1)/2,v0+(v1-v0)*j/k),W_)
        for i in range(1,n):
            for j in range(1,k):B(*((.036,.036,.022) if al else (.022,.036,.036)),P(u0+(u1-u0)*i/n,v0+(v1-v0)*j/k),W_)
    for j in range(3):lat(True,zb-.04,x0+.09+L*j/3 if j==0 else x0+L*j/3+.04,x0+L*(j+1)/3-(.04 if j<2 else .09),y0+.67,y0+1.59);B(L/3-.14,y1-y0-1.72,.02,(x0+L*(j+.5)/3,(y0+1.66+y1)/2,zb-.05),'oak')
    for x in(x0+.04,x1-.04):lat(False,x,z+.08,zb-.08,y0+.67,y0+1.59);B(.02,y1-y0-1.72,D_-.10,(x,(y0+1.66+y1)/2,z+D_/2),'oak')
    B(L-.1,y1-y0-.1,.02,(c,(y0+y1)/2,z+.015),'black') if 0 else None
    for x in(x0+.16,c,x1-.16):
        for i,(d,h) in enumerate(((.56,.14),(.40,.14),(.22,.16))):B(.17,h,d,(x,y0-.10-.07-.14*i,z+d/2),ST)
    # string courses, caps on the walls, stone water spouts
    for w,a,b,at,y in((2,-X,XU,ZF,U-.10),(2,XU,X,ZF,U-.10),(0,-X,X,ZB,U-.10),(1,ZB,ZF,-X,U-.10),(3,ZB,ZF,X,U-.10)):
        if w==2 and a<0:bar(w,(a+x0-.2)/2,y,at,.02,x0-.2-a,.12,.07,ST);bar(w,(b+x1+.2)/2,y,at,.02,b-x1-.2,.12,.07,ST)
        else:bar(w,(a+b)/2,y,at,.02,b-a,.12,.07,ST)
    cap=lambda al,a,b,at,y,w=.24:B(*((b-a,.07,w) if al else (w,.07,b-a)),((a+b)/2,y+.03,at) if al else (at,y+.03,(a+b)/2),ST);k=.07
    for al,a,b,at,y in((1,-X-.03,XU+.03,ZF-k,RT),(1,-X-.03,X+.03,ZB+k,RT),(0,ZB,ZF,-X+k,RT),(0,ZB,CB,X-k,RT),(1,CL-.14,X+.03,CB-k,RT),(0,CB,CF,CL-k,RT),(1,CL-.14,XU+.03,CF+k,RT),(0,CF,ZF,XU-k,RT),(1,XU,X+.03,ZF-k,PT),(0,CB,ZF,X-k,PT),(0,GAL,CF,CR+k,PT)):cap(al,a,b,at,y)
    for w,u,at,y in((2,-5.9,ZF,RY-.10),(2,2.6,ZF,RY-.10),(0,-5.6,ZB,RY-.10),(0,1.86,ZB,RY-.10),(0,5.9,ZB,RY-.10),(2,5.9,ZF,U-.32)):
        s=1 if w==2 else -1;B(.17,.05,.46,(u,y,at+s*.23),ST);[B(.04,.10,.46,(u+e*.07,y+.05,at+s*.23),ST) for e in(-1,1)]
    # clay pipes set in threes, twos and ones along the terrace walls
    m=g(EXT,'terra');bk=g(EXT,'black')
    def pipes(w,at,a,b,y0,step=.92):
        n=max(1,round((b-a)/step));r=.066;s=1 if w>1 else -1;al=w in(0,2);q=np.arange(8)*pi/4+pi/8
        for i in range(n):
            u0=a+(b-a)*(i+.5)/n
            for row in range(3):
                for j in range(3-row):
                    u=u0+(j-(2-row)/2)*2*r*1.02;y=y0+r+row*r*1.77;P=[];F=[]
                    for rr,o in((r,.004),(r,.03),(r*.76,.03),(r*.76,.004)):P+=[(u+rr*np.cos(k_),y+rr*np.sin(k_),at+s*o) if al else (at+s*o,y+rr*np.sin(k_),u+rr*np.cos(k_)) for k_ in q]
                    P=np.array(P,float);c_=np.array((u,y,at+s*.03) if al else (at+s*.03,y,u))
                    for e in range(3):
                        for k_ in range(8):F+=[[8*e+k_,8*e+(k_+1)%8,8*e+8+(k_+1)%8],[8*e+k_,8*e+8+(k_+1)%8,8*e+8+k_]]
                    F=np.array(F);V=P[F].reshape(-1,3);T=np.arange(len(V)).reshape(-1,3);N=np.cross(V[1::3]-V[0::3],V[2::3]-V[0::3]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
                    n0=np.array((0,0,s) if al else (s,0,0),float);cen=V.reshape(-1,3,3).mean(1)-c_;rad=cen-np.outer(cen@n0,n0);want=np.zeros_like(N);want[:16]=rad[:16];want[16:32]=n0;want[32:]=-rad[32:];fl=(N*want).sum(1)<0;T[fl]=T[fl][:,::-1];N[fl]*=-1
                    m.add('terra',V,T,np.zeros((len(V),2)),(1,1,1),np.repeat(N,3,0))
                    D=P[24:32]*1.;D[:,2 if al else 0]=at+s*.005;D=np.r_[D,[c_+n0*(-.025)]];F2=np.array([[8,k_,(k_+1)%8] for k_ in range(8)]);v=np.cross(D[0]-D[8],D[1]-D[8]);F2=F2 if v@n0>0 else F2[:,::-1];bk.add('black',D,F2,np.zeros((9,2)),(1,1,1),np.tile(n0,(9,1)))
    y=U+.42
    for w,at,a,b in((2,ZF,XU+.1,X-.1),(3,X,CB+.2,ZF-.2),(1,CR,GAL+.3,CF-.2),(0,ZF_,XU+.2,B_-.1),(1,B_,CB+.2,ZF_-.2),(3,XU,GAL+.2,CF-.1)):pipes(w,at,a,b,y)
    # low domes over the vaults
    def dome(x,z_,rx,rz,h=.88,y=RY):
        n=20;P=[];k=7
        for i in range(k+1):
            a=pi/2*i/k;P+=[(x+rx*np.cos(a)*np.cos(q),y+h*np.sin(a),z_+rz*np.cos(a)*np.sin(q)) for q in np.arange(n)*2*pi/n]
        P=np.array(P,float);F=[]
        for i in range(k):
            for j in range(n):F+=[[i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n],[i*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n]]
        N=np.array([((p[0]-x)/rx**2,(p[1]-y)/h**2+1e-6,(p[2]-z_)/rz**2) for p in P]);N/=np.linalg.norm(N,axis=1,keepdims=True);g(EXT,'plast').add('plast',P,np.array(F),np.zeros((len(P),2)),(1,1,1),N)
    for x,z_,rx,rz in((-4.25,-5.9,1.55,1.35),(.71,-5.9,.95,1.1),(4.11,-5.9,1.6,1.35),(-4.67,-1.1,1.25,1.25),(-4.67,1.95,1.25,1.25),(-4.77,5.3,1.25,1.25),(-1.7,5.3,1.25,1.25),(1.37,5.3,1.2,1.25)):dome(x,z_,rx,rz)
    # the gallery over the back of the court on three round arches
    S_=[(CL,-1.42),(-1.22,.26),(.46,SX0)];y1=U-.02;zo,zi=GAL,GAL-.24
    for a,b in S_:
        r=(b-a)/2;c=(a+b)/2;hi=2.98;ys=hi-r;f=lambda u,r=r,c=c,ys=ys:ys+np.sqrt(max(r*r-(u-c)**2,0));fill(g(EXT,ST),ST,True,zo,zi,a,b,y1,f,10)
        for i in range(9):q=pi*(i+.5)/9;vb(2,c+(r+.07)*np.cos(q),ys+(r+.07)*np.sin(q),zo,.008,.15,pi*(r+.08)/9-.012,.045+.002*(i%2),'parst' if i%2==0 else ST,q)
    for c in(-1.32,.36):
        ys=2.98-.72;t.lathe([(0,0),(.14,0),(.14,.10),(.105,.16),(.095,ys-.22),(.13,ys-.10),(.13,ys),(0,ys)],(c,0,(zo+zi)/2),12,'stonef');B(.30,.08,.28,(c,ys+.02,(zo+zi)/2),ST);B(.20,y1-ys-.02,.24,(c,(y1+ys)/2,(zo+zi)/2),ST)
    B(SX0-CL,.10,GAL-CB,((CL+SX0)/2,U-.075,(GAL+CB)/2),ST);B(CR-SX0,.10,GAL-CB,((CR+SX0)/2,U-.075,(GAL+CB)/2),ST);B(.16,.05,GAL-CB-.1,(CR+.07,U-.026,(GAL+CB)/2-.02),'stonef')
    B(SX0-CL,.09,.10,((CL+SX0)/2,U-.05,GAL+.03),ST)
    def rail(p,q,n=None):   # iron rail from p to q (floor points), plain round bars
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);al=abs(q[0]-p[0])>abs(q[2]-p[2]);n=n or max(1,round(L/.115));h=np.hypot(q[0]-p[0],q[2]-p[2]);an=np.arctan2(q[1]-p[1],h)
        for y,w,d in((.95,.05,.045),(.12,.03,.022)):
            c=(p+q)/2+[0,y,0];B(*((L+.02,d,w) if al else (w,d,L+.02)),c,'black',**(dict(rz=an*np.sign(q[0]-p[0])) if al else dict(rx=-an*np.sign(q[2]-p[2]))))
        for i in range(n+1):c=p+(q-p)*i/n;B(.018,.83,.018,c+[0,.535,0],'black')
        for c in(p,q):B(.045,1.0,.045,c+[0,.50,0],'black');t.lathe([(0,0),(.034,.02),(.04,.05),(.02,.08),(0,.085)],c+[0,1.0,0],8,'brass')
    rail((CL+.04,U,GAL-.05),(SX0-.02,U,GAL-.05))
    # the stone stair up the side of the court
    ri=U/(NT+1);td=(SZ1-GAL)/NT;w=SX1-SX0+.04
    for k in range(NT):
        y=ri*(k+1);zc=SZ1-td*(k+.5);B(w,y-.05,td+.002,(SX0+w/2,(y-.05)/2,zc),ST);B(w+.05,.05,td+.03,(SX0+w/2-.02,y-.025,zc+.015),'stonef')
    B(w+.05,.05,.08,(SX0+w/2-.02,U-.027,GAL-.01),'stonef')
    rail((SX0+.03,ri*3,SZ1-td*2.5),(SX0+.03,U-ri+ri,GAL+td/2-td*.0),NT*2-4)
    # the cistern in the court: a carved stone wellhead with a wooden lid, a bucket on an iron arch
    cx,cz=-1.75,.85;t.lathe([(0,0),(.52,0),(.52,.10),(.44,.13),(.40,.22),(.42,.62),(.48,.70),(.48,.80),(.30,.80),(.30,.70),(0,.70)],(cx,0,cz),20,ST);t.lathe([(0,.70),(.31,.70),(.31,.83),(0,.83)],(cx,0,cz),20,'oak');B(.62,.03,.09,(cx,.845,cz),'walnut');B(.03,.05,.16,(cx,.875,cz),'black')
    for i in range(8):q=i*pi/4;B(.10,.30,.03,(cx+.425*np.sin(q),.42,cz+.425*np.cos(q)),'stonef',ry=q)
    for e in(-1,1):B(.03,1.55,.03,(cx+e*.44,1.10,cz),'black')
    for i in range(9):q=pi*(i+.5)/9;B(.03,.165,.03,(cx+.44*np.cos(q),1.87+.44*np.sin(q),cz),'black',rz=q)
    t.lathe([(0,-.03),(.07,-.03),(.045,0),(.07,.03),(0,.03)],(cx,2.18,cz),12,'black') if 0 else B(.03,.14,.14,(cx,2.17,cz),'black');B(.012,.82,.012,(cx+.02,1.74,cz),'jute');t.lathe([(0,0),(.09,0),(.115,.20),(.10,.20),(.08,.02),(0,.02)],(cx+.02,1.12,cz),12,'brass')
    # step at the street
    B(3.0,.28,.98,(0,-.02-.14,ZF+.48),'stonef');B(2.3,.13,.34,(0,GY+.065,8.1+.17),'stonef')
    # chimney pipe of the furnace, up the inside corner of the terrace
    t.lathe([(0,0),(.09,0),(.09,2.0),(.15,2.03),(.15,2.07),(0,2.18)],(B_-.16,U,-.9),12,'black')
def vaulth(x0,x1,z0,z1,sp,cr,E=2.3):   # height of a cross vault: two round roofs through each other
    b=lambda u:(1-min(1,abs(u))**E)**(1/E);cx,cz=(x0+x1)/2,(z0+z1)/2;return lambda x,z:sp+(cr-sp)*max(b((x-cx)/((x1-x0)/2)),b((z-cz)/((z1-z0)/2)))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];nx,nz=BAYS.get(q[0],(1,1));m=g((r,4),'plast')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);k_=g((r,w),'limest');x=lo;ry=0 if al else pi/2
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(k_,'limest',p-x,.12,.018,((x+p)/2,y+.06,b+s*.009) if al else (b+s*.009,y+.06,(x+p)/2),ry=ry)
                x=k
        cr=h-.02;sp=min(2.0,h-1.2)
        for i in range(nx):
            for j in range(nz):
                a,b=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx;c,d=z0+(z1-z0)*j/nz,z0+(z1-z0)*(j+1)/nz;f=vaulth(a,b,c,d,sp,cr);n=14;t=np.sin(np.linspace(-pi/2,pi/2,n+1))*.5+.5;xs,zs=a+(b-a)*t,c+(d-c)*t;V=[];F=[]
                # each half web of the vault by itself, so the ribs where they meet stay sharp
                for u in range(n):
                    for v in range(n):
                        P=np.array([(xs[p],y+f(xs[p],zs[o]),zs[o]) for p,o in((u,v),(u+1,v),(u+1,v+1),(u,v+1))]);k=len(V);V+=list(P)
                        F+=[[k,k+1,k+2],[k,k+2,k+3]] if (u<n/2)==(v<n/2) else [[k,k+1,k+3],[k+1,k+2,k+3]]
                V=np.array(V);F=np.array(F);T=V[F].reshape(-1,3);N=np.cross(T[1::3]-T[0::3],T[2::3]-T[0::3]);fl=N[:,1]>0;I=np.arange(len(T)).reshape(-1,3);I[fl]=I[fl][:,::-1];N[fl]*=-1;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
                N=smooth(T,np.repeat(N,3,0));m.add('plast',T,I,np.zeros((len(T),2)),(1,1,1),N)
        rb=lambda w,r=r:g((r,w),'limest')   # the feet of a band belong to the wall they stand on, and go when it does
        for i in range(1,nx):rib(rb,True,x0+(x1-x0)*i/nx,z0,z1,y,sp,cr)
        for j in range(1,nz):rib(rb,False,z0+(z1-z0)*j/nz,x0,x1,y,sp,cr)
    for a_,b_,p,q_,hh in PLAN['doors']:   # round heads in the openings that have no door
        if (a_,b_) not in((1,3),(3,6),(8,13)) or 1:continue
def smooth(T,N,lim=.80):   # one normal for the corners that share a spot, unless the faces turn sharply
    from collections import defaultdict
    D=defaultdict(list);[D[tuple(np.round(p,3))].append(i) for i,p in enumerate(T)];O=N.copy()
    for I in D.values():
        for i in I:v=sum(N[j] for j in I if N[j]@N[i]>lim);O[i]=v/np.linalg.norm(v)
    return O
def rib(m,al,at,a,b,y,sp,cr,E=2.3):   # a flat stone band under the vault between two bays
    c=(a+b)/2;r=(b-a)/2;n=16;t=np.sin(np.linspace(-pi/2,pi/2,n+1));f=lambda u:y+sp+(cr-sp)*(1-abs(u)**E)**(1/E)
    p=[(c+r*u,f(u)-.03) for u in t]
    M_=m;W_=(0,2) if al else (1,3)
    for (u,v),(u2,v2) in zip(p,p[1:]):
        k=((u+u2)/2-c)/r;m=M_(W_[int(k>0)] if abs(k)>.55 else 4)
        L=np.hypot(u2-u,v2-v);an=np.arctan2(v2-v,u2-u);o=((u+u2)/2,(v+v2)/2)
        if al:vic.bx(m,'limest',.26,.05,L+.02,(at,o[1],o[0]),rx=-an)
        else:vic.bx(m,'limest',L+.02,.05,.26,(o[0],o[1],at),rz=an)
    for u in(a,b):   # a small stone the band rests on
        e=.05 if u==a else -.05;vic.bx(M_(W_[int(u!=a)]),'limest',*((.32,.14,.10) if al else (.10,.14,.32)),((at,y+sp-.05,u+e) if al else (u+e,y+sp-.05,at)))
REG=dict(n='Jerusalem courtyard house',model='Small model of a Jerusalem stone house',style='Jerusalem courtyard',look=10,after='riad',heat='rad()',tp="[('bt_wood',None)]",ent=['entry',0,6.1,0],
 note='Old stone houses in Jerusalem gather their rooms round a small open court. Long roof beams were hard to come by, so masons covered each room with a vault of stone, and the tops of the vaults show on the flat roof as low domes. Rain from the roof ran down to a cistern under the court, and a bucket brought it up again.',
 hs=dict(sky='sky2',yr=1870,sz='Large',d='A family house in the manner of the Old City of Jerusalem: thick walls of golden limestone, a vault over every room, a quiet court with a cistern, an outside stair up to a gallery, a screened window box over the street and a roof terrace.'),
 lot="""n='Jerusalem courtyard house',D=18.8,gy=.30,dx=9.4,px=0,front=(0,8.75),drive=(-1.5,1.4),ground='desert',yard='jer',lab=10.6,letter='mblue',
  body=[(-6.44,6.44,-7.74,7.14)],flat=[(-1.5,1.5,7.1,8.13)],step=[(-1.15,1.15,8.1,8.45,-.02,-.30)],low=[],
  path=[(0,8.4),(0,7.6)],back=[],wstep=[(-1.55,1.55,7.1,8.55)],edge=[(-6.46,6.46,-7.76,7.16),(-1.55,1.55,7.1,8.2)],
  lamps=[(-1.62,7.45,2.3,.6),(1.62,7.45,2.3,.6)],park=[],court=(-6.2,6.4,-13.4,-8.7)""",
 yard="('binga',7.0,-5.4,P/2),('binre',7.0,-4.6,P/2),('binco',7.0,-3.8,P/2),('gmetr',6.7,-1.0,P/2),('acout',7.05,-7.1,P/2)")
