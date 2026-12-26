"""The Craftsman bungalow: low roofs, a deep porch, dark woodwork, a finished basement, a workshop and a garage"""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.40,.28,.18);TIL=(.70,.69,.66);CON=(.45,.44,.42);G=0;C=-2.7;EXT=7;WOOD='walnut'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.75:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
B_=dict(y=C,h=2.35)
PLAN=dict(H=2.75,tx=.095,u0=.73,hdri='je_gray_park',style='craft',ground=1,gy=-.75,lot=[1.5,0,8.2,5.5],path=[-1.4,.75,8.55],foot=[1.5,.9,8.2,6.2],drive=[6.7,2.45,5.2],rooms=[
 R('living','Living room',-6.5,-.5,.4,5,OAK,.45),R('dining','Dining room',-.38,3.6,.4,5,OAK,-.45),R('kitchen','Kitchen',-.58,3.6,-5,.28,OAK,-.5),R('hall','Back hall',-2.9,-.7,-5,.28,OAK,0.),
 R('bed','Bedroom',-6.5,-3.02,-5,-1.9,OAK,.5),R('closet','Closet',-6.5,-5.1,-1.78,.28,OAK,.3),R('bath','Bathroom',-4.98,-3.02,-1.78,.28,TIL,.3),
 R('porch','Front porch',-6.64,.9,5.14,7.6,(.40,.36,.33),.35,G,2.6),R('deck','Back deck',-3.4,3.74,-8.5,-5.14,(.42,.31,.22),pi-.35),R('garage','Garage',3.72,9.6,-1,5,CON,-.5),
 R('den','Basement den',-2.9,3.6,-5,2.2,OAK,-.5,C,2.35),R('guest','Basement bedroom',-6.5,-3.02,-5,-.9,OAK,.5,C,2.35),R('gcloset','Basement closet',-6.5,-3.02,-.78,.7,OAK,.5,C,2.35),R('bbath','Basement bathroom',-6.5,-3.02,.82,2.9,TIL,.5,C,2.35),R('shop','Workshop',-2.9,3.6,2.32,5,CON,-.4,C,2.35),R('drive','Driveway',4.2,9.2,5.14,9.6,CON,2.75,G,2.6),R('mech','Furnace room',-6.5,-3.02,3.02,5,CON,.5,C,2.35)],
 win=[(0,2,-5.7,-3.0,.75,2.12,3),(0,1,1.0,1.75,1.25,2.12,1),(0,1,3.65,4.4,1.25,2.12,1),(1,2,.55,2.75,.75,2.12,3),(2,0,1.5,3.1,1.12,2.12,2),(2,3,-3.6,-2.2,1.12,2.12,2),(4,0,-5.6,-3.9,.75,2.12,2),(4,1,-4.3,-2.9,.75,2.12,2),(5,1,-1.15,-.45,1.25,2.12,1),(9,3,.6,2.0,1.12,2.05,2),(9,0,7.4,8.8,1.12,2.05,2),
  (10,3,-3.8,-2.6,1.94,2.24,1),(10,3,-1.0,.2,1.94,2.24,1),(11,1,-3.6,-2.4,1.94,2.24,1),(13,1,1.5,2.3,1.94,2.24,1),(14,2,1.6,2.8,1.94,2.24,1)],
 doors=[(0,1,1.3,4.1,2.25),(1,2,.5,1.4,2.12),(0,3,-2.75,-1.85,2.12),(3,4,-3.3,-2.45,2.12),(4,5,-6.2,-5.4,2.12),(3,6,-1.2,-.35,2.12),(3,2,-4.9,-4.1,2.12),(0,7,-1.9,-.95,2.12),(2,8,.2,1.1,2.12),(3,8,-2.6,-1.75,2.12),(2,9,-.75,.1,2.12),
  (10,11,-3.4,-2.55,2.05),(11,12,-5.2,-4.35,2.05),(10,13,1.15,1.95,2.05),(10,14,.9,1.8,2.05),(9,15,4.35,9.05,2.2),(14,16,3.5,4.4,2.05)],
 out={7:(0,4,5),8:(2,5),15:(0,5)},bare=[(7,0,-6.7,-6.64),(8,2,3.74,3.8)],sky=[],
 stairs=[dict(a=10,b=3,x0=-1.72,x1=-.72,z0=-4.0,z1=-.4,ax=1,s=-1,n=13,well=[-1.72,-.72,-4.0,-.75],rail=1)])
X0,X1,Z0,Z1=-6.64,3.74,-5.14,5.14;GX0,GX1,GZ0=3.74,9.74,-1.14;EV=3.0;SL=.40;GD=(4.35,9.05,2.2)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);gy=-.75;s.box(X0,X1,Z0,Z1,gy,EV-.03,skip=(3,2,0))   # the walls under the eaves stop just below the slates
    s.wall(3,3,Z0,GZ0,gy,-.10,X1);s.wall(3,0,Z0,GZ0,-.10,EV-.03,X1)
    s.wall(0,3,X0,X1,gy,-.10,Z0);s.wall(0,0,X0,-3.4,-.10,EV,Z0);s.wall(0,0,-3.4,X1,2.75,EV,Z0)
    s.wall(2,3,X0,X1,gy,-.10,Z1);s.wall(2,0,.9,X1,-.10,EV,Z1);s.wall(2,0,X0,.9,2.6,EV,Z1)
    s.box(GX0,GX1,GZ0,Z1,gy,EV,skip=(1,2,3));s.box(GX0,GX1,GZ0,Z1,gy,EV-.05,skip=(0,1,2));s.wall(2,3,GX0,GX1,gy,-.10,Z1);s.wall(2,0,GX0,4.2,-.10,EV,Z1);s.wall(2,0,9.2,GX1,-.10,EV,Z1);s.wall(2,0,4.2,9.2,2.6,EV,Z1)
    # the driveway: level outside the garage, then down to the street between low walls
    z0,z1,z2,yb,t=Z1,9.6,14.2,-.70,.28;dn=(0,yb,z2-z1);L=np.hypot(yb,z2-z1);up=unit((0,z2-z1,-yb));p=[(0,t-gy),(0,0),(z1-z0,0),(z2-z0,-yb),(z2-z0,t-gy)]
    s.PL.append((EXT,26,(4.2,0,z1),(1,0,0),unit(dn),5.0,L,up,CON,[]))
    for a,b in((4.06,4.2),(9.2,9.34)):
        s.wall(1,3,z0,z2,gy,t,a,p);s.wall(3,3,z0,z2,gy,t,b,p);s.wall(2,3,a,b,gy,t+yb,z2)
        s.PL.append((EXT,23,(a,t,z0),(1,0,0),(0,0,1),b-a,z1-z0,(0,1,0),COL[3],[]));s.PL.append((EXT,23,(a,t,z1),(1,0,0),unit(dn),b-a,L,up,COL[3],[]))
    s.gable_z(X0,X1,Z0,Z1,EV,SL,.75,.75,cut=((1,GZ0,Z1),));s.gable_z(GX0+.0,GX1,GZ0,Z1,EV-.02,SL,.6,.6,cut=((-1,GZ0-.6,Z1),));s.gable_z(-6.64,.9,5.69,7.6,2.78,.36,.6,.55,walls=(2,))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,-.75);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        W=b-a;c=(a+b)/2;small=hi-lo<.5;n=max(1,round(W/.85))
        if not small:
            for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.014,.12,hi-lo,.03)
            bar(w,c,hi+.08,at,.02,W+.36,.16,.045);bar(w,c,hi+.17,at,.04,W+.42,.03,.09);bar(w,c,lo-.03,at,.04,W+.32,.06,.10)
        t.sash(glass,w,a,b,lo,hi,at)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.07,.07,hi-lo,.05)
        if not small:   # small panes across the top
            y=hi-.34;bar(w,c,y,at,-.07,W,.035,.03)
            for i in range(n):
                for k in(1,2):bar(w,a+W*(i+k/3)/n,(y+hi)/2,at,-.07,.022,.34,.025)
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,GZ0,X1),(3,GZ0,Z1,GX1),(0,GX0,GX1,GZ0),(2,GX0,GX1,Z1),(2,.9,X1,Z1)):
        if (w,at)!=(0,Z0):bar(w,(a+b)/2,-.10,at,.02,b-a+.05,.18,.05)
        bar(w,(a+b)/2,EV-.16,at,.02,b-a+.04,.20,.045)
    for x,z in((X0,Z0),(X0,Z1),(X1,Z0),(GX1,GZ0),(GX1,Z1),(X1,Z1)):B(.15,3.0,.15,(x,1.40,z))
    def gable(cx,hw,ev,sl,ov,zs,big):   # rakes, triangle brackets, rafter tails
        ry=ev+hw*sl;G_=hw+ov
        for z,q in zs:
            t.rake(cx,G_,ry,sl,z+q*(.75 if big>1 else .6 if big else .55)-q*.03,.24,gl=hw if big==1 and q<0 else None)
            for e in((-1,-.5,0,.5,1) if big>1 else (-1,0,1)):
                x=cx+e*hw*.93;y=ry-abs(x-cx)*sl-.30;o=.66 if big>1 else .5;B(.09,.10,o,(x,y,z+q*o/2));B(.09,.55,.08,(x,y-.28,z+q*.05));B(.075,.075,o*1.12,(x,y-.26,z+q*o*.45),rx=q*.72)
    gable((X0+X1)/2,(X1-X0)/2,EV,SL,.75,((Z1,1),(Z0,-1)),2);gable((GX0+GX1)/2,(GX1-GX0)/2,EV-.02,SL,.6,((Z1,1),(GZ0,-1)),1);gable(-2.87,3.77,2.78,.36,.6,((7.6,1),),0)
    def tails(x,q,z0,z1,y,ov):
        for z in np.arange(z0+.1,z1,.55):B(ov,.12,.05,(x+q*ov/2,y-ov*SL/2-.10,z),rz=-q*np.arctan(SL))
    tails(X0,-1,Z0-.6,Z1+.6,EV,.72);tails(X1,1,Z0-.6,GZ0-.7,EV,.72);tails(GX1,1,GZ0-.5,Z1+.5,EV,.57)
    # attic window
    cx=(X0+X1)/2;y0,y1=3.72,4.42
    for q in(-1,0,1):
        a=cx+q*.62-.27;t.sash(glass,2,a,a+.54,y0,y1,Z1+.115)
    for q in np.arange(-1.5,1.6,1):bar(2,cx+q*.62,(y0+y1)/2,Z1,.02,.09,y1-y0+.1,.04)
    for y in(y0-.05,y1+.05):bar(2,cx,y,Z1,.02,2.1,.10,.05)
    # porch: brick piers, tapered columns, a heavy beam
    zf=7.42;st=(-2.15,-.65)
    for x in(-6.42,st[0]-.32,st[1]+.32,.68):
        bx(g(EXT,'brickt'),'brickt',.56,1.78,.56,(x,.13,zf));B(.66,.08,.66,(x,1.05,zf))
        P=[];
        for y,s_ in((1.09,.20),(2.36,.135)):P+=[(x-s_,y,zf-s_),(x+s_,y,zf-s_),(x+s_,y,zf+s_),(x-s_,y,zf+s_)]
        P=np.array(P);Q=[];N=[]
        for i in range(4):j=(i+1)%4;Q+=[P[i],P[j],P[4+j],P[4+i]];n=((0,0,-1.),(1.,0,0),(0,0,1.),(-1.,0,0))[i];N+=[n]*4
        F=np.concatenate([[[k,k+2,k+1],[k,k+3,k+2]] for k in range(0,16,4)]);t.m.add('ext',np.array(Q),F,np.zeros((16,2)),N=np.array(N))
        B(.40,.07,.40,(x,2.39,zf))
    B(7.75,.34,.24,(-2.87,2.60,zf));[B(.24,.34,2.3,(x,2.60,6.3)) for x in(-6.42,.68)];B(7.80,.34,.10,(-2.87,2.775,7.57));[B(.10,.34,2.42,(x,2.775,6.37)) for x in(-6.61,.87)]
    def rail(a,b,al,at):
        p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));r=0 if al else pi/2;c=(a+b)/2;B(b-a,.06,.12,p(c,.86),ry=r);B(b-a,.05,.06,p(c,.14),ry=r)
        for u in np.arange(a+.08,b-.03,.14):B(.05,.70,.03,p(u,.50),ry=r)
    rail(-6.14,st[0]-.6,True,zf);rail(st[1]+.6,.4,True,zf) if .4-(st[1]+.6)>.2 else None;rail(5.2,7.14,False,-6.52);rail(5.2,7.14,False,.78)
    bx(g(EXT,'brickt'),'brickt',st[0]+6.7,.66,.16,((st[0]-6.7)/2,-.43,7.60));bx(g(EXT,'brickt'),'brickt',.95-st[1],.66,.16,((st[1]+.95)/2,-.43,7.60))
    for x in(-6.66,.92):bx(g(EXT,'brickt'),'brickt',.16,.66,2.4,(x,-.43,6.36))
    B(7.7,.10,.10,(-2.87,-.052,7.655));t.steps(st[0],st[1],7.62,1)
    for x in(st[0]-.16,st[1]+.16):bx(g(EXT,'brickt'),'brickt',.30,.50,1.05,(x,-.50,8.1));B(.38,.06,1.1,(x,-.22,8.1))
    # deck
    dz=-8.5
    for x in(-3.32,3.66):rail(-8.4,-5.2,False,x)
    rail(-3.3,-.8,True,-8.42);rail(1.0,3.6,True,-8.42);t.steps(-.8,1.0,-8.52,-1)
    for x in(-3.32,-.84,1.04,3.66):B(.11,1.05,.11,(x,.5,-8.42));B(.15,.03,.15,(x,1.03,-8.42))
    B(7.2,.2,.05,(.17,-.11,-8.52));[B(.05,.2,3.4,(x,-.11,-6.8)) for x in(-3.42,3.76)]
    for a_,b_ in((-3.42,-.80),(1.0,3.76)):t.skirt(a_,b_,True,-8.50,-1)
    t.skirt(-8.5,-5.16,False,-3.42,-1);t.skirt(-8.5,-5.16,False,3.76,1)
    # the frame round the garage door; the door itself is a piece of its own
    a,b,h=GD;c=(a+b)/2
    for q in(a-.073,b+.073):bar(2,q,h/2-.35+.3,Z1,.014,.14,h+.1,.03)
    bar(2,c,h+.09,Z1,.02,b-a+.42,.18,.05);bar(2,c,h+.19,Z1,.05,b-a+.5,.03,.12)
    B(b-a,.03,.10,(c,-.017,Z1-.045),'white')
    for q in(-1,1):t.lathe([(.05,0),(.09,.03),(.085,.20),(.03,.26),(0,.27)],(c+q*2.72,1.85,Z1+.12),12)
    # chimney
    bx(g(EXT,'brickt'),'brickt',.62,6.6,1.35,(X0-.22,2.55,2.7));bx(g(EXT,'brickt'),'brickt',.75,.14,1.48,(X0-.22,5.7,2.7));B(.5,.05,1.2,(X0-.22,5.9,2.7))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('shop','garage','mech'):continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];up=r<10
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    c=(x+p)/2;L=p-x;put(r,w,L,.17,.02,c,.085,.010);put(r,w,L,.02,.028,c,.18,.014)
                    if q[0]=='dining':   # battens and a plate rail
                        put(r,w,L,.09,.022,c,1.50,.011);put(r,w,L,.03,.09,c,1.56,.045);n=max(1,round(L/.42))
                        if L>.3:[put(r,w,.05,1.28,.016,x+.03+(L-.06)*i/n,.83,.008) for i in range(n+1)]
                x=k
            if up and q[0]!='closet':put(r,w,hi-lo,.10,.02,(lo+hi)/2,h-.36,.010);put(r,w,hi-lo,.025,.04,(lo+hi)/2,h-.30,.02)
            put(r,w,hi-lo,.09,.03,(lo+hi)/2,h-.045,.015)
    for r,nx,nz in((0,3,1),(1,2,1)):   # beams across the ceiling
        x0,x1,z0,z1=RMS[r][2:6];h=HH[r];m=g((r,4),WOOD)
        for i in range(1,nx+1):vic.bx(m,WOOD,.17,.15,z1-z0,(x0+(x1-x0)*i/(nx+1),h-.075,(z0+z1)/2))
        for i in range(1,nz+1):vic.bx(m,WOOD,x1-x0,.13,.15,((x0+x1)/2,h-.065,z0+(z1-z0)*i/(nz+1)))
    # half walls and tapered posts in the opening to the dining room
    m=g((0,3),WOOD)
    for z in(1.55,3.85):vic.bx(m,WOOD,.30,.92,.50,(-.44,.46,z));vic.bx(m,WOOD,.36,.04,.56,(-.44,.94,z));vic.bx(m,WOOD,.17,1.29,.17,(-.44,1.605,z))
