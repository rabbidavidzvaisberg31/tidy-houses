"""Puts lettering on the backs of the books. python3 titles.py <item ids | all>. Every back only gets a number within its thing: which title that is, the game decides, so that no book stands twice in one home (main.gd _deal, title.gdshader).
The titles themselves are made by bookatlas.py; run that after this. conv.py calls letter() for everything it makes."""
import sys,os,re,json,zlib,struct,numpy as np
R='/home/user/realroom/'
LW,LH=128,144;SW,SH=512,48   # the measure of a title across a thick back, and along a thin one (see bookatlas.py)
# things with books on them; the rest of the catalog has none
BOOKS="""bookr bookr2 books books2 booken misbk vbkcs cdesk cbkin gw_win gw_wri gw_cab gw_bkc gw_inl tu_bks th_tre cs_bks ps_bks lh_bks oc_bok lb_crv lb_cr2 lb_crl lb_str lb_st2 dm_shl eh_nic eh_lib eh_li2 af_shr af_shl af_tri
og_lad wm_shl drbok drbok_o lr_bks lr_bk2 lr_trk lr_stk lr_sts lr_stw lr_lcs lr_arc lr_old lr_ol2""".split()
def read(i):
    b=zlib.decompress(open(f'{R}site/items/{i}.bin','rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);o=4+(n+3&~3);ps=[]
    for p in h['parts']:
        k=p['n']*18;k+=-k%4;k+=p['i']*4+sum(q[1] for q in p.get('l',[]))*4;ps.append(b[o:o+k]);o+=k
    return h,ps,b[o:]
def write(i,h,ps,tail):
    j=json.dumps(h).encode();j+=b' '*(-len(j)%4);open(f'{R}site/items/{i}.bin','wb').write(zlib.compress(struct.pack('<I',len(j))+j+b''.join(ps)+tail,9))
def mesh(h,p,b):
    n=p['n'];P=np.frombuffer(b,'<u2',n*3).reshape(-1,3)/65535*np.array(h['sp'])+np.array(h['lo']);c=np.frombuffer(b,'u1',n*4,n*14).reshape(-1,4)/255.;k=n*18;k+=-k%4;return P,c,np.frombuffer(b,'<u4',p['i'],k).reshape(-1,3)
def comps(P,I):   # which touching pieces belong together
    _,v=np.unique(np.round(P*20000).astype(np.int64),axis=0,return_inverse=True);v=v.ravel();r=np.arange(v.max()+1);T=v[I]
    while 1:
        m=np.minimum(np.minimum(r[T[:,0]],r[T[:,1]]),r[T[:,2]]);o=r.copy()
        for k in range(3):np.minimum.at(r,T[:,k],m)
        r=r[r]
        if (r==o).all():return r[v][I[:,0]]
def free(c,n,T,far=.075):   # nothing stands right in front of this spot
    e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];q=np.cross(n,e2);d=(e1*q).sum(1);ok=np.abs(d)>1e-12;d=np.where(ok,d,1);s=c-T[:,0];u=(s*q).sum(1)/d;r=np.cross(s,e1);v=(r@n)/d;t=(e2*r).sum(1)/d
    return not (ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.0015)&(t<far)).any()
def ahead(c,n,T,far):   # how far the nearest thing in front of a spot is, or 9
    e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];q=np.cross(n,e2);d=(e1*q).sum(1);ok=np.abs(d)>1e-12;d=np.where(ok,d,1);s=c-T[:,0];u=(s*q).sum(1)/d;r=np.cross(s,e1);v=(r@n)/d;t=(e2*r).sum(1)/d
    t=t[ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.0006)&(t<far)];return t.min() if len(t) else 9
def plate(b,T):   # an old binding with raised bands: the flat place between two bands (or the colored label on it) that holds a title
    Y=np.linspace(-.47,.47,95)*b['h'];D=np.array([ahead(b['c']+b['L']*y,b['q'],T,.014) for y in Y])
    if (D<9).mean()<.06:return None
    D=np.where(D>8,0,D);best=None;i=0
    while i<len(Y):
        j=i
        while j+1<len(Y) and abs(D[j+1]-D[i])<.0004:j+=1
        g=Y[j]-Y[i]
        if g>.013:
            k=(1.0 if D[i]>0 else .0)+(.4 if (Y[i]+Y[j])*(b['L']@b['y'])>0 else 0)+min(g,.03)*8
            if best is None or k>best[0]:best=(k,b['c']+b['L']*(Y[i]+Y[j])/2+b['q']*D[i],g)
        i=j+1
    return best[1:] if best else False
def backs(h,ps):   # every book's back: middle, facing, long way, thickness, height, color, shade
    M=[(p,*mesh(h,p,b)) for p,b in zip(h['parts'],ps) if p['m']!='title'];T=np.concatenate([P[I] for p,P,c,I in M if p['m'] not in('clear','glow','brass')]);TB=np.concatenate([P[I] for p,P,c,I in M if p['m'] not in('clear','glow')]);out=[]
    for p,P,col,I in M:
        if p['m'] not in('card','leather'):continue
        c=comps(P,I);A=P[I[:,0]];n=np.cross(P[I[:,2]]-A,P[I[:,1]]-A);a=np.linalg.norm(n,axis=1);n=n/np.maximum(a,1e-12)[:,None];o=np.argsort(c,kind='stable');cs=c[o];cut=np.r_[0,np.flatnonzero(np.diff(cs))+1,len(cs)]
        for s,e in zip(cut[:-1],cut[1:]):
            f=o[s:e]
            if e-s>900:continue
            V=P[np.unique(I[f])];d=np.ptp(V,axis=0)
            if not .10<d.max()<.46:continue
            seen=[];best=[]
            for i in f[np.argsort(-a[f])]:
                if a[i]<1e-6 or len(seen)>9:break
                if any(n[i]@q>.8 for q in seen):continue
                seen.append(n[i])
            for q in seen:
                g=f[(n[f]@q)>.8];w=a[g]/a[g].sum();q=(n[g]*w[:,None]).sum(0);q/=np.linalg.norm(q);X=P[np.unique(I[g])]
                if abs(q[1])>.75:continue
                r=np.cross([0,1.,0],q);r/=np.linalg.norm(r);y=np.cross(q,r);z=np.c_[X@r,X@y];z0=z.mean(0);l,E=np.linalg.eigh(np.cov((z-z0).T)+np.eye(2)*1e-9);L=E[0,1]*r+E[1,1]*y
                if L@y<0 and abs(L@y)>.5:L=-L
                W=np.cross(L,q);hh,t=np.ptp(X@L),np.ptp(X@W)
                if not(.0095<=t<=.075 and .11<=hh<=.42 and hh/t>2.6 and a[g].sum()/2>.6*hh*t):continue
                if hh<.93*max(np.ptp(V@L),np.ptp(V@q)):continue
                C=L*((X@L).max()+(X@L).min())/2+W*((X@W).max()+(X@W).min())/2+q*np.quantile(X@q,.98)
                k=sum(free(C+L*hh*x+q*.0006,q,T) for x in(-.32,0,.32))
                if k:cc=col[np.unique(I[g])];best.append((k+.5*q[2]+.2*(abs(L@y)>.6),dict(c=C,q=q,L=L,W=W,h=hh,t=t,r=r,y=y,col=cc[:,:3].mean(0),ao=cc[:,3],X=X,m=p['m'])))
            if best:out.append(max(best,key=lambda b:b[0])[1])
    # covers and page blocks of one book can both answer: keep one back per spot
    out.sort(key=lambda b:(round(b['c'][1],2),b['c'][0]));keep=[]
    for b in sorted(out,key=lambda b:-b['h']*b['t']):
        if not any(np.linalg.norm(b['c']-k['c'])<.6*min(b['t'],k['t']) and b['q']@k['q']>.5 for k in keep):keep.append(b)
    out=[b for b in out if any(b is k for k in keep)]
    for b in out:
        b['cc']=b['col'];near=TB[(np.abs(TB.mean(1)-b['c'])<b['h']).all(1)];b['pl']=plate(b,near) if abs(b['L']@b['y'])>.6 else None
        if b['pl']:   # the color of what the letters lie on
            q=min(((np.linalg.norm(P-b['pl'][0],axis=1).min(),i) for i,(p,P,c,I) in enumerate(M) if p['m'] in('card','leather')));P,c=M[q[1]][1:3];b['col']=c[np.argsort(np.linalg.norm(P-b['pl'][0],axis=1))[:4],:3].mean(0);b['br']=any(p['m']=='brass' and np.linalg.norm(P-b['pl'][0],axis=1).min()<q[0]+1e-4 for p,P,c,I in M)
    return out
GOLD=(.80,.58,.24);CREAM=(.86,.80,.66);INK=(.035,.022,.014);WINE=(.20,.03,.03);NAVY=(.03,.05,.14)
CNT=R+'books/count.json'   # id -> [along, across, volumes, for children]; a book on its own: [sort, number within its set]
def counts():return json.load(open(CNT))
def rows_(B):   # books that stand side by side in the same binding are volumes of one work: number of the row, place in it
    n=len(B);nx={}
    for a in range(n):
        if B[a]['pl'] is False:continue
        best=None
        for b in range(n):
            if a==b or B[b]['pl'] is False:continue
            d=B[b]['c']-B[a]['c'];w=d@B[a]['r'] if abs(B[a]['L']@B[a]['y'])>.6 else -(d@B[a]['y']);t=(B[a]['t']+B[b]['t'])/2
            if .6*t<w<1.35*t and np.linalg.norm(d)<w*1.12+.004 and B[a]['q']@B[b]['q']>.97 and abs(B[a]['h']-B[b]['h'])<.006 and abs(B[a]['t']-B[b]['t'])<.006 and np.abs(B[a]['cc']-B[b]['cc']).max()<.05 and (best is None or w<best[0]):best=(w,b)
        if best:nx[a]=best[1]
    heads=set(nx)-set(nx.values());out=[None]*n;g=0
    for a in sorted(heads):
        c=[a]
        while c[-1] in nx and out[nx[c[-1]]] is None and nx[c[-1]] not in c:c.append(nx[c[-1]])
        for k in range(0,len(c),12):
            q=c[k:k+12]
            if len(q)<2:continue
            for m,b in enumerate(q):out[b]=(g,m)
            g+=1
    return out
def pick(i,B):   # -> for every back None or (sort, number within this thing): 0 along the back, 1 across it, 3 and 4 the same for the children's shelf, 10+m volume m of a row across the back, 30+m along it
    k=3 if i.startswith('lr_lcs') else 0;n=[0]*4;out=[];G=rows_(B) if not k else [None]*len(B);at={}
    fat=[b['pl'] is not False and (b['pl'] is not None or abs(b['L']@b['y'])>.6 and b['t']>=.033 and b['h']/b['t']<9) for b in B];F={}
    for j,g in enumerate(G):
        if g:F.setdefault(g[0],[]).append(fat[j])
    for g in list(F):   # a label on some of the row: all of them carry the title across, or, where the others are too thin, the labeled ones make a row of their own
        q=[j for j in range(len(B)) if G[j] and G[j][0]==g];p=[j for j in q if B[j]['pl']]
        if p and len(p)<len(q):
            if min(B[j]['t'] for j in q)>=.021:F[g]=[True]
            else:
                for m,j in enumerate(p):G[j]=(1000+g,m)
                for m,j in enumerate(j for j in q if j not in p):G[j]=(g,m)
                F[1000+g]=[True];F[g]=[False]
    for j,b in enumerate(B):
        if b['pl'] is False:out.append(None);continue
        if G[j]:
            g,m=G[j];t=2 if all(F[g]) else 3
            if g not in at:at[g]=n[t];n[t]+=1
            out.append(((10 if t==2 else 30)+m,at[g]));fat[j]=t==2;continue
        t=int(fat[j]);out.append((t+k,n[t]));n[t]+=1
    return out,[*n,int(k>0)]
def letter(i,like=None,tone=None):
    h,ps,tail=read(i);k=[j for j,p in enumerate(h['parts']) if p['m']!='title'];ps=[ps[j] for j in k];h['parts']=[h['parts'][j] for j in k];B=backs(h,ps);Q,cn=pick(i,B) if like is None else ([like]*len(B[:1]),list(like));B=B[:len(Q)];g=np.random.RandomState(7+len(B));P=[];N=[];U=[];C=[];F=[]
    for b in B:b['ink']=None
    for b,q in zip(B,Q):
        if q is None:continue
        up=abs(b['L']@b['y'])>.6
        across=q[0] in(1,4) or 10<=q[0]<30
        if across and b['pl']:
            H=min(b['pl'][1]*.94,.76*b['t']*LH/LW);w=H*LW/LH;dx,dy=b['W'],b['L'];dx=dx if dx@b['r']>0 else -dx;dy=dy if dy@b['y']>0 else -dy;c=b['pl'][0]
        elif across:
            w=.88*b['t'];H=w*LH/LW;dx,dy=b['W'],b['L'];dx=dx if dx@b['r']>0 else -dx;c=b['c']+dy*(b['h']*.5-H*.5-.10*b['h'])
        else:
            H=min(.80*b['t'],.92*b['h']*SH/SW);w=H*SW/SH;c=b['c']
            if up:dx=-b['L'];dy=np.cross(b['q'],dx)
            else:dx=b['L'] if b['L']@b['r']>0 else -b['L'];dy=np.cross(b['q'],dx)
        l=b['col']@(.3,.59,.11)*(.8 if b['m']=='card' else 1.0);ink=(GOLD if g.rand()<.72 else CREAM) if l<.20 else [INK,INK,WINE,NAVY][g.randint(4)] if l>.36 else INK
        if b.get('br'):ink=INK   # on a gilt label
        b['ink']=ink=tone or ink
        n=len(P)
        for x,y in((-1,1),(1,1),(1,-1),(-1,-1)):
            p=c+dx*x*w/2+dy*y*H/2;P.append(p);N.append(b['q']);U.append((q[0]+(.02 if x<0 else .98),q[1]+(.02 if y>0 else .98)));C.append((*ink,b['ao'][np.argmin(np.linalg.norm(b['X']-p,axis=1))]))
        F+=[(n,n+1,n+2),(n,n+2,n+3)]
    if P:
        P,N,U,C,F=map(np.array,(P,N,U,C,F));a=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);assert (((a*N[F[:,0]]).sum(1)<0).all() or ((a*N[F[:,0]]).sum(1)>0).all())
        if (a[0]*N[0]).sum()>0:F=F[:,::-1]   # the engine wants them the other way round
        l1=np.abs(N).sum(1,keepdims=True);q=N/l1;e=q[:,[0,2]].copy();neg=q[:,1]<0;e[neg]=(1-np.abs(q[neg][:,[2,0]]))*np.where(q[neg][:,[0,2]]>=0,1,-1)
        lo,sp=np.array(h['lo']),np.maximum(np.array(h['sp']),1e-9);ul,us=U.min(0),np.maximum(np.ptp(U,axis=0),1e-6)
        b=np.round(np.clip((P-lo)/sp,0,1)*65535).astype('<u2').tobytes()+np.round((e*.5+.5)*65535).astype('<u2').tobytes()+np.round((U-ul)/us*65535).astype('<u2').tobytes()+np.round(np.clip(C,0,1)*255).astype('u1').tobytes();b+=b'\0'*(-len(b)%4)+F.astype('<u4').tobytes()
        h['parts'].append(dict(m='title',n=len(P),i=int(F.size),u=[float(x) for x in(*ul,*us)]));ps.append(b)
    write(i,h,ps,tail);c=json.load(open(CNT)) if os.path.exists(CNT) else {};c[i]=cn;json.dump(c,open(CNT,'w'),separators=(',',':'));return B,Q
def singles(i,B,Q,cat):   # the books that come out of a set keep their titles
    from scipy.optimize import linear_sum_assignment
    K=[r for r in (cat.get(i) or {}).get('sp',[])];D=np.array([[abs(b['c'][0]-x)+abs(b['c'][1]-(abs(b['L'][1])*b['h']+abs(b['W'][1])*b['t'])/2-y) for b in B] for _,x,y,z in K]);done={}
    for a,b in zip(*linear_sum_assignment(D)):
        if D[a,b]<.02 and K[a][0] not in done:done[K[a][0]]=Q[b];letter(K[a][0],Q[b],B[b]['ink'])
    return done
def table(of):   # which book of which set a single book is, for the game's title box
    p=R+'site/books.json';o=json.load(open(p));o['of'].update({k:list(q) for k,q in of.items() if q});json.dump(o,open(p,'w'),separators=(',',':'),ensure_ascii=False)
if __name__=='__main__':
    cat={e['id']:e for e in json.load(open(R+'site/catalog.json'))};L=BOOKS if sys.argv[1:]==['all'] else [i for i in sys.argv[1:] if i.removesuffix('_o') in BOOKS];of={}
    for i in L:
        B,Q=letter(i);print(i,len(B),'books',sum(q is not None for q in Q),'titles',end='; ')
        if cat.get(i,{}).get('sp'):
            for k,q in singles(i,B,Q,cat).items():of[k]=q;print(k,q,end=', ')
    print()
    table(of)
