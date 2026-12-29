"""A Vienna apartment house of 1898: green iron and glass at the street, two floors of white glazed tiles with roses climbing over them, gold under a wide flat cornice. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.46,.33,.20);TIL=(.74,.75,.72);STO=(.52,.50,.46);G=0;EXT=18;BLOCKS=True;WOOD='white';U=3.6;V=7.2;HA,HC=3.3,2.9;GY=-.45;RY=10.42
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HA:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-7.4,7.4,-5.3,5.3;L_,R_=-1.87,1.87
AX=[2.85,4.65,6.45];W3=[(-c-.5,-c+.5) for c in AX[::-1]];E3=[(c-.5,c+.5) for c in AX]
PLAN=dict(H=HA,tx=.10,u0=.73,hdri='lakeside',style='vien',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,12,9.5],path=[0,0,8.6],foot=[0,0,8.4,6.6],rooms=[
 R('lobby','Lobby',-1.75,1.75,C,D,TIL,0),R('studio','Artist’s studio',A,L_,-.6,D,OAK,.6),R('mech','Furnace room and laundry',A,L_,C,-.72,STO,.4),R('flat','Garden apartment',R_,B_,-1.2,D,OAK,-.6),R('flatbed','Garden apartment bedroom',R_,4.9,C,-1.32,OAK,-.5),R('flatbath','Garden apartment bathroom',5.02,B_,C,-1.32,TIL,-.4),
 R('hallb','First landing',-1.75,1.75,C,D,TIL,pi,U),R('salon','Salon',A,L_,-.4,D,OAK,.6,U),R('dining','Dining room',A,L_,C,-.52,OAK,.6,U),R('kitchen','Kitchen',R_,B_,C,-2.0,TIL,-.6,U),R('main','Main bedroom',R_,B_,1.2,D,OAK,-.6,U),R('dress','Dressing room',R_,4.3,-1.88,1.08,OAK,-.3,U),R('mbath','Main bathroom',4.42,B_,-1.88,1.08,TIL,-.4,U),
 R('hallc','Second landing',-1.75,1.75,C,D,OAK,pi,V,HC),R('top','Top apartment',A,L_,C,D,OAK,.6,V,HC),R('topbed','Top apartment bedroom',R_,B_,-1.2,D,OAK,-.6,V,HC),R('topcl','Top apartment closet',R_,4.2,C,-1.32,OAK,-.2,V,HC),R('topbath','Top apartment bathroom',4.32,B_,C,-1.32,TIL,-.4,V,HC),
 R('patio','Garden terrace',-4.4,4.4,-8.6,-5.44,STO,pi,G,3.0),R('porch','Front step',-1.9,1.9,5.44,6.7,STO,.1,G,3.0),R('balc','Balcony',-7.4,7.4,5.44,6.40,STO,.2,U,3.0)],
 win=[(1,2,-6.95,-2.35,.55,2.85,5),(3,2,2.35,6.95,.55,2.85,5),(0,2,-.85,.85,2.42,2.98,2),(1,1,2.6,3.8,.8,2.7,1),(1,1,.4,1.6,.8,2.7,1),(2,1,-4.0,-2.8,1.35,2.7,1),(2,0,-6.2,-5.0,1.35,2.7,1),(3,3,2.6,3.8,.8,2.7,1),(3,3,-.4,.8,.8,2.7,1),(4,0,2.7,3.9,.8,2.7,1),(5,3,-4.0,-3.0,1.4,2.7,1),(5,0,5.7,6.7,1.4,2.7,1)]
  +[(7,2,a,b,.12,2.7,1) for a,b in W3[::2]]+[(10,2,a,b,.12,2.7,1) for a,b in E3[::2]]+[(6,0,-.5,.5,.8,2.7,1),(7,1,2.6,3.8,.8,2.7,1),(7,1,.4,1.6,.8,2.7,1),(8,1,-3.6,-2.4,.8,2.7,1),(8,0,-6.6,-5.4,.8,2.7,1),(8,0,-3.9,-2.7,.8,2.7,1),(9,0,2.5,3.7,1.15,2.7,1),(9,0,5.4,6.6,1.15,2.7,1),(9,3,-4.2,-3.0,1.15,2.7,1),(10,3,2.6,3.8,.8,2.7,1),(12,3,-.9,.1,1.25,2.7,1)]
  +[(14,2,a,b,.7,2.45,1) for a,b in W3]+[(15,2,a,b,.7,2.45,1) for a,b in E3]+[(13,2,-.5,.5,.7,2.45,1),(13,0,-.5,.5,.7,2.45,1),(14,1,2.6,3.8,.7,2.45,1),(14,1,.4,1.6,.7,2.45,1),(14,1,-3.6,-2.4,1.1,2.45,1),(14,0,-6.6,-5.4,1.1,2.45,1),(14,0,-3.9,-2.7,1.1,2.45,1),(15,3,2.6,3.8,.7,2.45,1),(17,3,-4.0,-3.0,1.2,2.45,1),(16,0,2.6,3.5,1.2,2.45,1)],
 doors=[(0,1,2.9,4.2,2.3),(0,3,2.9,3.9,2.15),(0,2,-4.6,-3.6,2.15),(3,4,2.6,3.5,2.15),(3,5,5.8,6.7,2.15),(0,18,-.8,.8,2.3),(0,19,-.85,.85,2.35),
  (6,7,2.9,4.2,2.3),(6,8,-4.5,-3.2,2.3),(7,8,-6.2,-4.4,2.4),(6,10,2.9,3.9,2.15),(6,9,-4.6,-3.6,2.15),(10,11,2.6,3.5,2.15),(10,12,5.4,6.3,2.15),(13,14,2.9,4.2,2.3),(13,15,2.9,3.9,2.15),(15,16,2.6,3.5,2.1),(15,17,5.4,6.3,2.1),(6,20,-.5,.5,2.7),(7,20,*W3[1],2.7),(10,20,*E3[1],2.7)],
 out={18:(5,),19:(5,),20:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=.65,x1=1.75,z0=-2.4,z1=2.4,ax=1,s=-1,n=20,well=[.65,1.75,-2.4,2.0],rail=1,frame='black'),dict(a=6,b=13,x0=-1.75,x1=-.65,z0=-2.4,z1=2.4,ax=1,s=-1,n=20,well=[-1.75,-.65,-2.4,2.0],rail=1,sides=1,frame='black')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-1.75,5.6,-5.3,2.6,Bs.ST,-.4,'plain'),('mech','Boiler room',-7.4,-1.87,-5.3,-.72,Bs.CO,.6,'plain')],[(0,1,-4.6,-3.7,2.05)],Bs.below(0,.65,1.75,-2.4,rail=1,under=1,frame='black'),('mech','stor','Laundry and bicycles'))
X=7.54;ZF=5.44;ZB=-5.44;YT=3.52
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):
        W(w,3,a,b,GY,-.02,at)
        if w==2:W(w,1,a,b,-.02,YT,at);W(w,0,a,b,YT,RY,at)
        else:W(w,1,a,b,-.02,RY,at)
    s.slope((-X-.6,RY+.13,ZB-.3),(1,0,0),2*X+1.2,(0,-.01,1),ZF-ZB+1.35,(0,1,.01))
    for w,a,b,at in((2,-1.9,1.9,6.7),(1,ZF,6.7,-1.9),(3,ZF,6.7,1.9),(0,-4.4,4.4,-8.6),(1,-8.6,ZB,-4.4),(3,-8.6,ZB,4.4)):W(w,3,a,b,GY,-.02,at)
def roses(m,z):   # what is painted on the tiles: stems that rise between the windows, spread and flower toward the top
    g=np.random.RandomState(1898);P=[];F=[];Cc=[];n=0
    PK=[(.80,.30,.36),(.88,.48,.50),(.74,.20,.26),(.92,.62,.56)];GR=[(.16,.34,.16),(.24,.44,.20),(.34,.52,.26),(.12,.28,.18)]
    wins=[(c-.5,c+.5,lo,hi) for c in(0,*AX,*[-a for a in AX]) for lo,hi in((U+.12,U+2.7),(V+.7,V+2.45))];free=lambda x,y,r:abs(x)<X-r-.05 and y>YT+r and y<9.74-r and all(x<a-.13-r or x>b+.13+r or y<lo-.16-r or y>hi+.13+r for a,b,lo,hi in wins)
    def add(p,f,c):nonlocal n;P.append(np.c_[np.asarray(p,float),np.full(len(p),z)]);F.append(np.asarray(f)+n);Cc.append(np.asarray(c,float) if np.ndim(c)==2 else np.tile(c,(len(p),1)));n+=len(p)
    def rib(q,w0,w1,c):   # a bent band
        q=np.asarray(q,float);d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;w=np.linspace(w0,w1,len(q))[:,None]/2;s=np.c_[-d[:,1],d[:,0]]*w;k=len(q);i=np.arange(k-1);add(np.r_[q-s,q+s],np.r_[np.c_[i,i+1,k+i+1],np.c_[i,k+i+1,k+i]],c)
    def leaf(x,y,a,l,c):u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]])*l*.30;o=np.array([x,y]);d=np.array(c);add([o,o+u*l*.45-v,o+u*l,o+u*l*.45+v],[[0,1,2],[0,2,3]],[d*.8,d,d*1.15,d*1.25])
    done=[]
    def rose(x,y,r):
        if not free(x,y,r) or any((x-a)**2+(y-b)**2<(.82*(r+c))**2 for a,b,c in done):return
        done.append((x,y,r));c=np.array(PK[g.randint(4)]);t=g.uniform(0,6);k=7;an=t+np.arange(k)*2*pi/k;e=np.c_[np.cos(an),np.sin(an)];h=np.array([x,y])
        f=an+pi/k;e2=np.c_[np.cos(f),np.sin(f)];Q=[h+e*r*g.uniform(.86,1.06,(k,1)),h+e2*r*.62,h+e*r*.30]
        for a,b,ca,cb in((Q[0],Q[1],c*1.12+.05,c*.74),(Q[1],Q[2],c*1.05,c*.60)):i=np.arange(k);j=(i+1)%k;add(np.r_[a,b],np.r_[np.c_[i,j,k+i],np.c_[j,k+j,k+i]],np.r_[np.tile(ca,(k,1)),np.tile(cb,(k,1))])
        add(Q[2],[[0,i,i+1] for i in range(1,k-1)],c*.92)
    st=[s*x for x in(1.68,3.75,5.55,7.24) for s in(-1,1)]
    for x0 in st:
        v=np.linspace(YT+.04,9.62,40);ph=g.uniform(0,6);am=.10 if abs(x0)<7 else .05;am=.16 if abs(x0)<2 else am
        for q in range(2):
            w=x0+am*np.sin(v*1.5+ph+q*2.4)*np.clip((v-YT)/2,.2,1)+(q-.5)*.07;rib(np.c_[w,v],.034-.010*q,.014,GR[3] if q==0 else GR[0])
            for i in range(2,39):
                if g.rand()<.86:sd=1 if g.rand()<.5 else -1;a=pi/2-sd*g.uniform(.5,1.35);l=g.uniform(.12,.19);x_,y_=w[i]+np.cos(a)*l*.5,v[i]+np.sin(a)*l*.5;free(x_,y_,.03) and leaf(w[i],v[i],a,l,GR[g.randint(3)])
        for y in np.arange(YT+.7,9.6,.40):
            p=.30+.62*np.clip((y-YT)/6,0,1)
            if g.rand()<p:rose(x0+g.uniform(-.16,.16),y+g.uniform(-.1,.1),g.uniform(.085,.12)*(1+.5*(y-YT)/6))
    # branches over and between the windows, thick with flowers under the cornice
    for x0 in st:
        for y0,dn in((5.95,.30),(6.25,.45),(8.75,.5),(9.05,.8),(9.30,1.1),(9.5,1.2)):
            for sd in(-1,1):
                l=g.uniform(.9,1.35);t=np.linspace(0,1,14);w=np.c_[x0+sd*l*t,np.minimum(y0+(.42 if y0<7 else .30)*np.sin(t*pi*.62)+.05*np.sin(t*9+x0),9.64)];ok=[free(a,b,.02) for a,b in w];k=next((i for i,o in enumerate(ok) if not o and i>1),14)
                if k<4:continue
                w=w[:k];rib(w,.020,.008,GR[0])
                for i in range(1,k):
                    if g.rand()<.9:a=g.uniform(0,2*pi);l2=g.uniform(.10,.17);free(w[i][0]+np.cos(a)*l2,w[i][1]+np.sin(a)*l2,.0) and leaf(*w[i],a,l2,GR[g.randint(3)])
                    if g.rand()<dn*.55:rose(*(w[i]+g.uniform(-.07,.07,2)),g.uniform(.09,.165))
    for _ in range(900):   # and loose ones to fill the band above the top windows
        x,y=g.uniform(-X+.2,X-.2),9.72-abs(g.normal(0,.30));rose(x,y,g.uniform(.08,.15)) if y>8.9 else None
    P=np.concatenate(P);F=np.concatenate(F);a=P[F];nz=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])[:,2];F[nz<0]=F[nz<0][:,::-1];m.add('stain',P,F,np.zeros((len(P),2)),np.clip(np.concatenate(Cc),0,1),np.tile((0,0,1.),(len(P),1)))
def disc(m,mat,x,y,z,r,d=.03,n=24,r0=0,c=(1,1,1)):   # a round plate or ring that faces the street
    a=np.arange(n)*2*pi/n;e=np.c_[np.cos(a),np.sin(a),0*a];P=[];N=[];F=[];i=np.arange(n);j=(i+1)%n;o=np.array([x,y,z])
    def ringf(ra,za,rb,zb,na,nb):k=sum(map(len,P));P.extend([o+e*ra+[0,0,za],o+e*rb+[0,0,zb]]);N.extend([na,nb]);F.extend([np.c_[k+i,k+j,k+n+i],np.c_[k+j,k+n+j,k+n+i]])
    up=np.tile((0,0,1.),(n,1));ringf(r,0,r-.004,d*.7,e,e);ringf(r-.004,d*.7,r-.02,d,(e+up)/2**.5,up)
    if r0:ringf(r-.02,d,r0+.02,d,up,up);ringf(r0+.02,d,r0,0,up,-e)
    else:ringf(r-.02,d,.001,d,up,up)
    P=np.concatenate(P);F=np.concatenate(F);N=np.concatenate(N);a=P[F];nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);bad=np.einsum('ij,ij->i',nn,N[F[:,0]]+N[F[:,1]]+N[F[:,2]])<0;F[bad]=F[bad][:,::-1];m.add(mat,P,F,np.zeros((len(P),2)),c,N)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;br=g(EXT,'brass');ST='trenc'
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;street=w==2 and hi<3;big=W>3
        if big:   # iron and glass at the street: tall panes, a row of small squares above
            glass.append((w,a,b,lo,hi,at-.095));n=5;y=hi-.46
            for i in range(n+1):bar(w,a+W*i/n+(.03 if i==0 else -.03 if i==n else 0),m,at,-.05,.06,hi-lo,.09)
            for q in(lo+.03,y,hi-.03):bar(w,c,q,at,-.05,W,.06,.09)
            for i in range(n):
                for k in(1,2,3):bar(w,a+W*(i+k/4)/n,(y+hi)/2,at,-.06,.018,hi-y,.03)
            bar(w,c,(y+hi)/2,at,-.06,W,.018,.03);bar(w,c,lo-.05,at,.03,W+.14,.10,.16);continue
        t.sash(glass,w,a,b,lo,hi,at)
        if hi-lo>.9:bar(w,c,m,at,-.075,.05,hi-lo,.035);y=hi-(hi-lo)*.27;bar(w,c,y,at,-.075,W,.045,.035);[bar(w,u,(y+hi)/2,at,-.078,.014,hi-y,.022) for u in((a+c)/2,(b+c)/2)]
        if w==2 and lo>U:   # plain windows in the tiles with a thin gilded frame
            for u in(a-.03,b+.03):bar(w,u,m,at,.008,.06,hi-lo+.12,.03)
            bar(w,c,hi+.03,at,.008,W,.06,.03)
            if lo>V:bar(w,c,lo-.045,at,.05,W+.16,.07,.14)
        elif not street:
            for u in(a-.07,b+.07):bar(w,u,m+.0675,at,.012,.14,hi-lo+.145,.04,ST)
            bar(w,c,hi+.07,at,.012,W,.14,.04,ST);bar(w,c,lo-.05,at,.045,W+.34,.09,.13,ST);[disc(br,'brass',u,hi+.07,at+.03,.035,.012,14) for u in() ]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        if lo>1:   # glass doors to the balcony, in the same thin gilded frame as the windows
            for u in(a-.03,b+.03):bar(w,u,(lo+hi)/2,at,.008,.06,hi-lo+.12,.03)
            bar(w,c,hi+.03,at,.008,b-a,.06,.03);bar(w,c,lo-.02,at,-.07,b-a+.02,.05,.17,ST);continue
        bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2+(.33 if w==2 else 0),at,.012,.10,hi-lo+(.66 if w==2 else .0),.05)
    # iron posts and beam of the ground floor, with bolt heads
    z=ZF
    for x in(-7.32,-2.12,2.12,7.32,-1.16,1.16):
        W=.30 if abs(x)>1.5 else .22;B(W,2.68,.12,(x,1.54,z+.055));B(W+.08,.22,.17,(x,.09,z+.07));B(W+.07,.12,.17,(x,2.94,z+.07));[B(.022,2.36,.012,(x+q*W*.24,1.55,z+.121)) for q in(-1,1)]
    for q in(-1,1):B(4.6,.46,.05,(q*4.65,.22,z+.02))
    B(2*X+.02,.36,.14,(0,3.18,z+.065));B(2*X+.10,.06,.22,(0,3.02,z+.09));B(2*X+.12,.09,.26,(0,3.40,z+.10));[disc(br,'brass',x,3.19,z+.135,.045,.022,8) for x in np.linspace(-7.3,7.3,27)]
    # one long iron balcony in front of the first floor
    y=U-.07;BZ=1.05;B(2*X-.10,.07,BZ,(0,y,z+BZ/2),ST);B(2*X-.06,.10,.05,(0,y-.005,z+BZ));[B(.05,.10,BZ,(s*(X-.05),y-.005,z+BZ/2)) for s in(-1,1)]
    for x in(-7.32,-2.12,2.12,7.32):
        for k in range(5):B(.05,.06,.20,(x,y-.08-.03*k*(k+1)/2.2,z+.92-.20*k))
    rail=z+BZ-.03;zt=y+1.02
    for q in(zt,y+.12,y+.80):B(2*X-.10,.035 if q==zt else .02,.045 if q==zt else .02,(0,q,rail));[B(.045 if q==zt else .02,.035 if q==zt else .02,BZ-.03,(s*(X-.07),q,z+BZ/2)) for s in(-1,1)]
    P=np.linspace(-X+.07,X-.07,17)
    for x in P:B(.035,1.0,.035,(x,y+.52,rail))
    mm=g(EXT,'ext')
    for a,b in zip(P,P[1:]):
        c=(a+b)/2;l=b-a
        for k in(-1.65,-1.4,-1,-.62,-.3,.3,.62,1,1.4,1.65):B(.014,.68,.014,(c+k*l*.27,y+.46,rail))
        disc(mm,'ext',c,y+.46,rail-.012,.20,.024,14,.165);disc(br,'brass',c,y+.46,rail-.006,.055,.030,8)
        for k in(-.09,0,.09):B(.012,.42,.012,(c+k,y+.46,rail))
        for k in(-1.5,-.5,.5,1.5):B(.055,.055,.012,(c+k*l*.24,y+.91,rail),'brass')
    for s in(-1,1):[B(.014,.70,.014,(s*(X-.07),y+.47,z+q)) for q in np.linspace(.12,.92,8)]
    roses(g(EXT,'stain'),z+.0125)
    # under the cornice: a pale band with gilded wreaths and ribbons, then the wide flat edge
    B(2*X+.04,.60,.07,(0,10.07,z+.02),'white');B(2*X+.08,.035,.10,(0,9.755,z+.035),'brass')
    for x in[*AX,0,*[-a for a in AX]]:
        disc(br,'brass',x,10.07,z+.052,.215,.035,26,.150);disc(br,'brass',x,10.07,z+.052,.062,.035,16)
        for q in(-1,1):[B(.022,.36-.07*k,.014,(x+q*(.30+.06*k),10.15-(.0-.035*k),z+.062),'brass') for k in range(3)];B(.20,.022,.014,(x+q*.33,10.335,z+.062),'brass')
    for x in np.linspace(-6.45-.9,6.45+.9,9)[1:-1]:
        for i in range(3):
            for j in range(3):(i+j)%2==0 and B(.055,.055,.012,(x+.07*(i-1),10.05+.07*(j-1),z+.060),'brass') if abs(abs(x)%1.8-.0)>9 else None
    x0,x1,z0,z1=-X-.62,X+.62,ZB-.34,z+1.05;B(x1-x0,.05,z1-z0,(0,10.40,(z0+z1)/2),'white')
    for zz in(z0,z1):B(x1-x0+.05,.22,.05,(0,10.46,zz));B(x1-x0+.02,.030,.03,(0,10.52,zz+(.03 if zz>0 else -.03)),'brass')
    for xx in(x0,x1):B(.05,.22,z1-z0,(xx,10.46,(z0+z1)/2))
    for i in range(15):   # framed squares on its underside
        x=-7.28+1.04*i;[B(.86 if al else .035,.022,.035 if al else .70,(x+(0 if al else q*.41),10.365,z+.55+(q*.35 if al else 0)),'brass') for al in(0,1) for q in(-1,1)];B(.13,.03,.13,(x,10.36,z+.55),'brass')
    # corner strips of plaster, a line at each floor on the plain sides
    for w,a,b,at in((1,ZB,ZF,-X),(3,ZB,ZF,X),(0,-X,X,ZB)):
        for y,h in((YT-.10,.10),(V-.10,.07),(.10,.24)):
            cut=sorted((p,q) for ww,p,q,lo,hi,zz in [*doors] if ww==w and abs(zz-at)<.02 and lo-.1<y<hi);u=a-.02
            for p,q in cut+[(b+.02,)*2]:
                if p-u>.03:bar(w,(u+p)/2,y,at,.02,p-u,h,.06,ST)
                u=q
    # chimneys, a hatch
    for x,zz in((-4.6,-2.6),(4.7,-2.9),(-7.02,-.15)):B(.62,1.15,1.25,(x,11.0,zz),ST);B(.74,.10,1.37,(x,11.60,zz),ST);[B(.24,.22,.24,(x,11.74,zz+q),'black') for q in(-.32,.32)]
    t.steps(-1.45,1.45,6.7,1,2,mat='trenc');t.steps(-1.6,1.6,-8.6,-1,2,mat='trenc')
    # white lattice at the two ends of the terrace
    for s in(-1,1):
        x=s*4.30
        for q in(-8.5,-7.0,-5.52):B(.09,1.05,.09,(x,.525,q),'white');B(.13,.05,.13,(x,1.07,q),'white')
        for y in(.95,.12):B(.05,.05,2.98,(x,y,-7.01),'white')
        for q in np.arange(-8.35,-5.6,.15):B(.018,.80,.018,(x,.53,q),'white')
        for y in(.32,.53,.74):B(.018,.018,2.98,(x,y,-7.01),'white')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('lobby','studio','flat','hallb','salon','dining','main','hallc','top','topbed')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'white');k_=g((r,w),'black');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'white',p-x,.17,.020,pt((x+p)/2,.085,.010),ry=ry);vic.bx(k_,'black',p-x,.012,.004,pt((x+p)/2,.140,.022),ry=ry)
                x=k
            if good:
                T=2.78 if h>3 else 2.52   # a flat rail with a black line, a plain cove under the ceiling
                vic.bx(m,'white',hi-lo,.055,.020,pt((lo+hi)/2,T,.010),ry=ry);vic.bx(k_,'black',hi-lo,.010,.004,pt((lo+hi)/2,T,.022),ry=ry);vic.bx(m,'white',hi-lo,.07,.05,pt((lo+hi)/2,h-.035,.025),ry=ry)
                if n in('salon','dining','main','lobby','hallb'):   # small gilded squares in pairs between the rail and the ceiling
                    e=g((r,w),'brass');N=max(2,round((hi-lo)/.9))
                    for i in range(N):
                        c=lo+(hi-lo)*(i+.5)/N;[vic.bx(e,'brass',.045,.045,.006,pt(c+dx*.034,T+.16+dy*.034,.004),ry=ry) for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1))]
        if n in('salon','dining','main'):   # a framed panel of thin moldings on the ceiling
            m=g((r,4),'white');cx,cz=(x0+x1)/2,(z0+z1)/2;yy=y+h-.010
            for o in(.55,.70):
                W=x1-x0-2*o;Z=z1-z0-2*o;t=.04 if o<.6 else .018
                for s in(-1,1):vic.bx(m,'white',W,.02,t,(cx,yy,cz+s*Z/2));vic.bx(m,'white',t,.02,Z,(cx+s*W/2,yy,cz))
