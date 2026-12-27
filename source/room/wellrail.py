"""Is every open side of every stairwell guarded? python3 wellrail.py <house…>   (after house.py <house> --geo)
Rays are sent across each edge at knee to waist height: a wall, a rail or a flight has to stop them. The end where people step on or off is left out."""
import sys,pickle,importlib,numpy as np
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
S='/tmp/claude-0/s/865137171667/scratchpad/'
for h in sys.argv[1:]:
    P=importlib.import_module(h).PLAN;it=pickle.load(open(S+f'geo_{h}.pkl','rb'))['items'];sc=rs.EmbreeScene()
    for n,_,p,F in it:TriangleMesh(sc,np.asarray(p)[F].astype('f4'))
    for q in P.get('stairs',[]):
        if 'well' not in q:continue
        a,b,c,d=q['well'];r=P['rooms'][q['b']];Y=r[8]
        for nm,(p0,p1,n) in dict(left=((a,c),(a,d),(-1,0)),right=((b,c),(b,d),(1,0)),foot=((a,d),(b,d),(0,1)),head=((a,c),(b,c),(0,-1))).items():
            if nm=='head' or nm=='foot' and q.get('under'):continue   # under: the flight above closes that end
            t=np.linspace(.12,.88,24);ys=np.r_[np.linspace(.15,1.0,9),.84,.885,.93];O=np.array([[p0[0]+(p1[0]-p0[0])*u-n[0]*.05,Y+y,p0[1]+(p1[1]-p0[1])*u-n[1]*.05] for u in t for y in ys],'f4');D=np.tile(np.array([n[0],0,n[1]],'f4'),(len(O),1))
            hit=(sc.run(O,D,query='DISTANCE')<.35).reshape(24,12);bare=(~hit.any(1)).mean()
            if bare>.15:print(h,r[0],nm,f'open for {bare:.0%}')
