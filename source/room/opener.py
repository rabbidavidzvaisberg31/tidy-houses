"""Makes the open version of a cabinet out of the closed one: finds the doors and drawer fronts by their handles, cuts the body open behind
them, puts an inside with a shelf (or a drawer box) there and swings or pulls the fronts out."""
import numpy as np
from math import pi
from make import M,box,smooth
def comps(P,F):   # the separate pieces of a mesh
    k=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();n=k.max()+1;r=np.arange(n)
    def f(a):
        while r[a]!=a:r[a]=r[r[a]];a=r[a]
        return a
    for t in k[F]:
        a=f(t[0])
        for b in t[1:]:
            b=f(b)
            if a!=b:r[b]=a
    c=np.array([f(q) for q in range(n)])[k];return [np.nonzero(c==u)[0] for u in np.unique(c)]
class Pc:   # one piece of the thing
    def __init__(s,mat,P,F,U,C,N):
        s.mat=mat;s.P=P;s.F=F;s.U=U;s.C=C;s.N=N;s.lo=P.min(0);s.hi=P.max(0);s.sz=s.hi-s.lo;s.c=(s.lo+s.hi)/2;s.g=None
def pieces(m):
    out=[]
    for mat,l in m.p.items():
        for P,F,U,C,N in l:
            F=np.asarray(F)
            if not len(F):continue
            if N is None:N=smooth(P,F)
            for v in comps(P,F):
                ix=np.full(len(P),-1);ix[v]=np.arange(len(v));f=F[ix[F[:,0]]>=0]
                if len(f):out.append(Pc(mat,P[v],ix[f],U[v],np.asarray(C)[v],N[v]))
    return out
HM={'brass','steel','black','copper','nickel','bronze','iron','gold','chrome','lampg'}
def fronts(L,lo,hi):
    """[(panel piece, [handles])]"""
    D=hi-lo;zf=hi[2];H=[];T=[]
    for p in L:
        w,h,d=p.sz
        if w>=.09 and h>=.05 and d<=.075 and w*h>.008 and p.hi[2]>lo[2]+D[2]*.5 and p.mat not in('mirror',) and w<D[0]*1.02 and h<=1.95:T.append(p)
        if max(w,h)<=.75 and min(w,h)<.12 and w*h<.02 and p.hi[2]>lo[2]+D[2]*.6 and d<.12:H.append(p)
    R={}
    for h in H:
        b=None
        for t in T:
            if t is h or t.sz[0]*t.sz[1]<3*h.sz[0]*h.sz[1]:continue
            if t.lo[0]-.001<=h.c[0]<=t.hi[0]+.001 and t.lo[1]-.001<=h.c[1]<=t.hi[1]+.001 and h.hi[2]>t.hi[2]+.006 and h.lo[2]<t.hi[2]+.05 and h.lo[2]>t.lo[2]-.03:
                if h.mat==t.mat and h.mat not in HM and max(h.sz[:2])>.07:continue   # a molding, not a handle
                if b is None or t.hi[2]>b.hi[2]+.004 or abs(t.hi[2]-b.hi[2])<=.004 and t.sz[0]*t.sz[1]>b.sz[0]*b.sz[1]:b=t
        if b is not None:R.setdefault(id(b),(b,[]))[1].append(h)
    FR=list(R.values());out=[];into=lambda a,b:a.lo[0]>=b.lo[0]-.003 and a.hi[0]<=b.hi[0]+.003 and a.lo[1]>=b.lo[1]-.003 and a.hi[1]<=b.hi[1]+.003;ar=lambda q:q.sz[0]*q.sz[1]
    for p,h in FR:   # a carved field or a tile on a front: the whole front moves
        o=[t for t in T if t is not p and into(p,t) and ar(t)>ar(p)*1.05 and t.hi[2]>p.hi[2]-.05 and t.sz[2]>=.006 and not any(q is not p and into(q,t) and not into(q,p) and not into(p,q) and not (abs(q.c[1]-p.c[1])<.01 and abs(q.sz[1]-p.sz[1])<.01 and abs(q.sz[0]-p.sz[0])<.01 and ar(t)>4*ar(p) and t.sz[0]>1.5*t.sz[1]) for q,_ in FR) and ar(t)<.72*D[0]*D[1]]
        q=max(o,key=ar) if o else p;e=next((x for x in out if x[0] is q),None)
        if e:e[1].extend(h)
        else:out.append((q,h))
    return out
HOTM={'glow','glass','clear','mirror','water','leafm','petal'}
def cutbox(p,b,want):   # what of a piece lies outside the box b=[x0,x1,y0,y1,z0,z1]; want(normal) says which faces may be cut
    V=np.concatenate([p.P,p.N,p.U,p.C],1);keep=[];out=[];P=p.P;F=p.F
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;T=P[F];lo=T.min(1);hi=T.max(1)
    hit=want(n)&np.all([hi[:,k]>b[2*k]+1e-5 for k in range(3)],0)&np.all([lo[:,k]<b[2*k+1]-1e-5 for k in range(3)],0)
    if not hit.any():return p
    for f in F[hit]:
        poly=V[f]
        for k in range(3):
            for s,c in((1,b[2*k]),(-1,b[2*k+1])):
                d=s*(poly[:,k]-c)   # inside where d>0
                if (d>=-1e-7).all():continue
                A=[];B=[]
                for i in range(len(poly)):
                    a,q=poly[i],poly[(i+1)%len(poly)];da,dq=d[i],d[(i+1)%len(poly)]
                    (A if da>0 else B).append(a)
                    if da==0:A.append(a)
                    if da*dq<0:x=a+(q-a)*(da/(da-dq));A.append(x);B.append(x)
                if len(B)>2:out.append(np.array(B))
                if len(A)<3:poly=None;break
                poly=np.array(A)
            if poly is None:break
    vs=[V];fs=[F[~hit]];o=len(V)
    for q in out:
        vs.append(q);fs.append(np.array([[o,o+i,o+i+1] for i in range(1,len(q)-1)]));o+=len(q)
    V=np.concatenate(vs);F=np.concatenate(fs)
    if not len(F):return None
    u,ix=np.unique(F,return_inverse=True);V=V[u];return Pc(p.mat,V[:,:3],ix.reshape(-1,3),V[:,6:8],V[:,8:],V[:,3:6])
def quad(m,mat,o,u,v,C,n=6):   # a sheet seen from the side its normal u x v looks to
    o,u,v=map(lambda a:np.array(a,float),(o,u,v));t=np.linspace(0,1,n+1);A,B=np.meshgrid(t,t);P=o+A.reshape(-1,1)*u+B.reshape(-1,1)*v;g=np.arange((n+1)**2).reshape(n+1,n+1);q=np.stack([g[:-1,:-1],g[:-1,1:],g[1:,1:],g[1:,:-1]],-1).reshape(-1,4)
    N=np.cross(u,v);N/=np.linalg.norm(N);m.add(mat,P,np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]),np.c_[A.ravel()*np.linalg.norm(u),B.ravel()*np.linalg.norm(v)],C,np.tile(N,(len(P),1)))
def slab(m,mat,x0,x1,y0,y1,z0,z1,C,r=.002):
    P,F,U=box(x1-x0,y1-y0,z1-z0,r=min(r,(y1-y0)*.4,(x1-x0)*.4,(z1-z0)*.4));m.add(mat,P+[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],F,U,C)
def turn(p,x,z,a):   # swing a piece round an upright line
    c,s=np.cos(a),np.sin(a);R=np.array([[c,0,s],[0,1,0],[-s,0,c]]);o=np.array([x,0,z]);return Pc(p.mat,(p.P-o)@R.T+o,p.F,p.U,p.C,p.N@R.T)
def tip(p,y,z,a):   # let a flap down round a level line
    c,s=np.cos(a),np.sin(a);R=np.array([[1,0,0],[0,c,-s],[0,s,c]]);o=np.array([0,y,z]);return Pc(p.mat,(p.P-o)@R.T+o,p.F,p.U,p.C,p.N@R.T)
def back(a):return a
def plan(L,lo,hi,name=''):
    """what opens and how: rows dict(p panel, h handles, b [x0,x1,y0,y1], k 'door'|'drawer'|'flap', s side of the hinge)"""
    R=[];name=name.lower();wet=any(w in name for w in('washer','dryer','washing')) and 'dish' not in name;hot=any(w in name for w in('oven','range','stove','dishwasher','cooker','hearth'));cold=any(w in name for w in('fridge','refrig','icebox','wardrobe','armoire','locker','cupboard','pantry'))
    FR=fronts(L,lo,hi)
    for p,h in FR:
        b=[p.lo[0],p.hi[0],p.lo[1],p.hi[1]];w,t=b[1]-b[0],b[3]-b[2]
        pl=sorted([q for q in L if q.mat==p.mat and abs(q.lo[1]-p.lo[1])<.02 and abs(q.hi[1]-p.hi[1])<.02 and q.sz[2]<.075 and abs(q.hi[2]-p.hi[2])<.02 and .6<q.sz[0]/p.sz[0]<1.7],key=lambda q:q.c[0])
        if p.sz[0]<.2 and t>2*p.sz[0] and len(pl)>3:   # boards side by side: the door is the run of them up to the wider gap, or halfway to the next handle
            i=pl.index(p);gp=[b_.lo[0]-a_.hi[0] for a_,b_ in zip(pl,pl[1:])];mg=max(np.median(gp),0)+.004;ot=[pl.index(q) for q,_ in FR if q in pl and q is not p];a=c=i
            while a>0 and gp[a-1]<mg and a-1 not in ot:a-=1
            while c<len(pl)-1 and gp[c]<mg and c+1 not in ot:c+=1
            if a==c:continue
            b=[pl[a].lo[0],pl[c].hi[0],b[2],b[3]];w=b[1]-b[0]
        elif p.sz[0]<.13 and t>3.2*p.sz[0]:   # the handle sits on the upright of a framed door: the door goes on to the other upright
            o=[q for q in L if q is not p and q.mat==p.mat and abs(q.lo[1]-p.lo[1])<.03 and abs(q.hi[1]-p.hi[1])<.03 and q.sz[0]<.13 and abs(q.hi[2]-p.hi[2])<.012 and .1<abs(q.c[0]-p.c[0])<.95]
            r=[q for q in L if q is not p and q.hi[2]>p.lo[2]-.01 and q.lo[2]<p.hi[2]+.01 and q.sz[2]<.06 and q.sz[0]>.1 and q.lo[1]>=p.lo[1]-.01 and q.hi[1]<=p.hi[1]+.01 and (abs(q.lo[0]-p.hi[0])<.03 or abs(q.hi[0]-p.lo[0])<.03)]
            if not r:continue
            s=1 if abs(max(r,key=lambda q:q.sz[0]*q.sz[1]).lo[0]-p.hi[0])<.03 else -1;o=[q for q in o if (q.c[0]-p.c[0])*s>0]
            if not o:continue
            q=min(o,key=lambda q:abs(q.c[0]-p.c[0]));b=[min(p.lo[0],q.lo[0]),max(p.hi[0],q.hi[0]),b[2],b[3]];w=b[1]-b[0]
        if (hot or wet) and (sum(abs(q.sz[0]-q.sz[1])<.02 and q.sz[0]<.09 for q in h)>2 and t<.4 or t<.2 and p.c[1]>lo[1]+.72*min(hi[1]-lo[1],.95) and w>.35):continue   # the panel with the knobs
        if w<.09 or t<.05 or w*t<.012 or w>1.7:continue
        if any(abs((r['b'][0]+r['b'][1]-b[0]-b[1])/2)<.02 and abs((r['b'][2]+r['b'][3]-b[2]-b[3])/2)<.02 for r in R):continue
        st=[q for q in h if q.sz[0]>1.6*q.sz[1] and q.sz[0]>.05 and (q.lo[0]<b[0]+.015 or q.hi[0]>b[1]-.015) and q.sz[0]<.75*w] if t>.75*w else [];sd=None   # strap hinges
        if st:
            sd=-1 if np.mean([q.c[0] for q in st])<(b[0]+b[1])/2 else 1;h=[q for q in h if q not in st] or st
        hx=np.mean([(q.c[0]-b[0])/w*2-1 for q in h]);hy=np.mean([(q.c[1]-b[2])/t*2-1 for q in h]);hw=max(q.sz[0] for q in h)
        if 'liding' in name and t>.25 and 'drawer' not in name:k='slide'
        elif hot and t>.16 and w>.2 and hw>.3*w and abs(hx)<.3:k='flap'
        elif abs(hx)<.3 and not(t>1.05*w and t>.45) and not(cold and t>.7):k='drawer' if t<.62 else 'door'
        elif abs(hx)>=.3 and t<.13 and w>.2:k='drawer'
        else:k='door'
        R.append(dict(p=p,h=h,b=b,k=k,s=sd or (-1 if hx>=0 else 1),z=p.lo[2]))
    inn=lambda r,q:q is not r and q['b'][0]<=r['b'][0]+.004 and q['b'][1]>=r['b'][1]-.004 and q['b'][2]<=r['b'][2]+.004 and q['b'][3]>=r['b'][3]-.004
    R=[q for q in R if sum(inn(r,q) for r in R)<2]
    D=[r for r in R if r['k']=='door']   # two doors side by side open away from each other
    for r in D:
        n=[q for q in D if abs(q['b'][2]-r['b'][2])<.02 and abs(q['b'][3]-r['b'][3])<.02 and abs((q['b'][1]-q['b'][0])-(r['b'][1]-r['b'][0]))<.03]
        if len(n)==2:n.sort(key=lambda q:q['b'][0]);n[0]['s'],n[1]['s']=-1,1
    if len(R)>14:R=[r for i,r in enumerate(R) if (i*7+3)%5==0]
    # a front that lies wholly inside another one is part of it
    return [r for r in R if not any(q is not r and q['b'][0]<=r['b'][0]+.004 and q['b'][1]>=r['b'][1]-.004 and q['b'][2]<=r['b'][2]+.004 and q['b'][3]>=r['b'][3]-.004 and (q['b'][1]-q['b'][0])*(q['b'][3]-q['b'][2])>1.02*(r['b'][1]-r['b'][0])*(r['b'][3]-r['b'][2]) for q in R)]
def lifted(L,lo,hi,y,o):   # a chest: the lid goes up
    y=y or min(p.lo[1] for p in L if p.sz[0]>.8*(hi[0]-lo[0]) and p.sz[2]>.7*(hi[2]-lo[2]) and p.lo[1]>lo[1]+.4*(hi[1]-lo[1]));big=9.;Q=[]
    for p in L:   # straps that run over the edge of the lid are parted there
        if p.lo[1]<y-.03 and p.hi[1]>y+.03 and p.mat not in HOTM and p.sz[1]>.1 and not(p.sz[0]>.7*(hi[0]-lo[0]) and p.sz[2]>.7*(hi[2]-lo[2]) and p.hi[1]<y+.06) and o.get('part',1):Q+=[q for q in(cutbox(p,[-big,big,y,big,-big,big],lambda n:n[:,2]>-2),cutbox(p,[-big,big,-big,y,-big,big],lambda n:n[:,2]>-2)) if q is not None]
        else:Q.append(p)
    L=Q;up=[p for p in L if p.lo[1]>y-.012 and p.sz[1]<.8*(hi[1]-lo[1])];ids={id(p) for p in up};body=[p for p in L if id(p) not in ids];out=M()
    big=max((p for p in body if p.mat not in HOTM),key=lambda p:p.sz[0]*p.sz[2]*max(p.sz[1],.01));e=o.get('wall',.028);a=[big.lo[0]+e,big.hi[0]-e,big.lo[1]+.03,big.hi[1],big.lo[2]+e,big.hi[2]-e];t=max(p.hi[1] for p in body if p.hi[1]<y+.03)
    a[3]=max(a[3],min(t,y+.01));solid=any(p.sz[0]>.6*(a[1]-a[0]) and p.sz[2]>.6*(a[5]-a[4]) and p.hi[1]>a[3]-.08 for p in body) or 'solid' in o
    if solid:
        body=[c for c in (cutbox(p,[a[0],a[1],a[2],a[3]+.03,a[4],a[5]],lambda n:n[:,2]>-2) if p.mat not in HOTM else p for p in body) if c is not None];C=np.median(big.C,0);mt=o.get('mat',big.mat);w,h,d=a[1]-a[0],a[3]-a[2],a[5]-a[4];x0,x1,y0,_,z0,z1=a
        for q,u_,v_ in(([x0,y0,z0],[w,0,0],[0,h,0]),([x0,y0,z1],[0,0,-d],[0,h,0]),([x1,y0,z0],[0,0,d],[0,h,0]),([x1,y0,z1],[-w,0,0],[0,h,0]),([x0,y0,z1],[w,0,0],[0,0,-d])):quad(out,mt,q,u_,v_,C)
    zh=min(p.lo[2] for p in up);an=o.get('ang',1.75)
    if solid and o.get('under',1):   # the lid's own underside, where the lid is only a shell
        g=max(up,key=lambda p:p.sz[0]*p.sz[2]);quad(U:=M(),g.mat,[g.lo[0]+.004,y+.001,g.lo[2]+.004],[g.sz[0]-.008,0,0],[0,0,g.sz[2]-.008],np.median(g.C,0));up=up+pieces(U)
    for p in body+[tip(p,y,zh,-an) for p in up]:out.p.setdefault(p.mat,[]).append((p.P,p.F,p.U,p.C,p.N))
    out.pull=[];out.sh=(lo,hi);out.rows=[('lid '+str(round(float(y),2)),1,[],solid)];return out
def port(L,lo,hi,name):   # a washing machine: the round door swings, a steel drum behind it
    c=max([p for p in L if abs(p.sz[0]-p.sz[1])<.02 and .26<p.sz[0]<.62 and p.hi[2]>hi[2]-.12 and p.sz[2]<.2],key=lambda p:p.sz[0]);x,y=c.c[:2];R=c.sz[0]/2;z=c.lo[2];G=[p for p in L if p.lo[2]>z-.02 and np.hypot(p.c[0]-x,p.c[1]-y)<R*1.02 and p.sz[0]<=2.02*R];ids={id(p) for p in G};body=[p for p in L if id(p) not in ids];out=M();k=R*.98;zf=max((p.hi[2] for p in body if p.lo[0]<x-k*.8 and p.hi[0]>x+k*.8 and p.lo[1]<y-k*.8 and p.hi[1]>y+k*.8),default=z);ri=R*.8
    big=max(body,key=lambda p:np.prod(p.sz));body=[q for q in (cutbox(p,[x-k,x+k,y-k,y+k,lo[2]+.05,zf+.01],lambda n:n[:,2]>-2) for p in body) if q is not None];n=48;t=np.linspace(0,2*pi,n+1);cs,sn=np.cos(t),np.sin(t);sq=1/np.maximum(abs(cs),abs(sn));C=np.median(big.C,0)
    def band(mt,A,B,C,N):
        P=np.concatenate([A,B]);i=np.arange(n);F=np.concatenate([np.c_[i,i+1,n+1+i+1],np.c_[i,n+1+i+1,n+1+i]]);g=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])
        if g@N[0]<0:F=F[:,::-1]
        out.add(mt,P,F,P[:,:2],C,np.concatenate([N,N]))
    z3=np.full(n+1,zf);zd=np.full(n+1,lo[2]+.10);fr=np.tile([0,0,1.],(n+1,1))
    band(big.mat,np.c_[x+k*sq*cs,y+k*sq*sn,z3],np.c_[x+ri*cs,y+ri*sn,z3],C,fr);nr=np.c_[-cs,-sn,0*cs];band('rubber',np.c_[x+ri*cs,y+ri*sn,z3],np.c_[x+ri*.97*cs,y+ri*.97*sn,z3-.05],(.35,.36,.38),nr);band('steel',np.c_[x+ri*.97*cs,y+ri*.97*sn,z3-.05],np.c_[x+ri*.97*cs,y+ri*.97*sn,zd],(.72,.74,.76),nr);band('steel',np.c_[x+ri*.97*cs,y+ri*.97*sn,zd],np.c_[x+0*cs,y+0*sn,zd],(.6,.62,.64),fr)
    for p in body+[turn(p,x-R,z,-pi*.58) for p in G]:out.p.setdefault(p.mat,[]).append((p.P,p.F,p.U,p.C,p.N))
    out.pull=[];out.sh=(lo,hi);out.rows=[('port',-1,[],True)];return out
INFO={i:dict(lid=0) for i in 'toych gr_blk gw_blk pm_box no_trk tu_che tu_trk th_che lh_che sf_sea hl_che pe_che cches cs_che ri_che tf_chs ch_chs hv_che gm_frz rr_ben jo_che eg_che oa_che na_che'.split()}
INFO['tf_chs']=dict(lid=.372);INFO['lv_buf']=dict(kind={0:'door',1:'door'},side={0:-1,1:1})
INFO.update({i:dict(port=1) for i in ('dryer','washer','tk_dru')});INFO['lh_che'].update(solid=1)
SKIP=set('hydrb hydrp hydrw lh_hyd ri_org cn_pan pbell dfanb dfanm moven mmoka uz_san de_gra de_fan dhifi sv_tv tu_grm or_pod gw_des pr_med pr_chs gr_pis vroll_ kachl vn_stv ck_stv da_stv da_kam wstov hl_stv lh_stv th_stv ct_stov cg_stv gr_ran gw_ran bs_rng og_rng vstove sc_snk_ gw_cab tu_mdc ws_drb'.split())
OWN={}   # things that draw their own open self (id: function)
def opened(m,name='',**o):
    """the open version of m; o: only=[numbers], kind={number:'door'}, side={number:-1|1}, deep=, mat="""
    L=pieces(m);P=np.concatenate([p.P for p in L]);lo,hi=P.min(0),P.max(0);R=plan(L,lo,hi,name)
    if 'lid' in o:return lifted(L,lo,hi,o['lid'],o)
    if 'port' in o:return port(L,lo,hi,name)
    if 'only' in o:R=[r for i,r in enumerate(R) if i in o['only']]
    for i,r in enumerate(R):r['k']=o.get('kind',{}).get(i,r['k']);r['s']=o.get('side',{}).get(i,r['s'])
    out=M();pull=[];own=set()
    for r in R:   # what belongs to each front
        b=r['b'];r['m']=[p for p in L if id(p) not in own and p.lo[2]>r['z']-.012 and b[0]-.004<=p.c[0]<=b[1]+.004 and b[2]-.004<=p.c[1]<=b[3]+.004 and p.lo[0]>b[0]-.03 and p.hi[0]<b[1]+.03 and p.lo[1]>b[2]-.03 and p.hi[1]<b[3]+.03 or id(p) not in own and p.lo[2]>r['z']-.012 and p.hi[2]>r['p'].hi[2]+.001 and b[2]<p.c[1]<b[3] and p.sz[1]<.12 and p.sz[0]<.7*(b[1]-b[0]) and min(p.hi[0],b[1])-max(p.lo[0],b[0])>.3*p.sz[0]]
        if r['p'] not in r['m']:r['m'].append(r['p'])
        own|={id(p) for p in r['m']}
    body=[p for p in L if id(p) not in own];zb=lo[2]+.025
    for r in R:
        b=r['b'];g=.006 if r['k']!='drawer' else .008;v=[b[0]+g,b[1]-g,b[2]+g,b[3]-g];A=(v[1]-v[0])*(v[3]-v[2]);zf=max(p.lo[2] for p in [r['p']])
        ov=lambda p:max(0,min(p.hi[0],v[1])-max(p.lo[0],v[0]))*max(0,min(p.hi[1],v[3])-max(p.lo[1],v[2]))/A
        solid=[p for p in body if p.mat not in HOTM and ov(p)>.5 and p.hi[2]>zf-.06 and p.hi[2]<zf+.05];r['solid']=bool(solid);r['v']=v;r['zf']=zf
        if not solid:continue
        d=[p for p in solid if p.sz[2]>.08];q=max(d or solid,key=ov);z0=max(zb,q.lo[2]+.02) if d else zb;z0=min(z0,zf-.06);r['z0']=o.get('deep',z0);r['zt']=zt=max(p.hi[2] for p in solid)+.002;r['c']=q
        body=[c for c in (cutbox(p,[v[0],v[1],v[2],v[3],r['z0'],zt],lambda n:n[:,2]>-2) if ov(p)>.02 and p.mat not in HOTM else p for p in body) if c is not None]
    for p in body:out.p.setdefault(p.mat,[]).append((p.P,p.F,p.U,p.C,p.N))
    ks=sorted([r for r in R if r['k']=='drawer'],key=lambda r:r['b'][2]);col={}
    for r in ks:col.setdefault(round((r['b'][0]+r['b'][1])/2/.12),[]).append(r)
    for r in R:
        b,v,p0=r['b'],r['v'],r['p'];z1=r['zf']
        if r['solid']:   # the inside
            q=r['c'];C=np.median(q.C,0);mt=o.get('mat',q.mat);z0=r['z0'];ze=r['zt']-.002;w,h,d=v[1]-v[0],v[3]-v[2],ze-z0
            if 'fridge' in name.lower() or 'refrig' in name.lower() or 'freezer' in name.lower():mt,C='plas',np.array([.82,.85,.86])
            elif r['k']=='flap':mt,C='enamel',np.array([.06,.065,.08])
            elif mt in('brass','steel','copper'):mt='steel'
            for a,u_,v_ in(([v[0],v[2],z0],[w,0,0],[0,h,0]),([v[0],v[2],ze],[0,0,-d],[0,h,0]),([v[1],v[2],z0],[0,0,d],[0,h,0]),([v[0],v[2],ze],[w,0,0],[0,0,-d]),([v[0],v[3],z0],[w,0,0],[0,0,d])):quad(out,mt,a,u_,v_,C)
            if r['k']=='door' and h>.42:
                n=int(round(h/.38))-1
                if 'wardrobe' in name.lower() or 'armoire' in name.lower() and h>1.2:   # a rod under one high shelf
                    y=v[3]-.24;slab(out,mt,v[0],v[1],y,y+.018,z0,ze-.03,C);P_,F_,U_=box(w,.024,.024,r=.0115);out.add('steel',P_+[(v[0]+v[1])/2,y-.06,(z0+ze)/2],F_,U_,(.75,.76,.78))
                else:
                    for i in range(n):y=v[2]+h*(i+1)/(n+1);slab(out,mt,v[0],v[1],y-.009,y+.009,z0,ze-.03,C)
            if r['k']=='flap' and h>.2:   # a rack in the oven
                y=v[2]+h*.45
                for i in range(9):x=v[0]+.01+(w-.02)*i/8;slab(out,'steel',x-.002,x+.002,y,y+.004,z0+.01,ze-.03,(.7,.71,.73),.0015)
                for z in(z0+.02,ze-.035):slab(out,'steel',v[0]+.002,v[1]-.002,y-.004,y,z-.003,z+.003,(.7,.71,.73),.0015)
        G=r['m']
        if r['k']=='drawer':
            c=col[round((b[0]+b[1])/2/.12)];i=c.index(r);n=len(c);dp=(z1-(r['z0'] if r['solid'] else zb));s=min(dp*(.42 if n==1 else .22+.5*(n-1-i)/(n-1)),.46);G=[Pc(p.mat,p.P+[0,0,s],p.F,p.U,p.C,p.N) for p in G]
            C=np.median(p0.C,0);mt=p0.mat if p0.mat not in HOTM and p0.mat[:3] not in('pic','@pa') else 'oak';e=.012;x0,x1=v[0]+.006,v[1]-.006;y0=v[2]+.006;y1=v[3]-max(.012,(v[3]-v[2])*.14);za=z1-dp+.012+s;ze=p0.lo[2]+s+.004
            slab(out,mt,x0,x1,y0,y0+.008,za,ze,C,.001);slab(out,mt,x0,x0+e,y0,y1,za,ze,C);slab(out,mt,x1-e,x1,y0,y1,za,ze,C);slab(out,mt,x0,x1,y0,y1,za,za+e,C);slab(out,mt,x0,x1,y0,y1-.004,ze-.012,ze,C)
            pull.append([round(float(b[2]),3),round(float(b[3]),3),round(float(s),3),0.])
        elif r['k']=='slide':
            mid=(lo[0]+hi[0])/2;t=(b[1]-b[0])*.9*(1 if (b[0]+b[1])/2<mid else -1);near=min((abs(q['b'][0]+q['b'][1]-b[0]-b[1])/2 for q in R if q is not r and q['k']=='slide'),default=9)
            G=[Pc(p.mat,p.P+[t,0,.0 if near>1.4*(b[1]-b[0]) else (.03 if t>0 else 0)],p.F,p.U,p.C,p.N) for p in G]
            if near<1.4*(b[1]-b[0]) and t<0:G=r['m']   # two that meet: only one of them moves
        elif r['k']=='flap':
            y=b[2]+.004;G=[tip(p,y,p0.lo[2],pi/2*.98) for p in G]
        else:
            x=b[0] if r['s']<0 else b[1];nb=[q for q in R if q is not r and q['k']=='door' and abs(q['b'][2]-b[2])<.05 and abs((q['b'][1] if r['s']<0 else q['b'][0])-x)<.03 and q['s']!=r['s']];a=(pi*.5 if nb else pi*.58)
            G=[turn(p,x,p0.lo[2],-a if r['s']<0 else a) for p in G]
            if p0.sz[2]<.03 or 1:   # the back of the leaf, where the front is only a thin relief
                pass
        for p in G:out.p.setdefault(p.mat,[]).append((p.P,p.F,p.U,p.C,p.N))
    out.pull=pull;out.sh=(lo,hi);out.rows=[(r['k'],r['s'],[round(float(x),2) for x in r['b']],r['solid']) for r in R];return out
if __name__=='__main__':
    import sys,json,re,conv
    c=json.load(open('site/catalog.json'));ids={q['id'] for q in c};w=re.compile(r'cabinet|dresser|wardrobe|cupboard|fridge|refrig|armoire|chest|desk|night ?stand|bedside|oven|range|stove|sideboard|buffet|hutch|drawer|locker|freezer|dishwasher|washer|dryer|vanity|credenza|bureau|trunk|console|island|pantry|closet|safe|microwave|icebox|counter|commode|sink|bookcase',re.I)
    N={q['id']:q for q in c if q.get('k','f') in('f','w') and not q['id'].endswith('_o') and q['id']+'_o' not in ids and w.search(q['n'])}
    ok=[];no=[];er=[]
    for r in conv.C:
        if r[0] not in N or (len(sys.argv)>1 and r[0] not in sys.argv[1:]):continue
        try:
            m=r[5]()
            if not isinstance(m,M):er.append(r[0]);continue
            L=pieces(m);P=np.concatenate([p.P for p in L]);R=fronts(L,P.min(0),P.max(0))
            if len(sys.argv)>1:print(r[0],[(p.mat,p.lo.round(2).tolist(),p.hi.round(2).tolist(),len(h)) for p,h in R])
            (ok if R else no).append(r[0]+(':%d'%len(R) if R else ''))
        except Exception as e:er.append(r[0]+'!'+str(e)[:30])
    print(len(ok),'ok',' '.join(ok));print(len(no),'none',' '.join(f"{i}({N[i]['n'][:22]})" for i in no));print(len(er),'other',' '.join(er))
