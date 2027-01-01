"""A Moroccan courtyard house of the 1880s: plain earth-red walls to the street, and everything fine kept for the inside, round a tiled court open to the sky. Horseshoe arches, green eaves, a terrace on the roof. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
TER=(.55,.36,.25);TIL=(.62,.60,.52);STO=(.55,.48,.40);G=0;EXT=19;BLOCKS=True;WOOD='oak';U=3.7;H1,H2=3.3,2.9;GY=-.30
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-8.3,7.4;C1,C0=3.02,-3.02
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='riad',rail='oak',midrail=False,ground=1,gy=GY,lot=[0,0,12,11.5],path=[0,0,10.4],foot=[0,-.5,7.6,8.6],rooms=[
 R('entry','Entry',-1.6,1.6,3.14,ZF_,TIL,pi),R('sitting','Small sitting room',A,-1.72,3.14,ZF_,TER,.6),R('study','Study',1.72,B_,3.14,ZF_,TER,-.6),R('hall','Stair hall',3.14,5.0,C0,C1,TIL,0),
 R('mech','Pump and storage room',5.12,B_,.06,C1,STO,.3),R('laundry','Laundry and bathroom',5.12,B_,C0,-.06,TIL,-.3),R('kitchen','Kitchen',1.72,B_,ZB_,-3.14,TER,-.5),R('salon','Long salon',A,1.6,ZB_,-3.14,TIL,pi),R('dining','Dining room',A,-3.14,C0,C1,TER,pi/2),
 R('landing','Upstairs hall',3.14,5.0,C0,C1,TER,0,U,H2),R('gallery','Gallery over the court',A,B_,-4.5,-3.14,TER,pi/2,U,H2),R('main','Main bedroom',A,-2.0,ZB_,-4.62,TER,.5,U,H2),R('closet','Dressing closet',-1.88,-.2,ZB_,-4.62,TER,.2,U,H2),R('bath','Bath with a star ceiling',-.08,2.2,ZB_,-4.62,TIL,0,U,H2),
 R('two','Second bedroom',2.32,B_,ZB_,-4.62,TER,-.5,U,H2),R('guest','Third bedroom',A,-3.14,C0,C1,TER,.5,U,H2),R('shower','Upstairs bathroom',5.12,B_,C0,C1,TIL,-.3,U,H2),
 R('court','Tiled court',-3.0,3.0,-3.0,3.0,TIL,pi,G,3.3),R('terrace','Roof terrace',A,B_,3.16,ZF_,TER,.5,U,2.6),R('stoop','Front step',-1.7,1.7,7.54,8.5,STO,.1,G,3.0)],
 win=[(1,2,-4.9,-3.9,1.25,2.45,1),(1,1,4.8,5.8,1.85,2.55,1),(1,0,-2.75,-1.95,.75,2.55,1),(2,2,3.9,4.9,1.25,2.45,1),(2,3,4.8,5.8,1.85,2.55,1),(2,0,1.95,2.75,.75,2.55,1),
  (5,3,-1.95,-1.25,1.85,2.55,1),(6,0,3.9,5.1,1.85,2.55,1),(6,3,-6.4,-5.2,1.85,2.55,1),(6,2,1.95,2.75,1.1,2.55,1),(7,0,-5.6,-4.4,1.85,2.55,1),(7,0,-1.0,.2,1.85,2.55,1),(7,1,-6.4,-5.2,1.85,2.55,1),(7,2,-2.75,-1.95,.75,2.55,1),(8,3,-2.6,-1.7,.75,2.55,1),(8,3,1.7,2.6,.75,2.55,1),(8,1,-.5,.5,1.85,2.55,1),
  (9,1,-2.5,-1.6,.75,2.3,1),(9,1,-.45,.45,.75,2.3,1),(9,1,1.6,2.5,.75,2.3,1),(10,2,-2.5,-1.6,.75,2.3,1),(10,2,-.45,.45,.75,2.3,1),(10,2,1.6,2.5,.75,2.3,1),(10,1,-4.2,-3.4,1.8,2.4,1),(10,3,-4.2,-3.4,1.8,2.4,1),
  (11,0,-6.3,-5.2,1.8,2.4,1),(11,0,-3.6,-2.5,1.8,2.4,1),(11,1,-7.0,-5.9,1.8,2.4,1),(13,0,.7,1.4,1.8,2.4,1),(14,0,3.7,4.8,1.8,2.4,1),(14,3,-7.0,-5.9,1.8,2.4,1),(15,1,-.55,.55,1.8,2.4,1),(15,3,-2.5,-1.6,.75,2.3,1),(15,3,-.45,.45,.75,2.3,1),(15,3,1.6,2.5,.75,2.3,1),(15,2,-5.7,-4.5,.8,2.3,1),(16,3,-.4,.4,1.8,2.4,1),(16,2,5.6,6.4,1.3,2.2,1)],
 doors=[(0,1,4.7,5.7,2.3),(0,2,4.7,5.7,2.3),(0,17,-1.2,1.2,2.75),(0,19,-.7,.7,2.6),(1,8,-5.7,-4.6,2.3),(2,3,4.18,4.96,2.2),(3,4,1.5,2.3,2.1),(3,5,-2.4,-1.6,2.1),(3,6,4.18,4.96,2.2),(6,7,-6.6,-5.4,2.4),(7,8,-5.9,-4.5,2.5),(7,17,-1.5,1.5,2.8),(8,17,-.95,.95,2.75),
  (9,10,3.3,4.84,2.45),(9,16,-2.3,-1.5,2.1),(9,18,4.18,4.96,2.2),(10,11,-5.4,-4.5,2.2),(11,12,-6.0,-5.2,2.1),(10,13,.3,1.1,2.1),(10,14,4.3,5.2,2.2),(10,15,-5.7,-4.8,2.2)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=3,b=9,x0=3.14,x1=4.08,z0=-2.35,z1=2.30,ax=1,s=-1,n=20,well=[3.14,4.08,-2.35,2.0],mt='oak',rail=1,frame='oak')])
X=7.14;ZB,ZF=-8.44,7.54;Q=3.0;ZU=3.16;RY=U+H2+.30;RT=RY+.62;PT=U+1.02;ET=RY+.02;DADO=1.30
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    # to the street: bare walls the color of the earth, down to the ground
    W(2,0,-X,X,GY,PT,ZF);W(0,0,-X,X,GY,RT,ZB)
    for w,x in((1,-X),(3,X)):W(w,0,ZB,ZU,GY,RT,x);W(w,0,ZU,ZF,GY,PT,x)
    # the upper floor behind the terrace
    for a,b in((-X,-Q),(Q,X)):W(2,0,a,b,U-.02,RT,ZU)
    # round the court: tiles to shoulder height, then white plaster
    for w,a,b,at in((2,-Q,Q,-Q),(3,-Q,Q,-Q),(1,-Q,Q,Q)):W(w,3,a,b,-.02,DADO,at);W(w,1,a,b,DADO,ET,at)
    W(0,3,-Q,Q,-.02,DADO,Q);W(0,1,-Q,Q,DADO,PT,Q);W(3,1,Q,ZU,PT,RT,-Q);W(1,1,Q,ZU,PT,RT,Q)
    # the terrace's own low walls, seen from inside
    W(0,0,-A,A,0,0,0) if 0 else None
    W(0,0,A,B_,U-.02,PT,ZF_);W(3,0,ZU,ZF_,U-.02,PT,A);W(1,0,ZU,ZF_,U-.02,PT,B_);W(2,0,-Q,Q,U-.02,PT,ZU)
    # the flat roof behind its parapet
    I=.14
    for o,L,d in(((-X+I,RY,ZB+I),2*(X-I),-Q-ZB-I),((-X+I,RY,-Q),X-I-Q,Q+ZU-I),((Q,RY,-Q),X-I-Q,Q+ZU-I)):s.PL.append((EXT,20,o,(1,0,0),(0,0,1),L,d,(0,1,0),COL[0],[]))
    W(2,0,-X+I,X-I,RY,RT,ZB+I);W(3,0,ZB+I,ZU-I,RY,RT,-X+I);W(1,0,ZB+I,ZU-I,RY,RT,X-I)
    for a,b in((-X+I,-Q),(Q,X-I)):W(0,0,a,b,RY,RT,ZU-I)
    # green tiles along the eaves over the court, and over the front door
    SL=.55;h=np.hypot(1,SL);e=.62
    s.slope((-Q-.25,ET+.34,-Q-.25),(1,0,0),2*Q+.5,(0,-SL,1),(e+.25)*h,(0,1,SL),[(0,0),(2*Q+.5,0),(2*Q+.5-(e+.25),(e+.25)*h),(e+.25,(e+.25)*h)])
    for q in(-1,1):s.slope((q*(Q+.25),ET+.34,-Q-.25),(0,0,1),Q+.25+ZU,(-q,-SL,0),(e+.25)*h,(-q*SL,1,0),[(0,0),(Q+.25+ZU,0),(Q+.25+ZU,(e+.25)*h),(e+.25,(e+.25)*h)])
    s.slope((-1.75,3.86,ZF),(1,0,0),3.5,(0,-.6,1),.80,(0,1,.6))
def horse(a,b,y1,k=.10):   # the line of a horseshoe arch over a..b: it swells a little wider than the opening at its feet
    c=(a+b)/2;r=(b-a)/2;ys=y1-.06-r*1.08
    return lambda u:ys+1.08*r*np.sqrt(max(1-((u-c)/r)**2,0))
def feet(bx_,a,b,y1):   # the small ledges an arch stands on
    r=(b-a)/2;return y1-.06-r*1.08
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;STAR=[(.10,.30,.27),(.84,.80,.70),(.62,.24,.13),(.12,.20,.36),(.78,.56,.20)]
    def spand(w,a,b,y1,at,mat,o0=-.13,o1=.0,ft=1):
        f=horse(a,b,y1);al=w in(0,2);s=1 if w>1 else -1;r=(b-a)/2;q0,q1=at+s*o1,at+s*o0;m=g(EXT,mat);ys=y1-.06-1.08*r
        fill(m,mat,al,q0,q1,a,b,y1,f,11)
        for e in(a,b)[:2*ft]:B(*((.10,.07,abs(o1-o0)+.03) if al else (abs(o1-o0)+.03,.07,.10)),((e+(.05 if e==a else -.05),ys-.03,(q0+q1)/2) if al else ((q0+q1)/2,ys-.03,e+(.05 if e==a else -.05))),mat)
    def grille(w,a,b,lo,hi,at,o=.035):   # wooden screen of small turned bars before a street window
        n=max(4,round((b-a)/.115));k=max(5,round((hi-lo)/.115))
        for i in range(n+1):bar(w,a+(b-a)*i/n,(lo+hi)/2,at,o,.022,hi-lo,.022,'walnut')
        for j in range(k+1):bar(w,(a+b)/2,lo+(hi-lo)*j/k,at,o,b-a,.022,.022,'walnut')
        for i in range(n):
            for j in range(k):bar(w,a+(b-a)*(i+.5)/n,lo+(hi-lo)*(j+.5)/k,at,o,.044,.044,.016,'walnut',**(dict(rz=pi/4) if w in(0,2) else {}))
    court=lambda w,a,b,at:abs(abs(at)-Q)<.03 and abs((a+b)/2)<Q
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;cr=court(w,a,b,at);t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.02,b-.02):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,'oak')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,b-a,.045,.035,'oak')
        bar(w,c,(lo+hi)/2,at,-.07,.045,hi-lo,.035,'oak')
        if cr:
            spand(w,a,b,hi,at,'trenc',-.10,.0,0);W=b-a
            for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2+.03,at,.010,.10,hi-lo+.16,.032,'trenc')
            bar(w,c,hi+.06,at,.014,W+.20,.12,.040,'trenc');bar(w,c,lo-.03,at,.02,W+.24,.06,.08,'trenc')
            if lo>U or lo<1.0:   # turned rail across the foot of the window
                for y in(lo+.05,lo+.55):bar(w,c,y,at,.02,W,.035,.035,'oak')
                for u in np.linspace(a+.07,b-.07,7):bar(w,u,lo+.30,at,.02,.022,.48,.022,'oak')
        elif at>ZU+.1 or w==0 or w in(1,3):
            if lo<U:grille(w,a,b,lo,hi,at)
            else:
                for q in(-1,1):bar(w,c+q*((b-a)/2+(b-a)/4+.02),(lo+hi)/2,at,.022,(b-a)/2,hi-lo,.035,'walnut');[bar(w,c+q*((b-a)/2+(b-a)/4+.02),lo+(hi-lo)*(j+.5)/3,at,.042,(b-a)/2-.10,(hi-lo)/3-.10,.012,'walnut') for j in range(3)]
            bar(w,c,lo-.04,at,.03,b-a+.14,.06,.10);bar(w,c,hi+.05,at,.015,b-a+.16,.09,.06,'walnut')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.18,'stonef')
        if court(w,a,b,at):
            spand(w,a,b,hi,at,'trenc',-.10,.0);W=b-a
            for u in(a-.09,b+.09):bar(w,u,(DADO+hi)/2+.08,at,.026,.18,hi-DADO+.16,.064,'trenc')
            bar(w,c,hi+.14,at,.026,W+.36,.28,.064,'trenc')
            for i in range(max(6,round((W+.2)/.19))):   # a band of small stars over the arch
                n=max(6,round((W+.2)/.19));u=c-(W+.2)/2+(W+.2)*(i+.5)/n
                for rz in(0,pi/4):bar(w,u,hi+.15,at,.064,.085,.085,.014,'trenc',**(dict(rz=rz) if w in(0,2) else {}))
        elif at>ZF-.1:pass
        else:bar(w,c,hi+.05,at,.015,b-a+.2,.10,.05,'walnut');[bar(w,u,(lo+hi)/2,at,.012,.09,hi-lo,.05,'walnut') for u in(a-.045,b+.045)]
    # the front door: a tall frame of carved plaster and tile, green tiles above it on carved brackets
    z=ZF;a,b,hi=-.7,.7,2.6;spand(2,a,b,hi,z,'stonef',-.13,.05);sm=g(EXT,'stain')
    for u in(-1.16,1.16):bar(2,u,1.62,z,.05,.30,3.44,.10,'stonef')
    bar(2,0,3.24,z,.05,2.02,.20,.10,'stonef');bar(2,0,2.98,z,.03,2.02,.06,.07,'stonef')
    for u in(-1.0,1.0):bar(2,u*.86,1.50,z,.02,.28,2.96,.05,'stonef')
    def tri(p,c,zz):P=np.array([(x,y,zz) for x,y in p],float);k=len(P);F=np.array([[0,i,i+1] for i in range(1,k-1)]);F=F if np.cross(P[1]-P[0],P[2]-P[0])[2]>0 else F[:,::-1];sm.add('stain',P,F,np.zeros((k,2)),c,np.tile((0,0,1.),(k,1)))
    def star(x,y,r,c1,c2,zz,n=8):
        o=[(x+r*(1 if i%2==0 else .60)*np.cos(i*pi/n+pi/n*0),y+r*(1 if i%2==0 else .60)*np.sin(i*pi/n)) for i in range(2*n)];[tri([(x,y),o[i],o[(i+1)%(2*n)]],c1,zz) for i in range(2*n)];i_=[(x+r*.40*np.cos(i*2*pi/n),y+r*.40*np.sin(i*2*pi/n)) for i in range(n)];tri(i_,c2,zz+.002)
    for u in(-1.16,1.16):   # tiles on the two piers
        tri([(u-.105,.14),(u+.105,.14),(u+.105,3.0),(u-.105,3.0)],STAR[1],z+.102)
        for i in range(14):y=.24+i*.205;star(u,y,.098,STAR[(0,2,3)[i%3]],STAR[4],z+.104)
    tri([(-.98,3.03),(.98,3.03),(.98,3.12),(-.98,3.12)],STAR[0],z+.063) if 0 else None
    for i in range(9):star(-.92+.23*i,3.24,.088,STAR[(0,3)[i%2]],STAR[4],z+.104)
    for x in np.linspace(-1.55,1.55,9):B(.09,.10,.62,(x,3.50,z+.31),'walnut');B(.09,.16,.30,(x,3.38,z+.15),'walnut')
    B(3.4,.06,.70,(0,3.565,z+.35),'walnut') if 0 else B(3.46,.05,.72,(0,3.575,z+.36),'walnut');B(3.5,.10,.05,(0,3.44,z+.70),'walnut')
    for x in(-1.72,1.72):B(.06,.10,.80,(x,3.60,z+.36),'walnut',rx=.54)
    for q in(-1,1):   # lanterns on brackets
        x=q*1.62;B(.03,.03,.26,(x,2.42,z+.13),'black');B(.17,.03,.17,(x,2.33,z+.22),'black');B(.17,.03,.17,(x,2.02,z+.22),'black');B(.12,.05,.12,(x,2.37,z+.22),'black');B(.13,.28,.13,(x,2.175,z+.22),'brass')
        for a_ in(-1,1):
            for b_ in(-1,1):B(.018,.30,.018,(x+a_*.075,2.175,z+.22+b_*.075),'black')
    # stepped points along the top of the walls, a flat cap between them
    def crest(al,a,b,at,y,step=.86):
        L=b-a;n=max(1,round(L/step));B(*((L+.02,.07,.22) if al else (.22,.07,L+.02)),((a+b)/2,y+.03,at) if al else (at,y+.03,(a+b)/2))
        for i in range(n):
            u=a+L*(i+.5)/n
            for w_,h_,o in((.42,.14,.0),(.27,.13,.14),(.12,.12,.27)):B(*((w_,h_,.15) if al else (.15,h_,w_)),(u,y+.065+o+h_/2,at) if al else (at,y+.065+o+h_/2,u))
    crest(True,-X,X,ZF-.07,PT);crest(True,-X,X,ZB+.07,RT)
    for x in(-X+.07,X-.07):crest(False,ZU+.05,ZF-.2,x,PT);crest(False,ZB+.2,ZU-.0,x,RT)
    for a_,b_ in((-X+.1,-Q-.1),(Q+.1,X-.1)):crest(True,a_,b_,ZU-.07,RT)
    B(2*Q,.07,.24,(0,PT+.03,(Q+ZU)/2))
    # the court: a carved wooden frieze and brackets under the green eaves, a string course at the upper floor
    SL=.55
    for w,al,at,a_,b_ in((2,True,-Q,-Q,Q),(3,False,-Q,-Q,ZU),(1,False,Q,-Q,ZU)):
        s=1 if w in(2,3) else -1;c=(a_+b_)/2;L=b_-a_;bar(w,c,ET-.19,at,.025,L,.30,.05,'walnut');bar(w,c,ET-.36,at,.03,L,.05,.07,'walnut');bar(w,c,U-.12,at,.02,L,.14,.05,'walnut');bar(w,c,U-.22,at,.012,L,.04,.03,'trenc')
        n=round(L/.33)
        for i in range(n):
            u=a_+L*(i+.5)/n;bar(w,u,ET-.02,at,.31,.075,.09,.60,'walnut');bar(w,u,ET-.12,at,.16,.075,.10,.30,'walnut')
            for rz in(0,pi/4):bar(w,u,ET-.19,at,.054,.13,.13,.010,'oak',**(dict(rz=rz) if al else {}))
        bar(w,c,ET-.045,at,.60,L-(.0 if al else -.0)-(1.2 if al else .6)*0,.13,.04,'walnut')
    bar(0,0,U-.12,Q,.02,2*Q,.14,.05,'walnut')
    for w,at in((2,-Q),(3,-Q),(1,Q),(0,Q)):   # a black line and a white line close the tiles, cut at the openings
        cut=sorted((a-.0,b) for ww,a,b,lo,hi,p in list(wins)+list(doors) if ww==w and abs(p-at)<.03 and lo<DADO and abs((a+b)/2)<Q);u=-Q
        for a,b in cut+[(Q,Q)]:
            if a-u>.03:bar(w,(u+a)/2,DADO+.005,at,.008,a-u,.055,.035,'black')
            u=b
    # the fountain: an eight-pointed star of tile with a marble bowl in it
    def stp(r):return [(r*(1 if i%2==0 else .765)*np.cos(i*pi/8+pi/8),r*(1 if i%2==0 else .765)*np.sin(i*pi/8+pi/8)) for i in range(16)]
    def ringwall(m,mat,P,Qp,y0,y1,C=(1,1,1)):
        n=len(P);V=[];F=[];N=[]
        def quad(p):
            k=len(V);n_=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]));n_=n_/np.linalg.norm(n_);V.extend(p);N.extend([n_]*4);F.extend([[k,k+1,k+2],[k,k+2,k+3]])
        for i in range(n):
            a,b=P[i],P[(i+1)%n];c,d=Qp[i],Qp[(i+1)%n];quad([(b[0],y0,b[1]),(a[0],y0,a[1]),(a[0],y1,a[1]),(b[0],y1,b[1])]);quad([(a[0],y1,a[1]),(c[0],y1,c[1]),(d[0],y1,d[1]),(b[0],y1,b[1])]);quad([(c[0],y0+.06,c[1]),(d[0],y0+.06,d[1]),(d[0],y1,d[1]),(c[0],y1,c[1])])
        m.add(mat,np.array(V,float),np.array(F),np.zeros((len(V),2)),C,np.array(N,float))
    ringwall(g(EXT,'trenc'),'trenc',stp(1.02),stp(.86),0,.40);ringwall(g(EXT,'stonef'),'stonef',stp(1.12),stp(1.0),0,.07)
    P=stp(.88);V=[(0,.30,0)]+[(x,.30,z_) for x,z_ in P];sm.add('stain',np.array(V,float),np.array([[0,(i+1)%16+1,i+1] for i in range(16)]),np.zeros((17,2)),(.16,.44,.46),np.tile((0,1.,0),(17,1)))
    P=stp(1.026)
    for i in range(16):   # a zigzag of colored tile round the basin
        a_,b_=np.array(P[i]),np.array(P[(i+1)%16]);nn=np.array([(b_-a_)[1],0,-(b_-a_)[0]]);nn=nn/np.linalg.norm(nn);nn=nn if nn@np.array([a_[0]+b_[0],0,a_[1]+b_[1]])>0 else -nn
        for j in range(4):
            u0,u1=j/4,(j+1)/4;p0,p1=a_+(b_-a_)*u0,a_+(b_-a_)*u1;pm=(p0+p1)/2
            for pts,c in(([(p0,.09),(p1,.09),(pm,.355)],STAR[(0,3)[j%2]]),([(p1,.355),(p0,.355),(pm,.09)],STAR[1])):
                V=np.array([(p[0]+nn[0]*.004,y,p[1]+nn[2]*.004) for p,y in pts],float);F=np.array([[0,1,2]]);F=F if np.cross(V[1]-V[0],V[2]-V[0])@nn>0 else F[:,::-1];sm.add('stain',V,F,np.zeros((3,2)),c,np.tile(nn,(3,1)))
    t.lathe([(0,.28),(.16,.28),(.11,.34),(.07,.50),(.09,.62),(.07,.66),(0,.66)],(0,0,0),16,'white');t.lathe([(0,.64),(.10,.64),(.34,.74),(.40,.82),(.37,.82),(.30,.77),(0,.74)],(0,0,0),24,'white');t.lathe([(0,.72),(.03,.72),(.04,.80),(.02,.90),(0,.92)],(0,0,0),10,'white')
    V=[(0,.795,0)]+[(.35*np.cos(q),.795,.35*np.sin(q)) for q in np.arange(16)*pi/8];sm.add('stain',np.array(V,float),np.array([[0,(i+1)%16+1,i+1] for i in range(16)]),np.zeros((17,2)),(.20,.50,.52),np.tile((0,1.,0),(17,1)))
    # a fountain in the wall under the stair hall windows
    x=Q;bar(1,0,1.42,x,.03,1.70,2.86,.07,'trenc')
    B(.50,.12,1.50,(x-.27,.06,0),'trenc');B(.11,.40,1.50,(x-.475,.30,0),'trenc');[B(.40,.40,.11,(x-.23,.30,s_*.695),'trenc') for s_ in(-1,1)]   # the trough: hollow, with water in it
    B(.16,.05,1.58,(x-.485,.505,0),'stonef');[B(.41,.05,.17,(x-.20,.505,s_*.705),'stonef') for s_ in(-1,1)]
    V=np.array([(x-.42,.43,-.64),(x-.03,.43,-.64),(x-.03,.43,.64),(x-.42,.43,.64)],float);sm.add('stain',V,np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),(.30,.62,.64),np.tile((0,1.,0),(4,1)))
    from drain import grate,slot
    slot(B,x-.41,.462,.38,pi/2,.16);grate(t,B,x-.24,.121,.30,.05);grate(t,B,0,0,1.72,.10);grate(t,B,.42,.001,.10,.06);a_=pi/8+pi/16;[slot(B,.748*np.cos(q_),.345,.748*np.sin(q_),-pi/2-q_,.15) for q_ in(a_+pi/2,a_-pi/2)]
    def sx(p,c,xx):P=np.array([(xx,y,z_) for z_,y in p],float);k=len(P);F=np.array([[0,i,i+1] for i in range(1,k-1)]);F=F if np.cross(P[1]-P[0],P[2]-P[0])[0]<0 else F[:,::-1];sm.add('stain',P,F,np.zeros((k,2)),c,np.tile((-1.,0,0),(k,1)))
    q=np.linspace(0,pi,15);xx=x-.068;sx([(-.62,.55),(.62,.55),(.62,1.75)]+[(.62*np.cos(a),1.75+.66*np.sin(a)) for a in q[1:-1]]+[(-.62,1.75)],STAR[1],xx)
    for i in range(6):
        for j in range(8):
            z_=-.52+.208*i;y=.68+.208*j
            if y<1.75 or (z_/.62)**2+((y-1.75)/.66)**2<.74:
                r=.094;c1=STAR[(0,3,2)[(i+2*j)%3]];o=[(z_+r*(1 if k%2==0 else .62)*np.cos(k*pi/8),y+r*(1 if k%2==0 else .62)*np.sin(k*pi/8)) for k in range(16)];sx(o,c1,xx-.002);sx([(z_+r*.36*np.cos(k*pi/4),y+r*.36*np.sin(k*pi/4)) for k in range(8)],STAR[4],xx-.004)
    for s_ in(-1,1):t.lathe([(0,.55),(.05,.55),(.05,.62),(.035,.66),(.035,1.66),(.06,1.74),(.06,1.80),(0,1.80)],(x-.11,0,s_*.68),12,'white')
    B(.14,.04,.04,(x-.13,1.12,0),'brass');B(.03,.09,.03,(x-.20,1.08,0),'brass');B(.03,.03,.10,(x-.14,1.16,0),'brass')
    # the step at the street
    t.steps(-1.6,1.6,8.5,1,1,'stonef') if 0 else B(3.4,.28,.98,(0,-.02-.14,7.54+.48),'stonef');B(2.6,.13,.34,(0,GY+.065,8.5+.17),'stonef')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('entry','sitting','study','salon','dining','landing','gallery','main','two','guest')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'white');k_=g((r,w),'oak');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'white',p-x,.09,.016,pt((x+p)/2,.045,.008),ry=ry)
                x=k
            if good:   # a carved wooden band under the ceiling with a row of small diamonds
                vic.bx(k_,'oak',hi-lo,.20,.028,pt((lo+hi)/2,h-.10,.014),ry=ry);vic.bx(k_,'oak',hi-lo,.035,.055,pt((lo+hi)/2,h-.215,.027),ry=ry);N=max(3,round((hi-lo)/.30));w_=g((r,w),'walnut')
                for i in range(N):vic.bx(w_,'walnut',.10,.10,.010,pt(lo+(hi-lo)*(i+.5)/N,h-.10,.031),**(dict(rz=pi/4) if al else dict(rx=pi/4,ry=0) if 0 else dict(ry=ry)))
        if n in('salon','sitting','study','dining','main','two','guest'):   # beams across the ceiling
            m=g((r,4),'oak');Xr=x1-x0;Zr=z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(3,round(L/.62))
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;vic.bx(m,'oak',*((.10,.12,Zr) if al else (Xr,.12,.10)),((u,y+h-.06,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.06,u)))
        if n in('entry','bath'):   # a star of crossed slats
            m=g((r,4),'oak');cx,cz=(x0+x1)/2,(z0+z1)/2;S_=min(x1-x0,z1-z0)*.36
            for ry in(0,pi/4):
                for e in(-1,1):
                    c,s=np.cos(ry),np.sin(ry);vic.bx(m,'oak',2*S_,.05,.07,(cx+s*e*S_,y+h-.025,cz+c*e*S_),ry=ry);vic.bx(m,'oak',.07,.05,2*S_,(cx+c*e*S_,y+h-.025,cz-s*e*S_),ry=ry)
    W=[(0,'e',-.0)]
    for a_,b_,p,q_,hh in PLAN['doors']:   # arches in the openings that have no door
        if (a_,b_) not in((1,8),(7,8),(9,10),(0,1),(0,2)):continue
        ra,rb=RMS[a_],RMS[b_];y=Y0[a_];al=abs(ra[5]-rb[4])<.2 or abs(ra[4]-rb[5])<.2
        if al:zc=(ra[5]+rb[4])/2 if abs(ra[5]-rb[4])<.2 else (ra[4]+rb[5])/2
        else:zc=(ra[3]+rb[2])/2 if abs(ra[3]-rb[2])<.2 else (ra[2]+rb[3])/2
        f=horse(p,q_,y+hh);fill(g((a_,2 if al else 3),'white'),'white',al,zc+.085,zc-.085,p,q_,y+hh,f,11)
