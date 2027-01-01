"""The shape of the land: a height for every meter, the level places for lots, roads that climb gently, the river in its bed, bridges, paths. Uses townmap.py"""
from townmap import *
from scipy.interpolate import CubicSpline; from scipy.spatial import cKDTree; from scipy import sparse; from scipy.sparse.linalg import spsolve; from scipy.ndimage import gaussian_filter,distance_transform_edt; import shapely
X0,X1,Z_0,Z_1=-52.,512.,-330.,414.   # the world: west to east, north to south
gx_=np.arange(X0,X1+.5,1.);gz_=np.arange(Z_0,Z_1+.5,1.);XX,ZZ=np.meshgrid(gx_,gz_);PT=np.c_[XX.ravel(),ZZ.ravel()]
SEA=-.35
def wbed(P,far=1.4):   # the bed of the river and the little harbor, and the foot of their banks: height, and where it counts
    P=np.asarray(P,float);g=shapely.points(P);shapely.prepare(RIVER);d=shapely.distance(shapely.boundary(RIVER),g);ins=shapely.contains(RIVER,g);dr,j=cKDTree(RL[:,:2]).query(P);lv=RL[j,2];m=ins|(d<far)
    return np.where(ins,lv-.15-.75*(1-(1-np.minimum(d/3.9,1))**2),lv+.30*np.clip(d/1.2,0,1)-.10*(d<.4)),m
ss=lambda t:t*t*(3-2*t)
# every piece of road: its middle line, every half meter, with height and how far along
SECS=[]
def sec(id,L,y,kind,**k):
    L=np.asarray(L,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];n=max(3,int(t[-1]/.5)+1);u=np.linspace(0,t[-1],n);P=np.c_[np.interp(u,t,L[:,0]),np.interp(u,t,L[:,1])];SECS.append(dict(id=id,P=P,u=u,len=float(t[-1]),y=y[0]+(y[1]-y[0])*ss(u/t[-1]),k=kind,**k))
for b in bays:
  if b['st']!='K':sec(b['id'],[b['s'],b['e']] if b['h']>=0 else [b['e'],b['s']],(b['y'],b['y']),'bay',st=b['st'])
for i,g in enumerate(gaps):
    n=[b for b in bays if b['st']==g['st'] and b['h']==g['h']];sec(g['st']+'g'+str(sum(1 for q in gaps[:i] if q['st']==g['st'])),g['L'],g['y'],'gap',st=g['st'],br=g['k'])
for nm,L in LINKS.items():
    for l in L:sec(l['id'],l['L'],l['y'],'link',st=nm)
for id,L in HARB.items():
    if len(L)>2:t=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(L),axis=0).T))];u=np.linspace(0,t[-1],80);L=np.c_[[CubicSpline(t,np.array(L)[:,q],bc_type=((1,(1.,0.)[q]),(2,0.)))(u) for q in(0,1)]].T
    lv=YS['A'][0];sec(id,L,dict(H1=(lv,PIERY),H2=(lv,ESTY[0]),H3=(ESTY[0],17.))[id],'link',st='H')
    q=SECS[-1]
    if id=='H1':q['y']=lv+(PIERY-lv)*ss(np.clip((q['u']-26)/19.,0,1))   # down to the pier, which is level from end to end
    if id=='H3':t=q['u']/q['len'];q['y']=ESTY[0]+(17.-ESTY[0])*(.28*t+.72*ss(t)*t**.35)
for id,L in KROAD.items():   # up to the castles
    if len(L)>2:t=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(L),axis=0).T))];u=np.linspace(0,t[-1],60);L=np.c_[[CubicSpline(t,np.array(L)[:,q],bc_type=((1,(1.,0.)[q]),(1,(1.,0.)[q])))(u) for q in(0,1)]].T
    y0,y1=(YS['D'][1],KY['n']) if id=='KW' else (KY['n'],KY[id]);sec(id,L,(y0,y1),'link' if id=='KW' else 'bay',st='K');q=SECS[-1];t=q['u']/q['len'];q['y']=y0+(y1-y0)*(.62*t+.38*ss(t) if id=='KW' else ss(np.clip(q['u']/13.,0,1)))
# bridges: wherever a road meets the river
DECK=[]
for s in SECS:
    if s['st']=='H':continue
    d=np.array([RIVER.distance(Point(p)) for p in s['P']])<2.0
    if d.any():
        a,b=np.flatnonzero(d)[[0,-1]];m=(a+b)/2;hw=(b-a)/4;i0,i1=max(1,int(a-2)),min(len(d)-2,int(b+2));w=float(np.interp(0,[0,1],[0,1]))
        lv=float(RL[np.argmin(np.hypot(*(RL[:,:2]-s['P'][int(m)]).T)),2]);need=lv+(2.32 if lv<0 else 1.75)-s['y'][int(m)];hump=max(.35,min(need,1.6 if lv<0 else 1.0));L_=len(d)-1
        t=np.clip((np.arange(len(d))-m)/max(m-2,L_-m-2) if s['k']=='gap' else (np.arange(len(d))-m)/((i1-i0)/2+14),-1,1);s['y']=s['y']+hump*np.cos(t*pi/2)**2;s['br']=(i0,i1);DECK.append((s,i0,i1,lv));print('bridge',s['id'],'from',i0/2,'to',i1/2,'of',s['len'].__round__(1),'water',round(lv,2),'road',round(float(s['y'][int(m)]),2),'steepest',round(float(np.abs(np.diff(s['y'])/.5).max()),2))
RP=np.concatenate([s['P'] for s in SECS]);RY=np.concatenate([s['y'] for s in SECS]);RT=np.concatenate([s['u']/s['len'] for s in SECS]);RS=np.concatenate([[i]*len(s['P']) for i,s in enumerate(SECS)]);TR=cKDTree(RP)
def road_h(x,z,k=6):   # height of the road at a spot on it: a blend of the nearest points, so corners stay smooth
    q=np.c_[np.ravel(x),np.ravel(z)];d,i=TR.query(q,k=k);w=1/(d+.05)**3;return ((RY[i]*w).sum(1)/w.sum(1)).reshape(np.shape(x))
gz=lambda x:-.045*np.maximum(0.,SHX-x)
TRAILS={}
def solve(extra=None):
    fix=np.full(XX.shape,np.nan)
    d,i=TR.query(PT);d=d.reshape(XX.shape);on=d<7.6;fix[on]=road_h(XX[on],ZZ[on])
    for l in lots:
        m=shapely.contains_xy(lrect(l).buffer(1.45,join_style=2),PT[:,0],PT[:,1]).reshape(XX.shape);m=m&~on if l['t']=='W' else m;fix[m]=l['y']
    for k,(a,b) in TURNS.items():m=np.hypot(XX-a,ZZ-b)<TURNR+4.6;fix[m]=KY[k]
    m=shapely.contains_xy(PLAZA.buffer(1.),PT[:,0],PT[:,1]).reshape(XX.shape);fix[m]=YS['A'][0]
    if extra is not None:m=~np.isnan(extra)&np.isnan(fix);fix[m]=extra[m]
    bed,m=wbed(PT);bed=bed.reshape(XX.shape);m=m.reshape(XX.shape);fix[m]=np.minimum(bed,np.where(np.isnan(fix),99,99))[m]
    fix[(XX<=SHX)&~m]=gz(XX)[(XX<=SHX)&~m];w=(XX<=SHX)&m;fix[w]=np.minimum(fix,gz(XX))[w]   # at the mouth the banks fall away with the beach
    e=np.zeros(XX.shape,bool);e[:3]=e[-3:]=True;e[:,-3:]=True;edge=np.where(ZZ<0,np.interp(XX,[-52,-34,-10,60,170,300,412,512],[-.6,.6,7,11,17,24,27,23]),np.interp(XX,[-52,-34,-10,60,150,300,412,512],[-.6,.6,6,9,12,18,25,21]));mid_=np.interp(ZZ,[-330,-120,60,414],[22,24,24,19]);edge=np.where(XX>X1-2.5,mid_,edge);yr=float(SECS[[q['id'] for q in SECS].index('H3')]['y'][-1]);zr=HARB['H3'][-1][1];w_=ss(np.clip((np.abs(ZZ-zr)-7)/95.,0,1));edge=np.where(XX>X1-2.5,yr+(edge-yr)*w_,edge);m2=e&np.isnan(fix);fix[m2]=edge[m2]
    free=np.isnan(fix);n=free.sum();idx=np.full(XX.shape,-1);idx[free]=np.arange(n);R=[];C=[];V=[];rhs=np.zeros(n);jj,ii=np.nonzero(free)
    for dj,di in((1,0),(-1,0),(0,1),(0,-1)):
        a,b=jj+dj,ii+di;ok=(a>=0)&(a<XX.shape[0])&(b>=0)&(b<XX.shape[1]);a_,b_=np.clip(a,0,XX.shape[0]-1),np.clip(b,0,XX.shape[1]-1);k=idx[a_,b_];f=ok&(k>=0);R.append(np.flatnonzero(f));C.append(k[f]);V.append(-np.ones(f.sum()));g=ok&(k<0);rhs[g]+=fix[a_,b_][g]
    A=sparse.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),(n,n))+4*sparse.eye(n)
    from scipy.sparse.linalg import cg
    h0=np.where(free,0,fix);x0=griddata0(fix)[free];x,info=cg(A,rhs,x0=x0,rtol=2e-6,maxiter=4000,M=sparse.diags(np.full(n,.25)));H=fix.copy();H[free]=x
    return H,free,fix
def griddata0(fix):
    i=distance_transform_edt(np.isnan(fix),return_distances=False,return_indices=True);return gaussian_filter(fix[tuple(i)],6)
_x,_z,_=SHOW;BUS=(-7.5,ZH+8.35);PLAZA=unary_union([box(_x-24,_z-10.5,_x+24,_z+86),box(_x+6,_z-31.6,_x+52,_z-6),box(BUS[0]-6,ZH+6,_x+6,_z-6)]);PARKLOT=box(_x+10,_z-31.,_x+48,_z-9.8)   # what is level round the showroom; its small parking lot
import hashlib,pickle,os
KEY=hashlib.sha1((open(__file__).read()+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'townmap.py')).read()).encode()).hexdigest();CF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'land.pkl');OLD=pickle.load(open(CF,'rb')) if os.path.exists(CF) else {}
H1=OLD['H1'] if OLD.get('key')==KEY else solve()[0]
def terr(H):
    from scipy.interpolate import RegularGridInterpolator;f=RegularGridInterpolator((gz_,gx_),H,bounds_error=False,fill_value=None);return lambda x,z:f(np.stack([np.asarray(z,float),np.asarray(x,float)],-1))
def smooth(L,step=1.):
    L=np.asarray(L,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];u=np.linspace(0,t[-1],int(t[-1]/step)+1);return np.c_[CubicSpline(t,L[:,0])(u),CubicSpline(t,L[:,1])(u)]
# paths for walking and for the cart: along the beach, along the river, up into the hills and back
rside=lambda off,z0,z1:[(p[0]+off,p[1]) for p in RL if z0<p[1]<z1 and p[0]>30 and p[0]<140][::9]
BX=-41.6;ZP=ZH   # the path on the sand; where the public pier goes out
TRAILS['beach']=smooth([(-19,ZH-6.4),(-23,ZH-10.5),(-31,ZH-13),(BX,ZH-24),(BX-.4,200),(BX+.5,175),(BX,150),(BX+.3,A_[1]+24),(BX+6,A_[1]+15.5),(-20,A_[1]+14.6),(-4,A_[1]+13.4),(A_[0]-5,A_[1]+12.6)])
TRAILS['beach2']=smooth([(A_[0]-6,A_[1]-13.),(-5,A_[1]-12.1),(-14,A_[1]-10.7),(-24,A_[1]-9.5),(-33,A_[1]-10.3),(BX+2.2,A_[1]-14.4),(BX,A_[1]-23),(BX+.4,50),(BX,0),(BX-.8,-50),(BX+.3,-110),(BX,-180),(BX+1,-250),(BX+14,-270),(-8,-268),(ends['A',2][0],ends['A',2][1]-6)])
E2=lambda z:float(stx('D',z))
TRAILS['hill']=smooth([(ends['D',0][0]+6,ends['D',0][1]+1),(E2(128)+44,150),(E2(100)+58,100),(E2(60)+62,55),(E2(0)+54,0),(E2(-60)+52,-60),(E2(-110)+50,-105),(E2(-140)+50,-138)])
TRAILS['wood']=smooth([(ends['B',2][0],ends['B',2][1]-6),(ends['B',2][0]+6,-272),(160,-290),(220,-282),(270,-292),(ends['D',2][0]+8,-272),(ends['D',2][0],ends['D',2][1]-6)])
_r=np.array([p[:2] for p in RL if 40<p[0]<100 and Z0-HALF_+16<p[1]<A_[1]-14]);
def level(T,H):   # an even slope along a path: heights of the land, smoothed along the way
    f=terr(H);y=f(T[:,0],T[:,1]);from scipy.ndimage import gaussian_filter1d;y=gaussian_filter1d(y,7,mode='nearest')
    for _ in range(400):   # nowhere steeper than one in eight
        d=np.diff(y);e=np.clip(d,-.125,.125)-d;y[1:]+=e*.25;y[:-1]-=e*.25
    return y
import os,pickle
def final():
    ex=np.full(XX.shape,np.nan);LV={}
    for k,T in TRAILS.items():
        y=level(T,H1) if k!='pier' else np.linspace(float(road_h(T[0,0],T[0,1])),.30,len(T));LV[k]=np.c_[T,y];d,i=cKDTree(T).query(PT);d=d.reshape(XX.shape);i=i.reshape(XX.shape);m=d<2.0;ex[m]=y[i[m]]
    H,free,fix=solve(ex);r=np.random.default_rng(8);n=gaussian_filter(r.normal(size=H.shape),9);n/=n.std();n2=gaussian_filter(r.normal(size=H.shape),3.2);n2/=n2.std();aw=distance_transform_edt(free);H=H+np.clip(aw/14,0,1)**1.5*(n*.9)+np.clip(aw/5,0,1)*n2*.12
    s=gaussian_filter(np.where(free,H,H),1.2);H=np.where(free,s,H)
    return dict(H=H,free=free,LV=LV)
LAND_=OLD if OLD.get('key')==KEY else dict(final(),H1=H1,key=KEY)
if OLD.get('key')!=KEY:pickle.dump(LAND_,open(CF,'wb'))
H=LAND_['H'];TL=LAND_['LV'];TH=terr(H)
def RH(x,z):return road_h(x,z)
