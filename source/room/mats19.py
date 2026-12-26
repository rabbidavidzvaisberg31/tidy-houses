"""For the Brooklyn brownstone of 1888, own designs: smooth brownstone, embossed wainscot paper, sunflowers and fans paper, encaustic floor tile, oak with walnut bands; two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['brstn','lincr','wsunf','estar','bandp']");exec(src);g=np.random.RandomState(1888)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(88)
def wrap(f):
    for ox in(-Z,0,Z):
        for oy in(-Z,0,Z):f(ox,oy)
# ---------- brownstone: rubbed sandstone, faint beds lying level, fine grain
b=nz(1.,1.,(4,60))*.5+nz(1.,1.,(14,120))*.5;a=.80+.020*b+nz(26,.008)+nz(.9,.026);C=np.array([.545,.375,.290])[None,None]/.80*np.clip(a,0,1)[...,None]*(1+.008*nz(40)[...,None]*np.array([1,.2,-.6]))
save('brstn','Smooth brownstone','Outside',np.clip(C,0,1),gf(nz(.9,.25)+.2*b,.6,mode='wrap'),.90+nz(3,.02),1.7,['#ffffff','#e8d3c4','#c9b4a6','#d9c9a8','#b9bcc0'],.7,ks=.2)
# ---------- raised pattern pressed into the lower part of a wall: a medallion of leaves in a lattice
def med(n,k):   # a flower-and-leaf height field, tiled n times
    fx,fy=((x*n)%1-.5),((y*n)%1-.5);r=np.hypot(fx,fy);t=np.arctan2(fy,fx);h=np.exp(-((r-.31-.055*np.cos(8*t))/.022)**2)+.9*np.clip(1-np.abs(r-.17)/.09,0,1)*np.clip(np.cos(4*t)**2*1.6-.35,0,1)+np.exp(-(r/.055)**2)+.5*np.exp(-((r-.095)/.013)**2)
    q=np.hypot(np.abs(fx)-.5,np.abs(fy)-.5);tq=np.arctan2(np.abs(fy)-.5,np.abs(fx)-.5);h=h+np.clip(1-q/.17,0,1)**.6*np.clip(np.cos(2*tq)**2*1.3,0,1)+np.exp(-((q-.19)/.014)**2);return np.clip(h,0,1.25)
h=med(3,0);h=gf(h,1.1,mode='wrap');a=.83+.13*np.clip(h,0,1)+nz(18,.008);save('lincr','Embossed wainscot','Wallpaper',np.clip(a,0,1),h*2.2,.42-.08*np.clip(h,0,1),.96,['#efe6d2','#8a5a3c','#5f4030','#6f7d5c','#7a3440','#3c5a58','#b08a4a','#f4f3ee'],2.4,ks=.5)
# ---------- sunflowers and fans on a deep green-blue ground
im,D=new(hx('#44584e'))
def poly(p,f,o=None,w=0):
    wrap(lambda ox,oy:(D.polygon([(a+ox,b+oy) for a,b in p],fill=hx(f)),o and D.line([(a+ox,b+oy) for a,b in p+[p[0]]],fill=hx(o),width=w)))
def ell(cx,cy_,r,f,o=None,w=0):wrap(lambda ox,oy:D.ellipse([cx+ox-r,cy_+oy-r,cx+ox+r,cy_+oy+r],fill=hx(f),outline=hx(o) if o else None,width=w))
def ln(p,f,w):wrap(lambda ox,oy:D.line([(a+ox,b+oy) for a,b in p],fill=hx(f),width=int(w),joint='curve'))
def leafp(cx,cy_,a,l,w,f,v):
    c,s=np.cos(a),np.sin(a);t=np.linspace(0,1,14);e=w*np.sin(pi*t**.75)*.5;P=[(cx+c*l*q-s*k,cy_+s*l*q+c*k) for q,k in zip(t,e)]+[(cx+c*l*q+s*k,cy_+s*l*q-c*k) for q,k in zip(t[::-1],e[::-1])];poly(P,f,v,max(1,int(Z*.0014)));ln([(cx,cy_),(cx+c*l*.92,cy_+s*l*.92)],v,Z*.002)
def sunp(cx,cy_,r):
    for k,(rr,f) in enumerate(((1.,'#b98a3a'),(.80,'#d8ae55'))):
        for i in range(18):a=(i+.5*k)*2*pi/18;leafp(cx+np.cos(a)*r*.30,cy_+np.sin(a)*r*.30,a,r*rr*.72,r*.24,f,'#7d5a22')
    ell(cx,cy_,r*.40,'#5b3a22','#3a2416',int(r*.03))
    for i in range(46):q=r*.36*np.sqrt((i+.5)/46);a=i*2.39996;ell(cx+q*np.cos(a),cy_+q*np.sin(a),r*.022,'#c08a45')
def fan(cx,cy_,r,a0):
    n=9
    for i in range(n):
        a=a0+(i-(n-1)/2)*.235;b=.235/2;poly([(cx+r*.22*np.cos(a),cy_+r*.22*np.sin(a)),(cx+r*.95*np.cos(a-b),cy_+r*.95*np.sin(a-b)),(cx+r*1.02*np.cos(a),cy_+r*1.02*np.sin(a)),(cx+r*.95*np.cos(a+b),cy_+r*.95*np.sin(a+b))],('#c9b98e','#8c4a38')[i%2],'#2f3d36',int(Z*.0018));ln([(cx,cy_),(cx+r*.24*np.cos(a),cy_+r*.24*np.sin(a))],'#b98a3a',Z*.0035)
        ell(cx+r*.72*np.cos(a),cy_+r*.72*np.sin(a),r*.045,('#8c4a38','#d8ae55')[i%2])
    ell(cx,cy_,r*.055,'#d8ae55')
for X,Y,m in((.25,.25,1),(.75,.75,-1)):
    X*=Z;Y*=Z;s=[(X+m*Z*.018*np.sin(t*5),Y+Z*.02+t*Z*.42) for t in np.linspace(0,1,16)];ln(s,'#93a06a',Z*.008)
    for t,sd in((.30,1),(.48,-1),(.68,1),(.86,-1)):i=int(t*15);leafp(*s[i],pi/2-sd*m*1.15,Z*.175,Z*.072,'#7f8f5a','#4f5f3a')
    sunp(X,Y,Z*.150);leafp(X-m*Z*.10,Y+Z*.10,pi*.75 if m>0 else pi*.25,Z*.11,Z*.045,'#93a06a','#4f5f3a')
for X,Y,a in((.75,.28,-pi/2),(.25,.78,-pi/2)):fan(X*Z,Y*Z,Z*.170,a)
for X,Y in((0,.02),(.5,.52)):
    for a in(.5,pi-.5,pi+.6,-.6,pi/2):leafp(X*Z,Y*Z,a,Z*.125,Z*.048,'#6f8a5e','#4f5f3a')
    sunp(X*Z,Y*Z,Z*.070)
for i in range(60):
    X,Y=R.rand(2);
    if min(np.hypot((X-a+.5)%1-.5,(Y-b+.5)%1-.5) for a,b in((.25,.25),(.75,.75),(.75,.20),(.25,.70),(.25,.45),(.75,.95),(0,0),(.5,.5)))<.17:continue
    for k in range(5):ell(X*Z+Z*.008*np.cos(k*2*pi/5),Y*Z+Z*.008*np.sin(k*2*pi/5),Z*.0055,'#6f8478')
    ell(X*Z,Y*Z,Z*.004,'#d8ae55')
save('wsunf','Sunflowers and fans','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.05,None,2)
# ---------- encaustic floor tile: stars and small crosses in buff, brick, black and blue-grey
im,D=new(hx('#b39a72'));n=3;q=Z/n;K=['#3a2f2b','#8a4532','#d8c69c','#5f6f76']
for i in range(n+1):
    for j in range(n+1):
        X,Y=i*q,j*q
        for a in range(8):
            t=a*pi/4;r1=q*.46;p=[(X,Y),(X+q*.19*np.cos(t-pi/8),Y+q*.19*np.sin(t-pi/8)),(X+r1*np.cos(t),Y+r1*np.sin(t)),(X+q*.19*np.cos(t+pi/8),Y+q*.19*np.sin(t+pi/8))];D.polygon([p[0],p[1],p[2]],fill=hx(K[1]));D.polygon([p[0],p[2],p[3]],fill=hx(K[0]))
        r=q*.085;D.polygon([(X-r,Y),(X,Y-r),(X+r,Y),(X,Y+r)],fill=hx(K[2]))
for i in range(n):
    for j in range(n):
        X,Y=(i+.5)*q,(j+.5)*q;r=q*.205;D.polygon([(X-r,Y),(X,Y-r),(X+r,Y),(X,Y+r)],fill=hx(K[3]));r*=.72;D.polygon([(X-r,Y),(X,Y-r),(X+r,Y),(X,Y+r)],fill=hx(K[2]))
        for a in range(4):t=a*pi/2;c,s=np.cos(t),np.sin(t);D.polygon([(X,Y),(X+c*q*.10-s*q*.032,Y+s*q*.10+c*q*.032),(X+c*q*.125,Y+s*q*.125),(X+c*q*.10+s*q*.032,Y+s*q*.10-c*q*.032)],fill=hx(K[1]))
A=arr(im);m=6;fx,fy=(x*m)%1,(y*m)%1;e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));jn=e<.011;tn=g.rand(m,m)[(y*m).astype(int)%m,(x*m).astype(int)%m];A=np.where(jn[...,None],.38,A*(1+.09*(tn-.5)[...,None]+nz(8,.018)[...,None]));save('estar','Encaustic star tile','Tile',np.clip(A,0,1),gf(np.where(jn,0,1.),.8,mode='wrap'),.46+.10*tn+.2*jn,.95,None,1.3,ks=.5)
# ---------- narrow oak strips with a pair of walnut bands every so often
n=16;ix=(x*n).astype(int);fx=(x*n)%1;oy=g.rand(n)[ix];iy=((y+oy)*2).astype(int)%2;fy=((y+oy)*2)%1;t=g.rand(n,2)[ix,iy];gr=nz(1.,1.,(42,1.2));dk=np.isin(ix,(6,9));w2=np.isin(ix,(7,8));ln_=(np.minimum(fx,1-fx)<.022)|((np.minimum(fy,1-fy)<.0035)&~dk)
al=np.where(dk,.36,np.where(w2,.86,.70))+np.where(dk,.02,.10)*(t-.5)+.045*gr;al=np.where(ln_,al*.55,al);C=np.where(dk[...,None],np.array([1.,.64,.44]),np.array([1.,.75,.49]))*al[...,None]*1.08;save('bandp','Oak strips with walnut bands','Wood',np.clip(C,0,1),gf(np.where(ln_,-.5,.10*gr),.6,mode='wrap'),.36+nz(4,.03),1.12,None,.8,ks=.55)
# ---------- rugs
def rug(c):
    im=Image.new('RGB',(2400,1600),hx(c));return im,ImageDraw.Draw(im)
def flo(D,X,Y,r,c1,c2,c3,n=8):
    for i in range(n):a=i*2*pi/n;D.ellipse([X+r*.60*np.cos(a)-r*.36,Y+r*.60*np.sin(a)-r*.36,X+r*.60*np.cos(a)+r*.36,Y+r*.60*np.sin(a)+r*.36],fill=hx(c1),outline=hx(c3),width=max(1,int(r*.05)))
    D.ellipse([X-r*.42,Y-r*.42,X+r*.42,Y+r*.42],fill=hx(c2),outline=hx(c3),width=max(1,int(r*.05)));D.ellipse([X-r*.16,Y-r*.16,X+r*.16,Y+r*.16],fill=hx(c3))
def lf(D,X,Y,a,l,w,c):
    t=np.linspace(0,1,12);e=w*np.sin(pi*t**.8)*.5;k,s=np.cos(a),np.sin(a);D.polygon([(X+k*l*q-s*v,Y+s*l*q+k*v) for q,v in zip(t,e)]+[(X+k*l*q+s*v,Y+s*l*q-k*v) for q,v in zip(t[::-1],e[::-1])],fill=hx(c))
im,D=rug('#5e2430');D.rectangle([40,40,2359,1559],fill=hx('#c9a968'));D.rectangle([54,54,2345,1545],fill=hx('#2f3b36'));D.rectangle([290,290,2109,1309],fill=hx('#c9a968'));D.rectangle([304,304,2095,1295],fill=hx('#6e2a36'))
for i in range(15):   # border of flowers and leaves
    for Y in(172,1428):X=172+i*(2400-344)/14;[lf(D,X,Y,a,74,26,'#7f8f5a') for a in(.4,pi-.4,-.4,pi+.4)];flo(D,X,Y,(46,34)[i%2],('#c98a6a','#d8c69c')[i%2],'#6e2a36','#2a1a18')
for j in range(1,9):
    for X in(172,2228):Y=172+j*(1600-344)/9;[lf(D,X,Y,a,74,26,'#7f8f5a') for a in(.4+pi/2,pi/2-.4,-pi/2-.4,-pi/2+.4)];flo(D,X,Y,(46,34)[j%2],('#c98a6a','#d8c69c')[j%2],'#6e2a36','#2a1a18')
for i in range(12):
    for j in range(7):
        X=370+i*150+(0);Y=375+j*141
        if ((X-1200)/560)**2+((Y-800)/330)**2<1.05:continue
        lf(D,X,Y,.8,44,18,'#8f4a48');lf(D,X,Y,pi+.8,44,18,'#8f4a48');lf(D,X,Y,-.8,34,14,'#a86a55');lf(D,X,Y,pi-.8,34,14,'#a86a55')
for a_,c in((1.,'#c9a968'),(.975,'#2f3b36'),(.80,'#c9a968'),(.78,'#8a3a42')):D.ellipse([1200-540*a_,800-310*a_,1200+540*a_,800+310*a_],fill=hx(c))
for i in range(28):a=i*2*pi/28;flo(D,1200+540*.888*np.cos(a),800+310*.888*np.sin(a),24,'#d8c69c','#c98a6a','#2a1a18',6)
for i in range(16):a=i*pi/8;lf(D,1200+70*np.cos(a),800+60*np.sin(a),a,(300 if i%2==0 else 210)*(.62+.38*abs(np.cos(a))),70,('#7f8f5a','#a9a56a')[i%2])
for i in range(8):a=i*pi/4+pi/8;flo(D,1200+255*np.cos(a),800+150*np.sin(a),44,'#c98a6a','#d8c69c','#2a1a18')
flo(D,1200,800,120,'#d8c69c','#c98a6a','#2a1a18',12);picz('rugbs',im,1152,768)
im,D=rug('#31433f');D.rectangle([50,50,2349,1549],fill=hx('#d8c69c'));D.rectangle([70,70,2329,1529],fill=hx('#31433f'))
for i in range(47):
    for Y in(120,1480):X=72+24+i*49.2-0;X=96+i*48;D.polygon([(X,Y-30),(X+24,Y+30),(X-24,Y+30)],fill=hx(('#a8523f','#d8ae55')[i%2]))
for j in range(1,28):
    for X in(120,2280):Y=130+j*48;D.polygon([(X-30,Y),(X+30,Y+24),(X+30,Y-24)],fill=hx(('#a8523f','#d8ae55')[j%2]))
D.rectangle([180,180,2219,1419],fill=hx('#d8c69c'));D.rectangle([196,196,2203,1403],fill=hx('#48604f'))
for i in range(8):
    for j in range(5):
        X,Y=325+i*250,316+j*242
        if (i+j)%2:
            for k in range(16):a=k*pi/8;lf(D,X+24*np.cos(a),Y+24*np.sin(a),a,66,22,('#d8ae55','#b98a3a')[k%2])
            D.ellipse([X-32,Y-32,X+32,Y+32],fill=hx('#5b3a22'))
        else:
            for k in range(7):a=-pi/2+(k-3)*.30;D.polygon([(X+16*np.cos(a),Y+52+16*np.sin(a)),(X+118*np.cos(a-.14),Y+52+118*np.sin(a-.14)),(X+128*np.cos(a),Y+52+128*np.sin(a)),(X+118*np.cos(a+.14),Y+52+118*np.sin(a+.14))],fill=hx(('#d8c69c','#a8523f')[k%2]),outline=hx('#31433f'))
picz('rugbf',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
