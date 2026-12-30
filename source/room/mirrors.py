"""Which way each looking glass faces -> 'mi' in the catalogue, so the engine shows a true reflection in it. Called by conv.py join."""
import json,zlib,numpy as np
def facing(i):
    b=zlib.decompress(open(f'site/items/{i}.bin','rb').read());n=int.from_bytes(b[:4],'little');h=json.loads(b[4:4+n]);o=4+n;o+=(4-o%4)%4;best={}
    for p in h['parts']:
        c=p['n'];e=np.frombuffer(b,'<u2',c*2,o+c*6).reshape(-1,2)/32767.5-1;P=np.frombuffer(b,'<u2',c*3,o).reshape(-1,3)/65535*np.array(h['sp'])+np.array(h['lo'])
        o+=c*18;o+=(4-(c*18)%4)%4;I=np.frombuffer(b,'<u4',p['i'],o).reshape(-1,3);o+=p['i']*4
        for q in p.get('l') or []:o+=q[1]*4
        if p['m']!='mirror':continue
        x,z=e[:,0].copy(),e[:,1].copy();y=1-abs(x)-abs(z);f=y<0;x2=np.where(f,(1-abs(z))*np.where(x>=0,1,-1),x);z2=np.where(f,(1-abs(x))*np.where(z>=0,1,-1),z);N=np.c_[x2,y,z2];N/=np.linalg.norm(N,axis=1,keepdims=True)
        A=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1)/2
        for a,t in zip(A,I):v=N[t].mean(0);k=tuple(np.round(v,1)+0.);best.setdefault(k,np.zeros(4));best[k]+=[a,*(v*a)]
    if not best:return None
    s=lambda k:best[k][0]*(3 if k[2]>.7 else 1);k=max(best,key=s);v=best[k][1:].copy();v/=np.linalg.norm(v)
    if best[k][0]<=.02 or abs(v[1])>=.5:return None
    V=[v]   # folding mirrors: every further leaf that faces the room gets a reflection of its own
    for q in sorted(best,key=lambda q:-best[q][0]):
        w=best[q][1:]/max(np.linalg.norm(best[q][1:]),1e-9)
        if v[2]>.9 and best[q][0]>max(.12,.25*best[k][0]) and w[2]>.3 and abs(w[1])<.2 and all(-.3<w@u<.96 for u in V):V.append(w)
    return [round(float(x),5) for u in V[:3] for x in u]
def tag(K):
    skip={'mirr','mirg','mirf','mirw','vanityt','bc_mir','bc_war'};n=0
    for e in K:
        if e['id'] in skip:continue
        b=zlib.decompress(open(f"site/items/{e['id']}.bin",'rb').read());h=b[4:4+int.from_bytes(b[:4],'little')]
        e.pop('mi',None)
        if b'"mirror"' in h:
            m=facing(e['id'])
            if m:e['mi']=m;n+=1
    return n
if __name__=='__main__':
    c=json.load(open('site/catalog.json'));tag(c);print([(e['id'],e['mi']) for e in c if 'mi' in e])
