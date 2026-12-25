import numpy as np,json; from PIL import Image
S=512
def im(n,k,m='RGB'):return np.asarray(Image.open(f'tx/{n}_{k}.jpg').convert(m).resize((S,S),Image.LANCZOS)).astype(float)/255
def sv(a,p,q,c):Image.fromarray(np.clip(a*255+.5,0,255).astype('u1')).save(f'site/mats/{p}.jpg',quality=q,subsampling=c,optimize=True)
T=dict(linen=('rough_linen',.5,'f'),cotton=('cotton_jersey',.35,'f'),velvet=('velour_velvet',.6,'f'),teddy=('curly_teddy_natural',.45,'f'),knit=('knitted_fleece',.3,'f'),cord=('ribbed_corduroy',.35,'f'),jute=('hessian_230',.35,'c'),terry=('terry_cloth',.3,'f'),denim=('denim_fabric_03',.4,'f'),wool=('poly_wool_herringbone',.35,'f'),leather=('leather_white',.4,'f'),oak=('oak_veneer_01',1.1,'w',1.25),walnut=('walnut_veneer',1.0,'w',.62),bamboo=('bamboo_veneer',.7,'w',1.25),
 floor0=('laminate_floor_02',2.0,'w',1.12),floor1=('laminate_floor_03',2.0,'w',.95),floor2=('herringbone_parquet',1.5,'w',1.15),floor3=('wood_floor',2.0,'w',.85),wall=('beige_wall_001',1.2,'f'))
M={}
for k,v in T.items():
    n,rep,kind=v[:3];d=im(n,'d')**2.2
    if kind=='f':
        l=d@np.array([.3,.59,.11]);l=l/l.mean();l=np.clip(1+(l-1)*(.8 if k!='wall' else .5),.25,1.9)*.62;d=np.repeat(l[:,:,None],3,2)
    elif kind=='w':
        g=d.mean((0,1));d=d*v[3];
        if k=='floor0':d=d*np.array([1.05,1,.93])
    sv(d**(1/2.2),k+'_d',86,1);a=im(n,'n');r=im(n,'a')[:,:,1];sv(np.stack([a[:,:,0],a[:,:,1],r],2),k+'_n',88,0)
    M[k]=dict(t=k,rep=rep,fab=1 if kind=='f' and k!='wall' else 0,c=[1,1,1] if kind!='f' else [1.42]*3,r=1,m=0)
y,x=np.mgrid[0:S,0:S]/S;rg=np.random.RandomState(3)
# synthetic seamless marble and grain
f=np.fft.fftfreq(S)[:,None]**2+np.fft.fftfreq(S)[None]**2;ns=lambda p:(lambda a:(a-a.mean())/a.std())(np.fft.ifft2(np.fft.fft2(rg.randn(S,S))/(f+1e-5)**(p/2)).real)
v=np.exp(-np.abs(ns(1.9)+.25*ns(1.2))*9);w=np.exp(-np.abs(ns(1.7))*22);l=.80-.34*v*np.clip(ns(1.6)*.5+.5,0,1)-.12*w;sv(np.stack([l,l*.995,l*.985],2)**(1/2.2),'stone_d',88,1);sv(np.stack([0*l+.5,0*l+.5,0*l+.22],2),'stone_n',80,0);M['stone']=dict(t='stone',rep=.9,fab=0,c=[1,1,1],r=1,m=0)
g=ns(.6);b=np.clip(.5+.22*ns(.0)*0+.28*np.sign(np.sin(0)+g)*np.abs(g)**.6,0,1);from scipy.ndimage import maximum_filter,gaussian_filter
c=rg.rand(S,S);pk=(c==maximum_filter(c,size=15,mode='wrap')).astype(float);h=gaussian_filter(pk,4.2,mode='wrap');h/=h.max();gx=np.roll(h,1,1)-np.roll(h,-1,1);gy=np.roll(h,1,0)-np.roll(h,-1,0);sv(np.repeat((.25+.75*h)[:,:,None],3,2)**(1/2.2),'grain_d',86,1);sv(np.stack([.5+gx*5,.5-gy*5,0*h+.65],2),'grain_n',88,0);M['grain']=dict(t='grain',rep=.16,fab=0,c=[1,1,1],r=1,m=0)
M['canvas']={**M['linen'],'rep':.3};M['rattan']={**M['jute'],'rep':.22,'c':[1.25,1.1,.9]}
P=lambda c,r,m=0,**k:dict(c=c,r=r,m=m,fab=0,rep=1,**k)
M.update(white=P([.80,.79,.77],.42),black=P([.022,.022,.024],.42),brass=P([.78,.56,.27],.28,1),alu=P([.75,.76,.78],.35,1),ceramic=P([.82,.80,.77],.22),gloss=P([1,1,1],.08),carglass=P([.016,.020,.023],.03),carlamp=P([.80,.84,.86],.08),cartail=P([.42,.015,.012],.08),carblk=P([.022,.022,.023],.5),carsil=P([.60,.61,.63],.30,1),carmir=P([.75,.80,.84],.05,1),tyre=P([.020,.020,.021],.88),carroof=P([.82,.80,.74],.08),enamel=P([.82,.82,.8],.32),card=P([.75,.75,.75],.6),paper=P([.85,.84,.8],.8),soil=P([.05,.035,.025],.95),shade=P([.86,.80,.70],.9,glow=.55),glow=P([1,.85,.62],.5,glow=3.),mirror=P([.93,.94,.95],.02,1),clear=P([.9,.95,.97],.06,glass=1))
M['ctop']={**M['stone'],'r':.5};M['front']=P([.80,.79,.77],.38)
from PIL import ImageEnhance
Image.MAX_IMAGE_PIXELS=None
def pic(k,n,cx,cy,w,asp):
    a=Image.open(f'hd/{n}.jpg').convert('RGB');W,H=a.size;pw=int(w*W);ph=int(pw/asp);x=int(cx*W-pw/2);yy=int(cy*H-ph/2);x=max(0,min(W-pw,x));a=a.crop((x,yy,x+pw,yy+ph)).resize((512,int(512/asp)) if asp>1 else (int(512*asp),512),Image.LANCZOS);a.save(f'site/mats/pic_{k}_d.jpg',quality=88);M['pic_'+k]=dict(t='pic_'+k,rep=0,fab=0,c=[1,1,1],r=.35,m=0,pic=1)
pic('sea','lakeside',.72,.47,.2,1.5);pic('tree','garden_nook',.57,.36,.16,.71);pic('hills','belfast_farmhouse',.1,.4,.17,.71);pic('forest','bergen',.12,.37,.2,1.45)
json.dump(M,open('site/mats.json','w'),separators=(',',':'))
Image.open('hd/lakeside.jpg').convert('RGB').resize((2048,1024),Image.LANCZOS).save('site/mats/sky.jpg',quality=88)
