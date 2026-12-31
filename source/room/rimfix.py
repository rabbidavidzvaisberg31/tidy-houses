"""The low walls under terraces and porch steps end 3 cm below the floor they carry: from outside one looked through under its edge.
run(d) takes a lot file's bytes (unpacked) and draws those walls up to the floor; python3 rimfix.py <lot files> does it in place (street.py calls it)."""
import sys,json,math,zlib,struct
import numpy as np
def run(d):
    n=struct.unpack('<I',d[:4])[0];H=json.loads(d[4:4+n]);b=4+n;body=bytearray(d[b:]);N=0
    for q in H['houses']:
        a=q['a'];c,s=math.cos(a),math.sin(a);O=[o for o in q.get('out',[]) if o[4]<1.5]
        for g in H['groups']:
            if g['t']!='plane' or g['h']!=q['id'] or not g['k'].startswith('ext.') or not O:continue
            U=np.frombuffer(bytes(body[g['P']:g['P']+g['n']*6]),'<u2').reshape(-1,3);lo,sp=np.array(g['lo'],float),np.array(g['sp'],float);P=U/65535*sp+lo
            X=(P[:,0]-q['x'])*c-(P[:,2]-q['z'])*s;Z=(P[:,0]-q['x'])*s+(P[:,2]-q['z'])*c;Y=P[:,1]-q['y'];new=Y.copy()
            for x0,x1,z0,z1,y in O:
                k=(Y>y-.07)&(Y<y-.012);e=.03
                near=((np.abs(X-x0)<e)|(np.abs(X-x1)<e))&(Z>z0-e)&(Z<z1+e)|((np.abs(Z-z0)<e)|(np.abs(Z-z1)<e))&(X>x0-e)&(X<x1+e)
                new[k&near]=y+.003
            if (new==Y).all():continue
            N+=int((new!=Y).sum());Yw=new+q['y'];l2=min(lo[1],Yw.min());h2=max(lo[1]+sp[1],Yw.max());U=U.copy();U[:,1]=np.clip(np.round((Yw-l2)/max(h2-l2,1e-6)*65535),0,65535);g['lo'][1]=round(l2,5);g['sp'][1]=round(h2-l2,5)
            body[g['P']:g['P']+g['n']*6]=U.astype('<u2').tobytes()
    if not N:return d,0
    j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);return struct.pack('<I',len(j))+j+bytes(body),N
if __name__=='__main__':
    for f in sys.argv[1:]:
        d,n=run(zlib.decompress(open(f,'rb').read()))
        if n:open(f,'wb').write(zlib.compress(d,9));print(f.split('h_lot_')[-1][:-4],n,end=' ')
    print()
