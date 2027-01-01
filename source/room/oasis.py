"""An earthen house from a Sahara oasis, about 1800: it stands over a shaded lane, its rooms are stacked one above the other round a tall white hall, light falls through an opening in the roof, and the kitchen and the terraces are on top. Our own design in the manner of the oasis towns."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from arches import fill
GY=-.30;Y1,Y2,Y3=3.2,6.2,9.2;H0,H1=2.9,2.7;WOOD='oak#a8855a';DK='oak#7a5a38';PLM='oak#8f7048';RC='gloss#a8432c';WH='plast#f4ecdc';ER='plast#d8b384'
FLR=(.60,.52,.40);TER=(.58,.46,.34);WHT=(.80,.76,.68)
A,B_,ZB_,ZF_=-5.4,5.4,-5.3,6.0;L1=-1.35;M0,M1=-1.23,3.18;S0=3.3;ZK,Z0,Z1,ZL=-2.4,-2.28,2.28,2.42;HT=7.05   # left rooms end, the hall, the stair, the back rooms end, the hall, the lane begins; the hall's height
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=0,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
ROOMS=[R('entry','Entry hall',M0,M1,Z0,Z1,FLR,pi),R('stair','Stairs',S0,B_,ZB_,Z1,FLR,0),R('store','Storeroom and workshop',A,L1,Z0,Z1,FLR,pi/2),R('mech','Water and storage room',A,L1,ZB_,ZK,FLR,pi/2),R('bathg','Bathroom and laundry',M0,M1,ZB_,ZK,WHT,pi),
 R('hall','White hall',M0,M1,Z0,Z1,TER,pi/2,Y1,HT),R('alc','Raised alcove',A,L1,Z0,Z1,TER,-pi/2,Y1+.30,2.4),R('stair1','Stairs, second level',S0,B_,ZB_,Z1,TER,0,Y1,H1),R('main','Main bedroom',M0,M1,ZB_,ZK,TER,pi,Y1,H1),R('bathm','Main bathroom',A,L1,ZB_,ZK,WHT,-pi/2,Y1,H1),R('sit','Room over the lane',M0,B_,ZL,ZF_,TER,pi/2,Y1,H1),R('guest','Guest room',A,L1,ZL,ZF_,TER,pi/2,Y1,H1),
 R('stair2','Stairs, third level',S0,B_,ZB_,Z1,TER,0,Y2,H1),R('lib','Library',A,M1,ZB_,ZK,TER,pi/2,Y2,H1),R('gal','Loft over the hall',A,L1,Z0,Z1,TER,-pi/2,Y2,H1),R('three','Third bedroom',A,L1,ZL,ZF_,TER,pi,Y2,H1),R('bathu','Upstairs bathroom',M0,1.08,ZL,ZF_,WHT,pi,Y2,H1),R('two','Second bedroom',1.2,B_,ZL,ZF_,TER,pi,Y2,H1),
 R('stair3','Top of the stairs',S0,B_,ZB_,Z1,TER,pi,Y3,2.5),R('kitchen','Rooftop kitchen',A,M1,ZB_,ZK,TER,pi/2,Y3,2.5),
 R('lane','Shaded lane',A,B_,ZL,ZF_,FLR,pi/2,0,H0),R('tera','Small terrace',A,M0-.14,ZK+.14,Z1,TER,0,Y3,3.0),R('terb','Front terrace',A,B_,ZL,ZF_,TER,pi,Y3,3.0),R('back','Garden steps',.4,1.7,ZB_-1.04,ZB_-.14,FLR,pi,0,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['lane'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('entry','lane',.05,1.15,2.3),D_('entry','stair',.85,1.75,2.15),D_('entry','store',-.45,.45,2.1),D_('entry','bathg',-.95,-.10,2.1),D_('store','mech',-2.3,-1.5,2.1),D_('bathg','back',.60,1.50,2.15),
 D_('hall','stair1',-1.25,-.35,2.15),D_('hall','alc',Z0+.40,Z1-.40,2.45),D_('hall','main',.45,1.35,2.15),D_('hall','sit',.45,1.55,2.3),D_('main','bathm',-3.55,-2.70,2.1),D_('sit','guest',2.70,3.55,2.15),
 D_('stair2','lib',-5.10,-4.20,2.15),D_('stair2','two',3.42,4.30,2.15),D_('lib','gal',-3.9,-2.9,2.15),D_('gal','three',-3.9,-3.0,2.15),D_('three','bathu',2.70,3.50,2.1),D_('bathu','two',2.70,3.50,2.1),
 D_('stair3','kitchen',-5.10,-4.20,2.1),D_('stair3','terb',3.42,4.30,2.1),D_('kitchen','tera',-3.9,-2.8,2.15)]
FW=[(r,c,b) for r,c,b in(('guest',-4.3,.62),('guest',-2.4,.62),('sit',-.1,.62),('sit',1.5,.62),('sit',3.1,.62),('sit',4.6,.62))]
WIN=[W_('mech',0,-3.4,.6,1.85,2.45),W_('bathg',0,2.55,.6,1.75,2.4),W_('stair',0,4.75,.55,1.7,2.4),W_('main',0,.1,.7,.85,2.0),W_('main',0,2.0,.7,.85,2.0),W_('bathm',0,-3.4,.6,1.25,2.1),W_('stair1',0,4.75,.55,.95,1.95),W_('stair2',0,4.75,.55,.95,1.95),
 *[W_(r,2,c,b,.80,1.95) for r,c,b in FW],W_('three',2,-4.3,.62,.80,1.95),W_('three',2,-2.4,.62,.80,1.95),W_('bathu',2,-.1,.62,1.25,1.95),W_('two',2,2.3,.62,.80,1.95),W_('two',2,4.4,.62,.80,1.95),
 W_('lib',0,-4.0,.7,.85,2.0),W_('lib',0,-1.3,.7,.85,2.0),W_('lib',0,1.4,.7,.85,2.0),W_('kitchen',0,-3.6,.9,1.1,2.0),W_('kitchen',0,.9,.9,1.1,2.0),W_('stair3',0,4.75,.55,1.0,1.95),
 *[W_('hall',1,c,.55,6.25,6.80) for c in(-1.2,0,1.2)],*[W_('hall',2,c,.55,6.25,6.80) for c in(-.2,.975,2.15)]]
SF,ST=1.15,-3.30   # the flights: foot and head, one above the other
ST_=lambda a,b,n:dict(a=IX[a],b=IX[b],x0=4.40,x1=B_,z0=ST,z1=SF,ax=1,s=-1,n=n,well=[4.40,B_,ST,SF-.5],rail=1,stack=1,mt=WH,frame=WH,flip=1)
SKY=(.375,1.575,-.6,.6)   # the opening over the hall
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='oasis',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[.6,0,10],foot=[0,0,5.6,7],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('tera','terb',A,M0-.14,2.6)],over=[(IX['gal'],IX['hall'],-1.75,1.75,Y2+.95,Y2+2.25,1)],archd={(IX['hall'],IX['alc']):WH},bare=[],sky=[(IX['hall'],*SKY)],stairs=[ST_('stair','stair1',18),ST_('stair1','stair2',17),ST_('stair2','stair3',17)])
X=5.54;ZB,ZF=ZB_-.14,ZF_+.14;PT=Y3+1.08;TK_=Y3+2.72;PK=TK_+.42;TB=Y1+HT+.24;XH,XS=M0-.14,M1-.02;ZKF=ZK+.14;YA=2.86
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(2,0,-X,X,YA,PT,ZF);W(2,1,-X,X,GY,H0+.1,ZL);W(0,0,-X,X,GY,PK,ZB)
    for w,x,zt in((1,-X,ZKF),(3,X,ZL)):W(w,0,ZB,ZL,GY,PT,x);W(w,0,ZL,ZF,YA,PT,x);W(w,0,ZB,zt,PT,PK,x)
    # on the roof: the kitchen, the head of the stairs, the box of light over the hall
    W(2,1,-X,XH,Y3-.02,PK,ZKF);W(2,1,XH,XS,TB,PK,ZKF);W(2,1,XS,X,Y3-.02,PK,ZL);W(1,1,ZKF,ZL,TB,PK,XS);W(1,1,ZKF,ZL,Y3-.02,TB,XH);W(2,1,XH,XS,Y3-.02,TB,ZL)
    top=lambda x0,x1,z0,z1,h,hs=[]:s.PL.append((EXT,22,(x0,h,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],hs))
    top(-X,X,ZB,ZKF,TK_);top(XS,X,ZKF,ZL,TK_);top(XH,XS,ZKF,ZL,TB,[(SKY[0]-XH-.02,SKY[1]-XH+.02,SKY[2]-ZKF-.02,SKY[3]-ZKF+.02)])
    I=.20
    W(0,1,-X,X,Y3,PT,ZF-I);W(3,1,ZKF,ZF,Y3,PT,-X+I);W(1,1,ZL,ZF,Y3,PT,X-I)
    W(2,1,-X,X,TK_,PK,ZB+I);W(0,1,-X,XS+I,TK_,PK,ZKF-I);W(3,1,ZB,ZKF,TK_,PK,-X+I);W(1,1,ZB,ZL,TK_,PK,X-I);W(0,1,XS,X,TK_,PK,ZL-I);W(3,1,ZKF-I,ZL,TK_,PK,XS+I)
def horn(B,x,z,y,s=1.,m=WH):   # the white stepped points that stand on the corners of the roof
    for i,(w,h) in enumerate(((.44,.22),(.33,.20),(.22,.20),(.12,.20))):B(w*s,h*s,w*s,(x,y+sum((.22,.20,.20,.20)[:i])*s+h*s/2-.004,z),m)
def beams(gm,cyl,x0,x1,z0,z1,y,step=.62):   # trunks of date palm, with ribs of palm laid across them side by side
    al=(x1-x0)<=(z1-z0);a,b,p,q=(z0,z1,x0,x1) if al else (x0,x1,z0,z1);n=max(2,round((b-a)/step))
    for i in range(n):
        u=a+(b-a)*(i+.5)/n;cyl(PLM,((p-.02,y-.115,u),(q+.02,y-.115,u)) if al else ((u,y-.115,p-.02),(u,y-.115,q+.02)),.085)
    k=max(4,round((b-a)/.30))
    gm('bamboo',(q-p,.016,b-a) if al else (b-a,.016,q-p),((p+q)/2,y-.014,(a+b)/2) if al else ((a+b)/2,y-.014,(p+q)/2))
    for i in range(k):u=a+(b-a)*(i+.5)/k;gm(DK,(q-p,.014,.018) if al else (.018,.014,q-p),((p+q)/2,y-.026,u) if al else (u,y-.026,(p+q)/2))
def rod_(m,mat,a,b,r,n=10):   # a round trunk from a to b, with the rings the old leaves left
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);k=max(4,int(L/.16));P=[];F=[];U=[]
    for i in range(k+1):
        rr=r*(1.0+.09*(i%2))
        for j in range(n+1):q=2*pi*j/n;P.append(a+d*L*i/k+(u*cos(q)+v*sin(q))*rr);U.append((j/n*.5,i/k*L))
    for i in range(k):
        for j in range(n):s=i*(n+1)+j;F+=[(s,s+1,s+n+2),(s,s+n+2,s+n+1)]
    P=np.array(P);F=np.array(F);m.add(mat,P,F,np.array(U),(1,1,1),K.smooth(P,F) if hasattr(K,'smooth') else None)
BAND=[]
def outside(g,wins,doors,glass):
    BAND.clear()
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;cy=lambda mat,ab,r:rod_(g(EXT,mat),mat,*ab,r);gm=lambda mat,wh,c:B(*wh,c,mat)
    CR_='skin';CW='trenc'
    # the lane under the house: three round arches to the street, one at each end
    piers=((-X,-4.6),(-2.55,-1.55),(2.75,3.75),(4.95,X));AR=((-4.6,-2.55),(-1.55,2.75),(3.75,4.95))
    ZP=ZF   # house.py moves them out with the wall above them
    for a,b in piers:B(b-a,YA+.01-GY,.50,((a+b)/2,(YA+.01+GY)/2,ZF-.25),CR_)
    for a,b in AR:
        r=(b-a)/2;m=(a+b)/2;ys=YA-.10-min(r,1.05);k=min(r,1.05)/r;fill(g(EXT,CR_),CR_,True,ZP,ZF-.50,a,b,YA+.01,lambda x,m=m,r=r,ys=ys,k=k:ys+k*np.sqrt(max(r*r-(x-m)**2,0)),17)
        BAND.append((m,r,ys,k,a,b))   # late() lays a white band along each arch
    B(2*X-.28,.05,ZF-.14-ZL,(0,H0+.045,(ZL+ZF-.14)/2),WH);beams(gm,cy,-X+.14,X-.14,ZL,ZF-.14,H0+.02,.66)
    B(2*X,.03,.52,(0,-.017,ZF+.12),'limest#d9c49a')   # the edge of the lane's floor
    B(M0-.14-A,.02,.18,((A+M0-.14)/2,Y3-.012,(Z1+ZL)/2),'limest#d9b088')
    for x0,x1 in((-X+.14,-2.4),(3.0,X-.14)):B(x1-x0,.40,.46,((x0+x1)/2,.20,ZL+.23),ER);B(x1-x0,.05,.50,((x0+x1)/2,.415,ZL+.25),WH)   # benches in the shade
    # white top of the walls, stepped points at the corners, small triangles for air
    for w,a,b,at,y in((2,-X,X,ZF,PT),(1,ZKF,ZF,-X,PT),(3,ZL,ZF,X,PT),(0,-X,X,ZB,PK),(1,ZB,ZKF,-X,PK),(3,ZB,ZL,X,PK),(2,-X,XS,ZKF,PK),(2,XS,X,ZL,PK),(1,ZKF,ZL,XS,PK)):
        bar(w,(a+b)/2,y+.02,at,-.085,b-a+.03,.09,.26,WH)
    for w,a,b,at in((2,-X,X,ZF),(1,ZKF,ZF,-X),(3,ZL,ZF,X)):bar(w,(a+b)/2,PT-.30,at,.008,b-a,.62,.02,WH)
    bar(0,0,PK-.36,ZB,.008,2*X,.70,.02,WH)
    for x in(-X+.13,X-.13):horn(B,x,ZF-.13,PT+.06)
    horn(B,0,ZF-.13,PT+.06,.8)
    for x,z in((-X+.13,ZKF-.13),(-X+.13,ZB+.13),(X-.13,ZB+.13),(X-.13,ZL-.13),(XS+.13,ZL-.13)):horn(B,x,z,PK+.06,.85)
    bar(1,(ZKF+ZL)/2,TB,XH,-.10,ZL-ZKF+.02,.08,.26,WH);bar(2,(XH+XS)/2,TB,ZL,-.10,XS-XH+.02,.08,.26,WH)
    tri=lambda w,u,y,at:[bar(w,u,y+.045*i,at,.004,.20-.05*i,.046,.014,DK) for i in range(4)]
    for i in range(13):
        u=-4.8+.8*i;tri(2,u,Y3-.62,ZF)
        if not any(a-.2<u<b+.2 and lo<Y2-.4<hi for w,a,b,lo,hi,at in wins if w==2):tri(2,u,Y2-.10,ZF)
    # windows: small, deep, in white frames that rise to a point; a grille of palm ribs
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.015,b-.015):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,WOOD)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WOOD)
        if lo>Y1+6:   # the box of light
            for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.008,.10,hi-lo+.2,.03,WH)
            continue
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.012,.12,hi-lo+.24,.035,WH)
        bar(w,c,lo-.06,at,.03,W+.24,.12,.08,WH)
        for i in range(4):bar(w,c,hi+.05+.085*i,at,.012,(W+.24)*(1-.235*i),.088,.035,WH)
        for i in range(1,4):bar(w,a+W*i/4,(lo+hi)/2,at,-.02,.022,hi-lo,.022,PLM)
        n=max(3,round((hi-lo)/.16))
        for i in range(1,n):bar(w,c,lo+(hi-lo)*i/n,at,-.02,W,.022,.022,PLM)
    # doors of split palm trunk stand in white frames
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,'limest#d9c49a')
        for e in(-1,1):bar(w,c+e*(W/2+.08),(lo+hi)/2,at,.014,.16,hi-lo,.05,WH)
        for i in range(4):bar(w,c,hi+.05+.095*i,at,.014,(W+.32)*(1-.225*i),.098,.05,WH)
        bar(w,c,hi+.05,at,.045,W+.10,.05,.03,RC)
    # a spout for each terrace, a hoist to bring the shopping up to the kitchen
    for u in(-3.4,3.2):bar(2,u,Y3+.05,ZF,.30,.14,.05,.60,DK);[bar(2,u+e*.06,Y3+.09,ZF,.30,.022,.08,.60,DK) for e in(-1,1)]
    bar(0,-4.7,TK_+.02,ZB,.30,.14,.05,.60,DK);cy(DK,((-1.3,PK-.55,ZB-.02),(-1.3,PK-.55,ZB-.95)),.055);B(.05,.34,.16,(-1.3,PK-.78,ZB-.86),'black');B(.018,PK-1.0-.9,.018,(-1.3,(PK-.95+.75)/2,ZB-.80),'oak#c9b28a');B(.018,.55,.018,(-1.3,PK-.70,ZB-.92),'oak#c9b28a')
    # steps
    B(2*X,.272,.42,(0,GY+.136,ZF+.17),'limest#d9c49a');B(1.3,.26,.88,(1.05,-.02-.13,ZB-.44),'limest#d9c49a');B(1.3,.14,.32,(1.05,GY+.07,ZB-1.04),'limest#d9c49a');B(3.9,.14,.34,(.6,GY+.07,ZF+.53),'limest#d9c49a')
def late(g):   # called when the walls have their real thickness: the white bands round the street arches
    B=Trim(g,EXT,GY).B;z=ZF+.372
    for m,r,ys,k,a,b in BAND:
        n=21;P=[np.array((m+(r+.06)*cos(pi*i/n),ys+(k*r+.06)*sin(pi*i/n))) for i in range(n+1)]
        for p0,p1 in zip(P,P[1:]):d=p1-p0;c=(p0+p1)/2;B(np.linalg.norm(d)+.015,.12,.03,(c[0],c[1],z),WH,rz=np.arctan2(d[1],d[0]))
        for x in(a-.06,b+.06):B(.12,ys-.02,.03,(x,ys/2+.01,z),WH)
    z0,z1=ZL-.02,ZF-.12   # the arches at both ends of the lane, from the house to the back of the front piers
    for x,s in((-X,1),(X,-1)):
        a,b=z0+.42,z1-.30;m,r=(a+b)/2,(b-a)/2;ys=1.45;f=lambda z:ys+np.sqrt(max(r*r-(z-m)**2,0))*.86;y1=YA+.03
        for p,q in((z0,a),(b,z1)):B(.30,y1-GY,q-p,(x+s*.15,(y1+GY)/2,(p+q)/2),'skin')
        fill(g(EXT,'skin'),'skin',False,x,x+s*.30,a,b,y1,f,17);n=21;P=[np.array((m+(r+.06)*cos(pi*i/n),ys+(.86*r+.06)*sin(pi*i/n))) for i in range(n+1)]
        for p0,p1 in zip(P,P[1:]):d=p1-p0;c=(p0+p1)/2;B(.03,.12,np.linalg.norm(d)+.015,(x-s*.012,c[1],c[0]),WH,rx=-np.arctan2(d[1],d[0]))
        for q in(a-.06,b+.06):B(.03,ys-.02,.12,(x-s*.012,ys/2+.01,q),WH)
        B(.30,-GY-.004,z1-z0,(x+s*.138,GY/2-.002,(z0+z1)/2),'limest#d9c49a')
    for i in range(5):   # a wooden grate over the opening of the hall
        B(SKY[1]-SKY[0]+.1,.05,.05,((SKY[0]+SKY[1])/2,TB+.09,SKY[2]+1.2*i/4),PLM);B(.05,.05,1.3,(SKY[0]+1.2*i/4,TB+.05,0),PLM)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n in('entry','stair3','store','mech','alc','main','sit','guest','lib','gal','three','two','kitchen','hall'):
        r=IX[n];gm=lambda mat,wh,c,r=r:vic.bx(g((r,4),mat),mat,*wh,c);cy=lambda mat,ab,rr,r=r:rod_(g((r,4),mat),mat,*ab,rr);x0,x1,z0,z1=q(n);y=Y0[r]+HH[r]
        if n=='hall':   # trunks on both sides of the opening
            beams(gm,cy,x0,SKY[0]-.06,z0,z1,y);beams(gm,cy,SKY[1]+.06,x1,z0,z1,y);beams(gm,cy,SKY[0]-.06,SKY[1]+.06,z0,SKY[2]-.03,y);beams(gm,cy,SKY[0]-.06,SKY[1]+.06,SKY[3]+.03,z1,y)
            for x in(SKY[0]-.09,SKY[1]+.09):vic.bx(g((r,4),DK),DK,.10,.20,z1-z0,(x,y-.10,0))
            for z in(SKY[2]-.05,SKY[3]+.05):vic.bx(g((r,4),DK),DK,SKY[1]-SKY[0],.18,.09,((SKY[0]+SKY[1])/2,y-.09,z))
            for i in range(1,4):vic.bx(g((r,4),'black'),'black',SKY[1]-SKY[0],.02,.02,((SKY[0]+SKY[1])/2,y+.03,SKY[2]+1.2*i/4));vic.bx(g((r,4),'black'),'black',.02,.02,1.2,(SKY[0]+1.2*i/4,y+.03,0))
        else:beams(gm,cy,x0,x1,z0,z1,y)
    # the wide arch between the hall and its alcove, lined with a red band; the step up
    d=IX['hall'];a,b=Z0+.40,Z1-.40;xo=(M0+L1)/2;y1=Y1+2.45;m=(a+b)/2;r_=(b-a)/2;rise=1.02;f=lambda z:y1-rise+rise*np.sqrt(max(1-((z-m)/r_)**2,0));fill(g((d,1),WH),WH,False,xo+.075,xo-.075,a,b,y1+.01,f,25);N=27
    for i in range(N):
        q0,q1=pi*i/N,pi*(i+1)/N;p0,p1=[np.array((m+r_*cos(v),y1-rise+rise*sin(v))) for v in(q0,q1)];e=p1-p0;L=np.linalg.norm(e);o=np.array((e[1],-e[0]))/L
        for off,w_,mm in((.075,.05,RC),(.17,.03,RC)):c=(p0+p1)/2+o*off;vic.bx(g((d,1),mm),mm,.012,w_,L*(1+off/r_*.8)+.006,(M0+.020,c[1],c[0]),rx=-np.arctan2(e[1],e[0]))
    for z,s in((a,-1),(b,1)):
        for off,w_ in((.075,.05),(.17,.03)):vic.bx(g((d,1),RC),RC,.012,y1-rise-Y1,w_,(M0+.020,(y1-rise+Y1)/2,z+s*off))
    vic.bx(g((d,5),WH),WH,.16,.29,b-a,(xo+.02,Y1+.145,m))
    # plain bands of red ochre round the hall, one at the height of the doors, one high up; a line of steps between them
    for w,al,at,p,q_ in((0,1,Z0,M0,M1),(2,1,Z1,M0,M1),(1,0,M0,Z0,Z1),(3,0,M1,Z0,Z1)):
        s=1 if w<2 else -1;L=q_-p;c=(p+q_)/2;bx=lambda u,y,W,h,dd=.010:vic.bx(g((d,w),RC),RC,*((W,h,dd) if al else (dd,h,W)),(u,y,at+s*.004) if al else (at+s*.004,y,u))
        for y,h in((Y1+2.86,.05),(Y1+2.94,.02),(Y1+6.02,.05)):bx(c,y,L-.01,h)
        n=round(L/.30)
        for i in range(n):
            u=p+L*(i+.5)/n
            for j in range(3):bx(u,Y1+2.975+.045*j,(L/n)*(.72-.24*j),.046)
    # the parapet of the loft
    r=IX['gal'];y0=Y2+.95;vic.bx(g((r,3),DK),DK,.18,.06,3.6,(xo,y0,0));vic.bx(g((r,3),DK),DK,.16,.10,3.6,(xo,Y2+2.25,0));[vic.bx(g((r,3),PLM),PLM,.05,1.30,.05,(xo,y0+.65,z)) for z in(-1.72,-.6,.6,1.72)]
PV={'ext.0':(.80,.64,.44),'ext.1':(.93,.89,.80),'ext.2':(.86,.78,.62)}
REG=dict(n='Earthen oasis house',model='Earthen oasis house',style='Sahara oasis',look=20,after='cairo',heat='AC',tp="[('bt_wood',None)]",ent=['entry',.6,1.6,0],
 note='The house stands over its own piece of shaded lane. Inside, everything goes up: stores by the door, a tall white hall above them, bedrooms round its top, and the kitchen on the roof among the terraces. One opening in the roof lights the hall all the way down.',
 hs=dict(sky='sky2',yr=1800,sz='Medium',d='A tall house of sun-dried brick from an oasis town in the northern Sahara. The lane runs right under it, in the shade. Upstairs a white hall two stories high catches the light from an opening in the roof, and the kitchen and the terraces are at the very top.'),
 lot="""n='Earthen oasis house',D=16.6,gy=.30,dx=8.3,px=.6,front=(.6,7.6),drive=(-1.5,1.4),ground='desert',yard='oasis',lab=14.6,letter='mterra',
  body=[(-5.54,5.54,-5.80,2.42),(-5.54,-4.6,5.94,6.50),(-2.55,-1.55,5.94,6.50),(2.75,3.75,5.94,6.50),(4.95,5.54,5.94,6.50)],flat=[(-5.54,5.54,2.40,6.52),(.4,1.7,-6.70,-5.76)],step=[(-1.35,2.55,6.48,6.86,-.02,-.30),(.4,1.7,-7.02,-6.66,-.30,-.02)],low=[],
  path=[(.6,9.0),(.6,6.9)],back=[],wstep=[(-1.4,2.6,6.4,6.92)],edge=[(-5.56,5.56,-5.82,6.52),(-1.40,2.60,6.4,6.88),(.35,1.75,-7.06,-5.76)],
  lamps=[(-2.05,3.0,2.3,.6),(3.25,3.0,2.3,.6)],park=[]""",
 yard="('binga',6.1,-3.4,P/2),('binre',6.1,-2.6,P/2),('binco',6.1,-1.8,P/2),('gmetr',5.8,.6,P/2),('acout',-3.4,-6.2,P)")
