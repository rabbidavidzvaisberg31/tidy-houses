"""For every house: its outline at each story (for the scaffold and the crew), the open ground under it (for the digger) and how high each part reaches. -> site/raise.json, read by raise.gd while a house is being built."""
import json,zlib,struct,os,sys,numpy as np
from shapely.geometry import Polygon,LineString,MultiPolygon,box
from shapely.ops import unary_union
from math import cos,sin
R='/home/user/realroom/site/'
def lot(h):
    for s in('L','Ls','Lr','R','Rs','Rr','D'):
        f=R+f'h_lot_{h}_{s}.bin'
        if os.path.exists(f):break
    else:return None
    b=open(f,'rb').read()
    try:b=zlib.decompress(b)
    except Exception:pass
    n=struct.unpack('<I',b[:4])[0];return json.loads(b[4:4+n]),b,4+n
def mesh(g,b,o,H):
    q=np.frombuffer(b,'<u2',g['n']*3,o+g['P']).reshape(-1,3)/65535.*np.array(g['sp'])+np.array(g['lo']);I=np.frombuffer(b,'<u4',g['i'],o+g['I'])
    c,s=cos(H['a']),sin(H['a']);x=q[:,0]-H['x'];z=q[:,2]-H['z'];P=np.stack([x*c-z*s,q[:,1]-H['y'],x*s+z*c],1);return P[I].reshape(-1,3,3)
def rnd(p):return[[round(float(x),2),round(float(z),2)] for x,z in list(p.exterior.coords)[:-1]]
def outline(T,y,tol=.35):
    a=T[(T[:,:,1].min(1)<y)&(T[:,:,1].max(1)>y)];S=[]
    for t in a:
        p=[]
        for i in range(3):
            u,v=t[i],t[(i+1)%3]
            if (u[1]-y)*(v[1]-y)<0:k=(y-u[1])/(v[1]-u[1]);p.append((u+(v-u)*k)[[0,2]])
        if len(p)==2 and np.hypot(*(p[0]-p[1]))>.02:S.append(LineString(p).buffer(.2,cap_style=3))
    if not S:return[]
    A=unary_union(S);hull=A.convex_hull.area
    for k in(1.35,2.0,2.8):
        U=A.buffer(k,join_style=2);U=list(U.geoms) if U.geom_type=='MultiPolygon' else [U]
        U=unary_union([Polygon(g.exterior) for g in U]).buffer(-k-.2,join_style=2);U=list(U.geoms) if U.geom_type=='MultiPolygon' else [U]
        U=[g for g in U if not g.is_empty and g.area>5]
        if sum(g.area for g in U)>.55*hull:break
    return[rnd(g.simplify(tol)) for g in U]
def do(h):
    r=lot(h)
    if not r:return None
    J,b,o=r;H=next((k for k in J['houses'] if k['id']==h),J['houses'][0]);W=[];G=[];roof=[]
    for g in J['groups']:
        if g['t']=='plane' and g.get('h'):
            T=mesh(g,b,o,H);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1);ny=n[:,1]/np.maximum(l,1e-9)
            if g['k']=='ext.2':roof.append(T)
            W.append(T[(abs(ny)<.35)&(l>1e-6)])
        if g['t']=='corner' and g.get('h') and g['m'] in('ext','skin') and h in('mill','lhouse','octa','treeh','sailb'):W.append(mesh(g,b,o,H))
        if g['t']=='ground' and g['m']!='meadow':
            T=mesh(g,b,o,H);G+=[Polygon(t[:,[0,2]]) for t in T if Polygon(t[:,[0,2]]).area>1e-4]
    if not W:return None
    W=np.concatenate(W);x=H['lot']['bb'];d={}
    top=float(W[:,:,1].max());L=[]
    for y in np.arange(1.0,min(top,34),2.0):
        q=outline(W,y+.13)
        L.append(q)
    while L and not L[-1]:L.pop()
    for i in range(len(L)-2,-1,-1):
        if not L[i]:L[i]=L[i+1]
    d['o']=L;bb=box(x[0]-1.5,x[2]-1.5,x[1]+1.5,x[3]+1.5);U=unary_union([g.buffer(.02) for g in G]);hole=bb.difference(U);hole=list(hole.geoms) if hole.geom_type=='MultiPolygon' else [hole]
    G=[p.buffer(.03,join_style=2) for p in hole if p.area>4 and p.distance(box(x[0]+.5,x[2]+.5,x[1]-.5,x[3]-.5))<.1]
    O=unary_union([Polygon(q).buffer(.02) for q in d['o'][0]]).buffer(.35,join_style=2) if d['o'] and d['o'][0] else box(x[0],x[2],x[1],x[3])
    G=unary_union(G) if G else Polygon();P_=G.intersection(O);d['g']=whole(P_.buffer(-.05,join_style=2).buffer(.05,join_style=2),2.);d['e']=whole(G.difference(P_.buffer(.001)),.05)
    d['t']=[round(top,2)]+([round(float(np.concatenate(roof)[:,:,1].min()),2),round(float(np.concatenate(roof)[:,:,1].max()),2)] if roof else [])
    return d
def whole(g,least):   # cut up into pieces without holes
    out=[];Q=[g]
    while Q:
        g=Q.pop()
        if g.is_empty or g.geom_type in('LineString','Point','MultiLineString','MultiPoint'):continue
        if g.geom_type!='Polygon':Q+=list(g.geoms);continue
        if g.area<least:continue
        if g.interiors:
            c=g.interiors[0].centroid.x;b=g.bounds;Q+=[g.intersection(box(b[0]-1,b[1]-1,c,b[3]+1)),g.intersection(box(c,b[1]-1,b[2]+1,b[3]+1))];continue
        q=rnd(g.simplify(.05))
        if len(q)>2:out.append(q)
    return out
if __name__=='__main__':
    hs=sys.argv[1:] or sorted({f[6:].rsplit('_',1)[0] for f in os.listdir(R) if f.startswith('h_lot_')});f=R+'raise.json'
    D=json.load(open(f)) if sys.argv[1:] and os.path.exists(f) else {}
    from multiprocessing import Pool
    with Pool(4) as p:
        for h,d in zip(hs,p.map(do,hs,chunksize=2)):
            if d:D[h]=d
    import re   # the things each crew brings along: hats, and a saw or a mixer
    for h,b in re.findall(r'^"(\w+)": (\{.*\}),?$',open('/home/user/realroom/godot/raise.gd').read(),re.M):
        if h in D:m=re.search(r'"m": \["(\w+)", "(\w*)"\]',b);q=re.search(r'"p": \[(.*?)\]',b);q=q[1] if q else '';D[h]['u']=[x for x in(m and m[2],'ws_saw2' if '"saw"' in q else '','rd_mix' if '"mixer"' in q else '') if x] if '"w"' in b else ['rd_crane','rd_lumb','ws_saw2','ws_hat']
    json.dump(D,open(f,'w'),separators=(',',':'));print(len(D),os.path.getsize(f));[print(h,D[h]['t'],[sum(len(p) for p in q) for q in D[h]['o']],[(len(p),round(Polygon(p).area)) for p in D[h]['g']]) for h in hs if h in D]
