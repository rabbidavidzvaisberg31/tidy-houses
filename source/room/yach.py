"""A motor yacht of three decks: a pearl silver hull with a knife of a bow, dark glass all round, guards of clear glass, mirror steel. Forty-three meters long, moored at the pier. Our own design, no make."""
import numpy as np,make as K,vic
from math import pi
from ext import *
TEK=(.60,.46,.30);WAL=(.42,.32,.24);MAR=(.70,.68,.64);STL=(.48,.49,.50);G=0;U=2.66;V=-2.52;H0,HU,HL=2.4,2.3,2.28;GY=-2.35;EXT=20;WOOD='white'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
Q0,Q1=-6.2,-2.72;ZL=3.56
PLAN=dict(H=H0,tx=.07,u0=.73,hdri='je_gray_park',style='yach',rail='steel',ground=1,gy=GY,lot=[-3.8,0,21.8,5.0],path=[-4.4,0,6],foot=[-3.8,0,21.4,3.8],rooms=[
 R('hall','Entrance hall',Q0,Q1,-2.5,2.5,WAL,0),R('living','Saloon',1.02,9.6,-2.5,2.5,WAL,pi/2),R('galley','Galley',-2.6,.9,-2.5,2.5,MAR,.0),R('main','Owner’s cabin',-11.0,-6.32,-2.5,2.5,WAL,-pi/2),R('bath','Owner’s bathroom',-13.4,-11.12,.06,2.1,MAR,-pi/2),R('closet','Dressing room',-13.4,-11.12,-2.1,-.06,WAL,-pi/2),
 R('below','Lower hall',Q0,Q1,-ZL,ZL,WAL,0,V,HL),R('two','Guest cabin',-10.6,-6.32,.06,ZL,WAL,-pi/2,V,HL),R('bath2','Guest bathroom',-12.8,-10.72,.06,2.9,MAR,-pi/2,V,HL),R('three','Bunk cabin',-10.6,-6.32,-ZL,-.06,WAL,-pi/2,V,HL),R('bath3','Small bathroom',-12.8,-10.72,-2.9,-.06,MAR,-pi/2,V,HL),
 R('gym','Gym and spa',-2.6,2.0,-ZL,ZL,TEK,pi/2,V,HL),R('mech','Engine room',2.12,9.2,-ZL,ZL,STL,pi/2,V,HL),
 R('landing','Upper hall',Q0,Q1,-2.3,2.3,WAL,0,U,HU),R('bridge','Bridge',-10.2,-6.32,-2.3,2.3,WAL,pi/2,U,HU),R('sky','Sky lounge',-2.6,4.2,-2.3,2.3,WAL,pi/2,U,HU),
 R('walk','Side deck',-16.4,9.74,2.64,3.62,TEK,pi/2),R('walk2','Far side deck',-16.4,9.74,-3.62,-2.64,TEK,pi/2),R('fore','Bow deck',-19.4,-15.25,-2.52,2.52,TEK,pi/2),R('aft','Back deck',9.74,15.4,-3.62,3.62,TEK,-pi/2),R('sun','Sun deck',4.34,10.9,-3.5,3.5,TEK,-pi/2,U,HU)],
 win=[(1,0,1.6,4.0,.42,2.12,3),(1,0,4.6,7.0,.42,2.12,3),(1,0,7.6,9.2,.42,2.12,2),(1,2,1.6,4.0,.42,2.12,3),(1,2,4.6,7.0,.42,2.12,3),(1,2,7.6,9.2,.42,2.12,2),(2,0,-1.9,.3,1.12,2.12,2),(2,2,-1.9,.3,1.0,2.12,2),(0,0,-5.0,-3.9,.9,2.0,1),
  (3,0,-10.4,-7.2,.60,2.12,3),(3,2,-10.4,-7.2,.60,2.12,3),(4,2,-12.6,-11.9,1.3,1.85,1),
  (7,2,-9.9,-9.1,1.0,1.5,1),(7,2,-8.3,-7.5,1.0,1.5,1),(9,0,-9.9,-9.1,1.0,1.5,1),(9,0,-8.3,-7.5,1.0,1.5,1),(6,2,-5.0,-4.2,1.0,1.5,1),(11,2,-1.6,-.8,1.0,1.5,1),(11,2,.3,1.1,1.0,1.5,1),(11,0,-1.6,-.8,1.0,1.5,1),(11,0,.3,1.1,1.0,1.5,1),(12,2,4.0,4.8,1.0,1.5,1),(12,0,4.0,4.8,1.0,1.5,1),
  (14,1,-2.1,2.1,.95,2.02,3),(14,0,-9.9,-7.0,.95,2.02,2),(14,2,-9.9,-7.0,.95,2.02,2),(13,2,-4.9,-3.4,.9,2.02,1),(15,0,-2.0,3.4,.64,2.02,4),(15,2,-2.0,3.4,.64,2.02,4)],
 doors=[(0,3,1.64,2.40,2.08),(0,2,1.64,2.40,2.08),(2,1,-1.1,1.1,2.12),(3,4,.70,1.45,2.05),(3,5,-1.45,-.70,2.05),(6,7,2.0,2.76,2.05),(6,9,-2.76,-2.0,2.05),(7,8,1.0,1.75,2.05),(9,10,-1.75,-1.0,2.05),(6,11,2.0,2.76,2.05),(11,12,-.45,.45,2.05),
  (13,14,1.40,2.14,2.05),(13,15,1.40,2.14,2.05),(0,16,-4.95,-3.85,2.08),(1,19,-1.7,1.7,2.12),(15,20,-1.7,1.7,2.08)],
 out={16:(5,),17:(5,),18:(5,),19:(5,),20:(5,)},way=[(16,19,2.66,3.6,2.2),(17,19,-3.6,-2.66,2.2),(16,18,-16.36,-15.30,2.2),(17,18,-16.36,-15.30,2.2)],bare=[],sky=[],
 stairs=[dict(a=0,b=13,x0=Q0,x1=-5.30,z0=-1.55,z1=1.60,ax=1,s=-1,n=13,well=[Q0,-5.30,-1.55,1.22],rail=1,flip=0,tread='nero',glass=1,frame='steel'),dict(a=6,b=0,x0=-3.62,x1=Q1,z0=-1.55,z1=1.60,ax=1,s=-1,n=13,well=[-3.62,Q1,-1.55,1.22],rail=1,flip=1,tread='nero',glass=1,frame='steel')])
HW=3.70;BOT=-3.85;WL=-2.62;XB,XS=-16.6,15.6   # half width; keel; waterline; where the bow begins; stern
from boatkit import *
bow=Bow(EXT,XB,HW,((.98,8.7,1.50),(0.,8.2,1.48),(-.95,7.5,1.28),(WL+.10,6.4,1.10),(BOT,4.8,1.0)),5.5)
ROOF2=[(-12.1,-1.5),(-11.2,-2.55),(2.6,-2.95),(6.9,-3.72),(8.3,-3.72),(6.9,-1.9),(6.9,1.9),(8.3,3.72),(6.9,3.72),(2.6,2.95),(-11.2,2.55),(-12.1,1.5)]
YT,YB=U+HU+.02,U+.50   # the raked windscreen of the bridge: top and bottom
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    zm,zu,zf=2.64,2.44,2.24;e1,e2=U-.24,U+HU+.10
    for w,at in((0,-zm),(2,zm)):W(w,0,-11.06,9.74,-.02,e1,at)
    for w,at in((0,-zf),(2,zf)):W(w,0,-13.54,-11.06,-.02,e1,at)
    W(1,0,-zf,zf,-.02,e1,-13.54);[W(1,0,a,b,-.02,e1,-11.14) for a,b in((-zm,-zf),(zf,zm))];W(3,0,-zm,zm,-.02,e1,9.74)
    for w,at in((0,-zu),(2,zu)):W(w,0,-10.34,4.34,U-.04,e2,at)
    W(1,0,-zu,zu,U-.04,e2,-10.34);W(3,0,-zu,zu,U-.04,e2,4.34)
    flat_=lambda x0,x1,z0,z1,y,m=22:s.PL.append((EXT,m,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),ROOF,[]))
    flat_(-14.5,4.34,-3.72,-zu,U-.035);flat_(-14.5,4.34,zu,3.72,U-.035);flat_(-14.5,-10.34,-zu,zu,U-.035);flat_(4.34,11.2,-3.72,-3.5,U-.035);flat_(4.34,11.2,3.5,3.72,U-.035);flat_(10.9,11.2,-3.5,3.5,U-.035)
    for q in(-1,1):flat_(-16.42,-11.06,*sorted((q*2.18,q*2.68)),-.014)   # the deck beside the narrow end of the house
    flat_(-15.30,-13.5,-2.2,2.2,-.02);flat_(15.36,15.6,-3.66,3.66,-.02);flat_(-16.64,-16.38,-3.62,3.62,-.02)
    # the hull: two bands along the sides and the stern
    for w,at in((0,-HW),(2,HW)):W(w,1,XB,XS,WL+.10,.0,at);W(w,3,XB,XS,BOT,WL+.10,at)
    W(3,1,-HW,HW,WL+.10,.0,XS);W(3,3,-HW,HW,BOT,WL+.10,XS)
    bow.planes(s.PL,(21,21,21,23))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;M_=lambda mat:t.m if mat=='ext' else g(EXT,mat);flat=lambda mat,P,y0,y1:solid(M_(mat),mat,P,(y0,y1),1);side=lambda mat,P,z,th:[solid(M_(mat),mat,P,sorted((q*z,q*(z+th))),2) for q in(1,-1)]
    for q in wins:pan(glass,t,*q)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.012,.06,hi-lo,.03,'mirror')
        bar(w,(a+b)/2,hi+.03,at,.012,b-a+.12,.06,.03,'mirror');bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.17,'steel')
    H_=[(0,*q) for q in wins]+[(1,*q) for q in doors];band=lambda *a:dband(t,g,EXT,H_,*a)
    for w,z in((0,-2.64),(2,2.64)):band(w,-11.0,9.60,.40,2.14,z)
    for w,z in((0,-2.24),(2,2.24)):band(w,-13.5,-11.14,.40,2.14,z)
    band(3,-2.6,2.6,.10,2.2,9.74);band(3,-2.4,2.4,U+.10,U+2.16,4.34)
    for w,z in((0,-2.44),(2,2.44)):band(w,-10.3,3.0,U+.62,U+2.04,z,0,1.2)
    for w,z in((0,-HW),(2,HW)):band(w,-11.2,6.4,-1.62,-.92,z+(.006 if w else -.006),2.6,2.2)
    # the main deck house ends in a raked nose of dark glass between two cheeks
    e1=U-.16;NX=-15.15;solid(M_('carglass'),'carglass',[(-13.50,.02),(-13.50,e1),(-13.72,e1),(NX,.16),(NX,.02)],(-1.62,1.62),2)
    for q in(1,-1):solid(t.m,'ext',[(-13.50,.02),(-13.50,e1),(-13.85,e1),(NX-.06,.30),(NX-.06,.02)],sorted((q*1.62,q*2.24)),2);solid(M_('mirror'),'mirror',[(-13.80,e1),(-13.92,e1),(NX-.12,.28),(NX,.28)],sorted((q*1.60,q*1.66)),2)
    # blades along the edge of the upper deck: thin at the bow, falling to the deck in a fin near the stern
    side('ext',[(-16.7,2.44),(-14.5,2.30),(8.9,2.16),(10.7,.0),(12.3,.0),(11.35,2.0),(11.35,U+.03),(-14.6,U+.03)],3.72,.07);side('mirror',[(-16.6,2.462),(-14.5,2.40),(11.3,2.34),(11.3,2.375),(-14.5,2.435)],3.792,.008);side('lampg',[(-14.0,2.285),(8.8,2.145),(8.8,2.158),(-14.0,2.298)],3.70,.02)
    flat('ext',[(-16.7,-3.79),(-14.45,-3.72),(-14.45,3.72),(-16.7,3.79),(-15.7,2.2),(-15.35,0),(-15.7,-2.2)],2.44,U+.03)
    for a,b,z0,z1 in((-14.45,-13.6,-3.72,3.72),(-13.6,9.74,2.66,3.72),(-13.6,9.74,-3.72,-2.66),(9.76,11.2,-3.72,3.72)):B(b-a,.12,z1-z0,((a+b)/2,U-.115,(z0+z1)/2),'white')
    B(.10,.26,7.44,(11.30,U-.10,0))
    # the bridge looks out through a leaning windscreen in three planes, under a roof like an arrowhead
    A=[(-10.34,-2.46),(-11.55,-1.30),(-11.55,1.30),(-10.34,2.46)];D=[(-11.6,-2.46),(-13.15,-1.45),(-13.15,1.45),(-11.6,2.46)]
    for i in range(3):
        q=[np.array(v,float) for v in((D[i][0],YB,D[i][1]),(D[i+1][0],YB,D[i+1][1]),(A[i+1][0],YT,A[i+1][1]),(A[i][0],YT,A[i][1]))];n=np.cross(q[1]-q[0],q[2]-q[0]);glass.append(('q',[tuple(map(float,v)) for v in(q if n[0]<0 else q[::-1])]))
    for q in(1,-1):solid(M_('carglass'),'carglass',[(-10.32,U+.02),(-10.32,YT),(-10.36,YT),(-11.62,YB),(-11.62,U+.02)],sorted((q*2.45,q*2.47)),2)
    for (a,b),(c,d) in zip(A,D):rod(M_('mirror'),'mirror',(a,YT,b),(c,YB,d),.022)
    flat('ext',[(-11.62,-2.43),(-13.2,-1.46),(-13.2,1.46),(-11.62,2.43),(-10.33,2.43),(-10.33,-2.43)],U-.02,YB);flat('mirror',[(-11.63,-2.49),(-13.22,-1.49),(-13.22,1.49),(-11.63,2.49),(-10.5,2.49),(-10.5,-2.49)],YB,YB+.025)
    y=U+HU+.11;flat('ext',ROOF2,y,y+.15);flat('white',[(x*.985,z*.97) for x,z in ROOF2],y-.05,y);flat('mirror',[(x+(.02 if x>0 else -.02),z*1.004) for x,z in ROOF2],y+.055,y+.085)
    side('ext',[(6.0,y+.10),(8.2,U-.02),(9.3,U-.02),(8.2,y+.10)],3.66,.07);side('mirror',[(8.16,y+.10),(9.26,U-.02),(9.32,U-.02),(8.22,y+.10)],3.735,.006)
    # guards of glass round every deck, with a thin polished rail
    zz=3.655
    for q in(1,-1):
        if q>0:gline(B,(XB,zz),(-5.16,zz));gline(B,(-3.64,zz),(15.45,zz))
        else:gline(B,(XB,-zz),(15.45,-zz))
        gline(B,(4.44,q*3.56),(11.0,q*3.56),y=U);gline(B,(4.44,q*2.50),(4.44,q*3.52),y=U)
    gline(B,(11.0,-3.5),(11.0,3.5),y=U);gline(B,(15.45,-3.6),(15.45,3.6))
    # the hull: a mirror line that sweeps up to the bow, a dark foot, slots of light, the anchor
    side('mirror',[(-16.6,-.20),(15.6,-.52),(15.6,-.47),(-16.6,-.12)],HW+.004,.010);side('black',[(XB,WL+.10),(XS,WL+.10),(XS,WL+.24),(XB,WL+.18)],HW+.004,.008)
    for q in(1,-1):
        B(XS-XB,.05,.10,((XS+XB)/2,-.022,q*(HW-.02)),'mirror')
        solid(M_('mirror'),'mirror',[(-20.55,-.62),(-19.9,-.55),(-19.75,-1.25),(-20.05,-1.32)],sorted((q*1.42,q*1.60)),2)
    bow.trim(t.m,M_('mirror'),lambda a,b:gline(B,a,b))
    # the stern: a dark glass door and, below it, the beach: a platform that folds down to the water
    B(.02,1.55,5.0,(XS+.012,-1.02,0),'carglass');[B(.03,1.62,.05,(XS+.014,-1.02,q*2.52),'mirror') for q in(1,-1)];B(.03,.05,5.1,(XS+.014,-.22,0),'mirror');B(.02,.02,6.6,(XS+.02,-1.92,0),'lampg')
    yp=WL+.42;flat('white',[(XS,-3.6),(XS+1.9,-3.05),(XS+1.9,3.05),(XS,3.6)],yp-.12,yp-.012);flat('mirror',[(XS,-3.62),(XS+1.93,-3.06),(XS+1.93,3.06),(XS,3.62)],yp-.075,yp-.045);[B(.105,.014,6.0,(XS+.12+.112*i,yp-.006,0),'alu') for i in range(16)]
    for q in(1,-1):B(.95,.16,1.9,(XS+.95,yp+.08,q*1.55),'cream');B(.24,.12,1.9,(XS+.42,yp+.22,q*1.55),'cream');B(.03,1.55,.03,(XS+2.03,yp+.0,q*.31),'mirror');B(.14,.03,.03,(XS+1.97,yp+.775,q*.31),'mirror')
    for k in range(3):B(.03,.03,.62,(XS+2.03,yp-.18-.25*k,0),'mirror')
    for x in(-14.5,-9.8,-1.6,3.4,8.6,13.6):   # fenders along the pier side
        t.lathe([(0,0),(.09,.02),(.17,.12),(.18,.30),(.18,.62),(.17,.80),(.07,.93),(0,.95)],(x,-1.75,HW+.20),12,'black');B(.02,.86,.02,(x,-.42,HW+.10),'black')
    gang(B,M_('clear'),-5.05,-3.75,HW,HW+2.40,-2.05,10);B(1.4,.05,.20,(-4.4,-.03,HW-.02),'steel')
    # on the roof: a mast like a fin, two low domes, dark sun panels
    y=U+HU+.26
    for q in(1,-1):solid(M_('ext'),'ext',[(-3.2,y),(-1.0,y),(.35,y+1.45),(-.35,y+1.45)],sorted((q*.78,q*.90)),2)
    solid(M_('ext'),'ext',[(-.75,y+1.10),(.05,y+1.10),(.50,y+1.45),(-.42,y+1.45)],(-1.55,1.55),2);solid(M_('mirror'),'mirror',[(-.44,y+1.45),(.52,y+1.45),(.56,y+1.49),(-.48,y+1.49)],(-1.57,1.57),2);B(.10,.07,1.5,(.02,y+1.66,0),'white');B(.12,.14,.12,(.02,y+1.56,0),'white')
    for z in(-1.18,1.18):t.lathe([(0,0),(.27,0),(.30,.10),(.26,.27),(.12,.38),(0,.40)],(.02,y+1.49,z),16,'white')
    for z in(-1.45,1.45):B(.018,1.7,.018,(.42,y+2.3,z),'white',rz=-.35)
    for i in range(4):B(1.5,.02,1.9,(-8.8+1.62*i,y+.012,0),'carglass')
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
 hs=dict(sky='sky2',yr=2020,sz='Extra large',dock='D2',d='Forty-three meters of pearl silver, dark glass and mirror steel. A saloon with a glowing bar, a marble galley, an owner’s cabin with a dressing room, two guest cabins, a gym, a full engine room, a bridge with a leaning windscreen, a sky lounge, a sun deck with a spa pool, and a beach platform that folds down to the water.'),
 lot="""n='Luxury yacht',D=24.0,gy=2.35,dx=0,px=-4.4,front=(-4.4,6.1),drive=(-1.5,1.5),ground='lawn',yard='yach',ropes=[(-15.6,3.5,-18.2),(7.6,3.5,3.6),(-9.0,3.5,-6.9),(14.6,3.4,17.0)],lab=9.6,letter='white',dock=(-67.6,-1.70,0),
  body=[(-11.14,9.74,-2.64,2.64),(-15.2,-11.0,-2.24,2.24)],flat=[(-16.6,15.5,-3.7,3.7),(-19.4,-16.5,-2.5,2.5)],step=[(-5.05,-3.75,3.68,6.15,-.02,-2.05)],
  low=[(-16.6,-5.1,3.6,3.7,0,1.),(-3.7,15.5,3.6,3.7,0,1.),(-16.6,15.5,-3.7,-3.6,0,1.),(15.4,15.5,-3.7,3.7,0,1.),(-19.5,-19.4,-2.5,2.5,0,1.),(-19.4,-16.5,2.45,2.55,0,1.),(-19.4,-16.5,-2.55,-2.45,0,1.),(-5.10,-5.02,3.7,6.1,-2.05,1.),(-3.78,-3.70,3.7,6.1,-2.05,1.)],
  path=[(-4.4,5.0),(-4.4,3.1)],back=[],wstep=[],edge=[(-16.6,15.6,-3.7,3.7)],
  lamps=[(-5.4,2.0,3.0,.6),(4.4,2.0,3.0,.5),(9.9,2.0,2.0,.6)],park=[]""",
 yard="")
