"""For the courtyard house, own design: a lime plastered wall painted with flowering plants, each under its own scalloped arch -> site/mats, finishes.json"""
import json
if any(f['id']=='fresco' for f in json.load(open('site/finishes.json'))):raise SystemExit('there already')
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'fresco'").replace('1927','56').replace('RandomState(27)','RandomState(56)'))
from math import sin as sn,cos as cs
N=2048;im=Image.new('RGB',(N,N),(236,227,206));D=ImageDraw.Draw(im);RD,GN,DG,BL,OC,PK,CR=(158,62,46),(92,122,78),(62,92,64),(58,88,122),(201,146,58),(196,110,98),(244,238,222)
def el(c,a,b,an,f):t=np.linspace(0,2*np.pi,28);D.polygon([(c[0]+a*cs(q)*cs(an)-b*sn(q)*sn(an),c[1]+a*cs(q)*sn(an)+b*sn(q)*cs(an)) for q in t],fill=f)
def leaf(c,l,w,an,f):   # a pointed leaf
    t=np.linspace(0,1,14);up=[(l*q,w*sn(np.pi*q)**.8) for q in t];P=up+[(x_,-y_) for x_,y_ in up[::-1]];D.polygon([(c[0]+a*cs(an)-b*sn(an),c[1]+a*sn(an)+b*cs(an)) for a,b in P],fill=f);D.line([c,(c[0]+l*.85*cs(an),c[1]+l*.85*sn(an))],fill=CR,width=3)
def flower(c,r,f,k=8):
    for i in range(k):a=i*2*np.pi/k;el((c[0]+r*.58*cs(a),c[1]+r*.58*sn(a)),r*.44,r*.25,a,f)
    for i in range(k):a=(i+.5)*2*np.pi/k;D.line([c,(c[0]+r*.55*cs(a),c[1]+r*.55*sn(a))],fill=CR,width=4)
    el(c,r*.24,r*.24,0,OC);el(c,r*.10,r*.10,0,RD)
D.rectangle([0,0,N,150],fill=(222,196,142));D.rectangle([0,150,N,166],fill=RD);D.rectangle([0,N-44,N,N],fill=RD);D.rectangle([0,N-62,N,N-52],fill=OC)
for i in range(16):c=(N*(i+.5)/16,76);flower(c,44,(RD,BL)[i%2],6);el((c[0]+64,76),13,34,0,GN)
for p in range(2):
    x0,x1=p*N/2+44,(p+1)*N/2-44;c=(x0+x1)/2;r=(x1-x0)/2;yb,ys,rise=N-90,640,400;n=9;t=np.pi*(np.arange(n)+.5)/n;q=r*2.05/n;X=np.linspace(-r,r,600);T=np.full(600,float(ys))
    for a in t:u,v=(r-q*.9)*cs(a),(rise-q)*sn(a);d=q*q-(X-u)**2;T=np.where(d>0,np.minimum(T,ys-v-np.sqrt(np.maximum(d,0))),T)
    P=[(c+a,b) for a,b in zip(X,T)];D.polygon([(x0-44,166),(x1+44,166),(x1+44,ys)]+[(x1,ys)]+P[::-1]+[(x0,ys),(x0-44,ys)],fill=(228,208,164));[D.rectangle([a,ys-2,a+44,N-62],fill=(228,208,164)) for a in(x0-44,x1)];D.line([(x0,yb)]+P+[(x1,yb)],fill=RD,width=20);D.line([(x0,yb),(x1,yb)],fill=RD,width=20);D.line([(x0+24,yb-24)]+[(c+a*.955,b+22) for a,b in zip(X,T)]+[(x1-24,yb-24)],fill=OC,width=7)
    for s in(-1,1):flower((c+s*r*.80,250),62,(BL,RD)[p],8);[leaf((c+s*r*.80,250),120,22,a,GN) for a in(np.pi/2+s*.9,)]
    F1,F2=(RD,PK) if p==0 else (BL,OC);D.polygon([(c-90,yb-30),(c+90,yb-30),(c+120,yb-150),(c+60,yb-190),(c+76,yb-215),(c-76,yb-215),(c-60,yb-190),(c-120,yb-150)],fill=(BL,RD)[p]);D.line([(c-112,yb-140),(c+112,yb-140)],fill=OC,width=10)
    yy=np.linspace(yb-215,560,40);D.line([(c+10*sn(k*.35),v) for k,v in enumerate(yy)],fill=DG,width=14)
    for k,(h,l,f_,rr) in enumerate(((1560,330,F1,82),(1330,365,F2,70),(1090,320,F1,78),(870,220,F2,58))):
        for s in(-1,1):
            t=np.linspace(0,1,24);Q=[(c+s*l*(a**.9),h+90-190*a+110*a**3) for a in t];D.line(Q,fill=DG,width=9);e=Q[-1]
            for j in(5,10,15,19):a=np.arctan2(Q[j+1][1]-Q[j-1][1],Q[j+1][0]-Q[j-1][0]);leaf(Q[j],88,18,a+.75,GN);leaf(Q[j],88,18,a-.75,DG)
            flower(e,rr,f_,8);el((e[0]+s*4,e[1]+rr*1.25),13,24,0,f_)
    for k in range(5):
        for s in(-1,1):leaf((c,1640-k*215),120,24,-np.pi/2+s*.85,GN)
    flower((c,540),104,F1,10)
S_=x.shape[0];A=np.asarray(im.resize((S_,S_),Image.LANCZOS)).astype(float)/255;b=nz(1.,1.,(3,3));q=nz(1.,1.,(60,60));w=np.clip(nz(1.,1.,(12,12))-.7,0,1)[...,None]*.38
A=A*(1-w)+np.array([.925,.895,.82])*w;A=A*(1+.022*b+.016*q)[...,None]
save('fresco','Painted flowering plants','Wallpaper',np.clip(A,0,1),gf(b*.12+q*.05,.8,mode='wrap'),.88+.02*b,1.55,['#ffffff','#f3e2c4','#dfe8e2','#f0d8cc'],1.0,ks=.3)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
