"""For the Prairie house of 1910, own designs: long thin brick, flat clay roof tile, a tall-grass paper, quarter-sawn oak, small square tile, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['rombr','prtil','wgras','qoak','sqtil']");exec(src);g=np.random.RandomState(1910)
from PIL import Image,ImageDraw
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0])
bump=lambda d,w:np.exp(-(d/w)**2)
# ---------- long thin brick, deep level joints
n=20;k=4;row=np.floor(y*n).astype(int);f=(y*n)%1;c=(x*k+.5*(row%2)+.17*((row*7)%3))%k;col=np.floor(c).astype(int);u=c%1;tone=g.rand(n,k)[row,col];T3=g.rand(n,k)[row,col];jh=np.minimum(f,1-f)<.10;jv=np.minimum(u,1-u)<.006
B0=np.array([.62,.34,.21]);A=(B0*(1+.30*(tone[...,None]-.5)))*(1+(T3[...,None]-.5)*np.array([.05,.16,.30]));A=A*(1+nz(1.2,.05)+nz(7,.04))[...,None];M_=np.array([.60,.50,.40])*(1+nz(1.5,.04))[...,None];A=np.where(jh[...,None],M_*.62,np.where(jv[...,None],A*.72,A))
save('rombr','Long thin brick','Outside',np.clip(A,0,1),gf(np.where(jh,0.,np.where(jv,.75,1.))+.10*tone+0*x,1.2,mode='wrap')*1.8+nz(1.5,.05),.86+nz(3,.03),1.1,None,3)
# ---------- flat clay roof tile
n=9;k=8;row=np.floor(y*n).astype(int);f=(y*n)%1;c=(x*k+.5*(row%2))%k;col=np.floor(c).astype(int);u=c%1;tone=g.rand(n,k)[row,col];e=np.minimum(u,1-u)<.022
al=(.80+.20*tone+nz(1.4,.02)+nz(9,.03))*np.where(e,.55,1)*(1-.42*bump(f-.0,.05)-.30*bump(f-1.,.03));save('prtil','Flat clay roof tile','Outside',np.clip(al,0,1),gf(np.where(e,0,.35+.65*f),1.0,mode='wrap')*2.0+nz(2,.04),.72+nz(4,.04),1.5,['#8f4a34','#6f5a48','#5a6a52','#4a4a4c','#a8683f','#7a3a30'],6)
# ---------- tall-grass paper: straight stems, small squares
im,D=new(hx('#e6d9b8'));Zq=Z
def box(xx,yy,a,b,c):
    for ox in(-1,0,1):
        for oy in(-1,0,1):D.rectangle([(xx-a/2+ox)*Z,(yy-b/2+oy)*Z,(xx+a/2+ox)*Z,(yy+b/2+oy)*Z],fill=hx(c))
for i in range(4):
    cx=(i+.5)/4;o_=.5*(i%2)
    for dx,v,s_,cc in((-.055,.30,.026,'#6f7f4a'),(0,.42,.034,'#b9693f'),(.055,.24,.026,'#c99a45')):
        yb=.96+o_;box(cx+dx,yb-v/2-.02,.0045,v,'#7a6a4a');box(cx+dx,yb-v-.03,s_,s_,cc);box(cx+dx,yb-v-.03,s_*.45,s_*.45,'#e6d9b8');box(cx+dx,yb-v+.02,s_*.55,s_*.55,'#6f7f4a')
    box(cx,.955+o_,.17,.0055,'#7a6a4a');box(cx,.975+o_,.17,.0035,'#b9a878')
    box(cx,.42+o_,.075,.0045,'#b9a878');box(cx,.42+o_,.018,.018,'#b9693f')
save('wgras','Tall grass and squares','Wallpaper',arr(im)*grain(),gf(0*x,1),.90+0*x,1.2,None,3)
# ---------- quarter-sawn oak: straight grain with pale flecks
n=8;row=np.floor(x*n).astype(int);f=(x*n)%1;off=g.rand(n)[row];ys=(y+off)%1;j=np.minimum(ys,1-ys)<.0014;tone=g.rand(n)[row];gr=np.sin((f*9+tone*7+nz(6,.25,(12,1)))*2*pi);fl=np.clip(nz(1,1.,(2.2,9))*3.2-1.6,0,1)*np.clip(nz(22,1.)*2+.6,0,1)
al=.60+.10*tone+.030*gr+nz(.8,.022,(30,1))+.12*fl;B0=np.array([.52,.355,.205]);A=al[...,None]*(B0/.62);gap=np.minimum(f,1-f)<.008;A=np.where((gap|j)[...,None],A*.38,A);save('qoak','Quarter-sawn oak','Wood',np.clip(A*1.05,0,1),gf(np.where(gap|j,0,1.)+0*x,.9,mode='wrap')+gr*.02,.36+.08*(1-tone)+nz(2,.03)-.05*fl,1.3,None,3)
# ---------- small square tile with a few colored ones
n=12;ix=np.floor(x*n).astype(int);iy=np.floor(y*n).astype(int);u,v=(x*n)%1-.5,(y*n)%1-.5;e=np.maximum(abs(u),abs(v));tone=g.rand(n,n)[iy,ix];P=np.array([hx(c) for c in('#d9d0b4','#cfc6a8','#e0d8bf')])/255;A=P[(tone*2.99).astype(int)];dot=((ix%4==1)&(iy%4==1));dt2=((ix%4==3)&(iy%4==3));A=np.where(dot[...,None],np.array(hx('#6f7f4a'))/255,A);A=np.where(dt2[...,None],np.array(hx('#b9693f'))/255,A);A=A*(1+nz(3,.03))[...,None];gt=e>.468;A=np.where(gt[...,None],np.array([.60,.56,.48]),A)
save('sqtil','Small square tile with color','Tile',np.clip(A,0,1),gf(np.where(gt,0,1.)-.3*np.clip(e-.40,0,1)*8,1.0,mode='wrap')*1.2,np.where(gt,.85,.30)+nz(4,.03),.9,None,3)
R=np.random.RandomState(12)
# ---------- rugs
def rug(bg):im=Image.new('RGB',(2400,1600),hx(bg));return im,ImageDraw.Draw(im)
im,D=rug('#7a4a35');r=lambda x0,y0,x1,y1,c:D.rectangle([x0*1600,y0*1600,x1*1600,y1*1600],fill=hx(c));r(.05,.05,1.45,.95,'#d8c49a');r(.062,.062,1.438,.938,'#c9b180')
for s in(0,1):
    m=lambda a:a if not s else 1.5-a
    def rr(a,b,c,d,col):x0,x1=sorted((m(a),m(c)));r(x0,b,x1,d,col)
    for yy,l,c in((.16,.52,'#6f7f4a'),(.22,.40,'#7a4a35'),(.28,.60,'#b9693f'),(.72,.60,'#b9693f'),(.78,.40,'#7a4a35'),(.84,.52,'#6f7f4a'),(.50,.30,'#4a352a')):rr(.10,yy-.006,.10+l,yy+.006,c);rr(.10+l,yy-.022,.10+l+.044,yy+.022,c);rr(.10+l+.012,yy-.010,.10+l+.032,yy+.010,'#e6d6a8')
    for xx,h in((.12,.80),(.145,.62),(.17,.44)):rr(xx,.5-h/2,xx+.008,.5+h/2,'#4a352a')
    for k,yy in enumerate(np.linspace(.16,.84,9)):rr(.085,yy-.014,.113,yy+.014,('#b9693f','#6f7f4a','#c99a45')[k%3])
for a,c in((.13,'#4a352a'),(.118,'#c99a45'),(.085,'#7a4a35'),(.05,'#e6d6a8'),(.026,'#6f7f4a')):r(.75-a,.5-a,.75+a,.5+a,c)
for q in(-1,1):r(.75-.004,.5+q*.20-.07,.75+.004,.5+q*.20+.07,'#4a352a');r(.75-.02,.5+q*.29-.02,.75+.02,.5+q*.29+.02,'#b9693f')
assert 'pic_rugsq' in M or not __import__('os').path.exists('site/mats/pic_rugsq_d.jpg');picz('rugsq',im,1152,768)
im,D=rug('#5a6348');r(.035,.035,1.465,.965,'#c9b180');r(.045,.045,1.455,.955,'#6f7f4a');R=np.random.RandomState(10)
for i in range(29):
    x0=.09+i*(1.32/28);h=.30+.44*(.5+.5*np.sin(i*1.7))*(.6+.4*R.rand());top=i%2;a,b=(.045,.045+h) if top else (.955-h,.955);r(x0-.0035,a,x0+.0035,b,('#d8c49a','#c99a45','#e6d6a8')[i%3]);e=b if top else a
    for k,(o,s_,c) in enumerate(((0,.017,('#b9693f','#d8a23a','#e6d6a8')[i%3]),(.040,.010,'#d8c49a'),(.066,.007,'#b9693f'))):yy=e+(o if top else -o);r(x0-s_,yy-s_,x0+s_,yy+s_,c)
picz('rugtg',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
