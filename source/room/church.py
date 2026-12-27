"""The church, 1874, a home since 2009: one tall nave with lancet windows, a sleeping loft under the rose window, the vestry behind, a bell tower in front"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.44,.31,.21);TIL=(.60,.61,.60);CON=(.50,.48,.45);STO=(.55,.53,.49);G=0;EXT=9;WOOD='walnut';U=2.95;H0=5.6
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.7:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
LAN=[(0,1,.25,1.35),(0,1,2.55,3.65),(0,1,4.85,5.95),(0,3,.25,1.35),(0,3,5.2,6.3),(0,2,-3.55,-2.45),(0,2,2.45,3.55)]
ARC=[(*q,.9,3.75,2) for q in LAN]+[(1,1,-4.7,-3.8,1.05,2.4,1),(1,1,-3.1,-2.2,1.05,2.4,1),(4,0,1.5,2.3,.8,2.15,1),(4,0,2.7,3.5,.8,2.15,1),(4,3,-8.3,-7.5,.8,2.15,1),(2,1,-8.2,-7.6,1.15,2.15,1),(5,1,8.4,9.15,.9,2.75,1),(5,3,8.4,9.15,.9,2.75,1),(6,3,-4.4,-3.5,.95,2.3,1),(7,1,-5.3,-4.65,.95,2.05,1)]
ROSE=(6,0,.35,2.25,.55,2.45,1)
PLAN=dict(H=5.6,tx=.085,u0=.73,hdri='je_gray_park',style='church',ground=1,gy=-.75,lot=[1.4,.4,8.4,12.2],path=[0,0,13.0],foot=[0,.4,4.7,10.4],rooms=[
 R('nave','Great room',-4.2,4.2,-1.0,7.2,FLO,.35,G,H0),R('kitchen','Kitchen and dining',-4.2,4.2,-6.2,-1.12,FLO,.4),R('bath','Bathroom',-4.2,-1.5,-9.4,-6.32,TIL,.4,G,2.5),R('mech','Boiler room',-1.38,.3,-9.4,-6.32,CON,.1,G,2.5),
 R('study','Vestry study',.42,4.2,-9.4,-6.32,FLO,-.3,G,2.5),R('entry','Tower entry',-1.43,1.43,7.32,10.2,STO,pi,G,3.4),R('loft','Loft bedroom',-1.4,4.2,-6.2,-1.12,FLO,.3,U,H0-U),R('bathu','Loft bathroom',-4.2,-1.52,-6.2,-3.72,TIL,.4,U,H0-U),
 R('closet','Closet',-4.2,-1.52,-3.6,-1.12,FLO,.4,U,H0-U),R('steps','Front steps',-1.57,1.57,10.34,11.6,STO,.1,G,2.8),R('garden','Walled terrace',4.34,8.0,1.0,6.8,STO,-.6,G,2.8)],
 win=[*ARC,ROSE],
 doors=[(0,1,-3.2,4.0,2.4),(1,2,-3.3,-2.45,2.08),(1,3,-1.0,-.2,2.08),(1,4,1.5,2.4,2.08),(0,5,-.75,.75,2.35),(6,7,-5.5,-4.7,2.08),(6,8,-2.8,-2.0,2.08),(5,9,-.75,.75,2.35),(0,10,2.7,4.2,2.35)],
 over=[(6,0,-1.2,3.0,U,5.0)],
 out={9:(0,5),10:(1,5)},bare=[],sky=[],stairs=[dict(a=1,b=6,x0=3.1,x1=4.2,z0=-5.2,z1=-1.6,ax=1,s=-1,n=15,well=[3.1,4.2,-5.2,-1.95],rail=1)])
# the undercroft
PLAN['rooms'].append(R('cellar','Undercroft',-4.2,4.2,-6.2,-1.12,(.55,.50,.43),.5,-2.7,2.35))
PLAN['stairs'].append(dict(a=11,b=1,x0=3.1,x1=4.2,z0=-5.2,z1=-1.95,ax=1,s=-1,n=13,well=[3.1,4.2,-5.2,-2.25],rail=1,under=1))
X0,X1,Z0,Z1=-4.34,4.34,-6.34,7.34;ZV=-9.54;TW=1.57;ZT0,ZT1=7.2,10.34;EV=5.75;SL=1.0;GY=-.75;TT=10.7
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);ry=EV+X1*SL
    for w,x in((1,X0),(3,X1)):
        s.wall(w,3,ZV,Z1,GY,-.06,x);s.wall(w,0,Z0,Z1,-.06,EV,x);s.wall(w,0,ZV,Z0,-.06,2.68,x);s.wall(w,0,ZV,Z0,2.68,3.35,x,[(0,.67),(Z0-ZV,.67),(Z0-ZV,0)])
    s.wall(0,0,X0,X1,2.66,EV,Z0);s.wall(0,3,X0,X1,GY,-.06,ZV);s.wall(0,0,X0,X1,-.06,2.68,ZV)
    for a,b in((X0,-TW),(TW,X1)):s.wall(2,3,a,b,GY,-.06,Z1);s.wall(2,0,a,b,-.06,EV,Z1)
    s.gable_z(X0,X1,Z0,Z1,EV,SL,.34,.12,mat=0)
    s.slope((X0-.16,3.35,Z0),(1,0,0),2*X1+.32,(0,-.71,ZV-.18-Z0),np.hypot(.71,ZV-.18-Z0),(0,Z0-ZV+.18,-.71))
    for w,x in((1,-TW),(3,TW)):s.wall(w,3,Z1,ZT1,GY,-.06,x);s.wall(w,0,ZT0,ZT1,-.06 if 0 else 3.5,TT,x);s.wall(w,0,Z1,ZT1,-.06,3.5,x)
    s.wall(2,3,-TW,TW,GY,-.06,ZT1);s.wall(2,0,-TW,TW,-.06,TT,ZT1);s.wall(0,0,-TW,TW,EV,TT,ZT0)
    c=(ZT0+ZT1)/2;s.hip(-TW-.16,TW+.16,c-TW-.16,c+TW+.16,TT,3.3)
    s.wall(2,3,4.34,8.0,GY,-.0,6.8);s.wall(0,3,4.34,8.0,GY,0,1.0);s.wall(3,3,1.0,6.8,GY,0,8.0)   # the terrace stands on a stone base
    for w,x in((1,-TW),(3,TW)):s.wall(w,3,ZT1,11.6,GY,0,x)
    s.wall(2,3,-TW,TW,GY,0,11.6)
def arcy(a,b,ys,x):W=b-a;return ys+np.sqrt(max(W*W-((b-x) if x<(a+b)/2 else (x-a))**2,0))   # a pointed arch over a..b
def fill(m,mat,al,q0,q1,a,b,y1,f,n=9,up=True,C=(1,1,1)):   # what lies between a curve and the straight edge y1, from q0 (front) to q1 (back)
    P=[];F=[];N=[];pt=(lambda u,y,q:(u,y,q)) if al else (lambda u,y,q:(q,y,u));s=1 if q0>q1 else -1
    def quad(p,nn):
        k=len(P);P.extend(p);N.extend([nn]*4);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0])
        if np.linalg.norm(v)<1e-9:v=np.cross(np.array(p[2])-p[0],np.array(p[3])-p[0])
        F.extend([[k,k+1,k+2],[k,k+2,k+3]] if v@np.array(nn)>0 else [[k,k+2,k+1],[k,k+3,k+2]])
    xs=np.concatenate([np.linspace(a,(a+b)/2,n),np.linspace((a+b)/2,b,n)[1:]])
    for u,v in zip(xs[:-1],xs[1:]):
        fu,fv=f(u),f(v)
        for q,e in((q0,s),(q1,-s)):quad([pt(u,fu,q),pt(v,fv,q),pt(v,y1,q),pt(u,y1,q)],pt(0,0,e))
        nn=np.array([fv-fu,-(v-u)] if up else [-(fv-fu),(v-u)]);nn=nn/np.linalg.norm(nn);quad([pt(u,fu,q0),pt(v,fv,q0),pt(v,fv,q1),pt(u,fu,q1)],pt(nn[0],nn[1],0))
    m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),C,np.array(N,float))
def sheet(m,al,q,p,C):   # one piece of colored glass
    p=[(u,y,q) if al else (q,y,u) for u,y in p];P=np.array(p,float);k=len(P);F=np.array([[0,i,i+1] for i in range(1,k-1)]);n=(0,0,1.) if al else (1.,0,0);m.add('stain',P,F,np.zeros((k,2)),C,np.tile(n,(k,1)))
def rod(m,mat,al,q,a,b,w=.012,d=.02):   # a straight bar in the plane of a window
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));t=np.arctan2(b[1]-a[1],b[0]-a[0]);c=(a+b)/2
    if al:vic.bx(m,mat,l,w,d,(c[0],c[1],q),rz=t,r=.002,seg=.6)
    else:vic.bx(m,mat,d,w,l,(q,c[1],c[0]),rx=-t,r=.002,seg=.6)
COB=(.10,.22,.80);RUB=(.80,.07,.09);AMB=(1.,.66,.14);GRN=(.14,.55,.27);VIO=(.48,.20,.66);PAL=(.90,.93,.80)
def lancet(m,k,g,al,q,a,b,y0,y1,n):   # colored borders and a colored head; the middle stays clear, to look out
    W=b-a;ys=y1-W*.866;c=(a+b)/2;t=.085 if W>1 else .07;y=y0+.05;f=lambda x:arcy(a,b,ys,x);h=.24;i=0;e=.05
    while y<ys-.02:
        z=min(y+h,ys)
        for s,x in((0,a+e),(1,b-e-t)):sheet(g,al,q,[(x,y),(x+t,y),(x+t,z),(x,z)],(COB,RUB,COB,AMB)[(i+s)%4]);rod(k,'black',al,q,(x,z),(x+t,z),.008,.012)
        y=z;i+=1
    for x in(a+e+t,b-e-t):rod(k,'black',al,q,(x,y0),(x,ys),.010,.014)
    rod(k,'black',al,q,(a,ys),(b,ys),.014,.016)
    A=[(x,f(x)) for x in np.linspace(a,b,13)]
    for j in range(6):P=[(c,ys),*A[j*2:j*2+3]];sheet(g,al,q,P,(COB,AMB,RUB,RUB,AMB,COB)[j]);rod(k,'black',al,q,(c,ys),A[j*2+2],.008,.012) if j<5 else None
def rose(m,k,g,al,q,cx,cy,r):
    p=lambda R_,t:(cx+R_*np.sin(t),cy+R_*np.cos(t));w=lambda r0,r1,t0,t1,C,n=4:[sheet(g,al,q,[p(r0,u),p(r1,u),p(r1,v),p(r0,v)],C) for u,v in zip(np.linspace(t0,t1,n+1)[:-1],np.linspace(t0,t1,n+1)[1:])]
    w(0,.20,0,2*pi,AMB,16)
    for i in range(8):t=i*pi/4;w(.20,.60,t-pi/8,t+pi/8,(COB,RUB)[i%2]);rod(m,'white',al,q,p(.18,t-pi/8),p(r,t-pi/8),.030,.05)
    for i in range(16):t=i*pi/8;w(.60,r,t,t+pi/8,(VIO,AMB,GRN,COB)[i%4],2)
    for R_,th,n in((.20,.03,16),(.60,.028,24),(r-.01,.05,32)):[rod(m,'white',al,q,p(R_,j*2*pi/n),p(R_,(j+1)*2*pi/n),th,.055) for j in range(n)]
    for i in range(16):rod(k,'black',al,q,p(.60,i*pi/8),p(r,i*pi/8),.012,.016)
def hood(bar,w,a,b,ys,at,o,W=.09,d=.07,n=7):   # a stone moulding that follows the arch
    pts=[(x,arcy(a-W/2,b+W/2,ys,x)) for x in np.linspace(a-W/2,(a+b)/2,n)]+[(x,arcy(a-W/2,b+W/2,ys,x)) for x in np.linspace((a+b)/2,b+W/2,n)[1:]]
    for (u,y),(v,z) in zip(pts[:-1],pts[1:]):
        l=np.hypot(v-u,z-y)+.02;t=np.arctan2(z-y,v-u);bar(w,(u+v)/2,(y+z)/2,at,o,l,W,d,t)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B=t.B;ry=EV+X1*SL
    def bar(w,c,y,at,o,W,h,d,rz=0,mat='ext'):
        p=t.pt(w,c,y,at,o);B(W,h,d,p,mat,rz=rz) if w in(0,2) else B(d,h,W,p,mat,rx=-rz)
    base=[w for w in wins]
    for w,a,b,lo,hi,at in base:
        s=1 if w>1 else -1;al=w in(0,2);c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at)
        if W>1.6:   # the rose
            r=W/2;cy=(lo+hi)/2;[fill(t.m,'ext',al,at+s*.012,at-s*.05,a,b,y1,lambda x,e=e:cy+e*np.sqrt(max(r*r-(x-c)**2,0)),14,e>0) for e,y1 in((1,hi),(-1,lo))]
            for j in range(32):u,v=j*pi/16,(j+1)*pi/16;p=lambda q,R_:(c+R_*np.sin(q),cy+R_*np.cos(q));(x,y),(x2,y2)=p(u,r+.06),p(v,r+.06);bar(w,(x+x2)/2,(y+y2)/2,at,.04,np.hypot(x2-x,y2-y)+.02,.13,.10,np.arctan2(y2-y,x2-x))
            for j in range(8):u=j*pi/4+pi/8;bar(w,c+.58*np.sin(u),cy+.58*np.cos(u),at,-.05,.78,.035,.05,pi/2-u)
            for R_ in(.20,.60):
                for j in range(16):u,v=j*pi/8,(j+1)*pi/8;(x,y),(x2,y2)=p(u,R_),p(v,R_);bar(w,(x+x2)/2,(y+y2)/2,at,-.05,np.hypot(x2-x,y2-y)+.01,.035,.05,np.arctan2(y2-y,x2-x))
            continue
        ys=hi-W*.866;fill(t.m,'ext',al,at+s*.012,at-s*.05,a,b,hi,lambda x:arcy(a,b,ys,x),7);hood(bar,w,a,b,ys,at,.03)
        for x in(a-.045,b+.045):bar(w,x,(lo+ys)/2,at,.02,.09,ys-lo,.05)
        bar(w,c,lo-.05,at,.05,W+.30,.10,.14)
        if W>1:bar(w,c,(lo+hi)/2,at,-.055,.05,hi-lo,.05)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for x in(a-.09,b+.09):bar(w,x,(lo+hi)/2,at,.04,.18,hi-lo,.12)
        bar(w,c,hi+.09,at,.04,b-a+.5,.18,.12)
        bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)   # the sill
        if w==2:   # over the front door a pointed hood with a stone panel in it
            fill(t.m,'ext',True,at+.03,at-.0,a-.1,b+.1,hi+.18,lambda x:arcy(a-.1,b+.1,hi+.18,x),9,False);hood(bar,w,a-.1,b+.1,hi+.18,at,.09,.16,.18,9)
            for x in(a-.27,b+.27):bar(w,x,1.27,at,.09,.13,2.4,.14);bar(w,x,2.5,at,.10,.21,.12,.22)
    # buttresses: two steps and a slope between the windows
    def but(w,c,at,h=3.9,W=.46):
        bar(w,c,(GY+1.0)/2,at,.29,W+.08,1.0-GY,.58);bar(w,c,1.04,at,.27,W+.14,.09,.62);bar(w,c,1.0+(h-1.0)/2,at,.19,W,h-1.0,.38)
        for i in range(4):bar(w,c,h+.05+.11*i,at,.17-.045*i,W+.04,.12,.38-.09*i)
    for z in(-6.08,-3.45,-.35,1.95,4.25,6.95):but(1,z,X0)
    for z in(-6.08,-3.0,-.35,1.95,4.75,6.95):but(3,z,X1)
    for x in(-4.05,4.05):but(2,x,Z1,3.3);but(0,x,ZV,1.7,.42)
    for q in(-1,1):but(2,q*(TW-.24),ZT1,4.4,.44);but(3 if q>0 else 1,ZT1-.26,q*TW,4.4,.44)
    # a stone course under the eaves, copings on the gables, a course round the tower
    for w,x in((1,X0),(3,X1)):bar(w,(Z0+Z1)/2,EV-.16,x,.05,Z1-Z0+.1,.14,.12);bar(w,(ZV+Z1)/2,.02,x,.035,Z1-ZV+.06,.14,.08)
    g_=X1+.34
    for z,e in((Z0-.08,-1),(Z1+.08,1)):t.rake(0,g_,ry+.10,SL,z,.26,.26)
    B(.30,.10,Z1-Z0+.3,(0,ry+.03,(Z0+Z1)/2))
    for y in(4.75,8.1,TT-.10):
        z0_=Z1+.02 if y<5 else ZT0-.09
        B(2*TW+.18,.16,.10,(0,y,ZT1+.04));B(2*TW+.18,.16,.10,(0,y,ZT0-.04)) if y>7 else None;[B(.10,.16,ZT1-z0_+.09,(q*(TW+.04),y,(z0_+ZT1+.09)/2)) for q in(-1,1)]
    c=(ZT0+ZT1)/2
    for w,m_,at in((2,0,ZT1),(1,c,-TW),(3,c,TW),(0,0,ZT0)):   # the bell openings: louvers between pointed arches
        for q in(-.52,.52):
            a,b=m_+q-.36,m_+q+.36;ys=9.45;bar(w,m_+q,9.12,at,.012,.72,1.62,.02,0,'black')
            fill(t.m,'ext',w in(0,2),at+(.03 if w>1 else -.03),at,a,b,10.1,lambda x:arcy(a,b,ys,x),6);hood(bar,w,a,b,ys,at,.05,.10,.10,6);[bar(w,x,8.88,at,.04,.09,1.18,.08) for x in(a-.045,b+.045)];bar(w,m_+q,8.30,at,.06,.95,.10,.16)
            for i in range(8):bar(w,m_+q,8.42+.17*i,at,.04,.70-(.0 if i<6 else .22*(i-5)),.028,.07)
    # the clock
    P,F,U_=K.lathe([(0,.0),(.62,.0),(.62,.05),(.52,.05),(.52,.03),(0,.03)],36);P=np.array(P)[:,[0,2,1]];t.m.add('ext',P+np.array((0,6.45,ZT1+.01)),F[:,::-1],U_)
    for i in range(12):u=i*pi/6;B(.035 if i%3 else .05,.10 if i%3 else .14,.012,(.42*np.sin(u),6.45+.42*np.cos(u),ZT1+.048),'black',rz=-u)
    for l,u,w in((.27,-1.05,.035),(.40,1.05,.026)):B(w,l,.012,(l/2*np.sin(u),6.45+l/2*np.cos(u),ZT1+.056),'black',rz=-u)
    # a weather vane on the spire
    yt=TT+(TW+.16)*3.3;B(.05,.62,.05,(0,yt+.28,c),'black');B(.86,.03,.03,(0,yt+.60,c),'black');[B(.17,.03,.02,(.38,yt+.60+q*.05,c),'black',rz=-q*.7) for q in(-1,1)];[B(.24,.13,.02,(-.34,yt+.60+q*.055,c),'black',rz=q*.45) for q in(-1,1)];P,F,U_=K.lathe([(0,-.10),(.07,-.07),(.10,0),(.07,.07),(0,.10)],12);t.g(t.r,'black').add('black',P+np.array((0,yt+.12,c)),F,U_)
    # vestry: a fascia; the front steps; the terrace wall with an opening to the garden
    B(2*X1+.36,.14,.05,(0,2.62,ZV-.17));t.steps(-1.2,1.2,11.6,1,3)
    for x in(-TW+.13,TW-.13):B(.26,.62,1.2,(x,.31,10.98));B(.34,.08,1.28,(x,.66,10.98))
    def low(x0,x1,z0,z1):B(x1-x0,.72,z1-z0,((x0+x1)/2,.36,(z0+z1)/2));B(x1-x0+.07,.08,z1-z0+.07,((x0+x1)/2,.76,(z0+z1)/2))
    low(4.36,8.0,1.0,1.24);low(7.76,8.0,1.24,6.8);low(4.36,5.3,6.56,6.8);low(6.9,7.76,6.56,6.8);t.steps(5.35,6.85,6.8,1,3)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.15,.018,(x+p)/2,.075,.009)
                x=k
    side=lambda r,w:((RMS[r][4],RMS[r][2],RMS[r][5],RMS[r][3])[w],1 if w<2 else -1,w in(0,2))
    for r,w,a,b,y0,y1,n in ARC:
        at,s,al=side(r,w);y=Y0[r];W=b-a;ys=y+y1-W*.866;fill(g((r,w),'white'),'white',al,at-s*.015,at-s*.085,a,b,y+y1,lambda x:arcy(a,b,ys,x),8)
        lancet(None,g((r,w),'black'),g((r,w),'stain'),al,at-s*.088,a,b,y+y0,y+y1,n)
    r,w,a,b,y0,y1,_=ROSE;at,s,al=side(r,w);y=Y0[r];c=(a+b)/2;cy=y+(y0+y1)/2;q=(b-a)/2;[fill(g((r,w),'white'),'white',al,at-s*.015,at-s*.085,a,b,yy,lambda x,e=e:cy+e*np.sqrt(max(q*q-(x-c)**2,0)),14,e>0) for e,yy in((1,y+y1),(-1,y+y0))];rose(g((r,w),'white'),g((r,w),'black'),g((r,w),'stain'),al,at-s*.075,c,cy,q)
    # the slanting sides of the ceiling, so the tall rooms feel like the inside of a roof
    ya,xb,yb=4.0,2.5,H0
    def slant(m,s,z0,z1,gap=None):   # gap: a dormer, where a window stands higher than the slant begins
        l=np.hypot(4.2-xb,yb-ya)
        for a,b in((z0,z1),) if not gap else ((z0,gap[0]),(gap[1],z1)):vic.bx(m,'white',l+.06,.03,b-a,(s*(4.2+xb)/2+s*.012,(ya+yb)/2+.015,(a+b)/2),rz=-s*np.arctan2(yb-ya,4.2-xb),r=.002,seg=.7)
        for z in gap or ():P=np.array([(s*4.2,ya,z),(s*4.2,yb,z),(s*xb,yb,z)]*2);m.add('white',P,np.array([[0,1,2],[3,5,4]]),np.zeros((6,2)),N=np.array([(0,0,np.sign(np.cross(P[1]-P[0],P[2]-P[0])[2]))]*3+[(0,0,-np.sign(np.cross(P[1]-P[0],P[2]-P[0])[2]))]*3))
    for s in(-1,1):slant(g((0,2+s),'white'),s,-1.0,7.2);vic.bx(g((0,4),'walnut'),'walnut',.12,.14,8.2,(s*4.14,ya-.03,3.1),r=.01,seg=.7)
    slant(g((6,3),'white'),1,-6.2,-1.12,(-4.62,-3.28));slant(g((7,1),'white'),-1,-6.2,-3.72,(-5.48,-4.47));slant(g((8,1),'white'),-1,-3.6,-1.12)
    # trusses: a curved brace on each side that springs from a stone corbel
    m=g((0,4),'walnut')
    def truss(m,z,sides=(-1,1),y_=2.75,full=True):
        for s in sides:
            P=[(s*(4.10-2.2*u**1.35),y_+(5.44-y_)*(1-(1-u)**1.7)) for u in np.linspace(0,1,9)]
            for (x,y),(x2,y2) in zip(P[:-1],P[1:]):vic.bx(m,'walnut',np.hypot(x2-x,y2-y)+.03,.15,.14,((x+x2)/2,(y+y2)/2,z),rz=np.arctan2(y2-y,x2-x),r=.012,seg=.5)
            vic.bx(m,'walnut',.12,4.0-y_+.05,.14,(s*4.13,(4.0+y_)/2,z),r=.01,seg=.6)
        if full:vic.bx(m,'walnut',2*2.0,.17,.14,(0,H0-.10,z),r=.012,seg=.6);vic.bx(m,'walnut',.10,.34,.10,(0,H0-.30,z),r=.01);P,F,U_=K.lathe([(0,-.10),(.05,-.07),(.07,0),(.05,.05),(.05,.08)],10);m.add('walnut',P+np.array((0,H0-.50,z)),F,U_)
    for z in(-.35,1.95,4.32,6.75):
        truss(m,z)
        for s in(-1,1):P,F,U_=K.lathe([(0,-.22),(.04,-.20),(.10,-.08),(.13,-.02),(.13,.03),(0,.03)],12);g((0,4),'white').add('white',P+np.array((s*4.10,2.72,z)),F,U_)
    for z in np.linspace(-5.6,-1.7,5):   # beams over the kitchen, short of the stairs
        vic.bx(g((1,4),'walnut'),'walnut',7.2,.16,.13,(-.6,2.7-.08,z),r=.01,seg=.7)
    for z in(8.0,9.5):vic.bx(g((5,4),'walnut'),'walnut',2.86,.16,.14,(0,3.32,z),r=.01,seg=.7)
