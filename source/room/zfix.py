"""Surfaces of one thing that lie in the very same plane, over each other and facing the same way, flicker: the larger one is set back by a hair.
zfix.py ids… (none: all things). Run by conv.py for everything new."""
import sys,json,zlib,struct,glob,os,numpy as np
from multiprocessing import Pool
from shapely.geometry import Polygon
from shapely import STRtree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
HERE=os.path.dirname(os.path.abspath(__file__));STEP=.0008
def fix(id):   # first with a plain grid of directions and depths, then with shifted ones, then telling pieces apart by their color as well
    return id,sum(one(id,*a)[1] for a in((0,0),(.37,0),(.71,0),(0,1),(.5,1)))
def one(id,G,byc):
    f=f'{HERE}/site/items/{id}.bin'
    if not os.path.exists(f):return id,0
    d=bytearray(zlib.decompress(open(f,'rb').read()));n=struct.unpack('<I',d[:4])[0];h=json.loads(bytes(d[4:4+n]));o=4+n;o+=(-o)%4;sp=np.array(h['sp'],float);lo=np.array(h['lo'],float);PS=[];TS=[];OF=[];b=0;CL=[]
    for p in h['parts']:
        c=p['n'];OF.append((o,c,b));PS.append(np.frombuffer(d,'<u2',c*3,o).reshape(-1,3)/65535*sp+lo);CL.append(np.full(c,len(CL))+(np.frombuffer(d,'u1',c*4,o+14*c).reshape(-1,4)[:,:3].astype(np.int64)//8@(64,4096,262144) if byc else 0));o+=c*18;o+=(-o)%4;TS.append(np.frombuffer(d,'<u4',p['i'],o).reshape(-1,3).astype(np.int64)+b);b+=c;o+=p['i']*4+sum(q[1] for q in p.get('l') or [])*4
    P=np.concatenate(PS);I=np.concatenate(TS);pt=np.concatenate(CL);P0=P.copy();N=len(P)
    # pieces: corners in the same spot of the same material hang together
    _,w=np.unique(np.c_[pt,(P*20000).round()].astype(np.int64),axis=0,return_inverse=True);w=w.ravel();m=w.max()+1;e=w[I];cc=connected_components(coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(m,m)),False)[1][w]
    T=P[I];nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(nn,axis=1);ok=np.nonzero(a>2e-5)[0];nn=nn[ok]/a[ok][:,None];T=T[ok];dd=(nn*T[:,0]).sum(1);tc=cc[I[ok,0]];done=0
    key=np.c_[(nn*100+G).round(),(dd*1250+G).round()].astype(int);_,inv,cn=np.unique(key,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel();sh={}
    for g in np.nonzero(cn>1)[0]:
        j=np.nonzero(inv==g)[0]
        if len(set(tc[j]))<2 or len(j)>4000:continue
        q=nn[j[0]];ax=int(np.argmax(abs(q)));ee=[i for i in range(3) if i!=ax];pg=[Polygon(t[:,ee]) for t in T[j]];S,R=STRtree(pg).query(pg,predicate='intersects');near={}
        for s,t in zip(S,R):
            if s<t and tc[j[s]]!=tc[j[t]] and pg[s].intersection(pg[t]).area>2e-5:x,y=tc[j[s]],tc[j[t]];near.setdefault(x,set()).add(y);near.setdefault(y,set()).add(x)
        if not near:continue
        ar={k:sum(pg[s].area for s in np.nonzero(tc[j]==k)[0]) for k in near};lv={}
        for k in sorted(near,key=lambda k:(ar[k],k)):lv[k]=1+max([lv[u] for u in near[k] if u in lv],default=-1)
        for k,l in lv.items():
            if l:sh.setdefault((k,tuple((q*100).round())),[q,dd[j].mean(),0]);r=sh[k,tuple((q*100).round())];r[2]=max(r[2],min(l,4))
    for (k,_),(q,d0,l) in sh.items():   # stored triangles turn clockwise: q points into the thing
        v=(cc==k)&(abs(P0@q-d0)<4e-4);P[v]+=q*STEP*l;done+=1
    if not done:return id,0
    U=np.clip(((P-lo)/np.where(sp>0,sp,1)*65535).round(),0,65535).astype('<u2')
    for o,c,b in OF:d[o:o+c*6]=U[b:b+c].tobytes()
    open(f,'wb').write(zlib.compress(bytes(d),9));return id,done
if __name__=='__main__':
    ids=sys.argv[1:] or sorted(f.rsplit('/',1)[1][:-4] for f in glob.glob(HERE+'/site/items/*.bin'))
    with Pool(4) as p:R=p.map(fix,ids,chunksize=8)
    print('zfix',sum(r[1]>0 for r in R),'of',len(ids),'things')
