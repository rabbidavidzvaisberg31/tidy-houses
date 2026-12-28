"""A château in the Loire manner: pale stone, two round towers under tall slate cones, a high middle roof with a lantern, stone dormers, a grand winding stair of stone in the middle of the hall. Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
OAK=(.46,.34,.22);STO=(.70,.66,.58);TIL=(.66,.50,.40);G=0;EXT=18;WOOD='white';U=3.80;U2=7.05;H1,H2,H3,HL=3.50,3.0,2.65,6.80;GY=-.60
W1,A=4.10,8.60;ZB_,ZM_,ZF_=-6.0,.60,5.0;HT=2.20;CX,CT=4.28+HT,.78+HT;RO=float(np.hypot(HT,.75))+.14
SX,SZ=0.,1.30
_s=lambda a,b,n=20,**k:spiral.plan(a,b,SX,SZ,1.45,120,s=1,n=n,r0=.15,frame='stone',mt='limest',hr='stone',bal=1,**k)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
L=lambda i,n,fc,yaw,y=G,h=H1:R(i,n,-CX-HT,-CX+HT,CT-HT,CT+HT,fc,yaw,y,h)
T=lambda i,n,fc,yaw,y=G,h=H1:R(i,n,CX-HT,CX+HT,CT-HT,CT+HT,fc,yaw,y,h)
c_=.40;o_=1.42   # the towers' windows: half their width, and how far the second one stands towards the outer corner
P3=[(-3.35,-2.25),(2.25,3.35)];MID=(-.55,.55);LS=[(-5.0,-3.9),(-1.5,-.4)]
def tw(r,s,y0,y1):   # four windows in a round room: front, front-side, side-front, side (s: 1 right, -1 left)
    return [(r,2,*sorted((s*CX-c_,s*CX+c_)),y0,y1,1),(r,2,s*(CX+o_)-c_,s*(CX+o_)+c_,y0,y1,1),(r,3 if s>0 else 1,CT-c_,CT+c_,y0,y1,1),(r,3 if s>0 else 1,CT+o_-c_,CT+o_+c_,y0,y1,1)]
PLAN=dict(H=H1,tx=.10,u0=.73,hdri='je_gray_park',style='chato',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,0,11.4,10.4],path=[0,0,9.2],foot=[0,-.2,9.0,7.4],rooms=[
 R('hall','Great stair hall',-W1,W1,-1.5,ZF_,STO,0),R('lib','Two-story library',-A,-W1-.12,ZB_,ZM_,OAK,.4,G,HL),R('salon','Garden drawing room',-W1,W1,ZB_,-1.62,OAK,.4),L('cab','Round study',OAK,.5),T('dining','Round dining room',OAK,-.5),
 R('kitchen','Kitchen',W1+.12,A,ZB_,-1.90,TIL,-.5),R('powder','Washroom',W1+.12,5.70,-1.78,ZM_,TIL,0),R('pantry','Pantry',5.82,A,-1.78,ZM_,TIL,-.4),
 R('land','Upper stair hall',-W1,W1,-1.5,ZF_,OAK,0,U,H2),R('main','Blue bedroom',-W1,1.90,ZB_,-1.62,OAK,.4,U,H2),R('dress','Dressing room',2.02,W1,ZB_,-1.62,OAK,.2,U,H2),R('mbath','Main bathroom',W1+.12,A,ZB_,-3.60,TIL,-.4,U,H2),
 R('three','Garden bedroom',W1+.12,A,-3.48,ZM_,OAK,-.4,U,H2),L('two','Round bedroom',OAK,.5,U,H2),T('rbath','Round bathroom',TIL,-.5,U,H2),
 R('top','Music gallery',-W1,W1,-1.5,ZF_,OAK,0,U2,H3),R('guest','Guest bedroom',-W1,1.40,ZB_,-1.62,OAK,.4,U2,H3),R('gbath','Guest bathroom',1.52,W1,ZB_,-1.62,TIL,-.4,U2,H3),
 R('porch','Front steps',-2.0,2.0,ZF_+.14,6.80,STO,.1,G,3.0),R('terr','Garden terrace',-4.1,4.1,-8.5,ZB_-.14,STO,pi,G,3.0),R('balc','Balcony',-1.7,1.7,ZF_+.14,6.25,STO,.1,U,2.8)],
 win=[(0,2,*q,.55,2.95,2) for q in P3]+[(2,0,*q,.55,2.95,2) for q in P3]+[(1,1,*q,.55,2.95,2) for q in LS]+[(1,1,*q,4.20,6.35,2) for q in LS]+[(1,0,-6.95,-5.85,.55,2.95,2),(1,0,-6.95,-5.85,4.20,6.35,2)]
  +tw(3,-1,.60,2.75)+tw(4,1,.60,2.75)+tw(13,-1,.55,2.45)+tw(14,1,.55,2.45)
  +[(5,0,5.85,6.95,1.15,2.95,2),(5,3,-5.0,-3.9,1.15,2.95,2),(7,3,-1.1,-.2,1.3,2.75,1)]
  +[(8,2,*q,.55,2.55,2) for q in P3]+[(9,0,*P3[0],.55,2.55,2),(9,0,*MID,.55,2.55,2),(10,0,*P3[1],.55,2.55,2),(11,0,5.85,6.95,.95,2.55,2),(12,3,-2.0,-.9,.55,2.55,2)]
  +[(15,2,*q,.55,2.30,2) for q in(P3[0],MID,P3[1])]+[(16,0,*P3[0],.55,2.30,2),(16,0,*MID,.55,2.30,2),(17,0,*P3[1],.95,2.30,2)],
 doors=[(0,2,-3.35,-1.95,2.6),(0,2,1.95,3.35,2.6),(0,1,-1.25,.15,2.6),(0,3,CT-.50,CT+.50,2.4),(0,4,CT-.50,CT+.50,2.4),(0,6,-1.15,-.35,2.15),(1,2,-5.25,-4.25,2.4),(1,3,-CX-.43,-CX+.43,2.3),(2,5,-5.25,-4.25,2.4),(5,7,6.7,7.55,2.3),(4,7,CX-.43,CX+.43,2.3),
  (8,9,-3.1,-2.1,2.4),(8,10,2.4,3.25,2.3),(9,10,-5.4,-4.5,2.3),(10,11,-5.2,-4.35,2.2),(8,12,-1.2,-.3,2.3),(8,13,CT-.50,CT+.50,2.3),(8,14,CT-.50,CT+.50,2.2),(15,16,-3.1,-2.1,2.2),(15,17,2.4,3.25,2.2),(16,17,-3.6,-2.75,2.15),
  (0,18,-.80,.80,2.75),(2,19,-.80,.80,2.75),(8,20,-.60,.60,2.45)],
 over=[(8,1,-1.15,.30,U,6.35)],
 out={18:(5,),19:(5,),20:(5,)},bare=[],sky=[],stairs=[_s(0,8),_s(8,15,17)],
 round={3:dict(flat=.75),4:dict(flat=.75),13:dict(flat=.75,chords=[(0,-CX-.43,-CX+.43)]),14:dict(flat=.75,chords=[(0,CX-.43,CX+.43)])})
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-W1,W1,-1.5,3.60,Bs.ST,.4,'raw'),('wine','Vaulted wine cellar',-W1,W1,-5.6,-1.62,Bs.ST,.4,'vault'),('mech','Boiler room',W1+.12,A,-5.2,.40,Bs.CO,-.5,'raw')],[(0,1,-3.1,-2.1,2.05),(0,2,-1.1,-.2,2.05)],_s(0,0,14))
XC,XW=W1+.14,A+.14;ZB,ZM,ZF=ZB_-.14,ZM_+.14,ZF_+.14;EV=U+H2+.36;EC=U2+H3+.34;TT=EV+.30;SC,IC=1.95,2.10;SW,ES=1.32,2.2;TS=2.05;OV=.30
LX=(ZB+ZF)/2
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+[(w,CT-.50,CT+.50,0,2.4,x) for w,x in((3,XC),(1,-XC))]+[(w,CT-.50,CT+.50,U,U+2.3,x) for w,x in((3,XC),(1,-XC))]+[(2,q-.43,q+.43,0,2.3,ZM) for q in(-CX,CX)],EXT);W=s.wall
    for w,a,b,at in((2,-XC,XC,ZF),(0,-XW,XW,ZB),(3,ZB,ZM,XW),(1,ZB,ZM,-XW),(3,ZM,ZF,XC),(1,ZM,ZF,-XC),(2,XC,XW,ZM),(2,-XW,-XC,ZM)):
        W(w,3,a,b,GY,-.04,at);tall=w==2 and at==ZF or w in(1,3) and abs(at)==XC
        W(w,0,a,b,-.04,EC-.08 if tall else EV-.08,at)
    W(0,0,-XC,XC,EV-.08,EC-.08,ZB)
    for q in(-1,1):W(3 if q>0 else 1,0,ZB,ZM,EV-.4,EC-.08,q*XC)
    for r0,r1,q in((3,13,-1),(4,14,1)):tw.wall(r0,3,GY,-.04);tw.wall(r0,0,-.04,U-.12,COL[0]);tw.wall(r1,0,U-.12,TT,COL[0]);tw.cone(q*CX,CT,RO+.30,TT+.02,TS,32)
    # the middle roof: four steep sides up to a flat top
    x,z0,z1=XC+OV,ZB-OV,ZF+OV;d=IC*np.hypot(1,SC);y=EC+IC*SC;X,Z=2*x,z1-z0;F=lambda l:[(0,d),(l,d),(l-IC,0),(IC,0)]
    s.slope((-x,y,z1-IC),(1,0,0),X,(0,-IC*SC,IC),d,(0,1,SC),F(X));s.slope((x,y,z0+IC),(-1,0,0),X,(0,-IC*SC,-IC),d,(0,1,-SC),F(X))
    s.slope((-x+IC,y,z0),(0,0,1),Z,(-IC,-IC*SC,0),d,(-SC,1,0),F(Z));s.slope((x-IC,y,z1),(0,0,-1),Z,(IC,-IC*SC,0),d,(SC,1,0),F(Z))
    # the wings: a ridge that runs out from the middle, its end sloped too
    z0,z1=ZB-OV,ZM+OV;h=(z1-z0)/2;zc=(z0+z1)/2;y=EV+h*SW;d=h*np.hypot(1,SW);xo=XW+OV;xi=XC-.1;X=xo-xi;e=h*SW/ES;d2=np.hypot(e,h*SW)
    s.slope((xi,y,zc),(1,0,0),X,(0,-h*SW,h),d,(0,1,SW),[(0,d),(X,d),(X-e,0),(0,0)]);s.slope((xo,y,zc),(-1,0,0),X,(0,-h*SW,-h),d,(0,1,-SW),[(0,d),(X,d),(X,0),(e,0)])
    s.slope((-xo,y,zc),(1,0,0),X,(0,-h*SW,h),d,(0,1,SW),[(0,d),(X,d),(X,0),(e,0)]);s.slope((-xi,y,zc),(-1,0,0),X,(0,-h*SW,-h),d,(0,1,-SW),[(0,d),(X,d),(X-e,0),(0,0)])
    s.slope((xo-e,y,z1),(0,0,-1),z1-z0,(e,-h*SW,0),d2,(ES,1,0),[(0,d2),(z1-z0,d2),(h,0)]);s.slope((-xo+e,y,z0),(0,0,1),z1-z0,(-e,-h*SW,0),d2,(-ES,1,0),[(0,d2),(z1-z0,d2),(h,0)])
    for w,a,b,at in((2,-2.0,2.0,6.80),(1,ZF,6.80,-2.0),(3,ZF,6.80,2.0),(0,-4.1,4.1,-8.5),(1,-8.5,ZB,-4.1),(3,-8.5,ZB,4.1)):W(w,3,a,b,GY,-.02,at)
FIN=[(0,0),(.07,0),(.04,.06),(.10,.16),(.11,.24),(.05,.34),(.02,.44),(0,.72)]   # a small stone pinnacle, or a lead one
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m;sl=t.g(EXT,'slate')
    def rb(tr,w,W,h,d,p,rz,mat='ext'):tr.B(W,h,d,p,mat,rz=rz) if w in(0,2) else tr.B(d,h,W,p,mat,rx=-rz)
    def cross(tr,gl,w,a,b,lo,hi,at,hood=1):   # a tall window with a stone cross in it, in a molded frame
        bar=tr.bar;c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;tr.sash(gl,w,a,b,lo,hi,at);yt=lo+H*.62
        if W>.95:bar(w,c,q,at,-.035,.10,H,.11)
        bar(w,c,yt,at,-.035,W,.09,.11)
        for u in(a-.075,b+.075):bar(w,u,q,at,.02,.15,H+.04,.07)
        for u in(a-.155,b+.155):bar(w,u,q+.04,at,.035,.05,H+.12,.10)
        bar(w,c,hi+.085,at,.025,W+.36,.17,.08);bar(w,c,hi+.19,at,.06,W+.44,.05,.15);bar(w,c,lo-.05,at,.06,W+.44,.10,.17)
    for w,a,b,lo,hi,at in wins:cross(t,glass,w,a,b,lo,hi,at)
    for r,w,a,b,lo,hi,_ in PLAN['win']:   # those in the towers bend with the wall
        if r in(3,4,13,14):
            q=-1 if r in(3,13) else 1;gl=[];y=U if r>9 else 0;cross(Trim(g,(EXT,100+10*r+w),GY),gl,w,a,b,lo+y,hi+y,(0,q*CX-HT-.14,CT+HT+.14,q*CX+HT+.14)[w]);glass.append(('r',r,*gl[0]))
    def gable(w,c,y,at,W,hh,o=.0,win=1):   # a stone dormer top: a steep gable between two pinnacles, a round shell or window in it
        n=6;hs=W/2
        for i in range(n):
            f=1-(i+.5)/n;bar(w,c,y+hh*(i+.5)/n,at,o-.13,2*hs*f+.02,hh/n+.004,.30)
        l=np.hypot(hs+.06,hh+.06);an=np.arctan2(hh+.06,hs+.06)
        for e in(-1,1):p=t.pt(w,c+e*(hs+.02)/2,y+hh/2+.03,at,o-.11);rb(t,w,l,.09,.40,p,-e*an);k=t.pt(w,c+e*(hs+.13),y-.02,at,o-.08);B(.20,.44,.20,(k[0],k[1]-.02,k[2]));B(.25,.06,.25,(k[0],k[1]+.21,k[2]));t.lathe(FIN,(k[0],k[1]+.23,k[2]),8)
        k=t.pt(w,c,y+hh+.02,at,o-.10);t.lathe(FIN,k,10);bar(w,c,y+.0,at,o-.06,W+.30,.08,.42)
        k=t.pt(w,c,y+hh*.33,at,o+.02);rr=min(.20,hs*.38)
        for i in range(10):
            a=i*pi/5+pi/10;q=t.pt(w,c+rr*np.sin(a)*(1 if w==2 else -1),y+hh*.33+rr*np.cos(a),at,o+.03);rb(t,w,.13,.05,.05,q,-a if w==2 else a)
        bar(w,c,y+hh*.33,at,o+.012,rr*1.3,rr*1.3,.02,'black');bar(w,c,y+hh*.33,at,o+.012,rr*1.75,rr*.75,.02,'black');bar(w,c,y+hh*.33,at,o+.012,rr*.75,rr*1.75,.02,'black')
    # wall dormers over the top windows of the middle part and over the wings
    for a,b in(P3[0],MID,P3[1]):
        for w,at in((2,ZF),(0,ZB)):gable(w,(a+b)/2,EC+.04,at,b-a+.34,1.55 if a!=MID[0] else 2.0,.10)
    def dorm(w,c,at,o_=0.):   # a whole stone dormer standing on the edge of a wing's roof
        y=EV+.02;bar(w,c,y+.62,at,-.50,1.10,1.30,1.24);bar(w,c,y+.60,at,.13,.62,.98,.02,'black');bar(w,c,y+.60,at,.15,.07,.98,.05);bar(w,c,y+.78,at,.15,.62,.07,.05)
        for e in(-1,1):bar(w,c+e*.37,y+.62,at,.14,.13,1.16,.09)
        gable(w,c,y+1.28,at,1.16,1.05,.14)
        for e in(-1,1):p=t.pt(w,c+e*.30,y+1.68,at,-1.05);an=np.arctan2(1.05,.60);L_=1.25;B(L_,.05,1.9,p,'slate',rz=-e*an) if w in(0,2) else B(1.9,.05,L_,p,'slate',rx=e*an)
    for q in(-1,1):dorm(0,q*6.40,ZB)
    dorm(3,-4.45,XW);dorm(1,-4.45,-XW);dorm(3,-1.25,XW);dorm(1,-.95,-XW)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.13,b+.13):bar(w,u,(lo+hi)/2,at,.05,.24,hi-lo,.12)
        bar(w,c,hi+.13,at,.06,b-a+.56,.26,.14);bar(w,c,hi+.29,at,.11,b-a+.72,.07,.26)
    # string courses and the deep cornice on little blocks; flat pilasters on the middle part
    SD=((2,ZF,-XC,XC,1),(0,ZB,-XW,XW,0),(3,XW,ZB,ZM,0),(1,-XW,ZB,ZM,0))
    for w,at,l0,l1,mid in SD:
        for y,h,e in((.10,.24,.07),(U-.30,.09,.05),(U-.14,.18,.08)):bar(w,(l0+l1)/2,y,at,e/2,l1-l0+(2*e if w==0 else e),h,e)
        E=EC if mid else EV;ys=[E] if w else [EV]
        for E in ys:
            if not mid:
                for y,h,e in((E-.44,.07,.05),(E-.16,.12,.16),(E-.05,.08,.24)):bar(w,(l0+l1)/2,y,at,e/2,l1-l0+(2*e if w==0 else e),h,e)
                n=round((l1-l0)/.34)
                for i in range(n):bar(w,l0+(l1-l0)*(i+.5)/n,E-.30,at,.06,.14,.17,.13)
    for w,at in((2,ZF),(0,ZB),(3,XC),(1,-XC)):   # the middle part's own cornice, all the way round
        l0,l1=(-XC,XC) if w in(0,2) else (ZB,ZF)
        for y,h,e in((U2-.28,.08,.05),(U2-.12,.16,.08),(EC-.44,.07,.05),(EC-.16,.12,.16),(EC-.05,.08,.24)):
            if y<EV and w!=2:continue
            bar(w,(l0+l1)/2,y,at,e/2,l1-l0+(2*e if w in(0,2) else 0),h,e)
        n=round((l1-l0)/.34)
        for i in range(n):bar(w,l0+(l1-l0)*(i+.5)/n,EC-.30,at,.06,.14,.17,.13)
    for x in(-1.72,1.72):
        for w,at,ys in((2,ZF,((.22,U-.36),(U,U2-.34),(U2,EC-.50))),(0,ZB,((.22,U-.36),(U,U2-.34),(U2,EC-.50)))):
            for y0,y1 in ys:bar(w,x,(y0+y1)/2,at,.03,.26,y1-y0,.06);bar(w,x,y0+.10,at,.05,.34,.20,.10);bar(w,x,y1-.10,at,.05,.36,.20,.11);bar(w,x,(y0+y1)/2,at,.07,.13,.13,.03,rz=0)
    # the round towers: foot, bands, a crown on stone brackets
    def arc(q,r0,r1,y0,y1,mat='ext',n=48):
        mm=t.m if mat=='ext' else t.g(EXT,mat)
        for i in range(n):spiral.wedge(mm,mat,q*CX,CT,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    for q in(-1,1):
        arc(q,RO-.05,RO+.10,GY,-.02);arc(q,RO-.05,RO+.07,-.02,.22)
        for y,h,e in((U-.30,.09,.05),(U-.14,.18,.08),(TT-.62,.10,.07),(TT-.20,.12,.24),(TT-.08,.10,.32)):arc(q,RO-.05,RO+e,y-h/2,y+h/2)
        for i in range(32):
            a=(i+.5)*pi/16
            for k in range(2):r=RO+.05+.05*k;B(.14,.14,.12+.10*k,(q*CX+r*np.cos(a),TT-.48+.14*k,CT+r*np.sin(a)),ry=pi/2-a)
        yt=TT+.02+(RO+.30)*TS;t.lathe([(0,-.30),(.17,-.28),(.09,0),(.19,.16),(.21,.28),(.09,.44),(.03,.56),(.018,1.7),(0,1.72)],(q*CX,yt,CT),12,'copper')
        for i in range(4):B(.62-.12*i,.09,.012,(q*CX+.02+(.62-.12*i)/2,yt+1.55-.095*i,CT),'copper')
        # small slate-roofed windows round the cone
        for a in(pi/2,pi/2-q*pi/2+q*pi*0):
            ry=pi/2-a;r=RO-.18;y=TT+.62;cs,sn=np.cos(a),np.sin(a);P=lambda o,v:(q*CX+(r+o)*cs,v,CT+(r+o)*sn);B(.66,1.0,1.0,P(-.42,y+.05),ry=ry);B(.38,.62,.03,P(.085,y+.10),'black',ry=ry);B(.05,.62,.05,P(.10,y+.10),ry=ry);B(.38,.05,.05,P(.10,y+.16),ry=ry)
            for i in range(5):f=1-(i+.5)/5;B(.80*f,.145,.24,P(.02,y+.62+.14*i),ry=ry)
            t.lathe(FIN,P(.02,y+1.24),8);B(.86,.07,.32,P(.0,y+.55),ry=ry)
    # chimneys as tall as little houses, with panels of slate
    def chim(x,z,y0,y1,w=1.05,d=.72):
        B(w,y1-y0,d,(x,(y0+y1)/2,z));[B(w+e,.10+.02*k,d+e,(x,y1-.02+.10*k,z)) for k,e in((0,.20),(1,.30))];B(w+.12,.09,d+.12,(x,y1-1.25,z));B(w+.12,.09,d+.12,(x,y1-.35,z))
        for s in(-1,1):B(.26,.52,.02,(x-.26,y1-.80,z+s*(d/2+.005)),'slate');B(.26,.52,.02,(x+.26,y1-.80,z+s*(d/2+.005)),'slate');B(.02,.52,.34,(x+s*(w/2+.005),y1-.80,z),'slate')
        for s in(-1,1):t.lathe([(0,0),(.14,0),(.11,.10),(.11,.34),(.14,.38),(0,.38)],(x+s*.26,y1+.12,z),10,'terra')
    zc=(ZB+ZM)/2;yr=EV+(ZM+OV-zc)*SW
    for q in(-1,1):B(XW+OV-(ZM+OV-zc)*SW/ES-XC+.2,.13,.16,(q*((XW+OV-(ZM+OV-zc)*SW/ES+XC)/2),yr+.03,zc),'copper');chim(q*5.05,zc-.9,yr-1.7,yr+1.35);k=q*(XW+OV-(ZM+OV-zc)*SW/ES);t.lathe([(0,0),(.10,0),(.05,.10),(.13,.24),(.13,.34),(.05,.46),(.02,.56),(.015,1.1),(0,1.12)],(k,yr+.06,zc),12,'copper')
    # the flat top: lead edges, an iron cresting, a lantern in the middle
    x,z0,z1=XC+OV-IC,ZB-OV+IC,ZF+OV-IC;yt=EC+IC*SC;B(2*x+.14,.14,z1-z0+.14,(0,yt,(z0+z1)/2),'slate');[B(2*x+.26,.10,.14,(0,yt+.05,z),'copper') for z in(z0,z1)];[B(.14,.10,z1-z0+.26,(s*x,yt+.05,(z0+z1)/2),'copper') for s in(-1,1)]
    for x_,z_ in((-x,z0),(x,z0),(-x,z1),(x,z1)):t.lathe([(0,0),(.12,0),(.06,.12),(.14,.28),(.15,.38),(.06,.52),(.02,.64),(.015,1.3),(0,1.32)],(x_,yt+.08,z_),12,'copper')
    def crest(p,q):
        p,q=np.array(p),np.array(q);l=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(l,.03,.03,(c[0],yt+.30,c[1]),'black',ry=ry);n=round(l/.26)
        for i in range(1,n):u=p+(q-p)*i/n;h=.42 if i%2 else .26;B(.022,h,.022,(u[0],yt+.08+h/2,u[1]),'black');i%2 and B(.09,.09,.016,(u[0],yt+.52,u[1]),'black',ry=ry,rz=pi/4)
    crest((-x,z0),(x,z0));crest((-x,z1),(x,z1));crest((-x,z0),(-x,z1));crest((x,z0),(x,z1))
    lz=(z0+z1)/2;O=lambda P,y,n=8,mat='ext':t.lathe(P,(0,y,lz),n,mat);O([(0,0),(1.22,0),(1.22,.30),(1.10,.36),(0,.36)],yt+.05)
    for i in range(8):
        a=(i+.5)*pi/4;px,pz=.95*np.sin(a),lz+.95*np.cos(a);t.lathe([(0,0),(.13,0),(.13,.10),(.09,.16),(.08,1.55),(.13,1.66),(.13,1.76),(0,1.76)],(px,yt+.41,pz),8)
        b=i*pi/4;B(.60,.14,.10,(.88*np.sin(b),yt+1.98,lz+.88*np.cos(b)),ry=b);B(.60,.07,.07,(.88*np.sin(b),yt+.85,lz+.88*np.cos(b)),ry=b)
    O([(0,0),(1.14,0),(1.22,.10),(1.22,.18),(0,.18)],yt+2.15);O([(0,0),(1.16,0),(1.06,.34),(.80,.66),(.46,.88),(.36,.98),(0,.98)],yt+2.32,16,'slate');O([(0,0),(.36,0),(.30,.08),(.26,.62),(.36,.70),(.36,.76),(0,.76)],yt+3.28,8);O([(0,0),(.40,0),(.26,.34),(.10,.58),(.05,.95),(.10,1.05),(.05,1.18),(.015,1.3),(.012,2.0),(0,2.02)],yt+4.02,12,'copper')
    # the front steps, the balcony on brackets, the garden terrace; rails of stone balusters
    BL=[(0,0),(.055,0),(.055,.05),(.032,.09),(.028,.15),(.060,.30),(.062,.36),(.040,.46),(.028,.54),(.050,.58),(.055,.62),(0,.62)]
    def balus(p,q,y):
        p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(l,.12,.18,(c[0],y+.06,c[1]),ry=ry);B(l,.10,.20,(c[0],y+.87,c[1]),ry=ry);B(l,.04,.26,(c[0],y+.94,c[1]),ry=ry);n=max(2,round(l/.21))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe([(r,v*1.14) for r,v in BL],(u[0],y+.115,u[1]),8)
    def post(x,z,y,ball=1):
        B(.28,.98,.28,(x,y+.49,z));B(.36,.07,.36,(x,y+1.0,z))
        if ball:t.lathe([(0,0),(.08,0),(.05,.05),(.14,.16),(.16,.25),(.12,.36),(0,.41)],(x,y+1.03,z),14)
    bz=6.25;B(3.70,.20,bz-ZF+.05,(0,U-.13,(ZF+bz)/2+.02));B(3.82,.08,bz-ZF+.12,(0,U-.06,(ZF+bz)/2+.03));zb=bz-.12
    for x in(-1.58,1.58):
        post(x,zb,U);balus((x,ZF+.02),(x,zb-.14),U)
        for k in range(4):B(.30,.17,1.05-.24*k,(x,U-.31-.17*k,ZF+(1.05-.24*k)/2))
    balus((-1.44,zb),(1.44,zb),U)
    B(4.10,.08,.34,(0,-.045,6.70));t.steps(-1.6,1.6,6.8,1,3)
    for q in(-1,1):post(q*1.84,6.66,0);balus((q*1.84,ZF+.05),(q*1.84,6.52),0);B(.44,-GY+.10,1.14,(q*1.84,GY/2+.05,7.38));t.lathe([(0,0),(.16,0),(.13,.04),(.05,.12),(.06,.18),(.22,.34),(.27,.50),(.32,.56),(.29,.58),(0,.52)],(q*1.84,.10,7.52),18)
    def hand(x,z,s):B(.045,.045,1.10,(x,.62,z+s*.50),'black',rx=s*.50);[B(.024,.92,.024,(x,.16-.155*i,z+s*(.06+.28*i)),'black') for i in range(4)];B(.05,.98,.05,(x,-.10,z+s*1.00),'black');t.lathe([(0,0),(.045,.01),(.055,.055),(.045,.10),(0,.11)],(x,.38,z+s*1.0),12,'black')
    for q in(-1,1):hand(q*1.50,6.82,1);hand(q*1.42,-8.52,-1)
    B(8.26,.08,.30,(0,-.045,-8.38));t.steps(-1.5,1.5,-8.5,-1,3)
    for q in(-1,1):balus((q*1.86,-8.36),(q*3.82,-8.36),0);balus((q*3.96,-8.22),(q*3.96,ZB-.05),0);post(q*1.72,-8.36,0);post(q*3.96,-8.36,0)
    for x,z,s in((-1.32,ZF,1),(1.32,ZF,1),(-1.32,ZB,-1),(1.32,ZB,-1)):   # iron lanterns
        zz=z+s*.24;B(.03,.03,.26,(x,2.62,z+s*.12),'black');t.lathe([(0,.24),(.02,.24),(.12,.12),(.12,.10),(0,.10)],(x,2.36,zz),6,'black');t.lathe([(0,.10),(.09,.10),(.065,-.14),(0,-.14)],(x,2.36,zz),6,'white');t.lathe([(0,-.14),(.08,-.14),(.03,-.20),(0,-.22)],(x,2.36,zz),6,'black')
COVE=[(0,-.24),(.014,-.24),(.014,-.20),(.032,-.185),(.032,-.135),(.080,-.085),(.080,-.05),(.125,-.05),(.125,0)]
RB=RD=GN=None
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    beam={'hall','lib','salon','land','main','top','three','guest','kitchen'};plain={'kitchen','powder','pantry','dress','mbath','gbath'}
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1 or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if i not in beam:vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:H_=.14 if i in plain else .24;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011);i in plain or put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                x=k
        if i in beam:   # an oak ceiling: big beams across, thin joists between them
            m=g((r,4),'white');wells=[(k['cx'],k['cz'],k['r1']+.12) for k in PLAN['stairs'] if k['a']==r and 'cx' in k];al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);n=max(2,round((a1-a0)/2.05))   # big beams run the short way
            def run(c,wd,ht,l0,l1,yy,cross):   # one piece, left out where the stair comes through
                S=[(l0,l1)]
                for cx,cz,R_ in wells:
                    u=(cx,cz) if al else (cz,cx);v=u if not cross else u[::-1];d=abs(c-v[0])
                    if d<R_+wd/2:k=np.sqrt(max(0,(R_+wd/2)**2-d*d));S=[(p,q_) for p0,q0 in S for p,q_ in((p0,min(q0,v[1]-k)),(max(p0,v[1]+k),q0)) if q_-p>.05]
                for p,q_ in S:
                    L_=q_-p;e=(p+q_)/2;ax=al!=cross;vic.bx(m,'white',wd if ax else L_,ht,L_ if ax else wd,(c,yy,e) if ax else (e,yy,c),r=.008,seg=.9)
            for k in range(1,n):run(a0+(a1-a0)*k/n,.20,.22,b0,b1,y+h-.19,False)
            nj=round((b1-b0)/.46)
            for k in range(nj):run(b0+(b1-b0)*(k+.5)/nj,.09,.08,a0,a1,y+h-.04,True)
            for w in range(4):
                al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;L_=(x1-x0) if al_ else (z1-z0);c=((x0+x1)/2 if al_ else (z0+z1)/2);k=g((r,w),'white');vic.bx(k,'white',L_ if al_ else .07,.16,.07 if al_ else L_,(c,y+h-.16,b+s*.035) if al_ else (b+s*.035,y+h-.16,c),r=.01,seg=.9)
    # a ledge between the two rows of shelves in the library
    x0,x1,z0,z1=RMS[1][2:6]
    for w,x,s in((3,x1,-1),(1,x0,1)):
        k=g((1,w),'white')
        for y,h,d in((2.80,.12,.56),(2.88,.05,.62)):
            for a,b in(((z0,-1.35),) if w==3 else ((-3.60,-1.80),)):vic.bx(k,'white',d,h,b-a-.01,(x+s*d/2,y,(a+b)/2))
REG=dict(n='French château',model='French château',style='French château',look=6,after='bohem',heat='rad()',tp="[('bt_wood','#6b4630')]",ent=['porch',0,6.2,0],
 note='In the 1500s, kings and nobles along the Loire river in France no longer needed castles for defense, but they still liked the look of towers. So they built country houses with round towers, tall roofs and very large windows. A winding stair in the middle of the house was something to show off to guests.',
 hs=dict(sky='sky2',r0=0,yr=1540,sz='Extra large',d='Pale stone, two round towers with pointed slate roofs, and a lantern on top. A grand stone stair winds up through the middle. There is a two-story library with rolling ladders, a round dining room, a round bedroom and a music gallery under the roof.'),
 lot="""n='French château',D=18.9,gy=.60,dx=10.8,px=0,front=(0,8.0),drive=(-1.5,1.4),ground='lawn',yard='chato',lab=16.4,letter='mblack',
  body=[(-8.74,8.74,-6.14,.74),(-4.24,4.24,.7,5.14),(-8.7,-4.2,.7,4.6),(4.2,8.7,.7,4.6),(-7.7,-5.2,4.5,5.4),(5.2,7.7,4.5,5.4)],flat=[(-2.0,2.0,5.1,6.8),(-4.1,4.1,-8.5,-6.1)],step=[(-1.6,1.6,6.75,7.7,-.02,-.60),(-1.5,1.5,-9.4,-8.45,-.60,-.02)],
  low=[(-2.1,-1.6,6.8,7.96,-.60,1.),(1.6,2.1,6.8,7.96,-.60,1.),(-2.0,-1.68,5.1,6.8,0,1.),(1.68,2.0,5.1,6.8,0,1.),(-4.1,-1.55,-8.52,-8.2,0,1.),(1.55,4.1,-8.52,-8.2,0,1.),(-4.1,-3.8,-8.5,-6.1,0,1.),(3.8,4.1,-8.5,-6.1,0,1.)],
  path=[(0,7.6),(0,6.2)],back=[(0,-10.0),(0,-8.1),(0,-6.4)],wstep=[(-1.7,1.7,6.7,7.85),(-1.6,1.6,-9.55,-8.4)],edge=[(-8.76,8.76,-6.16,.76),(-4.26,4.26,.7,5.16),(-8.9,-4.2,.7,5.0),(4.2,8.9,.7,5.0),(-7.7,-5.2,4.9,5.5),(5.2,7.7,4.9,5.5),(-2.05,2.05,5.1,6.85),(-4.15,4.15,-8.55,-6.1)],
  lamps=[(0,6.0,2.9,.9),(0,-6.7,2.6,.6)],park=[('car_classic',10.8,.6,'#3d4a63',pi*0,.0)],court=(-6.4,6.4,-14.8,-9.7)""",
 yard="('ca_org',-3.3,-7.0,0),('ca_org',3.3,-7.0,0),('bistro',-2.4,-7.2,0),('foch',-3.1,-7.2,-P/2),('foch',-1.7,-7.2,P/2)")
