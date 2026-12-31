"""The town: roads over the hills, the river with its bridges, sidewalks, empty lots, trails, the shore and the showroom; run by street.py --town.
The land itself comes from town/townmap.py and town/ground.py. Plants, lamps, signs and barriers are made once each and listed with the places where they stand."""
import sys,shapely;sys.path.insert(0,'/home/user/town');import ground as G_
from shapely import STRtree
LEVEL=G_.YS['A'][0];Y_=G_.TH;SECS=G_.SECS;lots=G_.lots
H=dict(show=(float(G_.SHOW[0]),float(G_.SHOWZ),180,'Showroom'));GY['show']=LEVEL+.12;SOIL={};SEA=-.35
pa_=lambda p,q,t:(p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t)
flat2=lambda L,w:LineString(L).buffer(w,cap_style=2,join_style=1,quad_segs=8)
# ---------- pieces of road: bays, the stretches between them, cross streets, and the corners where streets meet
def cutl(P,a,b):   # the part of a line from a to b meters
    L=LineString(P);return np.array(shapely.ops.substring(L,a,b).coords)
import shapely.ops
UNITS={};JOINT=[]   # id -> dict(k,L=[lines],st); joints: where two pieces meet, for a barrier while only one is there
sid={s['id']:s for s in SECS};order={}
for s in SECS:
    if s['k']!='link':order.setdefault(s['st'],[])
gapid={}
for i,g in enumerate(G_.gaps):gapid[g['st'],g['h'],g['i']]=[s for s in SECS if s['k']=='gap'][i]['id']
for st in 'ABCD':
    for h in((-1,0,1) if st=='A' else (0,1)):
        gs=[g for g in G_.gaps if g['st']==st and g['h']==h];bs=[b for b in G_.bays if b['st']==st and b['h']==h];n=len(bs);seq=[]
        for i in range(-1,n):seq.append((gapid[st,h,i],next(g['k'] for g in gs if g['i']==i)));seq+= [(bs[i+1]['id'],'b')] if i+1<n else []
        order[st].append((h,seq))
NODE={(st,n):f'{st}n{n}' for st in 'ABCD' for n in range(3)};NODE['H',0]='Hn0';ARM={k:[] for k in NODE.values()};EDGES=[]
for st,L in order.items():
    for h,seq in L:
        prev=NODE[st,max(h,0)]
        for id,k in seq:
            if k in('x','s'):ARM[prev].append(sid[id]['P']);continue
            if k=='u':ARM['Hn0'].append(sid[id]['P'][::-1]);EDGES.append((prev,'Hn0',sid[id]['P'][0],sid[id]['P'][1]-sid[id]['P'][0]));prev='Hn0';continue
            if k=='y':n=NODE[st,h+1];ARM[n].append(sid[id]['P'][::-1]);EDGES.append((prev,n,sid[id]['P'][0],sid[id]['P'][1]-sid[id]['P'][0]));prev=n;continue
            P=sid[id]['P'] if not(h==-1 and k=='b') else sid[id]['P'];UNITS[id]=dict(k='bay' if k=='b' else 'gap',L=[P],st=st);a,b=P[0],P[1]-P[0]
            if h==-1 and np.hypot(*(P[-1]-sid['Ag10']['P'][-1]))<.6 and k=='b':P=P[::-1];UNITS[id]['L']=[P];a,b=P[0],P[1]-P[0]
            EDGES.append((prev,id,a,b));prev=id
AR=14.
for nm,L in G_.LINKS.items():
    n={'S':0,'M':1,'N':2}[nm]
    for i,l in enumerate(L):
        P=sid[l['id']]['P'];T=sid[l['id']]['len'];a,b=NODE['ABCD'[i],n],NODE['ABCD'[i+1],n];ARM[a].append(cutl(P,0,AR));ARM[b].append(cutl(P,T-AR,T)[::-1]);Q_=cutl(P,AR,T-AR);UNITS[l['id']]=dict(k='link',L=[Q_],st=nm);EDGES+=[(a,l['id'],Q_[0],Q_[1]-Q_[0]),(l['id'],b,Q_[-1],Q_[-1]-Q_[-2])]
def tail_(id,P,k,st,a=None,arm=True):   # a road that begins at a corner (or at the end of another piece) and leads out of the town
    T=float(np.hypot(*np.diff(P,axis=0).T).sum())
    if arm:ARM['Hn0'].append(cutl(P,0,AR));P=cutl(P,AR,T)
    UNITS[id]=dict(k=k,L=[P],st=st);EDGES.append((a or 'Hn0',id,P[0],P[1]-P[0]))
ZID=gapid['A',-1,1];tail_(ZID,sid[ZID]['P'],'gap','A');tail_('H1',sid['H1']['P'],'link','H');tail_('H2',sid['H2']['P'],'link','H');tail_('E1',sid['E1']['P'],'bay','E','H2',False);tail_('H3',sid['H3']['P'],'open','H','E1',False)
NODE['K',0]='Kn0';ARM['Kn0']=[];_P=sid['KW']['P'];_T=sid['KW']['len'];ARM[NODE['D',1]].append(cutl(_P,0,AR));ARM['Kn0'].append(cutl(_P,_T-AR,_T)[::-1]);_Q=cutl(_P,AR,_T-AR);UNITS['KW']=dict(k='link',L=[_Q],st='K');EDGES+=[(NODE['D',1],'KW',_Q[0],_Q[1]-_Q[0]),('KW','Kn0',_Q[-1],_Q[-1]-_Q[-2])]   # the way up to the castles
for _k in('K1','K2'):_P=sid[_k]['P'];_T=sid[_k]['len'];ARM['Kn0'].append(cutl(_P,0,AR));_Q=cutl(_P,AR,_T);UNITS[_k]=dict(k='bay',L=[_Q],st='K',turn=G_.TURNS[_k]);EDGES.append(('Kn0',_k,_Q[0],_Q[1]-_Q[0]))
CORE=[k for k in ('Hn0',ZID,'H1','H2','E1','H3')]
for k,a in ARM.items():UNITS[k]=dict(k='node',L=a,st=k[0])
DECKS=[]
for s,i0,i1,lv in G_.DECK:
    P=s['P'][i0:i1+1];DECKS.append(dict(id=s['id'],P=P,y=s['y'][i0:i1+1],w=lv,g=flat2(P,6.83)))
BANK=G_.BANK;RIV=G_.RIVER;IN_=6.83
def fil(g,r):return g.buffer(r,quad_segs=8).buffer(-r,quad_segs=8)
decks=unary_union([d['g'] for d in DECKS]);keepout=unary_union([decks,BANK.buffer(.01)])
LOTG={l['id']:G_.lrect(l) for l in lots};lotsU=unary_union(list(LOTG.values()));openG={}
def inlot(l,x0,x1,z0,z1):
    c,s=cos(l['a']),sin(l['a']);f=lambda x,z:(l['x']+x*c+z*s,l['z']-x*s+z*c);return Polygon([f(l['s']*x0,z0),f(l['s']*x1,z0),f(l['s']*x1,z1),f(l['s']*x0,z1)])
DRVS=5.9;unitof=lambda l:l['id'].rstrip('ab')[:-1]
for l in lots:
    z=l['s']*(DRVS if l['t']=='S' else DRV)
    if l['t']=='R':continue
    openG.setdefault(unitof(l),[]).append(inlot(l,RW-.05,6.9,z-1.7,z+1.7) if l['t'] not in 'XKW' else inlot(l,RW-.05,6.9,-3.4,3.4) if l['t']!='W' else inlot(l,RW-.05,6.9,-1.7,1.7))
TRL=unary_union([LineString(T[:,:2]).buffer(1.25,quad_segs=4) for k,T in G_.TL.items()]);TRL=fil(TRL,1.)
REG=[]   # (group, material, how much above the land, shape)
corrA=[]
_x,_z=H['show'][:2];FORE=box(_x-20,_z-9.6,_x+20,_z-1.9);PLOT=G_.PARKLOT;PDR=box(_x+RW-.2,_z-22.4,_x+10.2,_z-16.4);import showplan as SP_;HALL=box(_x-SP_.W+.2,_z-1.9,_x+SP_.W-.2,_z+SP_.D-.2)
for k,u in UNITS.items():
    lines=unary_union([flat2(L,RW) for L in u['L']]);road=fil(lines,5.) if u['k']=='node' else lines;cor=unary_union([flat2(L,IN_) for L in u['L']]);cor=(fil(cor,3.) if u['k']=='node' else cor).intersection(box(-200,G_.Z_0,G_.X1,G_.Z_1));road=road.intersection(cor)
    if 'turn' in u:   # room to turn round at the end
        _c=Point(u['turn']);road=fil(road.union(_c.buffer(G_.TURNR,quad_segs=16)),4.);cor=fil(cor.union(_c.buffer(G_.TURNR+IN_-RW,quad_segs=16)),2.).difference(lotsU)
    if u['k']=='node':cor=cor.difference(lotsU).difference(unary_union([v for v in corrA]) if corrA else Polygon());
    corrA.append(cor);u['cor']=cor;u['road']=road
# where one stretch meets the next at a slight angle a thin wedge stays open: it goes to one of the two
_cl=lambda g:g.buffer(.08,join_style=2).buffer(-.08,join_style=2)
_ga=unary_union(corrA);_ra=unary_union([u['road'] for u in UNITS.values()]);_rg=_cl(_ra).difference(_ra)
for w in getattr(_cl(_ga).difference(_ga),'geoms',[]):
    if w.area<1e-3 or w.length<8:continue
    k=max(UNITS,key=lambda k:w.buffer(.03).intersection(UNITS[k]['cor']).area);u=UNITS[k];w=w.buffer(.004,join_style=2).difference(unary_union([q['cor'] for j,q in UNITS.items() if j!=k]));u['cor']=u['cor'].union(w);u['road']=u['road'].union(w.intersection(_rg.buffer(.02)))
WILD={}   # unit -> (where the land lies otherwise as long as this road is not there, the height it has then)
def wild():
    from scipy import sparse;from scipy.sparse.linalg import spsolve;from scipy.spatial import cKDTree
    X,Z=G_.XX,G_.ZZ;pt=np.c_[X.ravel(),Z.ravel()];RL=G_.RL;oth=lambda k:unary_union([u['cor'] for j,u in UNITS.items() if j!=k]+[lotsU,TRL])
    for d in DECKS:
        k=d['id'];z=d['g'].buffer(17.).intersection(UNITS[k]['cor'].buffer(11.)).difference(oth(k).buffer(.6));z=max(z.geoms,key=lambda q:q.area) if hasattr(z,'geoms') else z
        m=shapely.contains_xy(z.buffer(-1.),pt[:,0],pt[:,1]).reshape(X.shape);jj,ii=np.nonzero(m);bed,isb=G_.wbed(np.c_[X[m],Z[m]]);n=len(jj);idx=np.full(X.shape,-1);idx[m]=np.arange(n);A=sparse.lil_matrix((n,n));b=np.zeros(n)
        for q in range(n):
            if isb[q]:A[q,q]=1;b[q]=bed[q];continue
            A[q,q]=4
            for dj,di in((1,0),(-1,0),(0,1),(0,-1)):
                r=idx[jj[q]+dj,ii[q]+di]
                if r>=0:A[q,r]=-1
                else:b[q]+=G_.H[jj[q]+dj,ii[q]+di]
        H0=G_.H.copy();H0[m]=spsolve(A.tocsr(),b);WILD[k]=(z,H0);print('wild',k,round(z.area),'m2, land differs by up to',np.abs(H0-G_.H).max().round(2))
wild();WZ=unary_union([z for z,_ in WILD.values()])
# ---------- where a road is not built yet a gravel path leads the same way, on the line of its sidewalk, with a wooden footbridge over the river
ALWAYS={'Hn0','H1','H2','E1','H3',ZID,'A0','An0','A1'};FO=RW+2.0
def beside(P,ax):   # the line of the sidewalk on the west (ax 0) or north (ax 1) side of a road
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N_=np.c_[-T[:,1],T[:,0]];q=-np.sign(N_[:,ax].mean());return P+N_*q*FO
axof=lambda st:0 if st in 'ABCDK' else 1
for k,u in UNITS.items():
    if k in ALWAYS:u['F']=[];continue
    if u['k']!='node':u['F']=[beside(L,axof(u['st'])) for L in u['L']]
for k,u in UNITS.items():
    if u['k']!='node' or k in ALWAYS:continue
    u['F']=[]
    for L in u['L']:
        L=np.asarray(L,float);e_=L[-1];o=[(a if b==k else b,st_) for a,b,p,_ in EDGES if k in(a,b) and np.hypot(*(np.asarray(p)-e_))<1. for st_ in [UNITS[a if b==k else b]['st']]]
        if not o:print('foot: no neighbor',k,e_.round(1))
        ln=beside(L,axof(o[0][1]) if o and UNITS[o[0][0]]['k']!='node' else 0);s_=np.hypot(*(ln-L[0]).T);u['F'].append(np.r_[L[:1],ln[(np.arange(len(ln))>len(ln)//2)]])
for k,u in UNITS.items():
    s_=[LineString(f).buffer(1.1,quad_segs=6) for f in u['F'] if len(f)>1];u['foot']=fil(unary_union(s_+[TRL.intersection(u['cor'])]),1.2).intersection(u['cor']) if s_ else Polygon()
FOOTS=unary_union([u['foot'] for u in UNITS.values()])
for k,u in UNITS.items():
    cor=u['cor'];road=u['road'];c2=cor.difference(keepout);ft_=u['foot'].difference(BANK.buffer(.01));REG.append(('m'+k,'gravel',.02,ft_))
    end=(k==ZID);dr=unary_union(openG.get(k,[Polygon()]))
    if end:dr=PDR
    tr_=TRL.intersection(cor).difference(road.buffer(.0)) if not end else Polygon();curb=road.buffer(.24,join_style=1).difference(road).difference(dr).difference(TRL).intersection(cor);walk=road.buffer(3.0).difference(road.buffer(1.45)).difference(dr).difference(TRL).intersection(cor);verge=cor.difference(unary_union([road,curb,walk,dr,tr_]));u['road']=road
    if u['k']=='open':curb=walk=Polygon();verge=cor.difference(road).difference(dr)   # out in the country
    for m,up,g in(('road',.0,road),('curb',.12,curb),('walk',.05,walk),('drive',.03,dr.intersection(cor).difference(road)),('gravel',.02,tr_),('lawn',0.,verge)):
        g=g.intersection(cor).difference(keepout)
        if not g.is_empty and g.area>.02:REG.append(('s'+k,m,up,g))
    REG.append(('m'+k,'alpine',0.,(c2 if k not in WILD else cor.difference(WILD[k][0]).difference(keepout)).difference(ft_)))
corrA=[u['cor'] for u in UNITS.values()];corU=unary_union(corrA);ROADS=unary_union([u['road'] for u in UNITS.values()]).buffer(.012)
REG=[(h,m,up,g if h[:1]!='s' or m=='road' else g.difference(ROADS)) for h,m,up,g in REG]
for l in lots:   # the lawn that a house brings its own for, and the rest, which always stays
    g=LOTG[l['id']].difference(corU);k=l['t'];i_=g if k in 'RXKW' else g.intersection(inlot(l,6.83,27.,-8.87,8.87) if k=='S' else inlot(l,6.83,35.4,-13.32,13.32));REG.append(('lot'+l['id'],'lawn',0.,i_));r_=g.difference(i_)
    if l['id'] in G_.WZONE and k!='R':   # the strip under the quay wall goes with the wall where a house has an inlet of its own
        d_=l.get('dp',G_.DEP[k]);b_=r_.intersection(inlot(l,d_-.03,d_+1.5,-min(13.4,8.95 if k=='S' else 99),min(13.4,8.95 if k=='S' else 99)));r_=r_.difference(b_)
        if b_.area>.02:REG.append(('bk'+l['id'],'lawn',0.,b_))
    j_=g.intersection(inlot(l,6.6,6.84,-60,60)).difference(TRL)   # the few centimeters between the sidewalk and the lot: concrete, or a line of grass shows there
    if j_.area>.02:REG.append(('s'+unitof(l),'walk',.05,j_));r_=r_.difference(j_)
    if r_.area>.05:REG.append(('ring'+l['id'],'lawn',0.,r_))
gxs=lambda z:-37.4+.9*sin(z*2*pi/28)+.4*sin(z*4*pi/28+1);SANDG=Polygon([(G_.X0,G_.Z_0),(G_.X0,G_.Z_1)]+[(gxs(z),z) for z in np.arange(G_.Z_1,G_.Z_0-1,-2.)]);SHZ=SANDG;SANDG=SANDG.difference(BANK)
WORLD=box(G_.X0,G_.Z_0,G_.X1,G_.Z_1);taken=unary_union([corU,lotsU])
BX_,BZ_=G_.BUS;BUSG=box(BX_-3.5,BZ_-1.7,BX_+3.5,BZ_+1.25);SHOWG=unary_union([FORE,PLOT,PDR,HALL,BUSG]).difference(corU)
DPATH=Polygon([(60.7,138.9),(62.5,138.9),(62.6,143.4),(60.6,143.4)]).difference(BANK);trails=unary_union([TRL,DPATH]).difference(unary_union([taken,BANK,SHOWG.buffer(.01)]))
REG+=[('','gravel',.02,trails),*[('','gravel',0.,g_.intersection(WORLD).difference(trails)) for g_ in(BANK.difference(RIV).difference(SHZ),RIV.difference(RIV.buffer(-1.)),RIV.buffer(-1.))],('','sand',0.,BANK.difference(RIV).intersection(SHZ).difference(trails)),('','walk',.05,FORE.difference(corU)),('','road',0.,unary_union([PLOT,PDR]).difference(corU)),('','drive',.05,Polygon())]
beds=unary_union([box(_x-19.6,_z-8.6,_x-5.6,_z-6.4),box(_x+5.6,_z-8.6,_x+19.6,_z-6.4)])
REG[-3]=('','walk',.05,FORE.difference(corU).difference(beds));REG+=[('','bed',.05,beds),('','walk',.05,BUSG.difference(corU))]
sand=SANDG.difference(unary_union([taken,trails,SHOWG]));REG.append(('','sand',0.,sand))
open_=WORLD.difference(unary_union([taken,trails,BANK,SANDG,SHOWG]))
for l in lots:   # and what lies under the quay walls goes with them, too
    if l['id'] in G_.WZONE and l['t']!='R':
        d_=l.get('dp',G_.DEP[l['t']]);w_=8.95 if l['t']=='S' else 13.4;b_=open_.intersection(inlot(l,d_-.03,d_+1.5,-w_,w_))
        if b_.area>.01:REG.append(('bk'+l['id'],'alpine',0.,b_));open_=open_.difference(b_)
REG.append(('','alpine',0.,open_));REG.append(('','alpine',-.35,decks.difference(BANK)))
for k,(z,_) in WILD.items():
    wet=[g_ for g_ in(BANK.difference(RIV),RIV.difference(RIV.buffer(-1.)),RIV.buffer(-1.))]
    for g_ in wet:REG+=[('s'+k,'gravel',0.,g_.intersection(z)),('m'+k,'gravel',0.,g_.intersection(z))]
    dry=z.difference(unary_union([BANK,SANDG]));REG+=[('s'+k,'alpine',0.,dry.difference(corU)),('m'+k,'alpine',0.,dry.difference(UNITS[k]['foot']))]
REG=[(h,m,up,g if h!='' else g.difference(WZ)) for h,m,up,g in REG]
_pb=box(-60.,G_.ZP-7.,G_.PIERX[1]+.58,G_.ZP+7.);_o=[]   # under the land end of the pier the ground lies lower, or the two would flicker
for h,m,up,g in REG:
    q=g.intersection(_pb)
    if q.area>1e-3:_o.append((h,m,up-.35,q));g=g.difference(_pb)
    _o.append((h,m,up,g))
REG=_o
NOG=unary_union([UNITS[k]['road'].buffer(.25) for k in UNITS]+[UNITS[k]['road'].buffer(3.0).difference(UNITS[k]['road'].buffer(1.45)) for k in UNITS]+[trails,BANK,SANDG,SHOWG,TRL,FOOTS]+[g for L in openG.values() for g in L]+[G_.WORLD if hasattr(G_,'WORLD') else Polygon()])
# ---------- cells: small ones near people, large ones on the open hills
near=unary_union([lotsU.buffer(3),corU.buffer(5),TRL.buffer(4),BANK.buffer(5)]);shapely.prepare(near);C6=[];C3=set()
ix=np.arange(G_.X0,G_.X1-.1,8.);iz=np.arange(G_.Z_0,G_.Z_1-.1,8.);big=np.array([[near.intersects(box(x,z,x+8,z+8)) or x<-28 for x in ix] for z in iz]);CEL=[];CT=[]
for j,z in enumerate(iz):
    for i,x in enumerate(ix):
        if big[j,i]:
            for a in range(2):
                for b in range(2):x0,z0=x+4*a,z+4*b;CEL.append([(x0,z0),(x0+4,z0),(x0+4,z0+4),(x0,z0+4)])
        else:
            f=lambda jj,ii:0<=jj<len(iz) and 0<=ii<len(ix) and big[jj,ii];Q_=[(x,z)];Q_+=[(x+4,z)] if f(j-1,i) else [];Q_+=[(x+8,z)];Q_+=[(x+8,z+4)] if f(j,i+1) else [];Q_+=[(x+8,z+8)];Q_+=[(x+4,z+8)] if f(j+1,i) else [];Q_+=[(x,z+8)];Q_+=[(x,z+4)] if f(j,i-1) else [];CEL.append(Q_)
# steep banks: cells half as wide again, or their upper edge runs in teeth
_ga=np.hypot(*np.gradient(G_.H,1.,1.));_ti=lambda c:(float(_ga[np.clip(int(round(c[0][1]-G_.gz_[0])),0,len(G_.gz_)-1):,:][:5,np.clip(int(round(c[0][0]-G_.gx_[0])),0,len(G_.gx_)-1):][:,:5].max()))
STP={(c[0][0],c[0][1]) for c in CEL if len(c)==4 and c[2][0]-c[0][0]<4.1 and near.intersects(Point(c[0][0]+2,c[0][1]+2)) and BANK.buffer(2.5).intersects(box(*c[0],*c[2])) and _ti(c)>.42};C2=[]
for c in CEL:
    x,z=c[0];w=c[2][0]-x
    if (x,z) in STP and len(c)==4:
        for a in(0,2):
            for b in(0,2):C2.append([(x+a,z+b),(x+a+2,z+b),(x+a+2,z+b+2),(x+a,z+b+2)])
        continue
    if len(c)==4 and w<4.1:
        q=[];s_=lambda i,j:(x+4*i,z+4*j) in STP
        for p,m,i,j in(((x,z),(x+2,z),0,-1),((x+4,z),(x+4,z+2),1,0),((x+4,z+4),(x+2,z+4),0,1),((x,z+4),(x,z+2),-1,0)):q+=[p]+([m] if s_(i,j) else [])
        C2.append(q);continue
    C2.append(c)
CEL=C2;print('steep cells',len(STP))
CG=np.array([Polygon(c) for c in CEL]);CTR=STRtree(CG);print('cells',len(CG))
yat=lambda x,z:float(np.ravel(Y_(x,z))[0])
hx=lambda P:Y_(P[:,0],P[:,1])
_gy,_gx=np.gradient(G_.H,1.,1.);from scipy.interpolate import RegularGridInterpolator as RGI
NX=RGI((G_.gz_,G_.gx_),_gx,bounds_error=False,fill_value=None);NZ=RGI((G_.gz_,G_.gx_),_gy,bounds_error=False,fill_value=None)
def nrm(P):q=np.c_[P[:,1],P[:,0]];n=np.c_[-NX(q),np.ones(len(P)),-NZ(q)];return n/np.linalg.norm(n,axis=1,keepdims=True)
def mesh2(g):   # a shape cut along the cells -> triangles in plan
    out=[];parts=[p for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1e-4]
    for p in parts:
        shapely.prepare(p);ii=CTR.query(p,'intersects');full=shapely.contains(p,CG[ii])
        for i in ii[full]:
            c=CEL[i]
            if len(c)==4:
                y=hx(np.array(c));out+=[(c[0],c[1],c[2]),(c[0],c[2],c[3])] if abs(y[0]-y[2])<abs(y[1]-y[3]) else [(c[0],c[1],c[3]),(c[1],c[2],c[3])]
            else:o=tuple(np.mean([np.min(c,0),np.max(c,0)],0));out+=[(o,c[k],c[(k+1)%len(c)]) for k in range(len(c))]
        for q in shapely.intersection(CG[ii[~full]],p):
            for r in(q.geoms if hasattr(q,'geoms') else [q]):
                if r.geom_type=='Polygon' and r.area>1e-5:out+=[tuple(map(tuple,t.exterior.coords[:3])) for t in cdt(r).geoms]
    T=np.array(out,float).reshape(-1,3,2);d=T[:,1]-T[:,0];e=T[:,2]-T[:,0];cr=d[:,0]*e[:,1]-d[:,1]*e[:,0];T=np.where((cr>0)[:,None,None],T[:,::-1],T);return T[np.abs(cr)>1e-6]
def put(h,m,P,N,F):
    if len(F):SOIL.setdefault((h,m),[]).append((np.asarray(P,float),np.asarray(N,float),np.asarray(F)))
def shared(P,N):
    k=np.round(np.c_[P*500,N*50]).astype(int);_,i,v=np.unique(k,axis=0,return_index=True,return_inverse=True);return P[i],N[i],v.ravel().reshape(-1,3)
LY_={l['id']:l['y'] for l in lots}
def lay(h,m,up,g):
    if g.is_empty:return 0
    T=mesh2(g).reshape(-1,2)
    if not len(T):return 0
    wd=h[:1]=='m' and h[1:] in WILD;y_=hx(T) if not wd else G_.terr(WILD[h[1:]][1])(T[:,0],T[:,1])
    if h[:1]=='s' and m not in('gravel','alpine') and any(d['g'].distance(g)<1. for d in DECKS):r_h=G_.road_h(T[:,0],T[:,1]);y_=np.where(np.abs(r_h-y_)>.03,r_h,y_)
    n=nrm(T)
    if m in('lawn','alpine') or(m=='gravel' and up==0.):   # behind a quay wall the ground is level right up to it, and in front of it lies the bed of the river
        for k_,g_ in G_.WZONE.items():
            if not g_.buffer(3.).intersects(g):continue
            i_=shapely.contains_xy(g_.buffer(.02),T[:,0],T[:,1])
            if m!='gravel':y_=np.where(i_,LY_[k_],y_);n[i_]=(0,1.,0)
            else:i_=shapely.contains_xy(g_.buffer(3.),T[:,0],T[:,1])&(shapely.distance(RIV,shapely.points(T))<.02);y_=np.where(i_,np.minimum(y_,np.minimum(G_.wbed(T)[0],G_.WY-.12)),y_)
    P=np.c_[T[:,0],y_+up,T[:,1]];tile=lambda q:''
    if wd:e_=.5;f_=G_.terr(WILD[h[1:]][1]);n=np.c_[f_(T[:,0]-e_,T[:,1])-f_(T[:,0]+e_,T[:,1]),np.full(len(T),2*e_),f_(T[:,0],T[:,1]-e_)-f_(T[:,0],T[:,1]+e_)];n/=np.linalg.norm(n,axis=1,keepdims=True)
    if h=='':   # the open land in tiles, so that what lies behind you need not be drawn
        c=P.reshape(-1,3,3).mean(1);k=(np.floor((c[:,0]+52)/78).astype(int)*100+np.floor((c[:,2]+330)/75).astype(int))
        for q in np.unique(k):s=np.repeat(k==q,3);put(f't{q}',m,*shared(P[s],n[s]))
    else:put(h,m,*shared(P,n))
    if up>.025:   # its sides
        for pg in(g.geoms if hasattr(g,'geoms') else [g]):
            if pg.geom_type!='Polygon' or pg.area<.05:continue
            for r in(pg.exterior,*pg.interiors):
                c=np.array(shapely.segmentize(r.simplify(.004),4.).coords);d=np.diff(c,axis=0);l=np.hypot(*d.T);ok=l>1e-3;a,b=c[:-1][ok],c[1:][ok];d=d[ok]/l[ok][:,None];nn=np.c_[d[:,1],-d[:,0]]*(1 if r.is_ccw else -1);k=len(a);ya,yb=hx(a),hx(b);Q=np.stack([np.c_[a[:,0],ya-.03,a[:,1]],np.c_[b[:,0],yb-.03,b[:,1]],np.c_[b[:,0],yb+up,b[:,1]],np.c_[a[:,0],ya+up,a[:,1]]],1);n3=np.c_[nn[:,0],np.zeros(k),nn[:,1]];cr=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]);fl=(cr*n3).sum(1)<0;i=np.arange(k)[:,None]*4;F=np.where(fl[:,None,None],np.array([[0,2,1],[0,3,2]])[None],np.array([[0,1,2],[0,2,3]])[None])+i[:,None];
                if h=='':
                    kk=np.floor((a[:,0]+52)/78).astype(int)*100+np.floor((a[:,1]+330)/75).astype(int)
                    for q in np.unique(kk):s=kk==q;j=np.arange(s.sum())[:,None,None]*4;put(f't{q}',m,Q[s].reshape(-1,3),np.repeat(n3[s],4,0),((F-i[:,None])[s]+j).reshape(-1,3))
                else:put(h,m,Q.reshape(-1,3),np.repeat(n3,4,0),F.reshape(-1,3))
    return len(T)//3
def kerbwall(k,u):   # by a bridge the road stands higher than the land beside it: a low wall closes the step
    if not any(d['g'].distance(u['cor'])<1. for d in DECKS):return
    g=u['cor'].difference(keepout)
    for pg in(g.geoms if hasattr(g,'geoms') else [g]):
        if pg.geom_type!='Polygon' or pg.area<.05:continue
        r=pg.exterior;c=np.array(shapely.segmentize(r,.5).coords);a,b=c[:-1],c[1:];d=b-a;l=np.hypot(*d.T);ok=l>1e-3;a,b,d=a[ok],b[ok],d[ok]/l[ok][:,None];nn=np.c_[d[:,1],-d[:,0]]*(1 if r.is_ccw else -1)
        ha,hb=(np.maximum(G_.road_h(q[:,0],q[:,1]),hx(q)) for q in(a,b));o=.06;la,lb=hx(a+nn*o),hx(b+nn*o);s=np.maximum(ha-la,hb-lb)>.03;a,b,nn,ha,hb,la,lb=(q[s] for q in(a,b,nn,ha,hb,la,lb));k_=len(a)
        if not k_:continue
        Q=np.stack([np.c_[a[:,0],np.minimum(la,ha)-.3,a[:,1]],np.c_[b[:,0],np.minimum(lb,hb)-.3,b[:,1]],np.c_[b[:,0],hb+.004,b[:,1]],np.c_[a[:,0],ha+.004,a[:,1]]],1).reshape(-1,3);n3=np.repeat(np.c_[nn[:,0],np.zeros(k_),nn[:,1]],4,0);F=(np.arange(k_)[:,None,None]*4+np.array([[0,1,2],[0,2,3]])).reshape(-1,3);cc=np.cross(Q[F[0,1]]-Q[F[0,0]],Q[F[0,2]]-Q[F[0,0]])@n3[0];put('s'+k,'curb',Q,n3,F if cc>0 else F[:,::-1])
for k,u in UNITS.items():kerbwall(k,u)
import time;_t=time.time();cnt_={}
for h,m,up,g in REG:cnt_[(h[:1] or 'land')+' '+m]=cnt_.get((h[:1] or 'land')+' '+m,0)+lay(h,m,up,g)
print('ground faces',cnt_,round(time.time()-_t),'s')
# the sand goes on under the sea, and the shore a good way past both ends
def strip():
    coast=lambda z:(lambda t:(1-exp(-t/30))*(8*sin(t*.027)+3.2*sin(t*.081+.6)+1.1*sin(t*.23)))(max(0.,G_.Z_0-z,z-G_.Z_1));T=[]
    def quad(a,b,c,d):T.extend([(a,b,c),(a,c,d)])
    zs=np.r_[np.linspace(-480,G_.Z_0,30),np.arange(G_.Z_0+8,G_.Z_1,8),np.linspace(G_.Z_1,560,30)];_e=np.concatenate([np.asarray(q[0]) for k,L in SOIL.items() for q in L if k[0][:1] in('','t')]);_e=_e[np.abs(_e[:,0]-G_.X0)<.01];_o=np.argsort(_e[:,2]);_e=_e[_o];_e=_e[np.r_[True,np.diff(_e[:,2])>.01]];edge=lambda z:float(np.interp(z,_e[:,2],_e[:,1]));zs=np.unique(np.r_[np.linspace(-480,G_.Z_0,30),_e[:,2],np.linspace(G_.Z_1,560,30)].round(3));print('sea floor edge',len(_e));gz_=lambda x:-.045*max(0.,-40-x)
    for a,b in zip(zs[:-1],zs[1:]):
        out=b<=G_.Z_0+.01 or a>=G_.Z_1-.01;X=[-72.,-60.,G_.X0]+([-46.,-40.,-37.] if out else [])
        for u,v in zip(X[:-1],X[1:]):quad(*[(x+coast(z),(edge(z) if x==-52. and not out else gz_(x)),z) for x,z in((u,a),(v,a),(v,b),(u,b))])
    T=np.array(T,float);cr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);T=np.where((cr[:,1]<0)[:,None,None],T[:,::-1],T);P=T.reshape(-1,3);put('tsea','sand',*shared(P,np.tile([0,1.,0],(len(P),1))))
strip()
cur[:]=['',np.eye(3),np.zeros(3)]
W_=lambda mat,P,N,F,h='',t=.5:verts(mat,P,N,F,'',np.full(len(P),t),False,h)
# ---------- the river
def water():
    L=G_.RL;k0=int(np.argmax(L[:,2]<G_.WY+.002))+1;T=np.gradient(L[:,:2],axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);n=np.c_[-T[:,1],T[:,0]];w=G_.RWD+.55
    for a in range(0,k0-1,24):
        b=min(k0,a+25);k=b-a;P=[];s=np.linspace(-1,1,5)
        for i in range(a,b):P+=[[L[i,0]+n[i,0]*w[i]*q,L[i,2]-.02,L[i,1]+n[i,1]*w[i]*q] for q in s]
        i=(np.arange(k-1)[:,None]*5+np.arange(4)).ravel();F=np.r_[np.c_[i,i+1,i+6],np.c_[i,i+6,i+5]];P=np.array(P);c=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]]);F=F if c[1]>0 else F[:,::-1];g=np.gradient(L[:,2])/np.maximum(np.hypot(*np.gradient(L[:,:2],axis=0).T),.1);VT.setdefault(('','','river'),[]).append((P,np.tile([0,1.,0],(len(P),1)),F,np.repeat(np.clip(-g[a:b]*8,0,1),5)));PV.setdefault(('','','river'),[]).append(0)
    g_=RIV.buffer(.55).difference(G_.ribbon(L[:k0],w[:k0]));t_=mesh2(g_).reshape(-1,2);d_,j_=G_.cKDTree(L[k0-1:,:2]).query(t_,k=2);d_=1/(d_+.05);lv=(L[k0-1:,2][j_]*d_).sum(1)/d_.sum(1)   # the level reach with its harbor, down to the sea
    P,N,F=shared(np.c_[t_[:,0],lv-.02,t_[:,1]],np.tile([0,1.,0],(len(t_),1)));VT[('','','river')].append((P,N,F,np.zeros(len(P))));PV[('','','river')].append(0);print('level water',len(F),'faces',round(g_.area),'m2')
water()
# ---------- bridges: a stone arch under road and sidewalks
FLR=[]
def bridge(d):
    P,y,wl=d['P'],d['y'],d['w'];n_=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);S_=np.c_[-T[:,1],T[:,0]];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];Ln=L[-1];h='s'+d['id'];hr='s'+d['id']
    def band(m,a,b,up,nn=None,soil=True):
        a_,b_=(P+S_*a),(P+S_*b);A=np.c_[a_[:,0],y+up,a_[:,1]];B_=np.c_[b_[:,0],y+up,b_[:,1]];Q=np.stack([A,B_],1).reshape(-1,3);i=np.arange(n_-1)*2;F=np.r_[np.c_[i,i+1,i+3],np.c_[i,i+3,i+2]];c=np.cross(Q[F[0,1]]-Q[F[0,0]],Q[F[0,2]]-Q[F[0,0]]);F=F if c[1]>0 else F[:,::-1];s_=np.gradient(y,L);N=np.repeat(np.c_[-T[:,0]*s_,np.ones(n_),-T[:,1]*s_],2,0);N/=np.linalg.norm(N,axis=1,keepdims=True);(put(h,m,Q,N,F) if soil else W_(m,Q,N,F,h))
    def side(m,o,y0,y1,q,z=None):   # an upright face along the bridge, q: which way it looks
        a=P+S_*o;Q=np.stack([np.c_[a[:,0],y0,a[:,1]],np.c_[a[:,0],y1,a[:,1]]],1).reshape(-1,3);i=np.arange(n_-1)*2;F=np.r_[np.c_[i,i+1,i+3],np.c_[i,i+3,i+2]];N=np.repeat(np.c_[S_[:,0]*q,np.zeros(n_),S_[:,1]*q],2,0);c=np.cross(Q[F[0,1]]-Q[F[0,0]],Q[F[0,2]]-Q[F[0,0]])@N[0];F=F if c>0 else F[:,::-1];W_(m,Q,N,F,h)
    band('road',-RW,RW,0);[band('curb',q*RW,q*(RW+.24),.12) for q in(-1,1)];[band('walk',q*(RW+.24),q*6.62,.10) for q in(-1,1)]
    for q in(-1,1):side('stonec',q*RW,y-.02,y+.12,-q);side('stonec',q*(RW+.24),y+.07,y+.12,q)
    for e,d_ in((0,-1),(n_-1,1)):   # a stone sill just under the joint, so that no gap shows where the bridge meets a road that bends
        k_=np.array([-.35,.7])*d_;c=P[e]+np.outer(k_,T[e]);sl=np.gradient(y,L)[e]
        for m_,q0,q1 in(('curb',-6.8,-RW),('road',-RW,RW),('curb',RW,6.8)):Q=np.array([[*(c[i]+S_[e]*q),0.] for i in(0,1) for q in(q0,q1)]);Q=np.c_[Q[:,0],[y[e]+k_[i]*sl-.035 for i in(0,0,1,1)],Q[:,1]];F=np.array([[0,1,3],[0,3,2]]);cc=np.cross(Q[1]-Q[0],Q[3]-Q[0]);F=F if cc[1]>0 else F[:,::-1];put(h,m_,Q,np.tile([0,1.,0],(4,1)),F)
    t=(L/Ln-.5)*2;a0=.74;crown=y-.36;foot=np.full(n_,wl-1.0);arch=np.where(np.abs(t)<a0,foot+(np.interp(0,t,crown)-foot)*np.sqrt(np.clip(1-(t/a0)**2,0,1))**.75,foot);arch=np.minimum(arch,crown)
    for q in(-1,1):
        o_=P+S_*q*7.12;gr_=np.minimum(np.maximum(arch,np.maximum(hx(o_),wl)+.05),y);side('stoneb',q*7.08,arch,gr_,q);side('stoneb',q*7.08,gr_,y+.06,q);side('stoneb',q*6.62,y+.02,y+.86,-q);side('stoneb',q*7.02,y+.06,y+.86,q)
        a,b=(6.52,7.14);band('stonec',q*a,q*b,.95,soil=False);side('stonec',q*7.14,y+.86,y+.95,q);side('stonec',q*6.52,y+.86,y+.95,-q);side('stonec',q*7.14,y-.12,y+.06,q);band('stonec',q*7.0,q*7.14,.06,soil=False)
        for e in(0,n_-1):   # an end post
            c=P[e]+S_[e]*q*6.84;B('stonec',.62,1.30,.62,(c[0],y[e]+.60,c[1]),ry=float(np.arctan2(T[e,0],T[e,1])),h=h,local=False) if 0 else box_(h,'stonec',.62,1.30,.62,(c[0],y[e]+.60,c[1]),float(np.arctan2(T[e,0],T[e,1])));box_(h,'stoneb',.74,.10,.74,(c[0],y[e]+1.29,c[1]),float(np.arctan2(T[e,0],T[e,1])))
    a_,b_=P-S_*7.08,P+S_*7.08;Q=np.stack([np.c_[a_[:,0],arch,a_[:,1]],np.c_[b_[:,0],arch,b_[:,1]]],1).reshape(-1,3);i=np.arange(n_-1)*2;F=np.r_[np.c_[i,i+1,i+3],np.c_[i,i+3,i+2]];g=np.gradient(arch,L);N=np.repeat(np.c_[T[:,0]*g,-np.ones(n_),T[:,1]*g],2,0);N/=np.linalg.norm(N,axis=1,keepdims=True);c=np.cross(Q[F[0,1]]-Q[F[0,0]],Q[F[0,2]]-Q[F[0,0]]);F=F if c[1]<0 else F[:,::-1];W_('stoneb',Q,N,F,h)
    for i in range(0,n_-1,3):
        j=min(n_-1,i+3);m=(P[i]+P[j])/2;a=float(np.arctan2(*(P[j]-P[i])));l=float(np.hypot(*(P[j]-P[i])))/2+.02;FLR.append([float(m[0]),float(m[1]),a,-6.6,6.6,-l,l,float(y[i]),float(y[j]),d['id']])
exec(compile(open('bench.py').read(),'bench.py','exec'))
def box_(h,m,w,hh,d,c,ry=0.):
    k=cur[0];cur[0]=h;B(m,w,hh,d,c,ry=ry);cur[0]=k
for d in DECKS:bridge(d)
def rod(h,m,a,b,w,t):   # a beam from a to b, w wide and t high
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.linalg.norm(b-a);s=np.cross(d,[0,1.,0]);s/=np.linalg.norm(s);u=np.cross(s,d);C=[a,b]
    for n_,e,r1,r2 in((s,w,u,t),(-s,w,u,t),(u,t,s,w),(-u,t,s,w)):
        Q=np.array([C[i]+n_*e/2+r1*r2/2*q for i in(0,1) for q in(-1,1)]);F=np.array([[0,1,3],[0,3,2]]);F=F if np.cross(Q[1]-Q[0],Q[3]-Q[0])@n_>0 else F[:,::-1];W_(m,Q,np.tile(n_,(4,1)),F,h)
FSOL=[]
def footbridge(d):
    k=d['id'];f=LineString(UNITS[k]['F'][0]);w_=[f.project(Point(p)) for g in [f.intersection(BANK.buffer(.4))] for q in getattr(g,'geoms',[g]) for p in q.coords]
    if not w_:print('footbridge: no water',k);return
    a,b=max(0,min(w_)-4.5),min(f.length,max(w_)+4.5);n=max(8,round((b-a)/1.6));s=np.linspace(a,b,n+1);P=np.array([f.interpolate(q).coords[0] for q in s]);t_=G_.terr(WILD[k][1]);y0,y1=[float(t_(*[np.array([v]) for v in p])[0])+.03 for p in(P[0],P[-1])]
    u=(s-a)/(b-a);top=float(np.interp(.5,np.linspace(0,1,len(d['y'])),d['y']));H_=min(max(.3,top-(y0+y1)/2),.28*(b-a)/4);y=y0+(y1-y0)*u+H_*4*u*(1-u);h='m'+k;V=np.c_[P[:,0],y,P[:,1]];T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);S_=np.c_[-T[:,1],0*T[:,0],T[:,0]]
    UNITS[k]['fy']=(s,y);print('footbridge',k,'long',round(b-a,1),'middle',round(float(y.max()),2),'road there',round(top,2),'slope',round(4*H_/(b-a),2))
    m=round((b-a)/.30);sv=np.linspace(a,b,m+1);yv=np.interp(sv,s,y);pv=np.array([f.interpolate(q).coords[0] for q in sv])
    for i in range(m):   # planks across
        c=(pv[i]+pv[i+1])/2;t=pv[i+1]-pv[i];rod(h,'cedarc',[c[0]-t[1]/.3*1.12,(yv[i]+yv[i+1])/2-.03,c[1]+t[0]/.3*1.12],[c[0]+t[1]/.3*1.12,(yv[i]+yv[i+1])/2-.03,c[1]-t[0]/.3*1.12],.285,.06)
    for q in(-1,1):
        E=V+S_*q*1.06
        for i in range(n):
            rod(h,'barkd',E[i]-[0,.18,0]-S_[i]*q*.2,E[i+1]-[0,.18,0]-S_[i+1]*q*.2,.14,.24);rod(h,'cedarc',E[i]+[0,1.04,0],E[i+1]+[0,1.04,0],.12,.06)
            for r in(.35,.70):rod(h,'cedarc',E[i]+[0,r,0],E[i+1]+[0,r,0],.04,.07)
        for i in range(n+1):box_(h,'cedarc',.09,1.14,.09,(E[i,0],E[i,1]+.44,E[i,2]),float(np.arctan2(*T[i])))
    wl=d['w']
    for i in range(3,n-2,4):   # legs in the shallows, none in the middle where boats go
        if abs(u[i]-.5)<.22:continue
        for q in(-1,1):
            c=V[i]+S_[i]*q*.86;box_(h,'barkd',.20,y[i]-.3+1.4,.20,(c[0],(y[i]-.3-1.4)/2,c[2]),float(np.arctan2(*T[i])));FSOL.append(['r',round(float(c[0]),2),round(float(c[2]),2),0,-.1,.1,-.1,.1,-2,round(float(y[i])-.3,2),h])
    for i in range(n):
        m_=(P[i]+P[i+1])/2;an=float(np.arctan2(*(P[i+1]-P[i])));l=float(np.hypot(*(P[i+1]-P[i])))/2+.03;FLR.append([float(m_[0]),float(m_[1]),an,-1.1,1.1,-l,l,float(y[i]),float(y[i+1]),h])
        for q in(-1,1):FSOL.append(['r',round(float(m_[0]),2),round(float(m_[1]),2),round(an,4),q*1.08-.04,q*1.08+.04,-l,l,round(float(min(y[i],y[i+1]))-.3,2),round(float(max(y[i],y[i+1]))+1.05,2),h])
for d in DECKS:footbridge(d)
# ---------- quay walls at the back of the lots on the water, a small dock in the harbor, a float for small boats at the pier
def quay(l,a,b,h):   # from a to b along the lot; big blocks in courses, a flat coping at the height of the lawn
    dp=l.get('dp',G_.DEP[l['t']]);c_,s_=cos(l['a']),sin(l['a']);f=lambda x,z:(l['x']+l['s']*x*c_+z*s_,l['z']-l['s']*x*s_+z*c_);y1=l['y']-.02;q_=np.random.default_rng(int(abs(a*7+l['x']*3))+5)
    def bx(m,w,h0,h1,z0,z1,x):p=f(x,(z0+z1)/2);box_(h,m,w,h1-h0,z1-z0,(p[0],(h0+h1)/2,p[1]),l['a'])
    n=max(1,round((b-a)/4.5));e=np.linspace(a,b,n+1)
    for u,v in zip(e[:-1],e[1:]):bx('stoneb',G_.QW-.04,-1.4,y1,u,v,dp+G_.QW/2-.02);bx('stonec',G_.QW+.10,y1,l['y']+.05,u+.006,v-.006,dp+G_.QW/2-.01)
    y=y1-.03;i=0
    while y>-.42:
        z=a+(.0 if i%2 else -.62)
        while z<b-.05:
            w=1.24+q_.uniform(-.12,.12);u,v=max(a,z),min(b,z+w);z+=w
            if v-u>.12:bx('stoneb',.05,y-.36,y,u+.014,v-.014,dp+G_.QW-.032+q_.uniform(0,.012))
        y-=.385;i+=1
for l in lots:
    if l['id'] not in G_.WZONE:continue
    hw={'M':13.4,'S':8.95,'L':20.9,'R':28.4}[l['t']];e=hw+(1.2 if l['t']!='S' else .05);k='bk'+l['id'];m=min(hw,13.4)
    if l['t']=='R':quay(l,-e,e,'')
    else:
        quay(l,-m,m,k)
        if e-m>.1:quay(l,-e,-m,'');quay(l,m,e,'')
for l in lots:   # and round the corner, as far as the water reaches along the side of a lot
    if l['id'] not in G_.WZONE:continue
    hw={'M':13.4,'S':8.95,'L':20.9,'R':28.4}[l['t']];e=hw+(1.2 if l['t']!='S' else .05);dp=l.get('dp',G_.DEP[l['t']])+G_.QW;c_,s_=cos(l['a']),sin(l['a']);f=lambda x,z:(l['x']+l['s']*x*c_+z*s_,l['z']-l['s']*x*s_+z*c_)
    for q in(-1,1):
        n=0
        while n<60 and RIV.distance(Point(f(dp-.25*(n+.5),q*(e+.12))))<.02:n+=1
        if any(o!=l['id'] and G_.WZONE[o].contains(Point(f(dp-1.,q*(e+.3)))) for o in G_.WZONE):continue
        if n<2:   # the end of the wall: a stout pier that reaches back into the bank
            for m_,w_,h0,h1,x_ in(('stoneb',.56,-1.4,l['y']+.16,1.55),('stonec',.68,l['y']+.16,l['y']+.26,1.67)):p=f(dp+.06-1.55/2,q*(e-.06));box_('',m_,x_,h1-h0,w_,(p[0],(h0+h1)/2,p[1]),l['a'])
            p=f(dp+.06-1.55/2,q*(e-.06));SOL.append(['r',float(p[0]),float(p[1]),l['a'],-.78,.78,-.28,.28])
            continue
        x0=dp-.25*n-1.5;y1=l['y']-.02;box_('','stoneb',dp-x0-.05,y1+1.4,G_.QW-.04,(*(lambda p:(p[0],(y1-1.4)/2,p[1]))(f((x0+dp-.05)/2,q*(e-G_.QW/2-.02))),),l['a']);box_('','stonec',dp-x0,.07,G_.QW+.08,(*(lambda p:(p[0],y1+.035,p[1]))(f((x0+dp)/2,q*(e-G_.QW/2+.01))),),l['a'])
        for i in range(3):
            y=y1-.03-.385*i;x=x0-(.6 if i%2 else 0)
            while x<dp-.1:u,v=max(x,x0),min(x+1.2,dp-.03);x+=1.2;v-u>.12 and box_('','stoneb',v-u-.028,.36,.05,(*(lambda p:(p[0],y-.18,p[1]))(f((u+v)/2,q*(e-.012))),),l['a'])
        print('side wall',l['id'],q,round(.25*n,1))
def dock(x0,x1,z0,z1,y,along,open_=()):   # boards on piles, posts to tie up to
    X_,Z_=(x0+x1)/2,(z0+z1)/2;box_('','palmt',x1-x0-.10,.16,z1-z0-.10,(X_,y-.14,Z_));n=int(((z1-z0) if along=='z' else(x1-x0))/.16)
    for i in range(n):
        if along=='z':box_('','cedarc',x1-x0,.045,(z1-z0)/n-.012,(X_,y-.0225,z0+(z1-z0)*(i+.5)/n))
        else:box_('','cedarc',(x1-x0)/n-.012,.045,z1-z0,(x0+(x1-x0)*(i+.5)/n,y-.0225,Z_))
    FLR.append([0,0,0,round(x0,3),round(x1,3),round(z0,3),round(z1,3),round(y,3),round(y,3)])
def pile(x,z,y,r=.10):cyl('palmt',[(x,-2.6,z,r),(x,y,z,r),(x,y+.05,z,r*.55)],9,local=False,h='');SOL.append(['c',round(float(x),2),round(float(z),2),.10])
WD=G_.WY+.36;DX,DZ0,DZ1=61.6,125.2,137.6   # the dock in the harbor: 36 cm over the water, down its middle
dock(DX-1.15,DX+1.15,DZ0,DZ1,WD,'z')
for z in(DZ0+.2,DZ0+4.2,DZ0+8.2):
    for q in(-1,1):pile(DX+q*1.24,z,WD+.62)
_n=6;_yl=yat(DX,DZ1+1.9)
for i in range(_n):   # steps of thick boards up to the grass
    y=WD+(_yl+.02-WD)*(i+1)/_n;z=DZ1+.32*i;box_('','cedarc',2.1,.07,.33,(DX,y-.035,z+.16));box_('','palmt',2.0,.30,.05,(DX,y-.22,z+.30));FLR.append([0,0,0,DX-1.05,DX+1.05,round(z,3),round(z+.33,3),round(y,3),round(y,3)])

# ---------- the showroom and what lies round it
_s=open('street_base.py').read();exec(compile(_s.split('# ---------- the showroom\n')[1].split('# ---------- ground\n')[0],'street_base.py(showroom)','exec'))
DOOR={};LAB={};DRS={};PATH={};BACK={};OUTR={}
at('show');p=loc((0,0,5.6));DOOR['show']=[float(p[0]),float(p[2])];c=loc((0,0,0));LAB['show']=[float(c[0]),7.6+GY['show'],float(c[2])];DRS['show']=[];PATH['show']=[spot('show',0,5.6,-.12)]
for q in(-1,1):
    for x in np.arange(6.2,19.,.8):p=loc((q*x+rnd.uniform(-.1,.1),0,7.5+rnd.uniform(-.1,.1)));r=rnd.uniform(.36,.5);leaves('leafB',(p[0],LEVEL+r*.8,p[2]),(r,r*.9,r),44,.17,h='')
cur[:]=['',np.eye(3),np.zeros(3)]
for q in(-1,1):
    x,_,z=spot('show',q*4.8,5.0);a=pi;seat_(x,LEVEL,z,a);SOL.append(['c',x,z,.75])
x,z,a,_=H['show'];SHR=[l_ for l_ in _s.split('\n') if l_.startswith("x,z,a,_=H['show'];SOL+=")][0];exec(SHR);_f=[l_ for l_ in _s.split('\n') if l_.startswith("FLR.append([x,z,a*pi/180,-W-.4")][0];exec(_f)
# its parking lot: painted bays, stops and the cars that anyone may take for a drive
PARKED=[];_px,_pz=_x+10,_z-31.
for i in range(9):   # 4.2 m deep bays on both sides of the lane
    x=_px+3.2+i*4.0
    for z0,z1 in((_pz+.4,_pz+5.6),(_z-9.8-5.6,_z-9.8-.4)):
        y=LEVEL+.012;P=np.array([[x-.06,y,z0],[x+.06,y,z0],[x+.06,y,z1],[x-.06,y,z1]])[::-1];W_('white',P,[[0,1.,0]]*4,[[0,1,2],[0,2,3]])
CARS=[('car_classic','#a3211f'),('car_suv','#33533f'),('car_hatch','#6fa3b5'),('car_sedan','#f3f2ee'),('car_minivan','#8d9196')];_cat={i['id'] for i in json.load(open('site/catalog.json'))};CARS=[c for c in CARS if c[0] in _cat]
for i,(id,t) in enumerate(CARS):PARKED.append([id,[round(_px+5.2+i*8.0,3) if i<4 else round(_px+9.2,3),round(LEVEL+.02,3),round(_pz+3.1 if i<4 else _z-9.8-3.1,3)],0. if i<4 else round(pi,4),t])
# boats for anyone to take out: at the dock in the harbor and at the float beside the pier (the game sets each one down in the water)
BOATS=[('wb_can',59.10,128.3,0.,None),('wb_skf',59.30,134.2,0.,None),('wb_dng',65.05,127.2,pi/2,None),('wb_ped',64.35,130.7,pi/2,None),('wb_row',65.05,134.2,pi/2,None),('wb_lau',-94.2,G_.ZP+10.55,-pi/2,None),('wb_jet',-98.5,G_.ZP+8.2,0.,None)]
PARKED+=[[id,[x,-.2 if x>0 else -.35,round(z,3)],round(a,4),t] for id,x,z,a,t in BOATS if id in _cat]
for i in range(8):
    for zz in(_pz+.75,_z-9.8-.75):box_('','stonec',1.7,.13,.16,(_px+5.2+i*4.0,LEVEL+.065,zz))
# ---------- the covered bus stop, made like the showroom: white roof, black frame, glass, cedar
_bx,_bz=BX_,BZ_;_by=LEVEL+.05;_f,_b=_bz-1.0,_bz+1.0;_w=2.75
box_('','roofw',2*_w+.9,.22,3.0,(_bx,_by+2.72,_bz-.15));box_('','cedars',2*_w+.8,.03,2.9,(_bx,_by+2.595,_bz-.15))
for z in(_bz-1.67,_bz+1.37):box_('','black',2*_w+.98,.30,.06,(_bx,_by+2.71,z))
for q in(-1,1):box_('','black',.06,.30,3.0,(_bx+q*(_w+.47),_by+2.71,_bz-.15))
for x in(-_w,-_w/3,_w/3,_w):box_('','black',.08,2.58,.08,(_bx+x,_by+1.29,_b))
for q in(-1,1):box_('','black',.08,2.58,.08,(_bx+q*_w,_by+1.29,_f))
for y in(.10,2.50):
    box_('','black',2*_w,.05,.05,(_bx,_by+y,_b))
    for q in(-1,1):box_('','black',.05,.05,2.0,(_bx+q*_w,_by+y,_bz))
for a,b in((-_w,-_w/3),(-_w/3,_w/3),(_w/3,_w)):pane(np.array([[_bx+a+.04,_by+2.48,_b],[_bx+a+.04,_by+.12,_b],[_bx+b-.04,_by+.12,_b],[_bx+b-.04,_by+2.48,_b]],float),None,'clearp',.5)
for q in(-1,1):pane(np.array([[_bx+q*_w,_by+2.48,_f+.04],[_bx+q*_w,_by+.12,_f+.04],[_bx+q*_w,_by+.12,_b-.04],[_bx+q*_w,_by+2.48,_b-.04]],float),None,'clearp',.5)
box_('','cedarc',3.3,.06,.46,(_bx-.55,_by+.46,_b-.42));box_('','cedarc',3.3,.32,.04,(_bx-.55,_by+.78,_b-.17))
for q in(-1.45,0,1.45):box_('','black',.06,.43,.42,(_bx-.55+q,_by+.215,_b-.42));box_('','black',.04,.55,.04,(_bx-.55+q,_by+.66,_b-.14))
box_('','black',1.02,1.42,.05,(_bx+1.86,_by+1.55,_b-.08));box_('','white',.94,1.34,.03,(_bx+1.86,_by+1.55,_b-.10))   # the map of the lines
for m,pts in(('mred',((-.36,.42),(.10,.42),(.10,-.10),(.36,-.10))),('mgreen',((-.36,-.38),(-.12,-.38),(-.12,.18),(.36,.18))),('black',((-.36,.05),(.36,.05)))):
    for (a,c),(b,d) in zip(pts[:-1],pts[1:]):box_('',m,abs(b-a)+.025,abs(d-c)+.025,.012,(_bx+1.86-(a+b)/2,_by+1.55+(c+d)/2,_b-.12))
box_('','lampg',3.4,.03,.10,(_bx,_by+2.57,_bz));BUSL=[_bx,_by+2.4,_bz,1.1,1,'']
cyl('black',[(_bx+3.05,_by,_f+.1,.035),(_bx+3.05,_by+2.75,_f+.1,.035)],10,local=False,h='');box_('','black',.62,.62,.05,(_bx+3.05,_by+2.45,_f+.1))
for z in(-.03,.03):   # a little picture of a bus on both sides of the sign
    box_('','white',.44,.27,.012,(_bx+3.05,_by+2.48,_f+.1+z))
    for e in(-.14,0,.14):box_('','black',.11,.10,.016,(_bx+3.05+e,_by+2.53,_f+.1+z))
    for e in(-.13,.13):box_('','white',.08,.08,.012,(_bx+3.05+e,_by+2.33,_f+.1+z))
cyl('black',[(_bx-3.15,_by,_b-.35,.21),(_bx-3.15,_by+.80,_b-.35,.23)],14,local=False,h='');cyl('cedarc',[(_bx-3.15,_by+.80,_b-.35,.25),(_bx-3.15,_by+.86,_b-.35,.25)],14,local=False,h='')
SOL+=[['r',0,0,0,_bx-_w,_bx+_w,_b-.06,_b+.06,-1,2.6],*[['r',0,0,0,_bx+q*_w-.06,_bx+q*_w+.06,_f-.05,_b,-1,2.6] for q in(-1,1)],['r',0,0,0,_bx-2.2,_bx+1.1,_b-.66,_b-.1,-1,.5],['c',_bx+3.05,_f+.1,.12],['c',_bx-3.15,_b-.35,.26]]
_hz=G_.ZH   # the bay on the road where the bus stops
for x0,x1,z0,z1 in((-6.5,6.5,.75,.87),(-6.5,6.5,3.45,3.57),(-6.5,-6.38,.75,3.57),(6.38,6.5,.75,3.57)):
    P=np.array([[_bx+x0,yat(_bx+x0,_hz+z0)+.012,_hz+z0],[_bx+x1,yat(_bx+x1,_hz+z0)+.012,_hz+z0],[_bx+x1,yat(_bx+x1,_hz+z1)+.012,_hz+z1],[_bx+x0,yat(_bx+x0,_hz+z1)+.012,_hz+z1]])[::-1];W_('white',P,[[0,1.,0]]*4,[[0,1,2],[0,2,3]])
# ---------- the public pier
FY=-.35+.40;FX0,FX1=-97.6,-88.4;FZ0=G_.ZP+7.06;FZ1=FZ0+2.2;FGX=-93.   # the float for small boats beside the pier
PIER=(*G_.PIERX,G_.ZP,7.,G_.PIERY)   # wide and level: a truck can drive out, turn and unload
BERTH=dict(D1=(1,-75.30,-73.90),D2=(-1,-72.70,-71.30),D3=(-1,-104.30,-102.90));GATES={};SOLP=[]
_pl=PIER[1]-PIER[0]+.6;_pc=(PIER[0]+PIER[1]+.6)/2
for i in range(24):   # slabs of concrete, with a joint between
    w=_pl/24;box_('','stonec',w-.025,.20,2*4.6,(PIER[0]+w*(i+.5),PIER[4]-.13,PIER[2]));rect('stoneb',(PIER[0]+w*i+.012,PIER[4],PIER[2]-4.6),(1,0,0),(0,0,1),w-.024,9.2,(0,1,0),step=.22)
for q in(-1,1):   # and a walk of planks along both sides
    for i in range(int(_pl/.30)):box_('','cedarc',.285,.06,2.28,(PIER[0]+.15+.30*i,PIER[4]-.03,PIER[2]+q*(4.6+1.16)))
    box_('','stonec',_pl,.30,.30,(_pc,PIER[4]-.21,PIER[2]+q*4.75));box_('','cedarc',_pl,.34,.12,(_pc,PIER[4]-.17,PIER[2]+q*(PIER[3]-.02)))
for x in np.arange(PIER[0]+2.4,-46,4.8):   # heavy piles under it
    box_('','stonec',.5,.35,2*PIER[3]-.5,(x,PIER[4]-.50,PIER[2]))
    for z in(-5.2,0,5.2):cyl('stonec',[(x,-4,PIER[2]+z,.24),(x,PIER[4]-.5,PIER[2]+z,.24)],8,local=False,h='')
for x in np.arange(PIER[0]+.2,PIER[1],2.4):
    for q in(-1,1):t_=x<-44;cyl('palmt',[(x,-3,PIER[2]+q*(PIER[3]+.05),.10),(x,PIER[4]+(.95 if t_ else -.02),PIER[2]+q*(PIER[3]+.05),.10)],9,local=False,h='')
for q in(-1,1):
    z_=PIER[2]+q*(PIER[3]+.05);g_=sorted([(a,b,'lot'+k) for k,(s_,a,b) in BERTH.items() if s_==q]+([(FGX-.75,FGX+.75,None)] if q==1 else []));e_=[PIER[0]+.2]+[v for a,b,_ in g_ for v in(a,b)]+[-44.]
    for a,b,h_ in [(e_[i],e_[i+1],'') for i in range(0,len(e_),2)]+[g for g in g_ if g[2]]:
        for y in(.50,.90):box_(h_,'cedarc',b-a-(.06 if h_ else 0),.07,.045,((a+b)/2,PIER[4]+y,z_))
        if h_:[box_(h_,'cedarc',.07,.62,.05,(x,PIER[4]+.62,z_)) for x in(a+.09,b-.09)];box_(h_,'black',.10,.05,.08,(b-.02,PIER[4]+.72,z_));GATES[h_[3:]]=[['r',0,0,0,round(a,2),round(b,2),round(z_-.05,2),round(z_+.05,2),-1,1.3]]
        else:SOLP.append(['r',0,0,0,round(a,2),round(b,2),round(z_-.05,2),round(z_+.05,2),-1,1.3])
    for a,b,_ in g_:[cyl('palmt',[(x,-3,z_,.10),(x,PIER[4]+.95,z_,.10)],9,local=False,h='') for x in(a,b)]
dock(FX0,FX1,FZ0,FZ1,FY,'x')
for x in(FX0+.2,(FX0+FX1)/2-2.,(FX0+FX1)/2+2.,FX1-.2):pile(x,FZ1+.09,FY+.7)
for i in range(1):box_('','cedarc',1.5,.05,.34,(FGX,(PIER[4]+FY)/2,FZ0+.15));FLR.append([0,0,0,FGX-.75,FGX+.75,round(FZ0-.06,3),round(FZ0+.32,3),round((PIER[4]+FY)/2,3),round((PIER[4]+FY)/2,3)])
for y in(.9,.5):box_('','cedarc',.045,.07,PIER[3]*2,(PIER[0]+.2,PIER[4]+y,PIER[2]))
for z in np.arange(-PIER[3]+2.3,PIER[3]-1,2.3):cyl('palmt',[(PIER[0]+.2,PIER[4]-.3,PIER[2]+z,.08),(PIER[0]+.2,PIER[4]+.95,PIER[2]+z,.08)],9,local=False,h='')
rsol=lambda x0,x1,z0,z1,h=1.6:SOL.append(['r',0,0,0,round(x0,2),round(x1,2),round(PIER[2]+z0,2),round(PIER[2]+z1,2),-1,h])
for x in np.arange(-128,-46,9.):   # bollards for the lines, and lamps
    for q in(-1,1):
        if any(s_==q and a-1.<x<b+1. for s_,a,b in BERTH.values()) or q==1 and abs(x-FGX)<1.5:continue
        cyl('black',[(x,PIER[4],PIER[2]+q*6.35,.16),(x,PIER[4]+.34,PIER[2]+q*6.35,.13),(x,PIER[4]+.36,PIER[2]+q*6.35,.21),(x,PIER[4]+.46,PIER[2]+q*6.35,.19)],12,local=False,h='');SOL.append(['c',round(float(x),2),round(PIER[2]+q*6.35,2),.22])
# where things are unloaded: a small crane, a stack of crates, sacks on pallets
_y,_z0=PIER[4],PIER[2];_cx=-121.;_cz=_z0+4.5
box_('','stonec',1.5,.28,1.5,(_cx,_y+.14,_cz));cyl('mgreen',[(_cx,_y+.28,_cz,.24),(_cx,_y+4.6,_cz,.17)],14,local=False,h='');box_('','mgreen',.62,.70,.62,(_cx,_y+4.4,_cz))
box_('','mgreen',.20,.26,5.4,(_cx,_y+4.85,_cz+1.2));cyl('black',[(_cx,_y+5.9,_cz,.05),(_cx,_y+4.9,_cz,.05)],8,local=False,h='')
for e in(-1.4,3.8):cyl('black',[(_cx,_y+5.85,_cz,.018),(_cx,_y+4.98,_cz+e,.018)],6,local=False,h='')
box_('','stonec',.62,.55,.50,(_cx,_y+4.62,_cz-1.35));cyl('black',[(_cx,_y+4.72,_cz+3.5,.014),(_cx,_y+2.5,_cz+3.5,.014)],6,local=False,h='');box_('','black',.16,.26,.10,(_cx,_y+2.4,_cz+3.5));rsol(_cx-.8,_cx+.8,3.7,5.3)
def crate(x,z,y,w,h,d,m='cedarc'):
    box_('',m,w-.06,h-.06,d-.06,(x,y+h/2,z))
    for a in(-1,1):
        for b in(-1,1):box_('','cedars',.09,h,.09,(x+a*(w/2-.04),y+h/2,z+b*(d/2-.04)))
        for b in(.05,h-.05):box_('','cedars',w,.09,.05,(x,y+b,z+a*(d/2-.02)));box_('','cedars',.05,.09,d,(x+a*(w/2-.02),y+b,z))
for x,z,y,w,h,d in((-127.2,4.9,.12,1.2,1.0,1.1),(-125.8,4.8,.12,1.1,.9,1.1),(-127.0,4.9,1.12,1.0,.8,.9),(-125.9,-5.0,.12,1.3,1.1,1.2)):crate(x,_z0+z,_y+y,w,h,d)
for x,z in((-127.2,4.9),(-125.8,4.8),(-125.9,-5.0),(-124.1,-5.0)):   # on pallets
    for q in(-.45,0,.45):box_('','cedars',.09,.08,1.15,(x+q,_y+.04,_z0+z))
    for q in range(6):box_('','cedars',1.2,.03,.13,(x,_y+.10,_z0+z-.5+q*.2))
for l in range(3):
    for q in range(2):box_('','roofw',1.02,.20,.46,(-124.1,_y+.23+l*.20,_z0-5.24+q*.48))
rsol(-127.9,-125.2,4.2,5.6);rsol(-126.6,-123.4,-5.7,-4.3)
FLR.append([0,0,0,PIER[0]+.3,PIER[1]+.6,PIER[2]-PIER[3],PIER[2]+PIER[3],PIER[4],PIER[4]]);SOL+=SOLP+[['r',0,0,0,PIER[0],PIER[0]+.3,PIER[2]-7.1,PIER[2]+7.1,-1,1.3]]
# ---------- things made once and set down many times
PRO={};PIT_=[]   # name -> (where it is made, how wide); far away from the town, each on its own bit of ground
_s2=open('trail.py').read().split("TW=1.25")[0];exec(compile(_s2,'trail.py(plants)','exec'));borrow('spruce') if 0 else None
borrow('grassy') if 0 else None
import ast as _a2;_n=[n.name for n in _a2.parse(open('street_lot.py').read()).body if isinstance(n,_a2.FunctionDef)]
def proto(k,f):
    global SOL
    keep=SOL;SOL=[];n={q:len(v) for q,v in VT.items()};x=3000.+120*len(PRO);f(x,3000.)
    for q in list(VT):
        v=VT[q];i=n.get(q,0)
        if len(v)>i:
            VT.setdefault(('p_'+k,'',q[2]),[]).extend(v[i:]);PV.setdefault(('p_'+k,'',q[2]),[]).extend(PV[q][i:]);del v[i:];del PV[q][i:]
            if not v:del VT[q];del PV[q]
    PRO[k]=dict(x=x,z=3000.,r=max([s[3] for s in SOL if s[0]=='c'],default=0.));SOL=keep
rnd=np.random.default_rng(21)
def shrub(x,z,m='leafB',r=.8):leaves(m,(x,r*.7,z),(r,r*.8,r),70,.20,h='')
def clump(x,z):[flower(x+rnd.uniform(-.7,.7),z+rnd.uniform(-.7,.7),rnd.uniform(.25,.5),('flowY','flowW','flowP')[i%3],.045) for i in range(16)]
def lampp(x,z):
    cyl('black',[(x,0,z,.11),(x,.5,z,.10),(x,.55,z,.055),(x,3.3,z,.045)],10,local=False,h='')
    for a in((.34,.04,.34,3.34),(.40,.06,.40,3.79),(.2,.10,.2,3.87)):B('black',*a[:3],(x,a[3],z))
    B('lampg',.24,.40,.24,(x,3.56,z));SOL.append(['c',x,z,.2])
def signp(x,z):   # it looks toward +z: the road
    B('white',.10,1.75,.10,(x-.45,.87,z));B('white',1.15,.08,.08,(x+.05,1.62,z));B('white',.92,.62,.05,(x+.08,1.18,z));B('mgreen',.80,.50,.056,(x+.08,1.18,z));B('cedarc',.16,.03,.16,(x-.45,1.76,z))
def barr(x,z):   # a white wooden barrier across the road, where it is not built any farther yet
    for q in(-1,1):
        for e in(-3.4,-.3) if q<0 else(.3,3.4):B('white',.09,1.05,.09,(x+e,.52,z))
        for y in(.45,.85):B('white',3.2,.18,.04,(x+q*1.85,y,z+.06));[B('mred',.30,.182,.044,(x+q*1.85+w,y,z+.06)) for w in(-1.2,-.6,0,.6,1.2)]
for k,f in dict(lf1=lambda x,z:tree(x,z,9.6,'leafA',1.2),lf2=lambda x,z:tree(x,z,7.6,'leafB',1.),lf3=lambda x,z:tree(x,z,6.6,'leafP',1.),pn1=lambda x,z:pine(x,z,11.),pn2=lambda x,z:pine(x,z,7.6),br1=lambda x,z:birch(x,z,8.),pl1=lambda x,z:palm(x,z,7.2,(-1.2,.2)),pl2=lambda x,z:palm(x,z,6.0,(-.7,-.3)),bs1=lambda x,z:shrub(x,z,'leafB',.8),bs2=lambda x,z:shrub(x,z,'leafG',.62),dn=lambda x,z:[tuft(x+dx,z+dz,0,1.1) for dx,dz in((0,0),(.5,.3),(-.4,.45))],fl=clump,rk1=lambda x,z:rock(x,z,.75),rk2=lambda x,z:rock(x,z,.42),lamp=lampp,sign=signp,barr=barr).items():proto(k,f)
PLACE={k:[] for k in PRO}   # x, y, z, turn, size, whose

def setd(k,x,z,a=0.,s=1.,who='',y=None):
    PLACE[k].append([round(float(x),2),round(yat(x,z) if y is None else float(y),2),round(float(z),2),round(float(a),3),round(float(s),3),who])
    if PRO[k]['r']:SOL.append(['c',round(float(x),2),round(float(z),2),round(PRO[k]['r']*s,2)]+([who] if who else []))
# where trees may stand
bad=unary_union([corU.buffer(1.),Point(61.6,140).buffer(4.5),*[g_.buffer(4.5) for g_ in G_.WZONE.values()],lotsU.buffer(1.7),TRL.buffer(1.3),BANK.buffer(.6),SHOWG.buffer(3.5),box(G_.X0,G_.Z_0,-37.,G_.Z_1)]);shapely.prepare(bad);cy=unary_union([lotsU,corU]);noise=lambda x,z:sin(x*.043+1.3)*sin(z*.037+.4)+.6*sin(x*.097+z*.061)+.4*sin(z*.13-x*.05);got=[];CELL={}
def room_(x,z,d):
    i,j=int(x//8),int(z//8)
    return all((x-a)**2+(z-b)**2>max(d,e)**2 for u in(-1,0,1) for v in(-1,0,1) for a,b,e in CELL.get((i+u,j+v),()))
def take(x,z,d):CELL.setdefault((int(x//8),int(z//8)),[]).append((x,z,d))
r_=np.random.default_rng(5);TREES_=('lf1','lf2','lf3','pn1','pn2','br1','pl1','pl2');cnt2=[0,0];SHAD=unary_union([l_ for l_ in LOTG.values()]).buffer(2.4);shapely.prepare(SHAD)
for _ in range(60000):
    x,z=r_.uniform(-33,504),r_.uniform(-322,406);far_=x>352 or z<-262 or z>172;n=noise(x,z)
    if cnt2[far_]>=(250,265)[far_]:continue
    if not far_ and n<-.1 and r_.random()>.30:continue
    if far_ and n<-.4 and r_.random()>.25:continue
    q=Point(x,z);d=5.2 if n>.6 else 7.0
    if bad.intersects(q) or SHAD.intersects(q) or not room_(x,z,d):continue
    e=x+.25*z;up=yat(x,z);k=r_.random()
    kind='pl1' if x<-14 and k<.6 else 'pl2' if x<-14 else ('pn1' if k<.45 else 'pn2') if up>13 and noise(z,x)>-.1 or up>22 else 'br1' if noise(x*.7+40,z*.7)>.7 else ('lf1','lf2','lf3')[0 if k<.5 else 1 if k<.88 else 2]
    setd(kind,x,z,r_.uniform(-.55,.55),r_.uniform(.82,1.18));take(x,z,d);cnt2[far_]+=1
for _ in range(9000):   # bushes, flowers, stones in the meadows
    x,z=r_.uniform(-33,490),r_.uniform(-300,380);q=Point(x,z);k=('bs1','bs2','fl','bs1','rk2','rk1')[int(r_.integers(6))]
    if noise(z,x)<.35 or bad.intersects(q) or not room_(x,z,2.6):continue
    setd(k,x,z,r_.uniform(-3,3) if k[0]=='r' else r_.uniform(-.5,.5),r_.uniform(.7,1.25));take(x,z,1.6)
    if sum(len(PLACE[k]) for k in('bs1','bs2','fl','rk1','rk2'))>=420:break
Lr=G_.RL;_T=np.gradient(Lr[:,:2],axis=0);_T/=np.linalg.norm(_T,axis=1,keepdims=True)
_lb=[(p.x,p.y) for g_ in [RIV.buffer(.75).boundary] for q in getattr(g_,'geoms',[g_]) for t in np.arange(0,q.length,3.2) for p in [q.interpolate(t)]]
for x,z in _lb:   # stones and grasses along the river and the harbor
    if r_.random()<.62:
        x,z=x+r_.uniform(-.55,.55),z+r_.uniform(-.55,.55)
        if x<-28 or x>500 or abs(x-61.6)<1.9 and 120<z<146 or decks.buffer(1.).intersects(Point(x,z)) or any(g_.distance(Point(x,z))<.55 for g_ in G_.WZONE.values()) or SHAD.intersects(Point(x,z)):continue
        k=('rk2','dn','rk2','rk1','dn')[int(r_.integers(5))];setd(k,x,z,r_.uniform(-3,3),r_.uniform(.6,1.1))
for z in np.arange(-320,404,3.4):   # dune grass where the lawn ends
    x=gxs(z)-r_.uniform(-.4,2.4)
    if r_.random()<.7 and not TRL.buffer(.6).intersects(Point(x,z)) and not BANK.buffer(2).intersects(Point(x,z)) and abs(z-PIER[2])>PIER[3]+.8:setd('dn',x,z,r_.uniform(-.5,.5),r_.uniform(.7,1.2))
# lamps, signs and barriers
LAMPS=[]
def lampat(who,P,i,q):
    T=P[min(i+1,len(P)-1)]-P[max(i-1,0)];T=T/np.linalg.norm(T);x,z=P[i]+np.array([-T[1],T[0]])*q*4.65
    for w in range(9):   # off the driveways
        if not any(g.buffer(.5).intersects(Point(x,z)) for L in openG.values() for g in L) and not TRL.buffer(.4).intersects(Point(x,z)):break
        x,z=x+T[0]*.7,z+T[1]*.7
    on_=next((d for d in DECKS if d['g'].buffer(.5).contains(Point(x,z))),None)
    if on_:return
    setd('lamp',x,z,0.,1.,who);LAMPS.append([round(float(x),2),round(yat(x,z)+3.56,2),round(float(z),2),1.5,1,who])
_q=1;LAMPS.append(BUSL)
for k,u in UNITS.items():
    if u['k']=='open':continue
    if u['k']=='node':
        a=u['L'][0];c=a[0];d=[L[min(len(L)-1,18)]-c for L in u['L']]
        for j,L in enumerate(u['L'][:2]):lampat(k,L,min(len(L)-1,20),(-1,1)[j])
        continue
    P=u['L'][0];n=len(P)
    for f_ in((.5,) if n<100 else (.12,.5,.88) if n>170 else(.25,.75)):lampat(k,P,int(f_*(n-1)),_q);_q=-_q
for x in np.arange(-126,-46,19.5):
    for q in(-1,1):setd('lamp',x+(q>0)*9.75,PIER[2]+q*5.0,y=PIER[4]);LAMPS.append([round(float(x+(q>0)*9.75),2),round(PIER[4]+3.56,2),round(PIER[2]+q*5.,2),1.5,1,''])
for x in(-7.4,7.4):setd('lamp',_x+x,_z-9.9);LAMPS.append([_x+x,round(LEVEL+3.56,2),_z-9.9,1.5,1,''])
for l in lots:
    if l['t'] in 'XK':zs=5.4
    elif l['t']=='W':zs=4.
    else:zs=l['s']*2.07
    c_,s_=cos(l['a']),sin(l['a']);X=l['s']*8.6;x,z=l['x']+X*c_+zs*s_,l['z']-X*s_+zs*c_;setd('sign',x,z,l['a']-l['s']*pi/2,1.,('row' if l['t']=='R' else 'lot')+l['id'],l['y'])
for a,b,p,d in EDGES:
    for w,q in((a,-1),(b,1)):   # it stands just inside the piece that is there, seen from it
        d_=np.array(d)/np.linalg.norm(d);c=np.array(p)+d_*q*.5;setd('barr',c[0],c[1],float(np.arctan2(d_[0]*q,d_[1]*q)),1.,f'{a}|{b}|{w}')
FLT={};MOVED=0
def copies():   # every tree and bush where it stands, for the shade it throws; and a bit of ground under the ones that are only patterns
    out=[]
    for k,p in PRO.items():
        x,z=p['x'],p['z'];out.append(np.array([[[x-9,0,z-9],[x-9,0,z+9],[x+9,0,z+9]],[[x-9,0,z-9],[x+9,0,z+9],[x+9,0,z-9]]],float))
        if k in('lamp','sign','barr','fl','dn'):continue
        G=[]
        for (h,_,m),L in VT.items():
            if h=='p_'+k:
                for P,N,F,t in L:
                    V=P[F]
                    if m.startswith('leaf'):c=np.repeat((V[0::2,0]+V[0::2,2])/2,2,0)[:,None];V=c+(V-c)*.74
                    G.append(V)
        G=np.concatenate(G)-[x,0,z]
        for x_,y_,z_,a,s,_ in PLACE[k]:out.append((G*s)@rot(a*180/pi).T+[x_,y_,z_])
    return out
