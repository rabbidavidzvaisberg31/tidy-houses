"""The baked light of a lot made four times coarser for the far version: every flat face keeps a patch of its own with a rim, so no dark line shows where two of them meet."""
import numpy as np,cv2
def coarse(im,groups,d=4,W=512):   # groups: [(corners x 4: texture spot, light spot; triangles)]; -> picture, [light spots]
    H,w=im.shape[:2];R=[];own=[]
    for X,I in groups:   # faces that touch in the picture belong to one patch
        U=np.c_[X[:,2]*w-.5,X[:,3]*H-.5];F=I.reshape(-1,3);lo=U[F].min(1);hi=U[F].max(1);f=np.arange(len(F))
        def root(i):
            while f[i]!=i:f[i]=f[f[i]];i=f[i]
            return i
        bx=np.c_[lo,hi];uq,ix=np.unique(np.round(bx,2),axis=0,return_inverse=True);ix=ix.ravel();m=len(uq);f=np.arange(m)
        for i in range(m):
            t=np.flatnonzero((uq[:,0]<=uq[i,2]+1)&(uq[:,2]>=uq[i,0]-1)&(uq[:,1]<=uq[i,3]+1)&(uq[:,3]>=uq[i,1]-1))
            for j in t[t>i]:f[root(j)]=root(i)
        rt=np.array([root(i) for i in range(m)]);p=np.zeros(len(X),int)-1;p[F]=rt[ix][:,None]
        ids={}
        for r in np.unique(rt):q=uq[rt==r];ids[r]=len(R);R.append([q[:,0].min(),q[:,1].min(),q[:,2].max(),q[:,3].max()])
        own.append(np.array([ids.get(v,-1) for v in p]))
    R=np.array(R).round();n=np.maximum(2,np.ceil((R[:,2:]-R[:,:2])/d).astype(int)+1);n[:,0]=np.minimum(n[:,0],W-2);od=np.lexsort((-n[:,0],-n[:,1]));at=np.zeros((len(R),2),int);x=y=rh=0
    for i in od:
        a,b=n[i]+2
        if x+a>W:x=0;y+=rh;rh=0
        at[i]=x+1,y+1;x+=a;rh=max(rh,b)
    G=max(1,y+rh);out=np.zeros((G,W,3),'u1')
    for i in range(len(R)):
        x0,y0,x1,y1=R[i].astype(int);s=im[y0:y1+1,x0:x1+1].astype('f4');a,b=n[i];kx,ky=(x1-x0)/(a-1),(y1-y0)/(b-1);s=cv2.GaussianBlur(s,(0,0),sigmaX=max(.01,kx*.4),sigmaY=max(.01,ky*.4),borderType=cv2.BORDER_REPLICATE);gx,gy=np.meshgrid(np.clip(np.arange(-1,a+1),0,a-1)*kx,np.clip(np.arange(-1,b+1),0,b-1)*ky);t=cv2.remap(s,gx.astype('f4'),gy.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);cx,cy=at[i];out[cy-1:cy+b+1,cx-1:cx+a+1]=np.clip(np.round(t),0,255)
    Y=[]
    for (X,I),o in zip(groups,own):
        X=X.copy();k=o>=0;r=R[o[k]];q=n[o[k]];U=np.c_[X[k,2]*w-.5,X[k,3]*H-.5];f=np.clip((U-r[:,:2])/np.maximum(r[:,2:]-r[:,:2],1e-6),0,1);X[k,2:]=(at[o[k]]+f*(q-1)+.5)/[W,G];Y.append(X.astype('<f4'))
    return out,Y
