# wheels.py : where the wheels of every vehicle are, read from the finished models -> godot/wheels.gd
import json,zlib,numpy as np,re,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
def rd(i):
    b=zlib.decompress(open(f'site/items/{i}.bin','rb').read());n=int.from_bytes(b[:4],'little');h=json.loads(b[4:4+n]);o=4+n;o+=(4-o%4)%4;return h,b,o
if __name__=='__main__':
    cat=json.load(open('site/catalog.json'));ids=[c['id'] for c in cat if re.match('(car|trk|mot)_|rd_truck$|bikea$|bikek$',c['id']) and c['id']!='trk_trailer'];R={}
    for i in ids:
        h,b,o=rd(i);T=[]
        for p in h['parts']:
            c=p['n'];P=np.frombuffer(b,'<u2',c*3,o).reshape(-1,3)/65535*np.array(h['sp'])+np.array(h['lo']);o+=c*18;o+=(4-(c*18)%4)%4;I=np.frombuffer(b,'<u4',p['i'],o).reshape(-1,3);o+=p['i']*4
            for q in p.get('l') or []:o+=q[1]*4
            if p['m'] not in('tyre','rubber'):continue
            U,v=np.unique((P*2000).round(),axis=0,return_inverse=True);v=v.ravel();F=v[I];n,l=connected_components(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(U),)*2),directed=False)
            for k in range(n):
                q=U[l==k]/2000.
                if len(q)>8:T.append((q.min(0),q.max(0)))
        W=[]   # wheels: rings that stand on the ground; small pieces inside one belong to it
        for a,z in sorted(T,key=lambda e:-(e[1]-e[0])[1]):
            d=z-a;m=(a+z)/2;r=max(d[1],d[2])/2
            if any(abs(m[0]-w[0])<w[4]/2+.12 and np.hypot(m[1]-w[1],m[2]-w[2])<w[3]+.03 for w in W):
                for w in W:
                    if abs(m[0]-w[0])<w[4]/2+.12 and np.hypot(m[1]-w[1],m[2]-w[2])<w[3]+.03:x0=min(w[0]-w[4]/2,a[0]);x1=max(w[0]+w[4]/2,z[0]);w[0]=(x0+x1)/2;w[4]=x1-x0
                continue
            if r<.07 or a[1]>.09 or d[1]<.13 or d[0]>1.2*d[2] or abs(d[1]-d[2])>.25*d[2]:continue
            W.append([m[0],m[1],m[2],r,d[0]])
        R[i]=[[round(float(x),3) for x in w] for w in W];print(i,h['sp'][0].__round__(2),R[i])
    json.dump(R,open('wheels.json','w'))
