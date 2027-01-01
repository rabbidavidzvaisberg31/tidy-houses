"""A small apartment house in Tel Aviv, about 1936: a white cube raised on round columns, balconies with long slits and round corners that turn from the front to the side, a tall window over the stairs, four homes on three floors and a roof to share. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
G,U,V,W_,Q=0,3.1,6.3,9.5,12.7;H0,H1,HT=2.75,2.92,2.5;GY=-.15;WOOD='gloss#e9e1cf';BLOCKS=True
TER=(.66,.62,.55);TIL=(.70,.68,.62);CON=(.58,.57,.54);WOD=(.55,.38,.25)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-7.0,7.0;S0,S1=-2.9,-.5;ZA,ZC=-6.2,5.0;ZT=5.56;CB,CF=-2.68,-1.52;BK=-2.80;FR=-1.40   # inner faces: left, right; the stair hall; back, front; front of the stair tower; the corridor, the rooms behind it and before it
def flat_(n,y,L):   # one home that takes the whole floor
    return [R('st%d'%n,L+' landing',S0,S1,FR,ZT,TER,pi,y,H1),R('cor%d'%n,'Hall',-4.4,3.18,CB,CF,TER,0,y,H1),R('liv%d'%n,'Living and dining room',-.38,B_,FR,ZC,TER,-2.3,y,H1),R('kit%d'%n,'Kitchen',3.3,B_,ZA,CF,TIL,-.5,y,H1),R('bath%d'%n,'Bathroom',.30,3.18,ZA,BK,TIL,0,y,H1),R('main%d'%n,'Main bedroom',-4.4,.18,ZA,BK,TER,0,y,H1),R('sew%d'%n,'Sewing room' if n==1 else 'Darkroom',A,-4.52,ZA,BK,TER,.4,y,H1),R('clo%d'%n,'Closet',A,-4.52,CB,CF,TER,.4,y,H1),R('kids%d'%n,'Children’s room' if n==1 else 'Study and library',A,-3.02,FR,ZC,TER,2.3,y,H1)]
ROOMS=[R('lobby','Entrance hall',S0,S1,FR,ZT,TER,0),R('bikes','Bicycles and workshop',A,-3.02,FR,ZC,CON,2.3),R('stor','Storage',A,-3.02,ZA,CF,CON,.5),R('mech','Boiler and pump room',S0,S1,ZA,CF,CON,0),
 *flat_(1,U,'Level 2'),
 R('st2','Level 3 landing',S0,S1,FR,ZT,TER,pi,V,H1),R('cor2','Hall',S0,3.18,CB,CF,TER,0,V,H1),R('liv2','Living room',-.38,B_,FR,ZC,TER,-2.3,V,H1),R('kit2','Kitchen',3.3,B_,ZA,CF,TIL,-.5,V,H1),R('bath2','Bathroom',.30,3.18,ZA,BK,TIL,0,V,H1),R('bed2','Bedroom',S0,.18,ZA,BK,TER,0,V,H1),R('stud','Musician’s one-room home',A,-3.02,FR,ZC,TER,2.3,V,H1),R('kitc','Kitchenette',-5.0,-3.02,ZA,CF,TIL,.3,V,H1),R('bthc','Small bathroom',A,-5.12,ZA,CF,TIL,.3,V,H1),
 *flat_(3,W_,'Level 4'),
 R('top','Top of the stairs',S0,S1,FR,ZT,TER,pi,Q,HT),R('laun','Shared laundry',S0,S1,-5.0,CF,CON,0,Q,2.35),
 R('step','Front step',-3.0,-.2,5.72,7.0,TER,pi,G,2.5),R('under','Garden hall under the house',-.34,3.55,ZA,ZC,TER,-.6,G,2.75),
 *[q for n,y in((1,U),(2,V),(3,W_)) for q in(R('bal%d'%n,'Front balcony',-.2,8.28,5.16,6.95,TER,pi,y,2.7),R('bals%d'%n,'Side balcony',7.16,8.70,.90,5.04,TER,-pi/2,y,2.7),R('ball%d'%n,'Small balcony',-6.69,-3.2,5.16,6.50,TER,pi,y,2.7))],
 R('roof','Roof terrace',-.34,7.04,-6.24,5.04,CON,-.6,Q,2.6),R('rool','Drying terrace',-7.04,-3.06,-6.24,5.04,CON,.6,Q,2.6),R('roob','Behind the laundry',-2.90,-.50,-6.24,-5.16,CON,0,Q,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['step'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W=lambda r,w,a,b,lo,hi:(IX[r],w,a,b,lo,hi,1)
DOORS=[D_('lobby','step',-2.25,-1.05,2.3),D_('lobby','under',.5,1.7,2.3),D_('lobby','bikes',-1.3,-.42,2.1),D_('lobby','mech',-1.55,-.70,2.05),D_('bikes','stor',-5.5,-4.5,2.1)]
WIN=[W('bikes',1,-.4,3.4,1.45,2.25),W('bikes',2,-6.2,-3.8,1.45,2.25),W('stor',1,-5.2,-2.8,1.55,2.20),W('mech',0,-2.2,-1.2,1.50,2.20)]
for n in(1,2,3):
    st,co,li,ki,ba,bl,bs,bm=('%s%d'%(q,n) for q in('st','cor','liv','kit','bath','bal','bals','ball'))
    DOORS+=[D_(st,co,-1.55,-.65,2.1),D_(co,li,.5,2.3,2.3),D_(co,ki,-2.52,-1.68,2.1),D_(co,ba,1.5,2.3,2.05),D_(li,ki,4.3,5.9,2.3),D_(li,bl,.9,2.7,2.35),D_(li,bs,3.3,4.3,2.35)]
    WIN+=[W(li,2,3.5,6.7,.90,2.35),W(li,3,-.9,2.5,.90,2.35),W(ki,3,-5.7,-2.5,1.10,2.35),W(ki,0,3.9,6.1,1.10,2.35),W(ba,0,1.1,2.4,1.45,2.30),W(st,2,-2.45,-.95,.30,2.88)]
    if n!=2:
        m,s,c,k=('%s%d'%(q,n) for q in('main','sew','clo','kids'))
        DOORS+=[D_(co,m,-1.35,-.50,2.1),D_(m,s,-5.2,-4.4,2.05),D_(k,c,-6.3,-5.5,2.05),D_(co,k,-4.22,-3.38,2.1),D_(k,bm,-6.1,-5.1,2.35)]
        WIN+=[W(m,0,-3.7,-.9,.90,2.35),W(s,1,-5.7,-3.3,.90,2.35),W(k,1,-.4,3.6,.90,2.35),W(k,2,-4.7,-3.5,.90,2.35)]
    else:
        DOORS+=[D_(co,'bed2',-1.35,-.50,2.1),D_(st,'stud',-1.3,-.42,2.1),D_('stud','kitc',-4.75,-3.55,2.3),D_('stud','bthc',-6.4,-5.6,2.05),D_('stud',bm,-6.1,-5.1,2.35)]
        WIN+=[W('bed2',0,-2.3,-.4,.90,2.35),W('kitc',0,-4.7,-3.4,1.10,2.35),W('bthc',1,-4.7,-3.3,1.45,2.30),W('stud',1,-.4,3.6,.90,2.35),W('stud',2,-4.7,-3.5,.90,2.35)]
WIN+=[W('top',2,-2.45,-.95,.30,2.20),W('laun',3,-4.1,-2.6,1.05,1.95)]
DOORS+=[D_('top','laun',-1.55,-.70,2.05),D_('top','roof',-1.3,-.3,2.1),D_('laun','rool',-4.3,-3.4,2.05)]
SX=S0+1.16;Z0,Z1=-.30,4.40
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='lakeside',style='telav',midrail=False,rail='black',ground=1,gy=GY,lot=[0,0,10,18],path=[-1.65,0,13],foot=[.7,.3,8.2,7.0],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],way=[D_('bal%d'%n,'bals%d'%n,7.2,8.25,2.5) for n in(1,2,3)]+[D_('roof','roob',-6.2,-5.2,2.5),D_('rool','roob',-6.2,-5.2,2.5)],
 stairs=[dict(a=IX[a],b=IX[b],x0=S0,x1=SX,z0=Z0,z1=Z1,ax=1,s=-1,n=17,well=[S0,SX,Z0,Z1-.45],rail=1,frame='white',mt='limest#cfc6b4') for a,b in(('lobby','st1'),('st1','st2'),('st2','st3'),('st3','top'))])
TH=.12;sh=lambda L:[(w,a,b,lo,hi,at+(TH if w>1 else -TH)) for w,a,b,lo,hi,at in L]   # the walls grow outward by TH here, in this file (thick.py OWN)
O=.26;XL,XR,ZB,ZF,TZ,TL,TR=A-O,B_+O,ZA-O,ZC+O,ZT+O,S0-O,S1+O;PP=Q+1.08;TT=Q+HT+.42;LT=Q+2.35+.30;I=.22;SO=U-.31   # outer faces; the tops of the roof wall, the stair tower, the laundry; thickness of the roof wall; underside of the raised house
def planes(PL,wins,doors):
    s=Shell(PL,sh(wins),sh(doors),EXT);w=s.wall
    w(0,0,XL,TR,GY,SO,ZB);w(0,0,XL,XR,SO,PP,ZB);w(1,0,ZB,ZF,GY,PP,XL);w(3,0,ZB,TZ,GY,SO,TR);w(3,0,ZB,ZF,SO,PP,XR);w(2,0,XL,TL,GY,PP,ZF);w(2,0,TR,XR,SO,PP,ZF)
    w(2,0,TL,TR,GY,TT,TZ);w(1,0,ZF,TZ,GY,PP,TL);w(3,0,ZF,TZ,SO,PP,TR)
    ZS,ZL=FR-.06-.10,-5.0-O
    for k,at in((1,TL),(3,TR)):w(k,0,ZS,TZ,PP if 0 else Q-.04,TT,at);w(k,0,ZL,ZS,Q-.04,LT,at)
    w(0,0,TL,TR,Q-.04,LT,ZL);w(0,0,TL,TR,LT-.02,TT,ZS)
    q=lambda x0,x1,z0,z1,y:s.slope((x0,y,z0),(1,0,0),x1-x0,(0,0,1),z1-z0,(0,1,0))
    q(TL+.02,TR-.02,ZS+.02,TZ-.02,TT-.02);q(TL+.02,TR-.02,ZL+.02,ZS,LT-.02)
    w(3,0,ZB+I,ZF-I,Q-.02,PP,XL+I);w(1,0,ZB+I,ZF-I,Q-.02,PP,XR-I);w(2,0,XL+I,XR-I,Q-.02,PP,ZB+I);w(0,0,XL+I,TL,Q-.02,PP,ZF-I);w(0,0,TR,XR-I,Q-.02,PP,ZF-I)
def arc(cx,cz,r,a0,a1,n=11):a=np.linspace(a0,a1,n);return [(cx+r*cos(v),cz+r*sin(v),cos(v),sin(v)) for v in a]
BX,BZ,RR=8.82,7.08,1.0;LXx,LZ,LR=-7.07,6.62,.8
PR=[(TR,BZ,0,1),*arc(BX-RR,BZ-RR,RR,pi/2,0),*arc(BX-.35,.78+.35,.35,0,-pi/2,6),(XR,.78,0,-1)]   # the way round the big balcony, its outer face, and round the small one
PL_=[(TL,LZ,0,1),*arc(LXx+LR,LZ-LR,LR,pi/2,pi),(LXx,ZF,-1,0)]
def outside(g,wins,doors,glass):
    from deco import sweep,pipe,plate,rnd_
    import gyre;from shapely.geometry import box as bx_,Polygon
    wins,doors=sh(wins),sh(doors);G0=glass;glass=[];t=Trim(g,EXT,GY);B,bar=t.B,t.bar;WH='white#f3eee2';FM='gloss#3f5a4e';SL='gloss#8a5f3e';SK='limest#d9d0be';GR='gloss#33463f';e_=lambda m:g(EXT,m)
    # balconies: a slab, a wall with a long slit in it, a rail of pipe above; the next slab hangs down in front like a brow and keeps the sun off
    def balc(P,y,last,clos):
        P=np.array(P,float);inn=Polygon([(x-nx*.02,z-nz*.02) for x,z,nx,nz in P]+clos)
        sweep(e_('skin'),'skin',P,y-.24,y+.60,-.12,0);sweep(e_('skin'),'skin',P,y+.70,y+.95,-.12,0)
        gyre.flat(e_(SK),SK,inn,y-.018);gyre.flat(e_(WH),WH,inn,y-.24,up=-1)
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))];n=round(L[-1]/1.5);at=lambda u:[np.interp(u,L,P[:,k]) for k in range(4)]
        for i in range(n+1):
            x,z,nx,nz=at(L[-1]*min(max(i/n,.006),.994));a=np.arctan2(nx,nz);B(.16,.11,.10,(x-nx*.06,y+.65,z-nz*.06),'skin',ry=a);B(.028,.16,.028,(x-nx*.06,y+1.02,z-nz*.06),GR,ry=a)
        pipe(e_(GR),GR,P,y+1.10,-.06,.022)
        yt=y+(3.2 if not last else 3.0)-.24   # the brow under the slab above
        if last:sweep(e_('skin'),'skin',P,yt-.26,yt+.16,-.12,0);gyre.flat(e_(WH),WH,inn,yt,up=-1);gyre.flat(e_(SK),SK,inn,yt+.15)
        else:sweep(e_('skin'),'skin',P,yt-.26,yt+.01,-.12,0,sides='obu')
    for y in(U,V,W_):
        balc(PR,y,y==W_,[(XR-.05,ZF-.05),(TR-.05,ZF-.05)]);balc(PL_,y,y==W_,[(TL+.05,ZF-.05)])
    # windows: long and low, each in a thin frame that stands out, with a wooden roller shutter drawn down a little
    for k,(w,a,b,lo,hi,at) in enumerate(wins):
        c=(a+b)/2;L=b-a;m=(lo+hi)/2;H=hi-lo;tower=w==2 and abs(c+1.7)<.1
        t.sash(glass,w,a,b,lo,hi,at,1,cross=False)
        if tower:continue
        n=max(2,round(L/.78))
        for q in np.linspace(a,b,n+1)[1:-1]:bar(w,q,m,at,-.07,.045,H,.04,FM)
        for q in(a+.022,b-.022):bar(w,q,m,at,-.068,.045,H,.042,FM)
        for y in(lo+.022,hi-.022):bar(w,c,y,at,-.068,L,.045,.042,FM)
        for q in(a-.03,b+.03):bar(w,q,m,at,.025,.06,H+.12,.17,WH)
        bar(w,c,hi+.03,at,.035,L+.12,.06,.19,WH);bar(w,c,lo-.03,at,.035,L+.16,.06,.21,SK)
        if H>1.0:
            d=H*(.14,.24,.18,.34,.14,.20,.28)[k%7];r=round(d/.052);bar(w,c,hi-d/2,at,-.040,L-.04,d,.006,SL)
            for i in range(r):bar(w,c,hi-.026-.052*i,at,-.033,L-.04,.040,.014,SL)
            bar(w,c,hi-d-.02,at,-.030,L-.04,.045,.024,SL)
            for q in(a+.015,b-.015):bar(w,q,m,at,-.030,.03,H,.035,FM)
    # the tall window over the stairs: one strip from the door to the roof
    c,L=-1.70,1.50;ya,yb=U+.30,Q+2.20
    for y0,y1 in((U+2.88,V+.30),(V+2.88,W_+.30),(W_+2.88,Q+.30)):bar(2,c,(y0+y1)/2,TZ,.004,L,y1-y0+.01,.02,'gloss#55716a')
    for q in(c-L/2+.02,c-L/6,c+L/6,c+L/2-.02):bar(2,q,(ya+yb)/2,TZ,-.02,.045,yb-ya,.05,GR)
    n=round((yb-ya)/.43)
    for i in range(n+1):bar(2,c,ya+(yb-ya)*i/n,TZ,-.02,L,.040,.045,GR)
    for q in(c-L/2-.05,c+L/2+.05):bar(2,q,(ya+yb)/2,TZ,.05,.10,yb-ya+.2,.20,WH)
    for y in(ya-.05,yb+.05):bar(2,c,y,TZ,.05,L+.2,.10,.20,WH)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;L=b-a;bar(w,c,lo-.021,at,-.10,L+.02,.05,.30,SK)
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.02,.06,hi-lo+.02,.16,WH)
        bar(w,c,hi+.03,at,.02,L+.12,.06,.16,WH)
    # the front door: a canopy with round corners on one slim post, a long step
    plate(e_('skin'),'skin',rnd_(TL-.15,TR+.12,TZ-.04,7.15,.55,(1,1,0,0)),2.56,2.74);gyre.flat(e_(WH),WH,bx_(TL,TZ,TR,6.9),2.555,up=-1)
    t.lathe([(0,0),(.055,0),(.055,2.57),(0,2.57)],(TR-.06,-.02,6.85),14,GR)
    plate(e_(SK),SK,rnd_(TL,TR+.02,TZ-.04,7.02,.3,(1,1,0,0)),GY,-.012)
    # under the house: a white ceiling on round columns, the floor of the garden hall
    gyre.flat(e_(WH),WH,bx_(TR-.02,ZB,XR,ZF),SO,up=-1);B(3.80,.13,ZF-ZB,(1.66,-.078,(ZF+ZB)/2),SK)
    for x in(3.74,7.06):
        for z in(ZB+.24,-2.55,1.25,ZF-.24):t.lathe([(0,GY-.02),(.19,GY-.02),(.19,.05),(.165,.08),(.165,SO-.0),(0,SO)],(x,0,z),18,WH)
    for z in(-2.55,1.25):B(XR-TR,.20,.24,((XR+TR)/2,SO-.10,z),WH)
    # edges: the cap of the roof wall, the tops of tower and laundry
    def cap(x0,x1,z0,z1,y):B(x1-x0+.05,.06,z1-z0+.05,((x0+x1)/2,y+.02,(z0+z1)/2),SK)
    cap(XL,XR,ZB,ZB+I,PP);cap(XL,XL+I,ZB+I,ZF,PP);cap(XR-I,XR,ZB+I,ZF,PP);cap(XL+I,TL,ZF-I,ZF,PP);cap(TR,XR-I,ZF-I,ZF,PP)
    ZS,ZL=FR-.16,-5.0-O
    for x0,x1,z0,z1,y in((TL,TR,TZ-.16,TZ,TT),(TL,TL+.16,ZS,TZ,TT),(TR-.16,TR,ZS,TZ,TT),(TL,TR,ZS,ZS+.16,TT),(TL,TR,ZL,ZL+.16,LT),(TL,TL+.16,ZL,ZS,LT),(TR-.16,TR,ZL,ZS,LT)):cap(x0,x1,z0,z1,y)
    # over the roof terrace: a light frame for shade, its posts and beams white
    for x in(1.0,3.9,6.8):
        for z in(-.9,4.6):t.lathe([(0,0),(.075,0),(.075,2.44),(0,2.44)],(x,Q,z),14,WH)
        B(.12,.20,6.1,(x,Q+2.50,1.85),WH)
    for i in range(13):B(6.5,.13,.05,(3.9,Q+2.66,-1.0+5.7*i/12),WH)
    # on the laundry roof: the water tank and the panel that heats it from the sun
    def tank(x,y,z,r,l,mt):
        P_,F,U_=K.lathe([(0,-l/2-.07),(r*.55,-l/2-.05),(r*.92,-l/2),(r,-l/2+.02),(r,l/2-.02),(r*.92,l/2),(r*.55,l/2+.05),(0,l/2+.07)],22);P_=np.array(P_);V_=np.stack([P_[:,1],P_[:,0],P_[:,2]],1);g(EXT,mt).add(mt,V_+np.array([x,y,z]),F[:,::-1],U_)
    x,y,z=-1.7,LT+.02,-3.95;tank(x,y+1.28,z,.27,1.30,'white')
    for s_ in(-1,1):
        for dz in(-.20,.20):B(.04,1.05,.04,(x+s_*.45,y+.52,z+dz),GR)
        B(.05,.04,.46,(x+s_*.45,y+1.03,z),GR);B(.03,1.02,.03,(x+s_*.82,y+.46,z+.95),GR)
    an=.62;B(1.80,.07,1.50,(x,y+.58,z+1.12),'alu',rx=an);B(1.70,.02,1.40,(x,y+.622,z+1.145),'black',rx=an)
    for i in range(9):B(.012,.012,1.40,(x-.8+.2*i,y+.635,z+1.153),'alu',rx=an)
    # rain pipes at the back and the side
    for w,c,at,y1 in((0,-5.25,ZB,Q),(0,.24,ZB,Q),(1,-2.1,XL,Q)):
        bar(w,c,(GY+y1)/2+.1,at,.05,.08,y1-GY,.08,WH) if c<0 else bar(w,c,(SO+y1)/2,at,.05,.08,y1-SO,.08,WH);bar(w,c,Q+.06,at,.08,.24,.22,.16,WH)
    G0+=[(w,a,b,lo,hi,at-(TH if w>1 else -TH)) for w,a,b,lo,hi,at in glass]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # plain round plaster rings round the lamps and a stepped band where wall and ceiling meet in the living rooms
    P='white'
    for q in('liv1','liv2','liv3','kids3','stud'):
        r=IX[q];x0,x1,z0,z1=ROOMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),P)
        for o,h in((.05,.10),(.13,.05)):
            for w,d,c in((x1-x0-.01,.08,((x0+x1)/2,y-h/2,z0+o)),(x1-x0-.01,.08,((x0+x1)/2,y-h/2,z1-o)),(.08,z1-z0-.01,(x0+o,y-h/2,(z0+z1)/2)),(.08,z1-z0-.01,(x1-o,y-h/2,(z0+z1)/2))):vic.bx(m,P,w,h,d,c)
REG=dict(n='Tel Aviv apartment house',model='Apartment house, Tel Aviv',style='Tel Aviv 1930s',look=2,after='levan',heat='AC',tp="[('bt_porc',None)]",ent=['lobby',-1.1,5.1,0],
 note='The long slits in the balcony walls let the sea breeze through, and the brow above each balcony keeps the sun off the glass.',
 hs=dict(sky='sky2',yr=1936,sz='Large',d='Four homes on three floors, above a shady garden hall on round columns. Balconies turn the corner in a curve, a tall window lights the stairs, and everyone shares the laundry and the terrace on the roof.',f='ML'),
 lot="""n='Tel Aviv apartment house',D=18.2,gy=.15,dx=5.4,px=-1.65,front=(-1.65,8.0),drive=(-3.4,1.42),ground='lawn',yard='telav',lab=17.0,letter='mblack',
  body=[(-7.26,-.24,-6.46,5.82)],flat=[(-.3,3.6,-6.46,5.26)],step=[(-3.16,-.22,5.7,7.02,0,0)],low=[(3.57,3.91,z-.17,z+.17,0,2.7) for z in(-6.22,-2.55,1.25,5.02)]+[(6.89,7.23,z-.17,z+.17,0,2.7) for z in(-6.22,-2.55,1.25,5.02)],
  path=[(-1.65,7.9),(-1.65,6.9)],back=[],wstep=[(-2.9,-.5,6.9,7.6)],edge=[(-7.3,7.3,-6.5,5.3),(-3.2,-.1,5.2,7.1)],
  lamps=[(-.6,6.0,2.3,.7),(1.7,-.6,2.6,.7),(5.4,-.6,2.6,.6)],park=[('car_micro',5.4,.6,'#a9c3bf',pi*0,.0)]""",
 yard="[]")
PV={'ext.0':(.93,.90,.83)}
