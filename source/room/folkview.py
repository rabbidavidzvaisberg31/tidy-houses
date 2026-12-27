"""look at a list of (P,F,color[,N]) pieces with soft light"""
import numpy as np,make as K;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
def shot(L,az=20,el=5,W=360,H=460,at=None,R=None,fl=5.):
    V=[];N=[];C=[]
    for q in L:
        P,F,c=q[:3];n=q[3] if len(q)>3 and q[3] is not None else K.smooth(P,F);V.append(P[F]);N.append(n[F]);c=np.asarray(c,float);C.append((np.broadcast_to(c,P.shape))[F])
    V,N,C=map(np.concatenate,(V,N,C));lo,hi=V.min((0,1)),V.max((0,1));t=(lo+hi)/2 if at is None else np.array(at,float);R=R or np.linalg.norm(hi-lo)/2
    s=rs.EmbreeScene();TriangleMesh(s,V.astype('f4'));a,e=np.radians([az,el]);d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]);r=np.cross([0,1,0],d);r/=np.linalg.norm(r);u=np.cross(d,r);o=t+d*R*fl;fv=1.05/fl
    y,x=np.mgrid[0:H,0:W];q=((x-W/2)/(H/2))[...,None]*r*fv-((y-H/2)/(H/2))[...,None]*u*fv-d;q=q.reshape(-1,3);q/=np.linalg.norm(q,axis=1,keepdims=True);I=np.full((len(q),3),.62)
    h=s.run(np.tile(o,(len(q),1)).astype('f4'),q.astype('f4'),query='INTERSECT',output=1);g=h['primID'];ok=g>=0;gg=g[ok];b=np.c_[h['u'],h['v']][ok];B=np.c_[1-b.sum(1),b]
    n=(N[gg]*B[...,None]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;c=(C[gg]*B[...,None]).sum(1);p=o+q[ok]*h['tfar'][ok][:,None]+n*.003
    k=r*-.5+u*.7+d*.75;k/=np.linalg.norm(k);sh=(s.run(p.astype('f4'),np.tile(k,(len(p),1)).astype('f4'))<0)*1.;ao=np.zeros(len(p));rg=np.random.RandomState(0)
    for i in range(10):
        w=n+rg.randn(len(p),3)*.6;w/=np.linalg.norm(w,axis=1,keepdims=True);ao+=(s.run(p.astype('f4'),w.astype('f4'))<0)/10
    hv=k-q[ok];hv/=np.linalg.norm(hv,axis=1,keepdims=True);sp=np.clip((n*hv).sum(1),0,1)**40*.12;rim=(1-np.clip(-(n*q[ok]).sum(1),0,1))**3*.25
    I[ok]=c*((np.clip(n@k,0,1)*sh*.85)[:,None]+(.2+.8*ao)[:,None]*.42+rim[:,None])+(sp*sh)[:,None];return(np.clip(I,0,1)**(1/2.2)*255).astype('u1').reshape(H,W,3)
