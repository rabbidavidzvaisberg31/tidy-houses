"""Is every edge of every porch, deck, terrace and balcony guarded where it drops more than half a metre, and every outside flight of steps? python3 edgerail.py <house…>   (after house.py <house> --geo)"""
import sys,importlib,numpy as np
from stairrail import scene,rng
def runs(xs,ok):
    r=[]
    for x,o in zip(xs,ok):
        if o:
            if r and x-r[-1][1]<.11:r[-1][1]=x
            else:r.append([x,x])
    return [q for q in r if q[1]-q[0]>.25]
for h in sys.argv[1:]:
    M=importlib.import_module(h);P=M.PLAN;sc=scene(h);R=P['rooms'];gy=-P.get('gy',-.45)
    ray=lambda O,d:sc.run(np.asarray(O,'f4'),np.tile(np.array(d,'f4'),(len(O),1)),query='DISTANCE')
    for i in P.get('out',{}):
        n,_,x0,x1,z0,z1=R[i][:6];Y=R[i][8] if len(R[i])>8 else 0
        for nm,(k,at,sg,a,b) in dict(back=(2,z0,-1,x0,x1),left=(0,x0,-1,z0,z1),front=(2,z1,1,x0,x1),right=(0,x1,1,z0,z1)).items():
            u=np.arange(a+.06,b-.05,.05);pt=lambda t,y,q:[q,y,t] if k==2 else [t,y,q];d=[0,0,sg] if k==2 else [sg,0,0]
            near=np.array([(ray([pt(at-sg*.5,Y+y,q+e) for y in np.linspace(.12,1.08,49) for e in(-.05,0,.05)],d)<1.0) for q in u]);low=near[:,:81].any(1);any_=near[:,81:].any(1) # knee to waist
            drop=np.array([ray([pt(at+sg*.40,Y+.9,q)],[0,-1,0])[0]-.9 for q in u]);drop=np.minimum(drop,Y+gy);floor=np.array([ray([pt(at-sg*.2,Y+.6,q)],[0,-1,0])[0]<.75 for q in u])
            for r in runs(u,(~any_)&(drop>.5)&floor):print(f'{h}: {n} {nm} NO RAIL {r[0]:.2f}..{r[1]:.2f}, drop {drop[(u>=r[0])&(u<=r[1])].max():.2f}')
            for r in runs(u,any_&~low&(drop>.5)&floor):print(f'{h}: {n} {nm} open below the rail {r[0]:.2f}..{r[1]:.2f}')
