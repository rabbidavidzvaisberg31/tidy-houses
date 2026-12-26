"""For the Paris apartment house of 1868, own designs: silk with big leaves, stripes with small roses, balloons over rooftops, white stone floor with small black squares, patterned cement tiles, cream building stone; two rugs, three posters without words, three paintings, two flower panels -> site/mats, finishes.json"""
_v5=open('mats25.py').read().split('\n');i_=[k for k,l in enumerate(_v5) if l.startswith('# ---------- gold stars')][0];exec('\n'.join(_v5[1:i_]).replace("'starc','blokp','swanp','lozcs','enctl','rubst'","'silkp','rostr','ballo','cabsq','ciment','parst'"))
_t=open('mats22.py').read().split('\n');k=[i for i,l in enumerate(_t) if l.startswith('def rug(c)')][0];exec('\n'.join(_t[k:k+3]))
_z=[l for l in _v5 if l.startswith('def cloth')][0];exec(_z);R=np.random.RandomState(68)
def rosy(D,X,Y,r,c=('#b5445a','#d0707f','#e59aa2'),lf=None,a0=0):   # a full rose from rings of petals
    if lf:[lv(D,X+r*.7*np.cos(a),Y+r*.7*np.sin(a),a,r*1.5,lf,.30) for a in(a0,a0+2.2,a0+4.1)]
    for q,n,cc in((1.,6,c[0]),(.72,5,c[1]),(.44,4,c[2])):
        for i in range(n):a=a0+q*3+i*2*pi/n;X1,Y1=X+r*q*.55*np.cos(a),Y+r*q*.55*np.sin(a);s=r*q*.62;D.ellipse([X1-s,Y1-s,X1+s,Y1+s],fill=hx(cc),outline=hx(c[0]),width=max(1,int(r*.05)))
    D.ellipse([X-r*.16,Y-r*.16,X+r*.16,Y+r*.16],fill=hx(c[0]))
# ---------- silk: a great leaf and pomegranate in two tones
new('#e6dfcf');T2='#cbbfa6';T3='#bbad90'
def pome(X,Y,s):
    for q in(-1,1):
        stroke(D,sm([(X,Y+330*s),(X+q*170*s,Y+190*s),(X+q*210*s,Y-10*s),(X+q*120*s,Y-190*s),(X,Y-330*s)]),[10*s,22*s,30*s,20*s,6*s],T2)
        for t,(u,v) in zip((-.6,-.1,.5,1.0),((185,150),(212,20),(178,-110),(96,-220))):[lv(D,X+q*u*s,Y+v*s,(-pi/2+t*q*.2)+k*q,120*s,T2,.30) for k in(.9,-1.1)]
    [lv(D,X,Y+150*s,-pi/2+k*.42,300*s,T2 if k%2 else T3,.24) for k in(-3,3,-2,2,-1,1,0)]
    D.ellipse([X-74*s,Y-60*s,X+74*s,Y+110*s],fill=hx(T3));[D.line([(X-70*s+k*28*s,Y-20*s),(X-70*s+k*28*s+34*s,Y+70*s)],fill=hx('#e6dfcf'),width=max(2,int(5*s))) for k in range(5)];[lv(D,X,Y-50*s,-pi/2+k*.35,100*s,T3,.25) for k in(-1,0,1)]
for X,Y in((400,800),(1200,0),(1200,1600)):al(lambda ox,oy:pome(X+ox,Y+oy,1.22)) if Y<1600 else None
for X,Y in((400,0),(1200,800)):al(lambda ox,oy:[lv(D,X+ox,Y+oy,a,150,T2,.32) for a in np.arange(6)*pi/3+pi/6]+[D.ellipse([X+ox-34,Y+oy-34,X+ox+34,Y+oy+34],fill=hx(T3))])
A=pic(im);th=(np.add.outer(np.arange(Zq),np.arange(Zq)*0)//2%2*2-1)*.012;ton=np.clip((.88-A[...,0])*5,0,1);save('silkp','Silk with great leaves','Wallpaper',np.clip(A*(1+th)[...,None],0,1),flatn,.58-.16*ton+nz(3,.02),1.25,['#8f2f40','#3f7a5c','#4c679c','#c99a3c','#ffffff'],.4,ks=.4)
# ---------- satin stripes with small roses
new('#e9e2d0')
for k in range(4):D.rectangle([k*400+200,0,k*400+399,Z],fill=hx('#cdd6c6'));[D.rectangle([k*400+q,0,k*400+q+7,Z],fill=hx('#b99a57')) for q in(186,206,388,8)]
for k in range(4):
    for j in range(4):X,Y=k*400+97,j*400+(200 if k%2 else 0)+60;al(lambda ox,oy:[stroke(D,sm([(X+ox-46,Y+oy+116),(X+ox-10,Y+oy+50),(X+ox,Y+oy)]),[5,8,6],'#6f8a5a'),lv(D,X+ox-22,Y+oy+72,-.4,62,'#6f8a5a',.3),lv(D,X+ox-26,Y+oy+76,2.7,58,'#86a06c',.3),rosy(D,X+ox,Y+oy,34)])
save('rostr','Satin stripes with small roses','Wallpaper',np.clip(pic(im),0,1),flatn,.62+nz(3,.02),1.05,['#ffffff','#f3d3cf','#cfdcf0','#e8dcae'],.4,ks=.35)
# ---------- balloons over rooftops, one blue on cream
new('#ece4d2');Bl='#3f5f86';B2='#7d96b4'
def balloon(X,Y,s,k):
    D.ellipse([X-92*s,Y-112*s,X+92*s,Y+84*s],fill=hx(B2 if k else '#ece4d2'),outline=hx(Bl),width=int(7*s));[D.ellipse([X-w*s,Y-112*s,X+w*s,Y+84*s],outline=hx(Bl),width=int(5*s)) for w in(56,20)];D.polygon([(X-60*s,Y+56*s),(X+60*s,Y+56*s),(X+22*s,Y+120*s),(X-22*s,Y+120*s)],fill=hx(B2 if k else '#ece4d2'),outline=hx(Bl));[D.arc([X-92*s+j*46*s,Y-26*s,X-46*s+j*46*s,Y+24*s],0,180,fill=hx(Bl),width=int(6*s)) for j in range(4)]
    [D.line([(X+q*20*s,Y+120*s),(X+q*16*s,Y+160*s)],fill=hx(Bl),width=max(2,int(4*s))) for q in(-1,1)];D.rectangle([X-22*s,Y+160*s,X+22*s,Y+192*s],fill=hx(Bl))
def roofs(X,Y,s):
    for u,w,h in((-250,120,120),(-130,150,170),(20,110,130),(130,130,190)):
        x0,y0=X+u*s,Y-h*s;D.rectangle([x0,y0,x0+w*s,Y],fill=hx('#ece4d2'),outline=hx(Bl),width=int(5*s));D.polygon([(x0-8*s,y0),(x0+w*s+8*s,y0),(x0+w*s-16*s,y0-66*s),(x0+16*s,y0-66*s)],fill=hx(B2),outline=hx(Bl));[D.rectangle([x0+(18+j*36)*s,y0+(22+i*46)*s,x0+(34+j*36)*s,y0+(50+i*46)*s],fill=hx(Bl)) for j in range(int((w-10)//36)) for i in range(int((h-16)//46))];[D.rectangle([x0+(26+j*20)*s,y0-98*s,x0+(36+j*20)*s,y0-62*s],fill=hx(Bl)) for j in range(3)]
    [lv(D,X+u*s,Y+4*s,-pi/2+k*.4,70*s,B2,.3) for u in(-268,-10,276) for k in(-2,-1,0,1,2)]
def cloud(X,Y,s):stroke(D,sm([(X-110*s,Y),(X-50*s,Y-24*s),(X+10*s,Y-6*s),(X+70*s,Y-28*s),(X+120*s,Y)]),[6*s,13*s,8*s,13*s,5*s],B2);stroke(D,[(X-80*s,Y+24*s),(X+80*s,Y+24*s)],[4*s,9*s,4*s],B2)
for X,Y,f in((400,420,1),(1200,1220,0)):al(lambda ox,oy:balloon(X+ox,Y+oy,1.25,f))
for X,Y in((1200,560),(400,1360)):al(lambda ox,oy:roofs(X+ox,Y+oy,1.05))
for X,Y in((800,170),(60,900),(800,990),(1560,130)):al(lambda ox,oy:cloud(X+ox,Y+oy,1.))
save('ballo','Balloons over rooftops','Wallpaper',np.clip(pic(im),0,1),flatn,.88+nz(3,.02),1.35,['#ffffff','#f3c9b8','#cfe3c4','#e6d29a'],.4,ks=.2)
# ---------- white stone floor with small black squares at the corners
n=4;fx=(x*n)%1;fy=(y*n)%1;dx_=np.minimum(fx,1-fx);dy_=np.minimum(fy,1-fy);dm=dx_+dy_;bk=dm<.17;gt=(np.abs(dm-.17)<.010)|(((dx_<.007)|(dy_<.007))&~bk);v=np.abs(nz(1.,1.,(7,7)));vn=np.clip(1-v*6,0,1)**2*.10;cl=nz(1.,1.,(12,12))*.015;A=np.stack([.86-vn+cl,.845-vn+cl,.81-vn*.9+cl],-1);A=np.where(bk[...,None],np.stack([.075+vn*.6,.078+vn*.6,.085+vn*.6],-1),A);A=np.where(gt[...,None],np.array([.62,.60,.56]),A)
save('cabsq','White stone with black corners','Stone',np.clip(A,0,1),gf(np.where(gt,-1.2,0.),.9,mode='wrap'),np.where(gt,.7,.20)+.02*nz(1.,1.,(30,30)),1.35,['#ffffff','#e8dcc4','#d3dcd2','#e4cfc4'],1.2,ks=.5)
# ---------- cement tiles: four make a flower in a ring
n=4;c=Z//n;new('#d9d0bc');P1,P2,P3='#3f5a6b','#b5603f','#8a9a86'
for i in range(n+1):
    for j in range(n+1):
        X,Y=i*c,j*c
        if (i+j)%2==0:[D.ellipse([X-r,Y-r,X+r,Y+r],fill=hx(q)) for r,q in((300,P1),(268,'#d9d0bc'),(236,P3))];[lv(D,X,Y,a,216,'#d9d0bc',.27) for a in np.arange(8)*pi/4];[lv(D,X,Y,a,150,P2,.24) for a in np.arange(8)*pi/4];D.ellipse([X-32,Y-32,X+32,Y+32],fill=hx(P1))
        else:[D.polygon([(X+r*np.cos(a),Y+r*np.sin(a)) for a in np.arange(4)*pi/2],fill=hx(q)) for r,q in((150,P2),(112,'#d9d0bc'),(72,P1))]
fx=(x*n)%1;fy=(y*n)%1;gt=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))<.007;A=pic(im)*(1+.045*nz(1.,1.,(26,26)))[...,None];A=np.where(gt[...,None],np.array([.52,.49,.44]),A);save('ciment','Flowered cement tiles','Tile',np.clip(A,0,1),gf(np.where(gt,-1.2,0.),.9,mode='wrap'),np.where(gt,.85,.55)+.03*nz(1.,1.,(30,30)),.85,['#ffffff','#e8c8b8','#c8d8e4','#d4dcc0'],1.4,ks=.35)
# ---------- cream building stone in even courses
m_=6;yy=(y*m_)%1;r=np.floor(y*m_);u=(x*2+np.where(r%2==0,0,.5))%2;fx=u%1;dy_=np.minimum(yy,1-yy)/m_;dx_=np.minimum(fx,1-fx)/2;j=np.minimum(dx_,dy_);id_=(r*7+np.floor(u)*3).astype(int)%11;tn=np.array([1,.97,1.02,.95,1.03,.985,1.01,.96,1.0,1.025,.975])[id_];b1=nz(1.,1.,(8,8));b2=nz(1.,1.,(40,40));q=np.clip((j-.0022)/.0040,0,1);st=(tn*(1+.013*b1+.022*b2))[...,None]*np.array([.80,.745,.640]);A=st*q[...,None]+np.array([.60,.55,.46])*(1-q)[...,None];pt_=np.clip(nz(1.,1.,(70,70))-1.7,0,1);A=A*(1-.03*pt_)[...,None]
save('parst','Cream building stone','Outside',np.clip(A,0,1),gf(q*1.4+b2*.05-pt_*.3,.8,mode='wrap'),.90+.02*b1,2.3,['#ffffff','#ece4d8','#dcdad4','#f0dcc0'],1.6,ks=.2)
# ---------- pictures
def oil(im,s=7,b=1.6):   # soft brush marks
    im=im.filter(ImageFilter.GaussianBlur(b)).filter(ImageFilter.ModeFilter(9));A=np.asarray(im,float);h,w=A.shape[:2];q=gf(R.normal(0,1,(h,w)),(2,7))*9+gf(R.normal(0,1,(h,w)),(8,3))*12;return Image.fromarray(np.clip(A+q[...,None]*s,0,255).astype('u1'))
def grad(W,H,cs):t=np.linspace(0,1,H);k=np.linspace(0,1,len(cs));C=np.array([hx(c) for c in cs],float);return Image.fromarray(np.repeat(np.stack([np.interp(t,k,C[:,i]) for i in range(3)],-1)[:,None],W,1).astype('u1'))
W_,H_=1500,1050;im=grad(W_,H_,['#5a6f9a','#c79aa0','#f0b983','#e9a06a']);D=ImageDraw.Draw(im);g=np.random.RandomState(5)   # rooftops at dusk
D.ellipse([1040,330,1150,440],fill=hx('#f8dba0'));[stroke(D,sm([(X,Y),(X+120,Y-16),(X+300,Y+6),(X+430,Y-8)]),[8,30,24,6],c) for X,Y,c in((120,180,'#d9a6a2'),(560,120,'#8f8fb0'),(900,240,'#efc39a'),(300,300,'#e8b391'))]
for lay,(yb,c,rc) in enumerate(((560,'#a98a92','#7f7690'),(700,'#b99a86','#65688a'),(860,'#c9ad8a','#4c5676'))):
    X=-40
    while X<1500:
        w=g.randint(110,220);h=g.randint(0,110);y0=yb-h;D.rectangle([X,y0,X+w,H_],fill=hx(c));D.polygon([(X-8,y0),(X+w+8,y0),(X+w-22,y0-90),(X+22,y0-90)],fill=hx(rc));D.rectangle([X-10,y0-6,X+w+10,y0+4],fill=hx('#8a6f62'))
        for k in range(int(w//62)):x0=X+22+k*62;D.rectangle([x0,y0-62,x0+26,y0-18],fill=hx('#e9c17e' if g.rand()<.45 else '#3f4766'));[D.rectangle([x0,y0+26+i*92,x0+28,y0+80+i*92],fill=hx('#f3cf85' if g.rand()<.35 else '#5a5670')) for i in range(6)]
        x0=X+g.randint(20,max(21,w-60));D.rectangle([x0,y0-150,x0+44,y0-80],fill=hx('#a5806c'));[D.rectangle([x0+4+k*13,y0-176,x0+12+k*13,y0-148],fill=hx('#a8522f')) for k in range(3)];X+=w+2
picz('proof',oil(im),1100,770)
W_,H_=1050,1400;im=grad(W_,H_,['#7f8ea0','#a9b2b8','#c0b8ae','#86807e','#5a5a62']);D=ImageDraw.Draw(im)   # a wet boulevard and one red umbrella
for s in(-1,1):
    for k in range(6):
        x0=W_/2+s*(120+k*78+k*k*7);x1=W_/2+s*(120+(k+1)*78+(k+1)**2*7);y0=520-k*62;D.polygon([(x0,y0+20),(x1,y0-44),(x1,860+k*16),(x0,850+k*10)],fill=hx(('#a39a92','#b3a898','#9a918c')[k%3]));D.polygon([(x0,y0+20),(x1,y0-44),(x1-s*8,y0-120),(x0+s*8,y0-50)],fill=hx('#5f6878'));[D.rectangle([min(x0,x1)+18+j*30,y0+60+i*80,min(x0,x1)+32+j*30,y0+108+i*80],fill=hx('#f0cf90' if g.rand()<.4 else '#5c5f6c')) for i in range(4) for j in range(2)]
D.polygon([(W_/2-120,850),(W_/2+120,850),(W_+100,H_),(-100,H_)],fill=hx('#6f7078'));[D.line([(W_/2+q*60,860),(W_/2+q*560,H_)],fill=hx('#9a9ca4'),width=7) for q in(-1,1)]
for k in range(120):X,Y=g.uniform(0,W_),g.uniform(880,H_);D.line([(X,Y),(X,Y+g.uniform(20,90))],fill=hx(('#8c8f9a','#c9ad84','#5f606a','#a2a4ac')[g.randint(4)]),width=6)
def brol(X,Y,s,c):D.pieslice([X-92*s,Y-92*s,X+92*s,Y+70*s],180,360,fill=hx(c));D.line([(X,Y-20*s),(X+4*s,Y+90*s)],fill=hx('#2a2a30'),width=max(3,int(6*s)));blob(D,[(X-34*s,Y+20*s),(X+30*s,Y+20*s),(X+46*s,Y+200*s),(X+62*s,Y+300*s),(X-58*s,Y+300*s),(X-42*s,Y+160*s)],'#2d2f3a');stroke(D,[(X,Y+305*s),(X,Y+420*s)],[60*s,40*s,10*s],'#55565f')
[brol(X,Y,s,c) for X,Y,s,c in((520,790,.24,'#3a3c48'),(610,800,.28,'#474a58'),(420,815,.34,'#33353f'),(770,860,.55,'#3d4252'),(250,880,.62,'#2f313c'),(560,880,1.0,'#b8372e'))];[(D.line([(X,Y),(X,Y+h)],fill=hx('#2b2d34'),width=9),D.ellipse([X-20,Y-44,X+20,Y+4],fill=hx('#fbe3a4'))) for X,Y,h in((170,560,470),(900,560,470),(330,660,230),(735,660,230))]
picz('prain',oil(im),780,1040)
W_,H_=1200,1000;im=grad(W_,H_,['#3b4a44','#4a5a4e','#6a5a46']);D=ImageDraw.Draw(im)   # a flower stall
for k in range(8):D.polygon([(k*150,0),(k*150+150,0),(k*150+170,190),(k*150+20,190)],fill=hx('#e9dfc8' if k%2 else '#5c8a72'));D.pieslice([k*150+20,150,k*150+170,240],0,180,fill=hx('#e9dfc8' if k%2 else '#5c8a72'))
for r,(Y,s) in enumerate(((470,70),(660,86),(870,104))):
    D.rectangle([0,Y+s*.9,W_,Y+s*.9+22],fill=hx('#7a5a3c'))
    for k in range(7):
        X=k*182+60+(r%2)*70;D.polygon([(X-58,Y),(X+58,Y),(X+42,Y+s*.95),(X-42,Y+s*.95)],fill=hx(('#8d9aa0','#a5683f','#7b8a90')[(k+r)%3]));cc=((('#b5445a','#d0707f','#e59aa2'),('#d9a23a','#ecc262','#f6dd98'),('#7f6aa8','#9f8cc4','#c3b6dc'),('#e8e2d4','#f3efe4','#ffffff'),('#c85a34','#e07f50','#f0a878')))[(k*2+r)%5]
        [lv(D,X+g.uniform(-60,60),Y-g.uniform(0,40),g.uniform(-2.8,-.3),86,('#4c7a4a','#6a9858')[i%2],.24) for i in range(16)];[rosy(D,X+g.uniform(-62,62),Y-g.uniform(14,104),g.uniform(19,28),cc,None,g.uniform(0,6)) for i in range(15)]
picz('pstal',oil(im,5,1.1),920,767)
def panel(bg,f,name,W_=800,H_=1000,o='#cfa24a',bev=True):
    global im,D
    im=Image.new('RGB',(W_,H_),hx(bg));D=ImageDraw.Draw(im);f(W_,H_);bev and [D.rectangle([k,k,W_-1-k,H_-1-k],outline=hx(o),width=w) for k,w in((14,10),(34,4))];A=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),float);picz(name,Image.fromarray(np.clip(A+R.normal(0,2.4,A.shape[:2])[...,None],0,255).astype('u1')),W_*7//8,H_*7//8)
RO,YE,VI,WH=('#a83a50','#cc6678','#e8a0a8'),('#c98a2a','#e6b550','#f6dd98'),('#6f5a9c','#9480bc','#bfb2dc'),('#cfc6b4','#e9e3d6','#fdfaf2')
def bouq(W,H):   # a tied bunch of garden flowers on black
    X,Y=W/2,H*.47;[stroke(D,sm([(X+q*30,H*.90),(X-q*10,H*.72),(X+q*46,H*.55)]),[8,8,6],'#5f7f4a') for q in(-1.4,-.7,0,.7,1.4)];g=np.random.RandomState(8);[lv(D,X+150*np.cos(a),Y+170*np.sin(a),a+g.uniform(-.3,.3),150,('#4f7446','#7a9a58','#3d5f3c')[i%3],.24) for i,a in enumerate(np.linspace(0,2*pi,22)[:-1])]
    for dx,dy,r,c in((-110,-160,66,WH),(100,-190,70,YE),(-190,-20,62,VI),(180,-40,70,RO),(-100,120,66,YE),(110,120,64,WH),(0,-300,52,VI),(-10,190,50,RO),(0,-30,100,RO),(-210,-190,38,RO),(215,-200,40,WH),(-215,120,36,WH),(210,110,38,VI)):rosy(D,X+dx*.95,Y+dy,r,c,None,dx*.01)
    stroke(D,sm([(X-60,H*.745),(X,H*.76),(X+60,H*.745)]),34,'#7fa3c4');[stroke(D,sm([(X,H*.755),(X+q*90,H*.70),(X+q*110,H*.78),(X+q*16,H*.765)]),[10,20,16,8],'#7fa3c4') for q in(-1,1)];[stroke(D,sm([(X,H*.76),(X+q*40,H*.83),(X+q*86,H*.90)]),[16,20,24],'#7fa3c4') for q in(-1,1)]
panel('#17151a',bouq,'pbouq')
def cat(W,H):   # a black cat eyes a cup of chocolate
    D.rectangle([0,H*.70,W,H],fill=hx('#b5422e'));D.ellipse([W*.16,H*.10,W*.84,H*.10+W*.68],fill=hx('#f1cf7a'));B_='#1f1c22'
    blob(D,[(W*.36,H*.72),(W*.27,H*.56),(W*.32,H*.42),(W*.42,H*.34),(W*.55,H*.40),(W*.58,H*.56),(W*.55,H*.72)],B_);blob(D,[(W*.33,H*.34),(W*.33,H*.24),(W*.35,H*.165),(W*.41,H*.215),(W*.49,H*.215),(W*.55,H*.165),(W*.57,H*.24),(W*.57,H*.34),(W*.45,H*.40)],B_);stroke(D,sm([(W*.32,H*.68),(W*.17,H*.66),(W*.12,H*.52),(W*.20,H*.44)]),[44,38,30,14],B_)
    for q in(-1,1):X=W*.45+q*W*.055;D.ellipse([X-26,H*.268,X+26,H*.302],fill=hx('#dce07a'));D.ellipse([X-4,H*.266,X+18,H*.304],fill=hx(B_));[D.line([(W*.45+q*30,H*.322+k*8),(W*.45+q*170,H*.306+k*22)],fill=hx('#efe6d2'),width=3) for k in(0,1,2)]
    D.polygon([(W*.45-12,H*.312),(W*.45+12,H*.312),(W*.45,H*.326)],fill=hx('#d98a8a'));blob(D,[(W*.60,H*.60),(W*.86,H*.60),(W*.83,H*.70),(W*.77,H*.735),(W*.69,H*.735),(W*.63,H*.70)],'#f3ecd9');D.ellipse([W*.60,H*.585,W*.86,H*.618],fill=hx('#5b3222'));D.arc([W*.83,H*.615,W*.93,H*.69],-90,100,fill=hx('#f3ecd9'),width=16);D.ellipse([W*.54,H*.732,W*.92,H*.765],fill=hx('#e2d8bf'));[stroke(D,sm([(W*x_,H*.56),(W*x_-24,H*.50),(W*x_+20,H*.45),(W*x_,H*.40)]),[4,14,12,3],'#f8ecd0') for x_ in(.67,.75,.82)]
panel('#3f7a76',cat,'pcat',800,1120,'#f1e4c0')
def bike(W,H):   # a high bicycle racing the sun
    [D.polygon([(W*.5,H*.42),(W*.5+1300*np.cos(a),H*.42+1300*np.sin(a)),(W*.5+1300*np.cos(a+.13),H*.42+1300*np.sin(a+.13))],fill=hx('#efb857')) for a in np.arange(24)*2*pi/24];D.ellipse([W*.27,H*.255,W*.73,H*.255+W*.46],fill=hx('#f6dc9c'));blob(D,[(0,H*.80),(W*.3,H*.76),(W*.7,H*.80),(W,H*.75),(W,H),(0,H)],'#4c7a5a');K_='#26303c';X,Y,r=W*.56,H*.62,W*.255
    D.ellipse([X-r,Y-r,X+r,Y+r],outline=hx(K_),width=13);[D.line([(X,Y),(X+r*np.cos(a),Y+r*np.sin(a))],fill=hx(K_),width=3) for a in np.arange(20)*pi/10];x2,y2,r2=W*.215,Y+r-W*.085,W*.085;D.ellipse([x2-r2,y2-r2,x2+r2,y2+r2],outline=hx(K_),width=11);stroke(D,sm([(x2,y2),(W*.27,H*.60),(W*.38,H*.45),(X-6,Y-r-34)]),16,K_);D.line([(X,Y),(X-4,Y-r-50)],fill=hx(K_),width=15);stroke(D,[(X-44,Y-r-62),(X+56,Y-r-58)],13,K_)
    J='#b5422e';stroke(D,sm([(W*.45,H*.395),(W*.49,H*.31),(W*.535,H*.25)]),[74,82,66],J);stroke(D,sm([(W*.535,H*.262),(W*.62,H*.315),(W*.645,H*.352)]),[34,30,22],J);stroke(D,sm([(W*.45,H*.405),(W*.56,H*.45),(W*.60,H*.545),(W*.62,H*.555)]),[62,48,30,22],'#e9e1cc');stroke(D,sm([(W*.45,H*.41),(W*.50,H*.52),(W*.53,H*.655),(W*.56,H*.662)]),[62,46,28,22],'#d8ceb6');D.ellipse([W*.525,H*.155,W*.615,H*.232],fill=hx('#c08658'));D.rectangle([W*.515,H*.150,W*.635,H*.166],fill=hx(K_));D.rectangle([W*.535,H*.085,W*.61,H*.156],fill=hx(K_));stroke(D,sm([(W*.525,H*.245),(W*.42,H*.235),(W*.33,H*.262)]),[24,26,8],'#f3ecd9')
panel('#e79a3f',bike,'pbike',800,1120,'#26303c')
def ball(W,H):   # a striped balloon over a river
    for y0,y1,c in((0,.30,'#a9c7cf'),(.30,.52,'#c7d6cc'),(.52,.66,'#ecdcb4')):D.rectangle([0,H*y0,W,H*y1],fill=hx(c))
    [stroke(D,sm([(W*a-120,H*b),(W*a-30,H*b-26),(W*a+60,H*b),(W*a+150,H*b-10)]),[10,44,36,8],'#f6f0e2') for a,b in((.2,.16),(.82,.30),(.26,.46))];[D.rectangle([k*70,H*.63-h,k*70+68,H*.72],fill=hx(c)) for k,(h,c) in enumerate(((60,'#8f8a9a'),(90,'#a3929a'),(50,'#8f8a9a'),(110,'#7f8296'),(70,'#a3929a'),(40,'#8f8a9a'),(96,'#7f8296'),(64,'#a3929a'),(84,'#8f8a9a'),(50,'#7f8296'),(74,'#a3929a'),(60,'#8f8a9a')))];D.rectangle([0,H*.70,W,H],fill=hx('#5c8a96'));[stroke(D,[(X,Y),(X+w,Y)],[3,9,3],'#a9c7cf') for X,Y,w in((90,H*.78,200),(480,H*.81,240),(200,H*.88,260),(560,H*.93,160))]
    for k in range(3):x0=W*(.08+.29*k);D.pieslice([x0,H*.66,x0+W*.26,H*.80],180,360,fill=hx('#3f5f70'))
    D.rectangle([0,H*.645,W,H*.690],fill=hx('#d9c69a'));X,Y,r=W*.52,H*.29,W*.27
    for i,(w,c) in enumerate(((1,'#b5422e'),(.76,'#f3ead2'),(.50,'#b5422e'),(.22,'#f3ead2'))):D.ellipse([X-r*w,Y-r*1.12,X+r*w,Y+r*1.0],fill=hx(c));D.polygon([(X-r*w*.86,Y+r*.55),(X+r*w*.86,Y+r*.55),(X+34*w,Y+r*1.42),(X-34*w,Y+r*1.42)],fill=hx(c))
    [D.line([(X+q*34,Y+r*1.42),(X+q*26,Y+r*1.70)],fill=hx('#4a3422'),width=5) for q in(-1,0,1)];D.rectangle([X-36,Y+r*1.70,X+36,Y+r*1.96],fill=hx('#8a5a34'));[D.ellipse([X+q-13,Y+r*1.60,X+q+13,Y+r*1.60+28],fill=hx('#e5b48c')) for q in(-15,15)]
panel('#a9c7cf',ball,'pballn',800,1120,'#4a3422')
def garl(D,P,n,s,seed):   # a rope of leaves with roses along a line
    g=np.random.RandomState(seed);P=np.array(sm(P,16));l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for k in range(n*3):u=(k+.5)/(n*3)*l[-1];X,Y=np.interp(u,l,P[:,0]),np.interp(u,l,P[:,1]);lv(D,X,Y,g.uniform(0,2*pi),46*s,('#5f7f56','#86a06c','#48684a')[k%3],.3)
    for k in range(n):u=(k+.5)/n*l[-1];X,Y=np.interp(u,l,P[:,0]),np.interp(u,l,P[:,1]);rosy(D,X,Y,(30 if k%2 else 22)*s,(RO,WH,YE,RO,VI)[k%5],None,k)
im,D=rug('#e8dcc0');[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#6f8a94',150),(150,'#b08a48',14),(178,'#b08a48',5))]   # garlands on cream
for q in(-1,1):garl(D,[(1200-700,800+q*330),(1200,800+q*470),(1200+700,800+q*330)],15,1.5,3+q);garl(D,[(1200+q*830,800-330),(1200+q*930,800),(1200+q*830,800+330)],8,1.5,7+q)
D.ellipse([1200-400,800-270,1200+400,800+270],fill=hx('#a9bcc0'),outline=hx('#b08a48'),width=16);D.ellipse([1200-360,800-236,1200+360,800+236],outline=hx('#b08a48'),width=5)
for i,a in enumerate(np.linspace(0,2*pi,17)[:-1]):lv(D,1200+150*np.cos(a),800+100*np.sin(a),a,110,('#5f7f56','#86a06c')[i%2],.3)
[rosy(D,1200+dx,800+dy,r,c,None,dx) for dx,dy,r,c in((-130,-40,64,WH),(130,-46,66,YE),(-70,86,60,VI),(84,84,60,WH),(0,-96,54,VI),(0,6,88,RO))]
for X in(75,2325):
    for k in range(9):lv(D,X,130+k*168,pi/2,96,'#e8dcc0',.26);D.ellipse([X-14,100+k*168-14,X+14,100+k*168+14],fill=hx('#b08a48'))
for Y in(75,1525):
    for k in range(13):lv(D,140+k*168,Y,0,96,'#e8dcc0',.26);D.ellipse([110+k*168-14,Y-14,110+k*168+14,Y+14],fill=hx('#b08a48'))
picz('rugpg',wool(im),1152,768)
im,D=rug('#1f1d22');[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#7a2430',120),(120,'#c9a050',12))]   # roses strewn on black
g=np.random.RandomState(12);pts=[]
for _ in range(4000):
    p=(g.uniform(240,2160),g.uniform(240,1360))
    if all((p[0]-q[0])**2+(p[1]-q[1])**2>215**2 for q in pts):pts.append(p);r=g.uniform(46,70);rosy(D,*p,r,(RO,WH,RO,YE,VI)[len(pts)%5],('#5f7f56','#86a06c')[len(pts)%2],g.uniform(0,6))
for L_,f in((2400,lambda t:(t,60)),(2400,lambda t:(t,1540)),(1600,lambda t:(60,t)),(1600,lambda t:(2340,t))):[D.ellipse([f(k*L_/int(L_/100))[0]-15,f(k*L_/int(L_/100))[1]-15,f(k*L_/int(L_/100))[0]+15,f(k*L_/int(L_/100))[1]+15],fill=hx('#c9a050')) for k in range(int(L_/100)+1)]
picz('rugpr',wool(im),1152,768)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
