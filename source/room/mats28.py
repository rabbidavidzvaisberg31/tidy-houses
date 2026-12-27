"""Cloth for clothes, bedding, curtains and chairs, own designs: suit cloths, shirt checks, stripes, flowers, leaves, dots, sequins, gold-thread silk, cable knit, quilting, tie-dye -> site/mats, finishes.json"""
exec('\n'.join(open('mats4.py').read().split('\n')[1:4]).split("M=json")[0]);from PIL import ImageDraw,ImageFilter
PLN=[('linen','Linen'),('cotton','Plain cotton'),('velvet','Velvet'),('wool','Wool'),('denim','Denim'),('knit','Knit'),('teddy','Teddy fleece'),('leather','Leather'),('gingm','Gingham')]
NEW='pinst glenc hbton hound seers argyl flann dflor bflor leafc polka bretn awnst sequn brokd satnn lacef cablk quilt tiedy chkbd cordu'.split()
M=json.load(open('site/mats.json'));L=[f for f in json.load(open('site/finishes.json')) if f['id'] not in NEW and f['g']!='Fabric'];S=1024;y,x=np.mgrid[0:S,0:S]/S;g=np.random.RandomState(28)
def nz(s,k=1.,ax=(1,1)):a=gf(g.randn(S,S),(s*ax[0],s*ax[1]),mode='wrap');return a/a.std()*k
exec('\n'.join(l for i,l in enumerate(open('mats4.py').read().split('\n')) if 4<=i<=7))
SU=['#8c93a0','#4a5568','#6d6a66','#3a3b40','#8a7763','#5d6b5c','#7a4a50','#b8ad9c'];LT=['#ffffff','#f1e4cf','#cfdde4','#d9e0cb','#ecd0c8','#e6d49b','#b9c4d8','#c9b8d6'];BR=['#ffffff','#e2583e','#f0b63c','#3f9a7c','#3f78b5','#d5749d','#7d5aa6','#2c2d33','#d9ccb6']
xp,yp=x*S,y*S
def weave(k=4,a=.05):return a*np.sin(2*pi*xp/k)*np.sin(2*pi*yp/k)   # over and under
def twill(k=8,a=.05):return a*np.sin(2*pi*(xp+yp)/k)
fz=lambda:nz(1.,.022)+nz(6,.012)
def F(id,n,al,ht,rep,t,scale=2.2,ro=.86,ks=.25,fab=1):save(id,n,'Fabric',al,ht,ro+0*x,rep,t,scale,ks=ks,fab=fab)
def rgb(c):return np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
line=lambda u,n,w:np.clip(1.5-np.abs(((u*n+.5)%1)-.5)*S/n/w,0,1)   # n lines across, w pixels half wide
band=lambda u,n,a,b:(((u*n)%1)>=a)&(((u*n)%1)<b)
# ---------- cloth for suits
p=line(x,16,2.0)*(.75+.25*np.sin(2*pi*yp/8));F('pinst','Pinstripe wool',.60+twill()+fz()+.36*p,twill(8,.5)+.2*p,.42,SU)
def glen(n=4):
    q=band(x,n,0,.5);r=band(y,n,0,.5);s=(np.floor(xp/8)%2);t=(np.floor(yp/8)%2);d=((np.floor((xp+yp)/8)%2));a=np.where(q&r,d,np.where(q,s,np.where(r,t,(s+t)/2>.75)));return a
G_=gf(glen().astype(float),.7,mode='wrap');F('glenc','Glen check wool',.86+fz()-.30*G_-.10*np.clip(line(x,4,2)+line(y,4,2),0,1),twill(8,.4),.34,SU+['#d8c7a4'])
n=16;u=np.abs(((x*n)%1)-.5)*2;h_=np.sin(2*pi*(y*64+u*2.0));F('hbton','Herringbone tweed',.74+.13*np.clip(h_*2,-1,1)*(1-np.exp(-(u/.08)**2)*.5)+fz()*1.4+.10*(nz(1.6)>2.3),np.clip(h_*2,-1,1)*.5,.40,['#b7a58c','#8a8478','#6f7680','#5f5b57','#8d6a4c','#7c8468','#7d5058'],2.6)
def hd():
    X=np.floor(x*32*4)%8;Y=np.floor(y*32*4)%8;a=(X<4);b=(Y<4);dg=((X+Y)%4<2) if 0 else (np.floor(x*128)+np.floor(y*128))%4<2;return np.where(a&b,1,np.where(~a&~b,0,dg))
F('hound','Houndstooth wool',.90+fz()-.72*gf(hd().astype(float),.8,mode='wrap'),twill(8,.4),.30,['#ffffff','#e8d9bd','#c9d2da','#e2b9a9','#d9c36a'])
s=band(x,24,0,.5);pk=gf(np.where(s,g.rand(S,S)*0+nz(5),0),2,mode='wrap');F('seers','Seersucker stripe',np.where(gf(s.astype(float),.8,mode='wrap')>.5,.62,.97)+.05*pk+fz()*.6,pk*.9,.24,['#9fc0dc','#e8b4b0','#c9c3b6','#b5cfae','#e3cf97','#a9a6c9'],2.6)
# ---------- knits
def dia(n):u=(x*n+y*n)%1;v=(x*n-y*n)%1;return u,v
a=np.abs(((x*4)%1)-.5)*2;b=np.abs(((y*3)%1)-.5)*2;D1=(a+b<1);a2=np.abs(((x*4+.5)%1)-.5)*2;b2=np.abs(((y*3+.5)%1)-.5)*2;D2=(a2+b2<1);al=np.where(D1,.95,.66)
ln_=np.clip(1.6-np.abs(a+b-0)*S/4/2/3,0,1)+np.clip(1.6-np.abs(np.abs(((x*4+y*3)%1)-.5)*S/7)*.8,0,1)+np.clip(1.6-np.abs(np.abs(((x*4-y*3)%1)-.5)*S/7)*.8,0,1);st_=.05*np.sin(2*pi*(yp/8+np.abs(((xp/8)%1)-.5)));F('argyl','Argyle knit',al-.0*ln_+.0+np.where(np.clip(ln_,0,1)>.4,-.28,0)+st_+fz(),st_*9,.44,['#c9a27a','#7f9bb5','#8fa58a','#b5757a','#9a93a5','#d9ccb6'])
n=5;u=((x*n)%1);t=y*10;w1=np.sin(2*pi*t)*.11+.5;c1=np.exp(-((u-w1)/.085)**2);w2=-np.sin(2*pi*t)*.11+.5;c2=np.exp(-((u-w2)/.085)**2);ov=np.cos(2*pi*t)>0;cb=np.where(ov,np.maximum(c1,c2*.75),np.maximum(c1*.75,c2));rb=np.where(np.abs(u-.5)>.27,.32*np.abs(np.sin(2*pi*(u-.77)*4.6)),0);v_=.10*np.sin(2*pi*(yp/9+np.abs(((xp/8)%1)-.5)));ht=np.maximum(cb,rb)+v_;F('cablk','Cable knit',.70+.26*ht+fz(),gf(ht,1.,mode='wrap'),.42,['#ffffff','#efe2ca','#8fa3b5','#7c8b74','#a9696b','#46536a','#c9a27a'],7,.95)
c=np.abs(np.sin(pi*x*40))**.6;F('cordu','Corduroy',.62+.32*c+fz(),c,.26,['#b98a5a','#8a6a4c','#6f7d5f','#5a6a80','#a2645a','#ddd0b8','#4b4a4d'],6,.92)
# ---------- shirts and dresses
A=.95-.22*band(x,4,0,.42)-.22*band(y,4,0,.42)-.20*line(x,4,5)-.20*line(y,4,5)-.10*np.clip(1-np.abs(((x*4)%1)-.71)*60,0,1)-.10*np.clip(1-np.abs(((y*4)%1)-.71)*60,0,1);F('flann','Flannel check',A+twill(8,.03)+nz(2,.03),twill(8,.4)+nz(2,.2),.40,['#d0544a','#4f7fa8','#5e8f6a','#d9a441','#a9a49b','#7d6a9a','#3f4147'],2.,.93)
F('chkbd','Checkerboard cotton',.95+weave()+fz()-.80*((np.floor(x*8)+np.floor(y*8))%2),weave(4,.4),.40,['#ffffff','#f3c64e','#e88f7a','#8fc0c9','#b7d08f','#c9a9dc'])
F('bretn','Sailor stripes',.97-.74*gf(band(y,12,.35,.68).astype(float),1,mode='wrap')+weave()+fz(),weave(4,.4),.40,['#ffffff','#f3e6cf','#ffd9d2','#d5e3ea'])
F('awnst','Wide stripes',np.where(gf(band(x,4,0,.5).astype(float),1,mode='wrap')>.5,.97,.55)+weave()+fz(),weave(4,.4),.48,BR[1:]+['#ffffff'])
def draw(f,bg='#ffffff'):
    Z=2048;im=Image.new('RGB',(Z,Z),bg);d=ImageDraw.Draw(im);f(d,Z);return np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)).resize((S,S),Image.LANCZOS),float)/255*(1+weave()*.7+fz()*.8)[...,None]
def wrap(d,Z,X,Y,r,h):
    for ox in(-Z,0,Z):
        for oy in(-Z,0,Z):
            if -r<X+ox<Z+r and -r<Y+oy<Z+r:h(X+ox,Y+oy)
def lf(d,X,Y,a,l,c,w=.24):t=np.linspace(0,1,14);k=l*w*np.sin(t*pi)**.8;C_,S_=np.cos(a),np.sin(a);d.polygon([(X+l*q*C_-v*S_,Y+l*q*S_+v*C_) for q,v in zip(t,k)]+[(X+l*q*C_+v*S_,Y+l*q*S_-v*C_) for q,v in zip(t[::-1],k[::-1])],fill=c);d.line([(X,Y),(X+l*.92*C_,Y+l*.92*S_)],fill='#00000022' if 0 else c,width=2)
def fl(d,X,Y,r,c,m,n=5,a0=0.):
    for i in range(n):a=a0+i*2*pi/n;q=r*.52;d.ellipse([X+q*np.cos(a)-q*.95,Y+q*np.sin(a)-q*.95,X+q*np.cos(a)+q*.95,Y+q*np.sin(a)+q*.95],fill=c)
    d.ellipse([X-r*.24,Y-r*.24,X+r*.24,Y+r*.24],fill=m)
def pts(n,dm,R):
    P=[]
    for _ in range(9000):
        q=R.rand(2)
        if all(np.hypot(*(np.abs(q-p)-np.round(np.abs(q-p))))>dm for p in P):P.append(q)
        if len(P)>=n:break
    return P
def small(d,Z,R=np.random.RandomState(5)):
    for i,q in enumerate(pts(150,.062,R)):
        X,Y=q*Z;a=R.rand()*6.3;c=['#d86a6a','#e9a13f','#5b86b8','#f0c9c4'][i%4];wrap(d,Z,X,Y,90,lambda X,Y:([lf(d,X,Y,a+k,72,'#6f8f62') for k in(0,2.4)],fl(d,X,Y,34+8*(i%3),c,'#fff3cf' if i%4!=3 else '#d9a441',5,a)))
F('dflor','Little flowers',draw(small,'#fbf6ea'),weave(4,.4),.42,['#ffffff','#dfe9ef','#f6dfd6','#e6ecd6'])
def big_(d,Z,R=np.random.RandomState(11)):
    P=pts(17,.20,R)
    for i,q in enumerate(P):
        X,Y=q*Z;a=R.rand()*6.3;wrap(d,Z,X,Y,420,lambda X,Y:[lf(d,X,Y,a+k*1.05+.3,330,['#3f6b52','#5f8c63','#2f5546'][k%3],.20) for k in range(6)])
    for i,q in enumerate(P):
        X,Y=q*Z;a=R.rand()*6.3;c=[('#d9566b','#b83a55','#f0a3a8'),('#f0a04b','#d97f2e','#ffd08a'),('#f3e3d3','#e3c3b0','#ffffff')][i%3];wrap(d,Z,X,Y,300,lambda X,Y:(fl(d,X,Y,200,c[1],c[1],7,a),fl(d,X,Y,165,c[0],c[0],6,a+.4),fl(d,X,Y,105,c[2],'#e9b84c',5,a)))
F('bflor','Big garden flowers',draw(big_,'#22344a'),weave(4,.3),.62,['#ffffff','#ffd9d2','#e6f0ff'],1.6)
def leaves(d,Z,R=np.random.RandomState(3)):
    for j,(c,n,l) in enumerate((('#a9cdb7',16,470),('#4f9379',15,420),('#24604f',11,360))):
        for q in pts(n,.17,R):
            X,Y=q*Z;a=R.rand()*6.3
            def h(X,Y,c=c,l=l,a=a):
                C_,S_=np.cos(a),np.sin(a)
                for k in np.linspace(.12,.98,11):
                    for s in(-1,1):lf(d,X+l*k*C_,Y+l*k*S_,a+s*(1.0-.45*k),l*.50*np.sin(.35+k*2.4),c,.13)
                d.line([(X,Y),(X+l*C_,Y+l*S_)],fill=c,width=9)
            wrap(d,Z,X,Y,l*1.6,h)
F('leafc','Fern leaves',draw(leaves,'#f4efe0'),weave(4,.4),.62,['#ffffff','#ffd6c4','#d3e4ff','#fff0b8'],1.8)
def dots(d,Z):
    for i in range(8):
        for j in range(8):X,Y=(i+.5*(j%2)+.25)*Z/8,(j+.5)*Z/8;wrap(d,Z,X,Y,60,lambda X,Y:d.ellipse([X-46,Y-46,X+46,Y+46],fill='#ffffff'))
F('polka','Polka dots',draw(dots,'#6a6a6e'),weave(4,.4),.34,BR[1:])
R=np.random.RandomState(9);ds=[np.hypot(((x-a+.5)%1)-.5,((y-b+.5)%1)-.5)+.012*nz(26) for a,b in((.25,.3),(.75,.62),(.3,.8),(.8,.12))];d_=np.min(ds,0);w=.5+.5*np.sin(d_*60+nz(18,.5));hu=(d_*3.2+.08*nz(30))%1;pal=np.array([rgb(c) for c in('#f3c84f','#ef7f5a','#d65a8f','#6a62b8','#3f9ac0','#67c09a','#f3c84f')]);k=hu*6;i0=np.floor(k).astype(int)%6;fr=(k-np.floor(k))[...,None];C=pal[i0]*(1-fr)+pal[i0+1]*fr;C=C*(.35+.65*w)[...,None]+(1-(.35+.65*w))[...,None];F('tiedy','Tie-dye',np.clip(C*(1+weave()+fz())[...,None],0,1),weave(4,.4),.75,['#ffffff'],1.8)
# ---------- party cloth
n=36;vv=y*n;rw=np.floor(vv);uu=x*n+.5*(rw%2);fx=(uu%1)-.5;fy=(vv%1)-.5;r=np.hypot(fx,fy);ti=np.random.RandomState(2).rand(n,n)[(rw.astype(int)%n),(np.floor(uu).astype(int)%n)];dk=np.clip((.50-r)*14,0,1);F('sequn','Sequins',.40*(1-dk)+dk*(.62+.36*ti),dk*(.5+(ti-.5)*fx*2.6+(np.roll(ti,1)-.5)*fy*2.6),.20,['#d9b75a','#c9ced6','#b5434f','#3f5f9a','#3f8a6a','#8a5aa5','#3a3b42','#eab7bf'],5,.22,.55)
al_=.80+.10*np.sin(2*pi*(x*1+.12*np.sin(2*pi*y*2)))*0+nz(40,.03)+.012*np.sin(2*pi*yp/4);F('satnn','Satin',al_,.04*np.sin(2*pi*yp/4),.50,['#f1e7da','#d9b9b4','#b0c4c9','#8f2f40','#26406a','#2f6652','#2c2c33','#c9a24f','#7d5a9a'],.5,.30,.5)
def scro(d,Z):   # pointed ovals of gold leaves, a flower in each
    c='#f0dca0';e='#d9bd76'
    for i in range(3):
        for s in(-1,1):
            P=[((i+.5+0+s*.5*np.cos(t_*pi)*.5*(1))*Z/2,t_*Z/2) for k_,t_ in enumerate(np.linspace(0,2,81))]
            for ox in(-Z,0):
                Q=[(X+ox,Y) for X,Y in P];d.line(Q,fill=e,width=13,joint='curve');[lf(d,*Q[k],np.arctan2(Q[min(80,k+1)][1]-Q[k-1][1],Q[min(80,k+1)][0]-Q[k-1][0])+w_,92,c,.27) for k in range(3,80,6) for w_ in(-.75,.75)]
    for X,Y in((Z*.25,Z*0),(Z*.75,Z*0),(Z*.25,Z*.5),(Z*.75,Z*.5),(0,Z*.25),(Z*.5,Z*.25),(0,Z*.75),(Z*.5,Z*.75)):wrap(d,Z,X,Y,220,lambda X,Y:([lf(d,X,Y,a,170 if k%2==0 else 118,c if k%2==0 else e,.25) for k,a in enumerate(np.arange(12)*pi/6)],d.ellipse([X-30,Y-30,X+30,Y+30],fill='#8a6a3a'),d.ellipse([X-15,Y-15,X+15,Y+15],fill=c)))
B=draw(scro,'#8d7f78');k_=np.clip((B[...,0]-.6)*4,0,1);F('brokd','Gold-thread silk',B,gf(k_,1.,mode='wrap')*.8+weave(4,.2),.46,['#b8485a','#4a6ea8','#4a8a6e','#7f5a9c','#5a5458','#e9ddc4'],2.4,.48,.5)
def lac(d,Z):
    n=8
    for i in range(n):
        for j in range(n):
            X,Y=(i+.5)*Z/n,(j+.5)*Z/n;wrap(d,Z,X,Y,140,lambda X,Y:([lf(d,X,Y,a,104,'#ffffff',.30) for a in np.arange(6)*pi/3+(j%2)*.5],d.ellipse([X-22,Y-22,X+22,Y+22],fill='#8f8a86'),d.ellipse([X-122,Y-122,X+122,Y+122],outline='#ffffff',width=9)))
    for i in range(64):d.line([(i*Z/64,0),(i*Z/64+Z,Z)],fill='#d9d4cf',width=4);d.line([(i*Z/64-Z,0),(i*Z/64,Z)],fill='#d9d4cf',width=4);d.line([(i*Z/64+Z,0),(i*Z/64,Z)],fill='#d9d4cf',width=4);d.line([(i*Z/64,0),(i*Z/64-Z,Z)],fill='#d9d4cf',width=4)
B=draw(lac,'#8f8a86');F('lacef','Lace',B,gf(B[...,0],1,mode='wrap')*2,.34,['#ffffff','#f3e6cf','#4a4a50','#e3b9bd','#a9b9cc'],3)
u=x*4;v=y*4;a=np.abs(((u+v)%1)-.5)*2;b=np.abs(((u-v)%1)-.5)*2;pf=(np.clip(1-a**6,0,1)*np.clip(1-b**6,0,1))**.5;sm_=np.maximum(np.exp(-((1-a)/.03)**2),np.exp(-((1-b)/.03)**2));F('quilt','Quilted diamonds',.92-.20*sm_-.08*(1-pf)+fz()*.7,pf*3,.40,['#d9ccb6','#5a6a80','#6f7d5f','#a2545a','#3a3b40','#c9a27a','#ffffff'],6,.62,.4)
# ---------- the plain cloths there were already, offered for changing a fabric
TN=['#f4f2ec','#d8cfc0','#26374a','#5d7468','#8fb8c4','#c8453c','#e6c36a','#c9a28d','#35373a','#7d3f4a','#6b4a33']
for id,n in PLN:
    im=np.asarray(Image.open(f'site/mats/{M[id]["t"]}_d.jpg').convert('RGB'),float)/255;t=TN if id!='leather' else ['#8a5a3c','#5a3a28','#2b2c2e','#c79a6c','#d8cdbb','#7d3f4a','#3f5a4a'];c=rgb(t[1])**2.2;h=min(512,im.shape[0]);b=np.clip(im[:h,:h]**2.2*c*M[id]['c'][0],0,1)**(1/2.2);z=Image.open('site/fin/darkpl.jpg').size;Image.fromarray((b*255).astype('u1')).resize(z).save(f'site/fin/{id}.jpg',quality=86);L.append(dict(id=id,n=n,g='Fabric',a='#%02x%02x%02x'%tuple(int(v*255) for v in b.mean((0,1))),t=t))
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
