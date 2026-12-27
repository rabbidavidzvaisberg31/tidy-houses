"""An ocean-going sailboat of about twenty-three meters: a slim hull, pointed at both ends, a low house of dark glass, one tall mast, decks and guards all round. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from boatkit import *
TEK=(.52,.40,.28);WAL=(.46,.31,.19);TIL=(.80,.80,.78);STL=(.45,.46,.47);G=0;V=-2.12;H0,HL=1.98,1.95;GY=-1.08;EXT=12;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
F0,F1=-1.2,3.9;ZH=1.6;ZL=2.6   # the house on deck; the cabins below
PLAN=dict(H=H0,tx=.05,u0=.73,hdri='je_gray_park',style='sailb',rail='steel',ground=1,gy=GY,lot=[.9,0,13.0,5.0],path=[5.4,0,5],foot=[.9,0,11.9,2.9],rooms=[
 R('living','Saloon and galley',F0,F1,-ZH,ZH,WAL,pi/2),R('below','Passage below',-2.2,-.4,-ZL,ZL,WAL,0,V,HL),R('two','Bow cabin',-6.4,-2.32,-1.0,1.0,WAL,-pi/2,V,HL),R('bath','Washroom of the bow cabin',-4.0,-2.32,1.12,2.4,TIL,.4,V,HL),R('bath2','Washroom',-4.0,-2.32,-2.4,-1.12,TIL,.4,V,HL),
 R('three','Bunk cabin',-.28,2.6,.42,ZL,WAL,.4,V,HL),R('main','Stern cabin',-.28,2.6,-ZL,.30,WAL,-.4,V,HL),R('mech','Engine room',2.72,6.8,-ZL,ZL,STL,pi/2,V,HL),
 R('aft','Cockpit',F1+.14,7.7,-2.48,2.48,TEK,pi/2,G,2.3),R('walk','Side deck',-5.7,F1+.14,ZH+.16,2.48,TEK,pi/2,G,2.3),R('walk2','Far side deck',-5.7,F1+.14,-2.48,-ZH-.16,TEK,pi/2,G,2.3),R('fore','Bow deck',-6.9,-4.85,-ZH-.14,ZH+.14,TEK,pi/2,G,2.3),R('stern','Stern deck',7.7,9.7,-1.74,1.74,TEK,-pi/2,G,2.3)],
 win=[(0,0,.1,1.6,.95,1.72,2),(0,0,1.9,3.5,.95,1.72,2),(0,2,.1,1.6,1.10,1.72,2),(0,2,1.9,3.5,1.10,1.72,2),(0,1,-1.35,1.35,.98,1.78,3),(0,3,-1.4,-.35,.95,1.72,1),
  (5,2,.4,1.2,1.02,1.40,1),(5,2,1.5,2.3,1.02,1.40,1),(6,0,.4,1.2,1.02,1.40,1),(6,0,1.5,2.3,1.02,1.40,1),(1,0,-1.7,-.9,1.02,1.40,1),(1,2,-1.7,-.9,1.02,1.40,1),(7,0,3.4,4.2,1.02,1.40,1),(7,2,3.4,4.2,1.02,1.40,1)],
 doors=[(0,8,-.05,.80,1.92),(1,2,-.35,.35,1.88),(2,3,-3.95,-3.30,1.88),(1,4,-1.95,-1.30,1.88),(1,5,1.70,2.40,1.88),(1,6,-2.40,-1.70,1.88),(6,7,-2.40,-1.70,1.88)],
 out={8:(5,),9:(5,),10:(5,),11:(5,),12:(5,)},way=[(8,9,ZH+.18,2.47,2.2),(8,10,-2.47,-ZH-.18,2.2),(9,11,-5.68,-4.88,2.2),(10,11,-5.68,-4.88,2.2),(8,12,-1.72,1.72,2.2)],bare=[],sky=[],
 stairs=[dict(a=1,b=0,x0=F0,x1=-.40,z0=-.95,z1=1.40,ax=1,s=-1,n=10,well=[F0,-.40,-.95,1.06],rail=1,flip=1,mt='oak',frame='steel',glass=1)])
HW=2.75;BOT=-2.30;WL=-1.35;XB,XS=-3.2,6.0;BU=.40;GA=(4.9,5.9);MX=.35;MH=23.2   # half width; bottom; waterline; where the bow and the pointed stern begin; height of the bulwark; the gate; the mast
bow=Bow(EXT,XB,HW,((.66,7.45,2.4),(0.,7.05,2.5),(-.70,6.5,2.1),(WL+.10,5.9,1.8),(BOT,4.9,1.6)),6.)
bow.bulw=lambda x:BU+(.66-BU)*min(1,max(0,(XB-x)/7.3))
stn=Bow(EXT,XS,HW,((.50,6.75,2.3),(0.,6.45,2.4),(-.70,5.85,2.1),(WL+.10,5.0,2.5),(BOT,3.9,3.0)),6.,-1)
stn.bulw=lambda x:BU+.10*min(1,max(0,(x-XS)/6.7))
half=lambda x:min(HW,bow.edge(max(0,(XB-x)/7.05))[1],stn.edge(max(0,(x-XS)/6.45))[1])   # how wide the deck is
YR=2.08;NX=-4.78;YN=.30   # the roof of the house; how far the slope in front runs down, and to what height
ys=lambda x:YR+(YN-YR)*((F0-.14)-x)/((F0-.14)-NX)
ROOF2=[(-1.55,-1.2),(-1.05,-1.72),(3.6,-1.80),(5.55,-1.92),(5.95,-1.3),(5.95,1.3),(5.55,1.92),(3.6,1.80),(-1.05,1.72),(-1.55,1.2)]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;z=ZH+.14
    for w,at in((0,-z),(2,z)):W(w,0,F0-.14,F1+.14,-.02,YR-.05,at)
    W(1,0,-z,z,-.02,YR,F0-.14);W(3,0,-z,z,-.02,YR-.05,F1+.14)
    s.PL.append((EXT,22,(F0-.14,YR+.004,-z),(1,0,0),(0,0,1),F1-F0+.28,2*z,(0,1,0),ROOF,[]))
    fl=lambda x0,x1,z0,z1,y:s.PL.append((EXT,22,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),ROOF,[]))
    for q in(-1,1):fl(XB-.05,XS,*sorted((q*2.48,q*(HW-.02))),-.02)
    fl(-4.86,F0-.10,-1.80,1.80,-.02)
    # the hull: straight sides that rise past the deck, open at the gate; a hard edge at the water
    for w,at in((0,-HW),(2,HW)):
        W(w,1,XB,XS,WL+.10,.0,at);W(w,3,XB,XS,BOT,WL+.10,at)
        for a,b in(((XB,GA[0]),(GA[1],XS)) if w==2 else ((XB,XS),)):W(w,1,a,b,.0,BU,at)
    bow.planes(s.PL,(21,21,21,23));stn.planes(s.PL,(21,21,21,23))
def lines(B,a,b,y0=BU,y1=1.02):   # guards of a sailboat: steel posts, taut wires close together, a rail on top; a, b: (x,z)
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=float(np.hypot(*d))
    if L<.05:return
    ry=-np.arctan2(d[1],d[0]);c=(a+b)/2;n=max(1,round(L/1.45));B(L+.03,.032,.032,(c[0],y1,c[1]),'mirror',ry=ry);k=int(np.ceil((y1-y0)/.115))
    for i in range(1,k):B(L,.009,.009,(c[0],y0+(y1-y0)*i/k,c[1]),'steel',ry=ry)
    for i in range(n+1):p=a+d*i/n;B(.026,y1,.026,(p[0],y1/2,p[1]),'steel',ry=ry)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;M_=lambda mat:t.m if mat=='ext' else g(EXT,mat);flat=lambda mat,P,y0,y1:solid(M_(mat),mat,P,(y0,y1),1);side=lambda mat,P,z,th:[solid(M_(mat),mat,P,sorted((q*z,q*(z+th))),2) for q in(1,-1)];rd=lambda a,b,r=.010,mat='steel',n=6:rod(M_(mat),mat,a,b,r,n)
    for q in wins:pan(glass,t,*q)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.012,.06,hi-lo,.03,'steel')
        bar(w,(a+b)/2,hi+.03,at,.012,b-a+.12,.06,.03,'steel');bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.17,'steel')
    H_=[(0,*q) for q in wins]+[(1,*q) for q in doors];band=lambda *a:dband(t,g,EXT,H_,*a);z=ZH+.14
    for w,at in((0,-z),(2,z)):band(w,-1.30,3.75,.80,1.84,at,0,.28)
    band(3,-1.55,1.20,.80,1.95,F1+.14)
    for w,at in((0,-HW),(2,HW)):band(w,-2.6,5.0,-.98,-.60,at+(.006 if w else -.006),.6,.95)
    # the slope in front of the house: a painted nose, dark glass above it, cheeks of glass at the sides
    X=F0-.14;xm=-3.35;q=[np.array(v,float) for v in((xm,ys(xm),-1.30),(xm,ys(xm),1.30),(X,YR,1.62),(X,YR,-1.62))];n=np.cross(q[1]-q[0],q[2]-q[0]);glass.append(('q',[tuple(map(float,v)) for v in(q if n[0]<0 else q[::-1])]))
    P=np.array([(xm,ys(xm),-1.30),(xm,ys(xm),1.30),(NX,YN,.92),(NX,YN,-.92),(xm,0,-1.30),(xm,0,1.30),(NX,0,.92),(NX,0,-.92)]);F=[];nn=[];VV=[]
    def quad(m,mat,*p):
        p=np.array(p,float);n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);c=p.mean(0)-np.array((-2.4,.2,0));k=n@c>0;n=n if k else -n;f=np.array([[0,1,2],[0,2,3]]);m.add(mat,p,f if k else f[:,::-1],np.zeros((4,2)),N=np.tile(n,(4,1)))
    quad(t.m,'ext',P[0],P[1],P[2],P[3]);quad(t.m,'ext',P[2],P[3],P[7],P[6])
    for e in(1,-1):
        a,b=(1,2) if e>0 else (0,3);quad(t.m,'ext',P[a],P[b],P[b+4],P[a+4]);quad(M_('carglass'),'carglass',(xm,ys(xm),e*1.30),(X,YR,e*1.62),(X,.62,e*(z)),(xm,.30,e*1.34));quad(t.m,'ext',(xm,.30,e*1.34),(X,.62,e*z),(X,0,e*z),(xm,0,e*1.34))
        rd((xm,ys(xm),e*1.30),(X,YR,e*1.62),.018,'steel');rd((xm,ys(xm),e*.44),(X,YR,e*.55),.014,'black')
    rd((xm,ys(xm)+.01,-1.30),(xm,ys(xm)+.01,1.30),.018);B(.62,.05,.62,(-4.05,ys(-4.05)+.02,0),'carglass',rz=np.arctan2(YR-YN,X-NX));solid(M_('mirror'),'mirror',[(NX-.01,.29),(NX-.01,.32),(NX+.04,.33),(NX+.04,.29)],(-.92,.92),2)
    # the roof, thin and pointed, reaches back over the cockpit on two slanted legs
    y=YR+.02;flat('ext',ROOF2,y,y+.11);flat('white',[(x*.985,z_*.97) for x,z_ in ROOF2],y-.03,y);flat('mirror',[(x+(.012 if x>0 else -.012),z_*1.004) for x,z_ in ROOF2],y+.040,y+.060)
    side('ext',[(5.05,y+.02),(5.60,y+.02),(6.55,-.02),(6.25,-.02)],1.86,.05);side('lampg',[(4.2,y-.034),(5.7,y-.034),(5.7,y-.028),(4.2,y-.028)],1.2,.02)
    for i in range(3):B(.95,.02,1.5,(1.6+1.02*i,y+.122,0),'carglass')
    # the hull: a teak edge along the bulwark, a line of steel, a dark foot, the anchor
    for q in(1,-1):
        segs=((XB,GA[0]),(GA[1],XS)) if q>0 else ((XB,XS),)
        for a,b in segs:
            B(b-a,.035,.12,((a+b)/2,BU+.012,q*(HW-.045)),'oak');B(b-a,BU-.01,.02,((a+b)/2,BU/2,q*(HW-.09)));lines(B,(a+.06,q*(HW-.05)),(b-.06,q*(HW-.05)))
    for x in GA:B(.03,BU,.12,(x+(.015 if x<5 else -.015)*-1,BU/2,HW-.05))
    side('mirror',[(XB,-.16),(XS,-.24),(XS,-.21),(XB,-.11)],HW+.004,.008);side('black',[(XB,WL+.10),(XS,WL+.10),(XS,WL+.20),(XB,WL+.16)],HW+.004,.008)
    def wale(h,ya,yb):   # the line of steel runs on along both ends of the hull
        E=[(x,z) for x,z in(h.edge(u,1) for u in h.US)];F=[(x,z) for x,z in(h.edge(u,2) for u in h.US)];k=-ya/.70;P=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(E,F)]
        for q in(1,-1):
            for a,b in zip(P,P[1:]):rd((a[0],ya+.02,q*(a[1]+.004)),(b[0],ya+.02,q*(b[1]+.004)),.018,'mirror')
    bow.trim(t.m,M_('steel'),lambda a,b:lines(B,a,b),'steel',.020);stn.trim(t.m,M_('steel'),lambda a,b:lines(B,a,b),'steel',.020)
    def foot(h):   # the dark line at the water runs on too
        at=lambda u,y:(lambda a,b,k:(a[0]+(b[0]-a[0])*k,y,a[1]+(b[1]-a[1])*k))(h.edge(u,2),h.edge(u,3),(-.70-y)/(-.70-WL-.10))
        for q in(1,-1):
            for u,v in zip(h.US,h.US[1:]):
                A=[at(u,WL+.10),at(v,WL+.10),at(v,WL+.18),at(u,WL+.18)];V=np.array([(x+.004*(-h.d),y,q*(z+.014)) for x,y,z in A]);n=np.cross(V[1]-V[0],V[2]-V[0]);n/=np.linalg.norm(n)+1e-9;f=np.array([[0,1,2],[0,2,3]]);k=n[2]*q>0;M_('black').add('black',V,f if k else f[:,::-1],np.zeros((4,2)),N=np.tile(n if k else -n,(4,1)))
    wale(bow,-.16,-.02);wale(stn,-.24,-.10);foot(bow);foot(stn)
    solid(M_('steel'),'steel',[(-10.65,.40),(-9.7,.52),(-9.7,.60),(-10.65,.48)],(-.05,.05),2);solid(M_('mirror'),'mirror',[(-10.68,.30),(-10.42,.36),(-10.0,-.12),(-10.25,-.30),(-10.42,-.20)],(-.03,.03),2)
    O=[bow.edge(u,4) for u in np.linspace(0,1,9)];solid(M_('black'),'black',[(x,z) for x,z in O]+[(x,-z) for x,z in O[::-1][1:]]+[stn.edge(u,4)[:1]+(-stn.edge(u,4)[1],) for u in np.linspace(0,1,9)]+[stn.edge(u,4) for u in np.linspace(1,0,9)[1:]],(BOT-.02,BOT+.02),1)   # the bottom
    # keel with its bulb, rudder, the screw on its shaft
    solid(M_('black'),'black',[(-1.4,BOT+.1),(1.5,BOT+.1),(1.35,-4.35),(-.1,-4.35)],(-.13,.13),2)
    P_,F_,U_=K.lathe([(0,0),(.12,.06),(.24,.35),(.28,.85),(.24,1.6),(.10,2.4),(0,2.6)],20);P_=np.array(P_);M_('black').add('black',np.stack([P_[:,1]-.75,-P_[:,0]-4.35,P_[:,2]],1),F_,U_)
    solid(M_('black'),'black',[(8.0,BOT+.1),(8.9,BOT+.1),(8.7,-4.0),(8.25,-4.0)],(-.06,.06),2);rd((6.2,BOT-.02,0),(7.3,BOT-.30,0),.03);[B(.03,.30,.11,(7.3,BOT-.30+.17*np.cos(a),.17*np.sin(a)),'brass',rx=a) for a in(0,2.1,4.2)]
    # the pointed stern: a hatch in the deck, the ring for a line, a ladder folded up against the guard
    B(.56,.05,.56,(8.85,.03,0),'carglass');B(.64,.03,.64,(8.85,.015,0),'steel');solid(M_('steel'),'steel',[(12.2,.42),(12.55,.42),(12.55,.54),(12.2,.50)],(-.05,.05),2)
    x=8.0;zz=half(x)+.03
    for e in(-.17,.17):rd((x+e,.52,-zz-.02),(x+e,-.62,-zz-.02),.014,'steel')
    for k in range(5):rd((x-.17,.36-.22*k,-zz-.02),(x+.17,.36-.22*k,-zz-.02),.012,'steel')
    # one mast, stepped on the roof: spreaders, shrouds, a furled sail before it and one along the boom
    y0=YR+.13;top=np.array((MX+.35,MH,0));base=np.array((MX,y0,0));at=lambda h:base+(top-base)*(h-y0)/(MH-y0)
    taper(M_('alu'),'alu',base,at(16.5),.130,.115,14);taper(M_('alu'),'alu',at(16.5),top,.115,.075,14);B(.42,.05,.34,(MX,y0+.02,0),'steel');pass
    lv=[(7.8,1.15),(13.0,.95),(18.1,.72)]
    for q in(1,-1):
        pr=np.array((MX+.35,.02,q*(HW-.12)));B(.10,.08,.04,(MX+.35,.42,q*(HW-.11)),'steel')
        for h,l in lv:
            a=at(h);e=a+np.array((.30*l,.06,q*l));rd(a,e,.030,'alu',8);rd(pr,e,.009);pr=e
        rd(pr,at(MH-.25),.009);rd((MX+.35,.42,q*(HW-.12)),at(lv[0][0]-.1),.009);rd((MX+.95,.42,q*(HW-.12)),at(lv[0][0]-.15),.009);rd(at(lv[0][0])+np.array((.30*1.15,.06,q*1.15)),at(lv[1][0]-.1),.007);rd(at(lv[1][0])+np.array((.30*.95,.06,q*.95)),at(lv[2][0]-.1),.007)
        pass
    rd((12.45,.52,0),at(MH-.05),.010)
    def furl(a,b,r0,r1,mat='cream',n=12):   # a sail rolled tight: a long roll with a spiral edge
        taper(M_(mat),mat,a,b,r0,r1,n)
    f0=np.array((-10.15,.72,0));f1=at(MH-.6);u=(f1-f0);furl(f0+u*.05,f0+u*.93,.105,.035);rd(f0,f1,.012);rd(f0+u*.018,f0+u*.045,.12,'black',14)
    bm=np.array((MX+.18,3.02,0));be=np.array((6.6,3.16,0));rd(bm,be,.075,'alu',10);furl(bm+(0.05,.20,0),be+(-.35,.10,0),.20,.10);furl(bm+(0.05,.09,0),be+(-.2,.05,0),.13,.09)
    for i in range(7):x=1.1+.78*i;yb=3.02+.14*(x-MX)/6.2;B(.03,.44-.03*i,.42-.03*i,(x,yb+.13,0),'mblue')
    for q in(1,-1):[rd(at(9.8),(x,3.30,q*.16),.004) for x in(1.8,3.6,5.2)]
    rd(at(MH-.1),be,.005);rd((MX+.25,y0+.1,0),(2.2,3.02,0),.022,'alu',8);[rd((5.7,3.1,q*.03),(5.3,YR+.14,q*.5),.007,'white') for q in(1,-1)]
    B(.02,.55,.02,(MX+.30,MH+.25,.05),'white');B(.34,.02,.02,(MX+.50,MH+.05,-.05),'black');t.lathe([(0,0),(.05,0),(.05,.10),(0,.12)],(MX+.36,MH,0),10,'white');t.lathe([(0,0),(.24,0),(.26,.09),(.22,.22),(0,.32)],(-.15,8.8,0),14,'white');rd((-.15,8.8,0),at(8.75),.03,'alu')
    # cleats, winches on the roof, a hatch in the bow deck, fenders, rolled lines
    for x in(-6.4,-2.6,3.0,9.0):
        for q in(1,-1):zz=half(x)-.20;B(.28,.045,.05,(x,.085,q*zz),'steel');B(.08,.07,.06,(x,.03,q*zz),'steel')
    for q in(1,-1):t.lathe([(0,0),(.085,0),(.085,.03),(.055,.05),(.055,.11),(.075,.15),(.075,.17),(0,.17)],(3.6,YR+.13,q*1.35),14,'mirror');t.lathe([(0,0),(.085,0),(.085,.03),(.055,.05),(.055,.11),(.075,.15),(.075,.17),(0,.17)],(2.9,YR+.13,q*1.45),14,'mirror')
    B(.66,.05,.66,(-7.75,.03,0),'carglass');B(.74,.03,.74,(-7.75,.015,0),'steel')
    for x in(-2.4,1.2,3.6):t.lathe([(0,0),(.07,.02),(.12,.09),(.13,.20),(.13,.50),(.12,.61),(.05,.70),(0,.72)],(x,-1.05,HW+.14),12,'mblue');B(.018,.75,.018,(x,.02,HW+.06),'white')
    # the gangway: four treads down to the pier, a guard on each side
    x0,x1=GA;z0,z1=HW,HW+1.20;y1=-.78;n=4;run=(z1-z0)/n;a=np.arctan2(-y1,z1-z0);l=np.hypot(y1,z1-z0);M=(z0+z1)/2;B(x1-x0,.05,.42,((x0+x1)/2,-.03,HW-.17),'oak')
    for i in range(n):yy=y1*(i+1)/n;B(x1-x0-.06,.035,run+.03,((x0+x1)/2,yy-.018,z0+run*(i+.5)),'oak')
    for x in(x0+.02,x1-.02):
        B(.035,.18,l,(x,y1/2-.12,M),'alu',rx=a);B(.034,.034,l+.06,(x,y1/2+1.0,M),'mirror',rx=a)
        for k in range(1,9):B(.009,.009,l,(x,y1/2+.02+.108*k,M),'steel',rx=a)
        for zz,yy in((z0,.0),(M,y1/2),(z1,y1)):B(.030,1.02,.030,(x,yy+.50,zz),'steel')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):   # a low teak skirting, nothing at the ceiling
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];h=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.07,.012,(x+p)/2,.035,.006)
                x=k
REG=dict(n='Ocean sailboat',model='Ocean sailboat',style='Ocean sailboat',look=2,after='yach',heat="one(('regis',None))",tp="[('bt_wood',None)]",ent=['living',3.2,.05,1.57],
 note='Sailors of the Pacific Ocean crossed thousands of miles of open sea long before anyone had a compass, reading stars, waves and birds. The first person to sail round the world alone set out from Boston in 1895 and came home three years later.',
 hs=dict(sky='sky2',yr=2020,sz='Medium',dock='D3',d='Twenty-three meters long and pointed at both ends, built to cross an ocean. A slim hull with a deep keel, a tall mast with its sails furled, a saloon with a chart table and a galley, three cabins, two washrooms, an engine room and a cockpit with two wheels.'),
 lot="""n='Ocean sailboat',D=16.0,gy=1.08,dx=0,px=5.4,front=(5.4,3.95),drive=(-1.5,1.5),ground='lawn',yard='sailb',ropes=[(-6.4,2.0,-9.2),(3.0,2.55,.2),(9.0,1.9,11.2)],lab=6.4,letter='white',dock=(-81.4,.45,0),
  body=[(-1.34,4.04,-1.74,1.74)],flat=[(-3.2,6.0,-2.75,2.75),(6.0,7.8,-2.6,2.6),(7.8,9.8,-1.74,1.74),(-6.9,-3.2,-1.7,1.7)],step=[(4.9,5.9,2.73,3.97,-.02,-.78)],
  low=[(-5.6,4.9,2.65,2.75,0,1.),(5.9,7.8,2.55,2.75,0,1.),(-5.6,7.8,-2.75,-2.55,0,1.),(7.7,7.8,1.74,2.6,0,1.),(7.7,7.8,-2.6,-1.74,0,1.),(7.8,9.8,1.74,1.84,0,1.),(7.8,9.8,-1.84,-1.74,0,1.),(9.7,9.8,-1.74,1.74,0,1.),(-7.0,-6.9,-1.7,1.7,0,1.),(-6.9,-5.6,1.75,1.85,0,1.),(-6.9,-5.6,-1.85,-1.75,0,1.),(4.86,4.94,2.75,3.9,-.78,1.),(5.86,5.94,2.75,3.9,-.78,1.),(-4.8,-1.3,-1.3,1.3,0,1.)],
  path=[(5.4,3.3),(5.4,.40)],back=[],wstep=[],edge=[(-3.2,6.0,-2.75,2.75)],
  lamps=[(4.3,1.9,1.0,.5),(4.3,1.9,-1.0,.4)],park=[]""",
 yard="")
