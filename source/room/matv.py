"""What each thing is mostly made of, measured on the model itself: share of the surface per material"""
import json,zlib,os,sys,re,numpy as np
from multiprocessing import Pool
def one(i):
    f=f'site/items/{i}.bin'
    if not os.path.exists(f):return i,{}
    b=open(f,'rb').read()
    for w in(None,15,-15,31):
        if b[4:6]==b'{"':break
        try:b=zlib.decompress(open(f,'rb').read(),w) if w else b
        except Exception:pass
    n=int.from_bytes(b[:4],'little');h=json.loads(b[4:4+n]);o=4+n;o+=(4-o%4)%4;R={};sp=np.array(h['sp'])
    for p in h['parts']:
        k=p['n'];P=np.frombuffer(b,'<u2',k*3,o).reshape(-1,3)/65535*sp;o+=k*18;o+=(4-(k*18)%4)%4;I=np.frombuffer(b,'<u4',p['i'],o).reshape(-1,3);o+=p['i']*4+sum(q[1]*4 for q in p.get('l') or []);a=P[I];R[p['m']]=R.get(p['m'],0)+float(np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1).sum()/2)
    s=sum(R.values()) or 1;return i,{m:round(v/s,3) for m,v in R.items() if v/s>.04}
def load(ids):
    F='matv.json';D=json.load(open(F)) if os.path.exists(F) else {};L=[i for i in ids if os.path.exists(f'site/items/{i}.bin') and D.get(i,[0])[0]!=int(os.path.getmtime(f'site/items/{i}.bin'))]
    if L:
        with Pool(3) as p:
            for i,r in p.imap_unordered(one,L,chunksize=40):D[i]=[int(os.path.getmtime(f'site/items/{i}.bin')),r]
        json.dump(D,open(F,'w'),separators=(',',':'))
    return D
if __name__=='__main__':
    import collections
    D=load([x['id'] for x in json.load(open('site/catalog.json'))]);c=collections.Counter();e=collections.defaultdict(list)
    for i,(t,r) in D.items():
        for m in r:c[m]+=1;e[m].append(i)
    print(len(D));print([(m,n,e[m][0]) for m,n in c.most_common(400)])
