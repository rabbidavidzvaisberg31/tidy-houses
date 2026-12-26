"""For the Greek Revival house, own designs: laurel-stripe paper, swag paper, star paper, a floor painted in diamonds, woven parlor carpet, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['wlaur','wswag','wstar','pdiam','ingrn']");exec(src);g=np.random.RandomState(38)
from PIL import Image,ImageDraw
pi=np.pi;hexc=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)]);hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5));Q=3;Z=S*Q
def new(c):
    im=Image.new('RGB',(Z,Z),c);return im,ImageDraw.Draw(im)
def arr(im):return np.asarray(im.resize((S,S),Image.LANCZOS)).astype(float)/255
def leafp(D,x,y,a,l,w,c,wrap=True,mid=None):   # a pointed leaf, repeated across the tile's edges
    t=np.linspace(0,1,12);h=np.sin(t*pi)**.8*w/2*(1-.35*t);u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]]);P=np.r_[[u*l*i+v*j for i,j in zip(t,h)],[u*l*i-v*j for i,j in zip(t[::-1],h[::-1])]]
    for ox in((-1,0,1) if wrap else (0,)):
        for oy in((-1,0,1) if wrap else (0,)):
            D.polygon([((x+ox+p[0])*Z,(y+oy+p[1])*Z) for p in P],fill=c)
            if mid:D.line([((x+ox+u[0]*l*i)*Z,(y+oy+u[1]*l*i)*Z) for i in(.05,.85)],fill=mid,width=max(1,int(.0012*Z)))
def disc(D,x,y,r,c,wrap=True):
    for ox in((-1,0,1) if wrap else (0,)):
        for oy in((-1,0,1) if wrap else (0,)):D.ellipse([(x+ox-r)*Z,(y+oy-r)*Z,(x+ox+r)*Z,(y+oy+r)*Z],fill=c)
grain=lambda:(1+nz(1.2,.012))[...,None]
# ---------- laurel stripes: three wide stripes across the tile, a garland climbing the middle of every pale one
im,D=new(hx('#dfe3cf'))
for i in range(3):
    c=(i+.5)/3;D.rectangle([(c+1/12-1/3)*Z,0,(c-1/12)*Z,Z],fill=hx('#b9c7a6')) if 0 else None
    for e in(-1,1):xx=c+e*.085;D.rectangle([(xx-.0035)*Z,0,(xx+.0035)*Z,Z],fill=hx('#b08d4a'))
    lo=(c+.095)%1;D.rectangle([lo*Z,0,(lo+.143)*Z,Z],fill=hx('#b4c4a2')) if lo+.143<=1 else [D.rectangle([lo*Z,0,Z,Z],fill=hx('#b4c4a2')),D.rectangle([0,0,(lo+.143-1)*Z,Z],fill=hx('#b4c4a2'))]
    D.line([(c*Z,0),(c*Z,Z)],fill=hx('#6d7f4e'),width=int(.003*Z))
    for j in range(20):
        for e in(-1,1):leafp(D,c,j/20,-pi/2+e*.62,.062,.022,hx('#6f8a58') if (j+(e>0))%2 else hx('#87a06c'),mid=hx('#5a7046'))
        if j%2==0:disc(D,c+(.030 if j%4 else -.030),j/20+.012,.0055,hx('#b0483c'))
save('wlaur','Laurel stripes','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,.95,None,3)
# ---------- swags of cloth hung from rosettes
im,D=new(hx('#e8d9b8'));n=3
for r in range(n):
    for k in range(n):
        x0=(k+.5*(r%2)*0+.0)/n+(.5/n if r%2 else 0);y0=(r+.18)/n;w=1/n
        for j,(dp,c,wd) in enumerate(((.095,'#8a3b34',.020),(.082,'#a54a40',.018),(.068,'#bb6152',.015),(.054,'#8a3b34',.010))):
            t=np.linspace(0,1,40);P=[((x0+w*q),(y0+dp*4*q*(1-q)*1.0)) for q in t]
            for ox in(-1,0,1):D.line([((a+ox)*Z,b*Z) for a,b in P],fill=hx(c),width=int(wd*Z),joint='curve')
        for d_,c in((.030,'#b08d4a'),(.022,'#e8d9b8'),(.015,'#b08d4a'),(.006,'#7a5a28')):disc(D,x0,y0,d_,hx(c))
        for e in(-1,1):
            for q in range(4):leafp(D,x0+e*.010,y0+.028+q*.020,pi/2+e*(.35),.034,.013,hx('#5f7a50') if q%2 else hx('#7d9562'))
        for q in range(3):leafp(D,x0+w/2,y0+.195,-pi/2+(q-1)*.7,.036,.014,hx('#5f7a50'))
        disc(D,x0+w/2,y0+.197,.008,hx('#b08d4a'))
save('wswag','Swags and rosettes','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.05,None,3)
# ---------- stars in a lattice of dots
im,D=new((236,238,240));n=6
for r in range(n):
    for k in range(n):
        cx,cy=(k+.25+.5*(r%2))/n,(r+.5)/n;P=[(cx+q*np.sin(a),cy-q*np.cos(a)) for a,q in((i*pi/8,(.030 if i%2==0 else .011)) for i in range(16))]
        for ox in(-1,0,1):D.polygon([((a+ox)*Z,b*Z) for a,b in P],fill=(236,238,240));
        for q in range(9):
            for e in(-1,1):t=q/9;disc(D,(cx+t*.5/n*e)%1,(cy+.5/n-0*t+(t-0)*0-.5/n+ (1-abs(1-t))*0+ .5/n-t*.5/n)%1,.0032,(120,140,170))
A=arr(im);
im,D=new((255,255,255))
A1=np.ones((S,S))
im2,D2=new((226,226,226))
for r in range(n):
    for k in range(n):
        cx,cy=(k+.25+.5*(r%2))/n,(r+.5)/n;P=[(cx+q*np.sin(a),cy-q*np.cos(a)) for a,q in((i*pi/8,(.032 if i%4==0 else .022 if i%2==0 else .009)) for i in range(16))]
        for ox in(-1,0,1):D2.polygon([((a+ox)*Z,b*Z) for a,b in P],fill=(255,255,255))
        for q in range(1,8):
            for e in(-1,1):t=q/8;disc(D2,(cx+e*.5/n*t)%1,(cy+(1-t)*1.0/n*.5+.5/n*0)%1,.0030,(250,250,250));disc(D2,(cx+e*.5/n*t)%1,(cy-(1-t)*.5/n)%1,.0030,(250,250,250))
v=arr(im2)[...,0];bg=v.min();t=np.clip((v-bg)/(1-bg),0,1);save('wstar','Stars and dots','Wallpaper',(.62+.38*t)*(1+nz(1.2,.012)),gf(0*x,1),.88+0*x,.80,['#8fa7c2','#c9a9a0','#a9b79a','#d9c391','#8f3f3a','#3f5a78'],3)
# ---------- boards painted in big diamonds, worn along the joints
bd=9;b=(y*bd)%1;row=(y*bd).astype(int);e=np.minimum(b,1-b)/bd;j=np.zeros((S,S));
for r in range(bd):q=(r*.37+.1)%1;dd=np.abs(((x-q+.5)%1)-.5);j=np.where((row==r)&(dd<.0012),1,j)
jn=np.clip(1-(e-.0008)/.0014,0,1);jn=np.maximum(jn,j);d=(np.floor((x+y)*3+1e-6)+np.floor((x-y)*3+1e-6+30)).astype(int)%2;w=nz(14,1.)+.7*nz(5,1.);sx=np.random.RandomState(5).normal(0,1,(S,S));from scipy.ndimage import gaussian_filter as G_
sx=G_(sx,(.8,26),mode='wrap');sx/=sx.std();wear=np.clip((w*.5+sx*.55-1.15)/.35,0,1)*.75;wear=np.maximum(wear,np.clip(1-(e-.001)/.004,0,1)*.30);A=np.where(d[...,None]==0,hexc('#ddd8c9'),hexc('#6f8079'));A=A*(1+.025*sx)[...,None];A=A*(1-wear[...,None])+hexc('#a5825a')*(1+.06*sx)[...,None]*wear[...,None];A=A*(1-.62*jn[...,None])
save('pdiam','Painted diamond boards','Wood',A,gf(-jn*.5+sx*.02,1,mode='wrap'),.45+.25*wear,2.0,None,5,ks=.4)
# ---------- ingrain carpet: wreaths and stars in three yarns
im,D=new(hx('#6e2b2c'));n=2
for r in range(n):
    for k in range(n):
        cx,cy=(k+.5)/n,(r+.5)/n
        for q in range(20):a=q*pi/10;leafp(D,cx+.150*np.cos(a),cy+.150*np.sin(a),a+pi/2+(.45 if q%2 else -.45),.060,.024,hx('#8f9a62') if q%2 else hx('#c9b27a'))
        for r_,c in((.095,'#c9b27a'),(.088,'#2f4038'),(.040,'#c9b27a'),(.032,'#6e2b2c')):disc(D,cx,cy,r_,hx(c))
        for q in range(8):a=q*pi/4;leafp(D,cx+.034*np.cos(a),cy+.034*np.sin(a),a,.050,.026,hx('#c9b27a') if q%2 else hx('#a8514a'))
        for q in range(8):a=q*pi/4+pi/8;disc(D,cx+.066*np.cos(a),cy+.066*np.sin(a),.007,hx('#c9b27a'))
        X_,Y_=k/n,r/n
        for q in range(4):a=q*pi/2+pi/4;leafp(D,X_,Y_,a,.105,.048,hx('#2f4038'));leafp(D,X_,Y_,a,.080,.026,hx('#8f9a62'))
        for q in range(4):a=q*pi/2;leafp(D,X_,Y_,a,.070,.034,hx('#c9b27a'))
        disc(D,X_,Y_,.018,hx('#a8514a'))
wv=.92+.08*np.sin(x*2*pi*220)*np.sin(y*2*pi*220)+nz(1.2,.03);save('ingrn','Wreath parlor carpet','Carpet',arr(im)*wv[...,None],gf(wv*.25,.7,mode='wrap'),.96+0*x,1.5,None,5)
R=np.random.RandomState(4)
def picz(k,im,w,h,lp=16):
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)/255;n=R.normal(0,1,(h,w));n=(n+np.roll(n,1,0)+np.roll(n,1,1))/3;l=np.repeat(np.repeat(R.normal(0,1,(h//lp+1,w//lp+1)),lp,0),lp,1)[:h,:w];l=(l+np.roll(l,lp//2,0)+np.roll(l,lp//2,1)+np.roll(np.roll(l,lp//2,0),lp//2,1))/4
    a=np.clip(a*(1+.09*n+.05*l)[...,None],0,1);Image.fromarray((a*255).astype('u1')).save(f'site/mats/pic_{k}_d.jpg',quality=87);M['pic_'+k]=dict(t='pic_'+k,rep=0,fab=1,c=[1,1,1],r=.95,m=0,pic=1)
# ---------- rugs. Hooked: a basket of flowers in a scalloped border
W,H=1152*2,768*2;Z=H
im=Image.new('RGB',(W,H),hx('#2b2c30'));D=ImageDraw.Draw(im);A_=W/H;lf=lambda *a,**k:leafp(D,*a,wrap=False,**k);dc=lambda *a:disc(D,*a,wrap=False)
for i in range(17):[dc(.035+i*(A_-.07)/16,y_,.052,hx('#7d2f33' if i%2 else '#5f7a60')) for y_ in(.035,.965)]
for i in range(1,11):[dc(x_,.035+i*.93/11,.052,hx('#7d2f33' if i%2 else '#5f7a60')) for x_ in(.035,A_-.035)]
D.rounded_rectangle([.075*H,.075*H,W-.075*H,H-.075*H],radius=.08*H,fill=hx('#e2d3b0'));D.rounded_rectangle([.095*H,.095*H,W-.095*H,H-.095*H],radius=.065*H,outline=hx('#5f7a60'),width=int(.010*H));cx=A_/2
def flower(x,y,r,c,c2,n=7,a0=0):
    for q in range(n):a=a0+q*2*pi/n;dc(x+r*.62*np.cos(a),y+r*.62*np.sin(a),r*.46,hx(c))
    for q in range(n):a=a0+q*2*pi/n+.3;dc(x+r*.42*np.cos(a),y+r*.42*np.sin(a),r*.22,hx(c2))
    dc(x,y,r*.24,hx('#d9a94f'))
D.polygon([((cx+a)*H,b*H) for a,b in((-.20,.56),(.20,.56),(.14,.78),(-.14,.78))],fill=hx('#9a6b3e'))
for i in range(5):D.line([((cx-.20+.012*i)*H,(.585+.045*i)*H),((cx+.20-.012*i)*H,(.585+.045*i)*H)],fill=hx('#6b4526'),width=int(.010*H))
for i in range(7):D.line([((cx-.17+i*.057)*H,.56*H),((cx-.12+i*.040)*H,.78*H)],fill=hx('#6b4526'),width=int(.007*H))
D.rectangle([(cx-.215)*H,.545*H,(cx+.215)*H,.572*H],fill=hx('#6b4526'))
for a in np.linspace(-1.35,1.35,13):lf(cx+.16*np.sin(a),.54-.13*np.cos(a),a-pi/2,.17,.055,hx('#5f7a60') if int(a*7)%2 else hx('#3f5a48'))
for x_,y_,r,c,c2 in((0,.36,.085,'#a83f3c','#c96a5a'),(-.14,.42,.070,'#c98a86','#e2b8ac'),(.14,.42,.070,'#4a6480','#7f97ad'),(-.07,.50,.060,'#d2a24a','#e8c983'),(.08,.50,.060,'#c98a86','#e2b8ac'),(-.215,.505,.045,'#a83f3c','#c96a5a'),(.215,.505,.045,'#d2a24a','#e8c983'),(-.075,.27,.045,'#4a6480','#7f97ad'),(.085,.27,.045,'#a83f3c','#c96a5a')):flower(cx+x_,y_,r,c,c2)
for sx in(-1,1):
    for sy in(-1,1):
        X_,Y_=cx+sx*(cx-.23),.5+sy*.27;flower(X_,Y_,.060,'#a83f3c','#c96a5a');[lf(X_+.05*np.cos(a),Y_+.05*np.sin(a),a,.115,.042,hx('#5f7a60')) for a in((0 if sx<0 else pi),(-sy*pi/2),(0 if sx<0 else pi)+(-sy if sx<0 else sy)*.78)]
    lf(cx+sx*.36,.5,(0 if sx>0 else pi),.10,.04,hx('#5f7a60'));lf(cx+sx*.36,.5,(pi if sx>0 else 0)*1.0,.08,.035,hx('#3f5a48'));flower(cx+sx*.36,.5,.032,'#d2a24a','#e8c983')
picz('rughk',im,1152,768,10)
# ---------- parlor carpet with a great wreath in the middle
im=Image.new('RGB',(W,H),hx('#23362f'));D=ImageDraw.Draw(im)
D.rectangle([.05*H,.05*H,W-.05*H,H-.05*H],fill=hx('#c4a766'));D.rectangle([.06*H,.06*H,W-.06*H,H-.06*H],fill=hx('#6f2a2c'))
for i in range(22):
    x_=.115+i*(A_-.23)/21
    for y_ in(.115,.885):lf(x_-.03,y_,(.5 if i%2 else -.5),.075,.026,hx('#c4a766') if i%2 else hx('#8f9a62'))
for i in range(13):
    y_=.17+i*.66/12
    for x_ in(.115,A_-.115):lf(x_,y_-.03,pi/2+(.5 if i%2 else -.5),.075,.026,hx('#c4a766') if i%2 else hx('#8f9a62'))
[ (dc(x_,y_,.040,hx('#c4a766')),dc(x_,y_,.030,hx('#23362f')),[lf(x_,y_,q*pi/4,.028,.016,hx('#c4a766')) for q in range(8)]) for x_ in(.115,A_-.115) for y_ in(.115,.885)]
D.rectangle([.17*H,.17*H,W-.17*H,H-.17*H],fill=hx('#c4a766'));D.rectangle([.178*H,.178*H,W-.178*H,H-.178*H],fill=hx('#31493f'))
n1,n2=15,9
for i in range(n1):
    for j in range(n2):
        x_,y_=.215+i*(A_-.43)/(n1-1),.215+j*.57/(n2-1);r=np.hypot((x_-cx)/1.25,y_-.5)
        if r>.30:[lf(x_,y_,q*pi/2+pi/4,.020,.011,hx('#8f9a62')) for q in range(4)];dc(x_,y_,.005,hx('#c4a766'))
for q in range(44):a=q*2*pi/44;px_,py_=cx+.315*np.cos(a),.5+.250*np.sin(a);t=np.arctan2(.250*np.cos(a),-.315*np.sin(a));lf(px_,py_,t+(.55 if q%2 else -.55),.085,.032,hx('#c4a766') if q%2 else hx('#a3ad74'));dc(px_,py_,.007,hx('#b5564c')) if q%4==0 else None
E_=lambda a,b,c:D.ellipse([(cx-a)*H,(.5-b)*H,(cx+a)*H,(.5+b)*H],fill=hx(c));E_(.235,.180,'#c4a766');E_(.228,.173,'#6f2a2c')
for q in range(16):a=q*pi/8;lf(cx+.075*np.cos(a),.5+.065*np.sin(a),np.arctan2(.74*np.sin(a),np.cos(a)),(.135 if q%2 else .105),.040,hx('#c4a766') if q%2 else hx('#b5564c'))
E_(.080,.068,'#23362f');[lf(cx,.5,q*pi/4,.060,.026,hx('#c4a766')) for q in range(8)];dc(cx,.5,.014,hx('#b5564c'))
picz('rugwr',im,1152,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
