"""Finishes for old houses: clapboard, fish-scale shingles, slate roofs, damask -> site/mats, site/mats.json, site/finishes.json, site/fin"""
import json,numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as gf;from math import pi
M=json.load(open('site/mats.json'));NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco'];L=[f for f in json.load(open('site/finishes.json')) if f['id'] not in NEW];S=1024;y,x=np.mgrid[0:S,0:S]/S;g=np.random.RandomState(4)
def nz(s,k=1.,ax=(1,1)):a=gf(g.randn(S,S),(s*ax[0],s*ax[1]),mode='wrap');return a/a.std()*k
def save(id,n,grp,al,ht,ro,rep,tints,scale,ks=.35,fab=0):   # al: brightness picture, ht: height, ro: roughness
    dx=(np.roll(ht,-1,1)-np.roll(ht,1,1))*scale;dy=(np.roll(ht,-1,0)-np.roll(ht,1,0))*scale;l=np.sqrt(dx*dx+dy*dy+1);N=np.stack([-dx/l*.5+.5,dy/l*.5+.5,np.clip(ro,0,1)],2)
    al=np.clip(al,0,1);al=np.repeat(al[...,None],3,2) if al.ndim==2 else al;Image.fromarray((al*255).astype('u1')).save(f'site/mats/{id}_d.jpg',quality=88);Image.fromarray((N*255).astype('u1')).save(f'site/mats/{id}_n.jpg',quality=88)
    M[id]=dict(t=id,rep=rep,fab=fab,c=[1.12]*3,r=1,m=0,fin=1,ks=ks);t=tints[0] if tints else '#ffffff';c=np.array([int(t[i:i+2],16)/255 for i in(1,3,5)])**2.2;b=np.clip(al[:512,:512]**2.2*c*1.12,0,1)**(1/2.2);z=Image.open('site/fin/darkpl.jpg').size;Image.fromarray((b*255).astype('u1')).resize(z).save(f'site/fin/{id}.jpg',quality=86);L.append(dict(id=id,n=n,g=grp,a='#%02x%02x%02x'%tuple(int(v*255) for v in b.mean((0,1))),**({'t':tints} if tints else {})))
SIDING=['#c9d3d0','#f4f2ec','#9db4bd','#a9b99a','#e3c9a4','#d9a08c','#c7b3cf','#6f8799','#5f7a6c','#8d4a42','#e6d08a','#3a4659']
n=8;f=(y*n)%1;ht=f*.5+nz(1.2,.012,(1,14));al=.86+nz(1.5,.014,(1,18))-.30*np.exp(-(f/.045)**2)-.10*np.exp(-((1-f)/.03)**2);save('clap','Clapboard','Outside',al,gf(ht,.8,mode='wrap'),.62+nz(2,.03),1.0,SIDING,9)
def scales(nx,ny,shape):   # rows of overlapping shingles
    al=np.zeros((S,S));ht=np.zeros((S,S))
    v=y*ny;row=np.floor(v).astype(int)
    for k in(1,0):   # the row above hangs over this one
        r=row-k;fy=v-r;u=x*nx+.5*(r%2);c=np.floor(u).astype(int);fx=u-c-.5;h=g.rand(ny+2,nx+2)[(r%ny),(c%nx)]
        edge=1.5-(.5-np.sqrt(np.clip(.25-fx*fx,0,1)) if shape=='round' else .02*h+0*fx)*(1. if shape=='round' else 1);inside=(fy<edge)&(np.abs(fx)<.485);d=np.clip((edge-fy)/.5,0,1);tone=.78+.16*h
        al=np.where(inside,tone-.28*np.exp(-(edge-fy)/.05)*(1 if k==1 else 1),al if k==0 else .40);ht=np.where(inside,.35+.5*np.clip(fy/1.5,0,1),ht if k==0 else 0)
        if k==1:A1,H1,I1=al.copy(),ht.copy(),inside.copy();E1=edge-fy
    al=np.where(I1,A1,al*(1-.35*np.exp(-np.clip(-E1,0,9)/.12)));ht=np.where(I1,H1,ht);return al+nz(1.3,.02,(9,1)),gf(ht,1.,mode='wrap')
a,h=scales(8,8,'round');save('fscale','Fish-scale shingles','Outside',a+.05,h,.66+nz(2,.03),1.2,['#aebfc0']+SIDING,7)
a,h=scales(10,8,'square');save('shakes','Cedar shingles','Outside',a+nz(1,.03,(12,1)),h,.8+nz(2,.03),1.3,['#a98d6c','#8d5a34','#c9b99a','#8a8580','#5f7a6c','#7d3f4a','#3a4659','#f4f2ec'],8)
a,h=scales(8,10,'square');save('rslate','Slate roof','Outside',a*.95+nz(5,.025),h,.55+nz(4,.06),1.9,['#6b7078','#4f545c','#7a6b70','#5f6f68','#8a5a4a','#3b3a3a'],7,ks=.5)
u=(x*10)%1;v=(y*7)%1;c=np.sqrt(np.clip(1-((u-.5)*2)**2,0,1));r_=np.floor(y*7).astype(int);q=g.rand(8,11)[r_%8,np.floor(x*10).astype(int)];al=.55+.34*c+.12*(q-.5)-.35*np.exp(-(v/.06)**2);save('rtile','Clay tile roof','Outside',al,gf(c*.7+v*.35,1.2,mode='wrap'),.75+nz(3,.04),2.1,['#c2714b','#a8542a','#b98973','#8a4a3a','#8a8580'],10)
save('stucco','Stucco','Outside',.86+nz(7,.018)+nz(1.5,.02),nz(2.2,.10)+nz(6,.12),.85+0*x,1.3,['#f3e6d6','#fbf4e2','#e3c4a0','#d9a08c','#f4f2ec','#c9b99a','#e6c36a'],2.2)
# wallpapers
def damask():   # a mirrored leaf motif on a half-drop repeat
    a=np.zeros((S,S))
    def leaf(X,Y,cx,cy,an,l,w):
        dx,dy=X-cx,Y-cy;u=(dx*np.sin(an)-dy*np.cos(an))/l;v=(dx*np.cos(an)+dy*np.sin(an))/w;b=(u>0)&(u<1)&(np.abs(v)<np.sin(np.clip(u,0,1)*pi)**.8);return b&~((np.abs(v)<.10)&(u>.12)&(u<.86))
    for ox,oy in((.25,.25),(.75,.75),(.25,1.25),(.75,-.25)):
        X=np.abs(x-ox)/1.35;Y=(y-oy)/1.35
        for cy,an,l,w in((.13,2.35,.13,.030),(.09,1.75,.15,.032),(.04,1.15,.15,.030),(-.02,.70,.13,.026),(.17,2.9,.10,.022)):a+=leaf(X,Y,.012,cy,an,l,w)
        a+=leaf(X,Y,0,-.03,0,.20,.045);a+=((X/.022)**2+((Y-.02)/.045)**2<1)
        for r in range(5):t=.35+r*.45;a+=(np.hypot(X-.165*np.sin(t)-.03,Y+.02+.19*np.cos(t))<.0085)
    q=.17*np.cos(2*pi*(y-.25));L1=lambda v:np.abs((v+.5)%1-.5);sl=np.sqrt(1+(1.07*np.sin(2*pi*(y-.25)))**2)
    for v in(x-.5-q,x+q):a+=(L1(v)<.0055*sl)|(np.abs(L1(v)-.018*sl)<.0022*sl)
    return gf(np.clip(a,0,1).astype(float),1.1,mode='wrap')
d=damask();save('wdamask','Damask','Wallpaper',.72+.20*d+nz(1.2,.008),d*.4,.72-.30*d,.62,['#8fa08d','#7d3f4a','#c9b08a','#6d7f92','#efe3d3','#3a4659','#c79a96','#2f4a43'],2.5,ks=.4)
def vine(col1,col2,bg):
    im=np.ones((S,S,3))*np.array(bg);
    def put(m,c):
        nonlocal im;m=gf(m.astype(float),.9,mode='wrap')[...,None];im=im*(1-m)+np.array(c)*m
    for ox in(.25,.75):
        s=1 if ox<.5 else -1;cx=ox+.07*np.sin(y*2*pi+(0 if s>0 else pi));put(np.abs(x-cx)<.0045,col1)
        for i in range(10):
            yy=(i+.5)/10;c0=ox+.07*np.sin(yy*2*pi+(0 if s>0 else pi));sd=1 if i%2 else -1;an=sd*.9;dx=x-(c0+sd*.045);dy=((y-(yy-.015)+.5)%1)-.5;a_=dx*np.cos(an)+dy*np.sin(an);b_=-dx*np.sin(an)+dy*np.cos(an);put((a_/.045)**2+(b_/.017)**2<1,np.array(col1)*(1.12 if i%3 else .9))
        for i in range(3):
            yy=(i+.33)/3;c0=ox+.07*np.sin(yy*2*pi+(0 if s>0 else pi));sd=-1 if i%2 else 1;dx=x-(c0+sd*.075);dy=((y-yy+.5)%1)-.5;R=np.hypot(dx,dy);t=np.arctan2(dy,dx);put(R<.042*(1+.16*np.cos(5*t)),col2);put(R<.027*(1+.14*np.cos(5*t+.6)),np.array(col2)*.86);put(R<.011,[.93,.80,.45])
    return im
im=vine([.42,.52,.38],[.80,.50,.47],[.95,.92,.84]);save('wvine','Climbing roses','Wallpaper',im+nz(1,.006)[...,None],0*x,.8+0*x,.75,None,1,ks=.25)
st=((x*6)%1<.5).astype(float);r=(np.abs((x*6)%.5-.25)<.012).astype(float);sp=(np.hypot(((x*6)%1-.75)/1.0,((y*8+.0)%1-.5)*.75)<.10).astype(float);d=gf(np.clip(st*.55+sp,0,1),1.,mode='wrap');save('wregal','Parlor stripe','Wallpaper',.70+.22*d+nz(1.2,.008),d*.2,.7-.2*d,.72,['#a9b99a','#c9b08a','#7d3f4a','#6d7f92','#efe3d3','#c79a96'],2,ks=.4)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
O=Image.new('RGB',(4*300,3*300))
for i,k in enumerate(NEW):O.paste(Image.open(f'site/mats/{k}_d.jpg').resize((300,300)),(i%4*300,i//4*300))
O.save('/tmp/claude-0/s/865137171667/scratchpad/m4.png')
