import sys;sys.path.insert(0,'/home/user/town')
import time;t=time.time()
import ground as g,numpy as np,cv2
print(round(time.time()-t,1),g.H1.min(),g.H1.max());H=g.H1
gy,gx=np.gradient(H);sh=np.clip(.62-.35*gx-.35*gy,0,1);im=cv2.applyColorMap(np.clip(H*8+20,0,255).astype('u1'),cv2.COLORMAP_VIRIDIS).astype(float)*(.3+.9*sh[...,None]);cv2.imwrite('/home/user/town/h.png',cv2.resize(np.clip(im,0,255).astype('u1'),None,fx=2,fy=2));print('steep',np.percentile(np.hypot(gx,gy),[50,90,97,99,100]))
