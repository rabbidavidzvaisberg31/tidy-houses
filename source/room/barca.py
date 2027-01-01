"""A Barcelona apartment house of 1908: walls of pecked stone that roll like water around three homes, iron balconies, and a roof to walk on. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.42,.30,.19);TIL=(.60,.66,.62);CEM=(.62,.55,.44);TER=(.52,.30,.20);G=0;EXT=19;WOOD='oak';U=3.6;V=7.2;RY=10.35;HA,HC=3.3,2.9;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HA:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-8.66,8.66,-5.76,5.76;L_,R_=-1.87,1.87
W3=[(-7.9,-5.9),(-4.5,-2.5)];E3=[(2.5,4.5),(5.9,7.9)]
BD=6.90   # how far out the floor of a balcony goes
PLAN=dict(H=HA,tx=.10,u0=.73,hdri='lakeside',style='barca',rail='black',ground=1,gy=GY,lot=[0,0,12,9.5],path=[0,0,9.6],foot=[0,0,9.6,7.0],rooms=[
 R('lobby','Lobby',-1.75,1.75,C,D,CEM,0),R('one','Garden apartment',A,L_,-1.2,D,OAK,.6),R('onebed','Garden apartment bedroom',A,-4.9,C,-1.32,OAK,.6),R('onebath','Garden apartment bathroom',-4.78,L_,C,-1.32,TIL,.3),R('atelier','Artist’s workshop',R_,B_,-2.2,D,CEM,-.6),R('mech','Boiler room and laundry',R_,B_,C,-2.32,TIL,-.4),
 R('hallb','First landing',-1.75,1.75,C,D,CEM,pi,U),R('salon','Salon',A,L_,-.4,D,OAK,.6,U),R('dining','Dining room',A,L_,C,-.52,OAK,.6,U),R('main','Main bedroom',R_,B_,1.2,D,OAK,-.6,U),R('dress','Dressing room',R_,4.3,-1.9,1.08,OAK,-.3,U),R('mbath','Main bathroom',4.42,B_,-1.9,1.08,TIL,-.4,U),R('kitchen','Kitchen',R_,B_,C,-2.02,CEM,-.6,U),
 R('hallc','Second landing',-1.75,1.75,C,D,CEM,pi,V,HC),R('three','Top apartment',A,L_,C,D,OAK,.6,V,HC),R('threebed','Top apartment bedroom',R_,B_,-1.2,D,OAK,-.6,V,HC),R('threecl','Top apartment closet',R_,4.4,C,-1.32,OAK,-.2,V,HC),R('threebath','Top apartment bathroom',4.52,B_,C,-1.32,TIL,-.4,V,HC),
 R('roof','Roof terrace',A,B_,C,D,TER,.6,RY,2.8),R('porch','Front step',-1.7,1.7,5.9,7.5,(.50,.47,.42),.1,G,3.0),
 R('balc','Salon balcony',-4.55,-2.45,5.9,BD,TER,.2,U,3.0),R('balcb','Bedroom balcony',2.45,4.55,5.9,BD,TER,.2,U,3.0),R('balcc','Top balcony',-4.55,-2.45,5.9,BD,TER,.2,V,2.8),R('balcd','Top bedroom balcony',2.45,4.55,5.9,BD,TER,.2,V,2.8)],
 win=[(1,2,a,b,.75,2.75,2) for a,b in W3]+[(4,2,a,b,.75,2.75,2) for a,b in E3]+[(0,2,-.85,.85,2.42,2.98,2),(1,1,3.0,4.8,.75,2.75,2),(1,1,0,1.8,.75,2.75,2),(2,1,-4.6,-2.8,.75,2.75,2),(2,0,-7.7,-5.9,.75,2.75,2),(3,0,-3.9,-2.7,1.4,2.75,1),(0,0,-.8,.8,.75,2.75,2),(4,3,3.0,4.8,.75,2.75,2),(4,3,-1.2,.6,.75,2.75,2),(5,3,-4.6,-2.8,1.4,2.75,2),(5,0,5.9,7.7,1.4,2.75,2),(5,0,2.7,3.9,1.4,2.75,1)]
  +[(7,2,*W3[0],.12,2.75,2),(9,2,*E3[1],.12,2.75,2)]+[(6,2,-.8,.8,.12,2.75,2),(7,1,3.0,4.8,.7,2.75,2),(7,1,0,1.8,.7,2.75,2),(8,1,-4.6,-2.8,.7,2.75,2),(8,0,-7.7,-5.9,.12,2.75,2),(8,0,-4.2,-2.4,.12,2.75,2),(6,0,-.8,.8,.7,2.75,2),(9,3,3.0,4.8,.7,2.75,2),(11,3,-.9,.3,1.25,2.75,1),(12,3,-4.6,-2.8,1.15,2.75,2),(12,0,5.9,7.7,1.15,2.75,2),(12,0,2.4,4.2,1.15,2.75,2)]
  +[(14,2,*W3[0],.12,2.5,2),(15,2,*E3[1],.12,2.5,2)]+[(13,2,-.8,.8,.12,2.5,2),(14,1,3.0,4.8,.7,2.5,2),(14,1,0,1.8,.7,2.5,2),(14,1,-4.6,-2.8,.7,2.5,2),(14,0,-7.7,-5.9,.7,2.5,2),(14,0,-4.2,-2.4,.7,2.5,2),(13,0,-.8,.8,.7,2.5,2),(15,3,3.0,4.8,.7,2.5,2),(15,3,-.9,.3,.7,2.5,1),(17,3,-4.6,-2.8,1.15,2.5,2),(17,0,5.9,7.7,1.15,2.5,2),(16,0,2.7,3.9,1.3,2.5,1)],
 doors=[(0,1,2.9,4.2,2.3),(0,4,2.9,4.2,2.3),(0,5,-4.6,-3.6,2.15),(1,2,-7.0,-6.0,2.15),(1,3,-3.8,-2.9,2.15),(6,7,2.9,4.2,2.3),(6,8,-4.5,-3.2,2.3),(7,8,-6.2,-4.4,2.4),(6,9,2.9,3.9,2.15),(6,12,-4.6,-3.6,2.15),(9,10,2.5,3.4,2.15),(9,11,6.0,6.9,2.15),(13,14,2.9,4.2,2.3),(13,15,2.9,3.9,2.15),(15,16,2.6,3.5,2.1),(15,17,6.0,6.9,2.1),(0,19,-.85,.85,2.35),(7,20,-4.35,-2.65,2.70),(9,21,2.65,4.35,2.70),(14,22,-4.35,-2.65,2.45),(15,23,2.65,4.35,2.45)],
 out={18:(5,),19:(0,5),20:(0,5),21:(0,5),22:(0,5),23:(0,5)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=.65,x1=1.75,z0=-2.4,z1=2.4,ax=1,s=-1,n=20,well=[.65,1.75,-2.4,2.0],rail=1,frame='black'),
  dict(a=6,b=13,x0=-1.75,x1=-.65,z0=-2.4,z1=2.4,ax=1,s=-1,n=20,well=[-1.75,-.65,-2.4,2.0],rail=1,sides=1,frame='black'),dict(a=13,b=18,x0=.65,x1=1.75,z0=-2.4,z1=2.0,ax=1,s=-1,n=17,well=[.65,1.75,-2.4,1.6],rail=1,frame='black')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Storage cellar',-1.75,7.0,-5.76,2.6,Bs.CO,-.4,'plain'),('mech','Meter and pump room',-8.0,-1.87,-5.76,-1.32,Bs.CO,.5,'plain')],[(0,1,-4.6,-3.7,2.05)],Bs.below(0,.65,1.75,-2.4,rail=1,under=1,frame='black'),('mech','stor','Laundry and bicycles'))
X0,X1,Z0,Z1=-8.8,8.8,-5.9,5.9;O=.50;RC=.50;FX,FZ=X1-RC,Z1-RC   # the stone stands O out from the wall behind it, more or less; round corners
SEG=[2*FX,pi/2*(RC+O),2*FZ,pi/2*(RC+O)]*2;CUM=np.r_[0,np.cumsum(SEG)];LL=CUM[-1]
YF=[-.06,U-.06,V-.06,RY-.02]   # the ledges at each floor
def place(s,off):   # a spot on the way round the house (from the front left corner, front, right, back, left), so far out from the wall; and which way is out
    s=np.asarray(s,float)%LL;off=np.broadcast_to(np.asarray(off,float),s.shape);k=np.clip(np.searchsorted(CUM,s,'right')-1,0,7);t=s-CUM[k];x=np.zeros_like(s);z=np.zeros_like(s);nx=np.zeros_like(s);nz=np.zeros_like(s)
    for i,(ox,oz,dx,dz,n_) in {0:(-FX,Z1,1,0,(0,1)),2:(X1,FZ,0,-1,(1,0)),4:(FX,Z0,-1,0,(0,-1)),6:(X0,-FZ,0,1,(-1,0))}.items():
        m=k==i;x[m]=ox+dx*t[m]+n_[0]*off[m];z[m]=oz+dz*t[m]+n_[1]*off[m];nx[m],nz[m]=n_
    for i,(cx,cz,a0) in {1:(FX,FZ,pi/2),3:(FX,-FZ,0),5:(-FX,-FZ,-pi/2),7:(-FX,FZ,-pi)}.items():
        m=k==i;a=a0-t[m]/SEG[1]*pi/2;nx[m]=np.cos(a);nz[m]=np.sin(a);x[m]=cx+nx[m]*(RC+off[m]);z[m]=cz+nz[m]*(RC+off[m])
    return x,z,nx,nz
def along(w,c):return {2:CUM[0]+c+FX,3:CUM[2]+FZ-c,0:CUM[4]+FX-c,1:CUM[6]+c+FZ}[w]
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
BAL=[]   # balconies: middle, half width, floor
def side(s):   # 1 along the two short sides, 0 along the front and the back
    s=np.asarray(s,float)%LL;f=lambda i:sm(CUM[i],CUM[i+1],s)*sm(CUM[min(i+3,8)],CUM[i+2],s)
    return f(1)+f(5)
def roll(s,y):   # how far the stone swells here
    s=np.asarray(s,float);y=np.asarray(y,float);a=2*pi*s/LL;k=side(s);d=O-.12*k+(1-.48*k)*(.27*np.sin(9*a+.5+.8*np.sin(y*.45))+.10*np.sin(16*a-1.3+.5*y))
    for f in YF[1:]:
        led=np.where(y>f,np.exp(-((y-f)/.045)**2),np.exp(-((f-y)/.20)**2));dep=.16-.05*k
        for c,h,g in BAL:
            if g==f:q=np.abs((s-c+LL/2)%LL-LL/2);dep=dep+.46*(1-sm(h+.05,h+.55,q))
        d=d+led*dep
    d=d+.12*sm(.35,-.35,y);t=sm(RY+.1,RY+1.0,y);d=d*(1-.35*t)
    c0=np.abs((s-along(2,0)+LL/2)%LL-LL/2);return np.where((c0<2.2)&(y<3.1),d+(.62-d)*(1-sm(1.2,2.2,c0))*sm(3.25,2.8,y),d)   # calm around the front door
topy=lambda s:RY+1.02+.26*np.sin(2*pi*5*s/LL+.8)+.14*np.sin(2*pi*11*s/LL)
class Skin:
    def __init__(s):s.P=[];s.F=[];s.n=0
    def add(s,P,F):s.P.append(np.asarray(P,float));s.F.append(np.asarray(F)+s.n);s.n+=len(P)
    def surf(s,S,Y,off=None):   # a sheet over a grid of places
        S,Y=np.broadcast_arrays(S,Y);x,z,_,_=place(S,roll(S,Y) if off is None else off);s.sheet(np.stack([x,Y,z],-1))
    def sheet(s,Q,flip=False):
        a,b=Q.shape[:2];i=np.arange(a*b).reshape(a,b);p,q,r,t=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[p,q,r],np.c_[p,r,t]]);s.add(Q.reshape(-1,3),F[:,::-1] if flip else F)
    def out(s):   # joined up, with smooth normals
        P=np.concatenate(s.P);F=np.concatenate(s.F);k,i=np.unique(np.round(P*2000).astype(int),axis=0,return_inverse=True);i=i.ravel();Q=np.zeros((len(k),3));c=np.bincount(i);[Q.__setitem__((slice(None),a),np.bincount(i,P[:,a])/c) for a in range(3)];F=i[F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        n=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);N=np.zeros_like(Q);[np.add.at(N,F[:,j],n) for j in range(3)];return Q,F,N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def openings(wins,doors):
    l=[]
    for w,a,b,lo,hi,at in wins:
        if w==2 and lo<2.45 and lo>2.4:continue
        l.append((along(w,(a+b)/2),(b-a)/2,lo,hi,w))
    for w,a,b,lo,hi,at in doors:
        if lo>1:l.append((along(w,(a+b)/2),(b-a)/2+.02,lo-.02,hi+.02,w))   # onto a balcony
    return l
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    for w,a,b,at in((2,-1.7,1.7,7.5),(1,Z1,7.5,-1.7),(3,Z1,7.5,1.7)):s.wall(w,3,a,b,GY,-.02,at)
def tube(m,mat,p,w,h=None,up=(0,1,0)):   # a square bar along a bent line
    p=np.asarray(p,float);h=h or w;t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);u=np.cross(np.tile(up,(len(p),1)),t);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;v=np.cross(t,u);P=[];N=[];F=[]
    for a,b,c,d,nn in((1,1,-1,1,v),(-1,1,-1,-1,-u),(-1,-1,1,-1,-v),(1,-1,1,1,u)):
        k=sum(map(len,P));P+=[p+u*a*w/2+v*b*h/2,p+u*c*w/2+v*d*h/2];N+=[nn,nn];n=len(p);i=np.arange(n-1);q=np.concatenate([np.c_[k+i,k+i+1,k+n+i+1],np.c_[k+i,k+n+i+1,k+n+i]]);e=np.cross(P[-2][1]-P[-2][0],P[-1][1]-P[-2][0])@nn[0];F.append(q if e>0 else q[:,::-1])
    P=np.concatenate(P);m.add(mat,P,np.concatenate(F),np.zeros((len(P),2)),N=np.concatenate(N))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;blk=g(EXT,'black');wal=g(EXT,'walnut');ops=openings(wins,doors);BAL.clear()
    BAL.extend([(c,h,YF[1] if lo<V-.1 else YF[2]) for c,h,lo,hi,w in ops if abs((lo-U)-.12)<.01 or abs((lo-V)-.12)<.01]);OUTB={(round(c,3),round(f,2)) for c,f in((along(2,(a+b)/2),YF[1] if lo<V else YF[2]) for w,a,b,lo,hi,at in doors if lo>1)}
    BAL.extend([(c,h,YF[1] if lo<V-.1 else YF[2]) for c,h,lo,hi,w in ops if abs((lo-U)+.02)<.004 or abs((lo-V)+.02)<.004])
    # wooden windows behind the stone
    for w,a,b,lo,hi,at in wins:
        W=b-a;H=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.075
        for q in(a+.03,b-.03):bar(w,q,m,at,o,.06,H,.05,'walnut')
        for q in(lo+.03,hi-.03):bar(w,c,q,at,o,W,.06,.05,'walnut')
        if H<.8:continue
        if W>1.3:bar(w,c,m,at,o,.075,H,.055,'walnut')
        bar(w,c,hi-.62,at,o,W,.05,.045,'walnut')
        for q in((a+c)/2,(b+c)/2) if W>1.3 else():bar(w,q,m,at,o,.022,H,.03,'walnut')
    sk=Skin();door=(along(2,0),.85,-.10,2.98,2);st=.36
    col={w:sorted({(round(c,3),max(h for c2,h,*_ in ops if abs(c2-c)<.35)) for c,h,_,_,w2 in ops+[door] if w2==w}) for w in range(4)}
    cells=[];edges=[]   # the house front cut into upright strips, one to each line of windows
    for i,w in((0,2),(2,3),(4,0),(6,1)):
        cs=[c for c,_ in col[w]];e=[CUM[i]]+[(a+b)/2 for a,b in zip(cs,cs[1:])]+[CUM[i+1]];S_=[]
        for a,b,c in zip(e,e[1:],cs):n=max(4,round((b-a)/st));x=np.linspace(a,b,n+1);cells.append((c,x));S_+=list(x[:-1])
        edges+=S_;edges+=list(np.linspace(CUM[i+1],CUM[i+2],6)[:-1])
    ALL=np.array(sorted(edges)+[LL]);sp=lambda *a:np.array(a)
    strips=[sp(GY-.05,-.20,.05,.36),sp(3.12,3.30,3.42,3.50,3.54,3.56,3.585,3.62,3.68)]+[sp(6.72,6.90,7.02,7.10,7.14,7.16,7.185,7.22,7.28),sp(9.86,10.03,10.15,10.25,10.31,10.33,10.355,10.39,10.45)]
    bands=[(.36,3.12),(3.68,6.72),(7.28,9.86)]
    dc=next(x for c,x in cells if abs(c-door[0])<.01)   # the strip with the front door in it
    for i,y in enumerate(strips):
        S=ALL
        if i==0:
            for q in(ALL[ALL<=dc[0]+1e-6],ALL[ALL>=dc[-1]-1e-6]):sk.surf(q[None,:],y[:,None])
        else:sk.surf(S[None,:],y[:,None])
    def corner(y0,y1):   # the round corners between the strips
        y=np.linspace(y0,y1,8)
        for i in(1,3,5,7):sk.surf(np.linspace(CUM[i],CUM[i+1],6)[None,:],y[:,None])
    for y0,y1 in bands:corner(y0,y1)
    def cell(x,ys,op,fl):
        c,h,lo,hi=op;x0,x1=x[0],x[-1];y_=1<lo<=ys[0];q=np.concatenate([np.c_[x,np.full(len(x),ys[0])],np.c_[np.full(len(ys),x1),ys][1:],np.c_[x[::-1],np.full(len(x),ys[-1])][1:],np.c_[np.full(len(ys),x0),ys[::-1]][1:-1]]);n=len(q)
        cy=(lo+hi)/2;hh=(hi-lo)/2-.015;hw=h-.015;th=np.arctan2((q[:,1]-cy)/hh,(q[:,0]-c)/hw);cs,sn=np.cos(th),np.sin(th);e=np.where(sn>0,2.7,14. if y_ else 6.);r=1/(np.abs(cs)**e+np.abs(sn)**e)**(1/e);ix,iy=c+hw*r*cs,cy+hh*r*sn
        oxs=c+(hw+fl)*r*cs;oy=cy+np.where(sn>0,hh+min(fl*.8,ys[-1]-.10-hi+.02),hh+min(fl*.5,lo-ys[0]-.03) if lo>ys[0] else hh)*r*sn;Q=[]
        for k in(1,.62,.30,.10,0):S=oxs+(q[:,0]-oxs)*k;Y=oy+(q[:,1]-oy)*k;X,Z_,_,_=place(S,roll(S,Y)-(.05 if k==0 else .012 if k==.10 else 0));Q.append(np.stack([X,Y,Z_],-1))
        d0=roll(oxs,oy)-.05
        for k in(.12,.45,1.):S=oxs+(ix-oxs)*np.sin(k*pi/2);Y=oy+(iy-oy)*np.sin(k*pi/2);X,Z_,_,_=place(S,d0*(1-k)-.085*k);Q.append(np.stack([X,Y,Z_],-1))
        Q=np.array(Q);sk.sheet(np.concatenate([Q,Q[:,:1]],1),False)
        S=np.clip(ix+(ix-c)*.0+np.sign(cs)*.16*np.abs(cs)**.3,c-h-.12,c+h+.12);Y=np.clip(iy+np.sign(sn)*.16*np.abs(sn)**.3,lo-.12,hi+.12);X,Z_,_,_=place(S,-.085);back=np.array([Q[-1],np.stack([X,Y,Z_],-1)]);sk2.sheet(np.concatenate([back,back[:,:1]],1),False)   # closes the corners behind the round opening
    sk2=Skin()
    for c,x in cells:
        for bi,(y0,y1) in enumerate(bands):
            ys=np.linspace(y0,y1,9);op=[o for o in ops if abs(o[0]-c)<.35 and y0<(o[2]+o[3])/2<y1]
            if bi==0 and abs(c-door[0])<.01:cell(x,np.concatenate([strips[0][:-1],ys]),door[:4],.34);continue
            if op:cell(x,ys,op[0][:4],.17)
            else:sk.surf(x[None,:],ys[:,None])
    # the parapet, its wavy top and its inner side
    y=np.linspace(0,1,5);T_=topy(ALL);Y=10.45+(T_-10.45)*y[:,None];sk.surf(np.broadcast_to(ALL,Y.shape),Y);o1=roll(ALL,T_);W=[]
    for k,dy in((0,0),(.25,.07),(.6,.09),(.88,.05),(1,-.03)):X,Z_,_,_=place(ALL,o1+(-.10-o1)*k);W.append(np.stack([X,T_+dy,Z_],-1))
    for k in(.5,1.):X,Z_,_,_=place(ALL,-.10);W.append(np.stack([X,T_-.03+(RY-.03-T_+.03)*k,Z_],-1))
    sk.sheet(np.array(W))
    for q in(sk,sk2):P,F,N=q.out();g(EXT,'skin').add('skin',P,F,np.zeros((len(P),2)),N=N)
    # iron balconies: leaning bars, a rail that dips and rises, and ribbons like sea grass blown through them
    for c,h,f in BAL:
        deep=(round(c,3),round(f,2)) in OUTB;far=lambda s,o:o+(BD-Z1+.12-o)*(1-np.clip(np.abs(np.asarray(s)-c)/e,0,1)**10) if deep else o   # one to stand on reaches further out
        e=h+(.36 if not deep else .48);S=np.linspace(c-e,c+e,15) if not deep else c-e*np.cos(np.linspace(0,pi,33));m_=len(S);u=(S-c)/e;off=far(S,roll(S,np.full(m_,f))-.075);ph=c*1.7+f
        def pt(S,k,y,lean=0):x,z,nx,nz=place(S,k);return np.stack([x+nx*lean,y,z+nz*lean],-1)
        hy=lambda s:f+.93+.045*np.sin((s-c)*4.2+ph);tube(blk,'black',pt(S,off,hy(S),.05),.05,.022);tube(blk,'black',pt(S,off,np.full(m_,f+.10 if deep else f+.06)),.03,.03)
        n=round(2*e/.125);s=c-e+2*e*(np.arange(n)+.5)/n;o_=far(s,roll(s,np.full(n,f))-.075)
        for a,b in zip(s,o_):yy=np.array([0,.35,.7,1.]);H=hy(a)-f-.07;x,z,nx,nz=place(np.full(4,a),np.full(4,b));le=np.array([0,.085,.095,.05]);tube(blk,'black',np.stack([x+nx*le,f+.06+H*yy,z+nz*le],-1),.017,.017,up=(nx[0],0,nz[0]))
        for q in(0,1,2):
            v=np.linspace(0,1,22);s=c+e*(-.93+1.86*v);y=f+.48+.24*np.sin(v*(9+q*2.3)+q*2.1+ph)*(1-.35*v)+.05*q;b=far(s,roll(s,np.full(22,f))-.075);tube(blk,'black',pt(s,b,y,.115+.02*q),.012,.075-.012*q)
        if deep:   # the floor: a stone tongue, thick at the wall and thin at the rim
            W=[]
            for o,y in((.06,f+.052),(1,f+.052),(1.03,f+.03),(1.03,f-.01),(.98,f-.05),(.6,f-.13),(.10,f-.24)):X,Z_,_,_=place(S,off*o+(.05 if o>.9 else 0));W.append(np.stack([X,np.full(m_,y),Z_],-1))
            sf=Skin();sf.sheet(np.array(W));P,F,N=sf.out();g(EXT,'skin').add('skin',P,F,np.zeros((len(P),2)),N=N)
        for q in(-1,1):s=c+q*e;b=float(roll(np.array([s]),np.array([f]))[0])-.075;b2=float(roll(np.array([s]),np.array([f+.6]))[0])-.03;[tube(blk,'black',pt(np.array([s,s,s]),np.array([b+(.05 if y>.5 else 0),(b+b2)/2,b2]),np.full(3,f+y)),.03,.03) for y in(.06,float(hy(s))-f)]
    # the step at the door, a lamp on either side of it, and a shell over the stair to the roof
    t.steps(-1.5,1.5,7.5,1,2)
    for q in(-1,1):
        x,z,nx,nz=[float(v[0]) for v in place(np.array([along(2,q*1.62)]),roll(np.array([along(2,q*1.62)]),np.array([2.1])))];v=np.linspace(0,1,9);tube(blk,'black',np.stack([np.full(9,x),2.02+.34*np.sin(v*pi*.8),z-.02+.30*v],-1),.022,up=(1,0,0));zz=z+.28;yy=2.02+.34*np.sin(pi*.8)
        t.lathe([(0,.0),(.03,0),(.085,-.07),(.10,-.09),(.0,-.09)][::-1],(x,yy,zz),14,'black');t.lathe([(0,-.30),(.05,-.29),(.085,-.22),(.09,-.13),(.07,-.09),(0,-.09)],(x,yy,zz),14,'white')
    nz_,na=30,18;v=np.linspace(0,1,nz_);z=-2.62+5.62*v;h=2.42*(1-v**3.6)**.62+.02;hw=1.14*(1-v**5)**.55+.01;rib=1+.050*np.abs(np.sin(v*pi*7.5));a=np.linspace(0,pi,na);cx=1.2+.10*np.sin(v*3)
    for off,fl in((0,False),(-.085,True)):
        ww=np.maximum(hw*rib+off,.004);hh=np.maximum(h*rib+off,.004);Q=np.stack([cx[:,None]+ww[:,None]*np.cos(a),RY-.02+hh[:,None]*np.sin(a)**.8,np.broadcast_to(z[:,None],(nz_,na))],-1);s=Skin();s.sheet(Q[:-1] if fl else Q,fl);P,F,N=s.out();mt='trenc' if not fl else 'skin'
        g(EXT,mt).add(mt,P,F,np.zeros((len(P),2)),N=N)
        if not fl:front=Q[0]
        else:s=Skin();s.sheet(np.array([front,Q[0]]),True);P,F,N=s.out();g(EXT,'skin').add('skin',P,F,np.zeros((len(P),2)),N=N)
COVE=[(0,0),(.012,-.17),(.03,-.115),(.062,-.062),(.115,-.03),(.17,-.012),(.17,0)]
BASE=[(0,0),(.018,0),(.018,.12),(.010,.15),(0,.16)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if q[0]!='mech':vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.14,.018,(x+p)/2,.07,.009)
                x=k
        if q[0] in('salon','dining','main','three','one'):ripple(g((r,4),'white'),x0+.35,x1-.35,z0+.35,z1-.35,y+h,1 if q[0] in('salon','three') else .8,r)
def ripple(m,x0,x1,z0,z1,y,k,seed):   # plaster worked like the sand under shallow water
    n,nn=44,40;X=np.linspace(x0,x1,n);Z=np.linspace(z0,z1,nn);X,Z=np.meshgrid(X,Z);cx,cz=(x0+x1)/2,(z0+z1)/2;u=(X-cx)/(x1-x0)*2;v=(Z-cz)/(z1-z0)*2;r=np.hypot(X-cx,Z-cz);a=np.arctan2(Z-cz,X-cx)
    e=np.clip(1-np.maximum(np.abs(u)**4,np.abs(v)**4),0,1)**.6;d=(.5+.5*np.sin(r*6.2/k-a*1+.7*np.sin(a*3+seed)))*.055*k*e*sm(.05,.5,r)+.030*e+.035*np.exp(-(r/.22)**2);Q=np.stack([X,y+.004-d*np.where(e>0,1,0),Z],-1);s=Skin();s.sheet(Q,False);P,F,N=s.out()
    if N[:,1].mean()>0:F=F[:,::-1];N=-N
    m.add('white',P,F,np.zeros((len(P),2)),N=N)
