"""quick look at the cars: python3 carview.py out.png name..."""
import sys,numpy as np,kitcar as K;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh;from PIL import Image;from multiprocessing import Pool
CO=dict(walnut=(.25,.13,.07),card=(.75,.75,.75),leather=(.6,.6,.6),canvas=(.6,.6,.6),enamel=(.8,.8,.78),steel=(.6,.6,.62),oak=(.5,.33,.2),plas=(.8,.8,.8),black=(.03,.03,.03),clear=(.6,.7,.75),glow=(.95,.8,.6),carroof=(.82,.8,.74),brass=(.7,.5,.25),alu=(.7,.7,.72),gloss=(.10,.22,.42),carglass=(.02,.025,.03),carlamp=(.85,.9,.95),cartail=(.5,.02,.02),carblk=(.03,.03,.033),tyre=(.025,.025,.027),carsil=(.6,.6,.62),carmir=(.7,.8,.9))
def shot(m,az,el,fov=.30,W=620,H=360,y=.68):
    V=[];N=[];C=[]
    for k,l in m.p.items():
        for P,F,U,c,n in l:n=K.smooth(P,F) if n is None else n;V.append(P[F]);N.append(n[F]);C.append(np.broadcast_to(np.asarray(CO[k])*np.asarray(c),P.shape)[F[:,0]])
    V,N,C=map(np.concatenate,(V,N,C));s=rs.EmbreeScene();TriangleMesh(s,V.astype('f4'));a,e=np.radians([az,el]);d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]);t=np.array([0,y,0]);y0_=y;o=t+d*10;r=np.cross([0,1,0],d);r/=np.linalg.norm(r);u=np.cross(d,r)
    y,x=np.mgrid[0:H,0:W];q=((x-W/2)/(W/2))[...,None]*r*fov-((y-H/2)/(W/2))[...,None]*u*fov-d;q=q.reshape(-1,3);q/=np.linalg.norm(q,axis=1,keepdims=True);O=np.tile(o,(len(q),1))
    h=s.run(O.astype('f4'),q.astype('f4'),query='INTERSECT',output=1);g=h['primID'];ok=g>=0;uv=np.c_[h['u'],h['v']];I=np.full((len(q),3),.55)
    gg=g[ok];b=uv[ok];n=N[gg,0]*(1-b[:,:1]-b[:,1:])+N[gg,1]*b[:,:1]+N[gg,2]*b[:,1:];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;L=np.array([.5,.75,.45]);L/=np.linalg.norm(L);p=O[ok]+q[ok]*h['tfar'][ok][:,None]+n*.004
    sh=s.run(p.astype('f4'),np.tile(L,(len(p),1)).astype('f4'),query='OCCLUDED')!=0;sh=1-(s.run(p.astype('f4'),np.tile(L,(len(p),1)).astype('f4'))>=0);rf=q[ok]-2*(q[ok]*n).sum(1)[:,None]*n;sky=np.clip(rf[:,1]*1.5+.1,0,1)[:,None]*np.array([.65,.75,.9])+.08;fr=.05+.6*(1-np.clip(-(q[ok]*n).sum(1),0,1))**4
    I[ok]=C[gg]*(np.clip(n@L,0,1)*sh*2.0+.35+.35*n[:,1])[:,None]+sky*fr[:,None];return (np.clip(I,0,1)**(1/2.2)*255).astype('u1').reshape(H,W,3)
def row(k):
    import kitveh as V;m=V.make(k);P=np.concatenate([P for l in m.p.values() for P,*_ in l]);R=np.ptp(P,0);f=max(R[2],R[0],R[1]*1.6)/5.2*.30;y=(P[:,1].max()+P[:,1].min())/2;return np.concatenate([shot(m,35,14,f,y=y),shot(m,90,5,f,y=y),shot(m,205,16,f,y=y)],1)
if __name__=='__main__':
    with Pool(3) as p:Image.fromarray(np.concatenate(p.map(row,sys.argv[2:] or list(K.CARS)))).save(sys.argv[1])
