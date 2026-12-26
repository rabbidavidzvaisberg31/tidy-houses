"""For the Kyoto townhouse of the 1920s, own designs: straw mats, sand plaster, charred boards, grey roof tile, drifting-cloud paper; painted screens and scrolls, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['tatam','sandp','charb','kawar','wkumo']");exec(src);g=np.random.RandomState(1925)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(25)
bump=lambda d,w:np.exp(-(d/w)**2)
# ---------- straw mats, 1.8 x .9 m, laid so that no four corners meet; dark cloth along the long edges
P=np.zeros((S,S));al=np.zeros((S,S));ht=np.zeros((S,S));cl=np.zeros((S,S));wv=.5+.5*np.sin(y*256*2*pi);wh=.5+.5*np.sin(x*256*2*pi)
tone=[.0,.05,-.04,.03]
for k,(X0,Y0,h_) in enumerate(((0,0,1),(0,.25,1))) if 0 else enumerate(((0,0,1),(.0,.5,1),(.5,0,0),(.75,0,0),(.5,.5,0),(.75,.5,0)) if 0 else ((0,0,1),(0,.25,1),(.5,0,0),(.75,0,0),(.5,.5,1),(.5,.75,1),(0,.5,0),(.25,.5,0))):
    w,h=(.5,.25) if h_ else (.25,.5);u=(x-X0);v=(y-Y0);q=(u>=0)&(u<w)&(v>=0)&(v<h);e=np.minimum(v,h-v) if h_ else np.minimum(u,w-u);b=e<.0062;en=np.minimum(u,w-u) if h_ else np.minimum(v,h-v)
    s_=wv if not h_ else wh;s_=s_ if 1 else 0;rib=(wh if h_ else wv);t=[.03,-.03,.0,.045,-.02,.02,.035,-.04][k];ln=np.sin((x if h_ else y)*64*2*pi)
    al=np.where(q,.80+t+.055*(rib-.5)+.018*ln-.25*(en<.0012),al);ht=np.where(q,rib*.5+.12*ln,ht);cl=np.where(q&b,1,cl);ht=np.where(q&b,.9,ht)
n_=nz(1.2,.03)+nz(18,.022)+nz(2.5,.03,(1,8));A=(al+n_)[...,None]*np.array([.86,.80,.55]);A=A*(1+nz(40,.03)[...,None]*np.array([-.4,.2,1.2]));A=np.where(cl[...,None]>0,np.array([.13,.15,.13])*(1+.35*(.5+.5*np.sin(x*180*2*pi)*np.sin(y*180*2*pi)))[...,None],A)
save('tatam','Straw floor mats','Wood',np.clip(A,0,1),gf(ht,.6,mode='wrap')*.9,.80+nz(3,.02),3.6,None,2)
# ---------- sand plaster with short bits of straw
sp=nz(.7,1.);im=Image.new('L',(S,S),0);D=ImageDraw.Draw(im)
for _ in range(900):
    a=R.uniform(0,pi);cx,cy_=R.uniform(0,S,2);l=R.uniform(4,15)
    for ox in(-S,0,S):
        for oy in(-S,0,S):D.line([cx+ox,cy_+oy,cx+ox+l*np.cos(a),cy_+oy+l*np.sin(a)],fill=int(R.uniform(90,220)),width=1)
fb=np.asarray(im)/255.;al=.80+.030*sp+nz(30,.018)+nz(5,.012)+.10*fb;save('sandp','Sand plaster with straw','Walls',np.clip(al,0,1),gf(sp,.7,mode='wrap')*.16+fb*.25+nz(6,.05),.93+0*x,1.6,['#d8b98c','#b98f5e','#c9a37a','#8a9478','#a35f45','#e0d6be','#6f7f86','#5f4a3a','#c7b08a'],7)
# ---------- charred boards
n=9;row=np.floor(x*n).astype(int);f=(x*n)%1;tone=g.rand(n)[row];gr=nz(1.0,1.,(26,1));cr=np.clip(np.abs(np.sin((y*46+nz(5,.8)+tone*9)*pi))*1.4-.15,0,1)*np.clip(np.abs(nz(3,1.,(5,.8)))*1.8,.35,1);gap=np.minimum(f,1-f)<.018
al=np.clip(.62+.10*tone+.05*gr+.20*cr+nz(14,.04),0,1);save('charb','Charred boards','Outside',np.where(gap,.10,al),gf(np.where(gap,-.6,.4*cr+.10*gr),.7,mode='wrap')*1.3,.70-.12*cr+nz(3,.03),1.3,['#4a4541','#3a3431','#5d5650','#6a4e3a','#7d7468'],3)
# ---------- grey roof tile: broad shallow valleys with a round roll at each side
n=7;k=6;fy=(y*n)%1;row=np.floor(y*n).astype(int);fx=(x*k)%1;col=np.floor(x*k).astype(int);tone=g.rand(n,k)[row,col];ro=np.clip(1-((fx-.86)/.15)**2,0,1)**.5;va=.30*((fx-.36)/.36)**2*(fx<.72);pr=np.where(ro>0,.35+.75*ro,va)+.30*fy
lip=bump(fy-.985,.028);al=.74+.13*(tone-.5)+.10*ro-.32*bump(fy,.045)-.16*bump(fx-.70,.035)-.10*bump(fx-1.,.03)-.10*bump(fx,.03)+.09*lip+nz(2,.02)+nz(16,.03);save('kawar','Grey wave roof tile','Outside',np.clip(al,0,1),gf(pr,1.0,mode='wrap')*3.4,.42+.10*tone+nz(4,.03),1.55,['#5a6064','#454a4e','#6f7578','#5f6a72','#7a5a48','#4d5a52'],3)
# ---------- drifting clouds in pale silver on cream
im,D=new(hx('#ece3cd'));
def bar_(cx,cy_,l,h,c):
    for ox in(-1,0,1):
        for oy in(-1,0,1):D.rounded_rectangle([(cx-l/2+ox)*Z,(cy_-h/2+oy)*Z,(cx+l/2+ox)*Z,(cy_+h/2+oy)*Z],radius=h/2*Z,fill=hx(c))
for cx,cy_,s_ in((.25,.20,1.),(.75,.70,1.),(.72,.24,.62),(.22,.74,.62)):
    for dx,dy,l,c in((0,0,.34,'#dccfb0'),(.09,-.026,.22,'#dccfb0'),(-.07,.026,.26,'#dccfb0'),(.12,.052,.16,'#dccfb0'),(.02,.0,.20,'#c9ced0'),(-.05,.026,.13,'#c9ced0'),(.10,-.026,.10,'#c9ced0')):bar_(cx+dx*s_,cy_+dy*s_,l*s_,(.026 if c=='#dccfb0' else .010)*s_,c)
save('wkumo','Drifting clouds paper','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.5,None,3)
def pics(k,im,w,h):   # painted paper: only a little grain
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)/255;a=np.clip(a*(1+.018*R.normal(0,1,(h,w)))[...,None],0,1);Image.fromarray((a*255).astype('u1')).save(f'site/mats/pic_{k}_d.jpg',quality=87);M['pic_'+k]=dict(t='pic_'+k,rep=0,fab=0,c=[1,1,1],r=.85,m=0,pic=1)
# ---------- painted panels. ink strokes with soft edges
def stroke(D,p,w0,w1,c):
    p=np.array(p,float);k=len(p);d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;nn=np.c_[-d[:,1],d[:,0]];w=np.linspace(w0,w1,k)[:,None]/2;D.polygon([tuple(q) for q in np.r_[p+nn*w,(p-nn*w)[::-1]]],fill=c)
def crv(p,k=26):
    p=np.array(p,float);t=np.linspace(0,len(p)-1,k);from scipy.interpolate import CubicSpline;return CubicSpline(np.arange(len(p)),p)(t) if len(p)>2 else np.array([p[0]+(p[1]-p[0])*a for a in np.linspace(0,1,k)])
def paper(W,H,c,v=.03):
    a=np.array(hx(c),float)[None,None]*np.ones((H,W,1));q=gf(R.randn(H//8+1,W//8+1),6);q=np.asarray(Image.fromarray((q/q.std()).astype('f4')).resize((W,H),Image.BICUBIC));return Image.fromarray(np.clip(a*(1+v*q[...,None]),0,255).astype('u1'))
def blossom(D,cx,cy_,r,c='#f3dcd8',e='#c98f93'):
    for a in np.arange(5)*2*pi/5+R.uniform(0,1.2):q=(cx+r*.62*np.cos(a),cy_+r*.62*np.sin(a));D.ellipse([q[0]-r*.55,q[1]-r*.55,q[0]+r*.55,q[1]+r*.55],fill=hx(c),outline=hx(e),width=max(1,int(r*.06)))
    [D.line([cx,cy_,cx+r*.5*np.cos(a),cy_+r*.5*np.sin(a)],fill=hx('#b98a2c'),width=max(1,int(r*.07))) for a in np.linspace(0,2*pi,8)[:-1]]
# sliding door: a plum branch rising from one side over a pale gold cloud
W,H=1200,2700;im=paper(W,H,'#e9dfc6',.02);D=ImageDraw.Draw(im)
for cx,cy_,l,h in((.30,.80,.95,.040),(.62,.835,.80,.034),(.18,.865,.60,.030),(.80,.16,.70,.030),(.60,.19,.50,.024)):D.rounded_rectangle([(cx-l/2)*W,(cy_-h/2)*H,(cx+l/2)*W,(cy_+h/2)*H],radius=h/2*H,fill=hx('#d9bd7c'))
br=[[(-.05,.93),(.16,.78),(.14,.62),(.36,.50),(.42,.36),(.66,.26),(.80,.13)],[(.15,.66),(.36,.62),(.55,.64),(.78,.57)],[(.40,.44),(.24,.34),(.27,.23),(.16,.14)],[(.52,.31),(.74,.36),(.90,.33)],[(.60,.63),(.74,.70),(.86,.69)]];bl=[]
for i,b in enumerate(br):
    q=crv(b,60);q[:,0]+=.008*np.sin(np.arange(60)*.9);q=q*[W,H];stroke(D,q,(95,40,36,28,20)[i],8,hx('#4a3a33'));stroke(D,q+[(-.22*(95,40,36,28,20)[i]),0],(95,40,36,28,20)[i]*.22,2,hx('#7a6656'))
    for j in R.choice(np.arange(12 if i==0 else 10,60),(17,9,10,7,5)[i],replace=False):bl.append(q[j]+R.normal(0,34,2))
for q in bl:(blossom(D,*q,R.uniform(34,52)) if R.rand()<.72 else D.ellipse([q[0]-15,q[1]-15,q[0]+15,q[1]+15],fill=hx('#c9727a')))
pics('kyplm',im,512,1152)
# folding screen: an old pine over gold clouds and a blue inlet
W,H=2760,1590;im=paper(W,H,'#cfa650',.035);D=ImageDraw.Draw(im)
for i in range(1,14):D.line([i*W/14,0,i*W/14,H],fill=hx('#c69a45'),width=3)
for j in range(1,8):D.line([0,j*H/8,W,j*H/8],fill=hx('#c69a45'),width=3)
sh=crv([(0,.86),(.16,.80),(.34,.86),(.52,.78),(.74,.85),(1,.77)],120)*[W,H];D.polygon([tuple(q) for q in sh]+[(W,H),(0,H)],fill=hx('#2f5470'))
for k in range(7):q=sh+[0,34*k+30];D.line([tuple(v) for v in q],fill=hx('#5f86a0'),width=4)
for cx,cy_,l,h in((.12,.97,.40,.09),(.62,.99,.55,.08),(.90,.93,.30,.07),(.30,.10,.50,.07),(.42,.16,.36,.055),(.86,.30,.34,.06),(.80,.36,.40,.05)):D.rounded_rectangle([(cx-l/2)*W,(cy_-h/2)*H,(cx+l/2)*W,(cy_+h/2)*H],radius=h/2*H,fill=hx('#e2c275'))
def pad(cx,cy_,l):
    for k in range(5):
        a=(k-2)/2.;w=l*.30;x_=cx+a*l*.40;y_=cy_+abs(a)*l*.07;D.pieslice([x_-w,y_-w*.72,x_+w,y_+w*.72],180,360,fill=hx(('#2f4a2c','#3a5a34')[k%2]))
    for a in np.linspace(-1,1,int(l/9)):x_=cx+a*l*.62;y_=cy_-l*.17*np.sqrt(max(0,1-a*a));D.line([x_,y_+l*.10,x_+a*10,y_-12],fill=hx('#5d7f45'),width=3)
tr=crv([(.16,.90),(.22,.70),(.33,.60),(.36,.44),(.50,.36),(.66,.40),(.80,.52)],90)*[W,H];B2=[[(.24,.67),(.14,.56),(.05,.54)],[(.36,.46),(.28,.36),(.16,.33)],[(.50,.36),(.52,.24),(.62,.19)],[(.66,.40),(.76,.34),(.88,.47)],[(.33,.60),(.44,.60),(.52,.64)]]
for b in B2:stroke(D,crv(b,40)*[W,H],44,14,hx('#4d392c'))
stroke(D,tr,120,20,hx('#4d392c'));stroke(D,tr+[-26,0],24,5,hx('#8a6a4c'))
for j in range(4,80,4):D.arc([tr[j][0]-22,tr[j][1]-16,tr[j][0]+22,tr[j][1]+16],20,200,fill=hx('#2f221a'),width=4)
for cx,cy_,l in((.05,.54,230),(.12,.57,190),(.16,.33,250),(.26,.36,200),(.37,.42,200),(.62,.19,260),(.53,.25,190),(.50,.35,210),(.66,.39,220),(.76,.34,220),(.88,.47,230),(.81,.53,240),(.52,.64,200),(.44,.61,170),(.72,.46,170)):pad(cx*W,cy_*H,l)
pics('kypin',im,1024,592)
# scroll: bamboo in ink
W,H=1000,2000;im=paper(W,H,'#eee6d2',.02);la=Image.new('RGB',(W,H),hx('#eee6d2'));D=ImageDraw.Draw(la);ink=lambda t:tuple(int(238*t+38*(1-t)-k*4*t) for k in range(3))
for x0,x1,w,t in((.70,.60,70,.62),(.30,.44,86,.25),(.46,.30,40,.48)):
    ys=np.linspace(1.02,.04,8);[stroke(D,crv([((x0+(x1-x0)*(1.02-a))*W,a*H-9),((x0+(x1-x0)*(1.02-b))*W,b*H+9)],8),w,w*.94,ink(t+.03*(i%2))) for i,(a,b) in enumerate(zip(ys,ys[1:]))]
    for a in ys[1:-1]:c=(x0+(x1-x0)*(1.02-a))*W;D.arc([c-w*.62,a*H-16,c+w*.62,a*H+12],15,165,fill=ink(max(0,t-.18)),width=8)
for cx,cy_,t,n in((.40,.20,.15,9),(.62,.34,.30,8),(.24,.42,.42,7),(.70,.55,.18,8),(.36,.62,.50,6),(.78,.18,.52,6),(.20,.24,.35,6)):
    for i in range(n):
        a=R.uniform(.25,2.9);l=R.uniform(170,330);e=(cx*W+l*np.cos(a),cy_*H+l*np.sin(a)*.95);m_=((cx*W+e[0])/2+R.uniform(-20,20),(cy_*H+e[1])/2-18);q=crv([(cx*W,cy_*H),m_,e],20);d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[-d[:,1],d[:,0]];w=(np.sin(np.linspace(0,pi,20)**.9)*R.uniform(20,32)/2)[:,None];w=np.clip(w,0,None);D.polygon([tuple(v) for v in np.r_[q+nn*w,(q-nn*w)[::-1]]],fill=ink(np.clip(t+R.uniform(-.10,.12),0,.8)))
la=la.filter(ImageFilter.GaussianBlur(1.6));im=Image.fromarray(np.minimum(np.asarray(im),np.asarray(la)));D=ImageDraw.Draw(im);D.rectangle([.80*W,.90*H,.86*W,.93*H],fill=hx('#a83a2c'));D.rectangle([.815*W,.908*H,.845*W,.922*H],outline=hx('#eee6d2'),width=5);pics('kybam',im,448,896)
# scroll: hills in mist, layer behind layer
yy=np.linspace(0,1,H)[:,None];A=np.array(paper(W,H,'#ebe2cc',.02)).astype(float);xx=np.linspace(0,1,W)[None]
def ridge_(b,a,s):q=gf(R.randn(W+400),s)[200:200+W];return b+a*q/np.abs(q).max()
for b,a,s,t,v in((.34,.10,60,.72,.10),(.46,.09,46,.58,.12),(.58,.08,38,.42,.13),(.74,.07,30,.24,.16)):
    r_=ridge_(b,a,s)[None];in_=np.clip((yy-r_)*H/3,0,1);fade=np.exp(-np.clip(yy-r_,0,1)/v);k=(in_*fade*(1-t)*1.0)[...,None];A=A*(1-k)+np.array([58,70,78])*k
im=Image.fromarray(np.clip(A,0,255).astype('u1'));D=ImageDraw.Draw(im);D.ellipse([.66*W,.10*H,.80*W,.17*H],fill=hx('#d8894f'))
for k in range(26):
    x_=R.uniform(.02,.98)*W;y_=R.uniform(.80,.93)*H;h=R.uniform(70,170);c=ink(R.uniform(.05,.35));D.line([x_,y_,x_,y_-h],fill=c,width=6);[D.line([x_-(h*.26)*(j+1)/6,y_-h+h*.15*(j+1),x_,y_-h+h*.13*j],fill=c,width=7) or D.line([x_+(h*.26)*(j+1)/6,y_-h+h*.15*(j+1),x_,y_-h+h*.13*j],fill=c,width=7) for j in range(5)]
D.rectangle([.10*W,.93*H,.155*W,.957*H],fill=hx('#a83a2c'));pics('kymtn',im,448,896)
# ---------- rugs
def rug(bg):im=Image.new('RGB',(2400,1600),hx(bg));return im,ImageDraw.Draw(im)
im,D=rug('#c9b67c')   # rush mat, plaited in squares, indigo cloth edge
for i in range(30):
    for j in range(20):
        x0,y0=i*80,j*80;c0=np.array(hx('#c9b67c'))*(1+.05*((i+j)%2*2-1)+R.normal(0,.02));
        for k in range(8):c=tuple(int(v) for v in np.clip(c0*(1+.07*((k%2)*2-1)),0,255));D.rectangle([x0+(k*10 if (i+j)%2 else 0),y0+(0 if (i+j)%2 else k*10),x0+(k*10+9 if (i+j)%2 else 79),y0+(79 if (i+j)%2 else k*10+9)],fill=c)
b=88
for q in([0,0,2399,b],[0,1599-b,2399,1599],[0,0,b,1599],[2399-b,0,2399,1599]):D.rectangle(q,fill=hx('#2b3a5a'))
for i in range(1,60):
    for y_ in(b/2,1599-b/2):D.line([i*40-9,y_,i*40+9,y_],fill=hx('#d8d4c4'),width=5);D.line([i*40,y_-9,i*40,y_+9],fill=hx('#d8d4c4'),width=5)
for i in range(1,40):
    for x_ in(b/2,2399-b/2):D.line([x_-9,i*40,x_+9,i*40],fill=hx('#d8d4c4'),width=5);D.line([x_,i*40-9,x_,i*40+9],fill=hx('#d8d4c4'),width=5)
picz('rugrs',im,1152,768)
im,D=rug('#2f4468')   # indigo with overlapping waves
r=100
for j in range(-1,34):
    for i in range(-1,14):
        cx=i*2*r+(r if j%2 else 0);cy_=j*r/2+60
        for k,c in((1.,'#d3d6cf'),(.90,'#2f4468'),(.66,'#d3d6cf'),(.58,'#2f4468'),(.32,'#d3d6cf'),(.24,'#2f4468')):D.ellipse([cx-r*k,cy_-r*k,cx+r*k,cy_+r*k],fill=hx(c))
for a,c in((0,'#22324e'),(60,'#d3d6cf'),(72,'#22324e')):[D.rectangle(q,fill=hx(c)) for q in([a,a,2399-a,96],[a,1599-96,2399-a,1599-a],[a,a,96,1599-a],[2399-96,a,2399-a,1599-a])]
picz('rugwv',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
