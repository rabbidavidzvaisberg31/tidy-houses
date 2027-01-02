"""where water runs: every tap, shower, tub and fountain among the things. Runs at the end of meta.py on the list of things; python3 water.py out.png <columns> id... draws them.
wa={k:kind, t:[[radius,x,y,z,x,y,z,...],...] running water along a path, s:[[x,y,z,radius],...] where it lands, h:[[x,y,z,radius,foot],...] a shower,
 q:[x,z,y bottom,y top,[radii at the bottom, cm],[radii at the top, cm]] a tub that fills}   kinds: 1 a tap, 2 a tub, 3 a fountain (runs until it is turned off), 4 a shower"""
import sys,json,numpy as np,itemview as I
from scipy import ndimage as nd
SINK='ng_snk ba_snk nz_snk nz_tub sn_snk hg_snk et_snk cu_snk cu_wsh si_snk hi_snk lg_snk tb_snk ab_snk eh_van cp_gal ac_snk mx_snk ta_snk bc_snk bc_van bs_sin bs_wst cbvan cg_snk cg_van cs_snk cs_van ct_sink da_wsh de_ped de_snk du_snk eh_snk go_snk go_wst gr_dry gw_bas gw_sin hu_kit ky_sin ky_wst je_snk ksink lf_snk lf_van lh_snk lh_van lo_snk lo_wst lv_wsh mbasn no_sin oc_bas oc_gal on_van pm_bsn pm_sin pr_sin pr_wst ps_snk ps_van psink qu_tub rc_snk ri_snk ri_wsh sc_snk sc_wst sl_snk sl_van sv_snk sv_van th_snk th_van tk_van tu_snk tu_van usink vanity vn_sin vn_wst ys_snk ys_van'.split()
TUB='bs_tub cg_tub cs_tub de_bth eh_tub gw_tub ky_tub lh_tub na_bth no_cft on_tub pm_tub pr_tub ps_tub ri_tub sl_tub sv_tub th_tub tk_tub tu_tub tub vn_tu2 ys_tub'.split()
SHOW='cg_shw ct_shwr rc_shw ri_shw shower tc_sho wl_rai'.split()
AT=dict(psink=[(-.097,.872,-.095),(.097,.872,-.095)],bs_sin=[(-.17,1.0,-.10),(.17,1.0,-.10)],vn_sin=[(-.28,.98,-.11),(.28,.98,-.11)],sc_wst=[(-.29,.92,-.06),(.29,.92,-.06)],gr_dry=[(-.40,.99,.05)],cg_van=[(0,1.0,-.03)],da_wsh=[(0,1.09,-.07)],sv_tub=[(.56,.67,-.32)],tk_tub=[])   # where the spout is, for the few that are not found by themselves: id=[(x,y,z),...]
BOARD=[0.037,-0.001,0.451,0.529,[34.6,34.6,37.6,43.6,51.8,63.8,74.3,74.3,72.8,63.8,52.6,43.6,38.3,35.3,35.3,35.3,38.3,43.6,52.6,64.5,74.3,74.3,74.3,63.8,51.8,43.6,37.6,34.6],[34.6,34.6,37.6,43.6,51.8,63.8,74.3,74.3,72.8,63.8,52.6,43.6,38.3,35.3,35.3,35.3,38.3,43.6,52.6,64.5,74.3,74.3,74.3,63.8,51.8,43.6,37.6,34.6]]
MORE=dict(bs_wst=[(-.10,-.07),(.10,-.07)],gw_sin=[(-.41,-.13),(-.21,-.13)],gw_bas=[(-.08,-.09),(.08,-.09)],qu_tub=[(-.31,-.14),(.29,-.14)],lh_snk=[(-.01,-.10),(.36,-.15)],gw_tub=[(-.07,-.74),(.05,-.74)],cg_tub=[(-.60,0)],cs_tub=[(-.01,-.25)],eh_tub=[(0,-.23)],no_cft=[(-.10,-.85),(.10,-.85)])   # id=[(x,z) of each spout]
FIX=dict(cu_wsh=dict(k=1,t=[[.008,-.325,.985,-.155,-.325,.560,-.155],[.008,.325,.985,-.155,.325,.812,-.155]],s=[[-.325,.564,-.155,.06],[.325,.815,-.155,.05]]),tk_kit=dict(k=1,t=[[.008,-.64,1.095,-.04,-.64,.662,-.02]],s=[[-.64,.666,-.02,.06]]),tk_toi=dict(k=1,t=[[.006,-.003,.95,-.262,-.003,.842,-.262]],s=[[-.003,.846,-.262,.035]]),tk_wsh=dict(k=4,h=[[.24,.525,.235,.045,-1.13]]),gd_pmp=dict(k=1,t=[[.017,0,.70,.30,0,.345,.30]],s=[[0,.352,.30,.10]]));FIX.update({"rc_bot":{"k":1,"t":[[0.006,-0.345,-0.224,0.15,-0.333,-0.204,0.167,-0.321,-0.193,0.185,-0.309,-0.191,0.202,-0.297,-0.197,0.22,-0.286,-0.212,0.237,-0.274,-0.236,0.255,-0.262,-0.269,0.272,-0.25,-0.31,0.29],[0.006,0.115,-0.044,0.15,0.127,-0.024,0.167,0.139,-0.013,0.185,0.151,-0.011,0.202,0.163,-0.017,0.22,0.174,-0.032,0.237,0.186,-0.056,0.255,0.198,-0.089,0.272,0.21,-0.13,0.29],[0.007,0.23,0.325,0.085,0.23,-0.1,0.1]],"s":[[-0.25,-0.305,0.29,0.04],[0.21,-0.125,0.29,0.04]]},"pr_fnt":{"k":3,"t":[[0.011,0.168,0.688,0.407,0.182,0.68,0.439,0.189,0.62,0.457,0.193,0.52,0.467,0.195,0.4,0.471,0.197,0.265,0.476],[0.011,0.407,0.688,0.168,0.439,0.68,0.182,0.457,0.62,0.189,0.467,0.52,0.193,0.471,0.4,0.195,0.476,0.265,0.197],[0.011,0.407,0.688,-0.168,0.439,0.68,-0.182,0.457,0.62,-0.189,0.467,0.52,-0.193,0.471,0.4,-0.195,0.476,0.265,-0.197],[0.011,0.168,0.688,-0.407,0.182,0.68,-0.439,0.189,0.62,-0.457,0.193,0.52,-0.467,0.195,0.4,-0.471,0.197,0.265,-0.476],[0.011,-0.168,0.688,-0.407,-0.182,0.68,-0.439,-0.189,0.62,-0.457,-0.193,0.52,-0.467,-0.195,0.4,-0.471,-0.197,0.265,-0.476],[0.011,-0.407,0.688,-0.168,-0.439,0.68,-0.182,-0.457,0.62,-0.189,-0.467,0.52,-0.193,-0.471,0.4,-0.195,-0.476,0.265,-0.197],[0.011,-0.407,0.688,0.168,-0.439,0.68,0.182,-0.457,0.62,0.189,-0.467,0.52,0.193,-0.471,0.4,0.195,-0.476,0.265,0.197],[0.011,-0.168,0.688,0.407,-0.182,0.68,0.439,-0.189,0.62,0.457,-0.193,0.52,0.467,-0.195,0.4,0.471,-0.197,0.265,0.476]],"s":[[0.197,0.268,0.476,0.08],[0.476,0.268,0.197,0.08],[0.476,0.268,-0.197,0.08],[0.197,0.268,-0.476,0.08],[-0.197,0.268,-0.476,0.08],[-0.476,0.268,-0.197,0.08],[-0.476,0.268,0.197,0.08],[-0.197,0.268,0.476,0.08]]}})
G=.008
def scene(m):
    from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
    S=rs.EmbreeScene();T=[]
    for k,l in m.p.items():
        if k=='water':continue
        for a in l:T.append(np.asarray(a[0],float)[np.asarray(a[1])])
    T=np.concatenate(T).astype('f4');TriangleMesh(S,T);return S,T
def cast(S,O,d):
    O=np.asarray(O,'f4');D=np.tile(np.asarray(d,'f4'),(len(O),1));r=S.run(O,D,query='DISTANCE');return np.where(r>1e6,np.inf,r)
def flood(H):   # how high water would stand in every cell before it runs off
    import heapq
    h,w=H.shape;W=np.full(H.shape,np.inf);q=[]
    for i in range(h):
        for j in(0,w-1):W[i,j]=H[i,j];heapq.heappush(q,(H[i,j],i,j))
    for j in range(w):
        for i in(0,h-1):W[i,j]=H[i,j];heapq.heappush(q,(H[i,j],i,j))
    done=np.zeros(H.shape,bool)
    while q:
        v,i,j=heapq.heappop(q)
        if done[i,j]:continue
        done[i,j]=True
        for a,b in((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0<=a<h and 0<=b<w and not done[a,b]:
                n=max(v,H[a,b])
                if n<W[a,b]:W[a,b]=n;heapq.heappush(q,(n,a,b))
    return W
def basin(i,kind):
    m=I.mesh(i);S,T=scene(m);lo,hi=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);g=G if kind==1 else .015
    xs=np.arange(lo[0]-g*1.5,hi[0]+g*1.6,g);zs=np.arange(lo[2]-g*1.5,hi[2]+g*1.6,g);X,Z=np.meshgrid(xs,zs)
    O=np.c_[X.ravel(),np.full(X.size,hi[1]+.1),Z.ravel()];d=cast(S,O,(0,-1,0));H=np.where(np.isinf(d),lo[1]-.01,hi[1]+.1-d).reshape(X.shape)
    W=flood(H);D=W-H;return S,T,X,Z,H,W,D,g,lo,hi
def find(i,kind):   # every basin with a spout over it
    S,T,X,Z,H,W,D,g,lo,hi=basin(i,kind);L,n=nd.label(D>.035);o=[]
    for k in range(1,n+1):
        R=L==k;A=R.sum()*g*g
        if A<(.012 if kind==1 else .12) or np.percentile(D[R],80)<.04:continue
        lev=float(np.median(W[R]));d=cast(S,np.c_[X.ravel(),np.full(X.size,lev+.004),Z.ravel()],(0,-1,0)).reshape(X.shape);H2=lev+.004-d   # the basin without what hangs over it
        q,_=nd.label(H2<lev-.02);v=np.bincount(q[R&(q>0)]);F=nd.binary_fill_holes(q==int(np.argmax(v))) if len(v) else R
        if kind==2:F=F&nd.binary_dilation(nd.binary_fill_holes(R),iterations=2)   # not out through a thin rim
        E=nd.distance_transform_edt(np.pad(F,1))[1:-1,1:-1]*g
        P=np.c_[X[F],np.full(F.sum(),lev+.006),Z[F]];up=cast(S,P,(0,1,0));ok=up<(.62 if kind==1 else .75);s=E[F];c=[]
        if i in AT:c=[np.array(p) for p in AT[i]]
        elif i in MORE:   # several spouts over one basin, or one that is not over its deepest part
            M_=np.zeros(F.shape,bool);M_[F]=ok;U_=np.full(F.shape,9.);U_[F]=up;Lb,_n=nd.label(M_,np.ones((3,3)))
            for px,pz in MORE[i]:
                dd=np.where(M_,np.hypot(X-px,Z-pz),9.);a_=np.unravel_index(np.argmin(dd),dd.shape)
                if dd[a_]>.06:continue
                r=Lb==Lb[a_];r&=E>E[r].max()-.016;y0=U_[r].min();r&=U_<y0+.02;c.append(np.array([X[r].mean(),lev+.006+y0,Z[r].mean()]))
        elif ok.any():q=ok&(s>s[ok].max()-.016);y=P[q,1]+up[q];y0=np.min(y);q2=np.where(q)[0][y<y0+.02];c=[np.array([P[q2,0].mean(),y0,P[q2,2].mean()])]
        o.append((A,F,lev,c,H2))
        if kind==2:break
    if not o and i in AT:o=[(0,None,0,[np.array(p) for p in AT[i]],None)]
    M=max([r[0] for r in o],default=0);return [r for r in o if r[0]>=M*.7],(S,X,Z,g)
def radii(F,X,Z,cx,cz,g,n=28):
    o=[]
    for a in np.arange(n)*2*np.pi/n:
        r=0
        while r<2:
            x=cx+np.sin(a)*(r+g/2);z=cz+np.cos(a)*(r+g/2);u,v=int(round((z-Z[0,0])/g)),int(round((x-X[0,0])/g))
            if not(0<=u<F.shape[0] and 0<=v<F.shape[1]) or not F[u,v]:break
            r+=g/2
        o.append(r)
    return o
R3=lambda L:[round(float(v),3) for v in L]
def one(i,kind):
    if i in FIX:return FIX[i]
    B,(S,X,Z,g)=find(i,kind);o=dict(k=kind,t=[],s=[]);seen=set()
    for _,F,lev,C,H in B:
        for c in C:
            if tuple(c) in seen:continue
            seen.add(tuple(c));d=cast(S,[c-[0,.012,0]],(0,-1,0))[0];yb=c[1]-.012-d;o['t'].append([.0075 if kind==1 else .012,*R3(c),*R3((c[0],yb,c[2]))]);o['s'].append([*R3((c[0],yb+.004,c[2])),.05 if kind==1 else .09])
        if kind==2 and F is not None:
            hf=H[F];bot=float(np.percentile(hf[np.isfinite(hf)],12));top=lev-max(.09,(lev-bot)*.24);cx,cz=float(X[F].mean()),float(Z[F].mean());y0=bot+.03
            a,b_=[nd.binary_fill_holes(F&(H<y)) for y in(y0,top)];ra,rb=radii(a,X,Z,cx,cz,g),radii(b_,X,Z,cx,cz,g);sm=lambda r:[round(100*float(np.median([r[(k+j)%len(r)] for j in(-1,0,1)])+.008),1) for k in range(len(r))]
            o['q']=[*R3((cx,cz,y0,top)),sm(ra),sm(rb)]
            for q in o['s']:q[1]=round(min(q[1],y0),3)
    return o if o['t'] or 'q' in o else None
def shower(i):
    if i in FIX:return FIX[i]
    m=I.mesh(i);S,T=scene(m);lo,hi=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);g=.012;xs=np.arange(lo[0]+.1,hi[0]-.1,g);zs=np.arange(lo[2]+.1,hi[2]-.1,g);X,Z=np.meshgrid(xs,zs);O=np.c_[X.ravel(),np.full(X.size,lo[1]+1.45),Z.ravel()]
    u=cast(S,O,(0,1,0)).reshape(X.shape);ok=u<hi[1]-lo[1]-1.45-.015
    if not ok.any():return None
    L,n=nd.label(ok);A=[(nd.distance_transform_edt(np.pad(L==k,1)).max(),k) for k in range(1,n+1)];w,k=max(A);E=nd.distance_transform_edt(np.pad(L==k,1))[1:-1,1:-1];v=E>=w-1.01;x,z=X[v].mean(),Z[v].mean();y=lo[1]+1.45+u[v].min();r=max(.045,min(.16,w*g));yb=y-.02-cast(S,[(x,y-.02,z)],(0,-1,0))[0]
    return dict(k=4,h=[[*R3((x,y,z,r,yb+.004))]])
def table():
    o={}
    for i in SINK:o[i]=one(i,1)
    for i in TUB:o[i]=one(i,2)
    for i in SHOW:o[i]=shower(i)
    for i,v in FIX.items():o[i]=v
    o['th_tub']['q']=[-.15,0,.086,.488,[52.5]*28,[53.]*28];o['cg_tub']['q']=BOARD   # a board lies across these two
    for i in('cs_tub','ps_tub'):o[i]['q'][4]=[round(r*.84,1) for r in o[i]['q'][4]];o[i]['q'][5]=[round(r*.95,1) for r in o[i]['q'][5]]   # its sides curve in below
    return o
def run(K):
    T=json.load(open('water.json'));assert 'NaN' not in json.dumps(T)
    for e in K:
        e.pop('wa',None);i=e['id'].removesuffix('_o')
        if T.get(i):e['wa']=T[i]
def draw(i,w):   # the thing with its water in bright blue
    m=I.mesh(i)
    if w:
        def tube(a,b,r):
            a,b=np.array(a,float),np.array(b,float);d=b-a;l=np.linalg.norm(d);d/=max(l,1e-6);u=np.cross(d,(1,0,0) if abs(d[0])<.8 else (0,0,1));u/=np.linalg.norm(u);v=np.cross(d,u);k=8;P=[];Q=[]
            for p in(a,b):
                for j in range(k):q=np.cos(j*2*np.pi/k)*u+np.sin(j*2*np.pi/k)*v;P.append(p+q*r);Q.append(q)
            F=[f for j in range(k) for f in([j,(j+1)%k,k+j],[(j+1)%k,k+(j+1)%k,k+j])];F+=[[f[0],f[2],f[1]] for f in F];B.append((np.array(P),np.array(F)))
        B=[]
        for t in w.get('t',[]):
            p=np.array(t[1:]).reshape(-1,3)
            for a,b in zip(p,p[1:]):tube(a,b,t[0]*1.3)
        for x,y,z,r in w.get('s',[]):tube((x,y,z),(x,y+.004,z),r)
        for x,y,z,r,yb in w.get('h',[]):tube((x,y,z),(x,yb,z),r)
        if 'q' in w:
            x,z,y0,y1,ra,rb=w['q'];n=len(rb);A=np.arange(n)*2*np.pi/n
            for y,r in((y0,ra),(y1,rb)):
                r=np.array(r)/100;P=np.r_[[(x,y,z)],np.c_[x+np.sin(A)*r,np.full(n,y),z+np.cos(A)*r]];F=[[0,1+j,1+(j+1)%n] for j in range(n)];B.append((P,np.array(F+[[a,c,b] for a,b,c in F])))
        for P,F in B:
            n=len(P);m.p.setdefault('neon',[]).append((P,F,np.zeros((n,2)),np.tile((0,.12,.95),(n,1)),np.tile((0,1.,0),(n,1))))
    return m
if __name__=='__main__':
    if sys.argv[1]=='make':
        import flow;old=json.load(open('water.json'));t={**table(),**{i:v for i,v in old.items() if i in flow.K}};json.dump(t,open('water.json','w'),separators=(',',':'));print(len(t),'things; none for',[i for i,v in t.items() if not v]);sys.exit()
    import kitview as V;from PIL import Image,ImageDraw
    T=json.load(open('water.json'));c=int(sys.argv[2]);L=[]
    for i in [a for a in sys.argv[3:] if a[:3] not in('az=','el=')]:im=Image.fromarray(V.shot(draw(i,T.get(i))));ImageDraw.Draw(im).text((5,3),i,fill=(0,0,0));L.append(im.resize((im.width*3//4,im.height*3//4)))
    w,h=L[0].size;O=Image.new('RGB',(w*c,h*-(-len(L)//c)))
    for k,im in enumerate(L):O.paste(im,(k%c*w,k//c*h))
    O.save(sys.argv[1])
