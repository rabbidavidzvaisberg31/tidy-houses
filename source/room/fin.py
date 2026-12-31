"""Finishes for any surface: paint, wallpaper, tile, stone, wood, brick, carpet -> site/mats/*, site/fin/*.jpg, site/finishes.json"""
import numpy as np,json; from PIL import Image,ImageDraw; from math import pi; from scipy.ndimage import gaussian_filter,distance_transform_edt,maximum_filter
S=768; M=json.load(open('site/mats.json')); L=[]; rg=np.random.RandomState(11); y,x=(np.mgrid[0:S,0:S]+.5)/S
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1)); mix=lambda a,b,t:np.asarray(a)*(1-t[...,None])+np.asarray(b)*t[...,None]
hx=lambda s:(np.array([int(s[i:i+2],16) for i in(1,3,5)])/255)**2.2
def noise(p,s=0):
    g=np.random.RandomState(s);f=np.fft.fftfreq(S)[:,None]**2+np.fft.fftfreq(S)[None]**2;a=np.fft.ifft2(np.fft.fft2(g.randn(S,S))/(f+1e-5)**(p/2)).real;return (a-a.mean())/a.std()
def save(a,p,q,c=1):Image.fromarray(np.clip(a*255+.5,0,255).astype('u1')).save(p,quality=q,subsampling=c,optimize=True)
def reg(id,n,g,t,rep,c=(1,1,1),r=1,tint=None,avg=None,fab=0,ks=.35):
    M[id]=dict(t=t,rep=rep,fab=fab,c=list(map(float,c)),r=r,m=0,ks=ks,fin=1);d=(np.asarray(Image.open(f'site/mats/{t}_d.jpg').convert('RGB')).astype(float)/255)**2.2*np.array(c)
    if tint:d=d*hx(tint[0])
    w=d.shape[0];k=min(w,max(64,int(w*min(1,(.9 if g!='Wallpaper' else 1)/max(rep,.3)))));Image.fromarray((np.clip(d[:k,:k],0,1)**(1/2.2)*255).astype('u1')).resize((132,132),Image.LANCZOS).save(f'site/fin/{id}.jpg',quality=84)
    a=np.clip(d.mean((0,1)),0,1)**(1/2.2);e=dict(id=id,n=n,g=g,a='#%02x%02x%02x'%tuple(int(v*255) for v in a))
    if tint:e['t']=tint
    L.append(e)
def out(id,n,g,col,h,rough,rep,**k):   # colours linear, height in metres
    px=rep/S;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px);gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px);l=np.sqrt(gx**2+gy**2+1);col=np.broadcast_to(col,(S,S,3))
    save(col**(1/2.2),f'site/mats/{id}_d.jpg',87);save(np.stack([.5-gx/l*.5,.5+gy/l*.5,np.broadcast_to(rough,(S,S))],2),f'site/mats/{id}_n.jpg',86,0);reg(id,n,g,id,rep,**k)
def photo(id,n,g,src,rep,gain=1,sat=1,flat=None,**k):
    S2=640;im=lambda q:np.asarray(Image.open(f'tx/{src}_{q}.jpg').convert('RGB').resize((S2,S2),Image.LANCZOS)).astype(float)/255
    d=im('d')**2.2;l=(d@[.3,.59,.11])[...,None];d=l+(d-l)*sat
    if flat:d=np.repeat(np.clip(1+(l/l.mean()-1)*flat,.2,1.5)*.72,3,2)
    a=im('n');save((d*gain)**(1/2.2),f'site/mats/{id}_d.jpg',86);save(np.stack([a[...,0],a[...,1],im('a')[...,1]],2),f'site/mats/{id}_n.jpg',86,0);reg(id,n,g,id,rep,**k)
WH=['#ffffff','#e9e2d4','#d6c7b0','#c3cbbd','#8fa08d','#5f7a6c','#b9ccd3','#7e9bad','#3f5a73','#26374a','#e3c4b8','#c78f7c','#a85a48','#d9b46c','#8b8781','#3b3a3a']
PT=['#efece6','#f7f6f3','#e6dfd2','#d9d3c6','#c9b9a3','#c3c9bd','#8f9d8c','#5c6f60','#2f4a43','#b7c4cb','#6f8799','#3e4c5b','#22303f','#cfe0e6','#8fb8c4','#2f7f8f','#d8bfb2','#e8b9a8','#b98973','#a4523f','#e6c36a','#c9962e','#c9b3cf','#7a6286','#8a8580','#4a4846','#222121']
reg('paint','Paint','Paint','wall',1.2,(1.45,)*3,tint=PT)
def grout(u,v,w,hh,g):   # distance to the edge of a tile, metres
    d=np.minimum(np.minimum(u,w-u),np.minimum(v,hh-v));return sm(g*.5,g*.5+.0025,d),d
def tiles(rep,w,hh,g,off=0,seed=1,jit=.06):
    X,Y=x*rep,y*rep;j=np.floor(Y/hh);X=(X+off*w*(j%2))%rep;i=np.floor(X/w);m,d=grout(X-i*w,Y-j*hh,w,hh,g);k=np.random.RandomState(seed);T=k.rand(64,64,4);a=T[j.astype(int)%64,i.astype(int)%64];return m,d,a,i,j
def glaze(id,n,rep,w,hh,g=.003,off=0,base=.80,var=.05,wob=.0004,gr=(.62,.60,.57),r=.14,tint=WH,seed=1,tilt=.012):
    m,d,a,i,j=tiles(rep,w,hh,g,off,seed);b=base*(1+var*(a[...,0]-.5)*2+var*.5*noise(1.3,seed)*.4);X,Y=x*rep-i*w,y*rep-j*hh;h=m*.0022+m*((a[...,1]-.5)*X+(a[...,2]-.5)*Y)*tilt+wob*noise(2.4,seed+1)*m
    out(id,n,'Tile',mix(gr,(1,.995,.985),m)*np.where(m>.5,b,1)[...,None],h,.75*(1-m)+r*m,rep,tint=tint,ks=.9)
glaze('subway','Subway tile',.6,.15,.075,off=.5);glaze('square','Square tile',.6,.1,.1);glaze('zellige','Handmade tile',.8,.1,.1,.0025,var=.17,wob=.0011,tilt=.05,seed=5,tint=['#ffffff','#e6ddcb','#9fc1b4','#4f8a7c','#8fb6c9','#3f6f97','#e0a893','#c9743f','#46505a']);glaze('stack','Stacked tile',.8,.2,.05,.0025,seed=7)
def hexd(rep,n):   # hexagon grid that repeats: n across
    w=rep/n;r=w/np.sqrt(3);ny=int(round(rep/(1.5*r)/2)*2);sy=rep/(ny*1.5*r);X,Y=x*rep,y*rep/sy;b=np.full((S,S),9.);b2=b.copy();ii=np.zeros((S,S),int)
    for j in range(-1,ny+2):
        for i in range(-1,n+2):
            cx,cy=(i+.5*(j%2))*w,j*1.5*r;dx,dy=np.abs(X-cx),np.abs(Y-cy);q=np.maximum(dx,dx*.5+dy*np.sqrt(3)/2);k=q<b;ii=np.where(k,(j%ny)*37+i%n,ii);b=np.minimum(b,q)
    return w/2-b,ii
d,ii=hexd(.84,6);m=sm(.0012,.0035,d);T=np.random.RandomState(2).rand(4000);out('hexa','Hexagon tile','Tile',mix((.55,.54,.52),(.8,.795,.785),m)*(1+.06*(T[ii]-.5)*2*m)[...,None],m*.002,.7-.5*m,.84,tint=WH,ks=.8)
n=20;rep=.5;w=rep/n;ny=24;d=np.full((S,S),9.)
for j in range(-1,ny+1):
    X=(x*rep-(.5*(j%2))*w)%w-w/2;d=np.minimum(d,np.hypot(X,y*rep-(j+.5)*rep/ny))
m=sm(.0098,.0088,d);out('penny','Penny tile','Tile',mix((.5,.49,.48),(.82,.815,.805),m),m*.0016*np.clip(1-(d/.0105)**4,0,1),.7-.55*m,rep,tint=WH,ks=.8)
def veins(s,k=9,w=.34,base=.82):
    v=np.exp(-np.abs(noise(2.0,s)+.25*noise(1.2,s+1))*k);v2=np.exp(-np.abs(noise(1.8,s+2))*24);return base-w*v*np.clip(noise(1.7,s+3)*.5+.5,0,1)-.10*v2
def marb(s,**k):v=veins(s,**k);return np.stack([v,v*.997,v*.985],2)
m,d,a,i,j=tiles(1.2,.6,.6,.002);A=marb(21);Bk=np.where((a[...,0]>.5)[...,None],np.rot90(A).copy(),A);out('marbt','Marble tile','Tile',mix((.6,.59,.57),(1,1,1),m)*np.where(m[...,None]>.5,Bk,1),m*.0008,.12+.5*(1-m),1.2,ks=.95)
m,d,a,i,j=tiles(1.2,.3,.3,.002);c=((i+j)%2)[...,None];K=np.clip(.022+.16*np.exp(-np.abs(noise(2.0,31))*20),0,.4)[...,None]*[1,1,1.02];out('check','Checkerboard','Tile',np.where(m[...,None]>.5,np.where(c>.5,K,A),.35),m*.0008,.14+.5*(1-m),1.2,ks=.95)
m,d,a,i,j=tiles(1.2,.3,.3,.006,seed=9);out('terra','Terracotta tile','Tile',mix((.42,.37,.32),(.46,.185,.095),m)*(1+(.28*(a[...,0]-.5)*2+.07*noise(1.4,3))*m)[...,None],m*.003+.0004*noise(1.8,4),.62+.2*(1-m),1.2)
# patterned cement tile, drawn at four times the size then shrunk
def draw(f,q=4):
    im=Image.new('RGB',(S*q//2,)*2,'white');f(ImageDraw.Draw(im),S*q//2,im);return (np.asarray(im.resize((S,S),Image.LANCZOS)).astype(float)/255)**2.2
def cement(D,W,im):
    n=4;t=W/n;D.rectangle([0,0,W,W],fill='#f1ece1');b='#35587a';g='#9bb4bf'
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            X,Y=i*t,j*t
            for cx,cy in((0,0),(t,0),(0,t),(t,t)):
                for r,c in((.40,b),(.33,'#f1ece1'),(.27,g),(.13,b)):D.ellipse([X+cx-r*t,Y+cy-r*t,X+cx+r*t,Y+cy+r*t],fill=c)
            c=X+t/2;e=Y+t/2
            for a in range(4):
                th=a*pi/2+pi/4*0;ux,uy=np.cos(th),np.sin(th);D.polygon([(c,e),(c+ux*.12*t-uy*.10*t,e+uy*.12*t+ux*.10*t),(c+ux*.36*t,e+uy*.36*t),(c+ux*.12*t+uy*.10*t,e+uy*.12*t-ux*.10*t)],fill=b)
            D.ellipse([c-.05*t,e-.05*t,c+.05*t,e+.05*t],fill='#f1ece1')
m,d,a,i,j=tiles(.8,.2,.2,.0018);out('cement','Patterned tile','Tile',mix((.5,.49,.47),(1,1,1),m)*np.where(m[...,None]>.5,draw(cement)*.86*(1+.03*noise(1.3,8))[...,None],1),m*.0006,.55,.8)
photo('kitkat','Finger tile','Tile','long_white_tiles',.9,flat=.8,tint=WH,ks=.8);photo('slate','Slate tile','Tile','granite_tile',1.4,gain=1.5,sat=.6,ks=.5)
def chips(id,n,cols,base,rep=1.0,num=900,seed=1,**k):
    g=np.random.RandomState(seed);im=np.zeros((S,S),int);rad=np.zeros((S,S));sc=g.pareto(2.2,num)*.004+.003;P=g.rand(num,2);best=np.full((S,S),-1.)
    for q in range(num):
        r=min(sc[q],.02)*S;cx,cy=P[q]*S;R=int(r*1.6)+2;X,Y=np.meshgrid(np.arange(-R,R+1),np.arange(-R,R+1));an=g.rand(6)*2*pi;di=np.max([X*np.cos(t)+Y*np.sin(t)-r*g.uniform(.55,1.1) for t in np.sort(an)],0);ix=(X+int(cx))%S;iy=(Y+int(cy))%S;k_=(di<0)&(im[iy,ix]==0);im[iy[k_],ix[k_]]=1+g.randint(len(cols))
    C=np.array([hx(base)]+[hx(c) for c in cols]);col=C[im]*(1+.03*noise(.6,seed))[...,None];col=np.stack([gaussian_filter(col[...,i],.6,mode='wrap') for i in range(3)],2);out(id,n,'Stone',col,0*x,.2,rep,ks=.9,**k)
chips('terraz','Terrazzo',['#c98f73','#8fa39a','#3e4348','#d9c08a','#b8b2a8','#ffffff'],'#ece7de');chips('terrazd','Dark terrazzo',['#efece6','#b98973','#8a8f8e','#d9c08a'],'#33373a',seed=4)
M['stone'].update(ks=.95);reg('stonef','White marble','Stone','stone',.9,ks=.95,r=.45)
v=np.exp(-np.abs(noise(2.1,41)+.2*noise(1.1,42))*16)*np.clip(noise(1.6,43)*.5+.45,0,1);out('nero','Black marble','Stone',np.clip(.014+.55*v+.05*np.exp(-np.abs(noise(1.8,44))*30),0,1)[...,None]*[1,.97,.92],0*x,.1,1.1,ks=1)
v=np.exp(-np.abs(noise(2.2,51)+.2*noise(1.2,52))*7)*np.clip(noise(1.8,53)*.5+.5,0,1);out('verde','Green marble','Stone',mix(hx('#24473c'),hx('#a9c4b2'),np.clip(v*.8,0,1))*(1+.12*noise(1.2,54))[...,None],0*x,.1,1.1,ks=1)
q=noise(.15,61);out('quartz','White quartz','Stone',(.80+.035*np.clip(q,-2,2)*.6)[...,None]*[1,.99,.97],0*x,.16,.7,ks=.95,tint=['#ffffff','#e9e2d4','#c9c6c0','#8f8f8e','#55585a','#d9c9b8'])
g1=gaussian_filter(rg.randn(S,S),1.6,mode='wrap');g1/=g1.std();g2=gaussian_filter(rg.randn(S,S),2.6,mode='wrap');g2/=g2.std();c=np.where((g1>.9)[...,None],hx('#2a2a2c'),np.where((g2>.8)[...,None],hx('#8b7f74'),np.where((g1<-.9)[...,None],hx('#f0eeea'),hx('#b5afa8'))));out('granite','Granite','Stone',np.stack([gaussian_filter(c[...,i],.7,mode='wrap') for i in range(3)],2),0*x,.15,.6,ks=.95)
b=np.sin(2*pi*(y*18+.10*noise(2.6,71)))*.5+.5;pt=gaussian_filter((rg.rand(S,S)>.9985).astype(float),(1.1,3.5),mode='wrap');pt=np.clip(pt/pt.max()*3,0,1);out('traver','Travertine','Stone',mix(hx('#e6d8c0'),hx('#c8b192'),b*.55+.12*np.clip(noise(1.4,72),-1,1)+.1)*(1-.45*pt)[...,None],-pt*.0012,.38+.4*pt,1.3,ks=.6)
photo('concr','Concrete','Stone','brushed_concrete',2.2,gain=2.3,sat=.35);photo('plast','Limewash plaster','Paint','white_plaster_02',2.4,flat=.75,tint=PT)
# wood
for k,n,rep in(('floor0','Light oak planks',2.),('floor1','Oak planks',2.),('floor2','Oak herringbone',1.5),('floor3','Brown planks',2.)):reg('w_'+k,n,'Wood',k,rep,r=1.15,ks=.9)
reg('w_oak','Smooth oak','Wood','oak',1.1,ks=.7);reg('w_walnut','Smooth walnut','Wood','walnut',1.,ks=.7);reg('w_bamboo','Bamboo','Wood','bamboo',.7,ks=.7)
photo('blackoak','Black oak','Wood','black_oak_veneer',1.1,gain=.35,ks=.7);photo('darkpl','Dark walnut planks','Wood','plank_flooring_04',2.2,ks=.8);photo('butcher','Butcher block','Wood','wooden_floor_02',1.3,ks=.7)
photo('greywash','Washed grey oak','Wood','laminate_floor_02',2.,gain=1.7,sat=.35,ks=.8)
rep=1.2;nb=8;X=(x*nb)%1;m=sm(.004,.02,np.minimum(X,1-X));out('shiplap','Shiplap boards','Wood',(.80*(.35+.65*m)*(1+.012*noise(1.2,81)))[...,None]*[1,.995,.985],m*.006,.45,rep,tint=WH)
M['shiplap']['rot']=1
o=(np.asarray(Image.open('site/mats/oak_d.jpg').convert('RGB').resize((S,S)))/255.)**2.2;w_=(np.asarray(Image.open('site/mats/walnut_d.jpg').convert('RGB').resize((S,S)))/255.)**2.2
X=(x*24)%1;m=sm(.17,.21,X)*sm(.83,.79,X)
out('slats','Oak slats','Wood',o*(.06+.94*m)[...,None],gaussian_filter(m,1.2,mode='wrap')*.008,.5,.96);out('slatw','Walnut slats','Wood',w_*(.06+.94*m)[...,None],gaussian_filter(m,1.2,mode='wrap')*.008,.5,.96)
X=(x*4)%1;Y=(y*2)%1;dd=np.minimum(np.minimum(X,1-X)*.3,np.minimum(Y,1-Y)*.6);h=sm(.035,.05,dd);out('panel','Square panelling','Wood',(.8*(1+.008*noise(1,82)))[...,None]*[1,.995,.985],-h*.009,.42,1.2,tint=WH)
photo('brick','Red brick','Brick','red_brick_03',1.6);photo('brickw','Painted brick','Brick','painted_brick',2.2,flat=.55,tint=WH);photo('brickb','Grey brick','Brick','blue_floor_tiles_01',1.8,gain=1.4,sat=.35)
# carpet
CP=['#e9e2d4','#cfc6b8','#a9a39b','#77736d','#3f4247','#8f9a8b','#5d7468','#7e95a6','#33475c','#c79a8c','#8d4d45','#c9a66b']
photo('plush','Plush carpet','Carpet','curly_teddy_natural',.8,flat=1,tint=CP,fab=1);photo('loop','Loop carpet','Carpet','knitted_fleece',.5,flat=1,tint=CP,fab=1);photo('sisal','Sisal','Carpet','hessian_230',.5,gain=1.7,sat=.8);photo('plaid','Plaid wool','Carpet','wool_boucle',.8,gain=1.1)
r_=np.sin(2*pi*(x*32));out('ribc','Ribbed carpet','Carpet',(.62*(1+.10*noise(.1,91))*(.72+.28*(r_*.5+.5)))[...,None]*[1,1,1],r_*.0015+.0003*noise(.2,92),.95,.64,tint=CP,fab=1)
# wallpaper
def paper(id,n,f,rep,tint=None,hgt=None):
    c=draw(f)*.84;out(id,n,'Wallpaper',c*(1+.012*noise(.1,95))[...,None],.00006*noise(.4,96) if hgt is None else hgt,.75,rep,**(dict(tint=tint) if tint else {}))
def wrap(D,W,fn):
    for a in(-1,0,1):
        for b in(-1,0,1):fn(a*W,b*W)
WP=['#ffffff','#e6dfd2','#d5dccf','#a9bba9','#c9d8de','#93b0c0','#5c7f99','#eccfc4','#d9a08c','#ecd9a6','#cbbfd3','#9a9690']
def stripes(D,W,im):
    for i in range(6):D.rectangle([i*W/6,0,(i+.5)*W/6,W],fill='#c9c9c9')
def pin(D,W,im):
    for i in range(16):D.rectangle([(i+.5)*W/16-W*.002,0,(i+.5)*W/16+W*.002,W],fill='#8c8c8c')
def scal(D,W,im):
    n=5;r=W/n/2
    for j in range(2*n+2,-3,-1):
        for i in range(-1,n+1):
            cx=(i+.5*(j%2)+.5)*2*r;cy=j*r
            for k,c in enumerate(('#b5b5b5','#ffffff','#cccccc','#ffffff','#b5b5b5','#ffffff')):
                q=r*(1-.17*k);D.pieslice([cx-q,cy-q,cx+q,cy+q],180,360,fill=c)
def ging(D,W,im):
    n=8;t=W/n
    for i in range(n):
        for j in range(n):D.rectangle([i*t,j*t,(i+1)*t,(j+1)*t],fill=['#ffffff','#d3d3d3','#a4a4a4'][i%2+j%2])
def dots(D,W,im):
    n=6
    for j in range(n*2):
        for i in range(-1,n+1):cx=(i+.5*(j%2)+.25)*W/n;cy=(j+.5)*W/n/2;r=W*.013;D.ellipse([cx-r,cy-r,cx+r,cy+r],fill='#9a9a9a')
def arch(D,W,im):
    n=4;t=W/n
    for j in range(n):
        for i in range(-1,n+1):
            cx=(i+.5+.5*(j%2))*t;y1=(j+1)*t
            for k,c in enumerate(('#a9a9a9','#ffffff','#c4c4c4','#ffffff','#a9a9a9')):r=t*(.46-.085*k);D.pieslice([cx-r,y1-t*.5-r,cx+r,y1-t*.5+r],180,360,fill=c);D.rectangle([cx-r,y1-t*.5-1,cx+r,y1],fill=c)
def leafs(bg,cs,stem,seed,num=44,fan=False):
    def f(D,W,im):
        D.rectangle([0,0,W,W],fill=bg);g=np.random.RandomState(seed);P=[]
        while len(P)<num:
            c=g.rand(2);b=max(P,key=lambda p:-min(np.hypot((c[0]-p[0]+.5)%1-.5,(c[1]-p[1]+.5)%1-.5),9)) if P else None
            if b is None or np.hypot((c[0]-b[0]+.5)%1-.5,(c[1]-b[1]+.5)%1-.5)>.62/np.sqrt(num):P.append(c)
            elif g.rand()<.002:break
        for k,c in enumerate(P):
            a=g.rand()*2*pi;Ln=W*g.uniform(.14,.2)*(1.25 if fan else 1);col=cs[k%len(cs)];cv=g.uniform(-.9,.9)
            def one(ox,oy):
                X,Y=c[0]*W+ox,c[1]*W+oy;pts=[];n=8 if not fan else 13
                for s in range(41):
                    t=s/40;an=a+cv*(t-.5);pts.append((X,Y));X+=np.cos(an)*Ln/40;Y+=np.sin(an)*Ln/40
                D.line(pts,fill=stem,width=max(2,int(W*.0022)))
                for q in range(1,n+1):
                    t=q/n;px,py=pts[int(t*39)];an=a+cv*(t-.5);le=Ln*(.36 if not fan else .55)*np.sin(pi*(.18+.72*t))
                    for sd in(-1,1):
                        th=an+sd*(1.0-.55*t);w=le*(.13 if not fan else .08);e=[];
                        for s in range(17):u=s/16;e.append((px+np.cos(th)*le*u-np.sin(th)*w*np.sin(pi*u**.8),py+np.sin(th)*le*u+np.cos(th)*w*np.sin(pi*u**.8)))
                        for s in range(16,-1,-1):u=s/16;e.append((px+np.cos(th)*le*u+np.sin(th)*w*np.sin(pi*u**.8),py+np.sin(th)*le*u-np.cos(th)*w*np.sin(pi*u**.8)))
                        D.polygon(e,fill=col)
            wrap(D,W,one)
    return f
def coral(bg,fg,seed=3):
    def f(D,W,im):
        D.rectangle([0,0,W,W],fill=bg);g=np.random.RandomState(seed)
        for gx,gy in((.2,.36),(.7,.86),(.52,.3),(.05,.8),(.88,.46),(.38,.72)):
            segs=[]
            def br(px,py,a,l,w,d):
                n=8
                for s in range(n):nx,ny=px+np.cos(a)*l/n,py+np.sin(a)*l/n;segs.append((px,py,nx,ny,w*(1-.3*s/n)));px,py=nx,ny;a+=g.uniform(-.13,.13)
                if d:
                    for k in range(2 if g.rand()<.75 else 3):br(px,py,a+g.uniform(-.75,.75),l*g.uniform(.68,.9),w*.7,d-1)
            for k in range(3):br(gx,gy,-pi/2+(k-1)*.45,.085,.011,5)
            def one(ox,oy):
                for a,b,c,d,w in segs:
                    r=w*W/2;D.line([a*W+ox,b*W+oy,c*W+ox,d*W+oy],fill=fg,width=max(2,int(2*r)));D.ellipse([c*W+ox-r,d*W+oy-r,c*W+ox+r,d*W+oy+r],fill=fg)
            wrap(D,W,one)
    return f
paper('wstripe','Wide stripe',stripes,.9,WP);paper('wpin','Pinstripe',pin,.8,WP);paper('wscal','Shells',scal,.75,WP);paper('wging','Gingham',ging,.4,WP);paper('wdots','Dots',dots,.6,WP);paper('warch','Arches',arch,.8,WP)
paper('wleaf','Leaves',leafs('#f4f0e6',['#6f8a70','#8fa58a','#4f6d5c'],'#5d7560',5),1.1);paper('wpalm','Palm fronds',leafs('#1f3a35',['#4f7d68','#6d9a7f','#386354'],'#7ea78c',8,18,True),1.3);paper('wblush','Blush leaves',leafs('#f3dfd5',['#d59c88','#c98871','#e5b9a8'],'#b98973',12),1.1)
paper('wcoral','Coral',coral('#f5f2ea','#4f83a3'),1.0);paper('wcoralr','Pink coral',coral('#fbf3ec','#dd8f7c',6),1.0)
photo('grass','Grasscloth','Wallpaper','rough_linen',.5,flat=1.4,tint=WP)
M['flow']=dict(M['clear'],r=.05);json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
W=10;O=Image.new('RGB',(W*136,(len(L)+W-1)//W*152))
for i,e in enumerate(L):O.paste(Image.open(f"site/fin/{e['id']}.jpg"),(i%W*136,i//W*152));ImageDraw.Draw(O).text((i%W*136,i//W*152+134),e['n'],fill='white')
O.save('/tmp/claude-0/s/865137171667/scratchpad/fin.png')
