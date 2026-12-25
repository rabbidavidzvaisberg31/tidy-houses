import sys,numpy as np;from gl import load;from PIL import Image,ImageDraw;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh;from multiprocessing import Pool
def one(n):
    p=load(n);R=220;o=0;P=np.concatenate([q['P'] for q in p]);F=[]
    for q in p:F.append(q['F']+o);o+=len(q['P'])
    F=np.concatenate(F);U=np.concatenate([q['U'] for q in p]);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;k=np.linalg.norm(hi-lo)/2;s=rs.EmbreeScene();TriangleMesh(s,((P-c)/k)[F].astype('f4'));im=Image.new('RGB',(3*R,R));T=p[0]['mat'].baseColorTexture;T=None if T is None else np.asarray(T.convert('RGB'))
    for j,(yaw,pit) in enumerate(((0,0),(np.pi/2,0),(.6,.35))):
        x,y=np.meshgrid(np.linspace(-1,1,R),np.linspace(1,-1,R));cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pit),np.sin(pit);f=-np.array([sy*cp,sp,cy*cp]);r=np.array([cy,0,-sy]);u=np.cross(r,f)
        O=(x.reshape(-1,1)*r+y.reshape(-1,1)*u-f*3).astype('f4');D=np.tile(f,(R*R,1)).astype('f4');h=s.run(O,D,output=1);i=h['primID'];g=i>=0;t=F[i[g]];w=np.stack([1-h['u'][g]-h['v'][g],h['u'][g],h['v'][g]],1);n_=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]]);n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-12;l=.35+.75*np.clip(np.abs(n_@(-f*.7+u*.5-r*.4)),0,1);col=np.full((g.sum(),3),200.)
        if T is not None:uv=(U[t]*w[:,:,None]).sum(1);col=T[(uv[:,1]%1*(T.shape[0]-1)).astype(int),(uv[:,0]%1*(T.shape[1]-1)).astype(int)].astype(float)
        a=np.full((R*R,3),90.);a[g]=col*l[:,None];im.paste(Image.fromarray(np.clip(a,0,255).astype('u1').reshape(R,R,3)),(j*R,0))
    ImageDraw.Draw(im).text((4,4),n,fill=(255,255,0));return im
N=sys.argv[2:]
with Pool(2) as q:L=q.map(one,N)
W=Image.new('RGB',(3*660+8,-(-len(L)//3)*224))
for i,m in enumerate(L):W.paste(m,(i%3*664,i//3*224))
W.save(sys.argv[1])
