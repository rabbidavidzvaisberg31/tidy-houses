import sys,numpy as np; from gl import *; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; from PIL import ImageDraw; from multiprocessing import Pool
S=190
def ren(n):
    im=Image.new('RGB',(S,S+14),'white')
    try:
        ps=load(n);P,N,U,F,m=join(ps);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;r=np.linalg.norm(hi-lo)/2;s=rs.EmbreeScene();TriangleMesh(s,P[F].astype('f4'))
        d=np.array([-.55,-.4,-.75]);d/=np.linalg.norm(d);x=np.cross(d,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(x,d);a=np.linspace(-1,1,S)*r*1.02;X,Y=np.meshgrid(a,-a)
        O=(c-d*r*4+X.reshape(-1,1)*x+Y.reshape(-1,1)*y).astype('f4');h=s.run(O,np.tile(d.astype('f4'),(S*S,1)),output=1)
        t=h['primID'];ok=t>=0;C=np.full((S*S,3),245.);f=F[t[ok]];u,v=h['u'][ok],h['v'][ok];w=np.stack([1-u-v,u,v],1)[:,:,None];uv=(U[f]*w).sum(1);nn=(N[f]*w).sum(1)
        col=np.full((ok.sum(),3),180.);mi=m[t[ok]]
        for i,p in enumerate(ps):
            T=getattr(p['mat'],'baseColorTexture',None);k=mi==i
            if T is not None and k.any(): A=np.asarray(T.convert('RGB').resize((512,512)));q=(uv[k]%1*511).astype(int);col[k]=A[q[:,1],q[:,0]]
        L=np.array([.3,.8,.55]);col=col*(.45+.75*np.clip(nn@L,0,1))[:,None];C[ok]=col;im.paste(Image.fromarray(C.clip(0,255).reshape(S,S,3).astype('u1')),(0,0))
        ImageDraw.Draw(im).text((2,S),f"{n[:20]} {hi[0]-lo[0]:.1f}x{hi[1]-lo[1]:.1f}x{hi[2]-lo[2]:.1f}",fill='black')
        return im,f"{n} parts{len(ps)} tri{len(F)}"
    except Exception as e: ImageDraw.Draw(im).text((2,80),n+str(e)[:30],fill='red');return im,n+' '+repr(e)[:80]
if __name__=='__main__':
    L=[n for n in open('pick.txt').read().split() if os.path.exists(f'dl/{n}/ok')]
    with Pool(4) as p:R=p.map(ren,L,chunksize=2)
    print(' | '.join(x[1] for x in R));w=10
    for pg in range(0,len(R),60):
        q=R[pg:pg+60];o=Image.new('RGB',(w*S,((len(q)+w-1)//w)*(S+14)),'white')
        for i,(im,_) in enumerate(q):o.paste(im,(i%w*S,i//w*(S+14)))
        o.save(f'/tmp/claude-0/s/865137171667/scratchpad/sheet{pg//60}.png')
