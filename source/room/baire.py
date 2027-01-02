"""A long patio house in Buenos Aires, Argentina, about 1900: three tall windows and a carved door to the street, rooms in a row along a patio with an iron gallery, a dining room right across the middle, kitchen and bath behind it round a second patio, a roof to walk on. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2,hypot
from ext import *
from arches import fill
G,T=0,4.65;H1,HM,HS=4.3,2.7,2.45;GY=-.30;WOOD='oak#5b3520';MB='limest#efe9dc';TR='gloss#f3ead6';IR='gloss#1f3a33';BLK='black';ZN='gloss#e9e2cf';DG='gloss#2c4a40'
PIN=(.58,.38,.22);TIL=(.72,.66,.56);STO=(.62,.60,.56);WHT=(.86,.84,.80)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-4.2,4.2;WR=.10;ZB_,ZF_=-11.1,12.0;SX0=3.10   # the row of rooms is this wide; the stair's own narrow room
ROOMS=[R('zag','Entry passage',2.02,B_,7.8,ZF_,TIL,pi),R('sala','Parlor to the street',A,1.90,7.8,ZF_,PIN,pi),R('main','Main bedroom',A,WR,4.2,7.68,PIN,pi/2),R('two','Second bedroom',A,WR,.80,4.08,PIN,pi/2),
 R('din','Dining room',A,B_,-3.20,.68,TIL,0),R('kit','Kitchen',A,WR,-6.70,-3.32,TIL,.4),R('bath','Bathroom',A,WR,-8.80,-6.82,WHT,-pi/2),R('lav','Laundry',A,WR,ZB_,-8.92,STO,-pi/2),R('stair','Stair to the roof',SX0,B_,ZB_,-3.32,STO,0),
 R('sup','Top of the stair',SX0,B_,ZB_,-3.32,STO,pi,T,HS),R('alti','Room on the roof',A,WR,-6.70,-3.32,PIN,0,T,HM),
 R('front','Doorstep',2.2,4.02,ZF_+.14,12.72,STO,0,G,3.0),R('gf','Gallery, front',.24,B_,6.30,7.66,TIL,pi),R('gr','Gallery, side',.24,1.60,.82,6.16,TIL,pi),R('pat','First patio',1.74,B_,.82,6.16,STO,pi,G,3.3),
 R('pat2','Second patio',.24,2.96,ZB_,-3.34,STO,0,G,3.3),R('bstep','Garden step',.5,2.3,-12.5,-11.24,STO,0,G,3.0),
 R('azf','Roof terrace, front',-4.06,4.06,7.80,11.82,TIL,0,T,3.0),R('azm','Roof terrace, middle',-4.06,-.04,.80,7.66,TIL,0,T,3.0),R('azb','Roof terrace, back',-4.06,4.06,-3.14,.66,TIL,0,T,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
c_=lambda q:(q[0]-q[1]/2,q[0]+q[1]/2);DH=2.70;FL0,FL1=2.86,3.50   # tall doors, each with its own small window above
FD=(3.11,1.44);CD=(3.11,1.44);DP=(2.98,1.50);D2=(1.45,1.44)
SD=((.95,1.0),);RD=(5.30,1.10),(2.45,1.10)   # parlor to gallery; the two bedrooms to the gallery
DOORS=[D_('zag','front',*c_(FD),DH),D_('zag','gf',*c_(CD),DH),D_('sala','zag',9.0,9.95,2.45),D_('sala','gf',*c_(SD[0]),DH),D_('sala','main',-.97,-.07,2.35),D_('main','two',-.97,-.07,2.35),D_('main','gr',*c_(RD[0]),DH),D_('two','gr',*c_(RD[1]),DH),D_('two','din',-.97,-.07,2.35),
 D_('din','gr',.42,1.42,DH),D_('din','pat',*c_(DP),DH),D_('din','pat2',*c_(D2),DH),D_('din','kit',-3.2,-2.3,2.35),D_('kit','pat2',-6.3,-5.4,2.35),D_('bath','pat2',-8.55,-7.72,2.2),D_('lav','pat2',-10.85,-9.95,2.2),D_('stair','pat2',-10.98,-10.14,2.05),
 D_('sup','azb',3.22,4.06,2.05),D_('alti','azb',-2.9,-2.02,2.1),D_('pat2','bstep',.94,1.86,2.1)]
TOP=[W_('zag',2,*FD,FL0,FL1),W_('zag',0,*CD,FL0,FL1),W_('sala',0,*SD[0],FL0,FL1),W_('main',3,*RD[0],FL0,FL1),W_('two',3,*RD[1],FL0,FL1),W_('din',2,.92,1.0,FL0,FL1),W_('din',2,*DP,FL0,FL1),W_('din',0,*D2,FL0,FL1)]
SW=(-3.20,-1.14,.92);STR=[W_('sala',2,x,1.06,.32,3.15) for x in SW]
WIN=STR+TOP+[W_('kit',3,-4.35,1.1,1.05,2.60),W_('bath',3,-7.25,.55,2.0,2.85),W_('lav',3,-9.45,.60,1.30,2.35),W_('alti',3,-5.1,1.2,.85,2.05),W_('alti',0,-2.0,1.3,.85,2.05),W_('sup',0,3.65,.60,.95,1.95)]
way=[D_('pat','gf',1.76,4.16,3.1),D_('pat','gr',.90,2.60,3.1),D_('pat','gr',2.66,4.38,3.1),D_('pat','gr',4.44,6.10,3.1),D_('gf','gr',.28,1.58,3.3),D_('azf','azm',-4.0,-.1,2.6),D_('azm','azb',-4.0,-.1,2.6)]
Z0S,Z1S=-10.08,-4.36
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='baire',sky=[],rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,8,14],path=[3.1,0,13.4],foot=[0,0,4.5,13],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},way=way,fix=(IX['pat2'],),bare=[],
 stairs=[dict(a=IX['stair'],b=IX['sup'],x0=SX0+.04,x1=B_,z0=Z0S,z1=Z1S,ax=1,s=1,n=26,well=[SX0,B_,Z0S+.40,Z1S],mt='limest',rail=1,frame='white#f4ecdc')])
X=4.34;ZB,ZF=ZB_-.14,ZF_+.14;PT=T+1.08;TM=T+HM+.34;TS=T+HS+.30
def face(PL,P,w=22,col=None):
    P=np.array(P,float);n=np.zeros(3)
    for a,b in zip(P,np.roll(P,-1,0)):n+=np.cross(a,b)
    n/=np.linalg.norm(n);n=n if n[1]>0 else -n;v=np.array([0,-1.,0]);v-=n*(v@n);v/=np.linalg.norm(v);u=np.cross(v,n);u=u if np.allclose(np.cross(u,v),-n,atol=1e-6) else -u
    a,b=P@u,P@v;o=P[0]+u*(a.min()-a[0])+v*(b.min()-b[0]);PL.append((EXT,w,tuple(o),tuple(u),tuple(v),float(np.ptp(a)),float(np.ptp(b)),tuple(n),col or (.60,.64,.62),[],[(float(p-a.min()),float(q-b.min())) for p,q in zip(a,b)]))
GA,GZ=1.74,6.10;YA,YB=4.02,3.46   # the gallery: its eave lines, its height at the wall and at the eave
CX_,CZ_=1.62,6.22   # the lines of its columns
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02;u=T-.02
    W(2,0,-X,X,GY,T+.30,ZF);W(0,0,-X,.24,GY,PT,ZB);W(0,0,.24,.94,GY,2.75,ZB-.30);W(0,0,1.86,2.96,GY,2.75,ZB-.30);W(0,0,.94,1.86,2.1,2.75,ZB-.30);W(0,0,.94,1.86,GY,-.02,ZB-.30);W(0,0,2.96,X,GY,TS,ZB);W(1,0,ZB,ZF,GY,PT,-X);W(3,0,ZB,ZF,GY,PT,X)
    W(3,1,.82,7.66,y,u,.24);W(0,1,.24,4.26,y,u,7.66);W(2,1,.24,4.26,y,u,.82);W(1,1,.82,7.66,y,PT,4.26)   # round the first patio
    W(3,1,-11.10,-3.34,y,u,.24);W(0,1,.24,2.96,y,u,-3.34);W(1,1,-11.10,-3.34,y,TS,2.96);W(2,1,.24,.94,y,2.75,-11.10);W(2,1,1.86,2.96,y,2.75,-11.10);W(2,1,.94,1.86,2.1,2.75,-11.10)   # the second patio
    W(1,1,7.66,ZF,T,PT,X-.24);W(1,1,-3.18,.82,T,PT,X-.24);W(3,1,-3.18,ZF,T,PT,-X+.24);W(3,1,ZB,-6.84,T,PT,-X+.24);W(2,1,-X,.24,T,PT,ZB+.24)   # the parapets seen from the roof
    W(2,1,-X,.24,T-.04,TM,-3.18);W(3,1,-6.84,-3.18,u,TM,.24);W(0,1,-X,.24,T,TM,-6.84);W(1,0,-6.84,-3.18,PT,TM,-X)   # the room on the roof
    W(2,1,2.96,X,T-.04,TS,-3.18);W(3,0,ZB,-3.18,PT,TS,X)   # the top of the stair
    s.PL.append((EXT,22,(-X+.24,T,ZB+.24),(1,0,0),(0,0,1),X,-6.84-ZB-.24,(0,1,0),(.62,.42,.34),[]))
    I=.14
    for x0,x1,z0,z1,yr,yt in((-X+I,.24-I,-6.84+I,-3.18-I,T+HM+.10,TM),(2.96+I,X-I,ZB+I,-3.18-I,T+HS+.10,TS)):s.PL.append((EXT,22,(x0,yr,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),(.62,.42,.34),[]));W(2,1,x0,x1,yr,yt,z0);W(0,1,x0,x1,yr,yt,z1);W(3,1,z0,z1,yr,yt,x0);W(1,1,z0,z1,yr,yt,x1)
    face(PL,[(.24,YA,7.66),(GA,YB,GZ),(GA,YB,.82),(.24,YA,.82)],23);face(PL,[(.24,YA,7.66),(4.26,YA,7.66),(4.26,YB,GZ),(GA,YB,GZ)],23)
def sheet_(m,mat,P,up):   # a flat sheet, seen from one side only
    P=np.array(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);P=P if (n[1]>0)==(up>0) else P[::-1];n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);k=len(P);m.add(mat,P,np.array([[0,i,i+1] for i in range(1,k-1)]),P[:,[0,2]],(1,1,1),np.repeat(n[None],k,0))
URN=[(0,0),(.11,0),(.11,.03),(.05,.07),(.05,.11),(.15,.22),(.17,.34),(.15,.42),(.12,.45),(.16,.48),(.16,.51),(.08,.55),(.04,.64),(0,.68)]
BAL=[(0,0),(.055,0),(.055,.05),(.03,.08),(.060,.22),(.052,.30),(.026,.47),(.045,.53),(.055,.56),(.055,.62),(0,.62)]
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def scroll(x,y,z,r,q0,q1,n=7,w=.014,mat=BLK,ax='z'):   # a strip of iron bent to an arc, in the plane facing you
        for i in range(n):
            v=q0+(q1-q0)*(i+.5)/n;L=abs(q1-q0)/n*r+.004
            if ax=='z':B(L,w,w,(x+r*cos(v),y+r*sin(v),z),mat,rz=v+pi/2)
            else:B(w,w,L,(x,y+r*sin(v),z+r*cos(v)),mat,rx=-(v+pi/2))
    # the street front: a plinth, five flat pilasters, a deep cornice, a balustrade with urns and a small crest
    f0,f1=c_(FD);bar(2,(-X+f0-.16)/2,.10,ZF,.02,f0-.16+X,.80,.05,TR);bar(2,(X+f1+.16)/2,.10,ZF,.02,X-f1-.16,.80,.05,TR);bar(2,(-X+f0-.16)/2,.52,ZF,.03,f0-.16+X,.05,.08,TR)
    PX=(-4.16,-2.17,-.11,2.06,4.16)
    for x in PX:
        W=.32;bar(2,x,(T-.46+.5)/2,ZF,.03,W,T-.46-.5,.06,TR);bar(2,x,.15,ZF,.045,W+.08,.88,.09,TR);bar(2,x,T-.44,ZF,.05,W+.10,.07,.11,TR);bar(2,x,T-.60,ZF,.04,W+.04,.04,.09,TR)
        for e in(-1,1):   # the curls of the capital
            t.lathe([(0,0),(.055,0),(.055,.05),(0,.05)],(x+e*.13,T-.545,ZF+.055),10,TR);B(.05,.05,.12,(x+e*.13,T-.52,ZF+.06),TR)
        bar(2,x,2.30,ZF,.062,.13,2.70,.012,'skin')
    for y,h,d in((T-.34,.10,.09),(T-.22,.14,.14),(T-.06,.13,.30),(T+.05,.10,.40),(T+.20,.22,.16)):bar(2,0,y,ZF,d/2-.01,2*X+(.02 if d>.2 else 0),h,d,TR)
    for i in range(26):B(.10,.10,.15,(-X+.18+i*(2*X-.36)/25,T-.145,ZF+.10),TR)
    zc=ZF-.13;yb,yt=T+.30,T+1.08;B(2*X,.08,.26,(0,yb+.04,zc),TR);B(2*X,.10,.28,(0,yt-.05,zc),TR);px=(-4.2,-2.17,-.11,2.06,4.2)
    for x in px:B(.30,yt-yb,.30,(x,(yt+yb)/2,zc),TR);B(.38,.07,.38,(x,yt+.035,zc),TR)
    for x in(px[0]+.02,px[1],px[3],px[4]-.02):t.lathe(URN,(x,yt+.07,zc),12,TR)
    for p,q in zip(px[:-1],px[1:]):
        p+=.18;q-=.18;n=round((q-p)/.20)
        for i in range(n):t.lathe(BAL,(p+(q-p)*(i+.5)/n,yb+.07,zc),7,TR)
    x=px[2];B(.90,.34,.22,(x,yt+.24,zc),TR);B(.58,.22,.22,(x,yt+.50,zc),TR);B(.66,.06,.28,(x,yt+.64,zc),TR);t.lathe(URN[:8],(x,yt+.67,zc),12,TR)   # the crest: a shell between two curls
    for i in range(7):v=pi*(i+.5)/7;B(.17,.045,.03,(x+.10*cos(v),yt+.34+.10*sin(v),zc+.125),TR,rz=v)
    for e in(-1,1):scroll(x+e*.33,yt+.22,zc+.12,.085,0,2*pi,12,.035,TR)
    # the front door: its little iron window above, a moulded frame, a curved hood with a garland, two lanterns, a marble step
    x,h=FD[0],FL1
    for e in(-1,1):bar(2,x+e*.84,h/2-.02,ZF,.04,.18,h+.04,.10,MB);bar(2,x+e*.84,.12,ZF,.06,.25,.30,.14,MB);bar(2,x+e*.84,h-.18,ZF,.11,.14,.34,.16,TR);bar(2,x+e*.84,h-.40,ZF,.08,.10,.12,.10,TR)
    bar(2,x,h+.09,ZF,.05,1.92,.18,.12,TR)
    N=14
    for i in range(N):   # the curved hood
        a=-1+2*i/N;b=-1+2*(i+1)/N;f=lambda u:h+.24+.30*(1-u*u);L=hypot((b-a)*.98,f(b)-f(a));B(L+.02,.09,.26,(x+(a+b)/2*.98,(f(a)+f(b))/2,ZF+.12),TR,rz=atan2(f(b)-f(a),(b-a)*.98))
    B(1.96,.07,.24,(x,h+.215,ZF+.11),TR);fill(g(EXT,'skin'),'skin',True,ZF+.03,ZF-.02,x-.94,x+.94,h+.24,lambda u:h+.25+.28*(1-((u-x)/.98)**2),12) if 0 else None
    for i in range(9):v=pi+pi*(i+.5)/9;B(.075,.06,.05,(x+.34*cos(v),h+.40+.09*sin(v),ZF+.03),TR,rz=.4)
    for xl in(2.06,4.16):
        B(.03,.03,.22,(xl,2.62,ZF+.15),BLK);B(.17,.03,.17,(xl,2.53,ZF+.25),BLK);B(.13,.24,.13,(xl,2.39,ZF+.25),'clear');B(.05,.15,.05,(xl,2.37,ZF+.25),'white#ffe2a0');[B(.013,.26,.013,(xl+i*.07,2.39,ZF+.25+j*.07),BLK) for i in(-1,1) for j in(-1,1)];B(.17,.02,.17,(xl,2.26,ZF+.25),BLK);B(.10,.06,.10,(xl,2.57,ZF+.25),BLK);t.lathe([(0,0),(.025,.02),(.01,.05),(0,.09)],(xl,2.60,ZF+.25),8,BLK)
    B(1.82,.28,.60,(3.11,-.16,ZF+.29),MB);B(1.82,.14,.32,(3.11,GY+.07,ZF+.74),MB)
    def glasswork(w,a,b,lo,hi,at):   # the small window over a door: a sun of iron bars
        W=b-a;c=(a+b)/2;al=w in(0,2);s_=1 if w in(2,3) else -1;pt=lambda u,y:(u,y,at-s_*.05) if al else (at-s_*.05,y,u)
        for q in(a+.03,b-.03):bar(w,q,(lo+hi)/2,at,-.07,.06,hi-lo,.06,DG)
        for y in(lo+.03,hi-.03):bar(w,c,y,at,-.07,W,.06,.06,DG)
        for i in range(1,8):
            v=pi*i/8;L=min((W/2-.05)/max(1e-3,abs(cos(v))),(hi-lo-.08)/max(1e-3,sin(v)))-.13;u=c+(.13+L/2)*cos(v);y=lo+.05+(.13+L/2)*sin(v)
            if al:B(L,.016,.016,pt(u,y),BLK,rz=v)
            else:B(.016,.016,L,pt(u,y),BLK,rx=-v)
        for i in range(6):
            v=pi*(i+.5)/6
            if al:B(.072,.018,.018,pt(c+.13*cos(v),lo+.05+.13*sin(v)),BLK,rz=v+pi/2)
            else:B(.018,.018,.072,pt(c+.13*cos(v),lo+.05+.13*sin(v)),BLK,rx=-(v+pi/2))
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;st=w==2 and at>ZF-.1;t.sash(glass,w,a,b,lo,hi,at,1)
        if abs(lo-FL0)<.01 and hi>3.4:glasswork(w,a,b,lo,hi,at);continue
        for q in(a+.03,b-.03,c):bar(w,q,(lo+hi)/2,at,-.07,.06,hi-lo,.045,DG)
        for y in(lo+.03,hi-.03)+((lo+(hi-lo)*.76,) if hi-lo>1.4 else ()):bar(w,c,y,at,-.07,W,.06,.045,DG)
        if not st:
            bar(w,c,lo-.04,at,.03,W+.20,.07,.12,MB);[bar(w,c+e*(W/2+.07),(lo+hi)/2,at,.012,.14,hi-lo,.045,TR) for e in(-1,1)];bar(w,c,hi+.07,at,.014,W+.28,.14,.05,TR)
            if at<T and hi<2.9 and lo>.8 and w!=0 and hi<T:
                for i in range(5):bar(w,a+W*(i+.5)/5,(lo+hi)/2,at,-.01,.016,hi-lo,.016,BLK)
            continue
        # a street window: moulded frame, hood on two brackets, every second one pointed; a little iron balcony at its foot
        for e in(-1,1):bar(2,c+e*(W/2+.09),(lo+hi)/2,at,.02,.18,hi-lo+.02,.07,TR);bar(2,c+e*(W/2+.10),hi-.02,at,.08,.11,.36,.14,TR)
        bar(2,c,hi+.10,at,.03,W+.36,.20,.08,TR);bar(2,c,hi+.23,at,.10,W+.52,.07,.24,TR)
        if abs(c-SW[1])<.1:
            for e in(-1,1):B(.84,.07,.22,(c+e*.39,hi+.41,ZF+.10),TR,rz=-e*.36)
            B(.9,.16,.03,(c,hi+.33,ZF+.02),'skin')
        else:
            for i in range(10):
                p,q=-1+.2*i,-1+.2*(i+1);f=lambda u:hi+.28+.24*(1-u*u);L=hypot((q-p)*.78,f(q)-f(p));B(L+.02,.07,.22,(c+(p+q)/2*.78,(f(p)+f(q))/2,ZF+.10),TR,rz=atan2(f(q)-f(p),(q-p)*.78))
        for e in(-1,1):scroll(c+e*.16,hi+.38,ZF+.05,.055,0,2*pi,10,.026,TR)
        d=.36;bar(2,c,lo-.07,at,d/2,W+.40,.12,d+.06,MB);bar(2,c,lo-.16,at,d/2-.05,W+.24,.08,d-.06,MB)
        for e in(-1,1):B(.12,.22,.22,(c+e*.42,lo-.30,ZF+.10),TR)
        zz=ZF+d-.02;y0=lo-.01;yr=1.02
        for y in(y0+.05,yr):bar(2,c,y,at,d-.02,W+.34,.022 if y<.6 else .035,.022 if y<.6 else .045,BLK);[B(.022,.022,d-.02,(c+e*(W/2+.16),y,ZF+(d-.02)/2),BLK) for e in(-1,1)]
        for i in range(11):x_=c-(W/2+.16)+(W+.32)*i/10;B(.014,yr-y0-.05,.014,(x_,(yr+y0)/2+.02,zz),BLK)
        for e in(-1,1):[B(.014,yr-y0-.05,.014,(c+e*(W/2+.16),(yr+y0)/2+.02,ZF+q),BLK) for q in(.08,.20)]
        for i in range(5):x_=c-(W/2+.16)+(W+.32)*(i+.5)/5;scroll(x_,.66,zz+.008,.085,0,2*pi,10,.013);scroll(x_,.66,zz+.008,.035,0,2*pi,7,.013)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.20,MB);tall=hi-lo>2.6;top=FL1 if tall else hi
        if tall:bar(w,c,hi+.08,at,-.07,W,.16,.10,DG)
        if w==2 and at>ZF-.1:continue
        for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+top)/2,at,.012,.14,top-lo,.045,TR)
        bar(w,c,top+.08,at,.016,W+.30,.16,.055,TR);bar(w,c,top+.18,at,.05,W+.40,.05,.12,TR) if tall else None
    # the iron gallery: slender cast columns with curled brackets, a fringe of cut zinc under the eave
    col=[(0,0),(.105,0),(.105,.09),(.075,.13),(.06,.40),(.066,.44),(.048,.50),(.040,1.9),(.046,1.94),(.040,1.98),(.036,2.72),(.055,2.78),(.066,2.86),(.050,2.90),(.085,3.02),(.085,3.06),(0,3.06)]
    for cx,cz in((CX_,.98),(CX_,2.63),(CX_,4.41),(CX_,CZ_),(4.18,CZ_)):t.lathe(col,(cx,0,cz),10,IR);B(.17,.03,.17,(cx,3.075,cz),IR);B(.22,.05,.22,(cx,.022,cz),MB)
    B(.07,.16,CZ_-.80,(CX_,3.17,(CZ_+.86)/2),IR);B(4.24-CX_,.16,.07,((4.24+CX_)/2,3.17,CZ_),IR)
    for cz,ds in((.98,(1,)),(2.63,(-1,1)),(4.41,(-1,1)),(CZ_,(-1,))):
        for d in ds:scroll(CX_,2.72,cz+d*.40,.36,pi/2 if d>0 else 0,pi if d>0 else pi/2,7,.02,IR,'x');scroll(CX_,2.93,cz+d*.15,.075,0,2*pi,9,.014,IR,'x')
    for cx,ds in((CX_,(1,)),(4.18,(-1,))):
        for d in ds:scroll(cx+d*.40,2.72,CZ_,.36,pi/2 if d>0 else 0,pi if d>0 else pi/2,7,.02,IR);scroll(cx+d*.15,2.93,CZ_,.075,0,2*pi,9,.014,IR)
    m=g(EXT,ZN);sheet_(m,ZN,[(.24,YA-.04,7.66),(GA,YB-.04,GZ),(GA,YB-.04,.82),(.24,YA-.04,.82)],-1);sheet_(m,ZN,[(.24,YA-.04,7.66),(4.26,YA-.04,7.66),(4.26,YB-.04,GZ),(GA,YB-.04,GZ)],-1)
    sl=atan2(YA-YB,GA-.24)
    for i in range(8):z=.95+i*.72;B(1.58,.09,.06,((.24+GA)/2,(YA+YB)/2-.10,z),IR,rz=-sl) if z<GZ-.1 else None
    for i in range(4):x_=2.3+i*.60;B(.06,.09,1.66,(x_,(YA+YB)/2-.10,(7.66+GZ)/2),IR,rx=-atan2(YA-YB,7.66-GZ))
    L=hypot(1.5,1.56);B(.06,.10,hypot(L,YA-YB),((.24+GA)/2,(YA+YB)/2-.10,(7.66+GZ)/2),IR,ry=atan2(.24-GA,7.66-GZ),rx=-atan2(YA-YB,L)) if 0 else None
    B(.05,.10,GZ-.80,(GA-.02,YB-.05,(GZ+.82)/2),ZN);B(4.28-GA,.10,.05,((4.28+GA)/2,YB-.05,GZ+.02),ZN)
    n=34
    for i in range(n):
        z=.86+(GZ-.9)*(i+.5)/n;h_=(.17,.24)[i%2];B(.014,h_,(GZ-.9)/n*.90,(GA-.01,YB-.10-h_/2,z),ZN);B(.014,.075,.075,(GA-.01,YB-.10-h_,z),ZN,rx=pi/4)
    n=17
    for i in range(n):
        x_=GA+(4.24-GA)*(i+.5)/n;h_=(.17,.24)[i%2];B((4.24-GA)/n*.90,h_,.014,(x_,YB-.10-h_/2,GZ+.01),ZN);B(.075,.075,.014,(x_,YB-.10-h_,GZ+.01),ZN,rz=pi/4)
    # mouldings round the patios under the edge of the roof
    for w,c,at,L in((3,4.24,.24,6.84),(0,2.25,7.66,4.02),(2,2.25,.82,4.02),(3,-7.2,.24,7.7),(0,1.6,-3.34,2.72)):bar(w,c,T-.07,at,.05,L,.11,.12,TR);bar(w,c,T-.20,at,.03,L,.06,.07,TR)
    # railings on the roof: iron, along every open edge
    def irail_(al,at,a,b,y=T):
        L=b-a;c=(a+b)/2;P=(lambda u,h:(u,y+h,at)) if al else (lambda u,h:(at,y+h,u))
        for h_,q in((.10,.022),(.86,.018),(1.08,.045)):B(*((L,q,.03 if q<.04 else .05) if al else (.03 if q<.04 else .05,q,L)),P(c,h_),BLK)
        n=max(2,round(L/1.5))
        for i in range(n+1):B(.04,1.10,.04,P(a+L*i/n,.55),BLK)
        n=round(L/.10)
        for i in range(1,n):B(.014,.96,.014,P(a+L*i/n,.58),BLK)
    irail_(False,.16,.90,7.60);irail_(True,7.74,.30,4.06);irail_(True,.74,.14,4.06);irail_(True,-3.26,.30,2.90)
    for al,at,a,b in((False,.14,.82,7.66),(True,7.73,.05,4.26),(True,.74,.05,4.26),(True,-3.25,.24,2.96)):B(*((b-a,.045,.24) if al else (.24,.045,b-a)),((a+b)/2,T+.012,at) if al else (at,T+.012,(a+b)/2),MB)
    # copings; the tops of the two little roof rooms; the water tank's low stand is part of the yard
    for a,b in((ZB-.04,-6.84),(-3.18,ZF-.3)):B(.34,.07,b-a,(-X+.12,PT+.02,(a+b)/2),TR)
    B(.34,.07,ZF-.3+3.18,(X-.12,PT+.02,(ZF-.3-3.18)/2),TR);B(X+.24,.07,.34,((.24-X)/2,PT+.02,ZB+.12),TR);B(2.72,.08,.26,(1.60,2.77,ZB+.07),TR)
    for x0,x1,z0,z1,y in((-X,.24,-6.84,-3.18,TM),(2.96,X,ZB,-3.18,TS)):
        for w_,d_,c in((x1-x0+.14,.22,((x0+x1)/2,y+.02,z0+.06)),(x1-x0+.14,.22,((x0+x1)/2,y+.02,z1-.06)),(.22,z1-z0,(x0+.06,y+.02,(z0+z1)/2)),(.22,z1-z0,(x1-.06,y+.02,(z0+z1)/2))):B(w_,.07,d_,c,TR)
        bar(2,(x0+x1)/2,y-.16,z1,.03,x1-x0,.07,.07,TR)
    B(.42,1.15,.56,(-X+.21,TM+.50,-5.27),TR);B(.52,.09,.66,(-X+.21,TM+1.08,-5.27),TR);[t.lathe([(0,0),(.085,0),(.075,.30),(.095,.32),(.095,.36),(.06,.36),(.06,.30),(0,.30)],(-X+.21,TM+1.12,-5.27+e*.15),12,'terra#a5583a') for e in(-1,1)]   # the range's flue runs up inside the thick party wall
    # floors: right up to the walls, a border of dark tiles round the patio, drains
    for a,b,c,d in((1.66,1.76,.80,6.2),(1.60,4.26,6.14,6.32)):B(b-a,.012,d-c,((a+b)/2,.003,(c+d)/2),MB)
    for a,b,c,d in((.16,.26,.74,7.70),(.16,4.28,.72,.84),(.16,4.28,7.62,7.72),(4.16,4.28,.74,7.70),(.16,3.04,-3.38,-3.30),(.16,.26,-11.2,-3.3),(2.92,3.04,-11.2,-3.3),(.16,3.04,-11.24,-11.06)):B(b-a,.03,d-c,((a+b)/2,-.019,(c+d)/2),'limest#8f8a80')
    x0,x1,z0,z1=1.80,4.14,.88,6.02
    for a,b,c,d in((x0,x1,z0,z0+.18),(x0,x1,z1-.18,z1),(x0,x0+.18,z0,z1),(x1-.18,x1,z0,z1)):B(b-a,.010,d-c,((a+b)/2,.005,(c+d)/2),'limest#8c4a38')
    from drain import grate
    grate(t,B,3.9,.005,5.6,.11);grate(t,B,1.6,.005,-7.6,.10)
    for a,b,z in((-4.06,-.04,7.73),(-4.06,-.04,.73)):B(b-a,.012,.16,((a+b)/2,T+.003,z),'limest#9c5236')
    # the garden side: two iron posts and an arch over the way out
    for e in(-1,1):B(.09,2.75,.10,(1.4+e*.55,1.37,ZB-.02),TR)
    bar(0,1.4,2.18,ZB,.03,1.28,.14,.08,TR);B(1.8,.28,1.24,(1.4,-.16,-11.87),MB);B(1.7,.14,.32,(1.4,GY+.07,-12.64),MB)
def side(i,j):
    a,b=ROOMS[i][2:6],ROOMS[j][2:6];d=[abs(a[2]-b[3]),abs(a[0]-b[1]),abs(b[2]-a[3]),abs(b[0]-a[1])];return int(np.argmin(d))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n,za,zb in(('din',0,0),('kit',0,0),('lav',0,0),('bath',0,0),('stair',0,Z0S+.40),('stair',Z1S,0),('alti',0,0),('sup',0,0)):   # shallow brick vaults between iron beams (none across the stair's opening)
        r=IX[n];x0,x1,z0,z1=q(n);z0,z1=za or z0,zb or z1;y=Y0[r]+HH[r];al=(x1-x0)>=(z1-z0);a,b=(x0,x1) if al else (z0,z1);k=max(2,round((b-a)/.72));p=(b-a)/k;m=g((r,4),'brickt');mi=g((r,4),'black#2b2f30');S_=6;rz_=.085
        for i in range(k):
            for j in range(S_):
                u0,u1=-1+2*j/S_,-1+2*(j+1)/S_;f=lambda u:y-.10+rz_*(1-u*u);uc=a+p*(i+.5)+(u0+u1)/4*p;L=hypot(p/S_,f(u1)-f(u0));v=atan2(f(u1)-f(u0),p/S_);yy=(f(u0)+f(u1))/2+.008
                vic.bx(m,'brickt',*((L+.004,.016,z1-z0) if al else (x1-x0,.016,L+.004)),(uc,yy,(z0+z1)/2) if al else ((x0+x1)/2,yy,uc),**(dict(rz=v) if al else dict(rx=-v)))
        for i in range(k+1):
            u=min(max(a+p*i,a+.03),b-.03);vic.bx(mi,'black#2b2f30',*((.075,.014,z1-z0) if al else (x1-x0,.014,.075)),(u,y-.128,(z0+z1)/2) if al else ((x0+x1)/2,y-.128,u));vic.bx(mi,'black#2b2f30',*((.02,.06,z1-z0) if al else (x1-x0,.06,.02)),(u,y-.095,(z0+z1)/2) if al else ((x0+x1)/2,y-.095,u))
    for n in('sala','main','two','zag'):   # a plaster rose in the middle of the ceiling, and a band round it
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];m=g((r,4),'white#f6f0e2');cx,cz=(x0+x1)/2,(z0+z1)/2;R_=.52 if n=='sala' else .36 if n!='zag' else .26
        o=K.M();from_=K.lathe([(0,0),(R_*.30,0),(R_*.34,.035),(R_*.55,.02),(R_*.62,.05),(R_*.86,.03),(R_*.92,.055),(R_,.06)][::-1],28) if 0 else None
        for i in range(24):v=2*pi*i/24;vic.bx(m,'white#f6f0e2',R_*.22,.024,R_*.17,(cx+R_*.84*cos(v),y-.012,cz-R_*.84*sin(v)),ry=v);vic.bx(m,'white#f6f0e2',R_*.34,.032,R_*.09,(cx+R_*.48*cos(v),y-.016,cz-R_*.48*sin(v)),ry=v)
        for i in range(12):v=2*pi*(i+.5)/12;vic.bx(m,'white#f6f0e2',R_*.16,.045,R_*.10,(cx+R_*.20*cos(v),y-.022,cz-R_*.20*sin(v)),ry=v)
        e=.34
        for a,b,c,d in((x0+e,x1-e,z0+e,z0+e+.05),(x0+e,x1-e,z1-e-.05,z1-e),(x0+e,x0+e+.05,z0+e,z1-e),(x1-e-.05,x1-e,z0+e,z1-e)):vic.bx(m,'white#f6f0e2',b-a,.022,d-c,((a+b)/2,y-.011,(c+d)/2))
PV={'ext.0':(.90,.80,.60),'ext.1':(.92,.86,.76),'ext.2':(.66,.42,.30),'ext.3':(.62,.66,.64),'skin':(.90,.80,.60),'ext':(.94,.90,.80)}
REG=dict(n='Buenos Aires patio house',model='Long patio house, Buenos Aires',style='Buenos Aires patio house',look=7,after='haban',heat='AC',tp="[('bt_wood',None)]",ent=['zag',3.1,11.0,0],
 note='The rooms stand in a row, one behind the other, and every one of them opens onto the patio. People in Argentina call it a sausage house, because the rooms hang together like links.',
 hs=dict(sky='sky2',yr=1900,sz='Large',d='A narrow, very long house in Buenos Aires, Argentina. A carved door leads through a tiled passage into a patio with an iron gallery. The parlor and the bedrooms stand in a row beside it, the dining room lies right across the middle, and behind it are the kitchen, the bath and a second patio. A stair climbs to a flat roof with a room of its own.'),
 lot="""n='Buenos Aires patio house',D=20.9,gy=.30,dx=6.3,px=3.11,front=(3.11,13.2),drive=(1.5,1.4),ground='lawn',yard='baire',lab=13.0,letter='mblack',
  body=[(-4.34,4.34,-11.24,12.14)],flat=[(2.2,4.02,12.1,12.74),(.5,2.3,-12.5,-11.2)],step=[(2.2,4.02,12.72,13.04,-.16,-.30),(.55,2.25,-12.8,-12.48,-.16,-.30)],low=[],
  path=[(3.11,14.2),(3.11,13.0)],back=[(1.4,-13.6),(1.4,-12.6)],wstep=[(2.2,4.02,12.72,13.08),(.55,2.25,-12.84,-12.48)],edge=[(-4.36,4.36,-11.26,12.16),(2.2,4.02,12.1,13.04),(.5,2.3,-12.8,-11.2)],
  lamps=[(2.06,12.39,2.3,.6),(4.16,12.39,2.3,.6)],park=[('car_classic',6.3,0.0,'#4f7f8c',0,.0)]""",
 yard="('binga',-6.0,11.0,0),('binre',-6.8,11.0,0),('binco',-7.6,11.0,0)")
def late(t):   # the patio's garden wall is as thick as the house: its coping and the threshold of its gate
    vic.bx(t(EXT,TR),TR,2.72,.09,.58,(1.60,2.795,ZB_-.22));vic.bx(t(EXT,MB),MB,.92,.02,.46,(1.40,-.006,ZB_-.22))
    for x in(.925,1.875):vic.bx(t(EXT,'trenc'),'trenc',.04,2.12,.40,(x,1.06,ZB_-.22))
    vic.bx(t(EXT,'trenc'),'trenc',.92,.04,.40,(1.40,2.118,ZB_-.22))
