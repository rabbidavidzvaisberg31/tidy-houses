"""Extra materials and pictures used by kit2/kit3, more floors. Run after mats.py and fin.py."""
import json,numpy as np;from PIL import Image,ImageDraw;from math import pi
src=open('fin.py').read();body=src[:src.index("reg('paint'")];exec(body)
import ast
for n in ast.parse(src).body:
    if isinstance(n,ast.FunctionDef) or isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in('WH','PT','CP','WP'):exec(compile(ast.Module([n],[]),'fin','exec'))
M=json.load(open('site/mats.json'));L=json.load(open('site/finishes.json'));P=lambda c,r,m=0,**k:dict(c=c,r=r,m=m,fab=0,rep=1,**k)
M.update(leafm=P([1,1,1],.5),petal=P([1,1,1],.62),matte=P([1,1,1],.85),bake=P([1,1,1],.5),plas=P([.9,.9,.9],.38),steel=P([.72,.73,.75],.24,1),neon=P([1,1,1],.5,glow=.8),led=P([1,1,1],.5,glow=.9),water=P([.85,.94,.97],.04,glass=1),blade=P([.85,.84,.82],.45))
g=np.random.RandomState(5)
def nz(p,s=0):return noise(p,s)
def picz(k,a,w,h,rough=.9,fab=1,grain=True):   # a: srgb 0..1 array
    im=Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((w,h),Image.LANCZOS);b=np.asarray(im).astype(float)/255
    if grain:
        n=np.resize(noise(.1,3),(h,w));m=np.resize(noise(1.6,9),(h,w));b=np.clip(b*(1+.05*n+.02*m)[...,None],0,1)
    Image.fromarray((b*255).astype('u1')).save(f'site/mats/pic_{k}_d.jpg',quality=87);M['pic_'+k]=dict(t='pic_'+k,rep=0,fab=fab,c=[1,1,1],r=rough,m=0,pic=1)
hexc=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def persian(k,F,Bd,A,Bc,Dk):   # field, border, cream, accent, dark
    q=2;W,H=1152*q,768*q;im=Image.new('RGB',(W,H),F);D=ImageDraw.Draw(im);b=int(.135*H)
    def flower(x,y,r,c1_,c2_,n=8):
        for i in range(n):a=i*2*pi/n;X,Y=x+r*.62*np.cos(a),y+r*.62*np.sin(a);D.ellipse([X-r*.36,Y-r*.36,X+r*.36,Y+r*.36],fill=c1_)
        D.ellipse([x-r*.38,y-r*.38,x+r*.38,y+r*.38],fill=c2_)
    def lf(x,y,a,l,w,c):
        p=[];
        for t in np.linspace(0,1,9):p.append((x+np.cos(a)*l*t-np.sin(a)*w*np.sin(pi*t),y+np.sin(a)*l*t+np.cos(a)*w*np.sin(pi*t)))
        for t in np.linspace(1,0,9):p.append((x+np.cos(a)*l*t+np.sin(a)*w*np.sin(pi*t),y+np.sin(a)*l*t-np.cos(a)*w*np.sin(pi*t)))
        D.polygon(p,fill=c)
    # scattered garden in the field, mirrored in four
    r=np.random.RandomState(2);pts=[]
    while len(pts)<46:
        p=r.rand(2)*[W/2-b,H/2-b]
        if all(np.hypot(*(p-o))>H*.052 for o in pts):pts.append(p)
        elif r.rand()<.004:break
    for i,p in enumerate(pts):
        for sx in(-1,1):
            for sy in(-1,1):
                x,y=W/2+sx*p[0],H/2+sy*p[1];a=r.rand()*0+i;s=H*(.013+.007*(i%3))
                for j in range(4):t=np.arctan2(sy*np.sin(a+j*1.57),sx*np.cos(a+j*1.57));lf(x,y,t,s*2.3,s*.42,Bc if j%2 else Dk)
                flower(x,y,s,A if i%2 else Bc,Dk if i%2 else A)
    med=lambda k,c:D.polygon([(W/2+k*H*(.40+.045*np.cos(t*12))*np.cos(t)*1.22,H/2+k*H*(.275+.035*np.cos(t*12))*np.sin(t)) for t in np.linspace(0,2*pi,400)],fill=c)
    for k_,c in((1.05,A),(1,Bd),(.8,A),(.77,F),(.5,A),(.47,Bd),(.24,A)):med(k_,c)
    for kk,n,s in((.885,20,.016),(.62,14,.02),(.35,8,.018)):
        for i in range(n):t=i*2*pi/n;flower(W/2+kk*H*.40*1.22*np.cos(t),H/2+kk*H*.275*np.sin(t),H*s,A if kk!=.62 else Bc,Dk)
    flower(W/2,H/2,H*.045,Bc,Dk,10)
    for sx in(-1,1):   # corners
        for sy in(-1,1):
            cx,cy=W/2+sx*(W/2-b),H/2+sy*(H/2-b)
            for k_,c in((.31,A),(.295,Bd),(.2,A),(.185,F),(.09,A)):D.pieslice([cx-k_*H*(1+0),cy-k_*H,cx+k_*H,cy+k_*H],0,360,fill=c)
            for i in range(5):t=(i+.5)/5*pi/2;flower(cx-sx*H*.245*np.cos(t),cy-sy*H*.245*np.sin(t),H*.016,Bc,Dk)
    # borders
    for e,c in((b,A),(b*.95,Dk),(b*.84,Bc),(b*.78,Bd)):
        for bx in([0,0,W,e],[0,H-e,W,H],[0,0,e,H],[W-e,0,W,H]):D.rectangle(bx,fill=c)
    nx=22;ny=14
    for i in range(nx):
        x=(i+.5)*W/nx
        for y in(b*.47,H-b*.47):flower(x,y,H*.019,A if i%2 else Bc,Dk);lf(x+W/nx*.18,y,0,W/nx*.62,H*.006,A)
    for i in range(1,ny-1):
        y=(i+.5)*H/ny
        for x in(b*.47,W-b*.47):flower(x,y,H*.019,A if i%2 else Bc,Dk);lf(x,y+H/ny*.18,pi/2,H/ny*.62,H*.006,A)
    for e,w,c in((0,b*.16,Dk),(b*.16,b*.03,A)):
        for bx in([e,e,W-e,e+w],[e,H-e-w,W-e,H-e],[e,e,e+w,H-e],[W-e-w,e,W-e,H-e]):D.rectangle(bx,fill=c)
    picz(k,np.asarray(im)/255.,1152,768)
persian('rugpr','#8c2f2a','#27344f','#dfcda6','#b98a4a','#1f2638');persian('rugpb','#2f4a66','#7d3a34','#ddd0b4','#8fa9b4','#1d2a3d');persian('rugpc','#d8cdb9','#9aa9a6','#efe7d8','#b99a86','#6f7a80')
def dr(W,H,f,bg='#ece6da'):im=Image.new('RGB',(W*3,H*3),bg);f(ImageDraw.Draw(im),W*3,H*3);return np.asarray(im.resize((W,H),Image.LANCZOS))/255.
def moroc(D,W,H):
    for w,c in((.03,'#b7b7b7'),):
        for i in range(-3,5):
            for s in(-1,1):D.line([(i*W/2-s*W,-0-H*.0),(i*W/2+s*W,H*2)],fill=c,width=int(W*w))
W_=BGC='#fbf8f0'
def diamonds(D,W,H):
    n=2;s=W/n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            for ox,oy in((0,0),(.5,.5)):
                x,y=(i+ox)*s,(j+oy)*s
                for k,c in((.5,'#909090'),(.445,BGC),(.36,'#c4c4c4'),(.33,BGC),(.1,'#909090'),(.05,BGC)):D.polygon([(x-s*k,y),(x,y-s*k),(x+s*k,y),(x,y+s*k)],fill=c)
picz('rugm',dr(512,512,diamonds),512,512)
picz('rugs',dr(512,64,lambda D,W,H:[D.rectangle([a*W,0,b*W,H],fill=c) for a,b,c in((0,.34,'#fffdf6'),(.34,.40,'#b9b9b9'),(.40,.44,'#fffdf6'),(.44,.90,'#a2a2a2'),(.90,.94,'#fffdf6'),(.94,1,'#b9b9b9'))]),512,64)
picz('rugc',dr(256,256,lambda D,W,H:[D.rectangle([0,0,W,H],fill='#fffaf0'),D.rectangle([0,0,W/2,H/2],fill='#a6a6a6'),D.rectangle([W/2,H/2,W,H],fill='#a6a6a6')]),256,256)
def geo(D,W,H):
    D.rectangle([0,0,W,H],fill='#fffaf0');n=4;s=W/n
    for i in range(n):
        for j in range(n):
            f=(i+j)%2
            for k in range(4):
                e=s*(.06+.13*k)
                D.line([(i*s+e,j*s),(i*s+e,j*s+s-e),(i*s+s,j*s+s-e)] if f else [((i+1)*s-e,j*s),((i+1)*s-e,j*s+s-e),(i*s,j*s+s-e)],fill='#9b9b9b',width=int(s*.05))
picz('rugg',dr(640,640,geo),640,640)
y,x=(np.mgrid[0:512,0:768]+.5);e=np.minimum(np.minimum(x,768-x),np.minimum(y,512-y));a=np.where((e<46)[...,None],.62,np.array([.99,.95,.86])*1.0);tw=1+.07*np.sin(x*2*pi/6)*np.sin(y*2*pi/6);picz('rugb',a*tw[...,None],768,512)
y,x=(np.mgrid[0:768,0:768]+.5)/768-.5;r=np.hypot(x,y)*2;t=np.arctan2(y,x);k=np.floor(r*22);cs=np.array([hexc(c) for c in('#d9c7a3','#7f8f93','#efe6d3','#a4523f','#d9c7a3','#4a5a66','#efe6d3','#b98973')])/255.;br=np.sin(t*np.maximum(k,1)*7+np.pi*(k%2)+np.sin(r*22*2*pi)*1.2);picz('rugrb',cs[(k%8).astype(int)]*(.86+.12*br+.1*np.sin((r*22%1)*pi))[...,None],768,768)
petals=lambda n,r0,w,ph=0:np.abs(r-(r0+w*np.abs(np.cos((t+ph)*n/2))))
a=np.ones((768,768,3))*np.array([1,.97,.9]);ln=np.zeros_like(r)
for n,r0,w,th in((8,.10,.12,.012),(8,.16,.16,.01),(16,.36,.10,.012),(16,.46,.13,.01),(32,.66,.07,.01),(32,.74,.09,.012)):ln=np.maximum(ln,(petals(n,r0,w)<th))
for q in(.34,.36,.64,.93,.96):ln=np.maximum(ln,np.abs(r-q)<.006)
ln=np.maximum(ln,(r>.96));ln=np.maximum(ln,((r>.86)&(r<.91)&(np.cos(t*48)>.2)));ln=gaussian_filter(ln.astype(float),.8);picz('rugrm',a*(1-.42*ln)[...,None],768,768)
c=np.array([hexc(z) for z in('#f3e3c4','#e2a33c','#c9693a','#f3e3c4')])/255.;ray=(np.cos(t*16)>0);a=np.where((r<.34)[...,None],c[1],np.where((r<.40)[...,None],c[0],np.where((ray&(r<.88))[...,None],np.where((r<.64)[...,None],c[1],c[2]),c[0])));picz('rugsun',a,768,768)
# three prints
def paper_(f,k):
    picz(k,dr(480,600,f,'#f2ebdd'),480,600,.8,0)
paper_(lambda D,W,H:[D.ellipse([W*.18,H*.1,W*.68,H*.5],fill='#c96f4a'),D.pieslice([W*.3,H*.36,W*1.02,H*.94],90,270,fill='#34504f'),D.ellipse([W*.52,H*.42,W*.86,H*.69],fill='#e0b160'),D.rectangle([W*.14,H*.78,W*.62,H*.86],fill='#8fa39a'),D.line([(W*.1,H*.62),(W*.9,H*.55)],fill='#2b2c2e',width=10)],'art0')
def waves(D,W,H):
    for i,c in enumerate(('#dfe7e4','#b5cdd0','#7fa9b2','#4c7f90','#2c5a70','#1d3f55')):D.polygon([(0,H)]+[(X,H*(.3+.12*i)+H*.045*np.sin(X/W*6+i*1.7)+H*.02*np.sin(X/W*15+i)) for X in np.linspace(0,W,120)]+[(W,H)],fill=c)
    D.ellipse([W*.62,H*.09,W*.8,H*.235],fill='#e8b36a')
paper_(waves,'art1');paper_(lambda D,W,H:[D.rectangle([W*.1,H*.08,W*.9,H*.36],fill='#d9a08c'),D.rectangle([W*.1,H*.38,W*.56,H*.92],fill='#5c6f60'),D.rectangle([W*.585,H*.38,W*.9,H*.62],fill='#e6c36a'),D.rectangle([W*.585,H*.64,W*.9,H*.92],fill='#26374a')],'art2')
# ---------- more floors
NEW={'chevron','basketw','widep','greypl','ebony','cherry','versail','hexwood','chkwood','polconc','cork','limest','bluest','pebble','cobble','herbrick','encau','encst','bwpenny','diamt','mosaic','shag','leop','trell','gridc','colblk','rainb','pink','rubber'};L=[f for f in L if f['id'] not in NEW]
WD=lambda n:(np.asarray(Image.open(f'site/mats/{n}_d.jpg').convert('RGB').resize((S,S)))/255.)**2.2
oak=WD('oak');wal=WD('walnut');y,x=(np.mgrid[0:S,0:S]+.5)/S
def samp(tex,u,v):return tex[(np.floor(v*S).astype(int))%S,(np.floor(u*S).astype(int))%S]
def rnds(i,j,k=0):return np.random.RandomState(7+k).rand(64,64)[(j.astype(int))%64,(i.astype(int))%64]
def planks(id,n,tex,rep,nb,gain,tint=None,off=True,rough=.42,var=.16,avg=None,gp=.0016,len_=2,**k):   # boards run up and down the picture
    X=x*nb;i=np.floor(X);fx=X-i;s=rnds(i,0*i,1);Y=(y*len_+np.where(off,np.round(s*4)/4,0));j=np.floor(Y);fy=Y-j;j=j%len_;q=rnds(i,j,2);w=rep/nb;d=np.minimum(np.minimum(fx,1-fx)*w,np.minimum(fy,1-fy)*rep/len_);m=sm(gp*.4,gp*1.5,d);u=fx*w/1.05+q*7;v=fy*rep/len_/1.05+q*13;c=samp(tex,u,v)*np.array(gain)*(1+var*(q-.5)*2)[...,None];out(id,n,'Wood',c*(.25+.75*m)[...,None],m*.0012,rough+.25*(1-m),rep,tint=tint,ks=.8,**k)
planks('widep','Wide pale planks',oak,2.0,8,(1.18,1.2,1.25),len_=1,var=.09);planks('greypl','Weathered grey planks',(oak@[.3,.59,.11])[...,None]*[1,.98,.95],1.8,12,(.85,.86,.88),var=.24,rough=.6);planks('ebony','Ebony planks',wal,1.8,14,(.14,.13,.13),var=.35,rough=.3);planks('cherry','Cherry planks',oak,1.8,16,(.80,.40,.25),var=.22,rough=.32);planks('pink','Painted planks',(oak@[.3,.59,.11])[...,None]*.3+.62,1.6,10,(1,1,1),tint=WH,var=.05,rough=.4)
def cells(id,n,rep,fn,**k):c,m,r=fn();out(id,n,'Wood',c*(.28+.72*m)[...,None],m*.001,r+.2*(1-m),rep,ks=.8,**k)
def chev():   # zigzag boards
    rep=1.44;nc=4;X=x*nc;i=np.floor(X);fx=X-i;s=np.where(i%2==0,1,-1);cw=rep/nc;Y=y*rep-s*(fx-.5)*cw;b=rep/16;j=np.floor(Y/b);fy=Y/b-j;q=rnds(i,j%16,3);d=np.minimum(np.minimum(fx,1-fx)*cw,np.minimum(fy,1-fy)*b*.7);m=sm(.0006,.002,d);u=(fy*b*.7)/1.05+q*5;v=(fx*cw*1.41)/1.05+q*11;return samp(oak,u,v)*(1+.2*(q-.5))[...,None]*1.02,m,.4
cells('chevron','Chevron oak',1.44,chev)
def bask():
    rep=1.2;n=4;t=rep/n;i=np.floor(x*n);j=np.floor(y*n);fx=x*n-i;fy=y*n-j;v_=(i+j)%2==0;a=np.where(v_,fx,fy);b=np.where(v_,fy,fx);k=np.floor(a*5);fa=a*5-k;q=rnds(i*5+k,j,4);d=np.minimum(np.minimum(fa,1-fa)*t/5,np.minimum(b,1-b)*t);m=sm(.0005,.002,d);return samp(oak,fa*t/5+q*5,b*t+q*9)*(1+.3*(q-.5))[...,None]*[.92,.84,.74],m,.42
cells('basketw','Parquet squares',1.2,bask)
def vers():
    rep=1.6;n=2;t=rep/n;fx=(x*n)%1;fy=(y*n)%1;i=np.floor(x*n);j=np.floor(y*n);e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));u=(fx+fy)/1.4142;v=(fx-fy)/1.4142;bw=.11;pr=.2357;du=np.abs((u/pr+.5)%1-.5)*pr;dv=np.abs((v/pr+.5)%1-.5)*pr;fr=e<.085;su=du<bw/4;sv=dv<bw/4;chk=(np.floor(u/pr+.5)+np.floor(v/pr+.5))%2==0;on=np.where(su&sv,chk,su);d=np.full((S,S),1.);
    d=np.minimum(d,np.abs(e-.085));d=np.where(fr,np.minimum(np.abs(e-.085),e),np.minimum(d,np.minimum(np.abs(du-bw/4),np.abs(dv-bw/4))));m=sm(.0008,.0032,d*t);q=np.where(fr,.2+.3*((np.minimum(fx,1-fx)<.085)),np.where(su|sv,np.where(on,.55,.75),rnds(np.floor(u/pr),np.floor(v/pr)%40,6)));a=np.where(fr,np.where(np.minimum(fx,1-fx)<.085,fx,fy),np.where(on,v,u));b=np.where(fr,np.where(np.minimum(fx,1-fx)<.085,fy,fx),np.where(on,u,v));return samp(oak,b*t+q*5,a*t+q*9)*(1+.4*(q-.5))[...,None]*[.80,.70,.58],m,.38
cells('versail','French parquet',1.6,vers)
def chkw():n=8;i=np.floor(x*n);j=np.floor(y*n);fx=x*n-i;fy=y*n-j;q=rnds(i,j,8);k=(i+j)%2;d=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))*.2;m=sm(.0004,.0018,d);return np.where(k[...,None]>.5,samp(wal,fx*.2+q*5,fy*.2+q*9)*.45,samp(oak,fx*.2+q*5,fy*.2+q*9)*1.12),m,.35
cells('chkwood','Two-tone wood squares',1.6,chkw)
d,ii=hexd(1.2,6);q=np.random.RandomState(3).rand(4000)[ii];o3=[samp(oak,x*np.cos(a)+y*np.sin(a),-x*np.sin(a)+y*np.cos(a)) for a in(0,1.047,2.094)];z=(q*3).astype(int);c=np.where((z==0)[...,None],o3[0],np.where((z==1)[...,None],o3[1]*.72,o3[2]*1.15));m=sm(.0005,.002,d);out('hexwood','Hexagon wood','Wood',c*(.3+.7*m)[...,None],m*.001,.45,1.2,ks=.8)
n1=noise(1.9,101);n2=noise(1.1,102);CC=['#ffffff','#d9d3c8','#a9a7a3','#7a7a79','#4d4e50','#b7c0bd'];out('polconc','Polished concrete','Stone',(.64*(1+.07*n1+.035*n2))[...,None]*[1,.99,.97],0*x,.24+.03*n1,2.0,tint=CC,ks=.8)
gr=noise(.5,103);sp=np.clip(gaussian_filter(np.random.RandomState(4).randn(S,S),2,mode='wrap')*8,-1,1);cb=np.array(hx('#c79a63'))*(1+.10*gr+.22*sp)[...,None];out('cork','Cork','Wood',cb,sp*.0002,.75,.8,ks=.4);M['cork']['uvrep']=1
m,d_,a,i,j=tiles(1.8,.9,.45,.004,.5,14);out('limest','Limestone tile','Stone',mix((.62,.58,.52),np.array(hx('#ddd0ba'))*(1+.06*noise(1.7,104)+.03*noise(.6,105))[...,None]*(1+.1*(a[...,0]-.5))[...,None],m),m*.0015,.42+.3*(1-m),1.8,ks=.6)
m,d_,a,i,j=tiles(1.6,.8,.4,.006,.5,15);out('bluest','Bluestone tile','Stone',mix((.25,.25,.25),np.array(hx('#6d7a86'))*(1+.13*noise(1.8,106)+.05*noise(.8,107))[...,None]*(1+.3*(a[...,0]-.5))[...,None],m),m*.002+.0006*noise(1.9,108),.58,1.6,ks=.5)
def vor(n,seed,jit=.42,rep=1.):   # packed stones
    g=np.random.RandomState(seed);nx=n;J=g.rand(nx,nx,2);b1=np.full((S,S),9.);b2=b1.copy();id_=np.zeros((S,S),int);gx,gy=x*nx,y*nx;ix,iy=np.floor(gx).astype(int),np.floor(gy).astype(int)
    for dx in(-2,-1,0,1,2):
        for dy in(-2,-1,0,1,2):
            cx,cy=ix+dx,iy+dy;p=J[cy%nx,cx%nx];d=np.hypot(cx+.5+(p[...,0]-.5)*2*jit+.0-gx,cy+.5+(p[...,1]-.5)*2*jit-gy);k=d<b1;b2=np.where(k,b1,np.minimum(b2,d));id_=np.where(k,(cy%nx)*nx+cx%nx,id_);b1=np.minimum(b1,d)
    return (b2-b1)/nx*rep*.5,id_
d,ii=vor(16,31,rep=.8);T=np.random.RandomState(8).rand(4096);pal=np.array([hx(c) for c in('#d8cfc0','#b8ada0','#8d8a86','#e8e2d6','#a48f7c','#6f7478')]);h=np.clip(d/.016,0,1);m=sm(.002,.005,d);out('pebble','Pebble floor','Stone',mix((.42,.40,.37),pal[(T[ii]*6).astype(int)]*(1+.08*noise(1.3,109))[...,None],m),np.sqrt(1-(1-h)**2)*.006,.5-.15*m,.8,ks=.6)
d,ii=vor(9,33,.3,rep=1.4);h=np.clip(d/.05,0,1);m=sm(.006,.016,d);out('cobble','Cobblestone','Stone',mix((.16,.15,.13),np.array(hx('#8c8780'))*(1+.5*(T[ii]-.5)+.12*noise(1.4,110))[...,None],m),np.sqrt(1-(1-h)**2)*.012,.72,1.4,ks=.4)
def herr(rep,nw,L_=2):   # herringbone, 2 by 1 bricks
    w=rep/nw;X=x*nw;Y=y*nw;i=np.floor(X).astype(int);j=np.floor(Y).astype(int);k=(i-j)%4;hz=k<2;ox=np.where(hz,i-k,i);oy=np.where(hz,j,j-(3-k));u=np.where(hz,(X-ox),(Y-oy));v=np.where(hz,Y-oy,X-ox);d=np.minimum(np.minimum(u,2-u),np.minimum(v,1-v))*w;return d,u*w,v*w,(ox%nw)*nw+(oy%nw)
d,u,v,ii=herr(1.6,16);m=sm(.002,.006,d);bk=np.array([hx(c) for c in('#a4583f','#8f4735','#b56a4c','#7d4436','#a8604a')]);T=np.random.RandomState(9).rand(4096);out('herbrick','Herringbone brick','Brick',mix((.42,.38,.33),bk[(T[ii]*5).astype(int)]*(1+.12*noise(.9,111)+.1*noise(1.8,112))[...,None],m),m*.003+.0003*noise(1,113),.8,1.6,ks=.3)
def star(D,W,im):
    n=4;t=W/n;D.rectangle([0,0,W,W],fill='#efe9dc')
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            X,Y=i*t,j*t;c,e=X+t/2,Y+t/2
            for r1,r2,cl in((.5,.28,'#2b3a4a'),(.40,.2,'#efe9dc'),(.32,.13,'#c4793f')):D.polygon([(c+t*(r1 if k%2==0 else r2)*np.cos(k*pi/8),e+t*(r1 if k%2==0 else r2)*np.sin(k*pi/8)) for k in range(16)],fill=cl)
            for a,b in((0,0),(t,0),(0,t),(t,t)):D.ellipse([X+a-.14*t,Y+b-.14*t,X+a+.14*t,Y+b+.14*t],fill='#5f8a86')
m,d_,a,i,j=tiles(.8,.2,.2,.0018);out('encst','Moroccan star tile','Tile',mix((.5,.49,.47),(1,1,1),m)*np.where(m[...,None]>.5,draw(star)*.86*(1+.03*noise(1.3,8))[...,None],1),m*.0006,.5,.8)
def quat(D,W,im):
    n=4;t=W/n;D.rectangle([0,0,W,W],fill='#f1ece1');g='#3b3f43'
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            c,e=i*t+t/2,j*t+t/2;r=.27*t
            for r_,cl in((r,g),(r*.8,'#f1ece1')):
                for dx,dy in((-1,0),(1,0),(0,-1),(0,1)):D.ellipse([c+dx*r*.75-r_*.75,e+dy*r*.75-r_*.75,c+dx*r*.75+r_*.75,e+dy*r*.75+r_*.75],fill=cl)
                D.rectangle([c-r_*.7,e-r_*.7,c+r_*.7,e+r_*.7],fill=cl)
            D.polygon([(c-.13*t,e),(c,e-.13*t),(c+.13*t,e),(c,e+.13*t)],fill=g);[D.polygon([(i*t+a*t-.1*t,j*t+b*t),(i*t+a*t,j*t+b*t-.1*t),(i*t+a*t+.1*t,j*t+b*t),(i*t+a*t,j*t+b*t+.1*t)],fill='#a9a49a') for a in(0,1) for b in(0,1)]
out('encau','Black and white pattern','Tile',mix((.5,.49,.47),(1,1,1),m)*np.where(m[...,None]>.5,draw(quat)*.86*(1+.03*noise(1.3,8))[...,None],1),m*.0006,.45,.8)
n=20;rep=.5;w=rep/n;ny=24;d=np.full((S,S),9.);who=np.zeros((S,S),int)
for j in range(-1,ny+1):
    X=x*rep-(.5*(j%2))*w;ci=np.floor(X/w).astype(int)%n;D_=np.hypot(X%w-w/2,y*rep-(j+.5)*rep/ny);k=D_<d;who=np.where(k,(j%ny)*100+ci,who);d=np.minimum(d,D_)
jj=who//100;cc=who%100;fl=((jj%12==0)&((cc-(jj%24==12)*5)%10==0))|((jj%12==1)&(((cc-(jj%24==13)*5)%10==0)|((cc-(jj%24==13)*5)%10==9)))|((jj%12==11)&(((cc-(jj%24==11)*5)%10==0)|((cc-(jj%24==11)*5)%10==9)));m=sm(.0098,.0088,d);out('bwpenny','Penny tile with flowers','Tile',mix((.5,.49,.48),np.where(fl[...,None],.04,(.82,.815,.805)),m),m*.0016*np.clip(1-(d/.0105)**4,0,1),.7-.55*m,rep,ks=.8)
u=(x+y)*4;v=(x-y)*4;fu=u-np.floor(u);fv=v-np.floor(v);dd=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))*.21;m=sm(.0008,.0025,dd);k=((np.floor(u)+np.floor(v))%2)[...,None];out('diamt','Diamond checkerboard','Tile',np.where(m[...,None]>.5,np.where(k>.5,np.array(hx('#4f6b62'))*(1+.1*noise(1.8,114))[...,None],marb(23)),.4),m*.0008,.15+.5*(1-m),1.2,ks=.95)
nb=40;i=np.floor(x*nb);j=np.floor(y*nb);fx=x*nb-i;fy=y*nb-j;q=rnds(i,j,11);mp=np.array([hx(c) for c in('#cfe3e2','#8fc0c4','#4f95a3','#2f6f86','#e9efe9')]);m=sm(.0006,.0016,np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))*.02);out('mosaic','Sea glass mosaic','Tile',mix((.7,.7,.68),mp[(q*5).astype(int)],m),m*.0012,.65-.53*m,.8,ks=.95)
CP=['#e9e2d4','#cfc6b8','#a9a39b','#77736d','#3f4247','#8f9a8b','#5d7468','#7e95a6','#33475c','#c79a8c','#8d4d45','#c9a66b'];photo('shag','Shag carpet','Carpet','curly_teddy_natural',1.6,flat=1.5,tint=CP,fab=1)
fz=(1+.10*noise(.1,91));car=lambda id,n,c,rep,**k:out(id,n,'Carpet',c*fz[...,None],.0003*noise(.2,92),.95,rep,fab=1,**k)
def trel(D,W,im):
    D.rectangle([0,0,W,W],fill='#8e8e8e');n=3;t=W/n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            for ox,oy in((0,0),(.5,.5)):
                X,Y=(i+ox+.5)*t,(j+oy+.5)*t;p=[(X+t*.5*np.sign(np.cos(a))*np.abs(np.cos(a))**1.35*.92,Y+t*.5*np.sign(np.sin(a))*np.abs(np.sin(a))**1.35*.92) for a in np.linspace(0,2*pi,80)];D.polygon(p,fill='#f4f4f4')
car('trell','Trellis carpet',draw(trel)*.8,.9,tint=CP)
car('gridc','Grid carpet',draw(lambda D,W,im:[D.rectangle([0,0,W,W],fill='#f2f2f2')]+[D.rectangle([k*W/4,0,k*W/4+W*.012,W],fill='#7d7d7d') for k in range(4)]+[D.rectangle([0,k*W/4,W,k*W/4+W*.012],fill='#7d7d7d') for k in range(4)])*.8,1.2,tint=CP)
d,ii=vor(7,41,.38,rep=.6);rr=T[ii%4096];sp1=sm(.022,.026,d);inn=sm(.036,.040,d+.004*noise(1.2,115));out('leop','Leopard carpet','Carpet',mix(hx('#c9a36b'),hx('#2c2019'),sp1*(1-inn))*(1-.25*inn)[...,None]*fz[...,None],0*x,.95,.6,fab=1)
i=np.floor(x*4);j=np.floor(y*4);cb=np.array([hx(c) for c in('#d9a08c','#e6c36a','#8fb8c4','#8f9d8c','#efe6d3','#7e95a6')]);car('colblk','Color block carpet',cb[((i*2+j*3+(i*j))%6).astype(int)],2.0)
i=np.floor(y*12);cb=np.array([hx(c) for c in('#d98c7f','#e6b36a','#ecd98a','#a3c29a','#8fb8cf','#b3a0cc')]);car('rainb','Soft rainbow stripes',cb[(i%6).astype(int)],1.5)
out('rubber','Speckled gym floor','Stone',np.where((rg.rand(S//3,S//3).repeat(3,0).repeat(3,1)>.93)[...,None],(.35,.45,.55),.035),0*x,.8,.8,ks=.2)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
sl=[f for f in L if f['id'] in NEW];O=Image.new('RGB',(8*136,4*152))
for i,e in enumerate(sl):O.paste(Image.open(f"site/fin/{e['id']}.jpg"),(i%8*136,i//8*152));ImageDraw.Draw(O).text((i%8*136,i//8*152+134),e['n'],fill='white')
O.save('/tmp/claude-0/s/865137171667/scratchpad/fin2.png');R=Image.new('RGB',(1500,900));X=0;Y=0
for k in('rugpr','rugpb','rugpc','rugm','rugs','rugc','rugg','rugb','rugrb','rugrm','rugsun','art0','art1','art2'):
    a=Image.open(f'site/mats/pic_{k}_d.jpg');a.thumbnail((290,290));R.paste(a,(X,Y));X+=300
    if X>=1500:X=0;Y+=300
R.save('/tmp/claude-0/s/865137171667/scratchpad/rugs.png')
