"""For the storybook castle of 1886, own designs: gold stars on blue, painted stone blocks with small flowers, swans in reeds, crowns and leaves in diamonds, old two-color floor tiles, rough castle stone; two rugs, two tapestries, painted panels, a make-believe map -> site/mats, finishes.json"""
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'starc','blokp','swanp','lozcs','enctl','rubst'").replace('1927','86').replace('RandomState(27)','RandomState(86)'))
Zq=x.shape[0];Z=1600
def pic(im):return np.asarray(im.filter(ImageFilter.GaussianBlur(1.0)).resize((Zq,Zq),Image.LANCZOS),float)/255*(1+nz(1.,.012,(2,2))[...,None])
def new(c):
    global im,D
    im=Image.new('RGB',(Z,Z),hx(c));D=ImageDraw.Draw(im)
def al(f):[f(ox,oy) for ox in(-Z,0,Z) for oy in(-Z,0,Z)]
def star(D,X,Y,r,c,n=6,k=.42,a0=0):D.polygon([(X+(r if i%2==0 else r*k)*np.sin(a0+i*pi/n),Y-(r if i%2==0 else r*k)*np.cos(a0+i*pi/n)) for i in range(2*n)],fill=hx(c))
def lv(D,X,Y,a,l,c,w=.27):t=np.linspace(0,1,9);wd=l*w*np.sin(t*pi);ca,sa=np.cos(a),np.sin(a);D.polygon([(X+l*q*ca-k*sa,Y+l*q*sa+k*ca) for q,k in zip(t,wd)]+[(X+l*q*ca+k*sa,Y+l*q*sa-k*ca) for q,k in zip(t[::-1],wd[::-1])],fill=hx(c) if isinstance(c,str) else c)
def stroke(D,P,w,c,s=1.):   # a line that swells and thins, drawn from round dots
    P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,l[-1],int(l[-1]/3)+2);X,Y=np.interp(u,l,P[:,0]),np.interp(u,l,P[:,1]);W=np.interp(u/l[-1],np.linspace(0,1,len(w)),w) if not np.isscalar(w) else np.full(len(u),w)
    for a,b,q in zip(X,Y,W):D.ellipse([a-q/2,b-q/2,a+q/2,b+q/2],fill=hx(c))
def sm(P,n=8):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False):a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def blob(D,P,c,n=8):D.polygon([tuple(p) for p in sm([*P,P[0]],n)],fill=hx(c))
flatn=nz(1.,.05,(60,60))
# ---------- gold stars on a deep blue
new('#24407c');g_=np.random.RandomState(4)
for i in range(4):
    for j in range(4):
        X,Y=(i+.5)*Z/4+(Z/8 if j%2 else 0),(j+.5)*Z/4;al(lambda ox,oy:star(D,X+ox,Y+oy,74,'#e2b64e',6,.40));al(lambda ox,oy:D.ellipse([X+ox-13,Y+oy-13,X+ox+13,Y+oy+13],fill=hx('#f6dd92')));al(lambda ox,oy:star(D,X+ox+Z/8,Y+oy+Z/8,26,'#e2b64e',4,.36));al(lambda ox,oy:[D.ellipse([X+ox+a-6,Y+oy+b-6,X+ox+a+6,Y+oy+b+6],fill=hx('#c79a3c')) for a,b in((110,-30),(-105,60),(40,130))])
save('starc','Gold stars on blue','Wallpaper',np.clip(pic(im),0,1),flatn,.72+nz(3,.02),1.05,['#ffffff','#e8b8a8','#b9dcb4','#d8c0e8'],.4,ks=.3)
# ---------- walls painted like stone blocks, a small flower in each
new('#ecdfc2')
for j in range(5):
    for i in range(4):
        X,Y=i*Z/4+(Z/8 if j%2 else 0),j*Z/5
        for d in(0,11):al(lambda ox,oy:D.rectangle([X+ox+4+d,Y+oy+4+d,X+ox+Z/4-4-d,Y+oy+Z/5-4-d],outline=hx('#a5402c'),width=4 if d==0 else 2))
        cx,cy=X+Z/8,Y+Z/10
        if (i+j)%2:al(lambda ox,oy:[D.ellipse([cx+ox+30*np.sin(k*1.2566)-19,cy+oy-30*np.cos(k*1.2566)-19,cx+ox+30*np.sin(k*1.2566)+19,cy+oy-30*np.cos(k*1.2566)+19],fill=hx('#b5492f')) for k in range(5)]+[D.ellipse([cx+ox-13,cy+oy-13,cx+ox+13,cy+oy+13],fill=hx('#e0ae44'))]+[lv(D,cx+ox+q*48,cy+oy,0 if q>0 else pi,62,'#5d7a48') for q in(-1,1)])
        else:al(lambda ox,oy:star(D,cx+ox,cy+oy,42,'#2f4f86',6,.42))
save('blokp','Painted stone blocks','Wallpaper',np.clip(pic(im),0,1),flatn,.88+nz(3,.02),1.5,['#ffffff','#cfe0d2','#d3dcec','#f0cdb8'],.4,ks=.2)
# ---------- swans among reeds
new('#3d6b67')
def swan(X,Y,s,q):
    p=lambda u,v:(X+q*u*s,Y+v*s)
    blob(D,[p(-150,0),p(-190,-60),p(-120,-50),p(-40,-95),p(60,-70),p(95,-10),p(70,45),p(-20,70),p(-110,50)],'#f3ecd9');stroke(D,sm([p(62,-8),p(112,-60),p(88,-130),p(62,-190),p(92,-238),p(128,-222)]),[62*s,46*s,36*s,31*s,34*s,30*s],'#f3ecd9');blob(D,[p(122,-240),p(182,-206),p(122,-206)],'#d98a2e',3);D.ellipse([p(112,-236)[0]-6*s,p(112,-236)[1]-6*s,p(112,-236)[0]+6*s,p(112,-236)[1]+6*s],fill=hx('#2a3a3a'))
    for k in range(4):stroke(D,sm([p(-20+22*k,-58+8*k),p(-70+18*k,-28+10*k),p(-150+24*k,-34+16*k)]),[4*s,9*s,4*s],'#b9c4b4')
def reed(X,Y,h,b):
    stroke(D,sm([(X,Y),(X+b*.3,Y-h*.5),(X+b,Y-h)]),[13,9,6],'#8fae6c');stroke(D,[(X+b,Y-h+6),(X+b*1.06,Y-h-80)],[24,30,22],'#8a5a2e')
def grl(X,Y,h,b):stroke(D,sm([(X,Y),(X+b*.2,Y-h*.6),(X+b,Y-h)]),[20,14,3],'#7f9f5e')
al(lambda ox,oy:[grl(390+ox+k*36,790+oy,330+60*(k%3),(-1)**k*(40+k*14)) for k in range(-6,7)]+[reed(390+ox+k*74,790+oy,480+50*(k%2),k*16) for k in(-3,-1,2,4)]);al(lambda ox,oy:[grl(1190+ox+k*36,1590+oy,330+60*(k%3),(-1)**k*(40+k*14)) for k in range(-6,7)]+[reed(1190+ox+k*74,1590+oy,480+50*(k%2),-k*16) for k in(-4,-2,1,3)])
al(lambda ox,oy:[swan(400+ox,760+oy,1.25,1),swan(1190+ox,1560+oy,1.25,-1)])
for Y in(805,1605):al(lambda ox,oy:[stroke(D,sm([(k*200+ox+(400 if Y>1000 else 0)-150,Y+oy+22*d),(k*200+ox+50+(400 if Y>1000 else 0)-150,Y+oy-14+22*d),(k*200+ox+100+(400 if Y>1000 else 0)-150,Y+oy+22*d)]),[3,9,3],'#a9cabf') for k in range(5) for d in(0,1)])
for X,Y in((1190,420),(400,1230),(20,40),(790,840)):al(lambda ox,oy:star(D,X+ox,Y+oy,40,'#dcb24e',6,.42))
save('swanp','Swans and reeds','Wallpaper',np.clip(pic(im),0,1),flatn,.86+nz(3,.02),1.45,['#ffffff','#f0c8b0','#c8c8ec','#e8e0b0'],.4,ks=.2)
# ---------- crowns and leaves in diamonds
new('#7c2a2c')
for i in range(5):al(lambda ox,oy:[D.line([(i*400+ox,-800+oy),(i*400+ox+800,0+oy)],fill=hx('#d9a94a'),width=9) if 0 else None])
for k in range(-8,9):D.line([(k*400,0),(k*400+Z,Z)],fill=hx('#d9a94a'),width=9);D.line([(k*400,0),(k*400-Z,Z)],fill=hx('#d9a94a'),width=9)
def crown(X,Y,s,c='#e2b64e'):D.polygon([(X-60*s,Y+38*s),(X-72*s,Y-34*s),(X-34*s,Y-2*s),(X,Y-58*s),(X+34*s,Y-2*s),(X+72*s,Y-34*s),(X+60*s,Y+38*s)],fill=hx(c));D.rectangle([X-60*s,Y+46*s,X+60*s,Y+62*s],fill=hx(c));[D.ellipse([X+a*s-11*s,Y+b*s-11*s,X+a*s+11*s,Y+b*s+11*s],fill=hx(c)) for a,b in((-72,-42),(0,-68),(72,-42))]
for i in range(4):
    for j in range(8):
        X,Y=i*400+(200 if j%2 else 0),j*200
        if j%2==0:al(lambda ox,oy:crown(X+ox,Y+oy,1.0))
        else:al(lambda ox,oy:[lv(D,X+ox,Y+oy+66,-pi/2+q*.75,120 if q else 140,'#c98f3a',.24) for q in(-1,0,1)]+[D.ellipse([X+ox-10,Y+oy+56,X+ox+10,Y+oy+76],fill=hx('#e9c97a'))])
for i in range(8):
    for j in range(8):
        if (i+j)%2:X,Y=i*200+0,j*200;al(lambda ox,oy:D.ellipse([X+ox-0,Y+oy-0,X+ox+0,Y+oy+0],fill=hx('#d9a94a')))
save('lozcs','Crowns and leaves in diamonds','Wallpaper',np.clip(pic(im),0,1),flatn,.80+nz(3,.02),1.05,['#ffffff','#9fb8d8','#a8c8a0','#c8b0d0'],.4,ks=.25)
# ---------- old floor tiles, cream on red clay: a star, a bird, four leaves, a ring of dots
n=4;c=Z//n;new('#8f4a30');CL='#dcc296'
def bird(X,Y,q):
    blob(D,[(X-q*95,Y-52),(X-q*30,Y-40),(X+q*30,Y-70),(X+q*62,Y-104),(X+q*100,Y-80),(X+q*76,Y-52),(X+q*66,Y+18),(X+q*10,Y+56),(X-q*52,Y+34),(X-q*118,Y+66),(X-q*88,Y+6)],CL);D.polygon([(X+q*96,Y-90),(X+q*132,Y-74),(X+q*94,Y-68)],fill=hx(CL));[stroke(D,[(X+q*a,Y+48),(X+q*(a+6),Y+100),(X+q*(a+30),Y+104)],9,CL) for a in(-8,24)];stroke(D,sm([(X-q*60,Y-12),(X-q*10,Y+18),(X+q*34,Y-14)]),9,'#8f4a30');D.ellipse([X+q*74-7,Y-88-7,X+q*74+7,Y-88+7],fill=hx('#8f4a30'))
for i in range(n):
    for j in range(n):
        X,Y=(i+.5)*c,(j+.5)*c;k=(i+2*j)%4
        D.rectangle([X-c/2,Y-c/2,X+c/2,Y+c/2],fill=hx(('#8f4a30','#87442c','#97513a','#8b4830')[(i*3+j)%4]))
        for r_ in(178,166):D.ellipse([X-r_,Y-r_,X+r_,Y+r_],outline=hx(CL),width=8 if r_>170 else 4)
        for q in(-1,1):
            for p in(-1,1):lv(D,X+q*188,Y+p*188,np.arctan2(-p,-q),64,CL,.30)
        if k==0:star(D,X,Y,140,CL,8,.50);D.ellipse([X-36,Y-36,X+36,Y+36],fill=hx('#8f4a30'));D.ellipse([X-18,Y-18,X+18,Y+18],fill=hx(CL))
        elif k in(1,3):bird(X-4,Y,1 if k==1 else -1)
        else:[lv(D,X+14*np.cos(a),Y+14*np.sin(a),a,140,CL,.34) for a in np.arange(4)*pi/2+pi/4];[D.ellipse([X+112*np.cos(a)-17,Y+112*np.sin(a)-17,X+112*np.cos(a)+17,Y+112*np.sin(a)+17],fill=hx(CL)) for a in np.arange(4)*pi/2]
A=pic(im);fx=(x*n)%1;fy=(y*n)%1;ed=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));gt=ed<.012;b1=nz(1.,1.,(14,14));wr=nz(1.,1.,(40,40));A=A*(1+.06*b1+.05*wr)[...,None];A=np.where(gt[...,None],np.array([.46,.41,.35]),A)
save('enctl','Old castle floor tiles','Tile',np.clip(A,0,1),gf(np.where(gt,-1.8,0)+b1*.10,.9,mode='wrap'),np.where(gt,.85,.46)+.04*b1,.92,['#ffffff','#c8cfe0','#c9d6b4','#d8c8c0'],2.,ks=.45)
# ---------- rough castle stone: courses of uneven height and blocks of uneven width
hs=np.array([.13,.09,.15,.10,.14,.11,.16,.12]);yy=np.r_[0,np.cumsum(hs/hs.sum())];A=np.zeros(x.shape+(3,));H=np.zeros_like(x);B0=np.array([.60,.555,.47]);b1=nz(1.,1.,(9,9));b2=nz(1.,1.,(2.5,2.5));b3=nz(1.,1.,(40,40));w1,w2_=nz(1.,1.,(24,24))*.0035,nz(1.,1.,(24,24))*.0035;X_=(x+w1)%1;Y_=(y+w2_)%1
for r in range(8):
    k=R.randint(4,6);w=R.uniform(.7,1.4,k);e=np.r_[0,np.cumsum(w/w.sum())];o=R.uniform();u=(X_+o)%1;a=(Y_>=yy[r])&(Y_<yy[r+1])
    for i in range(k):
        mm=a&(u>=e[i])&(u<e[i+1]);d=np.minimum(np.minimum(u-e[i],e[i+1]-u),np.minimum(Y_-yy[r],yy[r+1]-Y_));c_=B0*R.uniform(.84,1.14)*np.array([1,R.uniform(.98,1.01),R.uniform(.94,1.06)]);j=np.clip((d-.0055)/.010,0,1);t_=(1+.07*b1+.03*b2+.05*b3);A[mm]=((c_*t_[...,None])*(j[...,None]*.92+.08)+np.array([.50,.47,.41])*(1-j)[...,None]*.9)[mm];H[mm]=(j**.6*3.+b1*.7+R.uniform(-.4,.4))[mm]
save('rubst','Rough castle stone','Outside',np.clip(A,0,1),gf(H,.9,mode='wrap'),.90+.03*b1,1.9,['#ffffff','#d6d3cf','#e8d6bc','#b9bcc0'],2.6,ks=.2)
# ---------- pictures: tapestries, panels, a map, rugs
exec('\n'.join(_s[[i for i,l in enumerate(_s) if l.startswith('def rug(c)')][0]:][:3]))
def cloth(im,s=6.):w,h=im.size;A=np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)),float);yy,xx=np.mgrid[:h,:w];return Image.fromarray(np.clip(A*(1+.045*(((xx//4)%2)*2-1)+.03*(((yy//5)%2)*2-1))[...,None]+R.normal(0,s,(h,w,1)),0,255).astype('u1'))
def floss(D,x0,y0,x1,y1,n,seed=1):   # hundreds of little flowers
    g=np.random.RandomState(seed);pts=[]
    for _ in range(n*20):
        if len(pts)>=n:break
        p=(g.uniform(x0,x1),g.uniform(y0,y1))
        if any((p[0]-q[0])**2+(p[1]-q[1])**2<52**2 for q in pts):continue
        pts.append(p);a=g.uniform(-2.2,-.9);[lv(D,p[0],p[1]+22,a+k,38,('#5f8450','#7a9a58')[int(g.rand()*2)],.2) for k in(-.5,.4)];c=('#e9dcb8','#d98a78','#e0b04a','#9db6d8','#c8584a')[g.randint(5)];[D.ellipse([p[0]+11*np.sin(k*1.2566)-8,p[1]-11*np.cos(k*1.2566)-8,p[0]+11*np.sin(k*1.2566)+8,p[1]-11*np.cos(k*1.2566)+8],fill=hx(c)) for k in range(5)];D.ellipse([p[0]-5,p[1]-5,p[0]+5,p[1]+5],fill=hx('#7a3a24'))
def oak(D,X,Y,s,c=('#4f7446','#6d9054','#3d5f3c')):
    stroke(D,sm([(X,Y),(X-8*s,Y-150*s),(X+6*s,Y-320*s)]),[58*s,38*s,26*s],'#6a4a30');[stroke(D,sm([(X,Y-200*s),(X+q*60*s,Y-290*s),(X+q*110*s,Y-350*s)]),[24*s,12*s],'#6a4a30') for q in(-1,1)];g=np.random.RandomState(int(X)%97)
    for k in range(230):a=g.uniform(0,2*pi);r=np.sqrt(g.uniform(0,1));lv(D,X+190*s*r*np.cos(a),Y-400*s+165*s*r*np.sin(a),g.uniform(0,2*pi),60*s,c[k%3],.30)
    for k in range(9):a=k*2.4;r=.3+.07*k;D.ellipse([X+190*s*r*np.cos(a)-13*s,Y-400*s+165*s*r*np.sin(a)-13*s,X+190*s*r*np.cos(a)+13*s,Y-400*s+165*s*r*np.sin(a)+13*s],fill=hx('#d9803a'))
def horse(D,X,Y,s,q,c='#efe6d2',horn=True):   # a white horse, walking; with a horn it is a unicorn
    p=lambda u,v:(X+q*u*s,Y+v*s);sh='#cbbf a6'.replace(' ','')
    for P,cc in(([p(-120,-120),p(-140,-40),p(-112,60),p(-128,150),p(-120,196)],sh),([p(96,-120),p(120,-20),p(96,70),p(112,150),p(118,196)],sh)):stroke(D,sm(P),[70*s,40*s,24*s,20*s,30*s],cc)
    stroke(D,sm([p(-170,-190),p(-232,-150),p(-240,-60),p(-214,20)]),[22*s,40*s,34*s,6*s],'#dcc9a0');blob(D,[p(-176,-196),p(-90,-226),p(20,-206),p(112,-236),p(156,-170),p(126,-96),p(30,-76),p(-80,-70),p(-170,-96)],c)
    for P in([p(-140,-120),p(-172,-40),p(-140,60),p(-160,150),p(-150,200)],[p(120,-130),p(150,-50),p(176,30),p(150,84),p(146,110)]):stroke(D,sm(P),[78*s,44*s,25*s,21*s,32*s],c)
    stroke(D,sm([p(112,-176),p(158,-256),p(186,-336)]),[112*s,78*s,58*s],c);stroke(D,sm([p(180,-340),p(232,-306),p(262,-272)]),[64*s,48*s,34*s],c);[blob(D,[p(170+k,-356),p(160+k,-404),p(188+k,-366)],c,3) for k in(0,22)]
    [stroke(D,sm([p(166-10*k,-366+30*k),p(130-12*k,-340+32*k),p(118-10*k,-296+32*k)]),[18*s,16*s,5*s],'#dcc9a0') for k in range(7)];D.ellipse([p(212,-326)[0]-6*s,p(212,-326)[1]-6*s,p(212,-326)[0]+6*s,p(212,-326)[1]+6*s],fill=hx('#2f2a26'));stroke(D,[p(200,-352),p(262,-484)],[17*s,10*s,3*s],'#e2b64e') if horn else None
    for u,v in((-150,204),(-118,200),(120,200),(146,114)):D.ellipse([p(u,v)[0]-17*s,p(u,v)[1]-9*s,p(u,v)[0]+17*s,p(u,v)[1]+11*s],fill=hx('#6a5a48'))
    stroke(D,sm([p(132,-262),p(160,-236),p(196,-250)]),[14*s,14*s],'#b5422e');D.ellipse([p(164,-238)[0]-11*s,p(164,-238)[1]-8*s,p(164,-238)[0]+11*s,p(164,-238)[1]+16*s],fill=hx('#e2b64e'))
def bord(D,W,H,c1,c2,w=70):
    D.rectangle([0,0,W-1,H-1],outline=hx(c1),width=w);[D.rectangle([o,o,W-1-o,H-1-o],outline=hx(c2),width=6) for o in(8,w-8)]
    for L_,f in((W,lambda t:(t,w/2)),(W,lambda t:(t,H-w/2)),(H,lambda t:(w/2,t)),(H,lambda t:(W-w/2,t))):
        for k in range(1,int(L_/86)):X,Y=f(k*L_/int(L_/86));star(D,X,Y,19,c2,4,.4) if k%2 else D.ellipse([X-9,Y-9,X+9,Y+9],fill=hx(c2))
W_,H_=1500,1150;im=Image.new('RGB',(W_,H_),hx('#23424a'));D=ImageDraw.Draw(im);blob(D,[(0,760),(300,700),(700,740),(1100,690),(1500,750),(1500,1150),(700,1160),(0,1150)],'#2f5748');floss(D,80,90,1420,1070,210);[oak(D,X,Y,s) for X,Y,s in((230,800,1.02),(1270,790,1.02),(760,560,.72))];horse(D,740,846,1.12,1);[star(D,X,Y,20,'#e2b64e',6,.42) for X,Y in((460,170),(1030,190),(520,330),(1010,350))]
def hare(X,Y,s,q):p=lambda u,v:(X+q*u*s,Y+v*s);[stroke(D,sm([p(48,-96),p(40+k,-150),p(26+k,-196)]),[20*s,20*s,5*s],'#c9a676') for k in(0,22)];blob(D,[p(-86,0),p(-92,-54),p(-30,-92),p(26,-84),p(60,-112),p(98,-92),p(92,-60),p(52,-40),p(56,0)],'#c9a676');D.ellipse([p(74,-90)[0]-5,p(74,-90)[1]-5,p(74,-90)[0]+5,p(74,-90)[1]+5],fill=hx('#2f2a26'));D.ellipse([p(-104,-28)[0]-15*s,p(-104,-28)[1]-15*s,p(-104,-28)[0]+15*s,p(-104,-28)[1]+15*s],fill=hx('#efe6d2'))
hare(330,1040,.8,1);hare(1180,1040,.8,-1);bord(D,W_,H_,'#8c2f2a','#e0b558');picz('cstap',cloth(im),1200,920)
def dragon(D,X,Y,s,c='#5f8f57',b='#d9c078',w='#a5482f'):   # curled up asleep, one wing over its back
    p=lambda a,r,dx=0,dy=0:(X+(r*np.cos(a)+dx)*s,Y+(r*np.sin(a)*.86+dy)*s);A=np.linspace(-.3,5.75,60);R_=np.linspace(196,232,60);stroke(D,[p(a,r) for a,r in zip(A,R_)],[8*s,40*s,78*s,120*s,150*s,146*s,120*s,78*s,62*s],c);[lv(D,*p(a,np.interp(a,A,R_)+np.interp(a,A,[8+k*0 for k in range(60)])+np.interp(a,[-.3,1.5,3.2,5,5.75],[14,40,72,54,28])),a,38*s,w,.36) for a in np.arange(.1,5.6,.21)]
    [stroke(D,[p(a,np.interp(a,A,R_)-np.interp(a,[-.3,1.5,3.2,5,5.75],[4,24,60,44,22])),p(a+.05,np.interp(a,A,R_)-np.interp(a,[-.3,1.5,3.2,5,5.75],[2,6,20,14,8]))],[10*s,10*s],b) for a in np.arange(1.2,5.4,.13)]
    hx_,hy=p(5.95,176);blob(D,[(hx_-74*s,hy-40*s),(hx_-20*s,hy-62*s),(hx_+36*s,hy-40*s),(hx_+48*s,hy+10*s),(hx_+20*s,hy+84*s),(hx_-14*s,hy+104*s),(hx_-46*s,hy+76*s),(hx_-70*s,hy+16*s)],c);[blob(D,[(hx_+q*30*s-10*s,hy-46*s),(hx_+q*56*s,hy-128*s),(hx_+q*30*s+16*s,hy-40*s)],b,4) for q in(-1,1)];[stroke(D,sm([(hx_+q*34*s-16*s-6*s,hy+10*s),(hx_+q*34*s-6*s,hy+20*s),(hx_+q*34*s+14*s-6*s,hy+10*s)]),6*s,'#2c3a28') for q in(-1,1)];[D.ellipse([hx_-14*s+q*13*s-5*s,hy+78*s-5*s,hx_-14*s+q*13*s+5*s,hy+78*s+5*s],fill=hx('#2c3a28')) for q in(-1,1)]
    tip=[p(3.0,120,-40,-210),p(3.4,250,-70,-120),p(2.9,300,-30,-20),p(2.5,290,-20,30)];base=p(3.9,150);blob(D,[base,tip[0],p(3.2,170,-90,-150),tip[1],p(3.1,240,-20,-60),tip[2],p(2.8,220,0,-20),tip[3],p(2.6,140,20,-30)],w,4);[stroke(D,[base,q],[13*s,6*s],b) for q in tip]
W_,H_=1000,1300;im=Image.new('RGB',(W_,H_),hx('#1f2f5c'));D=ImageDraw.Draw(im);D.ellipse([620,130,850,360],fill=hx('#f0dca0'));D.ellipse([570,110,790,330],fill=hx('#1f2f5c'));g=np.random.RandomState(3)
for k in range(60):X,Y=g.uniform(90,910),g.uniform(90,760);star(D,X,Y,g.uniform(8,24),'#e2b64e',6 if k%3 else 4,.4) if (X-700)**2+(Y-245)**2>180**2 else None
blob(D,[(0,900),(180,800),(420,870),(700,780),(1000,860),(1000,1300),(0,1300)],'#2f5a4c');[D.rectangle([X,Y,X+w,870],fill=hx(c)) for X,Y,w,c in((150,560,90,'#8b7f78'),(240,640,120,'#7d726c'),(360,500,74,'#93867e'))];[D.polygon([(X-14,Y),(X+w+14,Y),(X+w/2,Y-130)],fill=hx('#a5402c')) for X,Y,w in((150,560,90),(360,500,74))];[D.rectangle([X,Y,X+18,Y+34],fill=hx('#f0cf7a')) for X,Y in((186,610),(290,700),(388,560),(388,660),(186,720))];blob(D,[(0,930),(240,880),(560,930),(1000,880),(1000,1300),(0,1300)],'#2f5a4c')
floss(D,80,960,920,1220,60,5);dragon(D,540,985,.98);bord(D,W_,H_,'#7c2a2c','#e0b558');picz('csdrg',cloth(im),860,1118)
def panel(bg,f,name,W_=700,H_=1000,o='#e0b558'):
    global im,D
    im=Image.new('RGB',(W_,H_),hx(bg));D=ImageDraw.Draw(im);f();[D.rectangle([k,k,W_-1-k,H_-1-k],outline=hx(o),width=w) for k,w in((14,12),(36,4))];A=np.asarray(im,float);picz(name,Image.fromarray(np.clip(A*(1+.03*gf(R.normal(0,1,A.shape[:2]),3)[...,None]*3),0,255).astype('u1')),W_*3//4,H_*3//4)
def pbird():   # a bird on a fruiting branch, on gold
    stroke(D,sm([(350,960),(330,760),(390,560),(320,360),(360,150)]),[26,20,14,8],'#5b3a26')
    for k,(X,Y,a) in enumerate(((330,780,.2),(340,740,2.9),(385,600,-.3),(385,560,3.4),(330,400,.1),(325,380,2.8),(350,240,-.5),(345,220,3.6),(360,160,-1.5))):
        for d in(0,.7,-.7):lv(D,X,Y,a+d,130,('#3f6b45','#5a8650')[k%2],.26)
        k%2==0 and D.ellipse([X+120*np.cos(a)-30,Y+120*np.sin(a)-6,X+120*np.cos(a)+30,Y+120*np.sin(a)+54],fill=hx('#b5402c'))
    blob(D,[(170,560),(230,600),(330,560),(420,470),(440,410),(500,390),(520,430),(490,470),(480,560),(420,650),(330,680),(240,650),(110,700),(140,640)],'#2f5c94');blob(D,[(250,590),(340,560),(410,560),(380,630),(290,650)],'#1f3f70');blob(D,[(470,500),(490,560),(430,640),(370,665),(430,580)],'#d98a3a');D.polygon([(518,410),(570,426),(516,442)],fill=hx('#3a2a1c'));D.ellipse([474,408,492,426],fill=hx('#f3ecd9'));D.ellipse([479,413,488,422],fill=hx('#1c1c1c'));[stroke(D,[(X,665),(X+6,716)],8,'#3a2a1c') for X in(350,390)]
def plily():   # a tall lily on green
    stroke(D,[(350,960),(350,300)],[18,12],'#e0b558');[lv(D,350,Y,a,250,c,.22) for Y,a,c in((900,-.7,'#7fa05c'),(900,-2.44,'#7fa05c'),(700,-.6,'#95b26a'),(700,-2.54,'#95b26a'),(500,-.75,'#7fa05c'),(500,-2.39,'#7fa05c'))]
    for X,Y,s in((350,240,1.),(200,400,.62),(500,400,.62)):[lv(D,X,Y+70*s,-pi/2+q*.62,210*s,'#f1e8d0',.26) for q in(-1.5,1.5,-.75,.75,0)];[stroke(D,[(X,Y+50*s),(X+q*34*s,Y-60*s)],[5,10],'#d98a3a') for q in(-1,0,1)]
panel('#d9b45a',pbird,'csbrd',o='#7c2a2c');panel('#234a3c',plily,'csllb')
W_,H_=1400,1000;im=Image.new('RGB',(W_,H_),hx('#dfcb9e'));D=ImageDraw.Draw(im)   # a map of an island that never was
g=np.random.RandomState(8);a=np.linspace(0,2*pi,30)[:-1];rr=1+.16*np.sin(3*a+1)+.10*np.sin(5*a)+.07*g.normal(size=29);isl=[(700+430*r*np.cos(t),520+300*r*np.sin(t)) for r,t in zip(rr,a)]
for k,c in((1.13,'#cdbd92'),(1.08,'#c2b590'),(1.035,'#b3ab8c')):blob(D,[(700+(X-700)*k,520+(Y-520)*k) for X,Y in isl],c)
blob(D,isl,'#c9b877');D.line([tuple(p) for p in sm([*isl,isl[0]])],fill=hx('#6a4a2c'),width=5);[(D.polygon([(X-44,Y+34),(X,Y-46),(X+44,Y+34)],fill=hx('#a89064'),outline=hx('#6a4a2c')),D.polygon([(X,Y-46),(X+44,Y+34),(X+8,Y+34)],fill=hx('#7d6844'))) for X,Y in((560,370),(620,340),(690,372),(760,350),(640,410))]
for X,Y in((860,560),(900,590),(840,610),(930,540),(890,640),(960,600),(520,600),(480,630),(545,640)):D.ellipse([X-22,Y-30,X+22,Y+12],fill=hx('#6d7d44'));D.rectangle([X-4,Y+10,X+4,Y+28],fill=hx('#6a4a2c'))
stroke(D,sm([(690,420),(720,500),(680,570),(730,640),(700,760)]),[6,10,16,24],'#7f9a9a');[D.rectangle([X,Y,X+w,Y+h],fill=hx('#8c3f2a')) for X,Y,w,h in((770,440,22,60),(792,460,50,40),(842,430,22,70))];[D.polygon([(X-5,Y),(X+27,Y),(X+11,Y-34)],fill=hx('#6a2f20')) for X,Y in((770,440),(842,430))]
[D.ellipse([X-5,Y-5,X+5,Y+5],fill=hx('#a5402c')) for X,Y in sm([(410,560),(480,520),(560,540),(640,600),(760,560),(800,520)],3)];[stroke(D,[(400-22,560-22),(400+22,560+22)],9,'#a5402c'),stroke(D,[(400+22,560-22),(400-22,560+22)],9,'#a5402c')];star(D,1230,190,96,'#8c3f2a',4,.24);star(D,1230,190,60,'#6a4a2c',4,.3,pi/4);D.ellipse([1214,174,1246,206],fill=hx('#dfcb9e'))
blob(D,[(150,820),(180,860),(300,860),(330,816)],'#6a4a2c');stroke(D,[(240,830),(240,690)],8,'#6a4a2c');D.polygon([(248,700),(248,806),(330,790)],fill=hx('#efe6cc'));D.polygon([(232,716),(232,800),(168,786)],fill=hx('#efe6cc'));stroke(D,sm([(1040,860),(1080,810),(1120,860),(1160,812),(1200,860),(1240,820),(1280,850)]),[8,30,34,30,34,26,8],'#5d7a5c');[D.rectangle([o,o,W_-1-o,H_-1-o],outline=hx('#6a4a2c'),width=w) for o,w in((16,10),(38,3))]
A=np.asarray(im,float);A=A*(1+.05*gf(R.normal(0,1,A.shape[:2]),30)[...,None]*30+.02*R.normal(0,1,A.shape[:2])[...,None]);picz('csmap',Image.fromarray(np.clip(A,0,255).astype('u1')),980,700)
im,D=rug('#22396e')
for o,c,w in((0,'#7c2a2c',130),(130,'#e0b558',14),(170,'#e0b558',6)):D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w)
for L_,f in((2400,lambda t:(t,65)),(2400,lambda t:(t,1535)),(1600,lambda t:(65,t)),(1600,lambda t:(2335,t))):[star(D,*f(k*L_/int(L_/133)),40,'#e0b558',4,.36) for k in range(0,int(L_/133)+1)]
star(D,1200,800,560,'#e0b558',8,.62,pi/8);star(D,1200,800,500,'#7c2a2c',8,.62,pi/8);star(D,1200,800,340,'#e8d6a8',8,.55);star(D,1200,800,250,'#2f5a4c',8,.55);D.ellipse([1110,710,1290,890],fill=hx('#e0b558'))
for X in(330,2070):
    for Y in(340,800,1260):star(D,X,Y,104 if Y!=800 else 140,'#e0b558',6,.44);star(D,X,Y,50,'#7c2a2c',6,.44)
for X in(760,1640):
    for Y in(270,1330):star(D,X,Y,74,'#e8d6a8',6,.42)
picz('rugcs',wool(im),1152,768)
im,D=rug('#e6d3a2');[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#2f5a4c',110),(110,'#a5482f',18),(150,'#2f5a4c',6))]
for L_,f in((2400,lambda t:(t,55)),(2400,lambda t:(t,1545)),(1600,lambda t:(55,t)),(1600,lambda t:(2345,t))):
    for k in range(0,int(L_/114)+1):X,Y=f(k*L_/int(L_/114));[lv(D,X,Y,q,46,'#d9c078',.3) for q in(-.8,2.34)]
dragon(D,1200,860,1.75,'#4f8a5a','#e0b558','#b5492f')
for X,Y in((330,330),(330,1270),(2070,330),(2070,1270),(420,800),(1990,800)):[lv(D,X,Y,a,104,'#a5482f' if k%2 else '#2f5a4c',.30) for k,a in enumerate(np.arange(8)*pi/4)];D.ellipse([X-24,Y-24,X+24,Y+24],fill=hx('#e0b558'))
picz('rugdg',wool(im),1152,768)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
