"""Draws a spray of small leaves for trees and shrubs -> site/mats/pic_leaf_d.jpg (red: shade, green: where the leaf is)"""
import numpy as np,cv2
r=np.random.default_rng(3);n=1024;R=np.full((n,n),110,'f4');G=np.zeros((n,n),'f4')
def leaf(x,y,a,l,w,sh):
    t=np.linspace(0,1,14);e=w*np.sin(np.pi*t**.8)*(1-.25*t);d=np.array([np.cos(a),np.sin(a)]);p=np.array([-d[1],d[0]]);b=r.uniform(-.25,.25)*l*t[:,None]**2*p
    c=np.array([x,y])+d*(l*t)[:,None]+b;L=np.r_[c+p*e[:,None],(c-p*e[:,None])[::-1]].astype('i4');cv2.fillPoly(G,[L],255,cv2.LINE_AA);cv2.fillPoly(R,[L],sh,cv2.LINE_AA)
    H=np.r_[c,(c-p*e[:,None])[::-1]].astype('i4');cv2.fillPoly(R,[H],sh*.80,cv2.LINE_AA);cv2.polylines(R,[c.astype('i4')],False,sh*1.18,3,cv2.LINE_AA)
def twig(x,y,a,l,k):
    for i in range(k):
        t=(i+.5)/k;px,py=x+np.cos(a)*l*t,y+np.sin(a)*l*t
        for q in(-1,1):leaf(px,py,a+q*r.uniform(.6,1.1),r.uniform(95,140)*(1.05-.35*t),r.uniform(24,34)*(1.05-.3*t),r.uniform(105,225))
    leaf(x+np.cos(a)*l*.95,y+np.sin(a)*l*.95,a,110,26,r.uniform(150,220));cv2.line(G,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),255,7,cv2.LINE_AA);cv2.line(R,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),60,7,cv2.LINE_AA)
for j in range(9):
    a=j*2*np.pi/9+r.uniform(-.25,.25);twig(512+np.cos(a)*40,512+np.sin(a)*40,a,r.uniform(250,345),4)
G[:12]=G[-12:]=0;G[:,:12]=G[:,-12:]=0
I=np.stack([np.zeros_like(R),G,R],2);I=cv2.resize(cv2.GaussianBlur(I,(3,3),.8),(512,512),interpolation=cv2.INTER_AREA);cv2.imwrite('site/mats/pic_leaf_d.jpg',np.clip(I,0,255).astype('u1'),[1,88])
