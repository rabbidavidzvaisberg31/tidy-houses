"""two surfaces in one and the same plane, facing the same way, flicker. Looks for trim lying in a wall's own plane and sets it 5 mm behind the wall (outside
trim that reaches the inside of a wall) or 3 mm in front of it (everything else).   python3 unflick.py [--write] house…   (none = every house in site/)"""
import sys,zlib,struct,json,glob,os,collections,numpy as np
from shapely.geometry import Polygon;from shapely import STRtree
def fix(path,write=False,TOL=.0022):
    b=bytearray(zlib.decompress(open(path,'rb').read()));L=struct.unpack('<I',b[:4])[0];H,_=json.JSONDecoder().raw_decode(b[4:4+L].decode('latin1'));o=4+L+(-(4+L)%4);T=[];K=[];ID=[];OF=[]
    if 'parts' not in H or 'rooms' not in H:return None
    out_={i for i,r in enumerate(H['rooms']) if r.get('out')}
    for k,p in enumerate(H['parts']):
        V=np.frombuffer(b,'<f4',p['v']*3,o).reshape(-1,3).copy();OF.append(o);o+=p['v']*24;I=np.frombuffer(b,'<u4',p['i'],o).reshape(-1,3).copy();o+=p['i']*4
        if len(I) and(I.max()>=len(V) or not np.isfinite(V).all()):raise SystemExit(f'{path}: cannot read part {k}')
        if p['n'] not in('plane','trim') or not len(I):continue
        T.append(V[I]);K+=[k]*len(I);ID.append(I)
    T=np.concatenate(T).astype(float);I=np.concatenate(ID);K=np.array(K);n=-np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1);ok=a>1e-4;T,I,K,n,a=T[ok],I[ok],K[ok],n[ok],a[ok];n/=a[:,None];d=(n*T[:,0]).sum(1)
    pl=np.array([p['n']=='plane' and p['w']<=30 for p in H['parts']]);G=collections.defaultdict(list)
    for i,q in enumerate(map(tuple,np.round(n*250).astype(int))):G[q].append(i)
    mv={};rep=collections.Counter()
    for q,ix in G.items():
        ix=np.array(ix);P=ix[pl[K[ix]]];R=ix[~pl[K[ix]]]
        if not len(P) or not len(R):continue
        # only what lies near a wall's plane
        dp=np.unique(np.round(d[P],4));j=np.clip(np.searchsorted(dp,d[R]),1,len(dp)-1) if len(dp)>1 else np.zeros(len(R),int);near=np.minimum(abs(dp[j]-d[R]),abs(dp[max(0,0) if len(dp)==1 else j-1]-d[R]))<TOL;R=R[near]
        if not len(R):continue
        N=n[ix[0]];u=np.cross(N,[0,1,0] if abs(N[1])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(N,u);sh=lambda I_:[Polygon(np.c_[T[i]@u,T[i]@v]) for i in I_];SP,SR=sh(P),sh(R);A,B=STRtree(SP).query(SR,predicate='intersects')
        for r,p in zip(A,B):
            i,j=R[r],P[p]
            if abs(d[i]-d[j])>TOL:continue
            s=SR[r].intersection(SP[p]).area
            if s<2e-4:continue
            t,w=H['parts'][K[i]],H['parts'][K[j]];back=t['w']>=20 and w['w']<20 and w['r'] not in out_
            e=-.005 if back else .003;rep[(back,w['r'])]+=s
            if t['w']>=20 and w['w']>=20 or w['r'] in out_:rep['out']+=s
            elif t['r']!=w['r']:rep['other']+=s
            for vi in I[i]:
                x=(K[i],int(vi))
                if x not in mv or abs(e)>abs(mv[x][0]):mv[x]=(e,N)
    # pieces of trim of two materials in one plane: the one that belongs to a room steps back 4 mm, or else the smaller one
    m_=[p.get('mat') if p['n']=='trim' else None for p in H['parts']]
    for q,ix in G.items():
        ix=np.array([i for i in ix if m_[K[i]] and not pl[K[i]]])
        if len(ix)<2 or len({m_[K[i]] for i in ix})<2:continue
        N=n[ix[0]];u=np.cross(N,[0,1,0] if abs(N[1])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(N,u);S_=[Polygon(np.c_[T[i]@u,T[i]@v]) for i in ix];A,B=STRtree(S_).query(S_,predicate='intersects')
        for x,y in zip(A,B):
            i,j=ix[x],ix[y]
            if x>=y or m_[K[i]]==m_[K[j]] or abs(d[i]-d[j])>TOL:continue
            s=S_[x].intersection(S_[y]).area
            if s<4e-4:continue
            oi,oj=(H['parts'][K[t]]['r'] in out_ for t in(i,j));k=i if (oj and not oi) or (oi==oj and a[i]<a[j]) else j;rep['trim']+=s
            for vi in I[k]:
                x_=(K[k],int(vi))
                if x_ not in mv:mv[x_]=(-.004,N)
    if write and mv:
        for (k,vi),(e,N) in mv.items():
            at=OF[k]+vi*12;v=np.frombuffer(b,'<f4',3,at)+N*e;b[at:at+12]=v.astype('<f4').tobytes()
        open(path,'wb').write(zlib.compress(bytes(b),9))
    return rep,len(mv)
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if x[0]!='-'];F=[f'site/h_{h}.bin' for h in A] or sorted(f for f in glob.glob('site/h_*.bin') if not os.path.basename(f).startswith(('h_lot','h_far','h_town','h_room')))
    for f in F:
        r=fix(f,'--write' in sys.argv)
        if r:s=lambda k:sum(v for q,v in r[0].items() if type(q) is tuple and q[0]==k);print(os.path.basename(f)[2:-4],'seen inside %.2f'%s(True),'in front %.2f'%s(False),'outside %.2f'%r[0]['out'],'of another room %.2f'%r[0]['other'],'trims %.2f'%r[0]['trim'],r[1],flush=True)
