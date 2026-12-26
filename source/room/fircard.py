"""Draws a fir branch seen from above, base at the top edge -> site/mats/pic_fir_d.jpg (red: shade, green: where the needles are)"""
import numpy as np,cv2
r=np.random.default_rng(8);n=1024;R=np.full((n,n),110,'f4');G=np.zeros((n,n),'f4')
def ln(a,b,w,sh):cv2.line(G,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),255,w,cv2.LINE_AA);cv2.line(R,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),sh,w,cv2.LINE_AA)
def twig(p,a,l,nl,w=4,sub=0):
    d=np.array([np.cos(a),np.sin(a)]);k=int(l/3.6)
    for i in range(k):
        q=p+d*l*(i+.5)/k;f=(1-.4*i/k)
        for s in(-1,1):t=a+s*r.uniform(.6,1.0);ln(q,q+np.array([np.cos(t),np.sin(t)])*nl*f*r.uniform(.75,1.1),3,float(r.uniform(85,235)))
    ln(p,p+d*l*.97,w,60.)
    if sub:
        for i in range(int(l/62)):
            t=.16+.74*i/max(1,int(l/62))
            for s in(-1,1):twig(p+d*l*t,a+s*r.uniform(.6,.85),l*(1-t)*.42*r.uniform(.8,1.1)+14,nl*.9,3)
D=np.pi/2;twig(np.array([512.,-10]),D,1000,20,9)
for i in range(12):
    t=.02+.92*i/12
    for s in(-1,1):twig(np.array([512.,1000*t+r.uniform(-16,16)]),D-s*r.uniform(.78,1.0),(500*(1-t)**.72+50)*r.uniform(.72,1.05),19,5,1)
G[-10:]=0;G[:,:10]=G[:,-10:]=0
I=np.stack([np.zeros_like(R),G,R],2);I=cv2.resize(I,(512,512),interpolation=cv2.INTER_AREA);cv2.imwrite('site/mats/pic_fir_d.jpg',np.clip(I,0,255).astype('u1'),[1,84])
