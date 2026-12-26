"""A quick look at a house's shape before baking: python3 geoview.py <house> [x,y,z,tx,ty,tz ...] -> scratch/gv_<house>.png"""
import numpy as np,pickle,sys;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh;from PIL import Image
S='/tmp/claude-0/s/865137171667/scratchpad/';h=sys.argv[1];it=pickle.load(open(S+f'geo_{h}.pkl','rb'))['items']
V=[list(map(float,a.split(','))) for a in sys.argv[2:]] or [[13,5,17,0,1,0],[-13,4,-17,0,1,0],[0,24,14,0,0,-1],[3,1.6,14,0,1.3,0]]
C={'stain':(.5,.2,.5),'brass':(.75,.55,.15),'ext':(.75,.70,.62),'white':(.8,.8,.78),'walnut':(.25,.14,.08),'oak':(.55,.38,.22),'black':(.05,.05,.05),'brickt':(.5,.25,.18),'soil':(.12,.08,.05),'ext.0':(.72,.66,.55),'ext.1':(.25,.50,.50),'ext.2':(.62,.60,.56),'ext.3':(.45,.38,.30),'ext.4':(.75,.70,.62),'iron':(.05,.05,.05)}
P=np.concatenate([p[F] for _,_,p,F in it]).astype('f4');col=np.concatenate([np.tile(C.get(m,(.7,.6,.5) if m.endswith('.5') else (.7,.7,.68)),(len(F),1)) for _,m,_,F in it]);n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
gy=min(float(P[:,:,1].min()),0);G=np.array([[[-60,gy,-60],[60,gy,60],[60,gy,-60]],[[-60,gy,-60],[-60,gy,60],[60,gy,60]]],'f4');P=np.concatenate([P,G]);col=np.r_[col,[[.45,.5,.3]]*2];n=np.r_[n,[[0,1,0]]*2]
sc=rs.EmbreeScene();TriangleMesh(sc,P);sun=np.array([.45,.65,.6]);sun/=np.linalg.norm(sun);W,H=640,420;im=[]
for x,y,z,a,b,c in V:
    e=np.array([x,y,z],float);f=np.array([a,b,c])-e;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);acc=0
    for k in range(2):
        X,Y=np.meshgrid((np.arange(W)+.25+.5*k)/W*2-1,1-(np.arange(H)+.25+.5*k)/H*2);d=f+X[...,None]*r*.75+Y[...,None]*u*.75*H/W;d=d.reshape(-1,3);d/=np.linalg.norm(d,axis=1,keepdims=True);o=np.tile(e,(len(d),1)).astype('f4');q=sc.run(o,d.astype('f4'),output=1);t=q['primID'];hit=t>=0;c_=np.tile([.6,.75,.9],(len(d),1)).astype(float);i=np.nonzero(hit)[0];pt=o[i]+d[i]*q['tfar'][i][:,None];nn=n[t[i]];nn=np.where(((nn*d[i]).sum(1)>0)[:,None],-nn,nn);s=sc.run((pt+nn*.01).astype('f4'),np.tile(sun,(len(i),1)).astype('f4'),query='DISTANCE')>90;up=.35+.15*nn[:,1];c_[i]=col[t[i]]*(up+np.maximum(0,nn@sun)*s*.75)[:,None]*1.3;acc=acc+c_
    im.append((np.clip(acc/2,0,1)**(1/2.2)*255).astype('u1').reshape(H,W,3))
im+=[im[-1]*0]*(len(im)%2);Image.fromarray(np.concatenate([np.concatenate(im[i:i+2],1) for i in range(0,len(im),2)])).save(S+f'gv_{h}.png')
