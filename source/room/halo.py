"""The lanterns beside the doors get a soft halo at night, so that their glass looks lit: finds the drawn body of each lamp of a lot
and adds a row [x,y,z,0,size] to its lamps (0: gives no light of its own). run(d) takes a lot file's bytes (unpacked); python3 halo.py <lot files> does it in place."""
import sys,json,zlib,struct
import numpy as np
def run(d):
    n=struct.unpack('<I',d[:4])[0];H=json.loads(d[4:4+n]);b=4+n;L=[r for r in H.get('lamps',[]) if r[3]>0 or len(r)<5]
    if not L or not H['houses']:return d,0
    q=H['houses'][0]['id'];M=[]
    for g in H['groups']:
        m=g['m'].split('#')[0]
        if g['t']!='corner' or g['h']!=q or m not in('black','brass','white','lampg'):continue
        P=np.frombuffer(d,'<u2',g['n']*3,b+g['P']).reshape(-1,3)/65535*np.array(g['sp'])+np.array(g['lo']);T=P[np.frombuffer(d,'<u4',g['i'],b+g['I']).reshape(-1,3)];T=T[np.ptp(T,axis=1).max(1)<.32];M.append((m,g['m'],T,T.mean(1)))
    out=[]
    for r in L:
        if r[3]<.5:r[3]=.6
        if len(r)>4 and r[4]>0:continue
        c={}
        for m,full,T,C in M:
            k=np.linalg.norm(C-np.array(r[:3]),axis=1)<.45
            if k.sum()>=10:c[full if '#' in full else m]=T[k]
        if any(k.startswith('lampg') for k in c):continue
        k=next((k for k in c if k.startswith('white#')),None) or next((k for k in('black','brass','white') if k in c),None)
        if k is None:continue
        t=c[k];w=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1);p=(t.mean(1)*w[:,None]).sum(0)/max(w.sum(),1e-9)
        if np.ptp(t.reshape(-1,3),axis=0).max()<1:out.append([*[round(float(v),3) for v in p],0,.36])
    H['lamps']=L+out;j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);return struct.pack('<I',len(j))+j+d[b:],len(out)
if __name__=='__main__':
    for f in sys.argv[1:]:
        d,n=run(zlib.decompress(open(f,'rb').read()));open(f,'wb').write(zlib.compress(d,9));print(f.split('h_lot_')[-1][:-4],n,end=' ')
    print()
