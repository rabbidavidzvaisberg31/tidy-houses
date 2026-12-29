"""A Greek Revival house of 1838: a white wooden temple with six fluted columns, a wide pediment, green shutters, and a low kitchen wing behind. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.52,.36,.20);TIL=(.62,.62,.60);STO=(.52,.50,.46);G=0;EXT=18;BLOCKS=True;WOOD='white';U=3.65;H1,H2,HK=3.3,2.9,2.6;GY=-.62
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-6.5,6.5,-5.06,5.06;L_,R_=-1.62,1.62;KZ0,KZ1=-10.4,-5.22
FW=[(-5.6,-4.6),(-3.5,-2.5)];EW=[(2.5,3.5),(4.6,5.6)];SW=[(.75,1.65),(3.6,4.5)];BW_=[(-4.5,-3.6),(-1.4,-.5)]
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='greek',rail='walnut',ground=1,gy=GY,lot=[0,-.5,9.2,11],path=[0,0,9.8],foot=[0,-1,7.2,8.6],rooms=[
 R('hall','Center hall',-1.5,1.5,C,D,PIN,0),R('parlor','Front parlor',A,L_,.14,D,PIN,.6),R('music','Back parlor and music room',A,L_,C,.02,PIN,.6),R('dining','Dining room',R_,B_,.14,D,PIN,-.6),R('library','Library',R_,B_,C,.02,PIN,-.6),
 R('kitchen','Kitchen',-4.9,.9,KZ0,KZ1,PIN,.5,G,HK),R('mech','Furnace room',1.02,4.9,KZ0,-8.1,STO,-.4,G,HK),R('bath','Guest bathroom',1.02,3.0,-7.98,KZ1,TIL,-.3,G,HK),R('laundry','Laundry and pantry',3.12,4.9,-7.98,KZ1,TIL,-.3,G,HK),
 R('landing','Upstairs hall',-1.5,1.5,C,D,PIN,pi,U,H2),R('main','Main bedroom',A,L_,.14,D,PIN,.6,U,H2),R('dress','Dressing room',A,L_,-2.2,.02,PIN,.5,U,H2),R('mbath','Main bathroom',A,L_,C,-2.32,TIL,.5,U,H2),
 R('two','Second bedroom',R_,B_,.5,D,PIN,-.6,U,H2),R('closet2','Second bedroom closet',R_,4.18,-.5,.38,PIN,-.3,U,H2),R('bathu','Shared bathroom',4.3,B_,-1.6,.38,TIL,-.4,U,H2),R('three','Third bedroom',R_,B_,C,-1.72,PIN,-.6,U,H2),R('closet3','Third bedroom closet',R_,4.18,-1.6,-.62,PIN,-.3,U,H2),
 R('porch','Columned porch',A,B_,5.2,8.3,STO,.1,G,6.2),R('stoop','Back stoop',-4.0,-1.4,-12.3,-10.54,STO,pi,G,2.6)],
 win=[(1,2,a,b,.5,2.75,1) for a,b in FW]+[(3,2,a,b,.5,2.75,1) for a,b in EW]+[(1,1,a,b,.5,2.75,1) for a,b in SW]+[(3,3,a,b,.5,2.75,1) for a,b in SW]+[(2,1,a,b,.5,2.75,1) for a,b in BW_]+[(4,3,a,b,.5,2.75,1) for a,b in BW_]
  +[(0,2,-1.12,-.76,.75,2.3,1),(0,2,.76,1.12,.75,2.3,1),(0,2,-1.12,1.12,2.44,2.84,5),(5,1,-8.5,-6.6,1.05,2.3,1),(5,0,-.9,.5,1.05,2.3,1),(6,3,-9.7,-8.8,1.2,2.2,1),(8,3,-7.0,-6.1,1.05,2.2,1)]
  +[(10,2,a,b,.6,2.5,1) for a,b in FW]+[(13,2,a,b,.6,2.5,1) for a,b in EW]+[(9,2,-.6,.6,.6,2.5,1),(9,0,-.5,.5,.75,2.5,1)]+[(10,1,a,b,.6,2.5,1) for a,b in SW]+[(13,3,a,b,.6,2.5,1) for a,b in SW]+[(11,1,-1.4,-.5,.6,2.5,1),(12,1,-4.5,-3.6,.6,2.5,1),(15,3,-1.4,-.5,.6,2.5,1),(16,3,-4.5,-3.6,.6,2.5,1)]
  +[(12,0,-5.6,-4.6,.75,2.5,1),(12,0,-3.5,-2.5,.75,2.5,1),(16,0,2.5,3.5,.75,2.5,1),(16,0,4.6,5.6,.75,2.5,1)],
 doors=[(0,1,2.4,3.4,2.35),(0,2,-4.0,-3.0,2.35),(1,2,-5.2,-2.9,2.7),(0,3,2.9,3.9,2.35),(0,4,-4.5,-3.5,2.35),(0,5,-1.2,-.3,2.15),(5,6,-9.7,-8.8,2.1),(5,7,-6.7,-5.85,2.1),(6,8,3.6,4.45,2.1),
  (9,10,2.6,3.5,2.2),(9,11,-1.4,-.5,2.2),(9,12,-4.4,-3.5,2.2),(10,11,-4.5,-3.6,2.2),(9,13,2.9,3.8,2.2),(13,14,2.3,3.15,2.15),(13,15,4.95,5.8,2.15),(9,16,-4.5,-3.6,2.2),(16,17,2.3,3.15,2.15),(15,16,4.95,5.8,2.15),(0,18,-.52,.52,2.3),(5,19,-3.2,-2.25,2.1)],
 out={18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=9,x0=.42,x1=1.5,z0=-2.6,z1=2.2,ax=1,s=-1,n=20,well=[.42,1.5,-2.6,1.8],flip=1,cap=3.26)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-1.5,6.5,-4.6,3.0,Bs.ST,-.5,'raw'),('mech','Boiler room',-6.5,-1.62,-4.6,.02,Bs.CO,.6,'raw')],[(0,1,-3.6,-2.7,2.05)],Bs.below(0,.42,1.5,-2.6),('mech','stor','Larder'))
XA=6.64;ZB,ZF=-5.2,5.2;EV=7.30;SL=.40;ZP=8.3;ZC=7.90;XE=5.04;ZK=-10.54;YK1,YK0=4.02,2.86   # outer faces; eaves; the edge of the porch; the row of columns; the kitchen wing and the ends of its sloping roof
CX=[-6.22,-3.73,-1.24,1.24,3.73,6.22]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(0,0,-XE,XE,YK1-.12,EV,ZB)
    for w,a,b,at in((0,-XA,-XE,ZB),(0,XE,XA,ZB),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(2,-XA,XA,ZF)):W(w,3,a,b,GY,-.06,at);W(w,0,a,b,-.06,EV,at)
    s.gable_z(-XA,XA,ZB,ZP-.10,EV,SL,.42,.38,walls=(0,2),mat=0)
    # the kitchen wing under one long slope
    k=(YK1-YK0)/(ZB-ZK);W(0,3,-XE,XE,GY,-.06,ZK);W(0,0,-XE,XE,-.06,YK0,ZK)
    for w,at in((1,-XE),(3,XE)):W(w,3,ZK,ZB,GY,-.06,at);W(w,0,ZK,ZB,-.06,YK0,at);W(w,0,ZK,ZB,YK0,YK1,at,[(0,YK1-YK0),(ZB-ZK,YK1-YK0),(ZB-ZK,0)])
    ov=.32;s.slope((-XE-.25,YK1+.05,ZB),(1,0,0),2*XE+.5,(0,-k*(ZB-ZK+ov),-(ZB-ZK+ov)),np.hypot(1,k)*(ZB-ZK+ov),(0,1,-k))
    for w,a,b,at in((2,-XA,XA,ZP),(1,ZF,ZP,-XA),(3,ZF,ZP,XA),(0,-4.0,-1.4,-12.3),(1,-12.3,ZK,-4.0),(3,-12.3,ZK,-1.4)):W(w,3,a,b,GY,-.02,at)
def column(m,mat,x,z,y0,y1,r0=.40,r1=.315,n=20):   # fluted, swelling a little, with no foot, a round cushion and a square block on top
    h=y1-y0;yc=y1-.34;a=np.linspace(0,2*pi,n*4+1);f=1-.070*np.sin((a*n/2)%pi)**.8;Y=np.r_[np.linspace(y0,yc-.10,7),yc-.02,yc];T=(Y-y0)/h;R=(r0+(r1-r0)*(T*.75+T**2.2*.25));R[-1]+=.012
    P=np.stack([x+np.outer(R,f*np.cos(a)),np.repeat(Y[:,None],len(a),1),z+np.outer(R,f*np.sin(a))],-1);da=np.gradient(f,a);N=np.stack([f*np.cos(a)+da*np.sin(a),0*a+.02,f*np.sin(a)-da*np.cos(a)],-1);N/=np.linalg.norm(N,axis=1,keepdims=True);N=np.broadcast_to(N,P.shape).reshape(-1,3)
    k,q=P.shape[:2];i=np.arange(k*q).reshape(k,q);p,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();V=P.reshape(-1,3);F=np.r_[np.c_[p,b,c],np.c_[p,c,d]];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((e*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,V,F,np.zeros((len(V),2)),N=N)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;S_=g(EXT,'trenc')
    def shutter(w,c,y,at,W,H):   # a louvred leaf, folded back against the wall
        o=.045;f=lambda u,v,a,b,d,oo:vic.bx(S_,'trenc',a,b,d,t.pt(w,c+u,y+v,at,oo),ry=0 if w in(0,2) else pi/2)
        for q in(-1,1):f(q*(W/2-.03),0,.06,H,.04,o)
        for v,h in((-H/2+.06,.12),(H/2-.045,.09),(-.02*H,.09)):f(0,v,W-.12,h,.038,o)
        f(0,0,W-.12,H-.1,.010,.022)
        for lo,hi in((-H/2+.12,-.02*H-.045),(-.02*H+.045,H/2-.09)):
            n=int((hi-lo)/.095)
            for i in range(n):f(0,lo+(hi-lo)*(i+.5)/n,W-.12,.052,.014,.040)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;door=w==2 and abs(at-ZF)<.2 and lo<2.6 and abs(c)<1.2;m=(lo+hi)/2
        if door:   # the lights beside and above the door: thin bars
            glass.append((w,a,b,lo,hi,at-.09))
            for q in(a+.015,b-.015):bar(w,q,m,at,-.06,.03,H,.04)
            for q in(lo+.015,hi-.015):bar(w,c,q,at,-.06,W,.03,.04)
            if W>1:[bar(w,a+W*i/6,m,at,-.06,.022,H,.03) for i in range(1,6)]
            else:[bar(w,c,lo+H*i/4,at,-.06,W,.022,.03) for i in(1,2,3)]
            continue
        t.sash(glass,w,a,b,lo,hi,at);bar(w,c,m,at,-.066,W,.045,.05);nx=3 if W<1.3 else 4
        for i in range(1,nx):bar(w,a+W*i/nx,m,at,-.070,.020,H,.028)
        for v in(.25,.75):bar(w,c,lo+H*v,at,-.070,W,.020,.028)
        bar(w,c,lo-.05,at,.05,W+.26,.08,.16)
        for q in(a-.065,b+.065):bar(w,q,m,at,.018,.13,H,.05)
        bar(w,c,hi+.085,at,.022,W+.32,.17,.06);bar(w,c,hi+.185,at,.05,W+.40,.035,.12)
        if at<ZK+.3 or (w in(1,3) and abs(abs(at)-XE)<.2):continue
        ws=.40 if w in(0,2) else min(.50,W/2+.02)
        for q in(a-.13-ws/2,b+.13+ws/2):shutter(w,q,m,at,ws,H+.02)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        if w==2:
            for q in(a-.10,b+.10):bar(w,q,1.17,at,.02,.17,2.36,.08)
            bar(w,c,2.37,at,.03,2.34,.10,.09)
            for q in(-1.30,1.30):bar(w,q,1.46,at,.07,.30,2.92,.16);bar(w,q,.12,at,.09,.36,.24,.20);bar(w,q,2.90,at,.09,.36,.10,.20)
            bar(w,0,3.05,at,.08,2.94,.24,.18);bar(w,0,3.21,at,.13,3.16,.09,.28)
        else:
            for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.02,.14,hi-lo,.05)
            bar(w,c,hi+.09,at,.022,b-a+.34,.18,.06)
            # a small hood on brackets
            bar(w,c,hi+.30,at,.42,b-a+.70,.06,.86);[bar(w,q,hi+.13,at,.20,.07,.28,.36) for q in(a-.16,b+.16)]
    # flat posts at the corners, and the broad plain band under the eaves that a temple has
    for x,z in((-XA,ZB),(XA,ZB),(-XA,ZF),(XA,ZF)):
        sx,sz=np.sign(x),np.sign(z)
        for y,h,e in((3.15,6.30,0),(.15,.30,.03),(6.24,.12,.03)):B(.52+e,h,.05+e,(x-sx*.235,y,z+sz*.022));B(.05+e,h,.52+e,(x+sx*.022,y,z-sz*.235))
    EB=[(6.50,.42,.0),(6.75,.07,.05),(6.98,.40,.0),(7.21,.08,.07),(7.29,.09,.17)]   # beam, fillet, frieze, two steps of the cornice
    for y,h,e in EB:
        for q in(-1,1):B(.08+e,h,ZP-.10-ZB,(q*(XA+.03+e/2),y,(ZB+ZP-.10)/2))
        bar(0,0,y,ZB,.03+e/2,2*XA+.12+2*e,h,.08+e);bar(2,0,y,ZP-.10,.0+e/2,2*XA+.12+2*e,h,.10+e)
    zi=ZP-.92;B(2*XA-1.1,1.0,.06,(0,6.79,zi));[B(.06,1.0,zi-ZF,(q*(XA-.68),6.79,(zi+ZF)/2)) for q in(-1,1)]   # the inner faces of the beams
    for z0,z1,x0,x1 in((zi,ZP-.12,-XA,XA),(ZF,zi,-XA,-XA+.68),(ZF,zi,XA-.68,XA)):B(x1-x0,.05,z1-z0,((x0+x1)/2,6.30,(z0+z1)/2))
    B(2*XA-1.2,.05,zi-ZF,(0,6.62,(zi+ZF)/2))
    for z in(ZF+.05,):B(2*XA-1.3,.16,.07,(0,6.52,z))
    for x in CX:column(t.m,'ext',x,ZC,-.0,6.30);B(.92,.12,.92,(x,6.22,ZC));t.lathe([(0,5.95),(.33,5.95),(.40,6.06),(.445,6.12),(.445,6.16),(0,6.16)],(x,0,ZC),24)
    # the pediment: sloping cornices in front and behind, a fan light in the middle
    hw=XA+.42;ry=EV+XA*SL;for_=((ZP-.10,1),(ZB,-1))
    for z,s in for_:
        t.rake(0,hw,ry+.10,SL,z+s*.20,.20,.34);t.rake(0,hw-.12,ry-.10,SL,z+s*.08,.16,.14)
    zf=ZP-.10;y0=EV+.72;P=[(.62*np.cos(v),.62*np.sin(v)) for v in np.linspace(0,pi,17)]
    V=np.array([(0,y0,zf+.016)]+[(x,y0+y,zf+.016) for x,y in P]);g(EXT,'black').add('black',V,np.array([[0,i,i+1] for i in range(1,17)]),np.zeros((18,2)),N=np.tile((0,0,1.),(18,1)))
    for (x,y),(x2,y2) in zip(P[:-1],P[1:]):B(np.hypot(x2-x,y2-y)+.03,.10,.07,((x+x2)/2*1.06,y0+(y+y2)/2*1.06,zf+.03),rz=np.arctan2(y2-y,x2-x))
    B(1.50,.09,.10,(0,y0-.03,zf+.04))
    for v in np.linspace(0,pi,7)[1:-1]:B(.42,.024,.03,(.41*np.cos(v),y0+.41*np.sin(v),zf+.03),rz=v)
    for v0,v1 in zip(np.linspace(0,pi,9)[:-1],np.linspace(0,pi,9)[1:]):a=(v0+v1)/2;B(.085,.03,.03,(.20*np.cos(a),y0+.20*np.sin(a),zf+.03),rz=a+pi/2)
    # four chimneys
    for q in(-1,1):
        for z in(2.63,-2.5):
            x=q*5.75;yr=EV+(XA-5.75)*SL;B(.62,2.5,1.05,(x,yr+.80,z),'brickt');B(.72,.12,1.15,(x,yr+1.82,z),'brickt');B(.68,.10,1.11,(x,yr+2.04,z),'brickt')
            for e in(-.26,.26):t.lathe([(0,yr+2.05),(.13,yr+2.05),(.11,yr+2.38),(.0,yr+2.38)],(x,0,z+e),12,'brickt')
    B(.62,1.5,.62,(2.9,YK0+.9,-9.4),'brickt');B(.72,.12,.72,(2.9,YK0+1.58,-9.4),'brickt')   # the furnace's own
    # steps, blocks beside them, lamps
    t.steps(-1.55,1.55,ZP,1,3)
    for q in(-1,1):B(.50,-GY+.02,1.15,(q*1.84,GY/2,ZP+.575));B(.58,.09,1.23,(q*1.84,.0,ZP+.575))
    t.lathe([(0,0),(.012,0),(.012,.62),(0,.62)],(0,5.98,6.6),8,'black')
    for y,e in((5.56,.34),(5.98,.30)):B(e,.035,e,(0,y,6.6),'black')
    for a in(-1,1):
        for b in(-1,1):B(.02,.42,.02,(a*.13,5.77,6.6+b*.13),'black')
    t.lathe([(0,0),(.035,0),(.035,.16),(0,.20)],(0,5.58,6.6),10,'white')
    n=3;t.steps(-3.5,-1.9,-12.3,-1,n)
    for x in(-3.9,-1.5):
        for z in(-12.2,-10.68):B(.09,.95,.09,(x,.475,z))
        B(.05,.05,1.5,(x,.92,-11.44));B(.04,.05,1.5,(x,.14,-11.44));[B(.03,.76,.03,(x,.53,z)) for z in np.arange(-12.05,-10.75,.125)]
COVE=[(0,-.22),(.014,-.22),(.014,-.185),(.030,-.170),(.030,-.120),(.075,-.075),(.075,-.045),(.115,-.045),(.115,0)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];plain=q[0] in('mech','laundry','closet2','closet3','dress');fine=not plain and q[0] not in('kitchen','bath','bathu','mbath')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if fine:vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            hs=sorted((a-.12,b_+.12,lo_) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<1.)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    H_=.22 if fine else .14;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011)
                    if fine:put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                    if q[0] in('hall','dining','landing'):   # a rail at the height of a chair back, a plain painted board below it
                        u=x
                        for a,c,l_ in [v for v in hs if v[1]>x and v[0]<p]+[(p,p,0)]:
                            if a-u>.05:put(r,w,a-u,.06,.030,(u+a)/2,.90,.015);put(r,w,a-u,.63,.008,(u+a)/2,.555,.004)
                            u=max(u,c)
                            if c>a and l_>.35:put(r,w,min(c,p)-max(a,x),l_-.27,.008,(min(c,p)+max(a,x))/2,.24+(l_-.27)/2,.004)
                x=k
        if q[0] in('hall','parlor','music','dining','library','main','landing'):   # a plaster rose where the lamp hangs
            m=g((r,4),'white');cx,cz=(x0+x1)/2,(z0+z1)/2
            if q[0] in('hall','landing'):cx,cz=-.0,3.6
            Q=[(.0,-.05),(.05,-.05),(.10,-.030),(.16,-.045),(.24,-.045),(.28,-.022),(.36,-.030),(.42,-.030),(.45,0),(0,0)];P,F,U_=K.lathe(Q[:-1],40);m.add('white',P+np.array((cx,y+h,cz)),F,U_)
            for i in range(16):
                a=i*pi/8;vic.bx(m,'white',.13,.016,.055,(cx+.21*np.cos(a),y+h-.046,cz+.21*np.sin(a)),ry=-a,r=.007,seg=.05)
