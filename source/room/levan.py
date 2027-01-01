"""A central-hall house from the eastern Mediterranean coast, late 1800s: rooms on both sides of one long hall, a tall triple arch at its end looking out over a terrace, a tent-shaped roof of red tiles, a cellar half in the ground. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sqrt,atan2,hypot
from ext import *
from arches import fill
import base as Bs
from jord import quoins
TIL=(.66,.56,.46);STO=(.56,.50,.41);G=0;GY=-1.05;H1=4.0;TH=.36;EV=4.32   # the walls grow outward by TH here, in this file (thick.py OWN)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A=6.9;HX=2.3;ZB=-9.6;TZ=2.9;SBK=-11.3
ROOMS=[R('hall','Central hall',-HX,HX,-7.0,0,TIL,pi),R('salon','Sitting room',-A,-HX-.12,-4.6,0,TIL,pi*.75),R('kitchen','Kitchen',-A,-HX-.12,ZB,-4.72,TIL,.6),R('main','Main bedroom',HX+.12,A,-4.2,0,TIL,-pi*.75),
 R('bath','Bathroom',HX+.12,A,-6.3,-4.32,TIL,-.6),R('two','Second bedroom',HX+.12,A,ZB,-6.42,TIL,-.6),R('back','Garden hall',-HX,HX,ZB,-7.12,TIL,0),
 R('terr','Front terrace',-3.7,3.7,.16,TZ,STO,pi,G,3.6),R('stoop','Garden steps',1.0,2.55,SBK,ZB-.16,STO,0,G,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['terr'];d=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);w_=lambda r,w,c,W=.95,lo=.72,hi=2.72:(IX[r],w,c-W/2,c+W/2,lo,hi,1)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='levan',rail='black',midrail=False,ground=1,gy=GY,lot=[0,-1,14,13],path=[0,0,10],foot=[0,-4.5,7.6,7.0],rooms=ROOMS,
 win=[(0,2,-2.02,-.82,.72,3.34,1),(0,2,-.68,.68,2.50,3.42,1),(0,2,.82,2.02,.72,3.34,1),w_('salon',2,-5.72),w_('salon',2,-3.62),w_('salon',1,-2.3),w_('kitchen',1,-6.1),w_('kitchen',1,-8.3),w_('kitchen',0,-3.7),
  w_('main',2,5.72),w_('main',2,3.62),w_('main',3,-2.1),w_('bath',3,-5.31,.7,1.45,2.72),w_('two',3,-8.0),w_('two',0,4.66),w_('back',0,-.75,.8,1.72,2.72)],
 doors=[d('hall','salon',-2.6,-1.6,2.35),d('hall','kitchen',-6.2,-5.2,2.35),d('hall','main',-2.6,-1.6,2.35),d('hall','bath',-5.75,-4.9,2.35),d('hall','back',-.72,.72,2.75),d('back','kitchen',-8.35,-7.5,2.2),d('back','two',-8.35,-7.5,2.2),d('main','bath',5.3,6.15,2.2),
  d('hall','terr',-.68,.68,2.42),d('back','stoop',1.35,2.2,2.25)],
 trans=[(IX['hall'],IX[k],2.96,2) for k in('salon','kitchen','main','bath')],
 way=[],out={EXT:(5,),EXT+1:(5,)},bare=[],sky=[],stairs=[])
# the cellar: stores and washing on one side, boiler room on the other
Bs.cellar(PLAN,[('cel','Cellar',-A,HX,ZB,-4.4,Bs.ST,.5,'raw'),('mech','Pump and storage room',HX+.12,A,ZB,-4.4,Bs.CO,-.6,'raw')],[(0,1,-6.4,-5.5,2.05)],dict(b=IX['back'],x0=-2.28,x1=1.27,z0=ZB,z1=ZB+.95,ax=0,s=1,n=13,well=[-1.78,1.27,ZB,ZB+.95],rail=1,frame='black',tread='oak'))
CE=len(ROOMS)-2;PLAN['win']+=[(CE,1,-7.9,-7.1,1.86,2.24,1),(CE,0,-5.3,-4.5,1.86,2.24,1),(CE+1,3,-7.4,-6.6,1.86,2.24,1),(CE+1,0,4.26,5.06,1.86,2.24,1)]
X0,X1,Z0,Z1=-A-.14-TH,A+.14+TH,ZB-.14-TH,.14+TH;O=.52
sh=lambda L:[(w,a,b,lo,hi,at+(TH if w>1 else -TH)) for w,a,b,lo,hi,at in L]
def planes(PL,wins,doors):
    s=Shell(PL,sh(wins),sh(doors),EXT)
    for w,a,b,at in((2,X0,X1,Z1),(0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1)):s.wall(w,3,a,b,GY,-.10,at);s.wall(w,0,a,b,-.10,EV,at)
    s.hip(X0-O,X1+O,Z0-O,Z1+O,EV-.02,.50)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='limest#f0e3ca';SF='limest#d3bf97';SH='gloss#4c7763';WW='white'
    wins,doors=sh(wins),sh(doors);G0=glass;glass=[]
    def vb(w,u,y,at,o,W,h,d_,mat,a=0):   # a box standing on wall w at u,y, turned by a in the plane of the wall
        p=t.pt(w,u,y,at,o);B(W,h,d_,p,mat,rz=a) if w in(0,2) else B(d_,h,W,p,mat,rx=-a)
    def oculus(w,c,y,at,r=.15):
        for i in range(12):q=2*pi*i/12;vb(w,c+(r+.045)*np.cos(q),y+(r+.045)*np.sin(q),at,.012,.09,2*pi*(r+.05)/12+.004,.05,ST,q)
        for a in(0,pi/3,2*pi/3):vb(w,c,y,at,.002,2*r*.96,.62*r,.012,'black',a)
        for a in(0,pi/3,2*pi/3):vb(w,c,y,at,.012,2*r*.96,.022,.012,ST,a)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;arcade=w==2 and abs(c)<2.1
        t.sash(glass,w,a,b,lo,hi,at,1,cross=False)
        if hi<0:   # cellar: a low opening with flat bars and a stone frame
            for u in np.linspace(a+.1,b-.1,6):bar(w,u,(lo+hi)/2,at,.0,.018,hi-lo,.018,'black')
            bar(w,c,hi+.08,at,.012,W+.36,.16,.05,ST);bar(w,c,lo-.04,at,.02,W+.2,.08,.08,ST);continue
        if arcade:
            r=W/2;ys=hi-r;f=lambda u:ys+np.sqrt(max(r*r-(u-c)**2,0));fill(g(EXT,ST),ST,True,at+.004,at-TH-.10,a,b,hi,f,16)
            n=11
            for i in range(n):q=pi*(i+.5)/n;vb(2,c+(r+.075)*np.cos(q),ys+(r+.075)*np.sin(q),at,.02,.15,pi*(r+.085)/n-.010,.06+.004*(i%2),ST if i%2 else SF,q)
            for q in(pi/4,pi/2,3*pi/4):vb(2,c+r*.62*np.cos(q),ys+r*.62*np.sin(q),at,-.075,r*.78,.028,.03,WW,q)   # a fan of thin bars in the head
            for i in range(8):q=pi*(i+.5)/8;vb(2,c+r*.24*np.cos(q),ys+r*.24*np.sin(q),at,-.075,.03,pi*r*.24/8+.012,.03,WW,q)
            bar(2,c,ys,at,-.075,W,.05,.035,WW)
            if lo<1:
                for y in(lo+.02,lo+.66,lo+1.32):bar(2,c,y,at,-.075,W,.035,.03,WW)
                bar(2,c,(lo+ys)/2,at,-.075,.035,ys-lo,.03,WW);bar(2,c,lo-.05,at,.04,W+.06,.09,.16,ST)
                bar(2,c,(lo-.1)/2,at,.01,W-.12,lo-.24,.03,SF)
                for k in range(5):q=k*pi/5+pi/2;vb(2,c,lo/2-.05,at,.03,.36,.05,.02,ST,q)   # a carved star, plain
            continue
        for u in(a+.02,b-.02,c):bar(w,u,(lo+hi)/2,at,-.07,.045,hi-lo,.035,WW)
        for y in(lo+.02,lo+(hi-lo)*.70,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WW)
        n=5   # a flat arch of five stones over the opening, a sill, stones up the sides
        for i in range(n):bar(w,c+(W+.34)*((i+.5)/n-.5),hi+.13+.02*(i==2),at,.012,(W+.34)/n-.010,.26+.04*(i==2),.05+.012*(i==2),ST)
        bar(w,c,lo-.05,at,.045,W+.30,.09,.17,ST)
        for u in(a-.085,b+.085):bar(w,u,(lo+hi)/2,at,.010,.17,hi-lo,.045,ST)
        if W>.9:
            for e in(-1,1):   # louvered shutters, standing open
                u=(a-.18 if e<0 else b+.18)+e*W/4;h=hi-lo-.02;ww=W/2-.02;yc=(lo+hi)/2
                for q in(-1,1):bar(w,u+q*(ww/2-.03),yc,at,.045,.06,h,.035,SH)
                for y in(lo+.05,yc,hi-.05):bar(w,u,y,at,.045,ww-.1,.08,.033,SH)
                bar(w,u,yc,at,.034,ww-.1,h-.1,.012,SH)
                for y in np.arange(lo+.14,hi-.10,.075):
                    if abs(y-yc)>.06:bar(w,u,y,at,.046,ww-.12,.045,.016,SH)
        if w==2:oculus(w,c,hi+.66,at)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.16,b-a+.02,.05,.42,SF)
        if w==2:continue
        bar(w,c,hi+.13,at,.012,b-a+.40,.26,.05,ST)
        for u in(a-.10,b+.10):bar(w,u,(lo+hi)/2,at,.012,.20,hi-lo,.05,ST)
    # the arcade: slim columns between the arches and pilasters at its ends, a carved band above the springing, one long hood stone
    for x,rr in((-.75,.062),(.75,.062)):
        B(.135,3.0,TH+.12,(x,1.5,Z1-TH/2-.055),ST);t.lathe([(0,0),(rr*1.7,0),(rr*1.7,.07),(rr*1.25,.13),(rr,.17),(rr*.92,2.34),(rr*1.3,2.40),(rr*1.1,2.44),(rr*1.7,2.60),(rr*1.7,2.66),(0,2.66)],(x,0,Z1+.075),12,'stonef');B(.23,.09,.22,(x,2.70,Z1+.06),ST)
    for x in(-2.15,2.15):bar(2,x,1.37,Z1,.02,.22,2.74,.07,ST);bar(2,x,2.78,Z1,.035,.30,.09,.11,ST);bar(2,x,.10,Z1,.03,.28,.20,.09,ST)
    bar(2,0,3.78,Z1,.04,X1-X0+.10,.09,.12,ST);bar(2,0,3.70,Z1,.02,X1-X0+.04,.08,.06,SF)
    # corner stones, a band where the base ends, eaves
    for x,sx in((X0,-1),(X1,1)):
        for z,sz in((Z0,-1),(Z1,1)):quoins(B,x,z,GY,EV-.22,sx,sz,ST)
    for w,a,b,at in((2,X0,-3.75,Z1),(2,3.75,X1,Z1),(0,X0,.98,Z0),(0,2.57,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1)):bar(w,(a+b)/2,-.06,at,.025,b-a+.05,.12,.08,ST)
    for w,a,b,at in((2,X0,X1,Z1),(0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1)):bar(w,(a+b)/2,EV-.16,at,.05,b-a+.12,.14,.11,ST);[bar(w,x,EV-.12,at,.30,.09,.10,.40,'oak#6d4a30') for x in np.arange(a+.2,b,.62)]
    cz=(Z0+Z1)/2;LX=X1-X0+2*O;LZ=Z1-Z0+2*O;B(LX-.04,.035,LZ-.04,(0,EV-.055,cz),'oak#9a7450')
    for s_ in(-1,1):B(LX,.13,.03,(0,EV-.06,cz+s_*(LZ/2-.02)),'oak#6d4a30');B(.03,.13,LZ,(s_*(LX/2-.02),EV-.06,cz),'oak#6d4a30')
    # hip and ridge tiles
    h=LZ/2;ry=EV-.02+h*.50;ro='terra';px=LX/2-h
    def cap_(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=int(L/.34);u=(q-p)/L;h_=hypot(u[0],u[2]);ya=atan2(u[0],u[2]);pt=atan2(u[1],h_);m=g(EXT,ro);k=7;a_=np.linspace(-1.75,1.75,k);S_=np.cross((0,1,0),u);S_/=np.linalg.norm(S_);U_=np.cross(u,S_)
        for i in range(n):
            c0=p+u*L*i/n;c1=p+u*(L*(i+1)/n+.03);P=[];N=[]
            for c_,r_ in((c0,.125),(c1,.105)):
                for a in a_:dv=S_*np.sin(a)+U_*np.cos(a);P.append(c_+dv*r_-U_*.03);N.append(dv)
            F=[]
            for j in range(k-1):F+=[(j,j+1,k+j+1),(j,k+j+1,k+j)]
            P=np.array(P);N=np.array(N);F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fl=(v*N[F[:,0]]).sum(1)<0;F[fl]=F[fl][:,::-1];m.add(ro,P,F,np.c_[P[:,0],P[:,2]],(1,1,1),N)
    for s_ in(-1,1):
        for q in(-1,1):cap_((s_*LX/2,EV+.02,cz+q*h),(s_*px,ry+.02,cz))
    cap_((-px,ry+.02,cz),(px,ry+.02,cz))
    for s_ in(-1,1):t.lathe([(0,0),(.10,0),(.12,.08),(.07,.16),(.09,.26),(.03,.42),(0,.46)],(s_*px,ry+.06,cz),10,ro)
    # two chimneys: kitchen stove and boiler
    for x,z in((-5.6,-8.4),(5.7,-7.6)):
        B(.56,2.1,.56,(x,EV+1.35,z),'stucco#efd3a8');B(.68,.09,.68,(x,EV+2.43,z),ST);t.lathe([(0,0),(.13,0),(.11,.30),(.14,.34),(.14,.38),(0,.38)],(x,EV+2.47,z),10,ro)
    # the terrace: cut stone below, flags on top, an iron rail between stone posts, and seven steps down
    x1=3.7;zf=TZ+.02;B(2*x1+.04,-GY-.09,zf-Z1,(0,(GY-.09)/2,(zf+Z1)/2),SF)
    for j in range(3):
        y=GY+.32*(j+.5);n=12
        for i in range(n+j%2):
            a=max(-x1,-x1+2*x1*(i-.5*(j%2))/n);b=min(x1,-x1+2*x1*(i+1-.5*(j%2))/n);B(b-a-.012,.308,.04,((a+b)/2,y,zf+.012),(ST,'limest#e2d0aa')[(i+j)%2])
        for s_ in(-1,1):
            for i in range(4):a=Z1+(zf-Z1)*i/4;B(.04,.308,(zf-Z1)/4-.012,(s_*(x1+.03),y,a+(zf-Z1)/8),(ST,'limest#e2d0aa')[(i+j)%2])
    B(2*x1+.16,.085,zf-Z1+.08,(0,-.050,(zf+Z1)/2+.04),ST)
    def post(x,z,h=1.12):B(.30,h,.30,(x,h/2-.01,z),SF);B(.38,.07,.38,(x,h+.02,z),ST);t.lathe([(0,0),(.05,0),(.05,.03),(.11,.12),(.13,.20),(.10,.29),(.03,.34),(0,.35)],(x,h+.05,z),10,'stonef')
    def rail(p,q,ns=None):   # iron rail with a ring between every pair of bars
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);al=abs(q[0]-p[0])>abs(q[2]-p[2]);n=max(1,round(L/.115));an=atan2(q[1]-p[1],hypot(q[0]-p[0],q[2]-p[2]));sg=np.sign(q[0]-p[0]) if al else np.sign(q[2]-p[2])
        for y,w,d_ in((1.03,.05,.04),(.86,.022,.018),(.10,.03,.022)):c=(p+q)/2+[0,y,0];B(*((L+.02,d_,w) if al else (w,d_,L+.02)),c,'black',**(dict(rz=an*sg) if al else dict(rx=-an*sg)))
        for i in range(n+1):
            c=p+(q-p)*i/n;B(.016,.90,.016,c+[0,.56,0],'black')
            if i<n:
                m_=p+(q-p)*(i+.5)/n+[0,.945,0]
                for k in range(6):a=k*pi/3;v=.034*np.array((np.cos(a),np.sin(a)));o=np.array((v[0],v[1],0) if al else (0,v[1],v[0]));B(*((.012,.04,.012)),m_+o,'black',**(dict(rz=a) if al else dict(rx=-a)))
    zr=TZ-.13;xr=x1-.13;SX=1.22
    for x in(-xr,xr):post(x,zr);rail((x,0,Z1+.02),(x,0,zr-.15))
    for s_ in(-1,1):post(s_*(SX+.14),zr);rail((s_*(xr-.15),0,zr),(s_*(SX+.29),0,zr))
    n=7;ri=-GY/n;td=.32
    for i in range(n-1):
        y=-ri*(i+1);z=zf+td*(i+.5);B(2*SX,y-GY-.05,td+.002,(0,(y+GY-.05)/2,z),SF);B(2*SX+.06,.05,td+.04,(0,y-.025,z+.02),ST)
    ze=zf+td*(n-1)
    for s_ in(-1,1):   # low sloping walls beside the steps with an iron rail on them
        for i in range(3):a=zf+td*2*i;y=-ri*(2*i+1)+.18;B(.26,y-GY,2*td-.004,(s_*(SX+.14),(y+GY)/2,a+td),SF);B(.32,.05,2*td+.03,(s_*(SX+.14),y+.02,a+td),ST)
        rail((s_*(SX+.14),.02,zr+.15),(s_*(SX+.14),GY+ri+.10,ze-.10));B(.30,1.30,.30,(s_*(SX+.14),GY+.60,ze+.10),SF);B(.38,.07,.38,(s_*(SX+.14),GY+1.28,ze+.10),ST)
    # the garden door: a small landing and seven steps, a tiled hood over the door
    a,b=1.0,2.55;B(b-a,-GY-.07,-SBK+Z0,((a+b)/2,(GY-.07)/2,(SBK+Z0)/2),SF);B(b-a+.10,.06,-SBK+Z0+.05,((a+b)/2,-.035,(SBK+Z0)/2-.02),ST)
    for i in range(n-1):y=-ri*(i+1);z=SBK-td*(i+.5);B(b-a-.30,y-GY-.05,td+.002,((a+b)/2,(y+GY-.05)/2,z),SF);B(b-a-.26,.05,td+.04,((a+b)/2,y-.025,z-.02),ST)
    for x in(a+.08,b-.08):
        for z in(SBK+.08,):B(.10,1.08,.10,(x,.53,z),'black')
        rail((x,0,Z0-.03),(x,0,SBK+.13));rail((x,0,SBK+.03),(x,GY+ri,SBK-td*(n-1)+.10));B(.05,1.12,.05,(x,GY+ri+.50,SBK-td*(n-1)+.10),'black')
    for i in range(7):y=2.86-.055*i;B(1.66,.03,.17,(1.775,y,Z0-.07-.115*i),ro,rx=-.45)
    for x in(1.08,2.47):B(.07,.07,.78,(x,2.62,Z0-.38),'oak#6d4a30',rx=.42);B(.06,.62,.06,(x,2.28,Z0-.04),'oak#6d4a30');B(.06,.06,.80,(x,2.33,Z0-.36),'oak#6d4a30',rx=-.75)
    G0+=[(w,a,b,lo,hi,at-(TH if w>1 else -TH)) for w,a,b,lo,hi,at in glass]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # painted wooden ceilings: boards between beams, a darker frame round each room and a star in the middle of the hall
    for id_,PA,PB,dx in(('hall','gloss#c9d6cf','oak#8a5f3c',1),('salon','gloss#d9cdb4','oak#8a5f3c',0),('main','gloss#cfd6d8','oak#8a5f3c',0),('kitchen','gloss#e2d8c4','oak#8a5f3c',0),('two','gloss#cfdad0','oak#8a5f3c',0),('back','gloss#d9cdb4','oak#8a5f3c',0)):
        r=IX[id_];_,_,x0,x1,z0,z1,*_=ROOMS[r];y=H1;m=g((r,4),PB);k=g((r,4),PA);al=x1-x0<=z1-z0 or id_=='hall'   # beams the short way
        vic.bx(k,PA,x1-x0-.01,.012,z1-z0-.01,((x0+x1)/2,y-.008,(z0+z1)/2));u0,u1=(z0,z1) if al else (x0,x1);n=round((u1-u0)/.62)
        for i in range(1,n):u=u0+(u1-u0)*i/n;vic.bx(m,PB,*((x1-x0-.02,.13,.09) if al else (.09,.13,z1-z0-.02)),((x0+x1)/2,y-.075,u) if al else (u,y-.075,(z0+z1)/2))
        for q in(-1,1):
            vic.bx(m,PB,x1-x0-.01,.17,.07,((x0+x1)/2,y-.095,(z0 if q<0 else z1)-q*.04));vic.bx(m,PB,.07,.17,z1-z0-.01,((x0 if q<0 else x1)-q*.04,y-.095,(z0+z1)/2))
    # the round head of the opening between the two halls
    a,b=-.72,.72;f=lambda u:2.03+sqrt(max(.72**2-u*u,0));fill(g(IX['hall'],'plast'),'plast',True,-7.0+.004,-7.12-.004,a,b,2.75,f,16)
    for z,rr in((-6.985,IX['hall']),(-7.135,IX['back'])):
        for i in range(13):q=pi*(i+.5)/13;vic.bx(g(rr,'limest'),'limest',.14,pi*.79/13-.008,.03,(.79*np.cos(q),2.03+.79*np.sin(q),z),rz=q)
        for e in(-1,1):vic.bx(g(rr,'limest'),'limest',.14,2.03,.03,(e*.79,1.015,z));vic.bx(g(rr,'limest'),'limest',.20,.08,.06,(e*.79,2.04,z))
PV={'ext.0':(.88,.70,.48),'ext.2':(.70,.32,.22),'ext.3':(.78,.70,.55)}
REG=dict(n='Triple-arch house by the sea',model='Triple-arch house',style='Levant coast',look=1,after='jord',heat="one(('je_htr',None))",tp="[('bt_hold',None)]",ent=['terr',0,2.2,0],
 note='Eastern Mediterranean coast, late 1800s: a central hall, three tall arches and a red tile roof.',
 hs=dict(sky='sky2',yr=1890,sz='Medium',r0=0,d='Every room opens off one long hall, and at its end three tall arches let in the light and the view. The thick walls keep the rooms cool, the tiles on the tent-shaped roof are red, and the cellar below holds the oil, the soap and the washing.'),
 lot="""n='Triple-arch house by the sea',D=15.0,gy=1.05,dx=9.7,px=0,front=(0,5.6),drive=(-2.5,1.4),ground='lawn',yard='levan',lab=11.4,letter='mblack',
  body=[(-7.4,7.4,-10.1,.5)],flat=[],step=[(-3.7,3.7,.5,2.92,0,0),(-1.2,1.2,2.90,4.86,0,-1.05),(1.0,2.55,-11.3,-10.1,0,0),(1.15,2.40,-13.24,-11.28,-1.05,0)],low=[(-3.72,-1.2,.5,2.92,-1.05,-.1),(1.2,3.72,.5,2.92,-1.05,-.1),(-3.72,-3.42,.5,2.92,0,1.05),(3.42,3.72,.5,2.92,0,1.05),(-3.72,-1.2,2.62,2.92,0,1.05),(1.2,3.72,2.62,2.92,0,1.05),(-1.5,-1.22,2.9,5.1,-1.05,1.0),(1.22,1.5,2.9,5.1,-1.05,1.0),(1.0,1.14,-13.2,-10.1,-1.05,1.0),(2.41,2.55,-13.2,-10.1,-1.05,1.0)],wstep=[(-1.2,1.2,4.8,5.5),(1.1,2.5,-13.9,-13.2)],path=[(0,5.1),(0,4.9)],back=[],edge=[(-7.45,7.45,-10.15,.55),(-3.75,3.75,.5,2.95),(-1.55,1.55,2.9,5.15),(.95,2.6,-13.3,-10.1)],
  lamps=[(0,2.5,1.5,.9),(1.7,2.4,-10.6,.6)],park=[('car_classic',9.7,-.4,'#8fb3ad',pi*0,.0)]""",
 yard="")
