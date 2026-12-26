"""For the Glasgow house of 1904, own designs: rough-cast, a stencil of roses on tall stems, a paper of small squares, tile with rose squares, checked matting, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['harl','wrose','wsqr','trose','matsq']");exec(src);g=np.random.RandomState(4)
from PIL import Image,ImageDraw
exec(open('mats12.py').read().split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0].join(["pi=np.pi;",""]));R=np.random.RandomState(9);exec('def picz'+open('mats12.py').read().split('def picz')[1].split('# ---------- rugs')[0])
def ln(D,P,c,w,wrap=True):
    for ox in((-1,0,1) if wrap else (0,)):
        for oy in((-1,0,1) if wrap else (0,)):D.line([((a+ox)*Z,(b+oy)*Z) for a,b in P],fill=c,width=max(1,int(w*Z)),joint='curve')
def rose(D,x,y,r,c,k,wrap=True,sc=None):   # a rose drawn with a few folded curves: a round, petals laid over it, a dark line where they meet
    disc(D,x,y,r,c,wrap);q=lambda a,b,rr,n=26:[(x+r*b[0]+rr*r*np.cos(t),y+r*b[1]+rr*r*np.sin(t)) for t in np.linspace(a[0],a[1],n)];w=r*.075
    for a,b,rr in(((.2,3.5),(-.18,-.30),.62),((2.4,5.6),(.22,-.05),.55),((4.4,7.6),(-.10,.22),.58),((.8,4.2),(.10,.36),.42),((3.4,6.9),(.02,-.12),.24)):ln(D,q(a,b,rr),k,w,wrap)
    ln(D,[(x+r*np.cos(t),y+r*np.sin(t)) for t in np.linspace(0,2*pi,50)],k,w*1.1,wrap)
# ---------- rough-cast: small stones thrown at wet lime
h=np.zeros((S,S));rng=np.random.RandomState(2)
for sg,k in((3.2,1.),(5.0,1.1)):q=gf(rng.randn(S,S),sg,mode='wrap');q/=q.std();h+=np.clip(q-.35,0,2.2)*k
h=gf(h,.8,mode='wrap');h/=h.max();save('harl','Rough-cast lime','Outside',.74+.20*np.clip(h*2.1,0,1)+nz(40,.018)+nz(1.4,.015),h,.90+0*x,3.0,['#d6d3ca','#efece2','#bdbab2','#c9c0ae','#a9aba8','#d8c7ae','#c7b1a6'],1.6)
# ---------- roses on tall stems, three across, each with a ladder of little squares between
im,D=new(hx('#f3f0e8'));n=3
for i in range(n):
    c=(i+.5)/n
    for e in(-1,1):ln(D,[(c+e*(.006+.030*max(0,1-abs(t-.24)/.24)**1.6),t) for t in np.linspace(.13,1.0,40)],hx('#8f9a86'),.0032)
    ln(D,[(c,.30),(c,1.13)],hx('#8f9a86'),.0032);rose(D,c,.13,.050,hx('#d79aa6'),hx('#7a3d5c'))
    for q,yy in((-1,.34),(1,.40),(-1,.46)):
        t=np.linspace(0,1,14);P=[(c+q*(.004+.052*np.sin(a*pi/2)),yy-.075*a) for a in t];ln(D,P,hx('#8f9a86'),.0030);leafp(D,P[-1][0],P[-1][1],-pi/2+q*.35,.050,.020,hx('#a5b39a'),mid=hx('#7f8d78'))
    for j in range(5):disc(D,c,.60+.035*j,.0042,hx('#7a3d5c'))
    c2=(i/n)
    for j in range(4):
        for k in range(3):
            u,v=c2+(k-1)*.024,.70+j*.030
            for ox in(0,1):D.rectangle([(u+ox-.0078)*Z,(v-.0098)*Z,(u+ox+.0078)*Z,(v+.0098)*Z],fill=hx('#7a6a8c') if (j+k)%2 else hx('#d79aa6'))
    ln(D,[(c2,.835),(c2,1.0)],hx('#b9b6ae'),.0025);ln(D,[(c2,0),(c2,.675)],hx('#b9b6ae'),.0025)
save('wrose','Roses on tall stems','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.5,None,3)
# ---------- a grid of small squares, some missing, in one color you choose
im,D=new((252,252,252));n=10
for i in range(n):
    for j in range(n):
        a,b=(i+.5)/n,(j+.5)/n
        if (i%5 in(1,2,3)) and (j%5 in(1,2,3)):s=.019;D.rectangle([(a-s)*Z,(b-s)*Z,(a+s)*Z,(b+s)*Z],fill=(196,196,196) if (i%5,j%5)!=(2,2) else (150,150,150))
for i in range(2):ln(D,[(i/2,0),(i/2,1)],(214,214,214),.004)
save('wsqr','Nine small squares','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,.9,['#e9e2dc','#cfd6cf','#d9c9d2','#c9cfda','#e8dfc4','#8f86a0','#6f7f78'],3)
# ---------- white tile, a rose in a square on every fourth
im,D=new((238,239,236));n=8;hh=np.ones((S,S))
for i in range(n):
    for j in range(n):
        v=int(6*g.rand());D.rectangle([(i/n+.003)*Z,(j/n+.003)*Z,((i+1)/n-.003)*Z,((j+1)/n-.003)*Z],fill=(246-v,247-v,244-v))
        if i%4==1 and j%4==1:rose(D,(i+.5)/n,(j+.5)/n,.034,hx('#c98a9c'),hx('#5f3a58'));w_=.052;[D.rectangle([((i+.5)/n-w_+q)*Z,((j+.5)/n-w_+q)*Z,((i+.5)/n+w_-q)*Z,((j+.5)/n+w_-q)*Z],outline=hx('#5f3a58'),width=int(.0035*Z)) for q in(0,)]
        if i%4==3 and j%4==3:[D.rectangle([((i+.5)/n+a*.026-.009)*Z,((j+.5)/n+b*.026-.009)*Z,((i+.5)/n+a*.026+.009)*Z,((j+.5)/n+b*.026+.009)*Z],fill=hx('#7d7596')) for a in(-1,0,1) for b in(-1,0,1)]
u,v=(x*n)%1,(y*n)%1;jn=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));A=arr(im);A=np.where((jn<.022)[...,None],.70,A);save('trose','Rose square tile','Tile',A,gf(np.clip(jn/.03,0,1),.8,mode='wrap'),np.where(jn<.022,.8,.10),1.2,None,4)
# ---------- floor matting woven in a small check
n=128;u,v=(x*n),(y*n);ck=((np.floor(x*8)+np.floor(y*8))%2);wv=.5+.5*np.sin(u*2*pi)*np.sin(v*2*pi);al=np.where(ck>0,.80,.62)+.13*(wv-.5)+nz(1.2,.03)
for e in(0,):al=np.where((np.abs((x*8)%1-.5)<.10)&(np.abs((y*8)%1-.5)<.10)&(ck<1),.86,al)
save('matsq','Checked matting','Carpet',al,gf(wv,.7,mode='wrap'),.95+0*x,1.2,['#c9bfae','#9a94a6','#8f9a90','#b08f94','#a9a396','#6f6a78'],3,fab=1)
# ---------- rugs
def rug(bg,A_=1.5):
    global Z
    im=Image.new('RGB',(int(1600*A_),1600),hx(bg));return im,ImageDraw.Draw(im)
Zs=Z;Z=1600
im,D=rug('#b9b4b0');W=A_=1.5;H=Z
rc=lambda a,b,c,d,f:D.rectangle([a*H,b*H,c*H,d*H],fill=hx(f))
rc(.05,.05,A_-.05,.95,'#8f8896');rc(.065,.065,A_-.065,.935,'#c9c4bd');rc(.17,.17,A_-.17,.83,'#6f687a');rc(.18,.18,A_-.18,.82,'#d6d1c8')
for i in range(12):
    for y_ in(.1175,.8825):x_=.1175+i*(A_-.235)/11;(rose(D,x_,y_,.030,hx('#c98a9c'),hx('#5f3a58'),False) if i%2==0 else [rc(x_+a*.026-.009,y_+b*.026-.009,x_+a*.026+.009,y_+b*.026+.009,'#6f687a') for a in(-1,0,1) for b in(-1,0,1)])
for j in range(1,7):
    for x_ in(.1175,A_-.1175):y_=.1175+j*.765/7;[rc(x_+a*.026-.009,y_+b*.026-.009,x_+a*.026+.009,y_+b*.026+.009,'#6f687a') for a in(-1,0,1) for b in(-1,0,1)] if j%2 else rose(D,x_,y_,.030,hx('#c98a9c'),hx('#5f3a58'),False)
for sx in(0,1):
    for sy in(0,1):
        cx=.36 if sx==0 else A_-.36;cy=.36 if sy==0 else .64
        for q in range(3):x_=cx+(q-1)*.075;e=1 if sy else -1;ln(D,[(x_,.5),(x_,cy+e*.02)],hx('#8f9a86'),.004,False);rose(D,x_,cy+e*(.045 if q==1 else .015),.040,hx('#c98a9c') if q==1 else hx('#a99fb6'),hx('#5f3a58'),False)
for i in range(7):
    for j in range(3):x_=A_/2+(i-3)*.034;y_=.5+(j-1)*.034;rc(x_-.011,y_-.011,x_+.011,y_+.011,'#6f687a' if (i+j)%2 else '#c98a9c')
picz('rugro',im,1152,768)
im,D=rug('#4c4757');rc(.04,.04,A_-.04,.96,'#cfc8bb');rc(.055,.055,A_-.055,.945,'#4c4757')
for i in range(17):
    for j in range(11):
        x_=.09+(i+.5)*(A_-.18)/17;y_=.09+(j+.5)*.82/11;s=.019
        if 3<=i<=13 and 3<=j<=7:continue
        if (i+j)%2==0:rc(x_-s,y_-s,x_+s,y_+s,'#cfc8bb')
rc(.36,.34,A_-.36,.66,'#cfc8bb')
for i in range(5):x_=A_/2+(i-2)*.145;rose(D,x_,.5,.052,hx('#b87c90') if i%2==0 else hx('#8f86a3'),hx('#3d3448'),False);[rc(x_-.0725-.008+(q)*0,.42+q*.045-.008,x_-.0725+.008,.42+q*.045+.008,'#4c4757') for q in range(5)] if i else None
picz('rugsk',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
