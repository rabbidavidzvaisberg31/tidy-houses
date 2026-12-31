"""The tops of the walls, seen when looking down into a house, lie as high as the rooms beside them and not as high as
the tallest room of the whole floor: python3 capfix.py [houses]   (house.py calls at(...) for new ones)"""
import json,struct,sys,zlib,numpy as np
def at(x,z,rooms,lv,yt):   # rooms: (lo,hi,out)
    h=[r[1][1] for r in rooms if not r[2] and abs(r[0][1]-lv)<.02 and r[0][0]-.9<x<r[1][0]+.9 and r[0][2]-.9<z<r[1][2]+.9]
    return min(yt,max(h)) if h else yt
def fix(h):
    f=f'site/{h}.bin';b=bytearray(zlib.decompress(open(f,'rb').read()));n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);o=4+n;ch=0
    R=[(r['lo'],r['hi'],r.get('out')) for r in H['rooms']]
    for p in H['parts']:
        if p['m']=='cap' and p['v']%4==0:
            P=np.frombuffer(b,np.float32,p['v']*3,o).reshape(-1,4,3).copy();lv=R[p['r']][0][1]
            if np.ptp(P[:,:,1])<1e-3 and p.get('top') and abs(P[0,0,1]-p['top'])<.01:
                y=np.array([at(q[:,0].mean(),q[:,2].mean(),R,lv,p['top']) for q in P],np.float32)
                if (abs(y-p['top'])>.05).any():P[:,:,1]=y[:,None];b[o:o+p['v']*12]=P.astype(np.float32).tobytes();ch+=1
        o+=p['v']*24+p['i']*4
    if ch:open(f,'wb').write(zlib.compress(bytes(b),9))
    return ch
if __name__=='__main__':
    import glob,os
    for h in sys.argv[1:] or sorted(os.path.basename(f)[6:-5] for f in glob.glob('site/start_*.json')):
        if os.path.exists(f'site/{h}.bin'):
            c=fix(h)
            if c:print(h,c,end='; ')
    print('done')
