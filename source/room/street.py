"""The street: the real outsides of the four houses round a cul-de-sac, a showroom at the end, trees, sidewalks; daylight baked -> site/h_street.bin
run "python3 house.py <house> --ext" for each house first, then: python3 street.py
python3 street.py --lot <house> bakes a showroom house on its own piece of land, for either side of the street -> site/h_lot_<house>_L.bin, _R.bin
what stands on the street is in street_base.py, what comes with a showroom house in street_lot.py"""
import ringw
import numpy as np,json,struct,zlib,pickle,cv2,sys; from math import pi,sin,cos,exp; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; from multiprocessing import Pool
from shapely.geometry import Point,LineString,Polygon,box; from shapely.ops import unary_union; from shapely import constrained_delaunay_triangles as cdt
S='/tmp/claude-0/s/865137171667/scratchpad/'; rnd=np.random.default_rng(5); FAST='--fast' in sys.argv;LOT=sys.argv[sys.argv.index('--lot')+1] if '--lot' in sys.argv else '';TOWN='--town' in sys.argv;SIDE=-1 if '--right' not in sys.argv else 1
# the street is baked in one go with three stretches, then cut into pieces the game lays end to end: the turning circle with its four houses, two different stretches with two lots each, and the crossroad with the showroom
PIT=28.;ZB=26.05   # length of a stretch; where the first begins
SH=54.;ZT=ZB+3*PIT;ZE=168.   # how much farther the crossroad stands than it first did; where the last piece begins; where the straight shore ends
OUT=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else 'site/'
LOTZ=tuple(ZB+PIT*(i+.5) for i in range(3));DRV,PTH=8.57,2.07   # empty lots on either side; where the drive and the front path of a lot meet the road, from its middle
SUN=np.array([.24,.70,.67]);SUN/=np.linalg.norm(SUN)
CZ=-17.;RR=9.6;RW=3.8   # the turning circle and half the road
# where each house stands: x, z, which way it faces, name, how far its floor is above the ground
H=dict(beach=(-23.5,11,90,'Modern beach house'),vic=(22.5,12,-90,'Victorian house'),villa=(-26.5,-21,72,'Mediterranean villa'),craft=(27,-21,-72,'Craftsman bungalow'),show=(0,77.5+SH,180,'Showroom'))
FRONT=dict(beach=(-5.42,8.9),vic=(.1,8.5),villa=(.6,7.8),craft=(-1.4,8.6),show=(0,5.6))   # where the front path begins
G={}   # (house, surface, material) -> pieces
def rot(a):a=a*pi/180;return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
cur=['',np.eye(3),np.zeros(3)]
def at(h):x,z,a,_=H[h];cur[:]=[h,rot(a),np.array([x,GY[h],z],float)]
GY=dict(beach=.45,vic=.75,villa=.45,craft=.75,show=.12)
def loc(p):return cur[1]@np.asarray(p,float)+cur[2]
PLN=[]   # flat faces with their own patch of baked light
def plane(key,P,F,o,u,v,sw,sh,nn,step=.07,mat=None,crv=None,soft=None):
    R,T=cur[1],cur[2];q=dict(h=cur[0],key=key,mat=mat,P=np.asarray(P,float)@R.T+T,F=np.asarray(F),o=R@np.array(o,float)+T,u=R@np.array(u,float),v=R@np.array(v,float),sw=sw,sh=sh,n=R@np.array(nn,float),w=max(3,int(np.ceil(sw/step))+1),hh=max(3,int(np.ceil(sh/step))+1));N=np.cross(q['P'][q['F'][:,1]]-q['P'][q['F'][:,0]],q['P'][q['F'][:,2]]-q['P'][q['F'][:,0]])
    b=(N@q['n'])<0;q['F']=q['F'] if crv else np.where(b[:,None],q['F'][:,::-1],q['F']);PLN.append(q)
    if soft:q['soft']=np.array(soft[:2])@R.T;q['up']=soft[2]   # cloth: the way it faces changes from its upper to its lower edge
    if crv:nq,l=ringw.along(np.asarray(P,float),np.asarray(F),*crv);q.update(crv=(*crv[:2],R,T,float(o[1])),run=crv[2],Nv=nq@R.T,l=l)   # a wall that bends
def soft_(q,f):f=np.clip(f,0,1)[:,None];n=q['soft'][0]*(1-f)+q['soft'][1]*f;return n/np.linalg.norm(n,axis=1,keepdims=True)
def rect(key,o,u,v,sw,sh,nn,holes=(),**k):   # a wall with openings
    o,u,v=map(lambda a:np.array(a,float),(o,u,v));us=sorted({0,sw,*[x for h in holes for x in h[:2]]});vs=sorted({0,sh,*[x for h in holes for x in h[2:]]});P=[];F=[]
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            a,b=(us[i]+us[i+1])/2,(vs[j]+vs[j+1])/2
            if any(h[0]<a<h[1] and h[2]<b<h[3] for h in holes):continue
            n=len(P);P+=[o+u*x+v*y for x,y in((us[i],vs[j]),(us[i+1],vs[j]),(us[i+1],vs[j+1]),(us[i],vs[j+1]))];F+=[[n,n+1,n+2],[n,n+2,n+3]]
    plane(key,P,F,o,u,v,sw,sh,nn,**k)
PV={};VT={}   # everything else: light kept at each corner
PZ=[None]   # set while something belongs together: where it stands along the street
UVS=[];LID={};LEAF={}   # which pieces belong to a window that opens; how each of them moves
def verts(mat,P,N,F,key='',tint=None,local=True,h=None,lid=None):
    P=np.asarray(P,float);N=np.asarray(N,float);F=np.asarray(F)
    if local:P=P@cur[1].T+cur[2];N=N@cur[1].T
    if lid is not None:LID[(cur[0],key,mat),len(VT.get((cur[0],key,mat),[]))]=lid
    VT.setdefault((cur[0] if h is None else h,key,mat),[]).append((P,N,F,np.full(len(P),.5) if tint is None else np.broadcast_to(np.asarray(tint,float),len(P))));PV.setdefault((cur[0] if h is None else h,key,mat),[]).append(float(P[:,2].min()+P[:,2].max())/2 if PZ[0] is None else PZ[0])
def trim(d,i,key,mat=None):   # one part of a house's woodwork: what stands still, then each window leaf by itself
    mt,P,N,F,_=d['trim'][i];P,N,F=map(np.asarray,(P,N,F));lf=(d.get('lf') or [None]*(i+1))[i] or [];mt=mat or mt;b=lf[0][1] if lf else len(P)
    if b:verts(mt,P[:b],N[:b],F[F[:,0]<b],key)
    for j,p,q in lf:f=F[(F[:,0]>=p)&(F[:,0]<q)]-p;verts(mt,P[p:q],N[p:q],f,key,lid=j)
def moves(d):   # the window leaves of this house, turned the way it stands on the street
    R=cur[1];r=lambda v:np.round(np.asarray(v,float)@R.T,4).tolist();LEAF[cur[0]]=[{**{k:v for k,v in q.items()},**({'p':np.round(np.asarray(q['p'])@R.T+cur[2],4).tolist(),'a':r(q['a'])} if 'g' in q else {'d':r(q['d']),'s':r(q['s'])})} for q in d.get('leaf',[])]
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
    P=[];N=[];F=[];pts=np.array(pts,float);up=np.ptp(pts[:,[0,2]],axis=0).max()<1e-6   # a turned thing: where its outline comes back down (the inside of a bowl) the ring must not flip over
    for i,p in enumerate(pts):
        d=pts[min(i+1,len(pts)-1),:3]-pts[max(i-1,0),:3];d/=np.linalg.norm(d);e=-1. if up and d[1]*(pts[1,1]-pts[0,1]+1e-9)<0 else 1.;d=d*e;u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d,u)
        for j in range(n):t=2*pi*j/n;q=u*cos(t)+v*sin(t);P.append(p[:3]+q*p[3]);N.append(q*e)
    for i in range(len(pts)-1):
        for j in range(n):a=i*n+j;b=i*n+(j+1)%n;F+=[[a,b,b+n],[a,b+n,a+n]]
    m=len(P);P+=[p for p in P[-n:]];N+=[[0,1,0]]*n;F+=[[m,m+j,m+j+1] for j in range(1,n-1)];verts(mat,P,N,F,key,**k)
def leaves(mat,c,r,n,size,tint=(.2,.8),up=.35,h=None,flat=0.):   # a ball of leaf cards round c with radii r
    c=np.array(c,float);r=np.array(r,float);d=rnd.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);rad=rnd.uniform(.55,1,n)**.6;C=c+d*r*rad[:,None];P=[];N=[];F=[];T=[]
    for i in range(n):
        ax=d[i]+rnd.normal(size=3)*.75;ax/=np.linalg.norm(ax);u=np.cross(ax,rnd.normal(size=3));u/=np.linalg.norm(u);v=np.cross(ax,u);s=size*rnd.uniform(.75,1.25);b=len(P);P+=[C[i]-u*s-v*s,C[i]+u*s-v*s,C[i]+u*s+v*s,C[i]-u*s+v*s];nn=d[i]/r*r.mean()+np.array([0,up,0]);nn/=np.linalg.norm(nn);N+=[nn]*4;F+=[[b,b+1,b+2],[b,b+2,b+3]];T+=[rnd.uniform(*tint)]*4
    verts(mat,P,N,F,'',T,False,h if h is not None else '')
def tree(x,z,hh=7.,kind='leafA',s=1.):
    PZ[0]=z;y=hh*.36;w=rnd.uniform(-.25,.25,2);cyl('bark',[(x,-.1,z,.2*s),(x+w[0]*.4,y*.5,z+w[1]*.4,.15*s),(x+w[0],y,z+w[1],.13*s),(x+w[0]*1.5,hh*.72,z+w[1]*1.5,.05*s)],9,local=False,h='')
    for k in range(5):a=k*2*pi/5+rnd.uniform(0,.6);l=hh*.24;cyl('bark',[(x+w[0],y*rnd.uniform(.85,1.1),z+w[1],.08*s),(x+w[0]+cos(a)*l*.6,y+l*.6,z+w[1]+sin(a)*l*.6,.05*s),(x+w[0]+cos(a)*l,y+l*1.15,z+w[1]+sin(a)*l,.02*s)],6,local=False,h='')
    R=hh*.30;leaves(kind,(x+w[0],hh*.70,z+w[1]),(R,R*.95,R),250,.40*s)
    for k in range(6):a=k*2*pi/6+rnd.uniform(0,.7);q=rnd.uniform(.55,.75);leaves(kind,(x+w[0]+cos(a)*R*q,hh*rnd.uniform(.52,.74),z+w[1]+sin(a)*R*q),(R*.52,R*.44,R*.52),95,.34*s)
    SOL.append(['c',x,z,.35]);PZ[0]=None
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
    def fielded(u,y,ww,hh):   # a panel raised off the door, its edges sloping, so that light and shade draw it
        e=min(.05,ww*.22);r=lambda k,o:[np.array(pt(u+sx*(ww/2-k),y+sy*(hh/2-k),o),float) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];A,C,D=r(0,-.0745),r(e,-.056),r(e+.007,-.051)
        for Q in [[A[j],A[(j+1)%4],C[(j+1)%4],C[j]] for j in range(4)]+[[C[j],C[(j+1)%4],D[(j+1)%4],D[j]] for j in range(4)]+[D]:
            n=np.cross(Q[1]-Q[0],Q[2]-Q[0]);n/=np.linalg.norm(n);o_=np.array(pt(0,0,1),float)-np.array(pt(0,0,0),float);f=[[0,1,2],[0,2,3]]
            if n@o_<0:n=-n;f=[[0,2,1],[0,3,2]]
            verts(mat,Q,[n]*4,f)
    bx(c,(lo+hi)/2,W+.03,hi-lo+.02,.05,-.10);frame(w,a,b,lo,hi,at_,.17);bx(c,lo+.012,W+.02,.03,.24,-.055,'stonec' if mat!='white' else mat)
    if glass=='full':   # one sheet of glass in a thin frame
        n=2 if W>1.3 else 1;[wpane(w,c-W/2+W*(k+.05 if k else .05)/n,c-W/2+W*(k+.95)/n,lo+.09,hi-.09,at_-q*.066) for k in range(n)];[bx(c+(e*.05 if n>1 else W*.40),lo+1.05,.03,1.1,.04,-.045,'steel') for e in((-1,1) if n>1 else(1,))];return
    if W>1.3:bx(c,(lo+hi)/2,.014,hi-lo-.02,.012,-.073,'black')
    for i in(-1,1):
        for y0,y1 in((.12,.40),(.45,.92)):
            y0=lo+(hi-lo)*y0;y1=lo+(hi-lo)*y1
            if glass and y0>lo+.8:   # panes with thin bars
                u=c+i*W*.23;g=W*.36;wpane(w,u-g/2,u+g/2,y0,y1,at_-q*.066);n=1 if g<.36 else 2;[bx(u+g*(k/n-.5) if n>1 else u,(y0+y1)/2,.018,y1-y0,.02,-.062) for k in range(1,max(n,2)) ];[bx(u,y0+(y1-y0)*k/4,g,.018,.02,-.062) for k in(1,2,3)];continue
            fielded(c+i*W*.22,(y0+y1)/2,W*.32,y1-y0)
    bx(b-.09,lo+1.0,.03,.16,.05,-.05,'brass')
def garage(d,G):   # behind the garage doors: the room itself, for when one stands open
    _t=__import__('thick').T.get(LOT)   # the floor runs on through the wall
    for q in G:frame(*q,.14)
    lo,hi,z=G[0][3:];x0,x1,z0,z1,y,H_=next(q for q in d['rooms'] if q[0]=='garage')[2:8];H_=H_ if H_<3 else hi-y+.2;t=y+H_
    rect('garage.0',(x0,t,z0),(1,0,0),(0,-1,0),x1-x0,H_,(0,0,1));rect('garage.1',(x0,t,z0),(0,0,1),(0,-1,0),z1-z0,H_,(1,0,0));rect('garage.3',(x1,t,z0),(0,0,1),(0,-1,0),z1-z0,H_,(-1,0,0));rect('garage.2',(x0,t,z1),(1,0,0),(0,-1,0),x1-x0,H_,(0,0,-1),[(a-x0,b-x0,t-hi,H_+.1) for _,a,b,*_ in sorted(G,key=lambda q:q[1])])
    rect('garage.5',(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0+max(.08,_t if isinstance(_t,float) else 0),(0,1,0));rect('garage.4',(x0,t,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,-1,0));i_=[q[0] for q in d['rooms']].index('garage')
    for q in d['doors']:   # the doors into the house
        if i_ in(q['a'],q['b']):
            k=q['wa'] if q['a']==i_ else q['wb'];at=(z0,x0,z1,x1)[k]
            if abs(at-z)>.3:leaf(2-k if k%2==0 else 4-k,q['p'],q['q'],y,y+2.12,at+(.11 if k<2 else -.11),'white')
CUT=[] if LOT else [-500.,ZB,ZB+PIT,ZB+2*PIT,ZT,700.]
def flat(mat,g,y,sides=None):
    for t in (cdt(g).geoms if LOT else [t for a,b in zip(CUT[:-1],CUT[1:]) for q in [g.intersection(box(-300,a,300,b))] for p_ in (q.geoms if hasattr(q,'geoms') else [q]) if p_.geom_type=='Polygon' and p_.area>1e-6 for t in cdt(p_).geoms]):
        c=np.array(t.exterior.coords)[:3]
        d,e=c[1]-c[0],c[2]-c[0]
        if d[0]*e[1]-d[1]*e[0]>0:c=c[::-1]   # facing up
        FLT.setdefault(mat,[]).append(np.c_[c[:,0],np.full(3,y),c[:,1]])
    if sides:
        for r in [q for pg in(g.geoms if hasattr(g,'geoms') else [g]) for q in(pg.exterior,*pg.interiors)]:
            c=np.array(r.coords)
            for a,b in [(a+(b-a)*u,a+(b-a)*v) for a,b in zip(c[:-1],c[1:]) for T_ in [sorted({0.,1.,*[(z-a[1])/(b[1]-a[1]) for z in CUT if min(a[1],b[1])<z<max(a[1],b[1])]})] for u,v in zip(T_[:-1],T_[1:])]:
                d=b-a;l=np.linalg.norm(d)
                if l<1e-6:continue
                m=(a+b)/2;n=np.array([d[1],-d[0]])/l;n=n if not g.contains(Point(m+n*.02)) else -n;P=np.array([[a[0],y-sides,a[1]],[b[0],y-sides,b[1]],[b[0],y,b[1]],[a[0],y,a[1]]]);nn=[n[0],0,n[1]];F=[[0,1,2],[0,2,3]]
                if np.cross(P[1]-P[0],P[2]-P[0])@nn<0:F=[[0,2,1],[0,3,2]]
                verts('curbc',P,[nn]*4,F,local=False,h='')
FLT={}
def spot(h,x,z,y=0):
    X,Z,a,_=H[h];p=rot(a)@[x,0,z]+[X,0,Z];return [round(float(p[0]),3),round(y+GY[h],3),round(float(p[2]),3)]
def frond(p,a,l,dr):   # one arching palm leaf with drooping leaflets
    P=[];N=[];F=[];o=np.array([cos(a),0,sin(a)]);sd=np.array([-sin(a),0,cos(a)]);n=15
    for i in range(n):
        t=(i+.7)/n;c=np.array(p)+o*l*(t-.12*t*t)+np.array([0,l*(.38*t-dr*t*t),0]);T_=o*(1-.24*t)+np.array([0,.38-2*dr*t,0]);T_/=np.linalg.norm(T_);w=l*.30*sin(pi*min(1,t*.86+.14))**.7;b_=l/n*.42
        for q in(-1,1):
            e=c+sd*q*w*.86+T_*w*.55-np.array([0,w*.42,0]);k=len(P);up=np.cross(T_,sd);up*=np.sign(up[1]) or 1;up=up+sd*q*.35;P+=[c-T_*b_,c+T_*b_,e];N+=[up]*3;F+=[[k,k+1,k+2],[k,k+2,k+1]]
    return P,N,F
def palm(x,z,hh,lean=(0,0),y=0.):
    PZ[0]=z;t=np.linspace(0,1,10);cyl('palmt',[(x+lean[0]*s*s,y-.1+hh*s,z+lean[1]*s*s,.17-.07*s+.05*(s<.05)+.012*(i%2)) for i,s in enumerate(t)],9,local=False,h='');top=(x+lean[0],y+hh-.1,z+lean[1]);P=[];N=[];F=[]
    for k in range(21):p,n,f=frond(top,k*2.39996,rnd.uniform(2.1,2.7)*(hh/6.5)**.4,.30+.55*(k/21));F+=[[i+len(P) for i in q] for q in f];P+=p;N+=n
    verts('palmf',P,N,F,'',None,False,'');SOL.append(['c',x,z,.28]);PZ[0]=None
def tuft(x,z,y,s=1.):   # beach grass
    P=[];N=[];F=[]
    for i in range(16):a=rnd.uniform(0,2*pi);h_=rnd.uniform(.35,.75)*s;o=np.array([x+cos(a)*.10*s,y-.03,z+sin(a)*.10*s]);sd=np.array([-sin(a),0,cos(a)])*.012;tp=o+np.array([cos(a)*h_*.55,h_,sin(a)*h_*.55]);k=len(P);P+=[o-sd,o+sd,tp];N+=[[cos(a)*.5,.8,sin(a)*.5]]*3;F+=[[k,k+1,k+2],[k,k+2,k+1]]
    verts('duneg',P,N,F,'',None,False,'')
def bed(h,x0,x1,z,step=.75,kinds=('leafB','leafB','leafF')):   # shrubs along the front of a house
    at(h)
    for i,x in enumerate(np.arange(x0,x1,step)):p=loc((x+rnd.uniform(-.1,.1),0,z+rnd.uniform(-.1,.1)));r=rnd.uniform(.36,.5);leaves(kinds[i%len(kinds)],(p[0],r*.8,p[2]),(r,r*.9,r),44,.17,h='')
BACK={};PATH={};DRS={};OUTR={}
def ways():   # the way up to each house and every door into it
    global SOL,FLR
    for h,k in WK.items():
        X,Z,a,_=H[h];T=[X,Z,a*pi/180];SOL+=[['r',*T,*b] for b in k['body']]+[['r',*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['low']]
        FLR+=[[*T,*b,GY[h],GY[h]] for b in k['flat']]+[[*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['step']]+[[X,Z,T[2]+pi/2,-b[3],-b[2],b[0],b[1],b[4]+GY[h],b[5]+GY[h]] for b in k.get('stepx',[])];BACK[h]=[spot(h,*p) for p in BACKS[h]];PATH[h]=[spot(h,*FRONT[h],-GY[h])]+[spot(h,*p) for p in k['path']]
        d=pickle.load(open(S+f'ext_{h}.pkl','rb'));L=[]   # every way in from outside
        for q in d['doors']:
            A_,B_=d['rooms'][q['a']],d['rooms'][q['b']]
            if not B_[-1] or A_[-1]:A_,B_=B_,A_;w=q['wb']
            else:w=q['wa']
            if not B_[-1] or A_[-1] or (min(abs(B_[6]),abs(B_[6]+GY[h]))>.1 and (h,B_[0][:4]) not in(('montr','balc'),('cairo','back'))):continue   # the duplex has a stair outside to its upper door
            nx,nz=((0,-1),(-1,0),(0,1),(1,0))[w];m=(q['p']+q['q'])/2;at_z=(A_[4],A_[2],A_[5],A_[3])[w];x,z=(m,at_z) if w in(0,2) else (at_z,m);r=a*pi/180
            L.append(dict(p=spot(h,x+nx*.14,z+nz*.14,B_[6] if abs(B_[6])>.1 else 0),n=A_[1],i=[A_[0],round(x-nx*.95,2),round(z-nz*.95,2),round(float(np.arctan2(nx,nz)),3)],f=int(B_[0] in('porch','patio','court') and A_[0] in('hall','living','foyer'))))
        OUTR[h]=[[round(float(v),2) for v in(r[2],r[3],r[4],r[5],r[6])] for r in d['rooms'] if r[-1]];DRS[h]=sorted(L,key=lambda d:-d['f'])
if LOT:
    a_,b_=open('street_lot.py').read().split('# ---------- the land\n');exec(compile(a_,'street_lot.py','exec'))
    if 'dock' in Q:exec(compile(open('street_dock.py').read(),'street_dock.py','exec'))
    else:exec(compile('\n'*(a_.count('\n')+1)+b_,'street_lot.py','exec'))
elif TOWN:exec(compile(open('street_town.py').read(),'street_town.py','exec'))
else:exec(compile(open('street_base.py').read(),'street_base.py','exec'))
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
    if m in('sailw','saild','sailr'):continue   # they turn, so they leave no fixed shadow
    if m in('pane','clearp','sign','shops'):
        if m=='pane':tr+=[P[F] for P,N,F,t in L]
        continue
    for P,N,F,t in L:
        V=P[F]
        if m.startswith('leaf'):c=np.repeat((V[0::2,0]+V[0::2,2])/2,2,0)[:,None];V=c+(V-c)*.74
        tr.append(V)
for m,L in FLT.items():tr.append(np.array(L))
SOIL=globals().get('SOIL',{});HILL=globals().get('HILL')
for L in SOIL.values():tr+=[P[F] for P,N,F in L]
if TOWN:tr+=copies()
tr=np.concatenate(tr).astype('f4');print('triangles for the light',len(tr));SC=rs.EmbreeScene();TriangleMesh(SC,tr)
gd=np.array([[(np.sqrt((i+.5)/NS)*cos(2.399963*i)),(np.sqrt((i+.5)/NS)*sin(2.399963*i)),np.sqrt(1-(i+.5)/NS)] for NS in[12 if FAST else 40] for i in range(NS)])
SPM=2.0 if {'chato','bohem'}&set(sys.argv) else .8
def split(P,N,F,t,m=.8):   # cut long faces so the light can change along them
    P,N,t=map(list,(P,N,t));F=[tuple(f) for f in F];out=[];mid={}
    while F:
        f=F.pop();e=[np.linalg.norm(P[f[i]]-P[f[(i+1)%3]]) for i in range(3)];i=int(np.argmax(e))
        if e[i]<=m or min(e)<.06:out.append(f);continue
        a,b,c=f[i],f[(i+1)%3],f[(i+2)%3];k=(min(a,b),max(a,b))
        if k not in mid:mid[k]=len(P);P.append((P[a]+P[b])/2);n=N[a]+N[b];N.append(n/max(1e-9,np.linalg.norm(n)));t.append((t[a]+t[b])/2)
        F+=[(a,mid[k],c),(mid[k],b,c)]
    return np.array(P),np.array(N),np.array(out),np.array(t)
def pull(P,F,N):   # where to measure the light of a corner: a little in from the edge, clear of whatever it touches
    c=P[F].mean(1);q=np.zeros_like(P);n=np.zeros(len(P))
    for i in range(3):np.add.at(q,F[:,i],c);np.add.at(n,F[:,i],1)
    d=q/np.maximum(n,1)[:,None]-P;d-=N*np.minimum(0,(d*N).sum(1))[:,None];l=np.linalg.norm(d,axis=1,keepdims=True);return P+d*np.minimum(.45,.11/np.maximum(l,1e-6))
def light(a):   # sun, open sky and light off nearby things, at spots O facing N
    O,N=a;n=len(O);r=np.random.default_rng(3);out=np.zeros((n,3));O=O+N*.012;nl=np.maximum(0,N@SUN);K=4
    f=SC.run(O.astype('f4'),N.astype('f4'),query='DISTANCE');m=(f<.045)&(np.abs(N[:,1])<.5);O[m]+=N[m]*(f[m]+.012)[:,None]   # a corner covered by a raised board, as on a paneled door, takes the light in front of the board
    for k in range(K):d=SUN+r.normal(size=(n,3))*.012;out[:,0]+=(SC.run(O.astype('f4'),d.astype('f4'),query='DISTANCE')>90)*nl/K
    A=np.where(np.abs(N[:,[1]])<.9,[[0,1.,0]],[[1.,0,0]]);T=np.cross(A,N);T/=np.linalg.norm(T,axis=1,keepdims=True);Bn=np.cross(N,T);ph=r.uniform(0,2*pi,n);c,s=np.cos(ph)[:,None],np.sin(ph)[:,None]
    for g in gd:
        d=T*(g[0]*c-g[1]*s)+Bn*(g[0]*s+g[1]*c)+N*g[2];f=SC.run(O.astype('f4'),d.astype('f4'),query='DISTANCE');free=f>60;up=d[:,1]>0;out[:,1]+=free&up;out[:,2]+=np.where(free&up,0,np.clip(f/3.,.12,1))
    out[:,1:]/=len(gd);return out
def run(O,N):
    ch=[(O[i:i+60000],N[i:i+60000]) for i in range(0,len(O),60000)]
    with Pool(3) as p:return np.concatenate(p.map(light,ch))
def fold(P,F):return P
def undark(keys,PL):   # a face whose corners all end inside something else is not dark itself: it gets the light of its middle
    J=[];O=[];N=[]
    for k in keys:
        if k[2].startswith('leaf') or k[2] in('sign','shops','pane','clearp','river','granr') or k[0][:2]=='p_':continue
        for a,(p,l) in enumerate(zip(VT[k],PL[k])):
            P,Nn,F=p[0],p[1],np.asarray(p[2]);A=P[F];ar=np.linalg.norm(np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]),axis=1)/2;m=np.flatnonzero((ar>.05)&(l[F][...,1].max(1)<.05))
            for f in m:J.append((k,a,F[f]));O.append(A[f].mean(0));N.append(Nn[F[f]].mean(0))
    if not O:return
    N=np.array(N,float);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;q=run(np.array(O,float),N);n=0
    for (k,a,f),v in zip(J,q):
        if v[1]>.12:PL[k][a][f]=np.maximum(PL[k][a][f],v);n+=1
    print('faces brought back to light',n,'of',len(J))
if TOWN and __name__=='__main__':exec(compile(open('street_save.py').read(),'street_save.py','exec'))
elif __name__=='__main__':
    AW=2048;gs=.28 if FAST else .14;gw,gh=round((GR[2]-GR[0])/gs),round((GR[3]-GR[1])/gs);O=[];N=[];cnt=[]
    for q in PLN:   # the light patches
        q['w']=max(3,q['w']);X,Y=np.meshgrid(np.linspace(0,1,q['w']),np.linspace(0,1,q['hh']))
        if q.get('crv'):sd,sg,R_,T_,oy=q['crv'];p_,n_=sd.at(np.clip(X.ravel(),.004,.996)*q['sw']);O.append(np.stack([p_[:,0],oy-np.clip(Y.ravel(),.004,.996)*q['sh'],p_[:,1]],1)@R_.T+T_);N.append(np.stack([n_[:,0],0*n_[:,0],n_[:,1]],1)*sg@R_.T);cnt.append(len(O[-1]));continue
        O.append(q['o']+q['u']*(np.clip(X.ravel(),.004,.996)*q['sw'])[:,None]+q['v']*(np.clip(Y.ravel(),.004,.996)*q['sh'])[:,None]);N.append(soft_(q,Y.ravel()) if 'soft' in q else np.tile(q['n'],(len(O[-1]),1)));cnt.append(len(O[-1]))
    X,Y=np.meshgrid(GR[0]+(np.arange(gw)+.5)*gs,GR[1]+(np.arange(gh)+.5)*gs);GO=np.c_[X.ravel(),np.full(gw*gh,.15),Y.ravel()];GN=np.tile([0,1.,0],(len(GO),1))
    if HILL:Y_=HILL(X,Y);GO[:,1]=Y_.ravel()+.12;GN=np.stack([-np.gradient(Y_,gs,axis=1),np.ones_like(Y_),-np.gradient(Y_,gs,axis=0)],-1).reshape(-1,3);GN/=np.linalg.norm(GN,axis=1,keepdims=True)
    for k in VT:
        if not k[2].startswith('leaf') and k[2] not in('sign','shops','pane','clearp'):VT[k]=[split(*x,m=SPM) for x in VT[k]]
    keys=list(VT);VO=[p[0] if k[2].startswith('leaf') or k[2]=='granr' else pull(p[0],p[2],p[1]) for k in keys for p in VT[k]];VN=[p[1] for k in keys for p in VT[k]];print('patches',sum(cnt),'ground',gw,gh,'corners',sum(map(len,VO)))
    L=run(np.concatenate(O+[GO]+VO),np.concatenate(N+[GN]+VN));i=0
    for q,n in zip(PLN,cnt):q['L']=cv2.GaussianBlur(np.pad(L[i:i+n].reshape(q['hh'],q['w'],3),((1,1),(1,1),(0,0)),'edge'),(3,3),.7);i+=n
    GL_=cv2.GaussianBlur(L[i:i+gw*gh].reshape(gh,gw,3),(3,3),.7);i+=gw*gh;PL={}
    for k in keys:
        PL[k]=[]
        for p in VT[k]:PL[k].append(L[i:i+len(p[0])]);i+=len(p[0])
    undark(keys,PL)
    gm=np.full((gh,gw),255,'u1');px=lambda c:np.stack([(np.asarray(c)[:,0]-GR[0])/gs,(np.asarray(c)[:,1]-GR[1])/gs],1).round().astype('i4')
    for q in NOG.geoms if hasattr(NOG,'geoms') else [NOG]:cv2.fillPoly(gm,[px(q.exterior.coords)],0);[cv2.fillPoly(gm,[px(k.coords)],255) for k in q.interiors]
    LAMPS+=[[*spot(h,x_,z_,y_),w_,0] for h,L_ in (LAMPH if LOT else dict(beach=[(-4.6,6.6,2.7,.8),(0,-6.4,2.7,.8)],vic=[(1.2,6.2,2.5,.75),(0,-6.0,2.6,.7)],craft=[(-1.4,6.4,2.4,.75),(-.6,-6.0,2.5,.7)],villa=[(.7,4.6,2.8,.8),(0,-7.0,2.6,.8)])).items() for x_,z_,y_,w_ in L_]
    q8=lambda a:np.clip(np.sqrt(np.clip(a,0,1))*255+.5,0,255).astype('u1')
    def pk(id,h,x,z,t,turn=0,y=.05):p=spot(h,x,z);return [id,[p[0],round(y+.03 if y>.05 else y,3),p[2]],round(float(H[h][2]*pi/180+turn),4),t]
    PARK=[pk(*q[:5],turn=q[6],y=q[5]) for q in PARKED] if LOT else [[*pk('car_suv','craft',5.5,11.9,'#33533f',y=.35),round(float(np.arctan2(.7,4.6)),4)],pk('car_classic','vic',-8.75,4.4,'#a3211f'),pk('car_hatch','beach',-10.35,6.2,'#6fa3b5'),pk('car_sedan','villa',-8.85,5.0,'#f3f2ee'),['car_minivan',[-2.72,.03,14.5],0,'#8d9196']]
    HD=[dict(id=h,n=H[h][3],x=H[h][0],z=H[h][1],a=H[h][2]*pi/180,door=DOOR[h],y=GY[h],path=PATH[h],back=BACK.get(h,[]),doors=DRS[h],lab=LAB[h],out=OUTR.get(h,[]),**(dict(lot=LOTI) if LOT else {})) for h in H]
    def save(f,za,zb,z0):   # everything between za and zb, counted from z0
        inn=lambda z:za<=z<zb;j0=max(0,round((za-GR[1])/gs)) if za>-400 else 0;j1=min(gh,round((zb-GR[1])/gs)) if zb<600 else gh;blob=[];off=0;at3=lambda q:[q[0],q[1],round(q[2]-z0,3)]
        def put(a):
            nonlocal off;b=a.tobytes();b+=b'\0'*(-len(b)%4);blob.append(b);r=off;off+=len(b);return r
        def mv(h):h=dict(h);h['z']-=z0;h['door']=[h['door'][0],h['door'][1]-z0];h['lab']=at3(h['lab']);h['path']=[at3(q) for q in h['path']];h['back']=[at3(q) for q in h['back']];h['doors']=[dict(q,p=at3(q['p'])) for q in h['doors']];h['leaf']=[dict(q,p=at3(q['p'])) if 'p' in q else q for q in LEAF.get(h['id'],[])];return h
        hd=dict(groups=[],houses=[mv(h) for h in HD if inn(h['z'])],sol=[[s[0],s[1],s[2]-z0,*s[3:]] for s in SOL if inn(s[2])],lamps=[[q[0],q[1],q[2]-z0,*q[3:]] for q in LAMPS if inn(q[2])],floor=[[q[0],q[1]-z0,*q[2:]] for q in FLR if inn(q[1])],ground=[GR[0],GR[1]+j0*gs-z0,GR[2],GR[1]+j1*gs-z0],sun=SUN.tolist(),gs=gs)
        Q0=[q for q in PLN if inn(H[q['h']][1])];x=y=rh=0
        for q in sorted(Q0,key=lambda q:-q['hh']):
            w,h=q['w']+2,q['hh']+2
            if x+w>AW:x=0;y+=rh;rh=0
            q['ax'],q['ay']=x+1,y+1;x+=w;rh=max(rh,h)
        AH=y+rh;at_=np.zeros((max(AH,1),AW if AH else 1,3))
        for q in Q0:at_[q['ay']-1:q['ay']+q['hh']+1,q['ax']-1:q['ax']+q['w']+1]=q['L']
        hd['gmask']=[gw,j1-j0,put(gm[j0:j1])];hd['atlas']=[at_.shape[1],at_.shape[0],put(q8(at_))];hd['glight']=[gw,j1-j0,put(q8(GL_[j0:j1]))]
        def group(h,key,mat,kind,P,N,F,X,C,lf=None):   # X: texture spots in metres then light spots; C: light and tint at the corners
            P=np.asarray(P,float)-[0,0,z0];F=np.asarray(F)[:,::-1]   # the engine winds the other way
            lo=P.min(0);sp=np.maximum(P.max(0)-lo,1e-4);n=len(P);e=dict(h=h,k=key,m=mat,t=kind,n=n,i=F.size,lo=lo.round(5).tolist(),sp=sp.round(5).tolist(),P=put(((P-lo)/sp*65535+.5).astype('<u2')),N=put(np.clip(N*127,-127,127).round().astype('i1')),I=put(F.astype('<u4').ravel()))
            if X is not None:e['X']=put(X.astype('<f4'))
            if C is not None:e['C']=put(C)
            if lf:e['lf']=lf
            hd['groups'].append(e)
        by={}
        for q in Q0:by.setdefault((q['h'],q['key']),[]).append(q)
        for (h,k),Q in by.items():
            P=[];N=[];F=[];X=[];b=0
            for q in Q:
                d=q['P']-q['o'];a,c=(q['l'] if q.get('crv') else d@q['u']),d@q['v'];P.append(q['P']);N.append(q['Nv'] if q.get('crv') else soft_(q,c/q['sh']) if 'soft' in q else np.tile(q['n'],(len(a),1)));F.append(q['F']+b);b+=len(a);X.append(np.c_[q['run'][0]+q['run'][1]*a if q.get('crv') else a,c+q.get('up',0.),(q['ax']+.5+np.clip(a/q['sw'],0,1)*(q['w']-1))/AW,(q['ay']+.5+np.clip(c/q['sh'],0,1)*(q['hh']-1))/AH])
            group(h,k,'','plane',*map(np.concatenate,(P,N,F,X)),None)
        for m,T_ in FLT.items():
            T_=[t for t in T_ if inn((t[:,2].min()+t[:,2].max())/2)]
            if T_:P=np.concatenate(T_);group('','',m,'ground',P,np.tile([0,1.,0],(len(P),1)),np.arange(len(P)).reshape(-1,3),None,None)
        for m,L_ in SOIL.items():
            for P,N,F in L_:group('','',m,'ground',P,N,F,None,None)
        for k in keys:
            I=[i for i,z in enumerate(PV[k]) if inn(z)]
            if not I:continue
            A=[VT[k][i] for i in I];P,N,t=(np.concatenate([p[j] for p in A]) for j in(0,1,3));l=np.concatenate([PL[k][i] for i in I]);F=[];b=0;X=None
            for p in A:F.append(p[2]+b);b+=len(p[0])
            F=np.concatenate(F)
            if k[2].startswith('leaf'):X=np.tile(np.array([[0,0,0,0],[1,0,0,0],[1,1,0,0],[0,1,0,0]],float),(len(P)//4,1))
            if k[2]=='shops':X=np.concatenate([UVS[i] for i in I])
            if k[2]=='sign':X=np.array([[0,1,0,0],[1,1,0,0],[1,0,0,0],[0,0,0,0]],float)
            C=np.c_[q8(l),(np.clip(t,0,1)*255).astype('u1')];J=np.concatenate([np.full(len(VT[k][i][0]),LID.get((k,i),-1)) for i in I]);lf=None
            if X is None:   # corners that are the same become one
                K_=np.c_[(P*2000).round(),(N*100).round(),C//6,J];_,ix,inv=np.unique(K_,axis=0,return_index=True,return_inverse=True);P,N,C,J=P[ix],N[ix],C[ix],J[ix];F=inv.ravel()[F]
                if J.max()>=0:od=np.argsort(J,kind='stable');to=np.empty(len(od),int);to[od]=np.arange(len(od));P,N,C,J=P[od],N[od],C[od],J[od];F=to[F];F=F[np.argsort(J[F[:,0]],kind='stable')];lf=[[int(j),int(np.searchsorted(J,j)),int(np.searchsorted(J,j,'right'))] for j in np.unique(J) if j>=0]
            group(*(k if LOT or k[0][:3]!='lot' or k[0][3]=='D' else (k[0][:4],*k[1:])),'leaf' if X is not None and k[2] not in('sign','shops') else 'corner',P,N,F,X,C,lf)
        hd['park']=[[q[0],at3(q[1]),*q[2:]] for q in PARK if inn(q[1][2])]
        if not LOT:hd['models']=[[q[0],at3(q[1]),*q[2:]] for q in MODELS if inn(q[1][2])];hd.update(bay=[ZB,PIT],end=ZE-ZT,gate=GATES,deep=D) if za<-400 else 0
        if HILL:hd['hill']=[round(float(min(SIDE*HU[0],SIDE*HU[::2][-1])),3),round(float(min(SIDE*HV[0],SIDE*HV[::2][-1])),3),.5,len(HU[::2]),len(HV[::2]),[int(round(v*100)) for v in hh[::2,::2][::SIDE,::SIDE].ravel()]]
        if LOT and globals().get('MOUND'):hd['mound']=MOUND()
        if LOT and globals().get('PITS'):hd['pit']=PITS
        if LOT:import setcar;setcar.run(hd)
        j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(blob),9);open(f,'wb').write(z);print(f,'groups',len(hd['groups']),'corners',sum(g['n'] for g in hd['groups']),'faces',sum(g['i'] for g in hd['groups'])//3,'size',len(z));import far;far.run(f);far.lo(f) if LOT else 0
        if LOT:
            import rimfix,halo;b_=zlib.compress(halo.run(rimfix.run(zlib.decompress(open(f,'rb').read()))[0])[0],9)   # read whole before the file is opened anew
            with open(f,'wb') as o_:o_.write(b_)
    if LOT:save(f"{OUT}h_lot_{LOT}_{'D' if 'dock' in Q else 'LR'[SIDE>0]+TP}.bin",-500,700,0)
    else:save(OUT+'h_street.bin',-500,ZB,0);save(OUT+'h_bay_a.bin',ZB,ZB+PIT,ZB+PIT/2);save(OUT+'h_bay_b.bin',ZB+PIT,ZB+2*PIT,ZB+PIT*1.5);save(OUT+'h_tail.bin',ZT,700,ZT)
