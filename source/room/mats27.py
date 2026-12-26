"""For the lighthouse keeper's house of 1874, own designs: little boats on waves, gulls over beach grass, a rope-and-star stripe, a painted checkerboard floor, a compass tile, whitewashed brick; two rugs, a chart, a storm, a ship, a whale -> site/mats, finishes.json"""
_v6=open('mats26.py').read().split('\n');i_=[k for k,l in enumerate(_v6) if l.startswith('# ---------- silk')][0];exec('\n'.join(_v6[1:i_]).replace("'silkp','rostr','ballo','cabsq','ciment','parst'","'botwv','gulgr','ropst','pntck','cmpst','whibr'"))
_i=[k for k,l in enumerate(_v6) if l.startswith('def oil(')][0];exec('\n'.join(_v6[_i:_i+3]));R=np.random.RandomState(74);from scipy.ndimage import zoom
Nv,Mb,Lb='#2f4766','#7f9cb4','#b9cbd6'
# ---------- little boats on rows of waves
new('#eef0ea')
def boat(X,Y,s,f,c):
    D.polygon([(X-74*s,Y),(X+80*s,Y),(X+54*s,Y+34*s),(X-54*s,Y+34*s)],fill=hx(Nv));D.line([(X,Y),(X,Y-150*s)],fill=hx(Nv),width=max(2,int(6*s)));D.polygon([(X+f*9*s,Y-12*s),(X+f*70*s,Y-14*s),(X+f*9*s,Y-138*s)],fill=hx(c));D.polygon([(X-f*8*s,Y-12*s),(X-f*48*s,Y-12*s),(X-f*8*s,Y-116*s)],fill=hx(Lb));D.polygon([(X,Y-150*s),(X+f*30*s,Y-160*s),(X,Y-172*s)],fill=hx('#b5422e'))
def wave(X,Y,c,w=8):stroke(D,sm([(X-100,Y),(X-50,Y-15),(X,Y),(X+50,Y+15),(X+100,Y)]),[w]*5,c)
for k in range(8):Y=k*200+118;[al(lambda ox,oy:[wave(j*200+100+ox+(k%2)*60,Y+oy+i*20,(Mb,Lb)[i]) for i in(0,1)]) for j in range(8)]
for k in range(4):
    for j in range(4):al(lambda ox,oy:boat(j*400+(200 if k%2 else 0)+110+ox,k*400+66+oy,.92,1 if (j+k)%2 else -1,('#e6c56a','#ffffff','#c9786a')[(j+k*2)%3] if 0 else ('#d9b45a',Mb)[(j+k)%2]))
save('botwv','Little boats on waves','Wallpaper',np.clip(pic(im),0,1),flatn,.86+nz(3,.02),1.10,['#ffffff','#f3dcc8','#d8ecd8','#e8e0b8'],.4,ks=.2)
# ---------- gulls over beach grass
new('#e3e9e6')
def gull(X,Y,s,a):
    for q in(-1,1):stroke(D,sm([(X,Y),(X+q*58*s,Y-(46+a)*s),(X+q*132*s,Y-(30-a)*s),(X+q*176*s,Y+(4+a)*s)]),[26*s,28*s,18*s,3*s],'#ffffff');stroke(D,[(X+q*140*s,Y-(24-a)*s),(X+q*178*s,Y+(6+a)*s)],[9*s,3*s],'#5d6c76')
    lv(D,X,Y+34*s,-pi/2,96*s,'#ffffff',.30);D.ellipse([X-15*s,Y-40*s,X+15*s,Y-10*s],fill=hx('#ffffff'));D.polygon([(X-6*s,Y-38*s),(X+6*s,Y-38*s),(X,Y-56*s)],fill=hx('#dba14a'))
def tuft_(X,Y,s,sd):
    g=np.random.RandomState(sd);[stroke(D,sm([(X+q*26*s,Y),(X+q*48*s+t*20*s,Y-150*s*h),(X+q*92*s+t*74*s,Y-250*s*h)]),[8*s,7*s,2*s],('#8fa69a','#a9bbaf','#78938a')[i%3]) for i,(q,t,h) in enumerate(zip(np.linspace(-1.2,1.2,17),g.uniform(-.8,.8,17),g.uniform(.6,1.1,17)))];[(stroke(D,sm([(X+q*12*s,Y),(X+q*52*s,Y-(150+d*.5)*s),(X+q*110*s,Y-(268+d)*s)]),[6*s,5*s,4*s],'#b9ab80'),[lv(D,X+q*(104+t*.34)*s,Y-(258+d+t)*s,-pi/2+q*.35+e,40*s,'#cdb98a',.30) for t in(0,20,40,60) for e in(-.55,.55)]) for q,d in((-.9,0),(.1,34),(1.,6))]
for X,Y,s,a in((330,330,1.05,0),(1130,230,.85,14),(760,860,.95,8),(1510,1010,1.05,-6),(300,1420,.85,12)):al(lambda ox,oy:gull(X+ox,Y+oy,s,a))
for X,Y,s,d in((820,560,1.05,1),(1420,700,.9,2),(260,1010,1.1,3),(1130,1460,1.1,4),(620,1580,.8,5)):al(lambda ox,oy:tuft_(X+ox,Y+oy,s,d))
save('gulgr','Gulls over beach grass','Wallpaper',np.clip(pic(im),0,1),flatn,.88+nz(3,.02),1.40,['#ffffff','#f0dcc4','#c9dcec','#d6e2bc'],.4,ks=.2)
# ---------- stripes of rope with stars between
new('#eae6da')
for k in range(4):
    X=k*400+100;D.rectangle([X-70,0,X+70,Z],fill=hx('#c6d3da'))
    for j in range(40):Y=j*40;al(lambda ox,oy:stroke(D,sm([(X-14+ox,Y+34+oy),(X-7+ox,Y+16+oy),(X+8+ox,Y+4+oy),(X+14+ox,Y-14+oy)]),[8,18,18,8],'#b89a68' if j%2 else '#c9ae7e'))
    for j in range(4):Y=j*400+(200 if k%2 else 0)+100;al(lambda ox,oy:[D.polygon([(X+200+ox+r*np.sin(a),Y+oy-r*np.cos(a)) for a,r in zip(np.arange(16)*pi/8,[(62,17,38,17)[i%4] for i in range(16)])],fill=hx(Nv)),D.ellipse([X+200+ox-9,Y+oy-9,X+200+ox+9,Y+oy+9],fill=hx('#eae6da'))])
save('ropst','Rope stripes and stars','Wallpaper',np.clip(pic(im),0,1),flatn,.84+nz(3,.02),.95,['#ffffff','#f4d8cc','#d6e6d0','#eadcae'],.4,ks=.2)
# ---------- a floor of boards painted in big worn squares
n=10;fy=(y*n)%1;bd=np.floor(y*n);jt=((x+(bd*.37)%1)%1);edge=np.minimum(fy,1-fy)/n;je=np.minimum(jt,1-jt);u,w=(x*4+0.)%4,(y*4)%4;sq=(np.floor(u)+np.floor(w))%2;grn=nz(1.,1.,(1.2,40));bl=nz(1.,1.,(26,26));wr=np.clip(nz(1.,1.,(3,30))*.55+nz(1.,1.,(60,60))*.45-1.45,0,1)*1.3;wr=np.clip(wr+np.clip(.006-edge,0,1)*60*np.clip(bl+.3,0,1),0,1);P_=np.where(sq[...,None]>0,np.array([.40,.49,.55]),np.array([.88,.87,.81]))*(1+.018*grn+.02*bl)[...,None];Wd=np.array([.55,.41,.27])*(1+.08*grn)[...,None];A=P_*(1-wr)[...,None]+Wd*wr[...,None];gp=np.clip(1-np.minimum(edge,je)/.0022,0,1);A=A*(1-.72*gp)[...,None]
save('pntck','Painted checkerboard boards','Wood',np.clip(A,0,1),gf(-gp*1.6-wr*.35+grn*.05,.8,mode='wrap'),np.clip(.36+.30*wr+.03*bl,0,1),1.8,['#ffffff','#f1d2c4','#d6e6cc','#efe0ac'],1.4,ks=.4)
# ---------- compass tiles, two blues on white
n=3;c=Z//n+1;new('#eceee9')
for i in range(n+1):
    for j in range(n+1):
        X,Y=i*Z/n,j*Z/n;[D.polygon([(X+r*np.sin(a),Y-r*np.cos(a)) for a,r in zip(np.arange(16)*pi/8,[(q0,40,q1,40)[k%4] for k in range(16)])],fill=hx(co)) for q0,q1,co in((232,150,Nv),)]
        for k in range(8):r=(232,150)[k%2];a=k*pi/4;D.polygon([(X,Y),(X+r*np.sin(a),Y-r*np.cos(a)),(X+40*np.sin(a+pi/8),Y-40*np.cos(a+pi/8))],fill=hx(Mb if k%2==0 else Lb))
        D.ellipse([X-15,Y-15,X+15,Y+15],fill=hx('#eceee9'),outline=hx(Nv),width=4)
        X+=Z/n/2;Y+=Z/n/2;D.ellipse([X-128,Y-128,X+128,Y+128],outline=hx(Mb),width=14);[lv(D,X,Y,a,104,Nv,.26) for a in np.arange(4)*pi/2+pi/4];[lv(D,X,Y,a,78,Mb,.26) for a in np.arange(4)*pi/2];D.ellipse([X-14,Y-14,X+14,Y+14],fill=hx('#eceee9'))
m2=n*2;fx=(x*m2+.0)%1;fy=(y*m2)%1;gt=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))<.010;A=pic(im)*(1+.02*nz(1.,1.,(30,30)))[...,None];A=np.where(gt[...,None],np.array([.70,.69,.65]),A);save('cmpst','Compass star tiles','Tile',np.clip(A,0,1),gf(np.where(gt,-1.3,0.),.9,mode='wrap'),np.where(gt,.8,.16)+.02*nz(1.,1.,(40,40)),.80,['#ffffff','#f0d8c8','#dcecd4','#efe4b8'],1.4,ks=.5)
# ---------- brick under many coats of whitewash
m_=14;yy=(y*m_)%1;r=np.floor(y*m_);u=(x*5+np.where(r%2==0,0,.5))%5;fx=u%1;j=np.minimum(np.minimum(yy,1-yy)/m_,np.minimum(fx,1-fx)/5);id_=(r*7+np.floor(u)*3).astype(int)%11;tn=np.array([1,.985,1.01,.975,1.012,.99,1.005,.98,1.0,1.012,.988])[id_];b1=nz(1.,1.,(9,9));b2=nz(1.,1.,(44,44));q=np.clip((j-.0030)/.0060,0,1);A=(tn*(1+.010*b1+.012*b2)*(.90+.10*q))[...,None]*np.array([.90,.895,.865]);A=A*(1-.05*np.clip(b2-1.4,0,1))[...,None]
save('whibr','Whitewashed brick','Outside',np.clip(A,0,1),gf(q*1.5+b2*.10+b1*.05,.9,mode='wrap'),np.clip(.80+.03*b1,0,1),1.5,['#ffffff','#f0e4cc','#dfe6ea','#f2d9cc','#d9e2cf'],1.6,ks=.25)
# ---------- pictures
W_,H_=1500,1050;im=grad(W_,H_,['#2f3b4c','#4b5b6c','#7e8a92','#c3b59a','#8e979a']);D=ImageDraw.Draw(im);g=np.random.RandomState(3)   # a lighthouse in a storm
for k in range(46):X,Y=g.uniform(-100,W_),g.uniform(0,400);w=g.uniform(180,460);stroke(D,sm([(X,Y),(X+w*.3,Y-g.uniform(10,44)),(X+w*.7,Y+g.uniform(-10,26)),(X+w,Y-8)]),[8,g.uniform(30,74),g.uniform(24,60),6],('#3a4757','#53626f','#6b7780','#8c9296','#2b3645')[g.randint(5)])
lx,ly=1040,258;[D.polygon([(lx,ly-5),(lx-1100,ly-260+q),(lx-1100,ly-120-q),(lx,ly+5)],fill=hx(c)) for q,c in((0,'#a39d86'),(26,'#c4b88e'),(52,'#e6d9a4'))]
blob(D,[(780,740),(880,650),(960,610),(1120,600),(1240,650),(1500,640),(1500,900),(760,900)],'#3a3f41');[blob(D,[(X,Y),(X+w*.4,Y-h),(X+w,Y-h*.6),(X+w*1.2,Y+20)],c) for X,Y,w,h,c in((800,740,140,70,'#565b59'),(930,650,150,40,'#6a6c66'),(1180,680,180,40,'#4c5150'),(1310,700,160,50,'#5d615e'))]
D.polygon([(lx-62,612),(lx+62,612),(lx+36,300),(lx-36,300)],fill=hx('#e9e5d8'));D.polygon([(lx+8,612),(lx+62,612),(lx+36,300),(lx+6,300)],fill=hx('#b9b7ae'));[D.rectangle([lx-14,y0,lx+4,y0+30],fill=hx('#39424c')) for y0 in(380,470,556)];D.rectangle([lx-56,286,lx+56,302],fill=hx('#23272c'));D.rectangle([lx-28,222,lx+28,288],fill=hx('#f7e6a0'));[D.line([(lx+q,222),(lx+q,288)],fill=hx('#23272c'),width=5) for q in(-28,-9,9,28)];D.polygon([(lx-40,224),(lx+40,224),(lx,176)],fill=hx('#23272c'));D.ellipse([lx-9,162,lx+9,180],fill=hx('#23272c'));D.polygon([(1110,610),(1260,610),(1260,548),(1110,548)],fill=hx('#d9d5c8'));D.polygon([(1098,550),(1272,550),(1240,500),(1130,500)],fill=hx('#4b4a4c'));[D.rectangle([X,566,X+20,594],fill=hx('#f3cf78')) for X in(1132,1206)]
for k in range(7):
    Y=690+k*56;c=('#4d6268','#3f555d','#587076','#36484f','#4a6066','#2e4047','#3a5058')[k]
    P=[(-60,Y+60)];X=-60
    while X<W_+100:w=g.uniform(150,260);P+=[(X+w*.35,Y-g.uniform(20,50+k*6)),(X+w*.7,Y+14)];X+=w
    P=[(p,q+(160 if (p>760 and k<2) else 0)) for p,q in P];C=sm(P);D.polygon([tuple(p) for p in C]+[(W_+100,H_),(-100,H_)],fill=hx(c));[stroke(D,sm([(p[0]-50,p[1]+18),(p[0],p[1]),(p[0]+50,p[1]+14)]),[4,g.uniform(10,20),4],'#dfe4de') for p in P[1::2] if p[1]<H_]
for X,Y,s in((800,770,1.),(880,740,.8),(740,800,.7)):[lv(D,X+g.uniform(-30,30)*s,Y,-pi/2+g.uniform(-.9,.9),g.uniform(90,190)*s,('#eef0ea','#cfd8d6')[i%2],.22) for i in range(16)];[D.ellipse([X+a-r,Y-b-r,X+a+r,Y-b+r],fill=hx('#f4f5ef')) for a,b,r in zip(g.uniform(-110,110,26)*s,g.uniform(20,230,26)*s,g.uniform(2,8,26))]
picz('lhsea',oil(im,6,1.2),1100,770)
W_,H_=1400,1050;im=grad(W_,H_,['#7fa3bb','#a9c3cc','#dfd9c0','#efd7a8']);D=ImageDraw.Draw(im);g=np.random.RandomState(6)   # a three-masted ship under full sail
for k in range(18):X,Y=g.uniform(-100,W_),g.uniform(60,430);w=g.uniform(200,420);stroke(D,sm([(X,Y),(X+w*.3,Y-g.uniform(20,50)),(X+w*.7,Y-10),(X+w,Y)]),[8,g.uniform(36,70),g.uniform(26,50),6],('#e9ecdf','#f6efdb','#cfdcd9')[g.randint(3)])
D.rectangle([0,690,W_,H_],fill=hx('#4f7c86'));[stroke(D,[(X,Y),(X+w,Y+g.uniform(-3,3))],[3,g.uniform(5,14),3],('#6f9a9e','#3d6872','#8fb3b0','#345d68')[g.randint(4)]) for X,Y,w in zip(g.uniform(-60,W_,170),g.uniform(700,H_,170),g.uniform(50,210,170))]
sx,sy=700,735;K_='#3a2c22'
for i,(mx,mh) in enumerate(((-210,470),(0,560),(200,440))):
    X=sx+mx;D.line([(X,sy),(X-8,sy-mh)],fill=hx(K_),width=11)
    for j in range(4):y0=sy-mh*(.12+.215*j);y1=y0-mh*.195;w0,w1=128-20*j,112-20*j;blob(D,[(X-w1,y1),(X+w1,y1),(X+w0+24,(y0+y1)/2),(X+w0,y0),(X+10,y0-14),(X-w0+20,y0),(X-w0+30,(y0+y1)/2)],('#f3ead2','#e9dcbd','#f8f2e0','#e3d3b0')[(i+j)%4]);D.polygon([(X-w1+6,y1+4),(X-w1+38,y1+4),(X-w0+50,y0-5),(X-w0+22,y0-5)],fill=hx('#cdbb98'));D.line([(X-w1-14,y1),(X+w1+14,y1)],fill=hx(K_),width=7)
    D.polygon([(X-8,sy-mh),(X-70,sy-mh-6),(X-8,sy-mh-26)],fill=hx('#b5422e'))
for a,b in((440,.30),(380,.52)):blob(D,[(sx+215,sy-330*b*1.7),(sx+a,sy-70),(sx+235,sy-50)],'#f0e5cb')
D.line([(sx+300,sy-34),(sx+460,sy-92)],fill=hx(K_),width=11);blob(D,[(sx-330,sy-46),(sx-290,sy-14),(sx,sy-4),(sx+260,sy-18),(sx+345,sy-54),(sx+290,sy+50),(sx+200,sy+82),(sx-250,sy+82),(sx-315,sy+30)],'#26303c');stroke(D,sm([(sx-318,sy+10),(sx,sy+30),(sx+312,sy+2)]),[12]*3,'#e6d6ae');[D.rectangle([sx-250+k*62,sy+10,sx-232+k*62,sy+26],fill=hx('#26303c')) for k in range(9)]
[stroke(D,sm([(X,Y),(X+70,Y-20),(X+150,Y+4)]),[5,g.uniform(16,30),5],'#eef1e8') for X,Y in zip(g.uniform(330,1010,18),g.uniform(806,836,18))];stroke(D,sm([(1000,800),(1060,770),(1110,806)]),[12,34,8],'#f4f5ee');[stroke(D,sm([(X-26,Y-10),(X-10,Y-16),(X,Y),(X+12,Y-15),(X+28,Y-8)]),[2,5,5,5,2],'#f6f6f0') for X,Y in((230,300),(300,350),(1180,260))]
picz('lhshp',oil(im,6,1.2),920,690)
W_,H_=1500,970;im=Image.new('RGB',(W_,H_),hx('#e7dcc0'));D=ImageDraw.Draw(im);g=np.random.RandomState(11);In='#4a3f34'   # a sea chart with no words
def coast(P):C=[tuple(p) for p in sm(P)];return C
La=[[(0,0),(0,560),(110,520),(150,420),(260,400),(300,300),(420,330),(470,230),(600,210),(640,110),(760,120),(820,0)],[(980,970),(1010,860),(1120,840),(1160,740),(1290,760),(1330,650),(1500,620),(1500,970)],[(660,560),(720,520),(800,540),(820,600),(750,640),(680,620)],[(1130,300),(1190,270),(1240,320),(1190,360)],[(380,700),(430,680),(460,720),(410,750)]]
for q,c in((74,'#dfd9c4'),(48,'#d2d5c6'),(24,'#c0cdc8')):
    for P in La:C=coast(P);D.line(C+[C[0]],fill=hx(c),width=q*2,joint='curve')
for P in La:C=coast(P);D.polygon(C,fill=hx('#d8c294'));D.line(C+[C[0]],fill=hx(In),width=6,joint='curve')
[stroke(D,[(X,Y),(X+9,Y-13),(X+18,Y)],[2,4,2],'#9a8458') for X,Y in zip(g.uniform(20,520,40),g.uniform(20,280,40)) if X/560+Y/330<1.0]
for cx,cy,r in((560,820,120),(1010,170,120)):
    [D.line([(cx,cy),(cx+1700*np.cos(a),cy+1700*np.sin(a))],fill=hx('#b3a688'),width=2) for a in np.arange(16)*pi/8];[D.ellipse([cx-k,cy-k,cx+k,cy+k],outline=hx(In),width=w) for k,w in((r,4),(r*.86,2))]
    for k in range(8):R_=r*(.98 if k%2==0 else .62);a=k*pi/4;[D.polygon([(cx,cy),(cx+R_*np.sin(a),cy-R_*np.cos(a)),(cx+r*.2*np.sin(a+s*pi/8),cy-r*.2*np.cos(a+s*pi/8))],fill=hx(c),outline=hx(In)) for s,c in((1,'#a5392f' if k%2==0 else '#3d5a78'),(-1,'#efe6cc'))]
rt=sm([(330,590),(520,470),(640,420),(880,470),(940,640),(900,800)]);[D.line([tuple(rt[i]),tuple(rt[i+1])],fill=hx('#a5392f'),width=6) for i in range(0,len(rt)-1,3)]
for X,Y in((1180,250),(470,180),(1200,690)):D.polygon([(X-9,Y+30),(X+9,Y+30),(X+5,Y-14),(X-5,Y-14)],fill=hx('#a5392f'));D.ellipse([X-8,Y-28,X+8,Y-12],fill=hx('#e2b23e'),outline=hx(In));[D.line([(X+14*np.cos(a),Y-20+14*np.sin(a)),(X+30*np.cos(a),Y-20+30*np.sin(a))],fill=hx('#c9962e'),width=4) for a in np.arange(8)*pi/4]
for X,Y,s in((760,300,.62),(1290,480,.7)):boat(X,Y,s,1,'#efe6cc')
stroke(D,sm([(130,760),(190,690),(260,720),(330,800),(300,870),(210,850)]),[8,40,58,44,30,12],'#7f96a0') if 0 else None
D.rectangle([0,0,W_-1,H_-1],outline=hx(In),width=14);D.rectangle([26,26,W_-27,H_-27],outline=hx(In),width=3);[D.rectangle([26+k*60.3,14,26+k*60.3+60,26],fill=hx(In if k%2 else '#e7dcc0')) for k in range(24)];[D.rectangle([26+k*60.3,H_-27,26+k*60.3+60,H_-15],fill=hx(In if k%2 else '#e7dcc0')) for k in range(24)]
A=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),float);A=A*(1+.035*zoom(R.normal(0,1,(7,11)),(H_/7,W_/11),order=3)[:H_,:W_])[...,None];picz('lhcht',Image.fromarray(np.clip(A,0,255).astype('u1')),1150,744)
W_,H_=1300,900;im=Image.new('RGB',(W_,H_),hx('#efe9d8'));D=ImageDraw.Draw(im)   # a blue whale as an old book would show it
Bd=sm([(130,430),(200,350),(420,300),(700,310),(930,370),(1060,420),(1110,430),(1080,470),(940,480),(760,530),(520,590),(300,590),(170,530),(130,430)]);D.polygon([tuple(p) for p in Bd],fill=hx('#5f7c93'));blob(D,[(135,440),(190,520),(320,588),(520,588),(700,545),(560,520),(380,510),(220,478)],'#c9d2d2');[stroke(D,sm([(160+k*9,470+k*9),(330,510+k*9),(600-k*20,528+k*6)]),[2,4,2],'#7f939f') for k in range(8)]
for q in(-1,1):blob(D,[(1070,440),(1130,430+q*20),(1190,440+q*92),(1230,446+q*112),(1180,440+q*40),(1100,455)],'#4c687e')
blob(D,[(360,560),(420,600),(450,690),(430,720),(370,650),(330,580)],'#4c687e');blob(D,[(880,362),(930,330),(960,334),(950,380)],'#4c687e');stroke(D,sm([(132,440),(230,455),(330,470),(380,462)]),[3,6,6,3],'#33475a');D.ellipse([382,436,402,452],fill=hx('#20262c'));[stroke(D,sm([(X,Y),(X+60,Y-5),(X+120,Y+4)]),[2,5,2],'#7e98ab') for X,Y in((320,340),(480,330),(640,350),(560,390),(760,400),(420,400),(860,430),(260,390))]
[stroke(D,sm([(300,300),(300+q*30,240),(300+q*80,200),(300+q*110,230)]),[8,14,10,3],'#a9bcc6') for q in(-1,-.4,.4,1)];[D.rectangle([k,k,W_-1-k,H_-1-k],outline=hx('#8a7a5c'),width=w) for k,w in((22,5),(36,2))]
A=np.asarray(im.filter(ImageFilter.GaussianBlur(.9)),float);picz('lhwhl',Image.fromarray(np.clip(A+R.normal(0,2.6,A.shape[:2])[...,None],0,255).astype('u1')),900,623)
# ---------- rugs
im,D=rug('#2f4766');[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#e6dfcb',60),(60,'#a5392f',34),(94,'#e6dfcb',16))]   # a compass on deep blue
for k in range(30):[D.ellipse([X-13,Y-13,X+13,Y+13],fill=hx('#a5392f')) for X,Y in((60+k*78.6,30),(60+k*78.6,1569))]
for k in range(20):[D.ellipse([X-13,Y-13,X+13,Y+13],fill=hx('#a5392f')) for X,Y in((30,60+k*78),(2369,60+k*78))]
cx,cy=1200,800;[D.ellipse([cx-r,cy-r,cx+r,cy+r],outline=hx(c),width=w) for r,c,w in((600,'#c9a45a',14),(560,'#e6dfcb',5),(430,'#7f9cb4',26))]
for Rr,cs,off in((520,('#7f9cb4','#b9cbd6'),pi/8),(560,('#e6dfcb','#a5392f'),pi/4),(610,('#e6dfcb','#c9a45a'),0)):
    for k in range(4 if off!=pi/8 else 8):a=k*(pi/2 if off!=pi/8 else pi/4)+off;[D.polygon([(cx,cy),(cx+Rr*np.sin(a),cy-Rr*np.cos(a)),(cx+Rr*.20*np.sin(a+s*pi/4),cy-Rr*.20*np.cos(a+s*pi/4))],fill=hx(cs[s>0])) for s in(-1,1)]
D.ellipse([cx-40,cy-40,cx+40,cy+40],fill=hx('#2f4766'),outline=hx('#c9a45a'),width=10)
for sx_ in(-1,1):
    for sy_ in(-1,1):X,Y=cx+sx_*880,cy+sy_*480;D.polygon([(X+(105 if i%2==0 else 42)*np.sin(i*pi/5),Y-(105 if i%2==0 else 42)*np.cos(i*pi/5)) for i in range(10)],fill=hx('#e6dfcb'))
    X=cx+sx_*890;[stroke(D,sm([(X-130,cy+q),(X-65,cy+q-34),(X,cy+q),(X+65,cy+q+34),(X+130,cy+q)]),[14]*5,c) for q,c in((-90,'#7f9cb4'),(0,'#e6dfcb'),(90,'#7f9cb4'))]
picz('ruglc',wool(im),1152,768)
im,D=rug('#d9d2c0');g=np.random.RandomState(9);Y=0   # rag strips woven in stripes
Pal=['#e8e2d2','#7f9cb4','#2f4766','#c9786a','#e8e2d2','#b9cbd6','#d9b45a','#e8e2d2','#5f8a86']
while Y<2400:
    w=g.randint(20,74);c=Pal[g.randint(len(Pal))];x_=0
    while x_<w:h=g.randint(9,15);cc=tuple(int(np.clip(v*g.uniform(.90,1.08),0,255)) for v in hx(c));D.rectangle([Y+x_,0,Y+x_+h,1599],fill=cc);[D.line([(Y+x_+1,yy_),(Y+x_+h,yy_+5)],fill=tuple(int(v*.84) for v in cc),width=3) for yy_ in range(g.randint(0,18),1600,18)];x_+=h
    Y+=w
picz('ruglr',wool(im),1152,768)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
