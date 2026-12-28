"""A California house of 1926 in the Spanish Revival style: white stucco, low roofs of clay tile, a square entry tower, a great arched window with painted tiles over it, a porch of round arches with a terrace on top, colored tiles on the stairs. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from villa import arcade
TER=(.45,.26,.17);OAK=(.34,.22,.14);TIL=(.62,.60,.54);G=0;U=3.35;H1,H2=3.1,2.6;GY=-.45;EXT=18;WOOD='darkw'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=H1,tx=.09,u0=.73,hdri='je_gray_park',style='spanish',rail='black',ground=1,gy=GY,lot=[0,0,9.6,9.0],path=[0,0,8.4],foot=[0,0,8.0,7.0],rooms=[
 R('entry','Entry tower',-1.3,1.3,1.6,3.9,TER,0),R('hall','Stair hall',-1.3,1.3,-5.0,1.48,TER,0),R('living','Living room',-6.9,-1.42,-.9,4.9,OAK,.6),R('dining','Dining room',1.42,6.9,0,3.4,TER,-.6),R('kitchen','Kitchen',1.42,6.9,-5.0,-.12,TER,-.5),
 R('guest','Guest bedroom',-4.38,-1.42,-5.0,-1.02,OAK,.5),R('mech','Furnace and laundry room',-6.9,-4.5,-5.0,-1.02,TIL,.5),
 R('landing','Upstairs hall',-1.3,1.3,-5.0,1.48,OAK,0,U,H2),R('nook','Tower study',-1.3,1.3,1.6,3.9,OAK,0,U,H2),R('main','Main bedroom',1.42,5.2,-1.0,3.4,OAK,-.6,U,H2),R('closet','Closet',5.32,6.9,-1.0,1.1,OAK,-.4,U,H2),R('mbath','Main bathroom',5.32,6.9,1.22,3.4,TIL,-.5,U,H2),
 R('pass','Back hall',1.42,3.6,-2.38,-1.12,OAK,-.5,U,H2),R('bathu','Hall bathroom',1.42,3.6,-5.0,-2.5,TIL,-.4,U,H2),R('two','Second bedroom',3.72,6.9,-5.0,-1.12,OAK,-.6,U,H2),
 R('stoop','Front step',-1.3,1.3,4.04,5.3,TER,0,G,3.0),R('porch','Arched porch',1.56,7.04,3.54,5.5,TER,-.3,G,3.0),R('patio','Back patio',-1.0,6.0,-8.0,-5.14,TER,pi-.3,G,3.0)],
 win=[(2,2,-5.2,-3.1,.62,2.45,3),(2,1,.6,1.8,.8,2.35,2),(2,1,2.6,3.8,.8,2.35,2),(0,1,2.5,3.1,1.0,2.2,1) if 0 else (3,3,1.0,2.3,.7,2.35,2),(4,0,2.4,3.8,1.12,2.35,3),(4,3,-3.6,-2.4,1.12,2.35,2),(5,0,-3.5,-2.3,.85,2.3,2),(6,1,-3.5,-2.6,1.3,2.3,1),
  (7,0,-.9,-.1,.9,2.1,1) if 0 else (8,2,-.55,.55,.75,2.15,2),(9,2,1.9,2.7,.75,2.1,1),(10,3,-.4,.5,1.2,2.1,1),(11,3,1.9,2.7,1.2,2.1,1),(13,0,2.1,2.9,1.2,2.1,1),(14,0,4.6,5.9,.75,2.1,2),(14,3,-3.6,-2.5,.75,2.1,2),(7,0,-.6,.6,.8,2.1,2)],
 doors=[(0,1,-.3,1.2,2.45),(0,2,2.1,3.7,2.45),(1,3,.15,1.35,2.4),(1,4,-3.6,-2.5,2.3),(3,4,2.4,3.9,2.4),(2,5,-3.1,-2.25,2.15),(2,6,-5.9,-5.05,2.15),(0,15,-.5,.5,2.3),(3,16,3.3,5.0,2.4),(4,17,4.5,5.5,2.25),(1,17,-.75 if 0 else .1,1.0,2.25),
  (7,8,-.45,.45,2.1),(7,9,.1,.95,2.1),(7,12,-2.2,-1.35,2.1),(9,10,-.35,.45,2.1),(9,11,1.9,2.7,2.1),(12,13,2.1,2.9,2.1),(12,14,-2.15,-1.35,2.1),(9,18,3.4,4.5,2.15)],
 out={15:(5,),16:(4,5),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=7,x0=-1.3,x1=-.32,z0=-3.7,z1=.6,ax=1,s=-1,n=17,well=[-1.3,-.32,-3.7,.2],iron=1,rail=1)])
PLAN['rooms'].append(R('balc','Terrace over the porch',1.56,7.04,3.54,5.5,TER,-.3,U,H2))
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Wine cellar',-1.3,4.6,-5.0,1.4,Bs.ST,-.4,'plain'),('mech','Boiler room',-6.9,-1.42,-5.0,-1.02,Bs.CO,.6,'plain')],[(0,1,-4.7,-3.85,2.05)],Bs.below(1,-1.3,-.32,-3.7,rail=1,under=1,frame='black'),('mech','stor','Sewing and laundry'))
XL,XM,XT,XR=-7.02,-1.42,1.42,7.02;ZB,ZM,ZT,ZL=-5.12,3.52,4.02,5.02;ZP=5.62   # living wing | tower | two floors; back, front of the high part, of the tower, of the living room, of the porch
EV=U+H2+.12;E1=3.42;SL=.36;ET=EV+1.05
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    def full(w,a,b,at,top):W(w,3,a,b,GY,.28,at);W(w,0,a,b,.28,top,at)
    full(0,XL,XM,ZB,E1);full(1,ZB,ZL,XL,E1);full(2,XL,XM,ZL,E1);full(3,ZT,ZL,XM,E1)
    full(0,XM,XR,ZB,EV);full(3,ZB,ZM,XR,EV);full(2,XT,XR,ZM,EV);full(2,XM,XT,ZT,ET);W(1,0,ZB,ZT,E1-.1,EV,XM);W(1,0,ZM-1.2,ZT,EV,ET,XM);W(3,0,ZM,ZT,GY,ET,XT);W(3,0,ZM-1.2,ZM,EV,ET,XT);W(0,0,XM,XT,EV,ET,ZM-1.2)
    # the living room wing: a low gable to the street, its right eave stops at the tower and the high wall
    cx=(XL+XM)/2;hw=(XM-XL)/2;s.gable_z(XL,XM,ZB,ZL,E1,SL,.42,.26,mat=0,cut=((1,ZB-.3,ZT),))
    s.gable_x(XM,XR,ZB,ZM,EV,SL,.42,.26,mat=0);s.hip(XM-.34,XT+.34,ZM-1.2-.34,ZT+.34,ET-.03,.50)
    # the porch: plain walls over the arches carry the terrace
    W(2,0,XT+.02,XR+.14,2.98,U-.12,ZP);W(3,0,ZM,ZP,2.98,U-.12,XR+.14);W(1,0,ZT,ZP,2.98,U-.12,XT+.02);W(2,3,XT+.02,XR+.14,GY,-.03,ZP);W(3,3,ZM,ZP,GY,-.03,XR+.14);W(1,3,ZT,ZP,GY,-.03,XT+.02)
    W(2,3,-1.3,1.3,GY,-.03,5.3);W(1,3,ZT,5.3,GY,-.03,-1.3);W(0,3,-1.0,6.0,GY,-.03,-8.0);W(1,3,-8.0,ZB,GY,-.03,-1.0);W(3,3,-8.0,ZB,GY,-.03,6.0)
    # the chimney on the side of the living room, in two steps
    W(1,0,1.86,2.54,GY,5.1,XL-.46);W(3,0,1.86,2.54,E1,5.1,XL+.3)
    for w,z in((0,1.86),(2,2.54)):W(w,0,XL-.46,XL,GY,5.1,z);W(w,0,XL,XL+.3,E1-.05,5.1,z)
BLU,YEL,GRN,WHT,ORA=(.05,.13,.42),(.80,.52,.08),(.05,.27,.16),(.82,.79,.70),(.62,.20,.05)
def tile_(m,x,y,z,s,k,al=1):   # one painted tile facing the front: a star, a cross or a flower in glaze colors
    P=[];F=[];C=[]
    def poly(q,c,dz):b=len(P);P.extend([(x+u,y+v,z+dz) for u,v in q]);C.extend([c]*len(q));F.extend([[b,b+i,b+i+1] for i in range(1,len(q)-1)])
    h=s/2-.004;A,B_c,D_=[(BLU,YEL,WHT),(WHT,BLU,GRN),(YEL,GRN,BLU),(GRN,WHT,ORA)][k%4];poly([(-h,-h),(h,-h),(h,h),(-h,h)],A,0)
    poly([(0,-h*.92),(h*.92,0),(0,h*.92),(-h*.92,0)],B_c,.001);poly([(-h*.5,-h*.5),(h*.5,-h*.5),(h*.5,h*.5),(-h*.5,h*.5)],D_,.002);poly([(h*.30*np.cos(a),h*.30*np.sin(a)) for a in np.arange(8)*pi/4],A,.003)
    m.add('stain',np.array(P,float),np.array(F),np.zeros((len(P),2)),np.array(C,float),np.tile((0,0,1.),(len(P),1)))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;sm=g(EXT,'stain')
    for w,a,b,lo,hi,at in wins:
        W=b-a;c=(a+b)/2;m=(lo+hi)/2;up=lo>U;t.sash(glass,w,a,b,lo,hi,at);big=W>2
        n=3 if big else 2 if W>.95 else 1
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.07,.055,hi-lo,.04)
        for k in(1,2):bar(w,c,lo+(hi-lo)*k/3,at,-.07,W,.022,.025)
        bar(w,c,lo-.05,at,.05,W+.24,.08,.15,'terra')
        bar(w,c,hi+.07,at,.02,W+.34,.14,.07,'darkw') if not big else None
        if w==1 and not up and W>1 or w==0 and up and W>1.25:   # plank shutters
            for e in(-1,1):
                sw=W/2;x=c+e*(W/2+.10+sw/2);bar(w,x,m,at,.022,sw,hi-lo+.04,.035,'trencw' if 0 else 'trenc')
                for v in(-.32,.32):bar(w,x,m+v*(hi-lo),at,.050,sw-.04,.09,.022,'trenc')
        if w in(1,3) and not up and W<1.0 or w==2 and up and W>1:   # iron grilles that stand out a little
            for i in range(round(W/.14)+1):u=a+W*i/round(W/.14);bar(w,u,m,at,.13,.014,hi-lo+.16,.014,'black')
            for y in(lo-.04,m,hi+.04):bar(w,c,y,at,.13,W+.06,.018,.018,'black');[bar(w,u,y,at,.06,.018,.018,.15,'black') for u in(a-.02,b+.02)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.02,.14,hi-lo,.07,'darkw')
        bar(w,c,hi+.09,at,.03,b-a+.42,.18,.10,'darkw');bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'terra')
    # over the big window: a half circle of painted tiles with a rope molding round it
    cx,y0,r=-4.15,2.50,1.05;z=ZL+.012;s_=.15
    for i in range(-7,7):
        for j in range(7):
            u,v=(i+.5)*s_,(j+.5)*s_
            if np.hypot(abs(u)+s_*.36,v+s_*.36)<r*.98:tile_(sm,cx+u,y0+v+.02,z,s_,(i+j)%4)
    for i in range(26):a=pi*(i+.5)/26;B(.13,.12,.09,(cx+(r+.05)*np.cos(a),y0+(r+.05)*np.sin(a),z+.03),rz=a+pi/2)
    B(2*r+.36,.07,.11,(cx,y0-.02,z+.035));
    for x in(cx-r-.09,cx+r+.09):t.lathe([(0,0),(.10,0),(.10,.08),(.065,.12),(.06,1.62),(.085,1.68),(.10,1.80),(0,1.80)],(x,.62,ZL+.07),14)
    for i in range(16):tile_(sm,cx-1.2+.16*i,.50,z,.155,i%4)
    # round vents of clay pipe in the gables, and rows of roof tiles along the edges
    for x_ in(-.16,0,.16):t.lathe([(.045,0),(.075,0),(.075,.05),(.045,.05)],(0,0,0),12) if 0 else B(.13,.13,.05,(-4.22+x_,3.98+(.13 if x_==0 else 0),ZL+.012),'terra',rz=pi/4)
    def eave(x0,x1,z,y,q):   # rafter tails and round tile ends along an edge that runs left to right
        n=round((x1-x0)/.62)
        for i in range(n+1):B(.09,.13,.40,(x0+(x1-x0)*i/n,y-.02,z+q*.20),'darkw',rx=q*np.arctan(SL))
    eave(XT+.1,XR-.05,ZM,EV-.12,1);eave(XM+.1,XR-.05,ZB,EV-.12,-1)
    for z_ in np.arange(ZB+.1,ZL,.62):B(.40,.13,.09,(XL-.20,E1-.14,z_),'darkw',rz=np.arctan(SL))
    for z_ in(ZL+.27,):   # tile ends down the two slopes of the street gable
        for q in(1,-1):
            hw=(XM-XL)/2+.42
            for i in range(17):u=hw*(i+.5)/17;q==1 and u>hw-.42 and z_<ZT or t.lathe([(0,0),(.055,0),(.055,.10),(0,.10)],(-4.22+q*u,E1+(XM-XL)/2*SL-u*SL-.02,z_-.02),8,'terra')
    # tower: a belt of tiles under its roof, brackets, a hood over the door on curved irons
    for i in range(17):tile_(sm,-1.28+.16*i,ET-.42,ZT+.012,.155,i%4)
    for y_ in(ET-.32,ET-.52):B(XT-XM+.04,.05,.06,(0,y_,ZT+.02))
    for i in range(12):
        x=(-.5+i*.5) if 0 else None
    for i,a in enumerate(np.linspace(0,pi,15)):   # tiles round the arch above the door
        B(.12,.12,.05,(.74*np.cos(a),2.36+.42*np.sin(a),ZT+.02),'terra',rz=a+pi/2)
    for x in(-.62,.62):[tile_(sm,x+(.09 if x>0 else -.09),.10+.16*i,ZT+.012,.155,i%4) for i in range(14)]
    # chimney cap: a little house of tiles on top
    B(.86,.10,.92,(XL-.08,5.14,2.2));[B(.12,.34,.12,(XL-.08+a_*.30,5.34,2.2+b_*.30)) for a_ in(-1,1) for b_ in(-1,1)];[B(1.0,.05,.62,(XL-.08,5.62,2.2+q*.25),'terra',rx=q*.40) for q in(1,-1)];B(1.0,.07,.12,(XL-.08,5.74,2.2),'terra')
    # the porch of arches, its terrace and iron rail
    arcade(t,XT+.02,XR+.14,ZP-.20,-.03,3.0,3,th=.32,pier=.36)
    B(XR-XT+.22,.09,ZP-ZM+.05,((XT+XR)/2+.08,U-.075,(ZM+ZP)/2+.02));B(XR-XT+.30,.05,ZP-ZM+.12,((XT+XR)/2+.08,U-.14,(ZM+ZP)/2+.05))
    for x in np.arange(XT+.35,XR,.62):B(.10,.14,ZP-ZM-.36,(x,2.98,(ZM+ZP)/2-.16),'darkw')
    def rail(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);c=(p+q)/2;ry=0 if abs(p[1]-q[1])<.01 else pi/2;B(L,.045,.05,(c[0],U+1.0,c[1]),'black',ry=ry);B(L,.022,.022,(c[0],U+.10,c[1]),'black',ry=ry);B(L,.022,.022,(c[0],U+.84,c[1]),'black',ry=ry);n=round(L/.098)
        for i in range(n+1):
            u=p+(q-p)*i/n;h=i%12==0;B(.036 if h else .015,1.0,.036 if h else .015,(u[0],U+.5,u[1]),'black',ry=ry)
            if i%4==2:B(.075,.075,.018,(u[0],U+.47,u[1]),'black',ry=ry,rz=pi/4)
    rail((XT+.06,ZP-.07),(XR+.08,ZP-.07));rail((XR+.08,ZM+.02),(XR+.08,ZP-.07));rail((XT+.06,ZT+.02),(XT+.06,ZP-.07))
    # steps, front and back; the middle arch opens to the garden
    t.steps(-.85,.85,5.3,1,2,'terra');t.steps(2.2,4.0,-8.0,-1,2,'terra')
    for x in np.arange(-.77,.8,.155):tile_(sm,x,-.085,5.318,.15,int(round(x*7))%4)
    for w,c,at,y in((2,-.95,ZT,1.85),(2,.95,ZT,1.85),(0,4.05,ZB,1.85),(2,2.95 if 0 else 3.0,ZM,U+1.8)):p=t.pt(w,c,y,at,.12);B(.15,.24,.15,p,'black');B(.20,.03,.20,(p[0],y+.14,p[2]),'black');B(.03,.03,.12,t.pt(w,c,y+.19,at,.06),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];fine=n in('living','dining','main','entry','nook')
        for w in range(4):
            x,hi=(x0,x1) if w in(0,2) else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.02,(x+p)/2,.06,.01)
                x=k
        if fine:   # dark beams, painted here and there, on carved brackets
            m=g((r,4),'darkw');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(3,round(L/.80))
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;vic.bx(m,'darkw',*((.15,.17,Zr) if al else (Xr,.17,.15)),((u,y+h-.085,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.085,u)))
                for e in(-1,1):
                    for k_,l in((0,.34),(1,.20)):vic.bx(m,'darkw',*((.12,.08,l) if al else (l,.08,.12)),((u,y+h-.21-.075*k_,((z0 if e<0 else z1)-e*l/2)) if al else (((x0 if e<0 else x1)-e*l/2),y+h-.21-.075*k_,u)))
REG=dict(n='Spanish Revival house',model='Spanish Revival house',style='Spanish Revival',look=10,after='villa',heat='rad(BZ)',tp="[('bt_hold',BR),('bt_porc',None)]",ent=['entry',0,3.2,0],
 note='In the 1920s many Americans in California and Florida wanted houses like the old ones of Spain and Mexico. Thick white walls and tile roofs keep a house cool, so the style suited the sun as well as the eye.',
 hs=dict(sky='sky',yr=1926,sz='Large',d='White walls, a roof of clay tiles and a square tower to walk in through. A great arched window lights a living room under dark beams, the stairs are faced with painted tiles, and there is a terrace on top of the arched porch.'),
 lot="""n='Spanish Revival house',D=18.4,gy=.45,dx=10.6,px=0,front=(0,6.15),drive=(-1.5,1.5),ground='lawn',yard='spanish',lab=9.2,letter='mblack',
  body=[(-7.02,-1.42,-5.12,5.02),(-1.42,7.02,-5.12,3.52),(-1.42,1.42,3.5,4.02),(-7.5,-7.0,1.8,2.6)],flat=[(-1.3,1.3,4.0,5.3),(1.44,7.16,3.5,5.62),(-1.0,6.0,-8.0,-5.1)],step=[(-.85,.85,5.25,5.95,-.02,-.45),(2.2,4.0,-8.65,-7.95,-.45,-.02)],
  low=[(1.44,1.80,5.2,5.62,0,2.4),(3.1,3.46,5.25,5.6,0,2.4),(5.0,5.36,5.25,5.6,0,2.4),(6.8,7.16,5.2,5.62,0,2.4)],
  path=[(0,6.1),(0,4.8)],back=[(3.1,-9.5),(3.1,-8.0),(3.1,-6.4)],wstep=[(-1.0,1.0,5.25,6.1),(2.05,4.15,-8.8,-7.9)],edge=[(-7.5,-1.3,-5.12,5.02),(-1.42,7.16,-5.12,5.62),(-1.1,6.1,-8.1,-5.1)],
  lamps=[(-.95,4.3,1.85,.7),(.95,4.3,1.85,.7),(4.3,4.6,2.5,.6),(4.05,-5.4,1.85,.6)],park=[('car_classic',10.6,.6,'#d8c7a0',pi*0,.0)]""",
 yard="('binga',7.75,-3.6,P/2),('binre',7.75,-2.8,P/2),('binco',7.75,-2.0,P/2),('gmetr',7.3,-.6,P/2),('acout',-5.8,-5.8,P),('moliv',-1.95,5.75,0),('oljar',-2.9,5.7,.4),('oljas',1.05,5.0,0),('mtben',-4.6,-7.4,.0),('mboug',-6.2,5.45,0),('mlemt',-2.4,-6.3,0)")
