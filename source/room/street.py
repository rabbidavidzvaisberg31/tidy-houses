"""The street: the real outsides of the four houses round a cul-de-sac, a showroom at the end, trees, sidewalks; daylight baked -> site/street.bin
run "python3 house.py <house> --ext" for each house first, then: python3 street.py"""
import numpy as np,json,struct,zlib,pickle,cv2,sys; from math import pi,sin,cos,exp; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; from multiprocessing import Pool
from shapely.geometry import Point,LineString,Polygon,box; from shapely.ops import unary_union; from shapely import constrained_delaunay_triangles as cdt
S='/tmp/claude-0/s/865137171667/scratchpad/'; rnd=np.random.default_rng(5); FAST='--fast' in sys.argv
SUN=np.array([.24,.70,.67]);SUN/=np.linalg.norm(SUN)
CZ=-17.;RR=9.6;RW=3.8   # the turning circle and half the road
# where each house stands: x, z, which way it faces, name, how far its floor is above the ground
H=dict(beach=(-23.5,11,90,'Modern beach house'),vic=(22.5,12,-90,'Victorian house'),villa=(-26.5,-21,72,'Mediterranean villa'),craft=(27,-21,-72,'Craftsman bungalow'),show=(0,77.5,180,'Showroom'))
FRONT=dict(beach=(-5.42,8.9),vic=(.1,8.5),villa=(.6,7.8),craft=(-1.4,8.6),show=(0,5.6))   # where the front path begins
G={}   # (house, surface, material) -> pieces
def rot(a):a=a*pi/180;return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
cur=['',np.eye(3),np.zeros(3)]
def at(h):x,z,a,_=H[h];cur[:]=[h,rot(a),np.array([x,GY[h],z],float)]
GY=dict(beach=.45,vic=.75,villa=.45,craft=.75,show=.12)
def loc(p):return cur[1]@np.asarray(p,float)+cur[2]
PLN=[]   # flat faces with their own patch of baked light
def plane(key,P,F,o,u,v,sw,sh,nn,step=.07,mat=None):
    R,T=cur[1],cur[2];q=dict(h=cur[0],key=key,mat=mat,P=np.asarray(P,float)@R.T+T,F=np.asarray(F),o=R@np.array(o,float)+T,u=R@np.array(u,float),v=R@np.array(v,float),sw=sw,sh=sh,n=R@np.array(nn,float),w=max(3,int(np.ceil(sw/step))+1),hh=max(3,int(np.ceil(sh/step))+1));N=np.cross(q['P'][q['F'][:,1]]-q['P'][q['F'][:,0]],q['P'][q['F'][:,2]]-q['P'][q['F'][:,0]])
    b=(N@q['n'])<0;q['F']=np.where(b[:,None],q['F'][:,::-1],q['F']);PLN.append(q)
def rect(key,o,u,v,sw,sh,nn,holes=(),**k):   # a wall with openings
    o,u,v=map(lambda a:np.array(a,float),(o,u,v));us=sorted({0,sw,*[x for h in holes for x in h[:2]]});vs=sorted({0,sh,*[x for h in holes for x in h[2:]]});P=[];F=[]
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            a,b=(us[i]+us[i+1])/2,(vs[j]+vs[j+1])/2
            if any(h[0]<a<h[1] and h[2]<b<h[3] for h in holes):continue
            n=len(P);P+=[o+u*x+v*y for x,y in((us[i],vs[j]),(us[i+1],vs[j]),(us[i+1],vs[j+1]),(us[i],vs[j+1]))];F+=[[n,n+1,n+2],[n,n+2,n+3]]
    plane(key,P,F,o,u,v,sw,sh,nn,**k)
VT={}   # everything else: light kept at each corner
def verts(mat,P,N,F,key='',tint=None,local=True,h=None):
    P=np.asarray(P,float);N=np.asarray(N,float);F=np.asarray(F)
    if local:P=P@cur[1].T+cur[2];N=N@cur[1].T
    VT.setdefault((cur[0] if h is None else h,key,mat),[]).append((P,N,F,np.full(len(P),.5) if tint is None else np.broadcast_to(np.asarray(tint,float),len(P))))
CB=np.array([[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)*.5
def B(mat,w,h,d,c,ry=0,key='',div=1,**k):   # a box, long sides split so the light can change along them
    P=[];N=[];F=[];s=np.array([w,h,d],float)
    for ax in range(3):
        for q in(1,-1):
            n=np.zeros(3);n[ax]=q;u=np.zeros(3);u[(ax+1)%3]=1;v=np.cross(n,u);su=abs(u@s);sv=abs(v@s);nu=max(1,int(su/div));nv=max(1,int(sv/div));b=len(P)
            for i in range(nu+1):
                for j in range(nv+1):P.append((n*s/2)+u*su*(i/nu-.5)+v*sv*(j/nv-.5));N.append(n)
            for i in range(nu):
                for j in range(nv):a=b+i*(nv+1)+j;F+=[[a,a+nv+1,a+nv+2],[a,a+nv+2,a+1]]
    R=rot(ry*180/pi);verts(mat,np.array(P)@R.T+np.array(c,float),np.array(N)@R.T,F,key,**k)
def cyl(mat,pts,n=8,key='',**k):   # a tube through (x,y,z,radius)
    P=[];N=[];F=[];pts=np.array(pts,float)
    for i,p in enumerate(pts):
        d=pts[min(i+1,len(pts)-1),:3]-pts[max(i-1,0),:3];d/=np.linalg.norm(d);u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d,u)
        for j in range(n):t=2*pi*j/n;q=u*cos(t)+v*sin(t);P.append(p[:3]+q*p[3]);N.append(q)
    for i in range(len(pts)-1):
        for j in range(n):a=i*n+j;b=i*n+(j+1)%n;F+=[[a,b,b+n],[a,b+n,a+n]]
    m=len(P);P+=[p for p in P[-n:]];N+=[[0,1,0]]*n;F+=[[m,m+j,m+j+1] for j in range(1,n-1)];verts(mat,P,N,F,key,**k)
def leaves(mat,c,r,n,size,tint=(.2,.8),up=.35,h=None,flat=0.):   # a ball of leaf cards round c with radii r
    c=np.array(c,float);r=np.array(r,float);d=rnd.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);rad=rnd.uniform(.55,1,n)**.6;C=c+d*r*rad[:,None];P=[];N=[];F=[];T=[]
    for i in range(n):
        ax=d[i]+rnd.normal(size=3)*.75;ax/=np.linalg.norm(ax);u=np.cross(ax,rnd.normal(size=3));u/=np.linalg.norm(u);v=np.cross(ax,u);s=size*rnd.uniform(.75,1.25);b=len(P);P+=[C[i]-u*s-v*s,C[i]+u*s-v*s,C[i]+u*s+v*s,C[i]-u*s+v*s];nn=d[i]/r*r.mean()+np.array([0,up,0]);nn/=np.linalg.norm(nn);N+=[nn]*4;F+=[[b,b+1,b+2],[b,b+2,b+3]];T+=[rnd.uniform(*tint)]*4
    verts(mat,P,N,F,'',T,False,h if h is not None else '')
def tree(x,z,hh=7.,kind='leafA',s=1.):
    y=hh*.36;w=rnd.uniform(-.25,.25,2);cyl('bark',[(x,-.1,z,.2*s),(x+w[0]*.4,y*.5,z+w[1]*.4,.15*s),(x+w[0],y,z+w[1],.13*s),(x+w[0]*1.5,hh*.72,z+w[1]*1.5,.05*s)],9,local=False,h='')
    for k in range(5):a=k*2*pi/5+rnd.uniform(0,.6);l=hh*.24;cyl('bark',[(x+w[0],y*rnd.uniform(.85,1.1),z+w[1],.08*s),(x+w[0]+cos(a)*l*.6,y+l*.6,z+w[1]+sin(a)*l*.6,.05*s),(x+w[0]+cos(a)*l,y+l*1.15,z+w[1]+sin(a)*l,.02*s)],6,local=False,h='')
    R=hh*.30;leaves(kind,(x+w[0],hh*.70,z+w[1]),(R,R*.95,R),250,.40*s)
    for k in range(6):a=k*2*pi/6+rnd.uniform(0,.7);q=rnd.uniform(.55,.75);leaves(kind,(x+w[0]+cos(a)*R*q,hh*rnd.uniform(.52,.74),z+w[1]+sin(a)*R*q),(R*.52,R*.44,R*.52),95,.34*s)
    SOL.append(['c',x,z,.35])
SOL=[];LAB={};DOOR={}
# ---------- the houses
GL=[];TX=[]
from vic import step_ as vic_step
def pane(P,h,mat='pane',t=.7):verts(mat,P,[np.cross(P[1]-P[0],P[2]-P[0])/max(1e-9,np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0])))]*4,[[0,1,2],[0,2,3]],'',t,h=h)
def wpane(w,a,b,lo,hi,at_,mat='pane'):
    q=1 if w>1 else -1;c=[(a,lo),(b,lo),(b,hi),(a,hi)];P=np.array([[s,y,at_] for s,y in c] if w in(0,2) else [[at_,y,s] for s,y in c],float);n=np.cross(P[1]-P[0],P[2]-P[0]);ax=2 if w in(0,2) else 0
    if n[ax]*q<0:P=P[::-1]
    pane(P,None,mat,(abs(np.sin(a*12.9+lo*78.2+at_*37.7+len(cur[0]))*43758.5)%1)*.98+.01)
OPN=[]   # every opening, for the checker
def frame(w,a,b,lo,hi,at_,dp,mat='ext',key='ext.4'):   # boards lining an opening, so no daylight shows round the edges
    OPN.append((cur[0],w,a,b,lo,hi,at_));q=1 if w>1 else -1;pt=lambda s,y,o:(s,y,at_+q*o) if w in(0,2) else (at_+q*o,y,s);f=lambda s,y,ww,hh:B(mat,*((ww,hh,dp) if w in(0,2) else (dp,hh,ww)),pt(s,y,.012-dp/2),key=key,div=1.5)
    for s in(a-.012,b+.012):f(s,(lo+hi)/2,.034,hi-lo+.05)
    for y in(lo-.012,hi+.012):f((a+b)/2,y,b-a,.034)
def leaf(w,a,b,lo,hi,at_,mat='doorw',glass=False):   # a front door with panels
    q=1 if w>1 else -1;c=(a+b)/2;W=b-a;pt=lambda s,y,o:(s,y,at_+q*o) if w in(0,2) else (at_+q*o,y,s);bx=lambda s,y,ww,hh,d,o,m=mat:B(m,*((ww,hh,d) if w in(0,2) else (d,hh,ww)),pt(s,y,o),div=.7)
    bx(c,(lo+hi)/2,W+.03,hi-lo+.02,.05,-.10);frame(w,a,b,lo,hi,at_,.17);bx(c,lo+.012,W+.02,.03,.24,-.055,'stonec' if mat=='doorw' else mat)
    for i in(-1,1):
        for y0,y1 in((.12,.40),(.45,.92)):
            y0=lo+(hi-lo)*y0;y1=lo+(hi-lo)*y1;bx(c+i*W*.22,(y0+y1)/2,W*.32,y1-y0,.02,-.07);bx(c+i*W*.22,(y0+y1)/2,W*.25,y1-y0-.09,.02,-.06)
    bx(b-.09,lo+1.0,.03,.16,.05,-.05,'brass')
def garage(d,w,a,b,lo,hi,z):   # behind a garage door: the room itself, for when it stands open
    frame(w,a,b,lo,hi,z,.14);x0,x1,z0,z1,y,H_=next(q for q in d['rooms'] if q[0]=='garage')[2:8];t=y+H_
    rect('garage.0',(x0,t,z0),(1,0,0),(0,-1,0),x1-x0,H_,(0,0,1));rect('garage.1',(x0,t,z0),(0,0,1),(0,-1,0),z1-z0,H_,(1,0,0));rect('garage.3',(x1,t,z0),(0,0,1),(0,-1,0),z1-z0,H_,(-1,0,0));rect('garage.2',(x0,t,z1),(1,0,0),(0,-1,0),x1-x0,H_,(0,0,-1),[(a-x0,b-x0,t-hi,H_+.1)])
    rect('garage.5',(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0+.08,(0,1,0));rect('garage.4',(x0,t,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,-1,0));leaf(3,-.75,.1,y,y+2.12,x0+.11,'white')
for h in('vic','craft','villa'):
    d=pickle.load(open(S+f'ext_{h}.pkl','rb'));at(h)
    for p in d['planes']:plane(*p[:9],step=.07)
    for mt,P,N,F in d['trim']:verts(mt,P,N,F,'ext.4' if mt=='ext' else '')
    for g in d['glass']:wpane(*[int(g[0]),*map(float,g[1:])])
    for w,a,b,lo,hi,z in d['xd']:garage(d,w,a,b,lo,hi,z) if b-a>4 else leaf(w,a,b,lo,hi,z)
    for w,a,b,lo,hi,z in d['xw']:frame(w,a,b,lo,hi,z,.13)
# the beach house from outside: white walls, big black-framed glass, cedar, wide flat roofs
at('beach');T=3.35
def side(w,a,b,at_,holes,key='ext.0',top=T,lo=-.45,o=0):   # a wall running a..b; holes in plan numbers and heights
    ax=w in(0,2);O=(a,top,at_) if ax else (at_,top,a);u=(1,0,0) if ax else (0,0,1);nn=((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w];rect(key,O,u,(0,-1,0),b-a,top-lo,nn,[(x0-a,x1-a,top-y1,top-y0) for x0,x1,y0,y1,*_ in holes])
    q=1 if w>1 else -1;pt=lambda s,y,k:(s,y,at_+q*k) if ax else (at_+q*k,y,s);bar=lambda s,y,W,hh,d,k,m='black':B(m,*((W,hh,d) if ax else (d,hh,W)),pt(s,y,k),div=1.2)
    for x0,x1,y0,y1,n in holes:
        OPN.append((cur[0],w,x0,x1,y0,y1,at_));wpane(w,x0,x1,y0,y1,at_-q*.12)
        for s in np.linspace(x0,x1,n+1):bar(s+(.03 if s==x0 else -.03 if s==x1 else 0),(y0+y1)/2,.06,y1-y0,.16,-.06)
        for y in(y0+.03,y1-.03):bar((x0+x1)/2,y,x1-x0,.06,.16,-.06)
side(0,-8.14,9.14,-5.34,[(-7.6,-4.0,0,2.45,3),(-2.85,2.65,0,2.45,4),(4.6,8.6,1.02,2.45,4)])
side(1,-5.34,4.34,-8.14,[(-4.4,-3.2,.95,2.45,1)]);side(3,-5.34,5.94,9.14,[(-4.4,-1.0,0,2.45,3)])
side(2,-8.14,-2.9,4.34,[(-4.75,-3.55,1.45,2.45,1)],key='ext.1')
side(1,4.34,5.94,-2.9,[]);side(0,9.14,11.34,1.58,[],top=2.98);side(3,1.58,5.94,11.34,[(3.0,4.4,1.75,2.45,1)],top=2.98);side(2,9.14,11.34,5.94,[],top=2.98)   # the mechanical room
side(2,-2.9,9.14,5.94,[(-2.45,-.55,0,2.45,2),(.9,4.2,.45,2.45,4),(5.9,8.2,1.15,2.45,2)])
leaf(1,4.55,5.5,0,2.12,-2.9)
for x0,x1,z0,z1,y,t in((-8.9,9.9,-6.6,4.95,3.35,.26),(-3.5,9.9,4.95,7.3,3.35,.26),(9.14,11.6,1.32,6.2,2.98,.2)):   # roofs
    rect('ext.2',(x0,y+t,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0));rect('ext.4',(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,-1,0))
    for w,o,u,l,nn in((0,(x0,y+t,z0),(1,0,0),x1-x0,(0,0,-1)),(1,(x0,y+t,z0),(0,0,1),z1-z0,(-1,0,0)),(2,(x0,y+t,z1),(1,0,0),x1-x0,(0,0,1)),(3,(x1,y+t,z0),(0,0,1),z1-z0,(1,0,0))):rect('ext.4',o,u,(0,-1,0),l,t,nn)
B('ext',.9,1.1,.7,(6.4,4.0,-2.6),key='ext.0')   # chimney
for x,z in((-3.1,7.0),(9.4,7.0)):B('black',.12,3.8,.12,(x,1.45,z))
rect('patio.5',(-8.1,0,4.34),(1,0,0),(0,0,1),5.2,4.46,(0,1,0))
for a,b,z in((-8.1,-2.9,8.8),):rect('ext.3',(a,0,z),(1,0,0),(0,-1,0),b-a,.45,(0,0,1))
rect('ext.3',(-8.1,0,4.34),(0,0,1),(0,-1,0),4.46,.45,(-1,0,0));rect('ext.3',(-2.9,0,5.94),(0,0,1),(0,-1,0),2.86,.45,(1,0,0))
for i in range(2):B('stonec',1.8,.05,.36,(-5.42,-.15*(i+1)-.025,8.98+.30*i));vic_step(lambda *a:B('stonec',*a),-6.29,-4.55,8.97+.30*i,.32,-.15*(i+1)-.03,-.15*(i+2)-.02,-.48)
rect('deck.5',(-8.1,0,-8.6),(1,0,0),(0,0,1),17.2,3.26,(0,1,0));rect('deck.5',(-8.1,0,-8.6),(1,0,0),(0,-1,0),17.2,.45,(0,0,-1))
for x in(-8.1,9.1):rect('deck.5',(x,0,-8.6),(0,0,1),(0,-1,0),3.26,.45,(np.sign(x),0,0))
for mt,P,N,F in pickle.load(open(S+'ext_beach.pkl','rb'))['rail']:verts(mt,P,N,F,'')
for k in range(5):   # planter and a slatted screen beside the entry
    B('cedarc',.05,2.9,.09,(-2.4+k*.0-.42,1.45,6.15+k*.2))
B('black',5.0,.5,.5,(2.6,-.2,6.35),div=1);[leaves('leafB',loc((x,.22,6.35)),(.42,.30,.3),26,.15,h='') for x in np.arange(.5,5,.6)]
# ---------- the showroom
at('show');W,D,HT=11.,8.,4.7
for z,nn in((-D,(0,0,-1)),(-D+.2,(0,0,1))):rect('white',(-W,HT,z),(1,0,0),(0,-1,0),2*W,HT,nn)
for q in(-1,1):rect('white',(q*W,HT,-D),(0,0,1),(0,-1,0),5.,HT,(q,0,0));rect('white',(q*(W-.2),HT,-D),(0,0,1),(0,-1,0),5.,HT,(-q,0,0))
rect('sfloor',(-W,0.02,-D),(1,0,0),(0,0,1),2*W,D+2,(0,1,0));rect('stoneb',(-W-.4,0,2),(1,0,0),(0,0,1),2*W+.8,3.6,(0,1,0));rect('white',(-W,HT,-D),(1,0,0),(0,0,1),2*W,D+2,(0,-1,0))
rect('roofw',(-W-1.2,HT+.5,-D-1),(1,0,0),(0,0,1),2*W+2.4,D+5.2,(0,1,0));rect('cedars',(-W-1.2,HT,2),(1,0,0),(0,0,1),2*W+2.4,2.2,(0,-1,0))
for o,u,l,nn in(((-W-1.2,HT+.5,4.2),(1,0,0),2*W+2.4,(0,0,1)),((-W-1.2,HT+.5,-D-1),(1,0,0),2*W+2.4,(0,0,-1)),((-W-1.2,HT+.5,-D-1),(0,0,1),D+5.2,(-1,0,0)),((W+1.2,HT+.5,-D-1),(0,0,1),D+5.2,(1,0,0))):rect('black',o,u,(0,-1,0),l,.5,nn)
for i,x in enumerate(np.linspace(-W,W,12)):B('black',.09,HT,.14,(x,HT/2,2))
for y in(.05,2.65,HT-.05):B('black',2*W,.09,.14,(0,y,2))
for q in(-1,1):
    for z in(-3,-.5,2):B('black',.14,HT,.09,(q*W,HT/2,z))
    wpane(3 if q>0 else 1,-3,2,0,HT,q*W,'clearp');wpane(2,min(q*1.0,q*W),max(q*1.0,q*W),0,HT,2,'clearp')
wpane(2,-1,1,2.65,HT,2,'clearp')
P=np.array([[-3.6,HT+.65,4.05],[3.6,HT+.65,4.05],[3.6,HT+1.75,4.05],[-3.6,HT+1.75,4.05]]);verts('sign',P,[[0,0,1]]*4,[[0,1,2],[0,2,3]])
def mini(x,z,c,rc,w=1.3,d=1.0,hh=.7,two=False):   # a little model house on a stand
    B('white',1.9,.85,1.6,(x,.44,z));B('modgrass',1.7,.03,1.4,(x,.88,z));y=.9;B(c,w,hh,d,(x,y+hh/2,z));r=hh*.6;a=w/2+.08;e=d/2+.08;y1=y+hh
    for q in(1,-1):n=np.array([0,e,q*r]);verts(rc,np.array([[x-a,y1,z+q*e],[x+a,y1,z+q*e],[x+a,y1+r,z],[x-a,y1+r,z]]),[n/np.linalg.norm(n)]*4,[[0,1,2],[0,2,3]] if q>0 else [[0,2,1],[0,3,2]])
    for q in(1,-1):verts(c,np.array([[x+q*w/2,y1,z-d/2],[x+q*w/2,y1,z+d/2],[x+q*w/2,y1+r*.86,z]]),[[q,0,0]]*3,[[0,1,2]] if q<0 else [[0,2,1]])
    B('doorw',.17,.34,.02,(x,y+.17,z+d/2+.01))
    for q in(-1,1):B('black',.2,.22,.02,(x+q*w*.32,y+hh*.55,z+d/2+.01))
for x,z,c,r in((-7.6,-2.2,'mred','mslate'),(-3.8,-3.6,'mblue','mslate'),(3.8,-3.6,'mstone','mterra'),(7.6,-2.2,'mgreen','mslate')):mini(x,z,c,r)
B('cedarc',2.6,1.05,.7,(0,.52,-5.6));B('white',2.8,.06,.85,(0,1.08,-5.6))
for x in np.linspace(-8,8,5):B('lampg',.9,.05,.9,(x,HT-.06,-2.5))
# ---------- ground
cur[:]=['',np.eye(3),np.zeros(3)];C=Point(0,CZ).buffer(RR,64);road=unary_union([box(-RW,CZ,RW,65),box(-27,60.5,70,67.5),C])   # the street, and the road it meets at the far end with the showroom across it
island=Point(0,CZ).buffer(3.1,48);road=road.buffer(2.5).buffer(-2.5,quad_segs=16)
curb=road.buffer(.22).difference(road);walkp=road.buffer(3.0).difference(road.buffer(1.45)).intersection(box(-60,-60,60,88));pads=[];drives=[]
for h in H:
    at(h);x,z=FRONT[h];p=loc((x,0,z));n=np.array([p[0],p[2]]);f=loc((x,0,z+60));L=LineString([n,(f[0],f[2])]);hit=L.intersection(road.buffer(2.2));e=np.array(min(hit.coords,key=lambda c:np.hypot(*(np.array(c)-n))) if hit.geom_type=='LineString' else (n[0],n[1]));wd=1.0 if h=='beach' else 3.2 if h=='show' else .8
    pads.append(LineString([n-(e-n)/np.linalg.norm(e-n)*.7,e]).buffer(wd,cap_style=2));DOOR[h]=[float(p[0]),float(p[2])];y=dict(beach=5.6,vic=13.6,villa=9.6,craft=7.6,show=7.6)[h];c=loc((0,0,0 if h!='show' else 0));LAB[h]=[float(c[0]),y+GY[h],float(c[2])]
for dh,dx,dz0,dw in(('craft',6.7,14.15,2.5),('vic',-8.75,-1.5,1.6),('beach',-10.35,-1.5,1.6),('villa',-8.85,-1.0,1.6)):   # a driveway for everyone
  at(dh);a=loc((dx,0,dz0));b=loc((dx,0,45));L=LineString([(a[0],a[2]),(b[0],b[2])]);e=L.difference(road);e=list(e.geoms)[0] if e.geom_type!='LineString' else e;drives.append(LineString([e.coords[0],np.array(e.coords[-1])+(np.array(e.coords[-1])-np.array(e.coords[0]))*.02]).buffer(dw,cap_style=2))
cur[:]=['',np.eye(3),np.zeros(3)];curb=curb.difference(unary_union(drives));GR=(-62.,-66.,62.,92.)
gx=lambda z:-37.4+.9*sin(z*.13)+.5*sin(z*.31+1);gz=lambda x:-.045*max(0.,-40-x);coast=lambda z:(lambda t:(1-exp(-t/30))*(8*sin(t*.027)+3.2*sin(t*.081+.6)+1.1*sin(t*.23)))(max(0.,-60-z,z-88))   # where the lawn ends and the sand begins; how the sand falls away to the water
PIER=(-62.,-34.6,5.4,1.0,.30)   # the boardwalk from the beach house: from, to, middle, half width, height
def flat(mat,g,y,sides=None):
    for t in cdt(g).geoms:
        c=np.array(t.exterior.coords)[:3]
        d,e=c[1]-c[0],c[2]-c[0]
        if d[0]*e[1]-d[1]*e[0]>0:c=c[::-1]   # facing up
        FLT.setdefault(mat,[]).append(np.c_[c[:,0],np.full(3,y),c[:,1]])
    if sides:
        for r in [q for pg in(g.geoms if hasattr(g,'geoms') else [g]) for q in(pg.exterior,*pg.interiors)]:
            c=np.array(r.coords)
            for a,b in zip(c[:-1],c[1:]):
                d=b-a;l=np.linalg.norm(d)
                if l<1e-6:continue
                m=(a+b)/2;n=np.array([d[1],-d[0]])/l;n=n if not g.contains(Point(m+n*.02)) else -n;P=np.array([[a[0],y-sides,a[1]],[b[0],y-sides,b[1]],[b[0],y,b[1]],[a[0],y,a[1]]]);nn=[n[0],0,n[1]];F=[[0,1,2],[0,2,3]]
                if np.cross(P[1]-P[0],P[2]-P[0])@nn<0:F=[[0,2,1],[0,3,2]]
                verts('curbc',P,[nn]*4,F,local=False,h='')
FLT={}
def sand():
    zs=np.r_[np.linspace(-420,-260,12)[:-1],np.linspace(-260,-66,90)[:-1],np.linspace(-66,92,120),np.linspace(92,260,80)[1:],np.linspace(260,420,12)[1:]];L=[]
    f=lambda s,z:[gx(z)+(.4 if GR[1]<=z<=GR[3] else 0),-40.,-43.,-46.,-50.,-70.][s]
    for a,b in zip(zs[:-1],zs[1:]):
        for s in range(5):
            q=[(f(s,a),a),(f(s+1,a),a),(f(s+1,b),b),(f(s,b),b)];p=[np.array([x+coast(z),(gz(x) if s_ else -.012),z]) for (x,z),s_ in zip(q,(s,s+1,s+1,s))]
            for t in((0,1,2),(0,2,3)):
                c=np.array([p[i] for i in t]);c=c if np.cross(c[1]-c[0],c[2]-c[0])[1]>0 else c[::-1];L.append(c)
    FLT['sand']=L
def spot(h,x,z,y=0):
    X,Z,a,_=H[h];p=rot(a)@[x,0,z]+[X,0,Z];return [round(float(p[0]),3),round(y+GY[h],3),round(float(p[2]),3)]
WK_STEP=dict(beach=[(-6.32,-4.52,8.8,9.5),(4.6,6.6,-9.3,-8.6)],vic=[(-1.0,1.2,7.4,8.4),(-1.3,1.3,-11.6,-10.6)],craft=[(-2.5,-.3,7.6,8.6),(-.8,1.0,-9.44,-8.5)],villa=[(-.4,1.6,6.7,7.3),(-1.2,1.2,-9.3,-8.7)])
EDGE={}   # a gravel strip where each house meets the lawn
for h,rs_ in dict(beach=[(-8.14,9.14,-8.6,4.4),(-2.9,9.14,4.3,6.0),(9.0,11.4,1.5,6.0),(-8.1,-2.9,4.3,8.8)],vic=[(-6.2,6.2,-5.2,7.45),(-6.65,6.65,-10.7,-5.1)],craft=[(-6.7,3.8,-5.2,7.7),(3.7,9.8,-1.2,5.2),(4.06,9.34,5.1,14.2),(-3.5,3.85,-8.6,-5.1)],villa=[(-6.7,6.7,-8.75,6.7),(3.9,6.7,6.6,7.4)],show=[(-11.0,11.0,-8.0,2.2)]).items():
    x,z,a,_=H[h];R=rot(a);g=unary_union([Polygon([(R@[p,0,q])[[0,2]]+[x,z] for p,q in((x0,z0),(x1,z0),(x1,z1),(x0,z1))]) for x0,x1,z0,z1 in rs_]);EDGE[h]=(g,g.buffer(.42,join_style=2).difference(g.buffer(-.3)))
pv=unary_union([road.buffer(3.0),*pads,*drives]);edge=unary_union([e[1] for e in EDGE.values()]).difference(pv);NOG=unary_union([road.buffer(.25),walkp,*pads,*drives,edge,*[e[0] for e in EDGE.values()]])
flat('bed',edge,.035,.035);LAWN=Polygon([(gx(z),z) for z in np.linspace(GR[1],GR[3],120)]+[(GR[2],GR[3]),(GR[2],GR[1])]);NOG=unary_union([NOG,box(GR[0],GR[1],GR[2],GR[3]).difference(LAWN)]);flat('lawn',LAWN,0);sand();flat('road',road,.03);flat('curb',curb,.12,.12);flat('walk',walkp.difference(unary_union(drives)),.06);flat('walk',unary_union(pads).difference(road.buffer(3.0)),.055)
flat('drive',unary_union(drives),.05);flat('curb',island.difference(island.buffer(-.25)),.14,.14);flat('bed',island.buffer(-.25),.10)
# ---------- trees and planting
tree(0,CZ,9.5,'leafA',1.35);SOL[-1][3]=3.2
[leaves('leafF',(cos(a)*2.1,.28,CZ+sin(a)*2.1),(.42,.26,.42),30,.13,h='') for a in np.arange(0,2*pi,.44)]
yard=[(-9.0,27,7.5,'leafA'),(-8.4,-1.5,6.6,'leafP'),(9.2,-1.6,6.8,'leafP'),(-9.2,41,7.2,'leafA'),(9.6,53,7.4,'leafA'),(-3.5,-47,8.2,'leafA'),(6,-50,8.6,'leafB'),(-14.5,-39,7.4,'leafA'),(14.5,-39,7.2,'leafA'),(-18,-52,9,'leafA'),(18,-53,9.4,'leafA')]
def frond(p,a,l,dr):   # one arching palm leaf with drooping leaflets
    P=[];N=[];F=[];o=np.array([cos(a),0,sin(a)]);sd=np.array([-sin(a),0,cos(a)]);n=15
    for i in range(n):
        t=(i+.7)/n;c=np.array(p)+o*l*(t-.12*t*t)+np.array([0,l*(.38*t-dr*t*t),0]);T_=o*(1-.24*t)+np.array([0,.38-2*dr*t,0]);T_/=np.linalg.norm(T_);w=l*.30*sin(pi*min(1,t*.86+.14))**.7;b_=l/n*.42
        for q in(-1,1):
            e=c+sd*q*w*.86+T_*w*.55-np.array([0,w*.42,0]);k=len(P);up=np.cross(T_,sd);up*=np.sign(up[1]) or 1;up=up+sd*q*.35;P+=[c-T_*b_,c+T_*b_,e];N+=[up]*3;F+=[[k,k+1,k+2],[k,k+2,k+1]]
    return P,N,F
def palm(x,z,hh,lean=(0,0),y=0.):
    t=np.linspace(0,1,10);cyl('palmt',[(x+lean[0]*s*s,y-.1+hh*s,z+lean[1]*s*s,.17-.07*s+.05*(s<.05)+.012*(i%2)) for i,s in enumerate(t)],9,local=False,h='');top=(x+lean[0],y+hh-.1,z+lean[1]);P=[];N=[];F=[]
    for k in range(21):p,n,f=frond(top,k*2.39996,rnd.uniform(2.1,2.7)*(hh/6.5)**.4,.30+.55*(k/21));F+=[[i+len(P) for i in q] for q in f];P+=p;N+=n
    verts('palmf',P,N,F,'',None,False,'');SOL.append(['c',x,z,.28])
def tuft(x,z,y,s=1.):   # beach grass
    P=[];N=[];F=[]
    for i in range(16):a=rnd.uniform(0,2*pi);h_=rnd.uniform(.35,.75)*s;o=np.array([x+cos(a)*.10*s,y-.03,z+sin(a)*.10*s]);sd=np.array([-sin(a),0,cos(a)])*.012;tp=o+np.array([cos(a)*h_*.55,h_,sin(a)*h_*.55]);k=len(P);P+=[o-sd,o+sd,tp];N+=[[cos(a)*.5,.8,sin(a)*.5]]*3;F+=[[k,k+1,k+2],[k,k+2,k+1]]
    verts('duneg',P,N,F,'',None,False,'')
for x,z,hh,l in((-37.6,27,6.2,(-.9,.3)),(-38.6,18.5,7.2,(-1.3,-.2)),(-37.2,-3.2,6.6,(-1.0,.5)),(-39.4,-9.5,7.6,(-1.5,.4)),(-39.0,-37,7.0,(-1.2,-.4)),(-37.4,40,6.8,(-1.0,.2)),(-41.0,-44,6.4,(-1.4,.3)),(-33.0,1.2,5.6,(.5,-.4)),(-40.6,33.5,6.6,(-1.6,0))):palm(x,z,hh,l,gz(x))
for z in np.arange(-62,88,1.15):
    x=gx(z)-rnd.uniform(-.2,2.2)
    if rnd.random()<.62 and not(3.6<z<7.2):tuft(x,z,gz(x),rnd.uniform(.7,1.25))
cur[:]=['',np.eye(3),np.zeros(3)]
for i in range(int((PIER[1]-PIER[0])/.17)):   # the boardwalk and the pier
    x=PIER[0]+.085+.17*i;B('cedarc',.155,.05,PIER[3]*2,(x,PIER[4]-.025,PIER[2]))
for q in(-1,1):B('cedarc',PIER[1]-PIER[0],.16,.09,((PIER[0]+PIER[1])/2,PIER[4]-.13,PIER[2]+q*(PIER[3]-.12)))
for x in np.arange(PIER[0]+.2,PIER[1],2.4):
    for q in(-1,1):t_=x<-44;cyl('palmt',[(x,-3,PIER[2]+q*(PIER[3]+.05),.10),(x,PIER[4]+(.95 if t_ else -.02),PIER[2]+q*(PIER[3]+.05),.10)],9,local=False,h='')
for q in(-1,1):
    for y in(.50,.90):B('cedarc',-44-PIER[0]-.2,.07,.045,((PIER[0]+.2-44)/2,PIER[4]+y,PIER[2]+q*(PIER[3]+.05)))
B('cedarc',.045,.07,PIER[3]*2,(PIER[0]+.2,PIER[4]+.9,PIER[2]));B('cedarc',.045,.07,PIER[3]*2,(PIER[0]+.2,PIER[4]+.5,PIER[2]))
back=[(-13,51,7.6),(17,54,7.5),(-25,54,9),(28,54,9.4),(-17,82,9),(17,83,9.5),(-6,89,10),(7,90,10),(-28,77,8.4),(30,78,9.6),(43,74,9),(-19,90,9.4),(20,91,10),(41,45,9.8),(-28,-50,10),(28,-52,10.5),(42,-43,9.5),(47,-25,10),(43,-6,9),(42,10,10),(41,27,9.6),(-28,33,8.2),(34,30,8.6),(-6,-60,9.5),(7,-61,10),(-22,44,8.4),(33,47,8.6)]
for x,z,hh,k in yard:tree(x,z,hh,k)
for x,z,hh in back:tree(x+rnd.uniform(-1,1),z+rnd.uniform(-1,1),hh,'leafA' if rnd.random()<.7 else 'leafB',1.2)
def bed(h,x0,x1,z,step=.75,kinds=('leafB','leafB','leafF')):   # shrubs along the front of a house
    at(h)
    for i,x in enumerate(np.arange(x0,x1,step)):p=loc((x+rnd.uniform(-.1,.1),0,z+rnd.uniform(-.1,.1)));r=rnd.uniform(.36,.5);leaves(kinds[i%len(kinds)],(p[0],r*.8,p[2]),(r,r*.9,r),44,.17,h='')
for h in('beach','vic','craft','villa'):   # low plants all round, clear of steps, paths and doors
    g=EDGE[h][0].buffer(.12,join_style=2).exterior;clear=unary_union([pv.buffer(.25)]+[Polygon([np.array(spot(h,x_,z_))[[0,2]] for x_,z_ in((s[0]-.35,s[2]-.6),(s[1]+.35,s[2]-.6),(s[1]+.35,s[3]+.6),(s[0]-.35,s[3]+.6))]) for s in WK_STEP[h]])
    for i,t in enumerate(np.arange(.3,g.length,.62)):
        p=g.interpolate(t+rnd.uniform(-.12,.12))
        if clear.contains(p) or rnd.random()<.12:continue
        r=rnd.uniform(.17,.30);leaves(('leafB','leafB','leafG','leafF')[int(rnd.integers(4))],(p.x,r*.75,p.y),(r,r*.85,r),18,.12,h='')
bed('vic',2.2,6.4,6.0) if 0 else 0;bed('vic',-6.3,-3.2,9.2);bed('craft',-7.0,-3.2,9.2);bed('villa',-6.6,-3.6,8.3);bed('villa',3.6,6.8,8.4);bed('beach',5.4,9.0,7.9);bed('show',-10.5,-4.2,6.2,.8,('leafB',));bed('show',4.4,10.8,6.2,.8,('leafB',))
cur[:]=['',np.eye(3),np.zeros(3)]
LAMPS=[]
for x,z in((-7.4,70.2),(7.4,70.2),(-5.9,46),(-5.9,33),(5.9,20),(-5.9,5),(6.9,-3.6),(-11.6,-26.5),(11.6,-26.5)):   # street lamps
    LAMPS.append([x,3.56,z,1.5,1]);    cyl('black',[(x,0,z,.11),(x,.5,z,.10),(x,.55,z,.055),(x,3.3,z,.045)],10,local=False,h='');B('black',.34,.04,.34,(x,3.34,z));B('lampg',.24,.40,.24,(x,3.56,z));B('black',.40,.06,.40,(x,3.79,z));B('black',.2,.10,.2,(x,3.87,z));SOL.append(['c',x,z,.2])
for h,m in(('beach','black'),('vic','mred'),('villa','mterra'),('craft','mgreen')):   # letter boxes by the walk
    at(h);x,z=FRONT[h];p=loc((x+1.7,0,z));f=loc((x+1.7,0,z+60));n=np.array([p[0],p[2]]);L=LineString([n,(f[0],f[2])]).intersection(road.buffer(1.1));c=np.array(L.coords[0]) if L.geom_type=='LineString' else np.array(L.geoms[0].coords[0]);a=H[h][2]*pi/180;cur[:]=['',np.eye(3),np.zeros(3)];B('white',.09,1.05,.09,(c[0],.52,c[1]),ry=a);B(m,.22,.24,.48,(c[0],1.16,c[1]),ry=a);SOL.append(['c',float(c[0]),float(c[1]),.2])
for (x,_,z),a in((spot('show',-4.8,5.4),pi),(spot('show',4.8,5.4),pi)):   # benches
    B('cedarc',1.6,.07,.45,(x,.5,z),ry=a);B('cedarc',1.6,.4,.05,(x-sin(a)*.24,.8,z-cos(a)*.24),ry=a);[B('black',.06,.5,.42,(x+q*.65*cos(a),.25,z-q*.65*sin(a)),ry=a) for q in(-1,1)];SOL.append(['c',x,z,.75])
# what a walker meets, in house terms. body: walls to the sky; low: rails, posts and low walls [x0,x1,z0,z1,from,to]; flat: floors [x0,x1,z0,z1]; step: [x0,x1,z0,z1, height at z0, height at z1]
A=99
WK=dict(
 beach=dict(body=[(-8.14,9.14,-5.34,4.34),(-2.9,9.14,4.3,5.94),(9.1,11.34,1.58,5.94)],flat=[(-8.1,-2.9,4.3,8.82),(-8.1,9.1,-8.62,-5.3)],step=[(-6.32,-4.52,8.8,9.5,0,-.45),(4.6,6.6,-9.3,-8.6,-.45,0)],
  low=[(-8.1,4.6,-8.6,-8.48,0,1.05),(6.6,9.1,-8.6,-8.48,0,1.05),(-8.1,-7.98,-8.6,-5.3,0,1.05),(8.98,9.1,-8.6,-5.3,0,1.05),(-8.1,-7.94,4.3,8.8,0,.47),(-8.1,-6.2,8.64,8.8,0,.47),(-4.65,-2.9,8.64,8.8,0,.47),(-3.06,-2.9,5.98,8.8,0,.47),(.1,5.1,6.1,6.6,-.45,.05),(9.34,9.46,6.94,7.06,-.45,3)],path=[(-5.42,8.3),(-3.75,5.02)]),
 vic=dict(body=[(-6.14,6.14,-5.14,5.14),(-5.34,-2.46,5.1,7.04)],flat=[(-2.46,6.2,5.1,7.42),(-6.6,6.6,-10.62,-5.1)],step=[(-.75,.95,7.40,8.32,0,-.75),(-.95,.95,-11.52,-10.6,-.75,0)],
  low=[(-2.46,-.80,7.18,7.32,0,2.8),(1.0,6.14,7.18,7.32,0,2.8),(5.92,6.06,5.1,7.32,0,2.8),(-6.6,-.82,-10.6,-10.36,0,.5),(.82,6.6,-10.6,-10.36,0,.5),(-6.6,-6.36,-10.6,-5.1,0,.5),(6.36,6.6,-10.6,-5.1,0,.5),(-1.2,-.98,-11.6,-10.6,-.75,-.08),(.98,1.2,-11.6,-10.6,-.75,-.08)],path=[(.1,7.0),(.02,6.3)]),
 craft=dict(body=[(-6.64,3.74,-5.14,5.14),(3.7,9.74,-1.14,5.14)],flat=[(-6.64,.9,5.1,7.64),(-3.42,3.76,-8.52,-5.1),(4.2,9.2,5.0,9.62)],step=[(-2.15,-.65,7.62,8.54,0,-.75),(-.8,1.0,-9.44,-8.5,-.75,0),(4.2,9.2,9.6,14.2,0,-.70)],
  low=[(4.06,4.2,5.1,14.2,-.75,.28),(9.2,9.34,5.1,14.2,-.75,.28),(-6.7,-2.19,7.14,7.7,0,2.6),(-.61,.96,7.14,7.7,0,2.6),(-6.6,-6.44,5.1,7.7,0,2.6),(.70,.88,5.1,7.7,0,2.6),(-2.46,-2.16,7.6,8.65,-.75,-.2),(-.64,-.34,7.6,8.65,-.75,-.2),(-3.4,-.8,-8.48,-8.36,0,1.05),(1.0,3.74,-8.48,-8.36,0,1.05),(-3.4,-3.26,-8.5,-5.1,0,1.05),(3.6,3.74,-8.5,-5.1,0,1.05),(-7.2,-6.5,1.9,3.5,-.75,9)],path=[(-1.4,7.2),(-1.42,6.2)]),
 villa=dict(body=[(-6.64,6.64,-5.14,2.34),(-6.64,-2.76,2.3,6.34),(3.96,6.64,2.3,7.34)],flat=[(-2.76,3.96,2.3,6.74),(-6.66,6.66,-8.74,-5.1)],step=[(-.34,1.54,6.7,7.34,0,-.45),(-1.2,1.2,-9.34,-8.7,-.45,0)],
  low=[(-2.76,-.34,6.5,6.74,0,3),(1.54,3.96,6.5,6.74,0,3)]+[(x-.17,x+.17,-8.70,-8.36,0,3) for x in np.linspace(-6.47,6.47,6)],path=[(.6,6.2),(.65,3.6)]))
FLR=[[0,0,0,PIER[0]+.3,PIER[1],PIER[2]-PIER[3],PIER[2]+PIER[3],PIER[4],PIER[4]]];SOL+=[['r',0,0,0,PIER[0],-44.2,PIER[2]+q*(PIER[3]+.05)-.05,PIER[2]+q*(PIER[3]+.05)+.05,-1,1.3] for q in(-1,1)]+[['r',0,0,0,PIER[0],PIER[0]+.3,PIER[2]-1,PIER[2]+1,-1,1.3]];BACK={};PATH={};DRS={};OUTR={}
for h,k in WK.items():
    X,Z,a,_=H[h];T=[X,Z,a*pi/180];SOL+=[['r',*T,*b] for b in k['body']]+[['r',*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['low']]
    FLR+=[[*T,*b,GY[h],GY[h]] for b in k['flat']]+[[*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['step']];BACK[h]=[spot(h,x_,z_) for x_,z_ in dict(beach=[(5.6,-9.9),(5.6,-7.6),(-.1,-6.1)],vic=[(0,-12.1),(0,-9.8),(0,-6)],craft=[(.1,-10),(.1,-7.8),(.65,-6)],villa=[(0,-9.9),(0,-7.8),(.65,-6)])[h]];PATH[h]=[spot(h,*FRONT[h],-GY[h])]+[spot(h,*p) for p in k['path']]
    d=pickle.load(open(S+f'ext_{h}.pkl','rb'));L=[]   # every way in from outside
    for q in d['doors']:
        A_,B_=d['rooms'][q['a']],d['rooms'][q['b']]
        if not B_[-1] or A_[-1]:A_,B_=B_,A_;w=q['wb']
        else:w=q['wa']
        if not B_[-1] or A_[-1] or abs(B_[6])>.1:continue
        nx,nz=((0,-1),(-1,0),(0,1),(1,0))[w];m=(q['p']+q['q'])/2;at_z=(A_[4],A_[2],A_[5],A_[3])[w];x,z=(m,at_z) if w in(0,2) else (at_z,m);r=a*pi/180
        L.append(dict(p=spot(h,x+nx*.14,z+nz*.14),n=A_[1],i=[A_[0],round(x-nx*.95,2),round(z-nz*.95,2),round(float(np.arctan2(nx,nz)),3)],f=int(B_[0] in('porch','patio','court') and A_[0] in('hall','living','foyer'))))
    OUTR[h]=[[round(float(v),2) for v in(r[2],r[3],r[4],r[5],r[6])] for r in d['rooms'] if r[-1]];DRS[h]=sorted(L,key=lambda d:-d['f'])
for h,rs_ in dict(show=[(-11.1,-1.0,-8.1,2.1),(1.0,11.1,-8.1,2.1),(-11.1,11.1,-8.1,.6)]).items():
    x,z,a,_=H[h]
    for r in rs_:SOL.append(['r',x,z,a*pi/180,*r])
DRS['show']=[];PATH['show']=[spot('show',*FRONT['show'],-GY['show'])]
if '--check' in sys.argv:
    import check
    for h in H:
        at(h);R,T=cur[1],cur[2];it=[(k,m or k,(np.concatenate([p[0] for p in L])-T)@R,np.concatenate([p[2]+b for p,b in zip(L,np.cumsum([0]+[len(p[0]) for p in L[:-1]]))])) for (hh,k,m),L in VT.items() if hh==h and not m.startswith('leaf')]+[(q['key'],q['key'],(q['P']-T)@R,q['F']) for q in PLN if q['h']==h]
        print(h,'same-plane',check.coplanar(it,show=12),'slits',check.slits(it,[o[1:] for o in OPN if o[0]==h]))
    sys.exit()
# ---------- light
tr=[];BASE=[]
for q in PLN:tr.append(q['P'][q['F']])
for (h,k,m),L in VT.items():
    if m in('pane','clearp','sign'):
        if m=='pane':tr+=[P[F] for P,N,F,t in L]
        continue
    for P,N,F,t in L:
        V=P[F]
        if m.startswith('leaf'):c=np.repeat((V[0::2,0]+V[0::2,2])/2,2,0)[:,None];V=c+(V-c)*.74
        tr.append(V)
for m,L in FLT.items():tr.append(np.array(L))
tr=np.concatenate(tr).astype('f4');print('triangles for the light',len(tr));SC=rs.EmbreeScene();TriangleMesh(SC,tr)
gd=np.array([[(np.sqrt((i+.5)/NS)*cos(2.399963*i)),(np.sqrt((i+.5)/NS)*sin(2.399963*i)),np.sqrt(1-(i+.5)/NS)] for NS in[12 if FAST else 40] for i in range(NS)])
def split(P,N,F,t,m=.8):   # cut long faces so the light can change along them
    P,N,t=map(list,(P,N,t));F=[tuple(f) for f in F];out=[];mid={}
    while F:
        f=F.pop();e=[np.linalg.norm(P[f[i]]-P[f[(i+1)%3]]) for i in range(3)];i=int(np.argmax(e))
        if e[i]<=m or min(e)<.06:out.append(f);continue
        a,b,c=f[i],f[(i+1)%3],f[(i+2)%3];k=(min(a,b),max(a,b))
        if k not in mid:mid[k]=len(P);P.append((P[a]+P[b])/2);n=N[a]+N[b];N.append(n/max(1e-9,np.linalg.norm(n)));t.append((t[a]+t[b])/2)
        F+=[(a,mid[k],c),(mid[k],b,c)]
    return np.array(P),np.array(N),np.array(out),np.array(t)
def pull(P,F):   # where to measure the light of a corner: a little in from the edge, clear of whatever it touches
    c=P[F].mean(1);q=np.zeros_like(P);n=np.zeros(len(P))
    for i in range(3):np.add.at(q,F[:,i],c);np.add.at(n,F[:,i],1)
    d=q/np.maximum(n,1)[:,None]-P;l=np.linalg.norm(d,axis=1,keepdims=True);return P+d*np.minimum(.45,.11/np.maximum(l,1e-6))
def light(a):   # sun, open sky and light off nearby things, at spots O facing N
    O,N=a;n=len(O);r=np.random.default_rng(3);out=np.zeros((n,3));O=O+N*.012;nl=np.maximum(0,N@SUN);K=4
    for k in range(K):d=SUN+r.normal(size=(n,3))*.012;out[:,0]+=(SC.run(O.astype('f4'),d.astype('f4'),query='DISTANCE')>90)*nl/K
    A=np.where(np.abs(N[:,[1]])<.9,[[0,1.,0]],[[1.,0,0]]);T=np.cross(A,N);T/=np.linalg.norm(T,axis=1,keepdims=True);Bn=np.cross(N,T);ph=r.uniform(0,2*pi,n);c,s=np.cos(ph)[:,None],np.sin(ph)[:,None]
    for g in gd:
        d=T*(g[0]*c-g[1]*s)+Bn*(g[0]*s+g[1]*c)+N*g[2];f=SC.run(O.astype('f4'),d.astype('f4'),query='DISTANCE');free=f>60;up=d[:,1]>0;out[:,1]+=free&up;out[:,2]+=np.where(free&up,0,np.clip(f/3.,.12,1))
    out[:,1:]/=len(gd);return out
def run(O,N):
    ch=[(O[i:i+60000],N[i:i+60000]) for i in range(0,len(O),60000)]
    with Pool(3) as p:return np.concatenate(p.map(light,ch))
def fold(P,F):return P
if __name__=='__main__':
    # pack the light patches
    AW=2048;o=sorted(range(len(PLN)),key=lambda i:-PLN[i]['hh']);x=y=rh=0
    for i in o:
        q=PLN[i];w,h=q['w']+2,q['hh']+2
        if x+w>AW:x=0;y+=rh;rh=0
        q['ax'],q['ay']=x+1,y+1;x+=w;rh=max(rh,h)
    AH=y+rh;at_=np.zeros((AH,AW,3));O=[];N=[];cnt=[]
    for q in PLN:
        X,Y=np.meshgrid(np.linspace(0,1,q['w']),np.linspace(0,1,q['hh']));O.append(q['o']+q['u']*(np.clip(X.ravel(),.004,.996)*q['sw'])[:,None]+q['v']*(np.clip(Y.ravel(),.004,.996)*q['sh'])[:,None]);N.append(np.tile(q['n'],(len(O[-1]),1)));cnt.append(len(O[-1]))
    gs=.30 if FAST else .15;gw,gh=int((GR[2]-GR[0])/gs),int((GR[3]-GR[1])/gs);X,Y=np.meshgrid(GR[0]+(np.arange(gw)+.5)*gs,GR[1]+(np.arange(gh)+.5)*gs);GO=np.c_[X.ravel(),np.full(gw*gh,.15),Y.ravel()];GN=np.tile([0,1.,0],(len(GO),1))
    for k in VT:
        if not k[2].startswith('leaf') and k[2] not in('sign','pane','clearp'):VT[k]=[split(*x) for x in VT[k]]
    keys=list(VT);VV=[];VN=[];VO=[]
    for k in keys:VO+=[p[0] if k[2].startswith('leaf') else pull(p[0],p[2]) for p in VT[k]]
    for k in keys:VV.append(np.concatenate([p[0] for p in VT[k]]));VN.append(np.concatenate([p[1] for p in VT[k]]))
    nz=[len(v) for v in VV];print('patches',sum(cnt),'atlas',AW,AH,'ground',gw,gh,'corners',sum(nz))
    L=run(np.concatenate(O+[GO]+VO),np.concatenate(N+[GN]+VN));i=0
    for q,n in zip(PLN,cnt):
        a=L[i:i+n].reshape(q['hh'],q['w'],3);i+=n;a=cv2.GaussianBlur(np.pad(a,((1,1),(1,1),(0,0)),'edge'),(3,3),.7);at_[q['ay']-1:q['ay']+q['hh']+1,q['ax']-1:q['ax']+q['w']+1]=a
    gl=cv2.GaussianBlur(L[i:i+gw*gh].reshape(gh,gw,3),(3,3),.7);i+=gw*gh;blob=[];off=0;gm=np.zeros((gh,gw),'u1');gm[:]=255;px=lambda c:np.stack([(np.asarray(c)[:,0]-GR[0])/gs,(np.asarray(c)[:,1]-GR[1])/gs],1).round().astype('i4')
    for q in NOG.geoms if hasattr(NOG,'geoms') else [NOG]:cv2.fillPoly(gm,[px(q.exterior.coords)],0);[cv2.fillPoly(gm,[px(k.coords)],255) for k in q.interiors]
    hd=dict(groups=[],houses=[],sol=SOL,lamps=LAMPS+[[*spot(h,x_,z_,y_),w_,0] for h,L_ in dict(beach=[(-4.6,6.6,2.7,.8),(0,-6.4,2.7,.8)],vic=[(1.2,6.2,2.5,.75),(0,-6.0,2.6,.7)],craft=[(-1.4,6.4,2.4,.75),(-.6,-6.0,2.5,.7)],villa=[(.7,4.6,2.8,.8),(0,-7.0,2.6,.8)]).items() for x_,z_,y_,w_ in L_],floor=FLR,ground=[*GR],sun=SUN.tolist())
    def put(a):
        global off;b=a.tobytes();b+=b'\0'*(-len(b)%4);blob.append(b);r=off;off+=len(b);return r
    q8=lambda a:np.clip(np.sqrt(np.clip(a,0,1))*255+.5,0,255).astype('u1')
    hd['gmask']=[gw,gh,put(gm)];hd['atlas']=[AW,AH,put(q8(at_))];hd['glight']=[gw,gh,put(q8(gl))]
    def group(h,key,mat,kind,P,N,F,X,C):   # X: texture spots in metres then light spots; C: light and tint at the corners
        F=np.asarray(F)[:,::-1]   # the engine winds the other way
        lo=P.min(0);sp=np.maximum(P.max(0)-lo,1e-4);n=len(P);e=dict(h=h,k=key,m=mat,t=kind,n=n,i=F.size,lo=lo.round(5).tolist(),sp=sp.round(5).tolist(),P=put(((P-lo)/sp*65535+.5).astype('<u2')),N=put(np.clip(N*127,-127,127).round().astype('i1')),I=put(F.astype('<u4').ravel()))
        if X is not None:e['X']=put(X.astype('<f4'))
        if C is not None:e['C']=put(C)
        hd['groups'].append(e)
    by={}
    for q in PLN:by.setdefault((q['h'],q['key']),[]).append(q)
    for (h,k),Q in by.items():
        P=[];N=[];F=[];X=[];b=0
        for q in Q:
            d=q['P']-q['o'];a,c=d@q['u'],d@q['v'];P.append(q['P']);N.append(np.tile(q['n'],(len(a),1)));F.append(q['F']+b);b+=len(a);X.append(np.c_[a,c,(q['ax']+.5+np.clip(a/q['sw'],0,1)*(q['w']-1))/AW,(q['ay']+.5+np.clip(c/q['sh'],0,1)*(q['hh']-1))/AH])
        group(h,k,'','plane',*map(np.concatenate,(P,N,F,X)),None)
    for m,T_ in FLT.items():P=np.concatenate(T_);group('','',m,'ground',P,np.tile([0,1.,0],(len(P),1)),np.arange(len(P)).reshape(-1,3),None,None)
    for k,P,N in zip(keys,VV,VN):
        l=L[i:i+len(P)];i+=len(P);F=[];b=0;t=np.concatenate([p[3] for p in VT[k]])
        for p in VT[k]:F.append(p[2]+b);b+=len(p[0])
        F=np.concatenate(F);X=None
        if k[2].startswith('leaf'):X=np.tile(np.array([[0,0,0,0],[1,0,0,0],[1,1,0,0],[0,1,0,0]],float),(len(P)//4,1))
        if k[2]=='sign':X=np.array([[0,1,0,0],[1,1,0,0],[1,0,0,0],[0,0,0,0]],float)
        C=np.c_[q8(l),(np.clip(t,0,1)*255).astype('u1')]
        if X is None:   # corners that are the same become one
            K_=np.c_[(P*2000).round(),(N*100).round(),C//6];_,ix,inv=np.unique(K_,axis=0,return_index=True,return_inverse=True);P,N,C=P[ix],N[ix],C[ix];F=inv.ravel()[F]
        group(*k,'leaf' if X is not None and k[2]!='sign' else 'corner',P,N,F,X,C)
    def pk(id,h,x,z,t,turn=0,y=.05):p=spot(h,x,z);return [id,[p[0],round(y+.03 if y>.05 else y,3),p[2]],round(float(H[h][2]*pi/180+turn),4),t]
    hd['park']=[[*pk('car_suv','craft',5.5,11.9,'#33533f',y=.35),round(float(np.arctan2(.7,4.6)),4)],pk('car_classic','vic',-8.75,4.4,'#a3211f'),pk('car_hatch','beach',-10.35,6.2,'#6fa3b5'),pk('car_sedan','villa',-8.85,5.0,'#f3f2ee'),['car_pickup',[2.72,.03,30.5],round(pi,4),'#1f3f73'],['car_minivan',[-2.72,.03,14.5],0,'#8d9196']]
    for h in H:hd['houses'].append(dict(id=h,n=H[h][3],x=H[h][0],z=H[h][1],a=H[h][2]*pi/180,door=DOOR[h],y=GY[h],path=PATH[h],back=BACK.get(h,[]),doors=DRS[h],lab=LAB[h],out=OUTR.get(h,[])))
    j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(blob),9);open('site/h_street.bin','wb').write(z);print('groups',len(hd['groups']),'corners',sum(g['n'] for g in hd['groups']),'faces',sum(g['i'] for g in hd['groups'])//3,'size',len(z))
