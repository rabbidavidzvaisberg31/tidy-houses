"""A summer house in the country as built around Moscow, Kyiv and Saint Petersburg about 1905: boards in honey yellow over logs, sawn lace along every edge, a glazed veranda with a balcony on top, a tiled stove in the middle and a small bathhouse at the end of a boardwalk. Our own design."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
from chalet import plank,BAL
OAK=(.55,.40,.24);PIN=(.66,.50,.32);TIL=(.72,.72,.68);G=0;H1=2.80;U=3.08;HU=2.60;KN=1.50;GY=-.55;EXT=16
A,B_=-5.6,5.6;ZB,ZF=-4.2,3.0;ZC=-.6;D=3.6;SL=1.05;W_=.14
XW,Z0_,Z1_=B_+W_,ZB-W_,ZF+W_;VX,VZ=2.9,5.9;VXW,VZW=VX+W_,VZ+W_   # the veranda
YM=U+KN+.34+(D+W_)*SL;YC=YM-.20;CX=3.14;OV=.55;XE=XW+.55;CE=3.59;ZFR=6.50;ZBK=-4.86;Q0=(YM-YC)/SL   # ridges, the half width of the gable that crosses, eaves, its front and back ends
BZ0,BZ1,BX0_,BX1_=-13.0,-9.14,-2.4,2.9;HB=2.25;BH=(BZ1-BZ0)/2   # the bathhouse
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
VT=[(0.,-SL,U+KN+D*SL+SL*ZC),(0.,SL,U+KN+D*SL-SL*ZC),(0.,0.,U+HU)]
VB=[(1.05,0.,U+2.10+1.05*3.0),(0.,0.,U+HU)]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='lakeside',style='dacha',midrail=False,rail='white',ground=1,gy=GY,lot=[0,-3,9.5,12],path=[0,0,10],foot=[0,-3,6.6,10.2],clip=99.,rooms=[
 R('living','Big room by the tiled stove',A,-1.42,-1.3,ZF,OAK,.5),R('hall','Stair hall',-1.3,1.3,ZB,ZF,OAK,.05),R('kitchen','Summer kitchen',1.42,B_,-1.0,ZF,PIN,-.5),
 R('lib','Study',A,-1.42,ZB,-1.42,OAK,2.6),R('wc','Guest bathroom',1.42,3.0,ZB,-1.12,TIL,2.8),R('pantry','Pantry',3.12,B_,ZB,-1.12,PIN,-2.6),
 R('ver','Glazed veranda',-VX,VX,3.16,VZ,PIN,.0,G,2.74),
 R('landu','Upstairs hall',-1.3,1.3,ZB,ZF,PIN,.05,U,HU),R('main','Lilac bedroom',A,-1.42,-1.3,ZF,PIN,.5,U,HU),R('dress','Dressing room',A,-3.12,ZB,-1.42,PIN,2.4,U,HU),R('ubath','Bathroom',-3.0,-1.42,ZB,-1.42,TIL,2.9,U,HU),
 R('two','Cherry bedroom',1.42,B_,-1.0,ZF,PIN,-.5,U,HU),R('three','Attic bedroom',1.42,B_,ZB,-1.12,PIN,-2.6,U,HU),
 R('pre','Bathhouse changing room',BX0_,.2,BZ0,BZ1,PIN,.3,G,HB),R('wash','Bathhouse washing room',.32,BX1_,BZ0,-11.7,PIN,1.2,G,HB),R('steam','Steam room',.32,BX1_,-11.58,BZ1,PIN,-1.2,G,HB),
 R('porch','Front steps',-1.0,1.0,VZW+.02,7.15,PIN,.05,G,2.3),R('bporch','Back porch',-1.6,1.2,-5.95,Z0_-.02,PIN,pi,G,2.3),R('walk','Boardwalk',-1.25,.05,-9.0,-6.05,PIN,pi,G,2.3),R('balc','Balcony',-VX,VX,Z1_+.02,VZ,PIN,.0,U,2.0)],
 win=[(0,2,-5.05,-3.55,.75,2.35,2),(0,1,.30,1.80,.75,2.35,2),(3,1,-3.35,-2.25,.75,2.35,2),(3,0,-4.15,-3.05,.75,2.35,2),(4,0,1.90,2.50,1.35,2.20,1),(5,3,-3.0,-2.4,1.25,2.15,1),
  (2,2,3.55,5.05,1.02,2.35,2),(2,3,.10,1.60,1.02,2.35,2),(1,0,.25,.95,.80,2.25,1),
  (6,2,-2.72,-.92,.78,2.38,3),(6,2,.92,2.72,.78,2.38,3),(6,1,3.40,5.68,.78,2.38,3),(6,3,3.40,5.68,.78,2.38,3),
  (7,2,-1.22,-.78,.55,2.05,1),(7,2,.78,1.22,.55,2.05,1),(7,0,-.60,.60,.80,2.05,2),(8,1,-.75,.75,.60,2.05,2),(9,1,-2.65,-1.95,.80,1.95,1),(10,0,-2.55,-1.90,1.00,1.85,1),(11,3,.10,1.60,.60,2.05,2),(12,3,-2.85,-1.75,.75,1.95,2),
  (13,1,-11.60,-10.60,.95,1.80,2),(14,3,-12.65,-12.05,1.20,1.75,1),(15,3,-11.20,-10.65,1.20,1.65,1)],
 doors=[(0,1,1.20,2.10,2.15),(1,3,-3.70,-2.85,2.10),(1,2,1.80,2.65,2.10),(1,4,-3.75,-2.98,2.10),(2,5,3.75,4.60,2.10),(1,6,-.70,.70,2.30),(6,16,-.60,.60,2.15),(1,17,-1.12,-.22,2.10),
  (7,8,-.10,.75,2.05),(8,9,-4.95,-4.15,2.05),(7,10,-3.25,-2.50,2.03),(7,11,1.35,2.15,2.05),(7,12,-3.50,-2.70,2.03),(7,19,-.55,.55,2.05),(18,13,-1.05,-.20,1.95),(13,14,-12.75,-12.0,1.90),(14,15,1.90,2.62,1.90)],
 way=[(17,18,-1.15,-.05,2.2)],
 out={16:(5,),17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=7,x0=.36,x1=1.30,z0=-2.50,z1=1.40,ax=1,s=-1,n=15,well=[.36,1.30,-2.50,1.00],main=1,flip=1,cap=2.72)],
 vault={**{i:dict(p=VT,open=[]) for i in(8,9,11,12)},10:dict(p=VB,open=[])})
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar stair hall',-1.30,1.30,-4.0,2.8,Bs.CO,.05,'plain'),('pod','Preserves cellar',-5.4,-1.42,-4.0,2.8,Bs.ST,.5,'vault'),('mech','Pump room and preserves cellar',1.42,5.4,-4.0,-.90,Bs.CO,-2.6,'raw'),('laun','Laundry',1.42,5.4,-.78,2.8,TIL,-.5,'plain')],
 [(0,1,1.30,2.20,2.05),(0,3,1.70,2.55,2.05),(2,3,3.2,4.05,2.05)],Bs.below(1,.36,1.30,-2.50,main=1,flip=1))
rm=lambda z:YM-SL*np.abs(np.asarray(z,float)-ZC)      # the main roof
rc=lambda x:YC-SL*np.abs(np.asarray(x,float))         # the one that crosses it
RB=lambda z:HB+.34+.62*(BH+W_-np.abs(np.asarray(z,float)-(BZ0+BZ1)/2))   # the bathhouse's
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;E=3.0;ev=float(rm(Z1_))-.14
    def ring(x0,x1,z0,z1,y0,y1,m,skip=()):
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w not in skip:W(w,m,a,b,y0,y1,at)
    ring(-XW,XW,Z0_,Z1_,GY,-.02,3);ring(-XW,XW,Z0_,Z1_,-.02,E,0)
    ring(-VXW,VXW,Z1_,VZW,GY,-.02,3,(0,));ring(-VXW,VXW,Z1_,VZW,-.02,U-.05,0,(0,))
    def gab(w,at,a,b,c,r,f,m=5.4):   # a wall under a gable: windows are only cut from square pieces, so a square one in the middle, a slanting one either side, the point on top
        T=f(c-r);W(w,1,c-r,c+r,E,m,at);W(w,1,a,c-r+.004,E,T,at,[(0,T-E),(0,T-f(a)),(c-r+.004-a,0),(c-r+.004-a,T-E)]);W(w,1,c+r-.004,b,E,T,at,[(0,T-E),(0,0),(b-c-r+.004,T-f(b)),(b-c-r+.004,T-E)])
        T=f(c);W(w,1,c-r,c+r,m-.004,T,at,[(0,T-m+.004),(0,T-f(c-r)),(r,0),(2*r,T-f(c+r)),(2*r,T-m+.004)])
    for w,x in((1,-XW),(3,XW)):gab(w,x,Z0_,Z1_,ZC,2.8,lambda z:float(rm(z))-.14)
    for w,z in((0,Z0_),(2,Z1_)):gab(w,z,-CX,CX,0.,2.7,lambda x:float(rc(x))-.14);W(w,1,-XW,-CX,E,ev,z);W(w,1,CX,XW,E,ev,z)
    def roof(P,n):   # a flat piece of roof, any convex outline
        P=[np.array(p,float) for p in P];n=np.array(n,float);n/=np.linalg.norm(n);u=np.array([1.,0,0]) if abs(n[0])<.1 else np.array([0,0,1.]);d=np.cross(u,n);d=d if d[1]<0 else -d
        if np.dot(np.cross(u,d),n)>0:u=-u
        c=np.array([[p@u,p@d] for p in P]);o0,o1=c.min(0);w,h=np.ptp(c,axis=0);o=u*o0+d*o1+n*(P[0]@n)
        s.PL.append((EXT,22,tuple(o),tuple(u),tuple(d),w,h,tuple(n),ROOF,[],[(a-o0,b-o1) for a,b in c]))
    m=lambda x,z:(x,float(rm(z)),z);c=lambda x,z:(x,float(rc(x)),z)
    for e,ze in((1,Z1_+OV),(-1,Z0_-OV)):
        n=(0,1,e*SL)
        for q in(-1,1):
            roof([m(q*XE,ze),m(q*3.2,ze),m(q*3.2,ZC),m(q*XE,ZC)],n)
            z1=ZC+e*(3.2+Q0);z2=ZC+e*Q0;roof([m(q*3.2,z1),m(0,z2),m(0,ZC),m(q*3.2,ZC)],n)
            zz=ZFR if e>0 else ZBK;roof([c(0,zz),c(q*CE,zz),c(q*CE,ZC+e*(CE+Q0)),c(0,ZC+e*Q0)],(q*SL,1,0))
    # the bathhouse
    x0,x1,z0,z1=BX0_-W_,BX1_+W_,BZ0-W_,BZ1+W_;zc=(BZ0+BZ1)/2;ring(x0,x1,z0,z1,GY,-.02,3);ring(x0,x1,z0,z1,-.02,HB+.20,1)
    for w,x in((1,x0),(3,x1)):t=float(RB(zc))-.10;W(w,1,z0,z1,HB+.20,t,x,[(0,t-HB-.20),(0,t-float(RB(z0))+.10),(zc-z0,0),(z1-z0,t-float(RB(z1))+.10),(z1-z0,t-HB-.20)])
    for e in(-1,1):
        ze=zc+e*(BH+W_+.45);roof([(x0-.40,float(RB(ze)),ze),(x1+.40,float(RB(ze)),ze),(x1+.40,float(RB(zc)),zc),(x0-.40,float(RB(zc)),zc)],(0,1,e*.62))
ICE=[(0,.006),(.10,.030),(.22,.034),(.32,.014),(.42,.016),(.56,.062),(.80,.078),(1,.078)]      # one tooth of the sawn lace along the eaves
DROP=[(0,.008),(.14,.05),(.30,.02),(.44,.066),(.70,.082),(1,.082)]
CROWN=[(0,.60),(.16,.60),(.20,.52),(.34,.50),(.46,.36),(.60,.30),(.66,.17),(.80,.15),(.90,.07),(1,.02)]   # half widths of the head over a window, for one a meter wide
POST=[(0,.075),(.10,.075),(.12,.05),(.15,.06),(.19,.035),(.24,.06),(.30,.066),(.52,.042),(.56,.066),(.60,.042),(.64,.066),(.68,.05),(.70,.075),(1,.075)]
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gm=lambda mt:t.g(EXT,mt) if mt!='ext' else t.m
    ry=lambda w:0 if w in(0,2) else pi/2
    def lace(p,q,h=.20,prof=ICE,wd=.156,mt='ext',th=.018,r=0.):   # teeth in a row from p to q, their tops at the line
        p,q=np.array(p,float),np.array(q,float);L=hypot(q[0]-p[0],q[2]-p[2]);n=max(1,round(L/wd));k=L/n/wd;a=pi/2 if abs(q[0]-p[0])<abs(q[2]-p[2]) else 0
        for i in range(n):c=p+(q-p)*(i+.5)/n;plank(gm(mt),mt,(c[0],c[1]-h,c[2]),h,[(v,w*k) for v,w in prof],th,ry=a)
    def dress(w,a,b,lo,hi,at,crown=1,apron=1,s=1.):   # the carved surround of a window
        c=(a+b)/2;Wd=b-a;m=(lo+hi)/2;h=hi-lo
        for q in(a-.065,b+.065):bar(w,q,m,at,.018,.13,h+.02,.038)
        for q in(a-.065,b+.065):[bar(w,q,y,at,.044,.075,.075,.02,'trenc',rz=pi/4 if w in(0,2) else 0) for y in((m-h*.28),m,(m+h*.28))]
        bar(w,c,lo-.030,at,.050,Wd+.36,.060,.12);bar(w,c,hi+.055,at,.020,Wd+.30,.11,.045);bar(w,c,hi+.128,at,.052,Wd+.40,.04,.13)
        if crown:
            x,y,z=t.pt(w,c,hi+.148,at,.020);plank(gm('ext'),'ext',(x,y,z),.40*s,[(v,k*(Wd+.30)/1.2) for v,k in CROWN],.032,ry=ry(w))
            x,y,z=t.pt(w,c,hi+.20,at,.044);n=7
            for i in range(n):f=pi*(i+.5)/n;l=.125*s;bar(w,c+(cos(f)*l if w in(0,2) else 0)+(cos(f)*l if w in(1,3) else 0),hi+.19+sin(f)*l,at,.044,.030,.030+0*l,.018,'trenc')
            bar(w,c,hi+.195,at,.044,.10,.05,.02,'trenc')
        if apron:
            for q in(a-.12,b+.12):x,y,z=t.pt(w,q,lo-.36,at,.022);plank(gm('ext'),'ext',(x,y,z),.31,[(0,.01),(.2,.045),(.35,.02),(.5,.05),(1,.055)],.034,ry=ry(w))
            p=t.pt(w,a-.05,lo-.055,at,.018);q=t.pt(w,b+.05,lo-.055,at,.018);lace(p,q,.17,DROP,.17)
    def light(w,a,b,lo,hi,at,n,big=0):   # the frames in an opening
        c=(a+b)/2;m=(lo+hi)/2;h=hi-lo;t.sash(glass,w,a,b,lo,hi,at);l=(b-a)/n
        for q in(a+.008,b-.008):bar(w,q,m,at,-.055,.016,h,.13)
        for i in range(n):
            x0=a+l*i;x1=x0+l;xc=(x0+x1)/2
            for q in(x0+.032,x1-.032):bar(w,q,m,at,-.062,.05,h-.04,.045)
            for q in(lo+.05,hi-.045):bar(w,xc,q,at,-.062,l-.06,.055,.045)
            if big:   # the veranda: small panes above, larger below
                y=hi-.46;bar(w,xc,y,at,-.064,l-.06,.045,.04);bar(w,xc,(lo+y)/2,at,-.066,l-.09,.024,.030);[bar(w,x0+l*j/3,(y+hi)/2,at,-.066,.022,.44,.028) for j in(1,2)];bar(w,xc,(y+hi)/2,at,-.066,l-.09,.022,.028);bar(w,xc,(lo+y)/2,at,-.066,.024,y-lo-.08,.030)
            else:y=lo+h*.66;bar(w,xc,y,at,-.066,l-.09,.032,.032);l>.62 and bar(w,xc,(lo+y)/2,at,-.066,.026,y-lo-.08,.03)
    for w,a,b,lo,hi,at in wins:
        n=2 if b-a>.95 else 1
        if abs(at)<3.1 and w in(1,3) and lo<U-.5 and lo>-.1 and 3.3<a<6 or w==2 and at>5.8 and lo<U-.5:light(w,a,b,lo,hi,at,3 if b-a<2 else 4,1);continue
        light(w,a,b,lo,hi,at,n);bh=at<-9 or w in(1,3) and a<-9
        dress(w,a,b,lo,hi,at,0 if bh or w==2 and b-a<.5 else 1,0 if bh or w==2 and b-a<.5 or lo<U-.5 and lo>1.2 else 1,.72 if b-a<.75 else 1.)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.065,b+.065):bar(w,q,(lo+hi)/2,at,.018,.13,hi-lo,.045)
        bar(w,c,hi+.065,at,.022,b-a+.34,.13,.05);bar(w,c,hi+.145,at,.05,b-a+.42,.035,.13);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
        if at>5 or -5<at<-4 and lo<1:x,y,z=t.pt(w,c,hi+.16,at,.02);plank(gm('ext'),'ext',(x,y,z),.30,[(v,k*(b-a+.24)/1.2) for v,k in CROWN],.032,ry=ry(w)) if at<5 else None
    # corner boards, a belt between the floors, a base board
    for sx in(-1,1):
        for z in(Z0_,Z1_):B(.17,4.60,.035,(sx*(XW-.07),2.30,z+np.sign(z)*.012));B(.035,4.60,.17,(sx*(XW+.012),2.30,z-np.sign(z)*.07))
        B(.15,U-.1,.035,(sx*(VXW-.06),(U-.1)/2,VZW+.012));B(.035,U-.1,.15,(sx*(VXW+.012),(U-.1)/2,VZW-.06))
        B(.045,.15,Z1_-Z0_+.05,(sx*(XW+.02),3.00,ZC));B(.12,.04,Z1_-Z0_+.10,(sx*(XW+.05),3.09,ZC));lace((sx*(XW+.028),2.93,Z0_),(sx*(XW+.028),2.93,Z1_),.17,DROP,.17)
        B(.04,.13,Z1_-Z0_,(sx*(XW+.018),.05,ZC))
    for x0,x1,z,s in((-XW,XW,Z0_,-1),(-XW,-VXW,Z1_,1),(VXW,XW,Z1_,1)):
        c=(x0+x1)/2;B(x1-x0,.15,.045,(c,3.00,z+s*.02));B(x1-x0+.04,.04,.12,(c,3.09,z+s*.05));lace((x0,2.93,z+s*.028),(x1,2.93,z+s*.028),.17,DROP,.17)
    B(2*XW,.13,.04,(0,.05,Z0_-.018));[B(XW-VXW,.13,.04,(sx*(XW+VXW)/2,.05,Z1_+.018)) for sx in(-1,1)]
    # posts between the lights of the veranda, panels below, a cornice with lace under the balcony
    for x in(-2.82,-.79,.79,2.82):B(.13,U-.15,.05,(x,(U-.15)/2,VZW+.02));B(.17,.10,.08,(x,2.52,VZW+.03));B(.17,.16,.07,(x,.08,VZW+.028))
    for sx in(-1,1):
        for z in(3.24,5.80):B(.05,U-.15,.13,(sx*(VXW+.02),(U-.15)/2,z))
        B(.05,.06,2.45,(sx*(VXW+.02),.74,4.54));B(1.94,.06,.05,(sx*1.81,.74,VZW+.02))
        for i in range(4):z=3.40+2.28*(i+.5)/4;B(.02,.44,.46,(sx*(VXW+.010),.42,z),'trenc');B(.03,.10,.10,(sx*(VXW+.016),.42,z),rx=pi/4)
        for i in range(3):x=.92+1.80*(i+.5)/3;B(.48,.44,.02,(sx*x,.42,VZW+.010),'trenc');B(.10,.10,.03,(sx*x,.42,VZW+.016),rz=pi/4)
        B(.045,.16,VZW-Z1_+.08,(sx*(VXW+.025),2.80,(VZW+Z1_)/2+.03));B(.14,.045,VZW-Z1_+.16,(sx*(VXW+.06),2.90,(VZW+Z1_)/2+.07));lace((sx*(VXW+.03),2.74,Z1_),(sx*(VXW+.03),2.74,VZW),.19,DROP,.17)
    B(2*VXW+.10,.16,.045,(0,2.80,VZW+.025));B(2*VXW+.26,.045,.14,(0,2.90,VZW+.06));lace((-VXW,2.74,VZW+.032),(VXW,2.74,VZW+.032),.19,DROP,.17)
    # the balcony: a floor, sawn balusters, four carved posts, a sun in the gable
    B(2*VXW+.16,.07,VZW-Z1_+.08,(0,U-.045,(VZW+Z1_)/2+.04),'pine')
    def rail_(p,q,h=.98,y=U,mt='ext'):
        p,q=np.array(p,float),np.array(q,float);L=hypot(*(q-p));al=abs(q[0]-p[0])>abs(q[1]-p[1]);c=(p+q)/2;n=max(2,round(L/.185));sz=lambda v,h_,d:dict(w=L if al else d,h=h_,d=d if al else L)
        for yy,hh,d in((y+h-.03,.055,.10),(y+h-.12,.05,.05),(y+.10,.06,.05)):s=sz(0,hh,d);B(s['w'],s['h'],s['d'],(c[0],yy,c[1]),mt)
        for i in range(n):u=p+(q-p)*(i+.5)/n;plank(gm(mt),mt,(u[0],y+.13,u[1]),h-.28,BAL,.022,ry=0 if al else pi/2)
    def post(x,z,y0,h,k=1.,mt='ext'):
        for a in(0,pi/2):plank(gm(mt),mt,(x,y0,z),h,[(v,w*k) for v,w in POST],.11*k,ry=a)
        B(.19*k,.05,.19*k,(x,y0+h*.70,z),mt);B(.18*k,.06,.18*k,(x,y0+.03,z),mt)
    def arch(p,q,y,r=.62,h=.52,mt='ext'):   # a curved bracket from a post out under the beam, sawn from a board
        p,q=np.array(p,float),np.array(q,float);u=(q-p)/np.linalg.norm(q-p);a=0 if abs(u[0])>.5 else pi/2;n=9
        for i in range(n):
            f0,f1=i/n,(i+1)/n;x=r*(f0+f1)/2;e=h*(1-sin(pi/2*min(1,(f0+f1)/2+.03)));c=p+u*x;B(r/n+.004 if a==0 else .035,max(.03,e+.05),.035 if a==0 else r/n+.004,(c[0],y-(e+.05)/2,c[1]),mt)
    PZ=VZ-.02;yb=5.12;xs=(-2.86,-1.02,1.02,2.86)
    for x in xs:post(x,PZ,U,yb-U-.02)
    B(6.10,.17,.12,(0,yb+.06,PZ));[B(.12,.17,PZ-Z1_,(sx*2.86,yb+.06,(PZ+Z1_)/2)) for sx in(-1,1)]
    for a,b in zip(xs,xs[1:]):rail_((a+.07,PZ),(b-.07,PZ));arch((a+.06,PZ),(b,PZ),yb-.02);arch((b-.06,PZ),(a,PZ),yb-.02)
    for sx in(-1,1):rail_((sx*2.86,Z1_+.03),(sx*2.86,PZ-.07));arch((sx*2.86,PZ-.06),(sx*2.86,Z1_),yb-.02);arch((sx*2.86,Z1_+.02),(sx*2.86,PZ),yb-.02)
    lace((-2.80,yb-.02,PZ+.035),(2.80,yb-.02,PZ+.035),.17,DROP,.17)
    def gable(z,s,y0,half,sun=1,yt=YC,sl=SL):   # the open wooden lace in the point of a gable
        yy=lambda x:yt-sl*abs(x)-.16
        B(2*half,.11,.05,(0,y0,z));B(.10,yy(0)-y0,.05,(0,(yy(0)+y0)/2,z));plank(gm('ext'),'ext',(0,yy(0)+.02,z+s*.02),.85,[(0,.05),(.25,.05),(.32,.09),(.40,.05),(.60,.045),(.68,.08),(.78,.03),(1,.008)],.05)
        r0=.26;r1=.98;n=11;y1=y0+.05
        for i in range(n):f=pi*(i+.5)/n;c=(cos(f)*(r0+r1)/2,y1+sin(f)*(r0+r1)/2,z);B(.052,r1-r0,.028,c,rz=f-pi/2)
        for r,k,w in((r0,8,.05),(r1,16,.06),(r1+.17,18,.045)):
            for i in range(k):f=pi*(i+.5)/k;B(pi*r/k+.012,w,.034,(cos(f)*r,y1+sin(f)*r,z),rz=f-pi/2)
        for q in(-1,1):
            for x in(1.35,1.62,1.89,2.16,2.43):
                h=yy(x)-y0-.05
                if x<half-.15 and h>.12:plank(gm('ext'),'ext',(q*x,y0+.05,z),h,[(0,.05),(.3,.03),(.5,.055),(.7,.03),(1,.05)],.026)
    gable(6.30,1,5.42,2.92)
    def barge(cx,yt,sl,half,z,s,ax=0,w=.24):   # boards down both edges of a gable, their lower edge sawn to lace. ax 0: it faces z
        for q in(-1,1):
            l=hypot(half,half*sl);c=(cx+q*half/2,yt-sl*half/2-.10,z) if ax==0 else (z,yt-sl*half/2-.10,cx+q*half/2);k=np.arctan(sl)
            B(*((l+.06,w,.035) if ax==0 else (.035,w,l+.06)),c,**({'rz':-q*k} if ax==0 else {'rx':q*k}))
            p=(cx,yt-.10-.12,z+s*.004) if ax==0 else (z+s*.004,yt-.10-.12,cx);e=(cx+q*half,yt-.10-.12-sl*half,z+s*.004) if ax==0 else (z+s*.004,yt-.10-.12-sl*half,cx+q*half);lace(p,e,.24,ICE,.15)
    barge(0,YC,SL,CE,ZFR+.01,1);barge(0,YC,SL,CE,ZBK-.01,-1)
    for sx in(-1,1):barge(ZC,YM,SL,D+W_+OV,sx*(XE+.01),sx,1)
    # eaves: a board with lace, a gutter comes from gutters.py
    for z,s in((Z1_+OV,1),(Z0_-OV,-1)):
        y=float(rm(z))
        for sx in(-1,1):B(XE-3.25,.15,.03,(sx*(XE+3.25)/2,y-.06,z));lace((sx*3.30,y-.12,z+s*.006),(sx*XE,y-.12,z+s*.006),.19,ICE,.15)
    for sx in(-1,1):
        y=float(rc(CE))
        for a,b in((ZC+CE+Q0+.05,ZFR),(ZBK,ZC-CE-Q0-.02)):B(.03,.15,b-a,(sx*CE,y-.06,(a+b)/2));lace((sx*(CE+.006),y-.12,a),(sx*(CE+.006),y-.12,b),.19,ICE,.15)
    # boarded undersides of the roofs, ridge caps, two brick chimneys with little metal hats
    def under(P,mt='ext'):
        P=np.array(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);F=np.array([(0,i,i+1) for i in range(1,len(P)-1)]);F,n=(F,n) if n[1]<0 else (F[:,::-1],-n);gm(mt).add(mt,P,F,np.zeros((len(P),2)),N=np.tile(n,(len(P),1)))
    d=.10
    for q in(-1,1):
        under([(0,YC-d,ZFR),(q*CE,float(rc(CE))-d,ZFR),(q*CE,float(rc(CE))-d,Z1_),(0,YC-d,Z1_)]);under([(0,YC-d,ZBK),(q*CE,float(rc(CE))-d,ZBK),(q*CE,float(rc(CE))-d,Z0_),(0,YC-d,Z0_)])
        for z,ze in((Z1_,Z1_+OV),(Z0_,Z0_-OV)):under([(q*3.2,float(rm(z))-d,z),(q*XE,float(rm(z))-d,z),(q*XE,float(rm(ze))-d,ze),(q*3.2,float(rm(ze))-d,ze)])
        for z in(Z0_-OV,Z1_+OV):under([(q*XW,YM-d,ZC),(q*XE,YM-d,ZC),(q*XE,float(rm(z))-d,z),(q*XW,float(rm(z))-d,z)])
    B(2*XE+.04,.07,.20,(0,YM+.005,ZC),'mgreen');B(.20,.07,ZFR-ZC+.02,(0,YC+.005,(ZFR+ZC)/2),'mgreen');B(.20,.07,ZC-ZBK+.02,(0,YC+.005,(ZBK+ZC)/2),'mgreen')
    def stack(x,z,w,dp,top,y0):
        B(w,top-y0,dp,(x,(top+y0)/2,z),'brickt');[B(w+k,.07,dp+k,(x,y,z),'brickt') for k,y in((.08,top-.34),(.12,top-.10),(.06,top-.02))]
        for sx in(-1,1):
            for sz in(-1,1):B(.03,.26,.03,(x+sx*(w/2-.05),top+.12,z+sz*(dp/2-.05)),'black')
        for i in range(3):B(w+.24-.16*i,.03,dp+.24-.16*i,(x,top+.26+.045*i,z),'mgreen')
        B(.05,.16,.05,(x,top+.44,z),'mgreen')
    stack(-1.75,-1.75,.62,.52,9.55,6.6);stack(3.10,-.75,.56,.50,9.45,7.4);stack(.60,-11.00,.42,.42,5.05,HB+.5)
    # front steps with rails, under a little roof with its own lace
    B(2.10,.07,1.24,(0,-.055,6.62),'pine');n=3
    for i in range(n):y=-.02-(i+1)*.137;B(1.80,.045,.30,(0,y,7.24+.28*i+.13),'pine');B(1.74,y-GY,.02,(0,(y+GY)/2,7.24+.28*i+.25),'pine')
    [B(.05,-GY-.09,1.2,(sx*1.0,(GY-.09)/2,6.62),'pine') for sx in(-1,1)];B(2.0,-GY-.09,.04,(0,(GY-.09)/2,7.20),'pine')
    for sx in(-1,1):
        post(sx*.98,7.10,-.02,2.42,.92);rail_((sx*.98,VZW+.03),(sx*.98,7.04),.95,-.02);p=(sx*.98,7.10);l=.80
        B(.055,.055,hypot(.86,.42),(sx*.98,.93-.21,7.10+.43),rx=.4545);B(.055,.05,hypot(.86,.42),(sx*.98,.16-.21,7.10+.43),rx=.4545);[plank(t.m,'ext',(sx*.98,.20-.49*f*.86,7.10+.86*f),.66,BAL,.022,ry=pi/2) for f in(.18,.36,.54,.72)];B(.10,1.38,.10,(sx*.98,GY+.69,8.0));B(.13,.05,.13,(sx*.98,GY+1.40,8.0))
    ty=2.92;sl_=.62;hw=1.28
    for q in(-1,1):
        P=[(0,ty+.05,VZW),(0,ty+.05,7.42),(q*hw,ty+.05-sl_*hw,7.42),(q*hw,ty+.05-sl_*hw,VZW)]
        P=np.array(P,float);nn=np.array((q*sl_,1,0))/hypot(sl_,1);F=np.array([(0,1,2),(0,2,3)]);F=F if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),nn)>0 else F[:,::-1];gm('mgreen').add('mgreen',P,F,P[:,[0,2]],N=np.tile(nn,(4,1)));under([(0,ty,VZW),(0,ty,7.42),(q*hw,ty-sl_*hw,7.42),(q*hw,ty-sl_*hw,VZW)])
        B(.09,.10,1.10,(q*.98,2.42,6.60));arch((q*.92,7.10),(0,7.10),2.37,.50,.34)
        l=hypot(hw,hw*sl_);B(l+.04,.17,.03,(q*hw/2,ty-.03-sl_*hw/2,7.43),rz=-q*np.arctan(sl_));lace((0,ty-.10,7.436),(q*hw,ty-.10-sl_*hw,7.436),.19,ICE,.15)
    B(1.96,.10,.09,(0,2.42,7.10));B(.05,.42,.04,(0,2.66,7.10));[B(.04,.40,.025,(sin(f)*.24,2.47+cos(f)*.24,7.10),rz=-f) for f in(-1.1,-.72,-.36,.36,.72,1.1)]
    # the back porch and the boardwalk, with plain rails; lanterns
    B(2.90,.07,1.64,(-.20,-.055,-5.13),'pine');B(1.40,.07,3.12,(-.60,-.055,-7.50),'pine')
    for x,z in((-1.6,-5.9),(1.2,-5.9),(1.2,-4.6),(-1.6,-4.6),(-1.25,-7.5),(.05,-7.5),(-1.25,-8.8),(.05,-8.8)):B(.12,-GY-.08,.12,(x,(GY-.08)/2,z),'pine')
    [B(2.86,.12,.04,(-.20,-.12,z),'pine') for z in(-5.93,)];[B(.04,.12,3.1,(x,-.12,-7.5),'pine') for x in(-1.28,.08)]
    for p,q in(((-1.58,-4.42),(-1.58,-5.93)),((1.18,-5.93),(.13,-5.93)),((-1.58,-5.93),(-1.33,-5.93)),((-1.23,-5.98),(-1.23,-9.0)),((.03,-5.98),(.03,-9.0))):rail_(p,q,.95,-.02)
    for x,z in((-1.58,-5.93),(1.18,-5.93),(1.18,-4.42),(-1.58,-4.42),(-1.23,-5.98),(.03,-5.98)):B(.10,1.0,.10,(x,.48,z));B(.13,.05,.13,(x,1.0,z))
    for i in range(3):y=-.02-(i+1)*.137;B(.30,.045,1.0,(1.20+.28*i+.17,y,-5.05),'pine');B(.02,y-GY,.96,(1.20+.28*i+.31,(y+GY)/2,-5.05),'pine')   # steps down to the garden, at the side
    for q in(-4.52,-5.58):B(.05,.05,hypot(.86,.42),(1.62,.70,q),rz=-.4545);B(.09,1.35,.09,(2.04,GY+.67,q));[B(.03,.72,.03,(1.20+.84*f,.36-.42*f,q)) for f in(.25,.5,.75)]
    for x,z,s in((.98,VZW,1),(-1.34,Z0_,-1),(.10,BZ1+W_,1)):B(.03,.03,.14,(x,2.02,z+s*.07),'black');t.lathe([(0,.0),(.05,.0),(.07,.17),(.02,.24),(0,.24)],(x,1.78,z+s*.13),8,'lampg');t.lathe([(0,.16),(.085,.16),(.03,.25),(0,.26)],(x,1.78,z+s*.13),8,'black')
    # the bathhouse: log ends at the corners, barge boards, a ridge
    x0,x1,z0,z1=BX0_-W_,BX1_+W_,BZ0-W_,BZ1+W_;zc=(BZ0+BZ1)/2
    for x in(x0,x1):
        for z in(z0,z1):
            for i in range(11):
                y=GY+.36+i*.225;sx,sz=np.sign(x-.25),np.sign(z-zc)
                if y>HB+.12:break
                (B(.16,.15,.13,(x+sx*.06,y,z-sz*.10),'pine') if i%2 else B(.13,.15,.16,(x-sx*.10,y,z+sz*.06),'pine'))
        s=np.sign(x-.25);barge(zc,float(RB(zc)),.62,BH+W_+.45,x+s*.41,s,1,.18)
    for e in(-1,1):ze=zc+e*(BH+W_+.45);under([(x0-.38,float(RB(zc))-.08,zc),(x1+.38,float(RB(zc))-.08,zc),(x1+.38,float(RB(ze))-.08,ze),(x0-.38,float(RB(ze))-.08,ze)]);B(x1-x0+.80,.12,.03,((x0+x1)/2,float(RB(ze))-.05,ze))
    B(x1-x0+.82,.06,.18,((x0+x1)/2,float(RB(zc))+.005,zc),'mgreen')
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # beams under the veranda's ceiling, round logs' look comes from the finish
    WT='white'
    m=g((6,4),WT);y=2.74
    for x in(-1.45,0,1.45):vic.bx(m,WT,.10,.11,2.70,(x,y-.055,4.53))
    for r in(13,14,15):
        x0,x1,z0,z1=PLAN['rooms'][r][2:6];m=g((r,4),'pine');n=max(1,round((x1-x0)/.9));[vic.bx(m,'pine',.12,.10,z1-z0-.01,(x0+(x1-x0)*(i+.5)/n,HB-.05,(z0+z1)/2)) for i in range(n)]
REG=dict(n='Dacha',model='Dacha',style='Dacha',look=0,after='cotta',heat='rad()',tp="[('bt_porc','#f6f1e6')]",ent=['porch',0,6.8,0],
 note='Look closely at the white edges of the roof and the windows: that lace is wood, cut with a thin saw from ordinary boards. The small house behind is the bathhouse, with a wood stove of its own: a place to sweat, wash and drink tea.',
 hs=dict(sky='sky2',yr=1905,sz='Large',r0=6,d='A wooden summer house in the country, honey yellow with sawn white lace on every edge. Long lunches on a glazed veranda, a balcony under a wooden sun, a tiled stove, three bedrooms, a cellar full of preserves, a kitchen garden and a little bathhouse at the end of a boardwalk.'),
 lot="""n='Dacha',D=18.2,gy=.55,dx=9.9,px=0,front=(0,8.3),drive=(1.0,1.4),ground='lawn',yard='dacha',edger=0,lab=18.2,letter='mblack',
  body=[(-5.74,5.74,-4.34,3.14),(-3.04,3.04,3.14,6.04),(-2.54,3.04,-13.14,-9.0)],flat=[(-1.05,1.05,6.04,7.22),(-1.65,1.25,-5.95,-4.34),(-1.30,.10,-9.0,-5.95)],
  step=[(-.90,.90,7.22,8.08,-.02,-.55),(1.25,2.10,-5.55,-4.55,-.02,-.55,1)],
  low=[(-1.62,-1.54,-5.95,-4.40,0,.95),(.10,1.22,-5.97,-5.89,0,.95),(-1.27,-1.19,-9.0,-5.95,0,.95),(-.01,.07,-9.0,-5.95,0,.95),(-1.02,-.94,6.04,8.0,-.4,.9),(.94,1.02,6.04,8.0,-.4,.9)],path=[(0,10.0),(0,9.0),(0,8.1)],back=[],wstep=[(-.90,.90,7.2,9.4)],edge=[(-5.74,5.74,-4.34,3.14),(-3.04,3.04,3.14,6.04),(-2.54,3.04,-13.14,-9.0)],
  lamps=[(.98,1.90,6.17,.5)],park=[('car_wagon',9.9,1.2,'#d8cda8',0,.0)]""",
 yard="")
if __name__=='__main__':print(len(PLAN['rooms']),round(YM,2),round(YC,2),round(float(rm(Z1_)),2),round(float(rc(CX)),2),round(float(rc(CE)),2))
