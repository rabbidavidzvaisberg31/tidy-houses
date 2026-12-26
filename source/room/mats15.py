"""For the New Orleans shotgun house of 1895, own designs: pressed tin, beadboard, magnolia paper, old heart pine, a standing-seam tin roof, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['tinp','beadb','wmagn','hpine','tinrf']");exec(src);g=np.random.RandomState(95)
from PIL import Image,ImageDraw
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);R=np.random.RandomState(12);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0])
bump=lambda d,w:np.exp(-(d/w)**2)
# ---------- pressed tin: a raised frame, a ring of petals, a button
n=3;u,v=(x*n)%1-.5,(y*n)%1-.5;e=np.maximum(np.abs(u),np.abs(v));r=np.hypot(u,v);a=np.arctan2(v,u)
h=.9*bump(e-.455,.018)+.55*bump(e-.40,.010)+np.where(e<.38,.75*np.clip(1-np.abs(r-(.20+.055*np.cos(8*a)))/.030,0,1)**.7,0)+.9*np.clip(1-(r/.070)**2,0,1)**.5+.45*bump(r-.105,.012)
cu,cv=.5-np.abs(u),.5-np.abs(v);k=np.hypot(cu-.155,cv-.155);h+=np.where(e<.40,.6*np.clip(1-np.abs(k-.045)/.018,0,1)+.6*np.clip(1-(k/.022)**2,0,1),0);t=(np.abs(u)*24)%1-.5;q=(np.abs(v)*24)%1-.5;b=np.where(np.abs(v)>np.abs(u),t,q);h+=np.where(np.abs(e-.43)<.010,.35*np.clip(1-(b/.35)**2,0,1),0)
h=gf(h,1.6,mode='wrap');sh=gf(h,9,mode='wrap');save('tinp','Pressed tin','Outside' if 0 else 'Tile',np.clip(.86+.16*(h-sh)+nz(1.2,.008),0,1),h*2.6,.34+nz(3,.03),1.0,['#f4f1e8','#c8d0cf','#9fb8b4','#d9b98a','#b7835c','#55606a','#e4c3bb'],1.8,ks=.7)
# ---------- beadboard
n=10;f=(x*n)%1;ht=np.ones((S,S))-1.*bump(f-.03,.018)-.9*bump(f-.17,.018)+.35*np.clip(1-((f-.10)/.055)**2,0,1);al=.92+nz(1.4,.010,(24,1))-.30*bump(f-.03,.016)-.20*bump(f-.17,.016)
save('beadb','Beadboard','Wood',al,gf(ht,1.0,mode='wrap')*1.2,.50+nz(2,.03),1.0,['#f4f1e8','#cfe0dc','#a9c6c0','#e8d6a8','#e3b5a5','#8fa3a0','#c9b8d6','#5f7f7c'],4)
# ---------- magnolia paper
im,D=new(hx('#2f5a52'));GR=['#4f7f5a','#3f6d4c','#6b9468'];BR='#8a6a48'
def mag(x_,y_,r,rot):
    for k,(l,w,c,m_) in enumerate(((1.,.62,'#e9e2cd','#d2c8ab'),(.80,.52,'#f6f1e2','#ded5bc'),(.52,.40,'#fffaf0','#e6dec8'))):
        for i in range(6 if k<2 else 4):leafp(D,x_,y_,rot+k*.5+i*2*pi/(6 if k<2 else 4),r*l,r*w,hx(c),True,None);an=rot+k*.5+i*2*pi/(6 if k<2 else 4);disc(D,x_+r*l*.60*np.cos(an),y_+r*l*.60*np.sin(an),r*l*.29,hx(c));leafp(D,x_,y_,an,r*l*.80,r*w*.22,hx(m_))
    disc(D,x_,y_,r*.15,hx('#c9a94e'));disc(D,x_,y_,r*.08,hx('#8f9a4a'))
def wav(P,c,w):
    for ox in(-1,0,1):
        for oy in(-1,0,1):D.line([((p+ox)*Z,(q_+oy)*Z) for p,q_ in P],fill=c,width=int(w*Z),joint='curve')
for x0,ph in((.25,0),(.75,.5)):
    t=np.linspace(0,1,60);wav([(x0+.07*np.sin(2*pi*(i+ph)),i) for i in t],hx(BR),.008)
    for j in range(16):s=j/16+.02;xx=x0+.07*np.sin(2*pi*(s+ph));d=1 if j%2 else -1;leafp(D,xx,s,(-.75 if d>0 else pi+.75)+.25*np.sin(j*2.1),.150,.060,hx(GR[j%3]),True,hx('#a8bf8a'))
    for j,(yy,rr) in enumerate(((.18,.115),(.68,.095))):xx=x0+.07*np.sin(2*pi*(yy+ph))+(.05 if j else -.05);mag(xx,yy+(.12 if ph else 0),rr,.3+j)
save('wmagn','Magnolia branches','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.4,None,3)
# ---------- old heart pine: narrow boards, red-brown, strong grain
n=11;row=np.floor(x*n).astype(int);f=(x*n)%1;off=g.rand(n)[row];ys=(y*1+off)%1;j=np.minimum(ys,1-ys)<.0016;tone=g.rand(n)[row];gr=np.sin((f*2.2+.5*np.sin(ys*2*pi)*(tone-.5)+tone*7+nz(6,.35,(10,1)))*2*pi*1.7);al=.62+.13*tone+.085*gr+nz(1.0,.030,(26,1))
B0=np.array([.55,.33,.19]);A=al[...,None]*(B0/.62)*(1+.10*(tone[...,None]-.5)*np.array([0,.6,1.]));gap=np.minimum(f,1-f)<.013;A=np.where((gap|j)[...,None],A*.32,A);save('hpine','Old heart pine','Wood',np.clip(A*1.02,0,1),gf(np.where(gap|j,0,1.)+0*x,.9,mode='wrap')+gr*.03,.36+.10*(1-tone)+nz(2,.03),1.1,None,3)
# ---------- standing-seam tin roof
n=4;f=(x*n)%1;d=np.minimum(f,1-f);h=1.0*np.clip(1-(d/.030)**4,0,1);al=.86+nz(9,.012)+nz(2,.012,(14,1))-.28*bump(d-.040,.016)+.08*np.clip(1-(d/.02)**2,0,1);save('tinrf','Tin roof with standing seams','Outside',al,gf(h,1.0,mode='wrap')*1.6,.42+nz(5,.08),1.6,['#b9c1c4','#8f4a3c','#6f8f86','#4a4f55','#d8d6cc','#7f8f6a'],6,ks=.7)
# ---------- rugs
im=Image.new('RGB',(2400,1600),hx('#e4dac6'));D=ImageDraw.Draw(im);X=0;P=['#8a3b3a','#e4dac6','#3f6a62','#c99a45','#d8c3b0','#5a4a72','#e4dac6','#b9694f','#2f4a5c','#e6d6a8'];i=0
while X<2400:   # rag rug: woven stripes with flecks
    w=int(R.choice([26,40,64,90]));c=np.array(hx(P[i%len(P)]));D.rectangle([X,0,X+w,1600],fill=tuple(c))
    for q in range(0,1600,11):D.line([(X,q),(X+w,q)],fill=tuple(int(v) for v in np.clip(c*(.86+.22*R.rand()),0,255)),width=6)
    X+=w;i+=1
picz('rugrr',im,1152,768)
im=Image.new('RGB',(2400,1600),hx('#6f3a3a'));D=ImageDraw.Draw(im);Z=1600;rc=lambda m_,c:D.rectangle([m_*Z,m_*Z,2400-m_*Z,1600-m_*Z],fill=hx(c));rc(.035,'#d9c08a');rc(.045,'#2f4a4a');rc(.150,'#d9c08a');rc(.160,'#e9dfc8')
def lf(x_,y_,a,l,w,c):leafp(D,x_,y_,a,l,w,hx(c),False)
def mg(x_,y_,r,rot=0):
    for k,(l,w,c) in enumerate(((1.,.60,'#f3ead6'),(.72,.50,'#fffaf0'))):
        for i in range(6):lf(x_,y_,rot+k*.5+i*pi/3,r*l,r*w,c)
    D.ellipse([(x_-r*.16)*Z,(y_-r*.16)*Z,(x_+r*.16)*Z,(y_+r*.16)*Z],fill=hx('#c99a45'))
def spr(x_,y_,r,rot=0,c='#5f7a60'):[lf(x_,y_,rot+i*pi/4,r*(1.55 if i%2 else 1.3),r*.50,c if i%2 else '#7f9a70') for i in range(8)];mg(x_,y_,r,rot)
for i in range(10):
    for yy in(.0975,.9025):spr(.12+i*(1.5-.24)/9,yy,.030,.2*i)
for i in range(1,6):
    for xx in(.0975,1.5-.0975):spr(xx,.0975+i*.805/6,.030,.2*i)
for i in range(5):
    for j in range(3):
        xx,yy=.29+i*.23,.27+j*.23
        if (i,j)!=(2,1):spr(xx,yy,.040,.3*(i+j),'#8a5a4a' if (i+j)%2 else '#5f7a60')
D.ellipse([.52*Z,.30*Z,.98*Z,.70*Z],fill=hx('#d9c08a'));D.ellipse([.53*Z,.31*Z,.97*Z,.69*Z],fill=hx('#6f3a3a'));spr(.75,.5,.095,0,'#7f9a70');[spr(.75+.165*np.cos(q),.5+.125*np.sin(q),.026,q) for q in np.arange(8)*pi/4]
picz('rugmg',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
