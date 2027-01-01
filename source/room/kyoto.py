"""A Kyoto townhouse of the 1920s: a narrow front of wooden lattice, clay walls and grey tiles, a court garden in the middle, a veranda beside raked gravel. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
TAT=(.60,.56,.34);CED=(.46,.33,.21);STO=(.42,.41,.39);TIL=(.45,.47,.46);G=0;EXT=16;BLOCKS=True;WOOD='walnut';U=2.95;H1,H2=2.6,2.4;GY=-.35
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-4.2,4.2;OX=-5.86;ZS=7.5
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='kyoto',rail='walnut',midrail=False,ground=1,gy=GY,lot=[-1.5,-1.6,10,11.5],path=[3.05,0,8.4],foot=[-.6,-2,6.4,9.4],rooms=[
 R('entry','Entry with a stone floor',1.9,B_,2.92,6.4,STO,0),R('front','Front room',A,1.78,2.92,6.4,TAT,.6),R('living','Mat room by the garden',A,1.78,-.6,2.8,TAT,.5),R('hall','Hall along the court',1.9,B_,-3.62,2.8,CED,0),
 R('dining','Hearth room',A,.08,-7.2,-3.74,TAT,.5),R('kitchen','Kitchen',.2,B_,-7.2,-3.74,CED,-.5),R('passage','Back passage',A,B_,-8.34,-7.32,CED,pi/2),
 R('bath','Bathing room',A,-1.5,-10.9,-8.46,TIL,.4),R('wc','Toilet',-1.38,-.1,-10.9,-8.46,CED,0),R('mech','Storage closet',.02,1.7,-10.9,-8.46,STO,.3),R('laundry','Laundry',1.82,B_,-10.9,-8.46,CED,-.3),
 R('landing','Upstairs hall',1.9,B_,-3.62,4.18,CED,0,U,H2),R('main','Main bedroom',A,1.78,-.6,2.8,TAT,.5,U,H2),R('two','Second bedroom',-2.78,1.78,2.92,6.4,TAT,.4,U,H2),R('closet','Bedding closet',A,-2.9,2.92,6.4,CED,.2,U,H2),R('ubath','Upstairs bathroom',1.9,B_,4.3,6.4,TIL,-.4,U,H2),
 R('court','Court garden',A,1.76,-3.6,-.74,STO,.3,G,2.6),R('veranda','Garden veranda',OX,-4.34,-.74,6.54,CED,0,G,2.4),R('stoop','Front step',1.76,4.34,6.54,ZS,STO,.1,G,2.5)],
 win=[(1,2,-3.6,1.1,.42,2.08,6),(1,1,3.5,5.9,.42,2.08,3),(2,0,-3.9,-2.75,.30,2.08,2),(3,1,-3.2,-1.1,.30,2.08,3),(4,2,-3.9,-2.7,.30,2.08,2),(4,1,-6.6,-4.4,.42,2.08,3),(5,3,-6.7,-4.5,1.10,2.08,3),
  (7,0,-3.6,-2.1,1.10,2.0,2),(7,1,-10.1,-9.1,1.10,2.0,1),(8,0,-1.1,-.4,1.3,2.0,1),(10,3,-10.2,-9.2,1.10,2.0,1),(6,1,-8.2,-7.46,.95,2.0,1),
  (11,3,-2.9,1.3,.85,1.98,5),(11,1,-3.2,-1.3,.40,1.98,3),(12,0,-3.7,1.2,.40,1.98,6),(12,1,.2,2.2,.40,1.98,3),(13,2,-2.5,1.5,.62,1.98,5),(14,1,4.1,5.2,1.0,1.98,1),(15,2,2.4,3.8,.95,1.98,2)],
 doors=[(0,1,3.4,5.2,2.08),(0,3,2.1,3.1,2.08),(1,2,-3.2,.6,2.08),(2,3,.2,1.6,2.08),(3,5,2.2,3.1,2.08),(4,5,-6.4,-4.8,2.08),(5,6,1.0,1.9,2.08),(4,6,-1.4,-.5,2.08),(6,7,-2.7,-1.9,2.08),(6,8,-1.1,-.4,2.08),(6,9,.5,1.3,2.08),(6,10,2.5,3.4,2.08),
  (11,12,1.6,2.5,2.0),(11,13,3.05,3.95,2.0),(11,15,2.15,2.95,2.0),(12,14,-4.05,-3.15,2.0),
  (0,18,2.3,3.8,2.12),(2,16,-2.5,.9,2.08),(4,16,-2.4,-.4,2.08),(2,17,-.2,2.4,2.08)],
 out={16:(5,),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=3,b=11,x0=3.24,x1=4.2,z0=-1.50,z1=1.80,ax=1,s=-1,n=16,well=[3.24,4.2,-1.50,1.44],flip=1,sq=2)])
X=4.34;WX=1.76;ZF,ZM,ZW,ZC,ZB=6.54,-.74,-3.76,-3.6,-11.04;EV=5.52;SL=.42;ZR=2.9;RY=EV+(ZF-ZR)*SL;OV,OG=.85,.55;E2=2.78;R2=E2+X*SL;OB=.62
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    def full(w,a,b,at,y1,lo=True):
        if lo:W(w,3,a,b,GY,-.02,at);W(w,1,a,b,-.02,.42,at);W(w,0,a,b,.42,y1,at)
        else:W(w,0,a,b,lo or 2.6,y1,at)
    full(2,-X,X,ZF,EV);full(1,ZM,ZF,-X,EV);full(3,ZM,ZF,X,EV);full(0,-X,WX,ZM,EV)
    full(3,ZW,ZM,X,EV);full(1,ZC,ZM,WX,EV);W(1,0,ZW,ZC,3.4,EV,WX);W(0,0,WX,X,2.62,EV,ZW)
    full(2,-X,WX,ZC,E2);full(1,ZB,ZC,-X,E2);full(3,ZB,ZW,X,E2);full(0,-X,X,ZB,E2)
    # the garden wall that closes the court
    W(1,3,ZC,ZM,GY,-.02,-X);W(1,0,ZC,ZM,-.02,1.9,-X)
    # gables
    for w,x in((1,-X),(3,X)):W(w,0,ZM,ZF,EV,RY,x,[(0,RY-EV),(ZF-ZM,RY-EV),(ZF-ZR,0)])
    W(0,0,-X,X,E2,R2,ZB,[(0,R2-E2),(2*X,R2-E2),(X,0)]);W(2,0,-X,WX,E2,R2,ZC,[(0,R2-E2),(X+WX,R2-E2),(X+WX,WX*SL),(X,0)])
    h=np.hypot(1,SL);sl=s.slope
    # main roof: ridge along the street
    sl((-X-OG,RY,ZR),(1,0,0),2*(X+OG),(0,-SL,1),(ZF-ZR+OV)*h,(0,1,SL));L=(ZR-ZM)*h
    sl((-X-OG,RY,ZR),(1,0,0),X+OG+WX-.0,(0,-SL,-1),L+OV*h,(0,1,-SL));sl((WX,RY,ZR),(1,0,0),X-WX,(0,-SL,-1),L,(0,1,-SL));sl((X,RY,ZR),(1,0,0),OG,(0,-SL,-1),L,(0,1,-SL))
    # the stair wing behind it
    c=(WX+X)/2;hw=(X-WX)/2;ry=EV+hw*SL;zi=ZM+hw+.05
    for q in(1,-1):sl((c,ry,ZW-OB),(0,0,1),zi-ZW+OB,(q,-SL,0),(hw+.0)*h,(q*SL,1,0));sl((c+q*hw,EV,ZW-OB),(0,0,1),ZM-ZW+OB-(.0 if q>0 else OV),(q,-SL,0),.45*h,(q*SL,1,0))
    W(0,0,WX,X,EV,ry,ZW,[(0,ry-EV),(2*hw,ry-EV),(hw,0)])
    # the low roof behind the court
    sl((0,R2,ZB-OB),(0,0,1),ZC+.45-ZB+OB,(-1,-SL,0),(X+OB)*h,(-SL,1,0));sl((0,R2,ZB-OB),(0,0,1),ZC+.45-ZB+OB,(1,-SL,0),WX*h,(SL,1,0));sl((WX,R2-WX*SL,ZB-OB),(0,0,1),ZW-ZB+OB,(1,-SL,0),(X-WX+OB)*h,(SL,1,0))
    # small roofs: over the street front, over the veranda
    sl((-X-.35,3.16,ZF),(1,0,0),2*X+.70,(0,-SL,1),1.0*h,(0,1,SL));sl((-X,3.05,ZM-.45),(0,0,1),ZF-ZM+.45+.95,(-1,-.36,0),1.95*np.hypot(1,.36),(-.36,1,0))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SK='skin'
    def light(w,a,b,lo,hi,at,n):   # sliding lights: thin wooden bars over glass, a boarded foot
        for i in range(n):
            p=a+(b-a)*i/n;q=a+(b-a)*(i+1)/n;o=-.075 if i%2 else -.055;m=(lo+hi)/2;W=q-p
            for u in(p+.018,q-.018):bar(w,u,m,at,o,.036,hi-lo,.028)
            for y in(lo+.022,hi-.018):bar(w,(p+q)/2,y,at,o,W,.044 if y<m else .036,.028)
            for k in range(1,3):bar(w,p+W*k/3,m,at,o,.012,hi-lo,.018)
            for k in range(1,5):bar(w,(p+q)/2,lo+(hi-lo)*k/5,at,o,W,.012,.018)
    def slats(w,a,b,lo,hi,at,o=.055,p=.062,hd=True):   # the fine upright lattice of the street front
        for u in np.arange(a+.03,b-.01,p):bar(w,u,(lo+hi)/2,at,o,.026,hi-lo,.034)
        for y in(lo,(lo+hi)/2,hi) if hd else ():bar(w,(a+b)/2,y,at,o-.004,b-a+.06,.05,.055)
    for w,a,b,lo,hi,at in wins:
        n=max(1,round((b-a)/.72));glass.append((w,a,b,lo,hi,at-(.095 if w>1 else -.095)));light(w,a,b,lo,hi,at,n);c=(a+b)/2
        for u in(a-.035,b+.035):bar(w,u,(lo+hi)/2,at,.008,.07,hi-lo+.14,.05)
        for y,k in((hi+.035,.02),(lo-.03,.03)):bar(w,c,y,at,.012+k/2,b-a+.14,.07,.05+k)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.04,b+.04):bar(w,u,(lo+hi)/2+.02,at,.010,.08,hi-lo+.04,.05)
        bar(w,c,hi+.04,at,.012,b-a+.16,.08,.055)
    slats(2,-3.7,1.2,.36,2.14,ZF);slats(2,-2.56,1.56,U+.58,U+2.02,ZF,o=.045,p=.082,hd=True);slats(2,2.34,3.86,U+.92,U+2.02,ZF,o=.045,p=.082)
    # the timber frame shows between the clay panels
    P=.13
    def post(w,u,at,y0,y1):bar(w,u,(y0+y1)/2,at,.012,P,y1-y0,.06)
    def beam(w,a,b,at,y,h=.13):bar(w,(a+b)/2,y,at,.014,b-a,h,.062)
    for at,w in((ZF,2),(ZM,0)):
        for u in((-X+.065,-3.83,1.33,1.83,2.10,4.0,X-.065) if w==2 else (-X+.065,-2.62,1.10,WX-.065)):post(w,u,at,-.02,EV-.1)
        a,b=(-X,X) if w==2 else (-X,WX);beam(w,a,b,at,2.26);beam(w,a,b,at,2.78 if w==0 else 3.30);beam(w,a,b,at,EV-.16,.15);beam(w,a,b,at,.03,.12) if w==0 else [beam(w,p,q,at,.03,.12) for p,q in((a,2.25),(3.85,b))]
    for x,w in((-X,1),(X,3)):
        for u in(ZM+.065,2.86,ZF-.065,*((.95,4.7) if w==3 else (3.25,))):
            if not(w==1 and -.2<u<2.4):post(w,u,x,-.02,EV+(.0 if abs(u-2.86)>.1 else RY-EV-.25))
        beam(w,ZM,ZF,x,2.90 if w==3 else 3.16);beam(w,ZM,ZF,x,EV-.05,.16);bar(w,(ZM+ZF)/2,EV+.78,x,.014,3.1,.10,.05)
    for u in(ZW+.065,-1.5):post(3,u,X,-.02,EV-.1)
    beam(3,ZW,ZM,X,2.90);beam(3,ZW,ZM,X,EV-.15,.14);beam(3,-.02+ZM,ZF,X,.03,.12);beam(3,ZW,ZM,X,.03,.12)
    for u in(ZC-.0+.065,-3.32,-.98):post(1,u,WX,-.02,EV-.05)
    beam(1,ZC,ZM,WX,2.26);beam(1,ZC,ZM,WX,2.90);beam(1,ZC,ZM,WX,EV-.15,.14);beam(0,WX,X,ZW,EV-.05,.16);[post(0,u,ZW,4.0 if u<2 else 2.9,EV) for u in(WX+.065,X-.065)]
    for u in(-X+.065,-2.55,-.25,WX-.065):post(2,u,ZC,-.02,2.7)
    beam(2,-X,WX,ZC,2.26);beam(2,-X,WX,ZC,E2-.13,.13)
    for w,at,L in((1,-X,(ZB+.065,-9.0,-7.26,-6.75,-4.25,ZC-.065)),(3,X,(ZB+.065,-8.4,-7.0,-4.3))):
        for u in L:post(w,u,at,-.02,2.7)
        beam(w,ZB,ZC if w==1 else ZW,at,2.24);beam(w,ZB,ZC if w==1 else ZW,at,E2-.13,.13);beam(w,ZB,ZC if w==1 else ZW,at,.03,.12)
    for u in(-X+.065,-3.75,-1.44,-.03+.0,1.76,X-.065):post(0,u,ZB,-.02,2.7)
    beam(0,-X,X,ZB,2.24);beam(0,-X,X,ZB,E2-.13,.13);beam(0,-X,X,ZB,.03,.12)
    # rafters under the eaves, ridge tiles
    a=np.arctan(SL);r=lambda x,y,z,l,rx:B(.055,.075,l,(x,y,z),rx=rx)
    for x in np.arange(-X-.4,X+.45,.42):
        r(x,EV-(OV/2)*SL-.115,ZF+OV/2-.05,OV/np.cos(a),a);r(x,3.16-.5*SL-.10,ZF+.47,.92/np.cos(a),a)
        if x<WX-.05:r(x,EV-(OV/2)*SL-.115,ZM-OV/2+.05,OV/np.cos(a),-a)
    for z in np.arange(ZB-.45,ZC+.4,.42):
        for q in(1,-1):
            if q<0 or z<ZW-.05:B(OB/np.cos(a),.075,.055,(q*(X+OB/2-.04),E2-OB/2*SL-.115,z),rz=-q*a)
    def ridge(p,q,y,al):   # stacked ridge tiles with a rounded end cap
        L=q-p;c=(p+q)/2
        for w,h,dy in((.30,.07,.02),(.22,.10,.10),(.26,.05,.17)):B(L if al else w,h,w if al else L,(c,y+dy,ZR) if al else (al_x,y+dy,c),SKR)
        for e in(p,q):B(.10 if al else .30,.30,.30 if al else .10,(e,y+.10,ZR) if al else (al_x,y+.10,e),SKR)
    SKR='black';al_x=0;ridge(-X-OG,X+OG,RY,True);ridge(ZB-OB,ZC+.45,R2,False);al_x=(WX+X)/2;ridge(ZW-OB,ZM+.9,EV+(X-WX)/2*SL,False)
    # gable edge boards
    t.rakex(ZR,ZF-ZR+OV,RY,SL,-X-OG+.03,w=.17);[B(.05,.17,(L)/np.cos(a)+.05,(X+OG-.03,RY-L/2*SL-.07,ZR+q*L/2),rx=q*a) for q,L in((1,ZF-ZR+OV),(-1,ZR-ZM))]
    t.rake(0,X+OB,R2,SL,ZB-OB+.03,w=.17,q=-1)
    # the veranda: round posts on stones, a beam, boards on edge along the garden
    zs=(-.62,1.70,4.05,6.42)
    for z in zs:t.lathe([(0,0),(.062,0),(.055,2.36),(0,2.36)],(OX+.12,0,z),12);t.lathe([(0,GY),(.17,GY),(.15,-.10),(0,-.10)],(OX+.12,0,z),10,mat='stonef')
    B(.12,.15,ZF-ZM+.35,(OX+.12,2.40,(ZF+ZM)/2+.05));B(.05,.13,ZF-ZM,(OX+.03,-.065,(ZF+ZM)/2))
    for z in np.arange(ZM-.3,ZF+.85,.42):B(1.92*np.hypot(1,.36),.06,.045,(-X-.95,3.05-.95*.36-.09,z),rz=np.arctan(.36))
    for x in(OX+.35,-X-.35):B(.10,-GY-.13,.10,(x,(GY-.13)/2,ZF-.1))
    B(2.56,.31,.92,((WX+X)/2,-.02-.155,ZF+.48),'stonef')   # the solid front step
    # a long stepping stone up to the veranda, another at the door
    B(.42,.17,1.30,(OX-.24,GY+.085,1.1),'stonef');B(1.70,.17,.36,(3.05,GY+.085,ZS+.20),'stonef')
    # the court wall: tiles along its top, seen from both sides
    for q in(1,-1):B(.30,.035,ZM-ZC,(-X+.07+q*.13,1.97,(ZC+ZM)/2),'black',rz=-q*.42)
    B(.11,.08,ZM-ZC,(-X+.07,2.05,(ZC+ZM)/2),'black');B(.028,1.98,ZM-ZC-.01,(-X+.15,.95,(ZC+ZM)/2),SK)
    # a lamp bracket and a short cloth-curtain rod at the door
    bar(2,3.05,2.24,ZF,.12,1.5,.025,.025,'walnut')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];mat=n in('front','living','dining','main','two');X_=x1-x0;Z=z1-z0
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'walnut');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'walnut',p-x,.055 if mat else .09,.018,pt((x+p)/2,.0275 if mat else .045,.009),ry=ry)
                x=k
            if n in('wc','laundry','closet','bath','ubath'):continue
            T=(2.08 if h>2.5 else 2.0)+.098   # one long rail over every opening, a thin one under the ceiling, posts in the corners
            vic.bx(m,'walnut',hi-lo,.085,.026,pt((lo+hi)/2,T,.013),ry=ry);vic.bx(m,'walnut',hi-lo,.045,.022,pt((lo+hi)/2,h-.0225,.011),ry=ry)
            for u in(lo+.045,hi-.045):vic.bx(m,'walnut',.09,h,.016,pt(u,h/2,.008),ry=ry)
        if n in('stoop',):continue
        if mat or n in('hall','landing','passage'):   # boarded ceiling with thin battens
            m=g((r,4),'walnut')
            for u in np.arange(.45,(Z if X_>Z else Z)-.2,.45):vic.bx(m,'walnut',X_,.024,.028,((x0+x1)/2,y+h-.012,z0+u))
