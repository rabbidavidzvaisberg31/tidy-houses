"""Finishes for houses with flowing shapes: broken-tile mosaic, pecked limestone, relief tiles, a lily paper -> site/mats, mats.json, finishes.json, fin"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['trencw','trencc','pecked','ripple','whipt','wlily']");exec(src);g=np.random.RandomState(21)
from scipy.spatial import cKDTree
st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));hexc=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
# ---------- shards of glazed tile set in mortar
def shards(k,seed):
    g=np.random.RandomState(seed);P=np.array([[(i+g.uniform(.12,.88))/k,(j+g.uniform(.12,.88))/k] for j in range(k) for i in range(k)]);n=len(P);T=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);q=np.stack([x,y],-1).reshape(-1,2);d,i=cKDTree(T).query(q,k=4);a=T[i[:,0]];e=np.full(len(q),9.)
    for z in(1,2,3):b=T[i[:,z]];e=np.minimum(e,((q-(a+b)/2)*(a-b)).sum(1)/np.linalg.norm(a-b,axis=1))
    return e.reshape(S,S),(i[:,0]%n).reshape(S,S),n
e,i_,n=shards(13,3);f=st(.0032,.0050,e);tone=g.uniform(-1,1,n)[i_];tx,ty=g.uniform(-1,1,(2,n));tilt=(tx[i_]*(x*13%1)+ty[i_]*(y*13%1))
ht=gf(f*(1.0+.10*tilt)+st(.003,.012,e)*.25,1.0,mode='wrap')
save('trencw','Broken tile mosaic','Tile',(.93+.045*tone)*f+(.70+nz(1.5,.03))*(1-f),ht,.95-.70*f,1.1,['#f4f1e8','#e9dcc0','#b9ccd3','#5f8f9d','#7fa38c','#d9a441','#b8553a','#26374a'],5,ks=.6)
PALC=[hexc(c) for c in('#e9e4d4','#e9e4d4','#c9d8d6','#7fb0b8','#3f7f98','#2c5a80','#6fa08a','#a9c08c','#d9a441','#c9683f')];pick=g.choice(len(PALC),n,p=[.17,.13,.14,.14,.12,.07,.09,.06,.05,.03]);C=np.array(PALC)[pick][i_]
al=(C*(1+.07*tone[...,None]))*f[...,None]+np.array([.72,.69,.64])*(1+nz(1.5,.03))[...,None]*(1-f[...,None]);save('trencc','Broken tile, sea colors','Tile',al,ht,.95-.70*f,1.1,None,5,ks=.6)
# ---------- limestone pecked by hand, with thin joints far apart
pk=nz(2.2,1.);pk=np.minimum(pk,0)*.5+nz(5,.30)+nz(40,.25);J=np.minimum(np.abs((y*2+.5)%1-.5)/2,np.where((y*2)%2<1,np.abs((x*2+.02*np.sin(y*9)+.5)%1-.5)/2,np.abs((x*2+.98)%1-.5)/2));j=st(.0008,.0032,J)
save('pecked','Hand-pecked limestone','Outside',(.93+.050*pk+nz(90,.018))*(.82+.18*j),gf(pk*.32,.7,mode='wrap')+j*.7,.90+0*x,3.6,['#ecdfc4','#d8c8a6','#d8cfc0','#b9b0a1','#e9d3b4','#d9b8a0','#b8c0b4','#8f8a84'],5)
# ---------- six-sided relief tiles: rings of ripples and curling fern tips, each tile turned its own way
nx,ny=6,7   # columns, rows (rows are 1.5 radii apart)
R=1/(nx*np.sqrt(3));H=1/ny;u=x;v=y;best=np.full((S,S),9.);bx_=np.zeros((S,S));by_=np.zeros((S,S));tid=np.zeros((S,S),int)
ny=2*round((1/(1.5*R))/2);H=1/ny
for r in range(-1,ny+1):
    for c in range(-1,nx+1):
        cx=(c+.5*(r%2)+.25)/nx;cy=(r+.5)/ny;dx=x-cx;dy=(y-cy)*(1.5*R/H);d=np.maximum(np.abs(dx),np.abs(dx)*.5+np.abs(dy)*np.sqrt(3)/2);m=d<best;best=np.where(m,d,best);bx_=np.where(m,dx,bx_);by_=np.where(m,dy,by_);tid=np.where(m,(r%ny)*nx+c%nx,tid)
ap=1/nx/2;edge=ap-best;rot=g.randint(0,3,nx*ny+nx)[tid]*2*pi/3;X=(bx_*np.cos(rot)-by_*np.sin(rot))/ap;Y=(bx_*np.sin(rot)+by_*np.cos(rot))/ap
def curl(px,py,turns,size,flip=1):   # a fern tip winding inwards
    rr=np.hypot(X-px,Y-py)/size;th=np.arctan2((Y-py)*flip,X-px);ph=(th/(2*pi)-np.log(np.maximum(rr,1e-3))*turns)%1;return np.exp(-((ph-.5)/.17)**2)*st(1.05,.92,rr)*st(.04,.12,rr)
rip=lambda px,py,k,r1:(.5+.5*np.cos(np.hypot(X-px,Y-py)*k))*st(r1,r1-.06,np.hypot(X-px,Y-py))
rel=np.maximum.reduce([curl(-.42,.30,.42,.50),curl(.46,.44,.42,.36,-1),rip(.10,-1.05,26,.78)*.85,curl(-.52,-.42,.42,.27,-1)*.9]);f=st(.0014,.0032,edge);dome=st(.001,.010,edge)
save('ripple','Relief tile, ferns and ripples','Tile',(.80+.13*rel+nz(30,.02)+nz(2,.012))*(.62+.38*f),gf(rel*.9+dome*.8,1.4,mode='wrap'),.45+.12*rel,1.75,['#a9bcae','#9fb4b8','#c9c3b0','#d9cbb0','#7f9a94','#8fa3b4','#b79a86','#5d6f6c'],6)
# ---------- cement tile: long whip curves in three colors, eight tiles to a side
m_=4;p=(x*m_)%1;q=(y*m_)%1;fx=np.where((x*m_).astype(int)%2==0,p,1-p);fy=np.where((y*m_).astype(int)%2==0,q,1-q)
def whip(a,b,amp,w0):   # one s-shaped line across the tile, swelling in the middle
    t=np.linspace(0,1,160);px=a[0]+(b[0]-a[0])*t+amp*np.sin(2*pi*t)*(b[1]-a[1]);py=a[1]+(b[1]-a[1])*t-amp*np.sin(2*pi*t)*(b[0]-a[0]);d,i=cKDTree(np.c_[px,py]).query(np.stack([fx,fy],-1).reshape(-1,2));w=w0*(.35+np.sin(pi*t[i])**1.2);return st(.006,-.006,d-w).reshape(S,S)
L1=np.maximum(whip((0,0),(1,1),.24,.030),whip((0,.52),(.52,1),-.26,.022));L2=np.maximum(whip((.5,0),(1,.5),.26,.020),st(.012,-.012,np.hypot(fx-1,fy-1)-.17));L3=st(.012,-.012,np.hypot(fx,fy)-.13)
base=hexc('#e6dcc4');A=np.ones((S,S,3))*base
for l,c in((L1,'#5f7f74'),(L2,'#b5654a'),(L3,'#c9973f')):A=A*(1-l[...,None])+hexc(c)*l[...,None]
j=np.minimum(np.minimum(p,1-p),np.minimum(q,1-q));f=st(.002,.008,j);save('whipt','Cement tile, whip curves','Tile',A*(.72+.28*f)[...,None]*(1+nz(22,.022)+nz(1.4,.012))[...,None],gf(f*.6,1,mode='wrap'),.55+nz(6,.03),.88,None,5)
# ---------- wallpaper: tall lilies on winding stems
k=2;px=(x*k+.5*((y*1).astype(int)%2))%1;py=y%1;stem=lambda c,a,ph:np.abs(px-(c+a*np.sin(2*pi*py+ph)))
W=np.maximum.reduce([st(.020,.012,stem(.5,.17,0)),st(.016,.009,stem(.5,.17,pi))]);B=np.zeros((S,S))
def petal(cx,cy,a,l,w):
    dx=((px-cx+.5)%1-.5);dy=((py-cy+.5)%1-.5)*2;u_=dx*np.cos(a)+dy*np.sin(a);v_=-dx*np.sin(a)+dy*np.cos(a);t=np.clip(u_/l,0,1);return st(.012,-.004,np.abs(v_-.10*l*np.sin(pi*t))-w*np.sin(pi*t**.72))*(u_>0)*(u_<l)
for cx,cy in((.5,.0),(.5,.5)):
    for a in(-.62,-.25,.0,.25,.62):B=np.maximum(B,petal(cx,cy,-pi/2+a*1.25,.34-.10*abs(a),.050))
LF=np.zeros((S,S))
for cx,cy,a in((.67,.25,-.9),(.33,.25,-pi+.9),(.33,.75,-pi+.9),(.67,.75,-.9)):LF=np.maximum(LF,petal(cx,cy,a,.30,.050))
A=np.ones((S,S,3))*hexc('#e8e0cc')
for l,c in((W,'#8a9a72'),(LF,'#6f8a66'),(B,'#d9a08c')):A=A*(1-l[...,None])+hexc(c)*l[...,None]
save('wlily','Winding lilies','Wallpaper',A*(1+nz(1.2,.012))[...,None],gf(np.maximum(B,LF)*.25,1.5,mode='wrap'),.85+0*x,1.1,None,3)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
