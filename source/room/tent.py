"""A camp in style: a big canvas tent whose roof hangs slack between its poles, on a low platform; a bathroom tent behind, a second tent for guests or children, decks with rope between posts, cloth instead of doors. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PLK=(.55,.42,.28);CAN=(.70,.64,.48);TIL=(.56,.55,.50);STL=(.50,.48,.44);G=0;GY=-.22;EXT=9;WOOD='canvas#dfcfa8';HH_=4.85
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.25:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,B_=-3.5,3.5;ZM,ZF_,ZB_,ZK=-.66,4.3,-5.0,-7.4
PLAN=dict(H=2.25,tx=.07,u0=.73,hdri='je_gray_park',style='tent',rail='bark',hem=1,midrail=False,ground=1,gy=GY,lot=[2.0,0,8.6,9.2],path=[0,0,8.4],foot=[2.0,-.2,7.0,7.4],rooms=[
 R('living','Living tent',A,B_,ZM+.06,ZF_,PLK,.4,HH_),R('main','Main bedroom',A,B_,ZB_,ZM-.06,PLK,-.4,HH_),R('bath','Bathroom',A,-.62,ZK,ZB_-.12,TIL,.4),R('closet','Closet',-.50,1.22,ZK,ZB_-.12,PLK,0),R('mech','Pump and supply room',1.34,B_,ZK,ZB_-.12,STL,-.4),
 R('two','Small tent',5.7,9.0,-1.6,1.9,PLK,.5,2.15),
 R('porch','Front deck',-3.7,3.7,ZF_+.14,7.2,PLK,0),R('side','Side deck',B_+.14,5.56,-1.6,ZF_+.0,PLK,.4),R('nook','Corner deck',3.7,8.2,ZF_+.0,7.2,PLK,.3)],
 win=[(0,1,.7,3.4,.75,1.70,3),(1,1,-4.3,-1.5,.75,1.70,3),(1,3,-4.3,-1.5,.95,1.70,3),(2,1,-6.7,-5.8,1.20,1.75,1),(4,3,-6.7,-5.8,1.20,1.75,1),(5,2,6.3,8.4,.75,1.70,2),(5,3,-.8,1.1,.75,1.70,2)],
 doors=[(0,1,-.75,.75,2.10),(1,2,-2.5,-1.7,2.05),(1,3,-.1,.7,2.05),(1,4,1.9,2.7,2.05),(0,6,-.95,.95,2.08),(0,7,1.0,1.9,2.02),(5,7,.1,1.0,2.02),(4,9,1.7,2.6,2.02)],
 out={6:(5,),7:(5,),8:(5,)},way=[(6,8,ZF_+.2,7.1,2.2),(7,8,B_+.2,5.5,2.2)],bare=[],sky=[],stairs=[],arch=(3.62,2.10,2.58,.9))
PLAN['doors'][-1]=(4,9,1.7,2.6,2.02);PLAN['rooms'].append(R('back','Back step',1.3,3.0,ZK-1.3,ZK-.14,PLK,pi));PLAN['out'][9]=(5,);EXT=9
XW=3.64;ZR=7.45;YS=2.11;TOP=4.75;UE=XW+.55;YE=1.86
def hang(x,top=TOP,ye=YE,ue=UE,c=.32):t=abs(x)/ue;return top-(top-ye)*((1+c)*t-c*t*t)   # cloth hangs slack: steep under the ridge, flat at the eaves
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.10;f=ZF_+.14;k=ZB_-.06
    # the big tent
    for w,p,q,at in((1,k,f,-XW),(3,k,f,XW),(2,-XW,XW,f),(0,-XW,XW,k)):
        W(w,3,p,q,GY,b,at);w and W(w,0,p,q,b,YS,at)   # none at the back below the eaves: the bathroom tent joins there
    xs=np.linspace(XW,-XW,19)
    for w,at in((0,k),(2,f)):W(w,0,-XW,XW,YS,TOP,at,[(XW,TOP-YS),(2*XW,TOP-YS)]+[(x+XW,TOP-hang(x)) for x in xs]+[(0,TOP-YS)])
    U_=np.linspace(0,UE,8)
    sl=lambda x:(hang(x+.02)-hang(max(0,x-.02)))/(x+.02-max(0,x-.02))
    for q in(1,-1):
        up=0.
        for a,b_ in zip(U_,U_[1:]):d=np.hypot(b_-a,hang(a)-hang(b_));s.slope((q*a,hang(a),k-.35),(0,0,1),ZR-k+.35,(q*(b_-a),hang(b_)-hang(a),0),d+.004,(q*(hang(a)-hang(b_)),b_-a,0),soft=[*[(-q*sl(x),1,0) for x in(a,b_)],up]);up+=d
    # the bathroom tent behind, under a lean-to of canvas
    z0=ZK-.14;h0,h1=2.36,2.58
    for w,p,q,at in((1,z0,k,-XW),(3,z0,k,XW)):W(w,3,p,q,GY,b,at);W(w,1,p,q,b,h0,at);W(w,1,p,q,h0,h1,at,[(0,h1-h0),(q-p,h1-h0),(q-p,0)])
    W(0,3,-XW,XW,GY,b,z0);W(0,1,-XW,XW,b,h0,z0);sh=(h1-h0)/(k-z0);s.slope((-XW-.25,h1,k),(1,0,0),2*XW+.5,(0,-sh,-1),(k-z0+.30)*np.hypot(1,sh),(0,1,-sh))
    # the small tent: four slack sides up to one pole
    x0,x1,z0,z1=5.56,9.14,-1.74,2.04;s.box(x0,x1,z0,z1,GY,2.14,mat=1);cx,cz=(x0+x1)/2,(z0+z1)/2;o=.42;ye,yt=SY
    for a,b_,n in(((x0-o,z0-o),(x1+o,z0-o),(0,-1)),((x1+o,z1+o),(x0-o,z1+o),(0,1)),((x0-o,z1+o),(x0-o,z0-o),(-1,0)),((x1+o,z0-o),(x1+o,z1+o),(1,0))):
        L=np.hypot(b_[0]-a[0],b_[1]-a[1]);u=np.array(((b_[0]-a[0])/L,0,(b_[1]-a[1])/L));m=np.array(((a[0]+b_[0])/2-cx,(a[1]+b_[1])/2-cz));T_=(0,.13,.27,.43,.61,.80,1.);Y=lambda q:hang(q,yt,ye,1.,.45);nn=lambda t:(n[0]*(Y(max(0,t-.01))-Y(t+.01))/.02,h0,n[1]*(Y(max(0,t-.01))-Y(t+.01))/.02);h0=float(np.hypot(*m))
        up=0.
        for p,q in zip(T_,T_[1:]):
            D=np.array((m[0]*(q-p),Y(q)-Y(p),m[1]*(q-p)));d=float(np.linalg.norm(D));h=np.hypot(*m)*(q-p);o_=np.array((cx+m[0]*p,Y(p),cz+m[1]*p))-u*L/2;s.slope(o_,tuple(u),L,D,d,(n[0]*(Y(p)-Y(q)),h,n[1]*(Y(p)-Y(q))),([(L/2-L/2*p,0),(L/2+L/2*p,0)] if p else [(L/2,0)])+[(L/2+L/2*q,d+.004),(L/2-L/2*q,d+.004)],soft=[nn(max(p,.01)),nn(q),up]);up+=d
SY=(1.95,3.80)
def pole(t,P,r=.05,mat='oak',n=9):K.tube(t.g(t.r,mat),mat,[tuple(map(float,p)) for p in P],r,n)
def rope(t,a,b,r=.010,sag=0.):a,b=np.array(a,float),np.array(b,float);pole(t,[a,b] if not sag else [a+(b-a)*u-np.array([0,4*sag*u*(1-u),0]) for u in np.linspace(0,1,7)],r,'ropeb',5)
def lash(t,p,r=.055,n=3):   # rope wound round an upright pole
    for i in range(n):a=np.linspace(0,2*pi,9);K.tube(t.g(t.r,'ropeb'),'ropeb',[(p[0]+r*np.cos(q),p[1]+(i-(n-1)/2)*.020,p[2]+r*np.sin(q)) for q in a],.011,5)
def guard(t,a,b,al,at):   # low posts with three ropes hung between them, along the edge of a deck a step high
    p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));L=b-a;n=max(1,round(L/1.35));U=[a+L*i/n for i in range(n+1)]
    for u in U:pole(t,[p(u,GY),p(u,.98)],.042);[lash(t,p(u,y),.046,2) for y in(.90,.60,.30)]
    for u,v in zip(U,U[1:]):[rope(t,p(u,y),p(v,y),.013,.035) for y in(.90,.60,.30)]
def edge(t,a,b,al,at,out):   # the platform's edge: one plank on short log feet, dark below
    p=(lambda u,y,o:(u,y,at+out*o)) if al else (lambda u,y,o:(at+out*o,y,u));ry=0 if al else pi/2;L=b-a;c=(a+b)/2
    t.B(L+.03,.085,.045,p(c,-.045,0),'oak',ry=ry);t.B(L,-GY-.08,.02,p(c,GY/2-.04,-.16),'black',ry=ry)
    for u in np.linspace(a+.10,b-.10,max(2,round(L/1.3)+1)):pole(t,[p(u,GY-.02,-.07),p(u,-.085,-.07)],.075,'oak',10)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # a clear pane behind mosquito net, and the canvas flap rolled up over it
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.95))
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.010,.06,hi-lo+.12,.03,'cream')
        bar(w,c,lo-.03,at,.010,W+.12,.06,.03,'cream');bar(w,c,hi+.07,at,.06,W+.14,.11,.11,'cream')
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.035,hi-lo,.03,'cream')
        for i in range(n+1):bar(w,a+W*i/n if 0<i<n else (a if i==0 else b),hi+.07,at,.062,.035,.13,.125,'oak')
    for w,a,b,lo,hi,at in doors:t.B(*((b-a+.02,.03,.20) if w in(0,2) else (.20,.03,b-a+.02)),t.pt(w,(a+b)/2,lo-.013,at,-.07),'oak')   # a threshold from the floor to the deck
    for w,a,b,lo,hi,at in doors:   # a pole on either side and one across, tied; a flap of canvas rolled over it
        up_=.12 if w in(0,2) or abs(at)>5 else -.02
        for q in(a-.06,b+.06):pole(t,[t.pt(w,q,GY if lo<0 else lo,at,.055),t.pt(w,q,hi+up_,at,.055)],.042);lash(t,t.pt(w,q,hi+up_-.07,at,.055),.048,3)
        if w in(0,2) or abs(at)>5:pole(t,[t.pt(w,a-.20,hi+.05,at,.10),t.pt(w,b+.20,hi+.05,at,.10)],.036)   # under the low eaves there is no room for it
    f=ZF_+.14;k=ZB_-.06;G_=GY+.04
    # the frame of peeled poles: bent pairs that the cloth hangs on, a ridge pole that runs out over the deck
    for z in(f+.08,ZR-.30):
        for q in(1,-1):pole(t,[(q*(XW+.04),GY if z>f+1 else -.02,z),(q*(XW-.02),hang(XW)-.06,z)],.055);pole(t,[(q*x,hang(x)-.112,z) for x in np.linspace(XW-.02,0,13)],.040);lash(t,(q*(XW-.02),hang(XW)-.16,z),.060,4)
    pole(t,[(0,TOP-.10,f-.05),(0,TOP-.10,ZR+.16)],.055);xc=1.45;pole(t,[(-xc-.15,hang(xc)-.10,ZR-.30),(xc+.15,hang(xc)-.10,ZR-.30)],.040);[lash(t,(q*xc,hang(xc)-.10,ZR-.30),.055,3) for q in(1,-1)]
    for q in(1,-1):
        n=int((ZR-k+.3)/.40);pole(t,[(q*UE,YE,k-.35),(q*UE,YE,ZR)],.013,'ropeb',5)
        for i in range(n):t.B(.010,.13,.34,(q*(UE+.002),YE-.070,k-.15+.40*i),'cream')   # a scalloped edge
        for z in(k+.2,-1.9,1.4,f+.1,ZR-.3):
            if q>0 and -2.6<z<5:continue
            e=.3 if z>f else -.3 if z<k+1 else 0;p=(q*(UE+1.45),GY+.05,z+e);rope(t,(q*UE,YE,z),p);pole(t,[(p[0]-q*.05,GY+.26,p[2]),(p[0]+q*.05,GY-.05,p[2])],.024,'oak',7);u=np.array((q*UE,YE,z))*.45+np.array(p)*.55;t.B(.09,.022,.05,tuple(u),'oak',rz=-q*.9)   # a wooden slide to tighten the rope
    # the small tent's pole top, edge and ropes
    x0,x1,z0,z1=5.56,9.14,-1.74,2.04;cx,cz=(x0+x1)/2,(z0+z1)/2;ye,yt=SY;pole(t,[(cx,yt-.30,cz),(cx,yt+.34,cz)],.034);t.lathe([(0,0),(.05,.0),(.062,.05),(.04,.095),(0,.105)],(cx,yt+.33,cz),12,'brass');o=.42
    for x in(x0,x1):
        for z in(z0,z1):
            sx=1 if x>cx else -1;sz=1 if z>cz else -1;pole(t,[(x,GY,z),(x,2.12,z)],.040)
            if sx>0:p=(x+sx*1.55,GY+.05,z+sz*1.55);rope(t,(x+sx*o,ye,z+sz*o),p);pole(t,[(p[0]-.03,GY+.24,p[2]-sz*.03),(p[0]+.04,GY-.05,p[2]+sz*.04)],.022,'oak',7)
    for z in(z0-o,z1+o):[t.B(.33,.12,.010,(cx-(x1-x0)/2-o+.20+.39*i,ye-.065,z),'cream') for i in range(int((x1-x0+2*o)/.39)+0)]
    for x in(x0-o,x1+o):[t.B(.010,.12,.33,(x,ye-.065,cz-(z1-z0)/2-o+.20+.39*i),'cream') for i in range(int((z1-z0+2*o)/.39)+0)]
    # the decks: a low platform, ropes between posts, one broad step
    P0,P1=-3.7,8.2;z1=7.2
    for q in((P0,P1,True,z1,1),(f,z1,False,P0,-1),(ZF_,z1,False,P1,1),(5.56,P1,True,ZF_,-1),(XW,5.56,True,-1.6,-1),(2.04,ZF_,False,5.56,1)):edge(t,*q)
    for q in((P0+.06,-.95,True,z1-.06),(.95,P1-.06,True,z1-.06),(f+.10,z1-.06,False,P0+.06),(ZF_+.06,z1-.06,False,P1-.06),(5.62,P1-.06,True,ZF_+.06),(XW+.12,5.50,True,-1.54),(2.14,ZF_+.0,False,5.50)):guard(t,*q)
    t.steps(-.86,.86,z1,1,1,'oak')
    # back step
    z0=ZK-1.3;[edge(t,*q) for q in((1.3,3.0,True,z0,-1),(z0,ZK-.14,False,1.3,-1),(z0,ZK-.14,False,3.0,1))];[guard(t,z0+.06,ZK-.24,False,x) for x in(1.36,2.94)];t.steps(1.42,2.88,z0,-1,1,'oak')
    t.lathe([(0,0),(.07,0),(.07,.70),(.13,.72),(.13,.75),(0,.84)],(2.9,2.5,-6.6),12,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    hw,ys,ri,e_=PLAN['arch'];bow=lambda x:ys+ri*max(0,1-min(1,abs(x)/hw)**e_)**(1/e_)
    for r,q in enumerate(RMS):
        x0,x1,z0,z1=q[2:6]
        if q[0] in('living','main'):   # cloth overhead, hung on round poles
            mt='tcanv' if q[0]=='living' else 'tfold#f4e6cf';m=g(r,mt);T=lambda P,r_,mat='pine',n=10:K.tube(g(r,mat),mat,[tuple(map(float,p)) for p in P],r_,n);X=np.linspace(-hw,hw,25);S_=[0]
            for a,b in zip(X,X[1:]):S_.append(S_[-1]+np.hypot(b-a,bow(b)-bow(a)))
            nz_=2;Z_=[z0+(z1-z0)*i/nz_ for i in range(nz_+1)];sg=lambda x,z:bow(x)-.012-.055*(1-abs(x)/hw)**.5*sum(max(0,np.sin(pi*(z-a)/(b-a)))**.8 if a<z<b else 0 for a,b in zip(Z_,Z_[1:]))   # and it sags a little between them
            zz=np.linspace(z0-.01,z1+.01,13);P=np.array([[(x,sg(x,z),z) for z in zz] for x in X]);dx=np.gradient(P,axis=0);dz=np.gradient(P,axis=1);N=np.cross(dx,dz);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;N*=np.where(N[...,1:2]>0,-1,1);k=len(zz);F=[]
            for i in range(len(X)-1):
                for j in range(k-1):a=i*k+j;F+=[[a,a+1,a+k+1],[a,a+k+1,a+k]]
            P_=P.reshape(-1,3);F=np.array(F);N_=N.reshape(-1,3);c=np.cross(P_[F[0][1]]-P_[F[0][0]],P_[F[0][2]]-P_[F[0][0]]);F=F if c@N_[F[0][0]]>0 else F[:,::-1];m.add(mt,P_,F,np.array([(z,s) for s in S_ for z in zz]),N=N_)
            for i,z in enumerate((z0+.08,(z0+z1)/2,z1-.08)):
                for s in(1,-1):T([(s*(x1-.075),0,z),(s*(x1-.085),ys-.10,z)],.042)
                T([(x,bow(x)-.075,z) for x in np.linspace(-hw+.16,hw-.16,17)],.038);xc=1.5;T([(-xc-.10,bow(xc)-.13,z),(xc+.10,bow(xc)-.13,z)],.034)
                for s in(1,-1):
                    for cx,cy_,ax in((s*(x1-.085),ys-.16,1),(s*xc,bow(xc)-.13,0)):
                        for w in range(4):a=np.linspace(0,2*pi,10);o=(w-1.5)*.021;T([(cx+.050*np.cos(b),cy_+o,z+.050*np.sin(b)) if ax else (cx+o,cy_+.048*np.cos(b),z+.048*np.sin(b)) for b in a],.011,'jute',5)
            T([(0,bow(0)-.12,z0+.01),(0,bow(0)-.12,z1-.01)],.050)
        elif r in OUT:continue
        for w in range(4):   # along the floor: the canvas is turned in and a rope lies on it
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1);at=(z0,x0,z1,x1)[w];s=1 if w<2 else -1
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.06:put(r,w,p-x,.075,.006,(x+p)/2,.0375,.003);f=lambda u:(u,.016,at+s*.020) if al else (at+s*.020,.016,u);K.tube(g(r,'jute'),'jute',[f(x+.01),f(p-.01)],.013,6)
                x=k
REG=dict(n='Tent house',model='Tent house on a platform',style='Camping',look=2,after='bunkr',heat="None",tp="[('bt_hold',None)]",ent=['porch',0,6.6,0],
 note='People have lived in large tents for thousands of years, from the black goat-hair tents of the Middle East to the felt yurts of Central Asia. The tent with two layers of canvas over a wooden frame became the standard for travelers in East Africa about a century ago: the air between the layers keeps the inside cool.',
 hs=dict(sky='sky2',yr=1930,sz='Medium',d='Camping for people who like a real bed. Canvas hung on a frame of poles and held by ropes and pegs, cloth doors that tie back, a low platform, a bathroom tent with a composting toilet behind, a small tent for guests, and decks with rope between the posts. Wood stoves give the heat, and the water is pumped by hand from a tank. Outside: a fire ring, hammocks and trees.'),
 lot="""n='Tent house',D=17.6,gy=.22,dx=10.9,px=0,front=(0,8.3),drive=(2.0,1.5),ground='lawn',yard='tent',lab=8.6,letter='bark',
  body=[(-3.64,3.64,-7.54,4.44),(5.56,9.14,-1.74,2.04)],flat=[(-3.7,8.2,4.3,7.2),(3.64,5.56,-1.6,4.3),(1.3,3.0,-8.7,-7.5)],step=[(-.86,.86,7.2,7.56,-.02,-.22),(1.42,2.88,-9.06,-8.7,-.22,-.02)],
  low=[(-3.7,-.95,7.06,7.2,0,1.05),(.95,8.2,7.06,7.2,0,1.05),(-3.7,-3.56,4.5,7.1,0,1.05),(8.06,8.2,4.3,7.1,0,1.05),(5.6,8.1,4.3,4.42,0,1.05),(3.7,5.5,-1.6,-1.48,0,1.05),(5.44,5.56,2.1,4.3,0,1.05),(1.3,1.42,-8.7,-7.6,0,1.05),(2.88,3.0,-8.7,-7.6,0,1.05)],
  path=[(0,9.0),(0,7.0)],back=[(2.15,-10.6),(2.15,-9.0),(2.15,-7.9)],wstep=[(-1.0,1.0,7.2,8.0),(1.3,3.0,-9.5,-8.7)],edge=[(-3.66,3.66,-7.56,4.46),(5.54,9.16,-1.76,2.06),(-3.75,8.25,4.3,7.25),(3.6,5.6,-1.65,4.3),(1.25,3.05,-8.75,-7.5)],
  lamps=[(-1.3,1.9,4.7,.6),(1.3,1.9,4.7,.6)],park=[('car_wagon',10.9,-.6,'#7d8a6a',0,.0)]""")
