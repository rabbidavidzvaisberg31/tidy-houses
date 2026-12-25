"""Draws a mown lawn seen from above that repeats without a seam, and shrinks the brick picture -> site/mats/pic_lawn_d.jpg, pic_brick_d.jpg"""
import numpy as np,cv2
r=np.random.default_rng(4);n=1024;I=np.zeros((n,n,3),np.float32);I[:]=(16,30,24)   # soil in the gaps (blue, green, red)
noise=cv2.resize(r.random((8,8)).astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC)
for lay in range(5):
    for _ in range(9000):
        x,y=r.uniform(0,n,2);a=r.uniform(0,2*np.pi);l=r.uniform(26,62)*(1-.08*lay);b=r.uniform(-.7,.7);t=lay/4
        c=np.array([26+22*r.random(),88+40*r.random(),62+36*r.random()])*(.48+.62*t);
        if r.random()<.05:c=np.array([70,140,150])*(.5+.5*t)   # a dry blade
        p=np.array([[x,y],[x+np.cos(a)*l*.5,y+np.sin(a)*l*.5],[x+np.cos(a+b)*l,y+np.sin(a+b)*l]])
        for dx in(0,-n,n):
            for dy in(0,-n,n):
                q=p+[dx,dy]
                if q.max(0).min()<-4 or q.min(0).max()>n+4 or q[:,0].max()<0 or q[:,1].max()<0:continue
                w=int(r.integers(2,5));cv2.line(I,tuple(map(int,q[0])),tuple(map(int,q[1])),tuple(map(float,c*.82)),w,cv2.LINE_AA);cv2.line(I,tuple(map(int,q[1])),tuple(map(int,q[2])),tuple(map(float,c*1.08)),max(1,w-1),cv2.LINE_AA)
cv2.imwrite('site/mats/pic_lawn_d.jpg',cv2.resize(I,(768,768),interpolation=cv2.INTER_AREA),[1,84])
b=cv2.resize(cv2.imread('tx/red_brick_03_d.jpg'),(512,512),interpolation=cv2.INTER_AREA);cv2.imwrite('site/mats/pic_brick_d.jpg',b,[1,84])
g=cv2.resize(cv2.imread('tx/gravel_floor_02_d.jpg'),(512,512),interpolation=cv2.INTER_AREA);cv2.imwrite('site/mats/pic_grav_d.jpg',g,[1,82])
r=np.random.default_rng(9);n=768;S=r.normal(0,1,(n,n)).astype('f4');q=np.fft.fft2(S);fy,fx=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n,indexing='ij');f=np.hypot(fx,fy)+1e-6
band=lambda a,b:(lambda z:z/z.std())(np.real(np.fft.ifft2(q*np.exp(-(np.log(f/a)/b)**2))))
rip=(lambda z:z/z.std())(np.real(np.fft.ifft2(q*np.exp(-((np.abs(fy)-13)/3.2)**2-(fx/5.)**2))));h=band(6,.8)*.5+rip*.75+band(70,.7)*.35;dy=np.roll(h,-1,0)-np.roll(h,1,0);v=.80+.035*band(4,.7)+dy*.55+S*.045
s=np.stack([v*.62,v*.79,v*.92],2)+(r.random((n,n,1))>.996)*-.18;cv2.imwrite('site/mats/pic_sand_d.jpg',np.clip(s*255,0,255).astype('u1'),[1,84])
