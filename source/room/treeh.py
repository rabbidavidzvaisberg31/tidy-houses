"""A house in the trees: cedar cabins on tall poles, a long stair, a deck, a bridge to a clubhouse with a lookout for stars on top. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.56,.40,.25);TIL=(.56,.60,.56);PLY=(.60,.46,.30);G=0;EXT=12;WOOD='pine';U=2.85;U2=2.75;H1,H2=2.6,2.3;GY=-3.0
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-4.6,5.2,-3.2,3.2;CX0,CX1,CZ0,CZ1=-2.6,1.4,-14.6,-10.4
PLAN=dict(H=H1,tx=.08,u0=.73,hdri='je_gray_park',style='treeh',rail='pine',midrail=False,ground=1,gy=GY,lot=[0,-4,11,14],path=[.1,0,9.8],foot=[0,-4.5,7,11],rooms=[
 R('living','Living room',A,1.5,C,D,PIN,.7),R('kitchen','Kitchen',1.62,B_,-.90,D,PLY,-.6),R('bath','Bathroom',1.62,3.7,C,-1.02,TIL,.4),R('mech','Gear and tool closet',3.82,B_,C,-1.02,PLY,-.4),
 R('land','Upstairs hall',-1.3,1.5,C,D,PIN,0,U,H2),R('main','Bedroom in the branches',A,-1.42,-1.70,D,PIN,.6,U,H2),R('closet2','Closet',A,-1.42,C,-1.82,PIN,.4,U,H2),
 R('bunk','Bunk room',1.62,B_,-.90,D,PIN,-.6,U,H2),R('bathu','Upstairs bathroom',1.62,3.7,C,-1.02,TIL,.4,U,H2),R('closet','Dress-up closet',3.82,B_,C,-1.02,PIN,-.3,U,H2),
 R('club','Clubhouse',CX0,CX1,CZ0,CZ1,PLY,.5,G,2.5),R('look','Star lookout',CX0,CX1,CZ0,CZ1,PIN,.5,U2,2.3),
 R('porch','Deck',A,B_,3.34,5.6,PIN,pi,G,2.7),R('bridge','Rope bridge',-1.0,.2,CZ1+.14,C-.14,PIN,0,G,2.7)],
 win=[(0,2,-4.0,-2.2,.55,2.15,3),(0,1,.55,2.35,.70,2.15,3),(0,1,-2.5,-1.0,.70,2.15,2),(0,0,-4.0,-2.6,.85,2.15,2),(1,2,2.5,4.3,1.10,2.15,3),(1,3,.3,1.9,1.10,2.15,2),(2,0,2.3,3.0,1.35,2.10,1),(3,3,-2.5,-1.8,1.35,2.10,1),
  (4,2,-.65,.85,.55,1.95,2),(4,0,-.95,.0,.80,1.95,1),(5,1,-.2,1.9,.65,1.95,3),(5,2,-3.9,-2.3,.75,1.95,2),(7,2,2.5,4.3,.85,1.95,3),(7,3,.5,1.7,.75,1.95,2),(8,0,2.3,3.0,1.10,1.95,1),
  (10,1,-13.6,-11.9,.75,2.05,3),(10,0,-1.9,-.5,.85,2.05,2),(11,1,-14.1,-10.9,.72,1.98,5),(11,2,-2.1,.9,.72,1.98,5),(11,0,-2.1,.9,.72,1.98,5),(11,3,-13.6,-11.4,1.0,1.98,3)],
 doors=[(0,1,1.95,3.05,2.15),(1,2,2.0,2.75,2.05),(1,3,4.15,4.90,2.05),(0,12,-.95,-.03,2.1),(0,13,-.80,.0,2.1),(4,5,2.05,2.85,2.0),(5,6,-2.6,-1.8,2.0),(4,7,2.05,2.85,2.0),(4,8,-3.12,-2.35,2.0),(7,9,4.15,4.90,2.0),(7,8,2.0,2.75,2.0),(10,13,-.80,.0,2.05)],
 out={12:(5,),13:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=4,x0=.45,x1=1.5,z0=-2.1,z1=1.8,ax=1,s=-1,n=15,well=[.45,1.5,-2.1,1.4],flip=1,rail=1,frame='pine',mt='oak'),
  dict(a=10,b=11,x0=.45,x1=1.4,z0=-13.75,z1=-11.15,ax=1,s=-1,n=13,well=[.45,1.4,-13.75,-11.45],flip=1,rail=1,frame='pine',mt='oak')])
XL,XR,ZB,ZF=A-.14,B_+.14,C-.14,D+.14;KL,KR,KB,KF=CX0-.14,CX1+.14,CZ0-.14,CZ1+.14;EV=U+H2+.14;SL=.92;HM=(ZF-ZB)/2;RY=EV+HM*SL;TC=U2+2.3+.12;FL=2.72
GX,GW,GS=.10,1.75,1.25;GR_=EV-.35+GW*GS   # the small gable over the front door
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,XL,XR,ZB),(1,ZB,ZF,XL),(2,XL,XR,ZF),(3,ZB,ZF,XR)):W(w,0,a,b,-.30,FL,at);W(w,1,a,b,FL,EV,at)
    for w,a,b,at in((0,KL,KR,KB),(1,KB,KF,KL),(2,KL,KR,KF),(3,KB,KF,KR)):W(w,0,a,b,-.30,2.60,at);W(w,1,a,b,2.60,TC,at)
    under=lambda x0,x1,z0,z1,y:s.PL.append((EXT,20,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,-1.,0),SID,[]))
    under(XL,XR,ZB,ZF,-.30);under(KL,KR,KB,KF,-.30)
    s.gable_x(XL,XR,ZB,ZF,EV,SL,.45,.50)
    # the front gable, a little steeper; its roof runs back into the big one
    zb=ZF-(GR_-EV)/SL-.1;k=np.hypot(1,GS);g=GW+.30
    for q in(1,-1):s.slope((GX,GR_,zb),(0,0,1),ZF+.02-zb,(q,-GS,0),(GR_-EV-.06)/GS*k,(q*GS,1,0));s.slope((GX,GR_,ZF+.01),(0,0,1),.42,(q,-GS,0),g*k,(q*GS,1,0))
    s.wall(2,1,GX-GW,GX+GW,EV-.35,GR_,ZF+.02,[(0,GW*GS),(2*GW,GW*GS),(GW,0)])
    s.hip(KL-.42,KR+.42,KB-.42,KF+.42,TC-.42*1.25,1.25)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def pole(p,q,r,n=8,mat='pine'):   # a round timber from p to q
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d,u);P=[];N=[];F=[]
        for i in range(n):a=2*pi*i/n;o=u*np.cos(a)+v*np.sin(a);P+=[p+o*r,q+o*r];N+=[o,o]
        for i in range(n):a=2*i;b=2*((i+1)%n);F+=[[a,b,b+1],[a,b+1,a+1]]
        k=len(P);P+=[q+(u*np.cos(2*pi*i/n)+v*np.sin(2*pi*i/n))*r for i in range(n)];N+=[d]*n;F+=[[k,k+i,k+i+1] for i in range(1,n-1)]
        P=np.array(P);F=np.array(F);c=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]])@np.array(N[F[0][0]]);F[:2*n]=F[:2*n] if c>0 else F[:2*n,::-1];c=np.cross(P[F[-1][1]]-P[F[-1][0]],P[F[-1][2]]-P[F[-1][0]])@d;F[2*n:]=F[2*n:] if c>0 else F[2*n:,::-1]
        t.g(t.r,mat).add(mat,P,F,np.zeros((len(P),2)),N=np.array(N))
    # tall poles with braces, and the beams they carry
    def stilts(xs,zs,y1=-.52,r=.15,br=.95):
        for x in xs:
            for z in zs:
                pole((x,GY-.15,z),(x,y1,z),r,10);B(.62,.16,.62,(x,GY+.06,z),'footg')
                for sx in(-1,1):
                    if min(xs)-.1<=x+sx*br<=max(xs)+.1:pole((x+sx*.08,y1-br,z),(x+sx*br,y1+.05,z),.065,6)
        for z in zs:pole((min(xs)-.35,y1+.10,z),(max(xs)+.35,y1+.10,z),.13,9)
    stilts((-4.1,-.9,1.9,4.7),(-2.7,.3,2.9));stilts((-4.1,-.9,1.9,4.7),(5.2,),-.46,.12);stilts((-2.2,.95),(-14.1,-10.95));stilts((-.95,.15),(-6.8,),-.40,.10,.8)
    for z in np.linspace(ZB+.25,ZF-.2,11):B(XR-XL-.1,.16,.06,((XL+XR)/2,-.385,z),'walnut')
    for z in np.linspace(KB+.25,KF-.25,7):B(KR-KL-.1,.16,.06,((KL+KR)/2,-.385,z),'walnut')
    # the deck: boards on joists, a rail of poles and rope
    X0,X1,ZD=XL,XR,5.74
    B(X1-X0,.05,ZD-ZF,((X0+X1)/2,-.027,(ZD+ZF)/2),'pine');[B(X1-X0,.20,.05,((X0+X1)/2,-.15,z),'pine') for z in(ZD-.03,ZF+.05)];[B(.05,.20,ZD-ZF,(x,-.15,(ZD+ZF)/2),'pine') for x in(X0+.03,X1-.03)];[B(.05,.16,ZD-ZF-.1,(x,-.13,(ZD+ZF)/2),'walnut') for x in np.linspace(X0+.7,X1-.7,9)]
    def rail(p,q,n=None,h=1.02):   # posts, a pole on top, three ropes
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=n or max(1,round(L/1.25));up=np.array([0,h,0]);pole(p+up,q+up,.045,8)
        for i in range(n+1):a=p+(q-p)*i/n;pole(a-(0,.12,0),a+(0,h+.09,0),.055,8)
        for y in(.20,.42,.64,.84):
            for i in range(n):
                a,b=p+(q-p)*i/n,p+(q-p)*(i+1)/n;m=(a+b)/2-(0,.035,0);[pole(u+(0,y,0),v+(0,y,0),.013,5,'ropeb') for u,v in((a,m),(m,b))]
    SX0,SX1=-.62,.62;z=ZD-.06
    rail((X0+.06,0,ZF+.12),(X0+.06,0,z));rail((X0+.06,0,z),(SX0-.06,0,z));rail((SX1+.06,0,z),(X1-.06,0,z));rail((X1-.06,0,z),(X1-.06,0,ZF+.12))
    # the long stair down to the garden
    n=14;ri=-GY/(n+1);td=.29
    for i in range(n):B(SX1-SX0-.10,.05,.31,(0,-ri*(i+1)-.025,ZD+td*(i+.5)),'pine')
    zf=ZD+td*(n+.6);a=np.array([0,-.10,ZD]);b=np.array([0,GY+.02,zf]);an=np.arctan2(b[1]-a[1],b[2]-a[2]);L=np.linalg.norm(b-a)
    for x in(SX0,SX1):
        B(.06,.26,L,(x,(a[1]+b[1])/2-.06,(a[2]+b[2])/2),'pine',rx=-an);s_=1 if x>0 else -1;pole((x+s_*.06,1.02,ZD-.06),(x+s_*.06,GY+1.05,zf-.10),.045,8)
        for i in range(5):f=i/4;y0=a[1]+(b[1]-a[1])*f;zz=ZD+(zf-.12-ZD)*f;pole((x+s_*.06,y0-.05 if i<4 else GY,zz),(x+s_*.06,1.05+(GY+.02)*f+.06,zz),.05,8)
        for y in(.30,.62):[pole((x+s_*.06,y+(GY)*f0,ZD+(zf-.12-ZD)*f0),(x+s_*.06,y+(GY)*f1,ZD+(zf-.12-ZD)*f1),.013,5,'ropeb') for f0,f1 in((0,.25),(.25,.5),(.5,.75),(.75,1))]
    B(1.7,.07,.8,(0,GY+.035,zf+.32),'footg')
    for z_ in(ZD+td*n*.5,):[pole((x,GY-.1,z_),(x,GY+3.0*(1-.5)-.35,z_),.09,8) for x in(SX0,SX1)];pole((SX0-.1,GY+1.2,z_),(SX1+.1,GY+1.2,z_),.07,7)
    # the bridge: planks on two cables, ropes to hold on to
    z0,z1=KF,ZB;L=z1-z0;m=int(L/.21)
    for i in range(m):B(1.18+.05*(i%3-1),.045,L/m-.022,(-.40+.012*((i*7)%5-2),-.024,z0+L*(i+.5)/m),'pine',ry=.012*((i*3)%5-2))
    for x in(-.86,.06):pole((x,-.085,z0),(x,-.085,z1),.035,6,'ropeb')
    for x in(-1.0,.20):
        k=10;yy=lambda f:.98-.10*(1-(2*f-1)**2);[pole((x,yy(i/k),z0+L*i/k),(x,yy((i+1)/k),z0+L*(i+1)/k),.026,6,'ropeb') for i in range(k)];[pole((x,yy(i/k)*.52,z0+L*i/k),(x,yy((i+1)/k)*.52,z0+L*(i+1)/k),.014,5,'ropeb') for i in range(k)]
        q=20
        for i in range(q):f0,f1=(i+.0)/q,(i+1)/q;a_,b_=((x,-.06,z0+L*f0),(x,yy(f1),z0+L*f1)) if i%2==0 else ((x,yy(f0),z0+L*f0),(x,-.06,z0+L*f1));pole(a_,b_,.010,5,'ropeb')
        for z in(z0+.07,(z0+z1)/2,z1-.07):pole((x,-.4,z),(x,1.12,z),.06,8)
    # windows in painted frames; the big ones on the ground floor of the trees have shutters with a leaf cut in them
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;n=max(1,round(W/.62));t.sash(glass,w,a,b,lo,hi,at)
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.05,.055,hi-lo,.08)
        for i in range(n):
            x0,x1=a+W*i/n,a+W*(i+1)/n;bar(w,(x0+x1)/2,m,at,-.085,.022,hi-lo-.06,.028);bar(w,(x0+x1)/2,m+.12*(hi-lo),at,-.085,W/n-.04,.022,.028)
        for q in(a-.05,b+.05):bar(w,q,m,at,.015,.10,hi-lo+.02,.05,'pine')
        bar(w,c,hi+.07,at,.03,W+.34,.14,.08,'pine');bar(w,c,lo-.045,at,.06,W+.28,.07,.17,'pine')
        if W<1.95 and hi-lo>1.05 and w in(1,2,3) and not(at==ZF and lo<2.6 and c>1.6):
            for e,q in((-1,a),(1,b)):
                x=q+e*(.10+.19);bar(w,x,m,at,.03,.36,hi-lo+.04,.035);[bar(w,x,y,at,.054,.36,.07,.015,'pine') for y in(lo+.18,hi-.18)];[bar(w,x+d,m+.13+h_,at,.050,s_,s_,.006,'black',rz=pi/4) if w in(0,2) else bar(w,x+d,m+.13+h_,at,.050,s_*.9,s_*1.5,.006,'black') for d,h_,s_ in((0,0,.075),(0,.055,.05),(0,-.055,.05))]
    # flower boxes under two of them
    for w,c,W,y,at in((2,-3.1,1.9,U+.62,ZF),(2,3.4,2.0,U+.72,ZF)):
        bar(w,c,y-.10,at,.17,W,.20,.24,'pine')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.06,b-a+.02,.05,.20,'pine')
        for q in(a-.055,b+.055):bar(w,q,lo+hi/2 if lo<1 else (lo+hi)/2,at,.03,.11,hi-lo,.07,'pine')
        bar(w,c,hi+.08,at,.04,b-a+.42,.16,.10,'pine')
        if at==ZF:   # a little roof on two brackets
            for s_ in(-1,1):pole((c+s_*.66,hi+.02,at+.03),(c+s_*.66,hi+.40,at+.72),.04,7);B(.07,.07,.80,(c+s_*.66,hi+.44,at+.40),'pine')
            B(1.66,.05,1.0,(c,hi+.56,at+.44),'pine',rx=.30);[B(1.70,.03,.22,(c,hi+.735-.062*i,at+.06+.20*i),'cedarc' if 0 else 'walnut',rx=.36) for i in range(5)]
    # corner poles, edge boards, the ends of the rafters
    for x,z in((XL,ZB),(XL,ZF),(XR,ZB),(XR,ZF)):pole((x,-.42,z),(x,EV-.05,z),.085,9)
    for x,z in((KL,KB),(KL,KF),(KR,KB),(KR,KF)):pole((x,-.42,z),(x,TC-.05,z),.085,9)
    for w,a,b,at in((0,XL,XR,ZB),(1,ZB,ZF,XL),(2,XL,XR,ZF),(3,ZB,ZF,XR)):bar(w,(a+b)/2,FL+.02,at,.03,b-a,.15,.06,'pine')
    for w,a,b,at in((0,KL,KR,KB),(1,KB,KF,KL),(2,KL,KR,KF),(3,KB,KF,KR)):bar(w,(a+b)/2,2.62,at,.03,b-a,.15,.06,'pine')
    gz=HM+.45;cz=(ZB+ZF)/2;an=np.arctan(SL)
    for x in(XL-.50,XR+.50):
        s_=1 if x>0 else -1;l=gz*np.hypot(1,SL)
        for e in(1,-1):B(.06,.22,l+.10,(x+s_*.02,RY-gz*SL/2-.10,cz+e*gz/2),'pine',rx=e*an)
        pole((x-s_*.02,RY-.75,cz),(x-s_*.02,RY+.42,cz),.06,8);pole((x-s_*.02,RY-.62,cz-.62),(x-s_*.02,RY-.62,cz+.62),.05,7)
    for q in(ZB-.38,ZF+.38):
        for x in np.arange(XL+.05,XR,.62):
            if q>0 and abs(x-GX)<GW+.32:continue
            B(.07,.11,.42,(x,EV-.38*SL*.55-.10,q-.16*np.sign(q)),'pine',rx=np.sign(q)*an)
    l=(GW+.30)*np.hypot(1,GS);an=np.arctan(GS)
    for e in(1,-1):B(l+.06,.20,.06,(GX+e*(GW+.30)/2,GR_-(GW+.30)*GS/2-.10,ZF+.44),'pine',rz=-e*an)
    pole((GX,GR_-.80,ZF+.42),(GX,GR_+.38,ZF+.42),.055,8);pole((GX-.62,GR_-.72,ZF+.42),(GX+.62,GR_-.72,ZF+.42),.045,7)
    # a round window with a star of bars in the front gable, one in each end
    def oculus(w,c,y,at,r=.30):
        n=20;m=t.g(t.r,'black');al=w in(0,2);s_=1 if w>1 else -1;f=lambda u,v,o:(c+u,y+v,at+s_*o) if al else (at+s_*o,y+v,c+u)
        P=[f(0,0,.03)]+[f(r*np.cos(2*pi*i/n),r*np.sin(2*pi*i/n),.03) for i in range(n)];N=[(0,0,s_) if al else (s_,0,0)]*(n+1);F=np.array([[0,i+1,(i+1)%n+1] for i in range(n)]);c_=np.cross(np.array(P[1])-P[0],np.array(P[2])-P[0])@np.array(N[0]);m.add('black',np.array(P,float),F if c_>0 else F[:,::-1],np.zeros((n+1,2)),N=np.array(N,float))
        for i in range(n):a0,a1=2*pi*i/n,2*pi*(i+1)/n;pole(f((r+.04)*np.cos(a0),(r+.04)*np.sin(a0),.045),f((r+.04)*np.cos(a1),(r+.04)*np.sin(a1),.045),.045,6)
        for a0 in(0,pi/2,pi/4,3*pi/4):pole(f(r*np.cos(a0),r*np.sin(a0),.045),f(-r*np.cos(a0),-r*np.sin(a0),.045),.016,5)
    oculus(2,GX,EV+.72,ZF+.02,.32);oculus(1,cz,EV+1.35,XL,.42);oculus(3,cz,EV+1.35,XR,.42)
    # a stovepipe, and a flag on the point of the clubhouse
    t.lathe([(0,0),(.10,0),(.10,1.7),(0,1.7)],(-3.2,RY-1.1,-1.0),12,'black');t.lathe([(0,.0),(.19,.0),(.02,.16),(0,.16)],(-3.2,RY+.68,-1.0),12,'black')
    top=TC-.42*1.25+min(KR-KL,KF-KB)/2*1.25+.42*1.25;kx,kz=(KL+KR)/2,(KB+KF)/2
    pole((kx,top-.35,kz),(kx,top+1.5,kz),.035,7);B(.62,.36,.012,(kx+.35,top+1.28,kz),'ext');B(.62,.10,.014,(kx+.35,top+1.28,kz),'white')
    # a pulley arm with a bucket beside the deck, for hauling things up
    pole((X0+.30,0,ZD-.35),(X0+.30,2.5,ZD-.35),.07,8);pole((X0+.30,2.38,ZD-.5),(X0+.30,2.38,ZD+.75),.055,8);pole((X0+.30,1.75,ZD-.35),(X0+.30,2.36,ZD+.20),.04,7)
    t.lathe([(0,2.13),(.07,2.13),(.05,2.16),(.05,2.19),(.07,2.22),(0,2.22)],(X0+.30,0,ZD+.62),10,'black');pole((X0+.30,2.14,ZD+.68),(X0+.30,-1.35,ZD+.68),.011,5,'ropeb');t.lathe([(0,0),(.11,0),(.15,.28),(.135,.28),(.10,.02),(0,.02)],(X0+.30,-1.78,ZD+.68),12,'walnut')
    # a lantern beside each door
    for x,z,s_,y in((.42,ZF,1,1.75),(.42,ZB,-1,1.75),(-1.25,KF,1,1.75)):
        B(.05,.12,.05,(x,y+.10,z+s_*.03),'black');B(.03,.03,.16,(x,y+.15,z+s_*.09),'black');t.lathe([(0,y-.16),(.055,y-.16),(.065,y-.14),(.065,y+.06),(.02,y+.12),(0,y+.12)],(x,0,z+s_*.16),6,'black');t.lathe([(0,y-.13),(.068,y-.13),(.068,y+.045),(0,y+.045)],(x,0,z+s_*.16),6,'brass')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wet=n in('bath','bathu')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'pine');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'pine',p-x,.10,.022,pt((x+p)/2,.05,.011),ry=ry)
                x=k
            if n!='mech':vic.bx(m,'pine',hi-lo,.09,.035,pt((lo+hi)/2,h-.045,.0175),ry=ry)
        c4=g((r,4),'pine')
        if n in('living','main','bunk','club','look','kitchen'):   # round beams under the ceiling
            along=n in('living','kitchen','club','look');L=x1-x0;k=max(2,round((z1-z0)/1.25))
            for i in range(k):
                z=z0+(z1-z0)*(i+.5)/k;xe=x1 if n not in('living','club') else (x1-1.10)
                vic.bx(c4,'pine',xe-x0,.11,.12,((x0+xe)/2,y+h-.055,z))
        if not wet and n not in('mech','closet','closet2'):   # a post in each corner
            for x,sx in((x0,1),(x1,-1)):
                for z,sz in((z0,1),(z1,-1)):vic.bx(g((r,1 if sx>0 else 3),'pine'),'pine',.09,h-.09,.09,(x+sx*.045,y+(h-.09)/2,z+sz*.045))
