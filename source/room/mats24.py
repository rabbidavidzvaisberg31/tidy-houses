"""For the cedar house of 1974, own designs: dark grooved paneling, cedar boards on the slant, bending stripes, big flowers, linked ovals, gold floor tile; two rugs -> site/mats, finishes.json"""
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'pan70','diagc','supst','bigfl','ovals','goldt'").replace('1927','74').replace('RandomState(27)','RandomState(74)'))
Zq=x.shape[0]
def pic(im):return np.asarray(im.filter(ImageFilter.GaussianBlur(1.0)).resize((Zq,Zq),Image.LANCZOS),float)/255*(1+nz(1.,.010,(2,2))[...,None])
# ---------- dark paneling, grooves at uneven distances
e=np.array([0,.085,.21,.29,.41,.50,.60,.73,.81,.92,1.]);gr=nz(1.,1.,(60,1.3));fi=nz(1.,1.,(22,.9));wv=nz(1.,1.,(120,14));A=np.zeros(x.shape+(3,));ln=np.zeros_like(x);B0=np.array([.44,.27,.165])
for i in range(10):
    mm=(x>=e[i])&(x<e[i+1]);o=R.uniform(-3,3);k=np.sin((x*46+o+wv*1.2)*2*pi*.5)*.5+.5;c=B0*R.uniform(.84,1.14)*np.array([1,R.uniform(.96,1.04),R.uniform(.9,1.08)]);A[mm]=(c*(1+.10*gr+.07*fi+.09*(k-.5))[...,None])[mm];ln=np.where(mm&(x-e[i]<.0065),1,ln)
A=np.where(ln[...,None]>0,A*.22,A);save('pan70','Dark grooved paneling','Walls',np.clip(A,0,1),gf(np.where(ln>0,-1.8,0)+gr*.06,.8,mode='wrap'),.44+.03*gr,1.22,['#ffffff','#f0d2a8','#d8b9a0','#a89a90'],2.,ks=.5)
# ---------- cedar boards on the slant
n=8;u=(x+y)*n;ix=np.floor(u).astype(int)%n;fu=u%1;N_=Zq;G1=nz(1.,1.,(70,1.6));G2=nz(1.,1.,(20,.8));iu=((x+y)*N_).astype(int)%N_;iv=((x-y)*N_).astype(int)%N_;gr=G1[iv,iu];fi=G2[iv,iu];CP=np.array([[.62,.38,.22],[.56,.33,.19],[.68,.43,.26],[.52,.31,.19],[.64,.40,.25],[.59,.35,.20],[.70,.46,.29],[.55,.34,.21]]);A=CP[ix]*(1+.09*gr+.07*fi)[...,None];ln=(fu<.045)
A=np.where(ln[...,None],A*.25,A);save('diagc','Cedar boards on the slant','Outside',np.clip(A,0,1),gf(np.where(ln,-1.8,0)+gr*.09,.8,mode='wrap'),.66+.03*gr,1.12,['#ffffff','#d9cfc4','#b8a596','#f0d6b4'],2.,ks=.3)
# ---------- wide stripes that bend like roads
Z=1600;im=Image.new('RGB',(Z,Z),hx('#efe3c6'));D=ImageDraw.Draw(im);CS=['#5a3420','#b9502a','#dd9a35','#e9c877']
def al(f):
    for ox in(-Z,0,Z):
        for oy in(-Z,0,Z):f(ox,oy)
W=70;r=400   # quarter turns join into one endless road: along, up, along
def road(P,off,c):al(lambda ox,oy:D.line([(p+ox,q+oy) for p,q in P],fill=c,width=W+2,joint='curve'))
for i,c in enumerate(CS):   # down into a dip and up again, so the road meets itself at the edges
    o=(i-1.5)*W;q=np.linspace(0,pi/2,40);r=300;P=[(-100,500+o),(200,500+o)]+[(200+(r-o)*np.sin(a),500+r-(r-o)*np.cos(a)) for a in q]+[(800-(r+o)*np.cos(a),800+(r+o)*np.sin(a)) for a in q]+[(800+(r+o)*np.sin(a),800+(r+o)*np.cos(a)) for a in q]+[(1400-(r-o)*np.cos(a),800-(r-o)*np.sin(a)) for a in q]+[(1700,500+o)];im_=P
    for dy in(-Z,0,Z):D.line([(p,q_+dy) for p,q_ in P],fill=hx(c),width=W+3,joint='curve');[D.ellipse([p-W/2,q_+dy-W/2,p+W/2,q_+dy+W/2],fill=hx(c)) for p,q_ in P[2:-1]]
for X,Y in((800,420),(0,1180)):
    for i,c in enumerate(CS[::-1]):al(lambda ox,oy:D.ellipse([X-(210-i*56)+ox,Y-(210-i*56)+oy,X+(210-i*56)+ox,Y+(210-i*56)+oy],outline=hx(c),width=40))
save('supst','Bending stripes','Wallpaper',np.clip(pic(im),0,1),nz(1.,.05,(60,60)),.86+nz(3,.02),1.9,['#ffffff','#cfe0c4','#c6d6e6','#e9c9b9'],.4,ks=.2)
# ---------- big flowers standing close
im=Image.new('RGB',(Z,Z),hx('#c8762f'));D=ImageDraw.Draw(im)
def flw(X,Y,r,a,cs,n=8):
    for rr,c in cs:
        for k in range(n):q=a+k*2*pi/n;al(lambda ox,oy:D.ellipse([X+ox+r*rr*.62*np.cos(q)-r*rr*.36,Y+oy+r*rr*.62*np.sin(q)-r*rr*.36,X+ox+r*rr*.62*np.cos(q)+r*rr*.36,Y+oy+r*rr*.62*np.sin(q)+r*rr*.36],fill=hx(c)))
        al(lambda ox,oy:D.ellipse([X+ox-r*rr*.7,Y+oy-r*rr*.7,X+ox+r*rr*.7,Y+oy+r*rr*.7],fill=hx(c)))
    al(lambda ox,oy:D.ellipse([X+ox-r*.17,Y+oy-r*.17,X+ox+r*.17,Y+oy+r*.17],fill=hx('#5a3420')))
for X,Y,r,k in((400,380,350,0),(1200,400,300,1),(410,1190,300,2),(1190,1210,350,0),(800,790,190,3),(0,790,170,3),(800,0,170,1),(0,0,190,2),(1590,1590,0,0)):
    r and flw(X,Y,r,k*.3,[[(1,'#efdca8'),(.72,'#e0a23c'),(.42,'#8a3a1e')],[(1,'#7d7f38'),(.72,'#b9b45a'),(.42,'#efdca8')],[(1,'#8a3a1e'),(.72,'#e9dcb6'),(.42,'#d0852f')],[(1,'#e9c25a'),(.62,'#8a3a1e')]][k],(8,7,8,6)[k])
save('bigfl','Big flowers','Wallpaper',np.clip(pic(im),0,1),nz(1.,.05,(60,60)),.86+nz(3,.02),1.15,['#ffffff','#c4d4dc','#cfe0b8','#f0cfe0'],.4,ks=.2)
# ---------- linked ovals
im=Image.new('RGB',(Z,Z),hx('#e9dcb8'));D=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):
        X,Y=(i+.5)*Z/4,(j+.5)*Z/4
        for a,b,c in((190,192,'#6f7434'),(150,152,'#e9dcb8'),(118,120,'#b9b063'),(82,84,'#e9dcb8'),(52,54,'#6f7434')):al(lambda ox,oy:D.rounded_rectangle([X+ox-a,Y+oy-b,X+ox+a,Y+oy+b],radius=int(min(a,b)*.72),fill=hx(c)))
save('ovals','Rows of rounded rings','Wallpaper',np.clip(pic(im),0,1),nz(1.,.05,(60,60)),.86+nz(3,.02),.78,['#ffffff','#f3cf9a','#c8d6e2','#e8c0a8'],.4,ks=.2)
# ---------- gold sheet floor stamped with eight-sided tiles and small squares
n=6;fx=(x*n)%1-.5;fy=(y*n)%1-.5;ix=np.floor(x*n).astype(int);iy=np.floor(y*n).astype(int);d8=np.maximum(np.maximum(np.abs(fx),np.abs(fy)),(np.abs(fx)+np.abs(fy))/1.4142*1.03);oc=d8<.468;ds=np.abs(np.abs(fx)-.5)+np.abs(np.abs(fy)-.5);sq=(~oc)&(ds<.235);C=np.array([[.74,.53,.24],[.70,.49,.21],[.78,.57,.28],[.72,.50,.25]]);b1=nz(1.,1.,(14,14));b2=nz(1.,1.,(4,4));A=C[(ix*3+iy*5)%4]*(1+.08*b1+.05*b2)[...,None];rg=np.exp(-((d8-.30)/.012)**2)+np.exp(-((d8-.16)/.010)**2);A=A*(1-.26*rg*oc)[...,None];A=np.where(sq[...,None],np.array([.42,.24,.13])*(1+.08*b1)[...,None],A);A=np.where((~oc&~sq)[...,None],np.array([.36,.25,.14]),A)
save('goldt','Stamped gold floor tile','Tile',np.clip(A,0,1),gf(np.where(oc|sq,1.2,0)-rg*.5+b1*.08,1.,mode='wrap'),np.where(oc|sq,.30,.7)+.03*b1,1.35,['#ffffff','#c9d6a0','#e6b9a0','#d9d9d9'],2.,ks=.55)
# ---------- rugs
exec('\n'.join(_s[[i for i,l in enumerate(_s) if l.startswith('def rug(c)')][0]:][:3]))
def pile(im):   # long tufts
    A=np.asarray(im,float);h,w=A.shape[:2];n1=gf(R.normal(0,1,(h,w)),(7,2.2));n2=gf(R.normal(0,1,(h,w)),(2.2,7));k=(n1/n1.std()+n2/n2.std())*.5;s=gf(R.normal(0,1,(h,w,2)),(4,4,0));s=s/s.std()*7;yy,xx=np.mgrid[:h,:w];A=A[np.clip(yy+s[...,0],0,h-1).astype(int),np.clip(xx+s[...,1],0,w-1).astype(int)];return Image.fromarray(np.clip(A*(1+.13*k)[...,None],0,255).astype('u1'))
im,D=rug('#c4622a')
for X,Y,q in((520,470,440),(1420,900,620),(2130,330,330),(420,1300,330)):
    for f,c in((1,'#e9d7ac'),(.80,'#d99a35'),(.60,'#5a3420'),(.38,'#e9d7ac'),(.20,'#c4622a')):D.ellipse([X-q*f,Y-q*f,X+q*f,Y+q*f],fill=hx(c))
picz('rugsh',pile(im),1152,768)
im,D=rug('#eadbb4')
for i,c in enumerate(('#5a3420','#a8441f','#d07a2c','#e3ae48','#7d8040')):
    r=1230-i*150;D.pieslice([1200-r,1600-r,1200+r,1600+r],180,360,fill=hx(c))
D.pieslice([1200-480,1600-480,1200+480,1600+480],180,360,fill=hx('#eadbb4'));[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#5a3420',40),(40,'#eadbb4',14))];picz('rugar7',wool(im),1152,768)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
