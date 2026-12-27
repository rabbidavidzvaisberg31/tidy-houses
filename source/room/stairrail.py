"""Has every flight of stairs a rail or a wall on both sides, all the way up? python3 stairrail.py <house…>   (after house.py <house> --geo)
From the edge of every tread more than half a metre up, rays go out sideways: something to hold between hip and waist, and nothing a child could slip through below it."""
import sys,pickle,importlib,numpy as np
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
S='/tmp/claude-0/s/865137171667/scratchpad/';HI=np.linspace(.66,1.08,22);LO=np.linspace(.26,.60,8)
def scene(h):
    it=pickle.load(open(S+f'geo_{h}.pkl','rb'))['items'];sc=rs.EmbreeScene()
    for n,_,p,F in it:TriangleMesh(sc,np.asarray(p)[F].astype('f4'))
    return sc
def rng(b):
    r=[];[r[-1].append(i) if r and i==r[-1][-1]+1 else r.append([i]) for i in b];return ', '.join(f'{q[0]}-{q[-1]}' for q in r)
if __name__=='__main__':
    for h in sys.argv[1:]:
        P=importlib.import_module(h).PLAN;sc=scene(h)
        for q in P.get('stairs',[]):
            fy=lambda i:(lambda r:r[8] if len(r)>8 else 0)(P['rooms'][q[i]]);ya,yb=fy('a'),fy('b');n=q['n'];x0,x1,z0,z1=q['x0'],q['x1'],q['z0'],q['z1'];L=z1-z0
            for sd in(-1,1):
                bad=[];gap=[]
                for i in range(1,n):
                    y=ya+(yb-ya)*i/n;zc=z1-L*(i-.5)/n
                    if y-ya<.5:continue
                    sh=lambda ys,zs:sc.run(np.array([[(x0 if sd<0 else x1)-sd*.14,y+a+(-d)*(yb-ya)/L,zc+d] for d in zs for a in ys],'f4'),np.tile(np.array([sd,0,0],'f4'),(len(ys)*len(zs),1)),query='DISTANCE').reshape(len(zs),-1)<.45
                    if not sh(HI,np.linspace(-.12,.12,13)).any():bad.append(i)
                    elif sh(LO,np.linspace(-.12,.12,49)).any(1).mean()<.05:gap.append(i)
                w=f"{h}: {P['rooms'][q['a']][0]} to {P['rooms'][q['b']][0]}, {'left' if sd<0 else 'right'}"
                if bad:print(w,'NO RAIL at treads',rng(bad),'of',n)
                if gap:print(w,'only a handrail, open below, at',rng(gap),'of',n)
