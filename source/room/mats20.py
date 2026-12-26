"""For the Moroccan courtyard house, own designs: star mosaic, small diamond mosaic, carved plaster, polished lime plaster, narrow clay floor tile; two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['zelst','zeldi','carvp','tadel','bejmt']");exec(src);g=np.random.RandomState(1880)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(80)
WH,GR,BL,OC,BK,RB='#e9e2cf','#2f6b55','#274a78','#c9923a','#23211f','#8f3f2a'
# ---------- mosaic: eight-pointed stars, each within a ring of darts, small crosses between; the lines are grout
im,D=new(hx('#d8d0bc'));n=3;q=Z/n;gw=int(Z*.0032)
def pg(p,c):D.polygon([(a,b) for a,b in p],fill=hx(c),outline=hx('#cfc6b0'));D.line([(a,b) for a,b in p+[p[0]]],fill=hx('#cfc6b0'),width=gw)
PO=lambda X,Y,r,a:(X+r*np.cos(a),Y+r*np.sin(a))
for i in range(-1,n+1):
    for j in range(-1,n+1):
        X,Y=(i+.5)*q,(j+.5)*q;D.rectangle([X-q/2,Y-q/2,X+q/2,Y+q/2],fill=hx(WH))
for i in range(-1,n+2):
    for j in range(-1,n+2):
        X,Y=i*q,j*q   # the corner figure: a small star in a square turned on its point
        pg([PO(X,Y,q*.285,k*pi/2) for k in range(4)],GR);pg([PO(X,Y,(q*.17 if k%2==0 else q*.105),k*pi/8) for k in range(16)],WH);pg([PO(X,Y,(q*.085 if k%2==0 else q*.055),k*pi/8) for k in range(16)],RB)
for i in range(n):
    for j in range(n):
        X,Y=(i+.5)*q,(j+.5)*q;c1=(BL,GR)[(i+j)%2] if n%2==0 else BL
        for k in range(8):
            a=k*pi/4;pg([PO(X,Y,q*.205,a-pi/8),PO(X,Y,q*.33,a-pi/11),PO(X,Y,q*.455 if k%2==0 else q*.44,a),PO(X,Y,q*.33,a+pi/11),PO(X,Y,q*.205,a+pi/8)],(BL,OC)[k%2]);pg([PO(X,Y,q*.205,a+pi/8),PO(X,Y,q*.33,a+pi/11),PO(X,Y,q*.355,a+pi/8),PO(X,Y,q*.33,a+pi/4-pi/11)],BK)
        pg([PO(X,Y,(q*.265 if k%2==0 else q*.185),k*pi/8) for k in range(16)],WH);pg([PO(X,Y,(q*.175 if k%2==0 else q*.110),k*pi/8) for k in range(16)],c1);pg([PO(X,Y,q*.055,k*pi/4+pi/8) for k in range(8)],OC)
A=arr(im);lum=A.mean(2);jn=np.abs(A-np.array(hx('#cfc6b0'))/255.).sum(2)<.06;m=36;tn=g.rand(m,m)[(y*m).astype(int)%m,(x*m).astype(int)%m];A=np.where(jn[...,None],A*.86,A*(1+.16*(tn-.5)[...,None]+nz(5,.03)[...,None]));save('zelst','Star mosaic','Tile',np.clip(A,0,1),gf(np.where(jn,0,1.)+nz(9,.10),.8,mode='wrap'),np.where(jn,.8,.16)+nz(6,.02),.84,None,2.4,ks=.6)
# ---------- small diamonds, dark and light, no two quite the same color
n=16;u=(x+y)*n/2*1.;v=(x-y)*n/2*1.;a_,b_=np.floor(u).astype(int),np.floor(v).astype(int);fu,fv=u-a_,v-b_;e=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv));jn=e<.035;K=(a_+b_)%2;W_=g.rand(64,64);t=W_[((a_-b_)%n+n)%n,((a_+b_)%n+n)%n] if 0 else W_[(np.floor(x*n+ (y*0)).astype(int))%n,(np.floor(y*n)).astype(int)%n]
t=W_[(a_+b_)%n,(a_-b_)%n];al=np.where(K==0,.86+.10*(t-.5),.46+.34*(t-.5));al=np.where(jn,.72,al)+nz(6,.02);save('zeldi','Small diamond mosaic','Tile',np.clip(al,0,1),gf(np.where(jn,0,1.)+.5*W_[(a_+b_)%n,(a_-b_+5)%n]*(~jn),1.,mode='wrap'),np.where(jn,.8,.15),.72,['#3f8a78','#3f6f9d','#b8863a','#7a8a4a','#a9553a','#5f5a8a','#efe8d8','#4a4a48'],2.4,ks=.6)
# ---------- carved plaster: crossing bands that make lobed panels, a flower and leaves in each
n=3;fx,fy=((x*n)%1-.5),((y*n*1.)%1-.5)
def cell(fx,fy):
    r=np.hypot(fx,fy);t=np.arctan2(fy,fx);h=np.exp(-((r-.055)/.018)**2)+np.clip(1-r/.035,0,1)+1.0*np.clip(1-np.abs(r-.150)/.075,0,1)**.7*np.clip(np.cos(4*t)*1.8-.55,0,1)+.8*np.clip(1-np.abs(r-.235)/.065,0,1)**.7*np.clip(-np.cos(4*t)*1.8-.55,0,1);return h
h=cell(fx,fy);q2=np.hypot(np.abs(fx)-.5,np.abs(fy)-.5);h=h+cell((x*n+.5)%1-.5,(y*n+.5)%1-.5)
def lob(a,b):r=np.hypot(a,b);t=np.arctan2(b,a);return r-(.335+.035*np.abs(np.cos(4*t))-.02)
d1=lob(fx,fy);bd=np.exp(-((d1)/.020)**2)+.55*np.exp(-((np.abs(d1)-.040)/.008)**2);h=np.where(np.abs(d1)<.062,bd*1.15,h*.85);h=gf(np.clip(h,0,1.2),1.0,mode='wrap');al=.79+.18*np.clip(h,0,1)+nz(14,.012)+nz(1.,.012);save('carvp','Carved plaster','Wallpaper',np.clip(al,0,1),h*2.6+nz(1.5,.05),.86-.05*h,.90,['#f1eadb','#e3d2b8','#d9c4c0','#c9d3cc','#fbf8f1','#c98f6a'],3.2,ks=.25)
# ---------- lime plaster rubbed smooth with a stone and soap
b=nz(1.,1.,(60,60))*.45+nz(1.,1.,(24,30))*.35+nz(1.,1.,(8,10))*.2;al=.905+.045*b+nz(1.5,.006);save('tadel','Polished lime plaster','Stone' if any(f.get('g')=='Stone' for f in L) else 'Wallpaper',np.clip(al,0,1),gf(b*.35,3,mode='wrap'),.34+.05*nz(20),1.6,['#d9a083','#c2714b','#e8dcc6','#a9b8a4','#7fa0a6','#8a4a3a','#e6c28a','#55605c','#d8c3cf'],1.2,ks=.5)
# ---------- narrow clay floor tile laid in squares, two ways by turns, a glazed green or white square at the corners
n=4;m=4;cx,cy_=np.floor(x*n).astype(int),np.floor(y*n).astype(int);fx,fy=(x*n)%1,(y*n)%1;k=.115;K=(cx+cy_)%2;s=np.where(K==0,fx,fy);l=np.where(K==0,fy,fx);i_=np.floor(s*m).astype(int);fs=(s*m)%1;tn=g.rand(n,n,m)[cy_,cx,np.clip(i_,0,m-1)];jn=(np.minimum(fs,1-fs)<.040)|(np.minimum(l,1-l)<.010)
base=np.array([.72,.43,.29])[None,None];A=base*(1+.42*(tn-.5)[...,None]*np.array([1,1.05,1.1])+nz(7,.05)[...,None]+nz(1.2,.03)[...,None]);dx,dy=np.minimum(fx,1-fx),np.minimum(fy,1-fy);co=dx+dy;ce=((np.round(x*n)+np.round(y*n)).astype(int)%2)
A=np.where(jn[...,None],np.array([.52,.42,.34]),A);ins=co<k;A=np.where(ins[...,None],np.where((ce==0)[...,None],np.array([.18,.40,.33]),np.array([.88,.85,.76]))*(1+nz(5,.04)[...,None]),A);ed=np.abs(co-k)<.007;A=np.where(ed[...,None],np.array([.50,.41,.34]),A);jn=(jn&~ins)|ed
save('bejmt','Clay floor tile with glazed corners','Tile',np.clip(A,0,1),gf(np.where(jn,0,1.)+.25*tn*(~jn),.9,mode='wrap'),np.where(ins,.18,np.where(jn,.9,.52))+nz(4,.03),1.05,None,1.8,ks=.4)
# ---------- rugs
def rug(c):
    im=Image.new('RGB',(2400,1600),hx(c));return im,ImageDraw.Draw(im)
def st(D,X,Y,r,c,k=.64,n=8,o=None,a0=0):D.polygon([PO(X,Y,r*(1 if i%2==0 else k),a0+i*pi/n) for i in range(2*n)],fill=hx(c),outline=hx(o) if o else None)
# a garden of tiles: a great star in the middle, a border of small ones
im,D=rug('#7d2c25');D.rectangle([44,44,2355,1555],fill=hx('#e0cda0'));D.rectangle([60,60,2339,1539],fill=hx('#1f3a4d'))
for i in range(17):
    for Y in(160,1440):X=160+i*(2400-320)/16;st(D,X,Y,56,('#d99a3f','#e0cda0')[i%2]);st(D,X,Y,34,('#7d2c25','#2f6b55')[i%2]);st(D,X,Y,14,'#e0cda0')
for j in range(1,10):
    for X in(160,2240):Y=160+j*(1600-320)/10;st(D,X,Y,56,('#d99a3f','#e0cda0')[j%2]);st(D,X,Y,34,('#7d2c25','#2f6b55')[j%2]);st(D,X,Y,14,'#e0cda0')
D.rectangle([254,254,2145,1345],fill=hx('#e0cda0'));D.rectangle([268,268,2131,1331],fill=hx('#9c3a2c'));D.rectangle([300,300,2099,1299],outline=hx('#d99a3f'),width=8)
for i in range(13):
    for j in range(8):
        X,Y=375+i*137.5,372+j*122.3
        if ((X-1200)/700)**2+((Y-800)/440)**2<1:continue
        D.polygon([(X-26,Y),(X,Y-26),(X+26,Y),(X,Y+26)],fill=hx(('#d99a3f','#1f3a4d')[(i+j)%2]));D.polygon([(X-11,Y),(X,Y-11),(X+11,Y),(X,Y+11)],fill=hx('#e0cda0'))
for r,c in((470,'#1f3a4d'),(446,'#e0cda0'),(430,'#2f6b55'),(330,'#d99a3f'),(312,'#7d2c25'),(220,'#e0cda0'),(204,'#1f3a4d'),(110,'#d99a3f'),(70,'#7d2c25')):
    D.polygon([(1200+1.30*(px-1200),py) for px,py in [PO(1200,800,r*(1 if i%2==0 else .80),i*pi/16) for i in range(32)]],fill=hx(c)) if r>300 else D.polygon([(1200+1.30*(px-1200),py) for px,py in [PO(1200,800,r*(1 if i%2==0 else .66),i*pi/8) for i in range(16)]],fill=hx(c))
for i in range(16):a=i*pi/8+pi/16;X,Y=1200+1.30*375*np.cos(a),800+375*np.sin(a);st(D,X,Y,30,'#e0cda0');st(D,X,Y,15,'#9c3a2c')
for X in(470,1930):
    for Y in(440,1160):[st(D,X,Y,r,c) for r,c in((118,'#e0cda0'),(106,'#1f3a4d'),(66,'#d99a3f'),(34,'#7d2c25'))]
picz('rugrd',im,1152,768)
# striped wool: broad bands of spice colors with narrow lines and rows of small triangles
im,D=rug('#e6d8ba');x_=0;B_=[('#c8793a',150),('#e6d8ba',46),('#7a2f3f',90),('#e6d8ba',30),('#d9a441',120),('#3c5a5c',60),('#e6d8ba',46),('#b5523a',150),('#e6d8ba',30),('#8a6a86',90),('#e6d8ba',46),('#d9a441',60),('#3c5a5c',120),('#e6d8ba',30)];i=0
while x_<2400:
    c,w_=B_[i%len(B_)];D.rectangle([x_,0,x_+w_,1600],fill=hx(c))
    if w_>=120:
        for k in range(41):Y=k*40;X=x_+w_/2;D.polygon([(X,Y-17),(X+22,Y),(X,Y+17),(X-22,Y)],fill=hx('#e6d8ba'))
        for s_ in(-1,1):D.rectangle([X+s_*w_*.36-4,0,X+s_*w_*.36+4,1600],fill=hx('#e6d8ba'))
    elif w_==46:
        for k in range(81):Y=k*20;D.polygon([(x_+4,Y-9),(x_+w_-4,Y),(x_+4,Y+9)],fill=hx(('#7a2f3f','#3c5a5c')[k%2]))
    x_+=w_;i+=1
picz('rugsw',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
