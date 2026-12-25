"""Looks for two faults in a house's shape: faces lying in the very same plane (they flicker) and slits you can see through.
python3 check.py <pickle> ; pickle: list of (name, colour name, P, F) in one frame"""
import numpy as np,pickle,sys
from shapely.geometry import Polygon; from shapely.strtree import STRtree; from shapely.ops import unary_union
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
def coplanar(items,tol=.0025,area=.0008,show=40):
    P=np.concatenate([p[F] for _,_,p,F in items]);own=np.concatenate([np.full(len(F),i) for i,(_,_,_,F) in enumerate(items)])
    n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);l=np.linalg.norm(n,axis=1);ok=l>2e-4;P,own,n=P[ok],own[ok],n[ok]/l[ok][:,None]
    S=rs.EmbreeScene();TriangleMesh(S,P.astype('f4'));d=(P[:,0]*n).sum(1);g={}
    for i,k in enumerate(map(tuple,np.c_[(n*50).round().astype(int)])):g.setdefault(k,[]).append(i)
    out={}
    for k,I in g.items():
        I=np.array(I);
        if len({own[i] for i in I})<2:continue
        m=n[I[0]];a=np.array([0,1.,0]) if abs(m[1])<.9 else np.array([1.,0,0]);u=np.cross(a,m);u/=np.linalg.norm(u);v=np.cross(m,u);I=I[np.argsort(d[I])];D=d[I];s=0
        # runs of faces at nearly the same depth
        cuts=np.nonzero(np.diff(D)>tol)[0]+1
        for J in np.split(I,cuts):
            if len({own[i] for i in J})<2:continue
            pol=[Polygon(np.c_[P[i]@u,P[i]@v]) for i in J];t=STRtree(pol)
            for a_,q in enumerate(pol):
                for b_ in t.query(q):
                    if b_<=a_ or own[J[a_]]==own[J[b_]] or items[own[J[a_]]][1]==items[own[J[b_]]][1]:continue
                    if abs(d[J[a_]]-d[J[b_]])>tol:continue
                    w=q.intersection(pol[b_])
                    if w.area<area or w.buffer(-.004).is_empty:continue
                    c=w.representative_point();p=u*c.x+v*c.y+m*d[J[a_]]
                    # can anybody see it?
                    r=np.random.RandomState(1).normal(size=(40,3));r/=np.linalg.norm(r,axis=1)[:,None];r=np.where(((r@m)<0)[:,None],-r,r);f=S.run(np.tile(p+m*.006,(40,1)).astype('f4'),r.astype('f4'),query='DISTANCE')
                    if (f>.35).sum()<3:continue
                    e=out.setdefault((items[own[J[a_]]][0],items[own[J[b_]]][0]),[0,p.round(2).tolist(),m.round(2).tolist()]);e[0]+=w.area
    for k,e in sorted(out.items(),key=lambda t:-t[1][0])[:show]:print('  SAME PLANE',*k,'%.3f m2'%e[0],'at',e[1],'facing',e[2])
    return len(out)
def slits(items,opens,H=1.6,show=40):   # opens: (side, from, to, bottom, top, where): shoot into and just round every opening from many sides
    P=np.concatenate([p[F] for _,_,p,F in items]);S=rs.EmbreeScene();TriangleMesh(S,P.astype('f4'));bad=0
    for w,a,b,lo,hi,at in opens:
        q=1 if w>1 else -1;X,Y=np.meshgrid(np.arange(a-.12,b+.12,.006),np.arange(max(lo,-.6)+.012,hi+.12,.02));X=X.ravel();Y=Y.ravel();tot=0;wh=None
        for ang in(-60,-35,0,35,60):
            for el in(-12,0,18):
                d=np.array([np.sin(np.radians(ang)),np.tan(np.radians(el)),-q*np.cos(np.radians(ang))]);d/=np.linalg.norm(d)
                O=np.c_[X,Y,np.full(len(X),at+q*.0)];O=O-d*.45;D=np.tile(d,(len(X),1))
                if w in(1,3):O=O[:,[2,1,0]];D=D[:,[2,1,0]]
                f=S.run(O.astype('f4'),D.astype('f4'),query='DISTANCE');m=f>1.4
                if m.sum()>3:tot+=m.sum();wh=wh or (ang,el,float(X[m][0].round(3)),float(Y[m][0].round(3)))
        if tot:bad+=1;print('  SLIT side',w,'%.2f..%.2f'%(a,b),'high %.2f..%.2f'%(lo,hi),'at %.2f'%at,'rays',tot,wh)
    return bad
if __name__=='__main__':
    d=pickle.load(open(sys.argv[1],'rb'));print(sys.argv[1].split('/')[-1],'same-plane',coplanar(d['items']),'slits',slits(d['items'],d.get('opens',[])) if d.get('opens') else '')
