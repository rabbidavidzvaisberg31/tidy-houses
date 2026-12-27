"""A motor yacht: a white ship of three decks with a dark blue hull, thirty-five meters long, moored at the pier. Our own design, no make."""
import numpy as np,make as K,vic
from math import pi
from ext import *
TEK=(.60,.46,.30);WAL=(.42,.32,.24);MAR=(.70,.68,.64);STL=(.48,.49,.50);G=0;U=2.66;V=-2.52;H0,HU,HL=2.4,2.3,2.28;GY=-2.35;EXT=20;WOOD='white'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
Q0,Q1=-6.2,-2.72;ZL=3.56
PLAN=dict(H=H0,tx=.07,u0=.73,hdri='je_gray_park',style='yach',rail='steel',ground=1,gy=GY,lot=[-1.9,0,18.5,5.0],path=[-4.4,0,6],foot=[-1.9,0,17.7,3.8],rooms=[
 R('hall','Entrance hall',Q0,Q1,-2.5,2.5,WAL,0),R('living','Saloon',1.02,9.6,-2.5,2.5,WAL,pi/2),R('galley','Galley',-2.6,.9,-2.5,2.5,MAR,.0),R('main','Owner’s cabin',-11.0,-6.32,-2.5,2.5,WAL,-pi/2),R('bath','Owner’s bathroom',-13.4,-11.12,.06,2.1,MAR,-pi/2),R('closet','Dressing room',-13.4,-11.12,-2.1,-.06,WAL,-pi/2),
 R('below','Lower hall',Q0,Q1,-ZL,ZL,WAL,0,V,HL),R('two','Guest cabin',-10.6,-6.32,.06,ZL,WAL,-pi/2,V,HL),R('bath2','Guest bathroom',-12.8,-10.72,.06,2.9,MAR,-pi/2,V,HL),R('three','Bunk cabin',-10.6,-6.32,-ZL,-.06,WAL,-pi/2,V,HL),R('bath3','Small bathroom',-12.8,-10.72,-2.9,-.06,MAR,-pi/2,V,HL),
 R('gym','Gym and spa',-2.6,2.0,-ZL,ZL,TEK,pi/2,V,HL),R('mech','Engine room',2.12,9.2,-ZL,ZL,STL,pi/2,V,HL),
 R('landing','Upper hall',Q0,Q1,-2.3,2.3,WAL,0,U,HU),R('bridge','Bridge',-10.2,-6.32,-2.3,2.3,WAL,pi/2,U,HU),R('sky','Sky lounge',-2.6,4.2,-2.3,2.3,WAL,pi/2,U,HU),
 R('walk','Side deck',-14.6,9.74,2.64,3.62,TEK,pi/2),R('walk2','Far side deck',-14.6,9.74,-3.62,-2.64,TEK,pi/2),R('fore','Bow deck',-16.6,-13.54,-2.52,2.52,TEK,pi/2),R('aft','Back deck',9.74,15.4,-3.62,3.62,TEK,-pi/2),R('sun','Sun deck',4.34,10.9,-3.5,3.5,TEK,-pi/2,U,HU)],
 win=[(1,0,1.6,4.0,.55,2.0,3),(1,0,4.6,7.0,.55,2.0,3),(1,0,7.6,9.2,.55,2.0,2),(1,2,1.6,4.0,.55,2.0,3),(1,2,4.6,7.0,.55,2.0,3),(1,2,7.6,9.2,.55,2.0,2),(2,0,-1.9,.3,1.12,1.95,2),(2,2,-1.9,.3,1.0,2.0,2),(0,0,-5.0,-3.9,.9,2.0,1),
  (3,0,-10.4,-7.2,.75,1.9,3),(3,2,-10.4,-7.2,.75,1.9,3),(4,2,-12.6,-11.9,1.3,1.85,1),
  (7,2,-9.9,-9.1,1.0,1.5,1),(7,2,-8.3,-7.5,1.0,1.5,1),(9,0,-9.9,-9.1,1.0,1.5,1),(9,0,-8.3,-7.5,1.0,1.5,1),(6,2,-5.0,-4.2,1.0,1.5,1),(11,2,-1.6,-.8,1.0,1.5,1),(11,2,.3,1.1,1.0,1.5,1),(11,0,-1.6,-.8,1.0,1.5,1),(11,0,.3,1.1,1.0,1.5,1),(12,2,4.0,4.8,1.2,1.6,1),(12,0,4.0,4.8,1.2,1.6,1),
  (14,1,-2.0,2.0,.95,1.9,4),(14,0,-9.7,-7.4,.95,1.9,2),(14,2,-9.7,-7.4,.95,1.9,2),(13,2,-4.9,-3.4,.9,1.9,1),(15,0,-2.0,3.4,.7,1.9,5),(15,2,-2.0,3.4,.7,1.9,5)],
 doors=[(0,3,1.64,2.40,2.08),(0,2,1.64,2.40,2.08),(2,1,-1.1,1.1,2.12),(3,4,.70,1.45,2.05),(3,5,-1.45,-.70,2.05),(6,7,2.0,2.76,2.05),(6,9,-2.76,-2.0,2.05),(7,8,1.0,1.75,2.05),(9,10,-1.75,-1.0,2.05),(6,11,2.0,2.76,2.05),(11,12,-.45,.45,2.05),
  (13,14,1.40,2.14,2.05),(13,15,1.40,2.14,2.05),(0,16,-4.95,-3.85,2.08),(1,19,-1.7,1.7,2.12),(15,20,-1.7,1.7,2.08)],
 out={16:(5,),17:(5,),18:(5,),19:(5,),20:(5,)},way=[(16,19,2.66,3.6,2.2),(17,19,-3.6,-2.66,2.2),(16,18,-14.58,-13.56,2.2),(17,18,-14.58,-13.56,2.2)],bare=[],sky=[],
 stairs=[dict(a=0,b=13,x0=Q0,x1=-5.30,z0=-1.55,z1=1.60,ax=1,s=-1,n=13,well=[Q0,-5.30,-1.55,1.22],rail=1,flip=0,mt='oak',frame='oak'),dict(a=6,b=0,x0=-3.62,x1=Q1,z0=-1.55,z1=1.60,ax=1,s=-1,n=13,well=[-3.62,Q1,-1.55,1.22],rail=1,flip=1,mt='oak',frame='oak')])
HW=3.70;BOT=-3.85;WL=-2.62;XB,XS,XT=-13.6,15.6,-19.6   # half width; keel; waterline; where the bow begins; stern; tip
N_=7
def edge_(u,top):   # the outline of the bow, u from 0 (full width) to 1 (the tip)
    L=(XB-XT) if top else (XB-XT-2.5);p=1.9 if top else 1.45;return XB-L*u,HW*(1-u**p)*(1 if top or u>.01 else 1)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    # superstructure: main deck, then the upper deck, the bow end of each a little narrower
    zm,zu,zf=2.64,2.44,2.24;e1,e2=U-.24,U+HU+.10
    for w,at in((0,-zm),(2,zm)):W(w,0,-11.06,9.74,-.02,e1,at)
    for w,at in((0,-zf),(2,zf)):W(w,0,-13.54,-11.06,-.02,e1,at)
    W(1,0,-zf,zf,-.02,e1,-13.54);[W(1,0,a,b,-.02,e1,-11.14) for a,b in((-zm,-zf),(zf,zm))];W(3,0,-zm,zm,-.02,e1,9.74)
    for w,at in((0,-zu),(2,zu)):W(w,0,-10.34,4.34,U-.04,e2,at)
    W(1,0,-zu,zu,U-.04,e2,-10.34);W(3,0,-zu,zu,U-.04,e2,4.34)
    # the decks seen from above where no room lies on them, and the roof
    flat_=lambda x0,x1,z0,z1,y,m=22:s.PL.append((EXT,m,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),ROOF,[]))
    flat_(-14.5,4.34,-3.72,-zu,U-.035);flat_(-14.5,4.34,zu,3.72,U-.035);flat_(-14.5,-10.34,-zu,zu,U-.035);flat_(4.34,11.2,-3.72,-3.5,U-.035);flat_(4.34,11.2,3.5,3.72,U-.035);flat_(10.9,11.2,-3.5,3.5,U-.035)
    flat_(-10.9,5.4,-2.75,2.75,e2+.14)
    # the hull: two bands along the sides, the stern, and a bow of flat pieces that lean out over the water
    for w,at in((0,-HW),(2,HW)):
        W(w,1,XB,XS,WL+.10,.0,at);W(w,3,XB,XS,BOT,WL+.10,at)
    W(3,1,-HW,HW,WL+.10,.0,XS);W(3,3,-HW,HW,BOT,WL+.10,XS)
    def tri(a,b,c,out,m):
        a,b,c=(np.array(p,float) for p in(a,b,c));u=b-a;L=np.linalg.norm(u);u/=L;n=np.cross(u,c-a);n/=np.linalg.norm(n);n=n if n@np.array(out,float)>0 else -n;v=c-a-((c-a)@u)*u;h=np.linalg.norm(v);v/=h;k=float((c-a)@u);x0=min(0,k)
        s.PL.append((EXT,m,tuple(a+u*x0),tuple(u),tuple(v),float(max(L,k)-x0),float(h),tuple(n),COL[m-20],[],[(-x0,0.),(L-x0,0.),(k-x0,float(h))]))
    f=(WL+.10-0)/(BOT-0);P=[];us=np.linspace(0,1,N_+1)**.85
    for u in us:(xt,zt),(xb,zb)=edge_(u,1),edge_(u,0);P.append(((xt,0,zt),(xt+(xb-xt)*f,WL+.10,zt+(zb-zt)*f),(xb,BOT,zb)))
    for A,B in zip(P,P[1:]):
        for q in(1,-1):
            g=lambda p:(p[0],p[1],q*p[2]);o=(-.6,.0,q)
            for i,m in((0,21),(1,23)):
                a,b,c,d=g(A[i]),g(B[i]),g(B[i+1]),g(A[i+1])
                if abs(b[2])>.01 or i>=0:tri(a,b,c,o,m)
                tri(a,c,d,o,m)
    # the bow deck around the seating
    pts=[(P[i][0][0]-XT,P[i][0][2]) for i in range(N_+1)];poly=[(x,z+HW) for x,z in pts]+[(x,HW-z) for x,z in pts[::-1][1:]]
    s.PL.append((EXT,22,(XT,-.045,-HW),(1,0,0),(0,0,1),XB-XT,2*HW,(0,1,0),ROOF,[],poly))
def rrail(B,a,b,wires=True,m='steel',y=0.):   # posts, a round-looking top rail and thin uprights close together; a, b: (x,z)
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=float(np.hypot(*d));ry=-np.arctan2(d[1],d[0]);n=max(1,round(L/1.5));c=(a+b)/2
    for i in range(n+1):p=a+d*i/n;B(.045,1.03,.045,(p[0],y+.515,p[1]),m,ry=ry)
    B(L+.05,.05,.065,(c[0],y+1.05,c[1]),'oak',ry=ry);[B(L,.024,.024,(c[0],y+q,c[1]),m,ry=ry) for q in(.09,.40,.72)]
    for u in np.arange(.105,L-.03,.105):p=a+d*u/L;B(.013,.94,.013,(p[0],y+.56,p[1]),m,ry=ry)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/1.15));low=hi<0
        m='steel' if low else 'black'
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo+.16,.03,m)
        for q in(lo-.04,hi+.04):bar(w,c,q,at,.012,W+.16,.08,.03,m)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.05,hi-lo,.04,'black')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo,.03,'steel')
        bar(w,(a+b)/2,hi+.04,at,.012,b-a+.16,.08,.03,'steel');bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.17,'oak')
    # a dark band that ties the windows of each deck together
    def band(w,p,q,lo,hi,at):
        H=sorted((a-.09,b+.09) for ww,a,b,l,h,a2 in list(wins)+list(doors) if ww==w and abs(a2-at)<.2 and l<hi and h>lo);x=p
        for a,b in H+[(q,q)]:
            if a-x>.03:bar(w,(x+a)/2,(lo+hi)/2,at,.006,a-x,hi-lo,.014,'black')
            x=max(x,b)
    for w,z in((0,-2.64),(2,2.64)):band(w,.9,9.5,.55,2.0,z);band(w,-10.7,-6.9,.75,1.9,z)
    for w,z in((0,-2.44),(2,2.44)):band(w,-10.2,-7.0,U+.95,U+1.9,z);band(w,-2.3,3.9,U+.7,U+1.9,z)
    band(1,-2.4,2.4,U+.95,U+1.9,-10.34)
    # the slabs between the decks, rounded at the edge by a second thinner one
    for x0,x1,hz,y in((-14.5,11.2,3.72,U-.14),(-10.9,5.4,2.75,U+HU+.17)):
        if y<U:   # leave the middle to the ceilings: four edges
            for q in(1,-1):B(x1-x0,.18,.10,((x0+x1)/2,y,q*(hz-.05)));B(x1-x0-.2,.09,.05,((x0+x1)/2,y,q*(hz+.02)))
            for x in(x0+.05,x1-.05):B(.10,.18,2*hz-.2,(x,y,0))
            for a,b,z0,z1 in((-14.4,-11.2,-3.62,3.62),(-13.5,9.74,2.66,3.62),(-13.5,9.74,-3.62,-2.66),(9.76,11.1,-3.62,3.62)):B(b-a,.03,z1-z0,((a+b)/2,y-.07,(z0+z1)/2),'white')
        else:B(x1-x0,.16,2*hz,((x0+x1)/2,y-.10,0));B(x1-x0+.12,.07,2*hz+.12,((x0+x1)/2,y-.10,0))
    # swept-back fins at the ends of the decks and posts that carry the sun deck
    for q in(1,-1):
        B(.12,U-.2,.12,(10.95,(U-.2)/2,q*3.45),'steel');B(2.9,.30,.08,(5.55,U+1.78,q*2.62),rz=-.62)
    # the windscreen's brow and the wing doors' shadows
    B(.42,.09,4.9,(-10.52,U+2.12,0),rz=.25)
    # rails: round the main deck, the bow, the sun deck
    zz=3.655
    for q in(1,-1):
        if q>0:rrail(B,(XB+.1,zz),(-5.16,zz));rrail(B,(-3.64,zz),(15.4,zz))
        else:rrail(B,(XB+.1,-zz),(15.4,-zz))
        E=[edge_(u,1) for u in np.linspace(0,1,N_+1)**.85];E=[(x+.06,max(0,z-.05)) for x,z in E]
        for a,b in zip(E,E[1:]):
            if np.hypot(b[0]-a[0],b[1]-a[1])>.1:rrail(B,(a[0],q*a[1]),(b[0],q*b[1]))
        rrail(B,(4.44,q*3.55),(10.95,q*3.55),y=U);rrail(B,(4.44,q*2.52),(4.44,q*3.50),y=U)
    rrail(B,(10.95,-3.5),(10.95,3.5),y=U);rrail(B,(15.45,-3.6),(15.45,3.6))
    # the hull: a white line, a rubbing strip, an anchor, the bathing platform
    B(XS-XB,.05,.03,((XS+XB)/2,-.32,HW+.012),'white');B(XS-XB,.05,.03,((XS+XB)/2,-.32,-HW-.012),'white')
    for q in(1,-1):B(XS-XB,.12,.08,((XS+XB)/2,-.055,q*(HW+.02)),'oak');B(XS-XB,.10,.016,((XS+XB)/2,WL+.15,q*(HW+.010)),'white')
    E=[edge_(u,1) for u in np.linspace(0,1,N_+1)**.85]
    for a,b in zip(E,E[1:]):
        L=np.hypot(b[0]-a[0],b[1]-a[1]);r=np.arctan2(b[1]-a[1],b[0]-a[0])
        for q in(1,-1):B(L+.04,.12,.09,((a[0]+b[0])/2,-.055,q*(a[1]+b[1])/2),'oak',ry=-q*r)
    B(1.7,.12,6.6,(XS+.85,WL+.42,0),'oak');B(1.75,.10,6.7,(XS+.85,WL+.32,0),'white')
    for q in(1,-1):B(.05,.62,.14,(-16.9,-1.05,q*2.02),'steel',rz=.25);B(.05,.14,.62,(-16.85,-1.38,q*2.05),'steel')
    # fenders along the pier side
    for x in(-12.5,-8.8,-1.6,3.4,8.6,13.6):
        t.lathe([(0,0),(.09,.02),(.17,.12),(.18,.30),(.18,.62),(.17,.80),(.07,.93),(0,.95)],(x,-1.75,HW+.20),12,'black');B(.02,.86,.02,(x,-.42,HW+.10),'white')
    # the gangway: a steep little stair down to the pier with a rail on both sides
    x0,x1=-5.05,-3.75;n=10;z0,z1=HW,HW+2.40;y1=-2.05;run=(z1-z0)/n
    for i in range(n):y=y1*(i+1)/n;B(x1-x0,.045,run+.03,((x0+x1)/2,y-.022,z0+run*(i+.5)),'oak')
    a=np.arctan2(-y1,z1-z0);l=np.hypot(y1,z1-z0)
    for x in(x0-.02,x1+.02):
        B(.05,.22,l,(x,y1/2-.10,(z0+z1)/2),'steel',rx=a);B(.05,.05,l+.06,(x,y1/2+.98,(z0+z1)/2),'oak',rx=a);B(.025,.025,l,(x,y1/2+.14,(z0+z1)/2),'steel',rx=a)
        for i in range(1,int((z1-z0)/.105)):u=i*.105;B(.013,.88,.013,(x,.55+y1*u/(z1-z0),z0+u),'steel')
        B(.05,1.05,.05,(x,y1+.52,z1),'steel')
    B(x1-x0+.1,.06,.20,((x0+x1)/2,-.03,HW-.02),'oak')
    # on the roof: a mast that leans back, two domes, a bar that turns, whip antennas, a sun panel or two
    y=U+HU+.24
    B(.42,1.5,.9,(-1.3,y+.68,0),rz=-.28);B(.9,.10,2.8,(-1.05,y+1.36,0));B(.12,.10,1.7,(-1.2,y+1.62,0),'white');B(.14,.20,.14,(-1.2,y+1.50,0))
    for z in(-1.05,1.05):t.lathe([(0,0),(.27,0),(.31,.12),(.31,.30),(.22,.50),(0,.60)],(-1.0,y+1.41,z),16,'white')
    for z in(-2.2,2.2):B(.025,2.4,.025,(-3.4,y+1.15,z),'white')
    for x in(1.6,3.2):B(1.4,.03,1.7,(x,y+.02,0),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.11,.016,(x+p)/2,.055,.006)
                x=k
            put(r,w,hi-(x0 if al else z0),.06,.045,((x0+x1)/2 if al else (z0+z1)/2),HH[r]-.03,.022,.006)
REG=dict(n='Luxury yacht',model='Motor yacht',style='Yacht',look=2,after='hbot',heat="one(('regis',None))",tp="[('bt_porc','#e8e8e4')]",ent=['hall',-4.4,1.9,0],
 note='The word yacht comes from the Dutch jacht, from hunting: in the 1600s jachts were light, fast sailing ships. When King Charles the Second returned to England in 1660, the city of Amsterdam gave him one, and sailing for pleasure became the fashion.',
 hs=dict(sky='sky2',yr=2020,sz='Extra large',dock='D2',d='Thirty-five meters of white decks and dark blue hull, moored at the pier. A saloon with a bar, a galley, an owner’s cabin with a dressing room, two guest cabins, a gym with a spa, an engine room, a bridge, a sky lounge and a sun deck with a tub.'),
 lot="""n='Luxury yacht',D=24.0,gy=2.35,dx=0,px=-4.4,front=(-4.4,6.1),drive=(-1.5,1.5),ground='lawn',yard='yach',ropes=[(-12.4,3.5,-82.4),(7.6,3.5,-58.4),(14.6,3.4,-51.2)],lab=9.6,letter='white',dock=(-67.6,-1.70,0),
  body=[(-11.14,9.74,-2.64,2.64),(-13.54,-11.0,-2.24,2.24)],flat=[(-13.6,15.5,-3.7,3.7),(-16.6,-13.5,-2.4,2.4)],step=[(-5.05,-3.75,3.68,6.15,-.02,-2.05)],
  low=[(-13.6,-5.1,3.6,3.7,0,1.),(-3.7,15.5,3.6,3.7,0,1.),(-13.6,15.5,-3.7,-3.6,0,1.),(15.4,15.5,-3.7,3.7,0,1.),(-16.7,-16.6,-2.4,2.4,0,1.),(-16.6,-13.5,2.35,2.45,0,1.),(-16.6,-13.5,-2.45,-2.35,0,1.),(-5.10,-5.02,3.7,6.1,-2.05,1.),(-3.78,-3.70,3.7,6.1,-2.05,1.)],
  path=[(-4.4,5.0),(-4.4,3.1)],back=[],wstep=[],edge=[(-13.6,15.6,-3.7,3.7)],
  lamps=[(-5.4,2.0,3.0,.6),(4.4,2.0,3.0,.5),(9.9,2.0,2.0,.6)],park=[]""",
 yard="")
