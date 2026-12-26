"""Finishes for the streamlined 1930s: glass tile panels, terrazzo with brass strips, linoleum, burl, fans and a skyline paper -> site/mats, mats.json, finishes.json, fin"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['vitro','terbr','linol','burl','wfans','wjazz','smooth']");exec(src);g=np.random.RandomState(37)
from scipy.spatial import cKDTree
st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));hexc=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)]);pi=np.pi
# ---------- big panes of colored glass, thin joints, every third course a narrow black line
u=(x*4)%1;v=(y*4)%1;e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))/4;f=st(.0006,.0022,e);line=((y*4).astype(int)==3)&(np.abs(v-.5)<.055);C=np.ones((S,S,3))*(.94+nz(1.2,.012))[...,None]
save('vitro','Glass panel tile','Tile',(.95+nz(1.2,.014))*(.55+.45*f)*np.where(line,.12,1.),gf(f*1.2+np.where(line,.25,0),.8,mode='wrap'),.10+.55*(1-f),1.6,['#a9cbb4','#f0ebdd','#22252a','#e2c98a','#d7a79c','#7fa8b8','#8a2f34','#2f6f6b'],4,ks=.6)
# ---------- terrazzo poured in squares between brass strips, a dark border chip here and there
P=g.rand(5200,2);T=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);T=T[(T>-.05).all(1)&(T<1.05).all(1)];d,i=cKDTree(T).query(np.stack([x,y],-1).reshape(-1,2),k=2);ed=(d[:,1]-d[:,0]).reshape(S,S);ii=i[:,0].reshape(S,S);sz=np.random.RandomState(4).uniform(.0008,.0075,len(T))[ii];chip=st(sz,sz+.0012,ed);pal=np.array([hexc(c) for c in('#f3eee0','#e6dcc6','#c9bda3','#8f8a80','#3b3c3e','#b98d6a','#a3b3a2')]);pk=np.random.RandomState(5).choice(7,len(T),p=[.30,.24,.18,.10,.06,.07,.05])[ii]
A=hexc('#ddd2bb')*(1-chip[...,None])+pal[pk]*chip[...,None];b=np.minimum(np.minimum(x%.5,.5-x%.5),np.minimum(y%.5,.5-y%.5));br=st(.0024,.0016,b)[...,None];A=A*(1-br)+hexc('#b08a48')*br;save('terbr','Terrazzo with brass strips','Stone',A*(1+nz(1.5,.012))[...,None],gf(0*x+.02*chip,1,mode='wrap'),.22+0*x,2.0,None,5,ks=.5)
# ---------- marbled linoleum in big two-tone squares with a thin inlaid line
mr=nz(3,1.)+.6*nz(9,1.);sw=.5+.5*np.sin(x*2*pi*3+mr*1.6+2*nz(2,1.));sq=((x*2).astype(int)+(y*2).astype(int))%2;q=np.minimum(np.minimum(x%.5,.5-x%.5),np.minimum(y%.5,.5-y%.5));A=np.where(sq[...,None]==0,hexc('#33605a')*(.86+.34*sw[...,None]),hexc('#e0d3b4')*(.92+.11*sw[...,None]));ln=(np.abs(q-.035)<.0045)[...,None];A=np.where(ln,np.where(sq[...,None]==0,hexc('#e0d3b4'),hexc('#8a3a30')),A);save('linol','Inlaid linoleum','Tile',A,gf(0*x+ln[...,0]*.05,1,mode='wrap'),.38+.05*sw,1.22,None,5)
# ---------- burl veneer, four leaves opened like a book
hx=np.minimum(x,1-x)*2;hy=np.minimum(y,1-y)*2;E=np.random.RandomState(8).rand(26,2);r=np.full((S,S),9.);w=np.zeros((S,S))
for k,(a,b_) in enumerate(E):dd=np.hypot(hx-a,hy-b_);w+=np.sin(dd*70+k)*np.exp(-(dd/.16)**2);r=np.minimum(r,dd)
fl=nz(1.6,1.);fl=(fl+fl[:,::-1])/2;fl=(fl+fl[::-1])/2;n1=nz(14,1.);n1=(n1+n1[:,::-1])/2;gr=.5+.5*np.sin((hx*1.3+hy)*26+w*2.4+fl*2.2);t=np.clip(.52+.20*gr-.10+.10*fl+.05*n1-.30*np.exp(-(r/.012)**2),0,1);A=hexc('#5d331b')*(1-t[...,None])+hexc('#c08a55')*t[...,None];seam=st(.0012,.0004,np.minimum(np.minimum(x,1-x),np.abs(x-.5)))[...,None];save('burl','Book-matched burl','Wood',A*(1-.35*seam),gf(gr*.06,1,mode='wrap'),.24+0*x,1.5,['#ffffff','#e6c8a4','#8a6048','#4a3a34'],5)
# ---------- wallpapers: open fans in gold line on a dark ground; steps and circles
k=5;u=x*k;v=y*k*2;best=np.full((S,S),-1.);G=np.zeros((S,S))
for row in range(2*k+2,-2,-1):
    c=np.floor(u-(row%2)*.5)+.5+(row%2)*.5
    dx=u-c;dy=(row-v)/2.0;rr=np.hypot(dx,dy);m=(rr<.5)&(dy>-.0)&(best<0);ang=np.arctan2(dy,dx);ray=np.abs(((ang/pi*8)%1)-.5)/8*pi*rr;lines=np.maximum(st(.012,.005,np.abs(rr-.485)),np.maximum(st(.012,.005,np.abs(rr-.40)),st(.010,.004,np.abs(rr-.17))));ry=np.where((rr>.17)&(rr<.40),st(.40,.47,np.abs(((ang/pi*8)%1)-.5)*1.0+0*rr),0);G=np.where(m,np.maximum(lines,ry),G);best=np.where(m,row,best)
save('wfans','Gold fans','Wallpaper',hexc('#1f3a3b')*(1-G[...,None])*(1+nz(1.2,.03))[...,None]+hexc('#d2ae62')*G[...,None],gf(G*.10,1,mode='wrap'),.75-.35*G,1.15,None,3)
u=(x*3)%1;v=(y*3)%1;A=np.ones((S,S,3))*hexc('#e9e1cd')
for r0,c in((.46,'#cdd8cc'),(.33,'#e9e1cd'),(.21,'#d9a08a')):m=st(.004,-.004,np.hypot(u-.5,v-.5)-r0)[...,None];A=A*(1-m)+hexc(c)*m
for a,hh,c in((.06,.98,'#b9a06a'),(.13,.62,'#8fa79a'),(.20,.36,'#5f7f78')):
    m=((np.minimum(u,1-u)<a/2)&(np.abs(v-.5)<hh/2))[...,None];A=np.where(m,hexc(c),A)
save('wjazz','Moons and steps','Wallpaper',A*(1+nz(1.2,.012))[...,None],gf(0*x,1),.85+0*x,1.5,None,3)
# ---------- smooth stucco, only just waved by the trowel
tr=nz(6,1.)*.5+nz(18,.5);save('smooth','Smooth stucco','Outside',.95+.018*tr+nz(1.2,.01),gf(tr*.10+nz(1.5,.05),.6,mode='wrap'),.86+0*x,3.2,['#f4f1e8','#e9dcc8','#cfe0d6','#efc9b4','#f0e0a8','#b9cfd6','#d9b0a0','#8fa79a'],4)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
