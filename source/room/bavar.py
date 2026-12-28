"""A Bavarian farmhouse of the 1790s: thick white walls with painted window frames, a long carved balcony under a wide roof, a little bell on the ridge, and the barn under the same roof. Our own design in the manner of the region."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from lodge import log
from chalet import plank,BAL
PIN=(.55,.40,.25);STO=(.52,.50,.46);TIL=(.62,.60,.56);G=0;EXT=16;WOOD='pine';U=2.96;H1,H2=2.66,2.55;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-6.0,6.0,-5.0,5.0;HL,HR=-1.25,1.25
PLAN=dict(H=H1,tx=.08,u0=.73,hdri='je_gray_park',style='bavar',rail='pine',ground=1,gy=GY,lot=[0,-3.2,9.4,13.0],path=[0,0,8.4],foot=[0,-3.2,7.2,10.4],rooms=[
 R('hall','Hall',HL,HR,C,D,STO,0),R('stube','Sitting room',A,-1.37,.3,D,PIN,.6),R('kitchen','Kitchen',A,-1.37,C,.18,STO,.6),R('parlor','Music room',1.37,B_,1.2,D,PIN,-.6),R('bath','Bathroom',1.37,3.6,-1.0,1.08,TIL,-.5),R('pantry','Pantry',3.72,B_,-1.0,1.08,STO,-.5),R('mud','Boot room and laundry',1.37,B_,C,-1.12,STO,-.5),
 R('barn','Barn workshop',A,B_,-11.4,-5.12,PIN,.6,G,5.45),
 R('landing','Upstairs hall',HL,HR,C,D,PIN,0,U,H2),R('main','Main bedroom',A,-1.37,.9,D,PIN,.6,U,H2),R('dress','Dressing room',A,-3.9,-1.1,.78,PIN,.5,U,H2),R('bathu','Upstairs bathroom',-3.78,-1.37,-1.1,.78,TIL,.4,U,H2),R('two','Second bedroom',A,-1.37,C,-1.22,PIN,.6,U,H2),
 R('three','Third bedroom',1.37,B_,2.0,D,PIN,-.6,U,H2),R('lib','Library',1.37,B_,-1.7,1.88,PIN,-.5,U,H2),R('four','Fourth bedroom',1.37,B_,C,-1.82,PIN,-.6,U,H2),
 R('porch','Front step',-1.7,1.7,5.14,6.3,STO,.1,G,2.7),R('balc','Long balcony',A-.14,B_+.14,5.14,6.3,PIN,.1,U,H2),R('terrace','Garden terrace',-9.2,-6.14,-4.6,.6,STO,-.5,G,2.7),R('byard','Barn step',-1.6,1.6,-13.0,-11.54,STO,pi,G,2.7)],
 win=[(1,2,-5.1,-4.1,.85,2.1,2),(1,2,-3.2,-2.2,.85,2.1,2),(1,1,.95,1.85,.85,2.1,2),(1,1,3.2,4.1,.85,2.1,2),(2,1,-4.1,-3.1,1.08,2.1,2),(3,2,2.2,3.2,.85,2.1,2),(3,2,4.1,5.1,.85,2.1,2),(3,3,2.5,3.5,.85,2.1,2),(5,3,-.35,.35,1.2,2.1,1),(6,3,-3.6,-2.6,1.08,2.1,2),
  (7,1,-10.1,-9.1,1.1,2.1,2),(7,1,-7.4,-6.4,1.1,2.1,2),(7,3,-10.1,-9.1,1.1,2.1,2),(7,3,-7.4,-6.4,1.1,2.1,2),
  (9,2,-5.0,-4.1,.75,2.0,2),(9,1,1.5,2.4,.75,2.0,2),(9,1,3.4,4.3,.75,2.0,2),(10,1,-.5,.2,1.05,2.0,1),(12,1,-4.3,-3.4,.75,2.0,2),(12,1,-2.7,-1.8,.75,2.0,2),(13,2,4.1,5.0,.75,2.0,2),(13,3,3.0,3.9,.75,2.0,2),(14,3,-.4,.6,.75,2.0,2),(15,3,-4.4,-3.5,.75,2.0,2),(15,3,-2.9,-2.1,.75,2.0,2)],
 doors=[(0,1,2.2,3.05,2.05),(1,2,-4.5,-3.3,2.1),(0,2,-4.2,-3.35,2.05),(0,3,2.9,3.75,2.05),(0,6,-4.45,-3.6,2.05),(4,6,2.0,2.8,2.05),(5,6,4.5,5.3,2.05),(6,7,3.0,3.9,2.05),(0,16,-.5,.5,2.12),(2,18,-1.7,-.75,2.05),(7,19,-.9,.9,2.3),
  (8,9,2.9,3.7,2.05),(9,10,-5.3,-4.5,2.05),(8,11,-.5,.3,2.05),(8,12,-4.3,-3.5,2.05),(8,13,3.1,3.9,2.05),(8,14,1.05,1.80,2.05),(8,15,-4.4,-3.6,2.05),(8,17,-.42,.42,2.08),(9,17,-3.05,-2.2,2.05),(13,17,2.2,3.05,2.05)],
 out={16:(5,),17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=.32,x1=HR,z0=-3.25,z1=.95,ax=1,s=-1,n=16,well=[.32,HR,-3.25,.60],rail=1,main=1)])
import base as Bs
Bs.cellar(PLAN,[('base','Vaulted cellar',-6.0,1.25,-5.0,1.4,Bs.ST,.5,'vault'),('mech','Boiler room',1.37,6.0,-5.0,-.6,Bs.CO,-.5,'plain')],[(0,1,-4.4,-3.55,2.05)],Bs.below(0,.32,HR,-3.25,rail=1,under=1))
X=6.14;ZB,ZF=-11.54,5.14;ZM=-5.06;EV=U+H2+.10;SL=.42;OV=1.20;OF=1.75;RY=EV+X*SL;TY=.95;LT=2.55
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((1,ZM,ZF,-X),(2,-X,X,ZF),(3,ZM,ZF,X)):W(w,0,a,b,GY,EV-(.05 if w!=2 else 0),at)
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZM,-X),(3,ZB,ZM,X)):W(w,0,a,b,GY,TY,at);W(w,1,a,b,TY,EV-(.05 if w else 0),at)
    s.gable_z(-X,X,ZB,ZF,EV,SL,OV,OF)
    W(2,3,-1.7,1.7,GY,-.03,6.3);W(1,3,ZF,6.3,GY,-.03,-1.7);W(3,3,ZF,6.3,GY,-.03,1.7)
    W(0,3,-9.2,-X,GY,-.03,-4.6);W(2,3,-9.2,-X,GY,-.03,.6);W(1,3,-4.6,.6,GY,-.03,-9.2)
    W(0,3,-1.6,1.6,GY,-.03,-13.0);W(1,3,-13.0,ZB,GY,-.03,-1.6);W(3,3,-13.0,ZB,GY,-.03,1.6)
    for x,z in((-1.95,.24),(1.95,1.14)):
        for w,a,b,at in((0,x-.42,x+.42,z-.42),(2,x-.42,x+.42,z+.42),(1,z-.42,z+.42,x-.42),(3,z-.42,z+.42,x+.42)):W(w,0,a,b,RY-1.5,RY+.80,at)
def bloom(t,x0,x1,y,z,k=1.):   # geraniums along a rail: leafy tufts and red heads, some hanging over
    r=np.random.default_rng(int(abs(x0)*100)+5);n=round((x1-x0)/.17)
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n;a=.115*k*r.uniform(.85,1.2);h=.21*k*r.uniform(.8,1.25);t.lathe([(0,0),(a*.8,h*.12),(a,h*.45),(a*.62,h*.85),(0,h)],(x,y-.03,z),6,'pgre')
        for j in range(3):q=.036*k*r.uniform(.8,1.2);t.lathe([(0,-q),(q,-q*.3),(q*.9,q*.4),(0,q*.8)],(x+r.uniform(-.09,.09),y+(h*r.uniform(.35,1.05) if j else -.06),z+(.045+.075*r.random())*k),5,'pflo')
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;C_=g(EXT,'pine')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;z=(lambda q:q)(m);barn=(w in(1,3) and c<ZM);t.sash(glass,w,a,b,lo,hi,at)
        bar(w,c,m,at,-.066,.045,H,.036);bar(w,c,lo+H*.62,at,-.066,W,.030,.032)
        mt='pine' if barn else 'white'
        for q in(a-.045,b+.045):bar(w,q,m,at,.022,.09,H+.02,.05,mt)
        bar(w,c,hi+.045,at,.022,W+.18,.09,.05,mt);bar(w,c,lo-.05,at,.055,W+.26,.07,.13,'pine' if barn else 'stonec')
        if barn:continue
        # green shutters with cut hearts, and round them a painted frame: ochre pilasters, a curl on top, a keystone in rust
        ws=min(.44,W/2)
        for q in(-1,1):
            u=c+q*(W/2+.11+ws/2);bar(w,u,m,at,.045,ws,H+.02,.035,'pgre')
            for v in(-.30,.30):bar(w,u,m+v*H,at,.066,ws-.05,.06,.012,'pgre')
            bar(w,u,m,at,.066,ws-.16,.20,.010,'white')
        y=hi+.13;L=W+.30
        bar(w,c,y+.03,at,.006,L+.10,.05,.012,'poch');bar(w,c,y+.09,at,.006,L+.22,.05,.012,'pred');bar(w,c,lo-.13,at,.006,L,.08,.012,'poch')
        for q in(-1,1):bar(w,c+q*(L/2-.10),lo-.21,at,.006,.10,.09,.012,'pred')
        if w==2:
            n=11
            for i in range(n):
                e=pi*(i+.5)/n;r=L*.5;bar(w,c+r*np.cos(e),y+.13+.24*np.sin(e),at,.006,pi*r/n*.92,.045,.012,'poch',rz=np.arctan2(.24*np.cos(e),-r*np.sin(e)))
            bar(w,c,y+.21,at,.008,.13,.17,.014,'pred')
            for q in(-1,1):
                for i in range(3):bar(w,c+q*(.16+.13*i),y+.20-.035*i,at,.008,.10,.045,.012,'pgre',rz=q*(.5-.35*i))
        else:bar(w,c,y+.20,at,.006,.13,.17,.014,'pred');[bar(w,c+q*.22,y+.17,at,.006,.22,.06,.012,'pgre') for q in(-1,1)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;mt='pine'
        for q in(a-.065,b+.065):bar(w,q,(lo+hi)/2,at,.03,.13,hi-lo,.06,mt)
        bar(w,c,hi+.08,at,.04,b-a+.38,.16,.08,mt);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'stonef' if lo<1 else 'pine')
        if w==2 and lo<1:
            for q in(-1,1):bar(w,c+q*.78,1.16,at,.006,.20,2.2,.012,'poch');bar(w,c+q*.78,.08,at,.010,.28,.16,.014,'pred');bar(w,c+q*.78,2.22,at,.010,.28,.10,.014,'pred')
    for x in(-X,X):   # corners painted as if built of great blocks
        s=1 if x>0 else -1
        for i in range(13):
            y=GY+.30+.45*i
            if y>EV-.3:break
            l=.46 if i%2 else .30;bar(2,x-s*l/2,y,ZF,.006,l,.40,.012,'poch');bar(3 if s>0 else 1,ZF-l/2,y,x,.006,l,.40,.012,'poch')
    for w,a,b,at in((1,ZM,ZF,-X),(2,-X,X,ZF),(3,ZM,ZF,X)):bar(w,(a+b)/2,EV-.18,at,.03,b-a+.12,.20,.07,'pine')
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZM,-X),(3,ZB,ZM,X)):   # the barn: upright boards with battens, a sill on the stone
        bar(w,(a+b)/2,TY+.06,at,.03,b-a+.10,.16,.09,'pine');bar(w,(a+b)/2,EV-.18,at,.03,b-a+.12,.20,.07,'pine')
        hs=[(p-.12,q+.12,l-.12,h+.12) for ww,p,q,l,h,aa in [*wins,*doors] if ww==w and abs(aa-at)<.2]
        for u in np.arange(a+.18,b-.05,.36):
            h=[k for k in hs if k[0]-.03<u<k[1]+.03]
            if h:
                for l,q in((TY+.14,h[0][2]),(h[0][3],EV-.22)):q-l>.1 and bar(w,u,(l+q)/2,at,.012,.05,q-l,.03,'pine')
            else:bar(w,u,(TY+EV-.08)/2,at,.012,.05,EV-TY-.36,.03,'pine')
    for x,s in((-X,-1),(X,1)):B(.10,EV-GY-.08,.16,(x+s*.03,(EV+GY)/2-.04,ZM),'pine')
    y0=U;zf=6.3   # the long balcony
    for x in np.linspace(-X+.1,X-.1,9):log(C_,'pine',(x,y0-.15,ZF-.1),(x,y0-.15,zf+.10),.075,8)
    B(2*X+.2,.10,zf-ZF+.10,(0,y0-.075,(ZF+zf)/2),'pine');B(2*X+.24,.18,.06,(0,y0-.09,zf+.06),'pine')
    for x in(-X+.07,-2.05,2.05,X-.07):
        B(.13,EV-y0+.10,.13,(x,(y0+EV)/2,zf-.05),'pine')
        for q in(-1,1):
            if abs(x+q*.35)<X:B(.075,.62,.075,(x+q*.24,EV-.24,zf-.05),'pine',rz=-q*.80)
    B(2*X-.7,.17,.15,(0,EV+.04,zf-.05),'pine')
    def rail_(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);c=(p+q)/2;ry=0 if abs(p[1]-q[1])<.01 else pi/2;B(L,.055,.12,(c[0],y0+1.02,c[1]),'pine',ry=ry);B(L,.07,.05,(c[0],y0+.12,c[1]),'pine',ry=ry);B(L,.07,.05,(c[0],y0+.90,c[1]),'pine',ry=ry);n=max(2,round(L/.185))
        for i in range(n):u=p+(q-p)*(i+.5)/n;plank(C_,'pine',(u[0],y0+.09,u[1]),.87,BAL,.024,ry=ry)
    rail_((-X+.07,zf-.05),(X-.07,zf-.05));rail_((-X+.05,ZF+.05),(-X+.05,zf-.05));rail_((X-.05,ZF+.05),(X-.05,zf-.05))
    for x0,x1 in((-5.8,-2.25),(-1.8,1.8),(2.25,5.8)):L=x1-x0;c=(x0+x1)/2;B(L,.19,.21,(c,y0+.90,zf+.115),'pine');B(L-.05,.02,.16,(c,y0+.985,zf+.115),'soil');bloom(t,x0+.1,x1-.1,y0+1.0,zf+.13)
    for x0,x1 in((-1.15,1.15),):bloom(t,x0,x1,EV+1.20,ZF+.66,.75)
    # under the roof: long beams with stepped ends, carved boards along the gable, a loft door with a small balcony before it
    for z,e in((ZF+OF,1),(ZB-OF,-1)):
        for x in(-X+.08,-X/2,0,X/2,X-.08):
            yb=RY-abs(x)*SL-.20
            for j,(l,h) in enumerate(((OF-.10,.20),(OF-.55,.18),(OF-.95,.16))):B(.19,h,l+.1,(x,yb-.02-.18*j,(ZF if e>0 else ZB)+e*l/2),'pine')
        t.rake(0,X+OV,RY,SL,z-e*.03,.26,.05,gl=None);a=np.arctan(SL)
        for q in(1,-1):
            l=(X+OV)*np.hypot(1,SL);n=round(l/.20)
            for i in range(n):u=(i+.5)/n*(X+OV);B(.13,.13,.024,(q*u,RY-u*SL-.29,z-e*.03),'pgre',rz=-q*a+pi/4)
    for x in(-1,1):
        for z in np.arange(ZB-OF+.3,ZF+OF,.72):B(OV-.05,.13,.10,(x*(X+OV/2),EV-OV/2*SL-.15,z),'pine',rz=-x*np.arctan(SL))
        B(.05,.16,ZF-ZB+2*OF,(x*(X+OV-.02),EV-OV*SL-.08,(ZF+ZB)/2),'pine')
    for e,z in((1,ZF),(-1,ZB)):
        for x in np.arange(-X+.35,X,.40):h=RY-abs(x)*SL-EV-.06;h>.12 and B(.05,h,.03,(x,EV+h/2,z+e*.012),'pine')
    y=EV+.42;B(1.04,1.60,.07,(0,y+.78,ZF+.035),'pgre');B(.03,1.56,.02,(0,y+.78,ZF+.080),'pine')
    for q in(-1,1):B(.12,1.72,.10,(q*.58,y+.80,ZF+.05),'pine');B(.16,.18,.012,(q*.26,y+1.10,ZF+.076),'white')
    B(1.40,.14,.11,(0,y+1.68,ZF+.05),'pine')
    B(2.6,.08,.66,(0,y-.06,ZF+.33),'pine');[B(.10,.12,.70,(x,y-.15,ZF+.33),'pine') for x in(-1.0,0,1.0)];B(2.6,.05,.10,(0,y+.78,ZF+.62),'pine');B(2.6,.06,.05,(0,y+.06,ZF+.62),'pine')
    for i in range(14):plank(C_,'pine',(-1.21+i*.186,y+.04,ZF+.62),.72,BAL,.024)
    for q in(-1,1):B(.05,.06,.56,(q*1.27,y+.78,ZF+.34),'pine');[plank(C_,'pine',(q*1.27,y+.04,ZF+.16+.18*i),.72,BAL,.024,ry=pi/2) for i in range(3)]
    # the bell on the ridge that called everyone in from the fields
    bz=3.0;B(.66,.55,.66,(0,RY+.10,bz),'pine')
    for q in(-1,1):
        for r_ in(-1,1):B(.08,.72,.08,(q*.25,RY+.72,bz+r_*.25),'pine')
        B(.66,.07,.07,(0,RY+1.06,bz+q*.25),'pine')
    t.lathe([(0,RY+1.86),(.05,RY+1.80),(.16,RY+1.42),(.36,RY+1.18),(.58,RY+1.07),(0,RY+1.07)],(0,0,bz),8,'slate');t.lathe([(0,0),(.16,0),(.13,.07),(.10,.20),(.06,.27),(0,.28)],(0,RY+.70,bz),14,'brass');B(.04,.10,.04,(0,RY+1.01,bz),'black');t.lathe([(0,0),(.012,0),(.012,.30),(.05,.34),(.012,.38),(0,.50)],(0,RY+1.82,bz),8,'brass')
    for x,z in((-1.95,.24),(1.95,1.14)):
        B(1.06,.07,1.06,(x,RY+.98,z),'pine');[B(.10,.18,.10,(x+a_*.32,RY+.87,z+b_*.32),'white') for a_ in(-1,1) for b_ in(-1,1)]
    t.steps(-.95,.95,6.3,1,2,'stonef');t.steps(-1.2,1.2,-13.0,-1,2,'stonef');t.steps(-8.4,-7.0,.6,1,2,'stonef')
    for w,c,at,y in((2,-1.12,ZF,1.8),(2,1.12,ZF,1.8),(0,-1.25,ZB,1.9),(1,-.45,-X,1.8),(2,.72,ZF,U+1.75)):p=t.pt(w,c,y,at,.11);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],y+.12,p[2]),'black');B(.03,.03,.11,t.pt(w,c,y+.16,at,.05),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wood=n in('hall','stube','parlor','landing','main','two','three','four','lib')
        if n=='barn':   # posts along the walls, tie beams and braces: the barn's own frame
            m=g((r,4),'pine')
            for z in(-10.9,-8.26,-5.62):
                vic.bx(m,'pine',x1-x0,.22,.18,(0,y+h-.13,z))
                for s,x in((1,x0+.10),(-1,x1-.10)):vic.bx(m,'pine',.18,h-.24,.18,(x,y+(h-.24)/2,z));vic.bx(m,'pine',.12,1.25,.12,(x+s*.46,y+h-.66,z),rz=-s*.80)
            for x in(-3.0,0,3.0):vic.bx(m,'pine',.13,.15,z1-z0,(x,y+h-.075,(z0+z1)/2))
            continue
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'pine');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.13,.02,(x+p)/2,.065,.01)
                x=k
            if wood:vic.bx(m,'pine',hi-lo,.07,.045,pt((lo+hi)/2,h-.045,.022),ry=ry)
        if wood or n=='kitchen':
            m=g((r,4),'pine');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(2,round(L/.95));e=(1.0 if n in('stube','parlor') else .7)
            for i in range(N):u=(x0 if al else z0)+L*(i+.5)/N;d=.15;vic.bx(m,'pine',*((.14,d,Zr) if al else (Xr,d,.14)),((u,y+h-d/2,(z0+z1)/2) if al else ((x0+x1)/2,y+h-d/2,u)))
            if n in('stube','parlor'):vic.bx(m,'pine',*((Xr,.20,.22) if al else (.22,.20,Zr)),((x0+x1)/2,y+h-.24,(z0+z1)/2))   # the great beam that carries the others
REG=dict(n='Bavarian farmhouse',model='Bavarian farmhouse',style='Bavarian',look=5,after='chalet',heat='rad()',tp="[('bt_wood',None)]",ent=['porch',0,5.9,0],
 note='People, animals and hay shared one long roof, so in deep snow nobody had to go outside to feed the cows. On farms in the Alps a little bell on the roof called everyone in to eat.',
 hs=dict(sky='sky2',yr=1790,sz='Large',d='A white farmhouse with painted window frames, green shutters and a flower balcony, and the barn under the same wide roof. Inside: a paneled sitting room with a tiled stove and corner bench, a zither in the music room, painted beds and cupboards, a vaulted cellar, and a barn that is now a woodworking shop.'),
 lot="""n='Bavarian farmhouse',D=17.4,gy=.45,dx=10.0,px=0,front=(0,7.1),drive=(-4.6,-1.6),ground='lawn',yard='bavar',lab=9.8,letter='mgreen',
  body=[(-6.3,6.3,-11.7,5.3)],flat=[(-1.7,1.7,5.1,6.3),(-9.2,-6.1,-4.6,.6),(-1.6,1.6,-13.0,-11.5)],step=[(-.95,.95,6.25,6.95,-.02,-.45),(-1.2,1.2,-13.65,-12.95,-.45,-.02),(-8.4,-7.0,.55,1.25,-.02,-.45)],low=[],
  path=[(0,7.1),(0,5.5)],back=[(0,-14.4),(0,-13.0),(0,-11.6)],wstep=[(-1.1,1.1,6.25,7.1),(-1.35,1.35,-13.8,-12.9),(-8.55,-6.85,.5,1.4)],edge=[(-6.3,6.3,-11.7,5.3),(-1.8,1.8,5.1,6.4),(-9.3,-6.1,-4.7,.7),(-1.7,1.7,-13.1,-11.6)],
  lamps=[(-1.12,5.4,1.8,.6),(1.12,5.4,1.8,.6),(-1.25,-11.8,1.9,.5),(-6.4,-.45,1.8,.5)],park=[('car_wagon',10.0,-1.2,'#3f5a46',pi*0,.0)]""",
 yard="('binga',6.95,-3.6,P/2),('binre',6.95,-2.8,P/2),('binco',6.95,-2.0,P/2),('gmetr',6.55,-.6,P/2),('acout',6.9,-5.9,P/2),('firwd',-6.8,-7.2,-P/2),('firwd',-6.8,-9.8,-P/2),('by_gar',-7.7,-3.0,0,0),('by_may',-9.4,7.2,0),('lo_bnc',3.6,5.75,0),('bfeed',7.6,-14.4,0),('swing',4.4,-15.4,.2)")
