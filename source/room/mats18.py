"""For the Vienna apartment house of 1898, own designs: white glazed wall tiles, a floor of white tiles with black squares, oak parquet squares, rose trellis paper, gold drops paper; two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['majol','vnfl','vnpar','wvnro','wvngo']");exec(src);g=np.random.RandomState(1898)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(98)
bump=lambda d,w:np.exp(-(d/w)**2)
# ---------- glazed wall tiles, each a little different
n=9;fx,fy=(x*n)%1,(y*n)%1;t=g.rand(n,n)[(y*n).astype(int)%n,(x*n).astype(int)%n];e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));jn=e<.014;a=np.where(jn,.70,.90+.07*(t-.5)-.05*np.exp(-e/.03)+nz(20,.008)+.5*0)
save('majol','Glazed wall tiles','Tile',np.clip(a,0,1),gf(np.where(jn,0,1-.5*np.exp(-e/.035)),.9,mode='wrap')+nz(30,.05),np.where(jn,.8,.16+.05*t),1.35,['#f3efe2','#dfe8dc','#bcd3c8','#c9d6e2','#e9d7b0','#e6c3bb','#3f6b5c','#2f3f5b'],2.2,ks=.7)
# ---------- floor: white tiles, a small black square at each corner, a finer check every fourth row
im,D=new(hx('#ece8dd'));n=8;q=1/n
for i in range(n+1):
    for j in range(n+1):
        cx,cy_=i*q*Z,j*q*Z;r=q*Z*.135;D.rectangle([cx-r,cy_-r,cx+r,cy_+r],fill=hx('#26262a'))
for i in range(n):
    for j in range(n):
        if (i%4==1 and j%4==1):
            for a in range(3):
                for b in range(3):
                    if (a+b)%2==0:cx,cy_=(i+.5+(a-1)*.17)*q*Z,(j+.5+(b-1)*.17)*q*Z;r=q*Z*.085;D.rectangle([cx-r,cy_-r,cx+r,cy_+r],fill=hx('#26262a'))
A=arr(im);fx,fy=(x*n)%1,(y*n)%1;e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));c=(np.minimum(fx,1-fx)<.14)&(np.minimum(fy,1-fy)<.14);jn=(e<.010)&~c;tn=g.rand(n,n)[(y*n).astype(int)%n,(x*n).astype(int)%n];A=np.where(jn[...,None],.55,A*(1+.05*(tn-.5)[...,None]+nz(12,.012)[...,None]));save('vnfl','White tiles with black squares','Tile',np.clip(A,0,1),gf(np.where(jn,0,1.),.8,mode='wrap'),.24+.06*tn+.3*jn,1.44,None,1.6,ks=.6)
# ---------- parquet: squares of oak set in frames of a darker wood, turned by turns
n=4;fx,fy=(x*n)%1,(y*n)%1;ix,iy=(x*n).astype(int),(y*n).astype(int);e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));tr=(ix+iy)%2;u=np.where(tr,fx,fy);v=np.where(tr,fy,fx);k=5;s_=np.floor((u-.09)/.82*k);t=g.rand(16,8)[(ix+n*iy)%16,np.clip(s_,0,7).astype(int)];gx,gy=nz(1.,1.,(1,30)),nz(1.,1.,(30,1));gr=np.where(tr,gy,gx);fr=e<.09;dg=np.abs(fx-fy)<.012;dg2=np.abs(1-fx-fy)<.012
frg=np.where(np.minimum(fx,1-fx)<np.minimum(fy,1-fy),gy,gx);co=(np.minimum(fx,1-fx)<.09)&(np.minimum(fy,1-fy)<.09);ln=(np.abs(e-.09)<.006)|(e<.005)|((np.abs(((u-.09)/.82*k)%1-.5)>.485)&~fr)
al=np.where(fr,.50+.035*frg,.74+.12*(t-.5)+.045*gr);al=np.where(co,.30+.02*gr,al);al=np.where(ln,al*.55,al);C=np.where(fr[...,None],np.array([1.,.72,.50]),np.array([1.,.78,.53]))*al[...,None]*1.12;save('vnpar','Oak squares in walnut frames','Wood',np.clip(C,0,1),gf(np.where(ln,-.5,.10*gr),.6,mode='wrap'),.42+nz(4,.03),1.6,None,.8,ks=.5)
# ---------- roses on a trellis of squares
im,D=new(hx('#efe8d6'));n=4;q=Z/n
def wrap(f):
    for ox in(-Z,0,Z):
        for oy in(-Z,0,Z):f(ox,oy)
for i in range(n):
    for o,w,c in((-.045,.010,'#7f9a78'),(.045,.010,'#7f9a78')):
        for dx in((i+.5+o)*q,):D.rectangle([dx-w*q/2,0,dx+w*q/2,Z],fill=hx(c));D.rectangle([0,dx-w*q/2,Z,dx+w*q/2],fill=hx(c))
def rose_(cx,cy_,r,c):
    k=hx(c);d=tuple(int(v*.72) for v in k);l=tuple(min(255,int(v*1.12)) for v in k)
    for a in np.arange(7)*2*pi/7:D.ellipse([cx+r*.58*np.cos(a)-r*.44,cy_+r*.58*np.sin(a)-r*.44,cx+r*.58*np.cos(a)+r*.44,cy_+r*.58*np.sin(a)+r*.44],fill=k,outline=d,width=max(1,int(r*.045)))
    D.ellipse([cx-r*.62,cy_-r*.62,cx+r*.62,cy_+r*.62],fill=l,outline=d,width=max(1,int(r*.05)))
    for k_ in range(3):rr=r*(.46-.13*k_);D.arc([cx-rr,cy_-rr,cx+rr,cy_+rr],40+110*k_,300+110*k_,fill=d,width=max(1,int(r*.06)))
for i in range(n):
    for j in range(n):
        X,Y=(i+.5)*q,(j+.5)*q
        for a in(pi/4,3*pi/4,5*pi/4,7*pi/4):
            c,s=np.cos(a),np.sin(a);p=[(X+c*q*.13,Y+s*q*.13),(X+c*q*.21-s*q*.055,Y+s*q*.21+c*q*.055),(X+c*q*.33,Y+s*q*.33),(X+c*q*.21+s*q*.055,Y+s*q*.21-c*q*.055)];D.polygon(p,fill=hx('#6f8f68'));D.line([p[0],p[2]],fill=hx('#efe8d6'),width=int(q*.008))
        rose_(X,Y,q*.17,'#c9727a' if (i+j)%2 else '#d99a94')
for i in range(n+1):
    for j in range(n+1):
        for a in(-1,0,1):
            for b in(-1,0,1):
                if (a+b)%2==0:cx,cy_=i*q+a*q*.045,j*q+b*q*.045;r=q*.0185;D.rectangle([cx-r,cy_-r,cx+r,cy_+r],fill=hx('#7f9a78'))
save('wvnro','Roses on a trellis','Wallpaper',arr(im)*grain(),gf(0*x,1),.86+0*x,1.05,None,2)
# ---------- gold drops: fine upright lines that end in leaves, squares between
im,D=new(hx('#e6e4d6'));n=6;q=Z/n
for i in range(n):
    for j in range(3):
        X=(i+.5)*q;Y=(j+(.5 if i%2 else 0))*Z/3
        for oy in(-Z,0,Z):
            y0=Y+oy;D.rectangle([X-q*.012,y0-Z*.19,X+q*.012,y0+Z*.03],fill=hx('#b8944e'))
            for s in(-1,1):D.polygon([(X,y0+Z*.075),(X+s*q*.16,y0+Z*.030),(X+s*q*.13,y0+Z*.002),(X,y0+Z*.030)],fill=hx('#b8944e' if s<0 else '#cbb072'))
            for k in range(3):r=q*.040;yy=y0-Z*.19+k*q*.13;D.rectangle([X-r,yy-r,X+r,yy+r],fill=hx(('#34343a','#b8944e','#34343a')[k]))
save('wvngo','Gold drops and squares','Wallpaper',arr(im)*grain(),gf(0*x,1),.80+0*x,1.10,None,2)
# ---------- rugs
def rug(c):
    im=Image.new('RGB',(2400,1600),hx(c));return im,ImageDraw.Draw(im)
im,D=rug('#e4dcc6')
def bx(a,b,c,d,f):D.rectangle([a,b,c,d],fill=hx(f))
bx(0,0,2399,1599,'#2a2a2f');bx(60,60,2339,1539,'#e4dcc6')
s_=40
for i in range(57):
    for j in range(37):
        X,Y=60+i*s_,60+j*s_;e=min(i,56-i,j,36-j)
        if e in(0,1,2) and (i+j)%2==0:bx(X,Y,X+s_-1,Y+s_-1,'#2a2a2f')
bx(200,200,2199,1399,'#5f7f73');bx(216,216,2183,1383,'#e4dcc6');bx(236,236,2163,1363,'#5f7f73')
for i in range(7):
    for j in range(4):
        X,Y=236+275*(i+.5),236+282*(j+.5)
        for a in(-1,0,1):
            for b in(-1,0,1):
                if (a+b)%2==0:bx(X+a*44-20,Y+b*44-20,X+a*44+20,Y+b*44+20,'#e4dcc6' if a or b else '#b8944e')
picz('rugvc',im,1152,768)
im,D=rug('#33384a')
bx(0,0,2399,1599,'#33384a');bx(70,70,2329,1529,'#d8c79a');bx(84,84,2315,1515,'#33384a')
P_=['#b8944e','#8a3b46','#5f7f73','#d8d1bf','#7b8fa3']
for i in range(11):
    for j in range(7):
        X=200+200*i;Y=200+200*j;c=P_[(i*2+j*3)%5];r=78
        for rr,cc in((r,c),(r*.80,'#33384a'),(r*.62,'#d8c79a'),(r*.44,c),(r*.20,'#33384a')):D.ellipse([X-rr,Y-rr,X+rr,Y+rr],fill=hx(cc))
        if i<10 and j<6:
            for a,b in((-1,0),(1,0),(0,-1),(0,1),(0,0)):bx(X+100+a*17-8,Y+100+b*17-8,X+100+a*17+8,Y+100+b*17+8,'#d8c79a')
picz('rugvk',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
