"""Draws the schoolhouse pictures: a world map, the solar system, leaves, a chalkboard -> site/mats/pic_{wmap,solar,leaves,chalk,blue}_d.jpg
Land, lakes and rivers: Natural Earth (public domain). Lettering: Schoolbell (Apache 2.0)."""
import json,numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter;from math import pi,sin,cos,hypot
F=lambda s:ImageFont.truetype('/home/user/dl/sb/sb.ttf',s);N='/home/user/dl/ne/';rnd=np.random.RandomState(4)
def paper(w,h,c):
    n=rnd.normal(0,1,(h//8,w//8));n=np.array(Image.fromarray(n.astype('f4')).resize((w,h),3));f=rnd.normal(0,1,(h,w));a=np.array(c,float)+(n*3.2+f*2.2)[...,None];return Image.fromarray(np.clip(a,0,255).astype('u1'))
def save(im,n,s):im=im.resize(s,Image.LANCZOS);im.save(f'site/mats/pic_{n}_d.jpg',quality=86);print(n,im.size)
def rings(g):return [g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
def wmap():
    W,H=2048,1280;im=paper(W,H,(232,220,190));x0,y0,w,h=70,130,W-140,H-210;sea=paper(w,h,(170,197,200));im.paste(sea,(x0,y0));d=ImageDraw.Draw(im,'RGBA')
    def pr(lo,la):   # Robinson-like: the sides curve in, drawn from the published table of a public projection
        T=[1,.9986,.9954,.99,.9822,.973,.96,.9427,.9216,.8962,.8679,.835,.7986,.7597,.7186,.6732,.6213,.5722,.5322];Y=[0,.062,.124,.186,.248,.31,.372,.434,.4958,.5571,.6176,.6769,.7346,.7903,.8435,.8936,.9394,.9761,1]
        a=abs(la)/5;k=np.interp(a,range(19),T);y=np.interp(a,range(19),Y);return x0+w/2+lo/180*k*w/2*.985,y0+h/2-np.sign(la)*y*h/2*.985
    out=[pr(-180,a) for a in range(-90,91,3)]+[pr(180,a) for a in range(90,-91,-3)];m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(out,fill=255);bg=paper(W,H,(232,220,190));im=Image.composite(im,bg,m);d=ImageDraw.Draw(im,'RGBA')
    for a in range(-150,180,30):d.line([pr(a,b) for b in range(-90,91,3)],fill=(90,120,130,90),width=2)
    for b in range(-60,90,30):d.line([pr(a,b) for a in range(-180,181,4)],fill=(90,120,130,90 if b else 170),width=2 if b else 3)
    def tone(la):   # deserts pale, forests green, ice white: by how far north or south
        a=abs(la);S=[(0,(134,158,92)),(14,(170,172,104)),(24,(214,190,126)),(36,(196,186,120)),(50,(140,164,104)),(62,(128,156,118)),(70,(196,202,184)),(78,(240,240,232))];return tuple(int(np.interp(a,[s[0] for s in S],[s[1][k] for s in S])) for k in range(3))
    L=Image.new('L',(W,H),0);q=ImageDraw.Draw(L)
    for f in json.load(open(N+'ne_50m_land.geojson'))['features']:
        for p in rings(f['geometry']):
            q.polygon([pr(*c[:2]) for c in p[0]],fill=255);[q.polygon([pr(*c[:2]) for c in r],fill=0) for r in p[1:]]
    for f in json.load(open(N+'ne_50m_lakes.geojson'))['features']:
        if f['properties'].get('scalerank',9)<=3:[q.polygon([pr(*c[:2]) for c in p[0]],fill=0) for p in rings(f['geometry'])]
    col=np.zeros((H,W,3));
    ys=np.array([pr(0,a)[1] for a in range(90,-91,-1)]);la=np.interp(np.arange(H),ys,np.arange(90,-91,-1))
    for y in range(H):col[y]=tone(la[y]+0)
    n=np.array(Image.fromarray(rnd.normal(0,1,(H//40,W//40)).astype('f4')).resize((W,H),3));col=np.clip(col+(n*11)[...,None]*np.array([1,.5,.6])+rnd.normal(0,2.5,(H,W))[...,None],0,255).astype('u1')
    a=np.array(L);sh=np.array(L.filter(ImageFilter.GaussianBlur(9)))/255.;I=np.array(im).astype(float);I*=(1-.16*sh*(a<128))[...,None];I=Image.fromarray(I.astype('u1'));I=Image.composite(Image.fromarray(col),I,L);d=ImageDraw.Draw(I,'RGBA')
    e=np.array(L.filter(ImageFilter.FIND_EDGES))>60;I=np.array(I);I[e]=(I[e]*.35+np.array((70,72,62))*.65).astype('u1');I=Image.fromarray(I);d=ImageDraw.Draw(I,'RGBA')
    for f in json.load(open(N+'ne_50m_rivers_lake_centerlines.geojson'))['features']:
        if f['properties'].get('scalerank',9)<=4 and f['geometry']:
            g=f['geometry'];[d.line([pr(*c[:2]) for c in l],fill=(74,118,140,220),width=2) for l in([g['coordinates']] if g['type']=='LineString' else g['coordinates'])]
    d.line(out+[out[0]],fill=(80,70,55),width=5);d.rectangle((26,26,W-26,H-26),outline=(80,70,55),width=5);d.rectangle((38,38,W-38,H-38),outline=(80,70,55),width=2)
    for t,x,y,s in(('THE WORLD',W/2,84,70),('Atlantic Ocean',*pr(-38,28),30),('Pacific Ocean',*pr(-140,12),36),('Pacific Ocean',*pr(163,14),26),('Indian Ocean',*pr(78,-22),30),('Southern Ocean',*pr(-10,-61),28),('Arctic Ocean',*pr(-8,82),22)):d.text((x,y),t,font=F(s),fill=(48,52,54) if s>60 else (52,92,108),anchor='mm')
    for t,lo,l,s in(('North America',-103,45,28),('South America',-59,-11,28),('Africa',21,9,34),('Europe',22,50,26),('Asia',92,48,38),('Australia',134,-25,28),('Antarctica',30,-79,28)):d.text(pr(lo,l),t,font=F(s),fill=(66,48,34),anchor='mm')
    save(I,'wmap',(1280,800))
def solar():
    W,H=1536,1024;im=paper(W,H,(26,32,52));d=ImageDraw.Draw(im,'RGBA')
    for _ in range(420):x,y=rnd.uniform(0,W),rnd.uniform(0,H);r=rnd.uniform(.6,2.0);d.ellipse((x-r,y-r,x+r,y+r),fill=(235,230,210,int(rnd.uniform(60,220))))
    cx,cy=-90,H*.55;P=[('Mercury',330,13,(176,160,146)),('Venus',430,23,(226,196,140)),('Earth',540,25,(92,140,186)),('Mars',648,18,(196,104,70)),('Jupiter',838,82,(214,178,138)),('Saturn',1062,66,(222,200,150)),('Uranus',1262,40,(158,206,210)),('Neptune',1424,38,(84,116,196))]
    for r,a in((300,18),(270,28),(240,50)):d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(250,190,80,a))
    d.ellipse((cx-215,cy-215,cx+215,cy+215),fill=(250,196,92))
    for n,x,r,c in P:R=x-cx;d.arc((cx-R,cy-R*.62,cx+R,cy+R*.62),-90,90,fill=(230,220,190,110),width=2)
    B=np.array(im).astype(float);yy,xx=np.mgrid[0:H,0:W]
    for i,(n,x,r,c) in enumerate(P):
        y=cy-(0,60,-90,110,-20,60,-120,100)[i];R=x-cx;x=cx+R*np.sqrt(max(1-((y-cy)/(R*.62))**2,.1));u,v=(xx-x)/r,(yy-y)/r;m=u*u+v*v<1;z=np.sqrt(np.clip(1-u*u-v*v,0,1));l=np.clip(-u*.72-v*.25+z*.62,.08,1);C=np.array(c,float)[None,None]*np.ones((H,W,3))
        if n in('Jupiter','Saturn'):C*=(1+.12*np.sin(v*(17 if n=='Jupiter' else 13))+.05*np.sin(v*41))[...,None]
        if n=='Jupiter':s=((u-.25)/.24)**2+((v-.36)/.13)**2<1;C[s]=(196,110,80)
        if n=='Earth':s=np.sin(u*5+1)*np.cos(v*6)+.4*np.sin(u*11+v*7)>.45;C[s]=(116,150,92)
        if n=='Mars':C[v<-.86]=(236,226,214)
        if n=='Saturn':
            q=(u*u*.24+(v-u*.22)**2*3.6);g=(q>.62)&(q<1.25)&~((q>.93)&(q<.98))&((v-u*.22>0)|~m);B[g]=np.array((206,186,142))*.9
            m2=m&~g;B[m2]=(C*l[...,None])[m2];P[i]=(n,x,r*1.0,c,y);continue
        B[m]=(C*l[...,None])[m];P[i]=(n,x,r,c,y)
    im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im,'RGBA')
    for n,x,r,c,y in P:d.text((x,y+r+30),n,font=F(32),fill=(240,232,208),anchor='mm')
    d.text((W/2,78),'THE SOLAR SYSTEM',font=F(74),fill=(244,232,200),anchor='mm');d.text((150,H-60),'Sizes and distances are not to scale',font=F(26),fill=(214,206,184),anchor='lm');d.rectangle((22,22,W-22,H-22),outline=(214,196,150),width=4);save(im,'solar',(960,640))
def leaves():
    W,H=1024,1400;im=paper(W,H,(238,229,204));d=ImageDraw.Draw(im,'RGBA');d.text((W/2,92),'LEAVES OF TREES',font=F(76),fill=(60,54,40),anchor='mm')
    def draw(cx,cy,pts,c,veins,stem=70):
        p=[(cx+x,cy+y) for x,y in pts];d.polygon([(x+5,y+6) for x,y in p],fill=(90,80,50,50));d.polygon(p,fill=c);d.line(p+[p[0]],fill=tuple(int(v*.62) for v in c),width=3);k=tuple(int(v*.72) for v in c)
        for a,b in veins:d.line([(cx+a[0],cy+a[1]),(cx+b[0],cy+b[1])],fill=k,width=3)
        d.line([(cx,cy+max(y for x,y in pts)-6),(cx+4,cy+max(y for x,y in pts)+stem)],fill=(104,84,50),width=6)
    sh=lambda f,n=60:[(f(t)[0],f(t)[1]) for t in np.linspace(0,1,n)]+[(-f(t)[0],f(t)[1]) for t in np.linspace(1,0,n)]
    mid=lambda h0,h1:[((0,h0),(0,h1))];side=lambda h0,h1,n,w:[((0,y),(s*w*(1-abs(2*i/(n-1)-1)**2*.6),y-w*.62)) for i,y in enumerate(np.linspace(h0,h1,n)) for s in(-1,1)]
    X=(200,512,824);Y=(300,690,1090);G=[(112,140,66),(140,150,70),(96,128,76),(170,120,54),(120,146,84),(206,164,62),(132,150,86),(150,138,60),(104,132,70)]
    ov=lambda w,h,p=1.:sh(lambda t:(w*np.sin(pi*t**p),-h+2*h*t));T=[]
    T.append(('Beech',[(x*(1+.035*np.sin(y*.32)),y) for x,y in ov(72,120)],mid(-112,118)+side(90,-60,8,56)))
    T.append(('Oak',sh(lambda t:((26+58*np.sin(pi*t**.9))*(1+.36*np.sin(t*24.5-1.2))*min(1,(1-t)*5+.12)*min(1,t*7+.1),-128+256*t),90),mid(-116,124)+side(82,-70,5,60)))
    R=lambda a:.30+.70*max(np.exp(-((abs(a))/.30)**2),.86*np.exp(-((abs(a)-1.02)/.24)**2),.56*np.exp(-((abs(a)-1.98)/.20)**2))+.035*np.sin(a*26)
    T.append(('Maple',[(136*R(a)*sin(a),20-136*R(a)*cos(a)) for a in np.linspace(-2.75,2.75,160)]+[(0,52)],[((0,48),(136*r*sin(a),20-136*r*cos(a))) for a,r in((0,.92),(1.02,.78),(-1.02,.78),(1.98,.48),(-1.98,.48))]))
    T.append(('Willow',ov(30,150),mid(-140,148)+side(120,-90,9,24)))
    T.append(('Linden',sh(lambda t:(104*np.sin(pi*t**.62)**.8*(1+.02*np.sin(t*60)),-118+212*t-26*np.sin(pi*t)**0*(t>.9)*(1-t)*0)),mid(-110,92)+side(72,-50,6,78)))
    T.append(('Ginkgo',[(sin(a)*(150-(26 if abs(a)<.05 else 0)+4*np.sin(a*30)),70-cos(a)*(150-(46 if abs(a)<.05 else 0)+4*np.sin(a*30))) for a in np.linspace(-1.12,1.12,90)]+[(0,92)],[((0,88),(sin(a)*132,70-cos(a)*132)) for a in np.linspace(-.95,.95,9) if abs(a)>.1]))
    T.append(('Birch',[(x*(1+.06*np.sin(y*.5)),y) for x,y in sh(lambda t:(84*np.sin(pi*t**1.0)**.75*(.45+.65*t),-122+230*t))],mid(-112,104)+side(84,-60,6,58)))
    T.append(('Olive',ov(26,112),mid(-104,110)));T.append(('Elm',[(x*(1+.05*np.sin(y*.6))+(7 if x>0 else -3),y) for x,y in ov(76,130,.85)],mid(-122,126)+side(100,-70,9,60)))
    for i,(n,p,v) in enumerate(T):draw(X[i%3],Y[i//3],p,G[i],v,{'Willow':22,'Olive':50}.get(n,60));d.text((X[i%3],Y[i//3]+216),n,font=F(42),fill=(60,54,40),anchor='mm')
    d.rectangle((24,24,W-24,H-24),outline=(104,92,66),width=4);save(im,'leaves',(704,960))
def chalk():
    W,H=2048,1024;g=np.array([74,104,90.]);n=np.zeros((H,W))
    for s,k in((220,5),(90,3),(30,1.4)):n+=np.array(Image.fromarray(rnd.normal(0,1,(H//s+2,W//s+2)).astype('f4')).resize((W,H),3))*k
    sw=np.array(Image.fromarray(rnd.normal(0,1,(H//6,W//160+2)).astype('f4')).resize((W,H),3))*2.2;a=np.clip(g+(n+sw+4)[...,None],0,255)
    L=Image.new('RGB',(W,H),(0,0,0));d=ImageDraw.Draw(L);w=(238,236,226);y=(240,214,120);b=(150,196,226);r=(236,160,150)
    d.text((110,96),'Good morning!',font=F(120),fill=w)
    d.line([(150,790),(150,430),(610,790),(150,790)],fill=y,width=9,joint='curve');d.line([(150,745),(195,745),(195,790)],fill=y,width=6);[d.text(p,t,font=F(72),fill=w,anchor='mm') for p,t in(((108,615),'a'),((390,748),'b'),((420,560),'c'))]
    [d.text((x,890),t,font=F(92),fill=y,anchor='ls') for x,t in((150,'a'),(260,'+'),(340,'b'),(450,'='),(530,'c'))];[d.text((x,846),'2',font=F(48),fill=y,anchor='ls') for x in(202,392,580)]
    for i in range(6):d.text((770,270+i*96),f'7 x {i+3} = {7*(i+3)}',font=F(84),fill=w)
    cx,cy,R=1560,470,215;d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=b,width=8);[d.ellipse((cx-R*k,cy-R,cx+R*k,cy+R),outline=b,width=4) for k in(.42,.80)];[d.line([(cx-R*cos(q),cy+R*sin(q)),(cx+R*cos(q),cy+R*sin(q))],fill=b if q else r,width=4 if q else 8) for q in(-.95,-.48,0,.48,.95)]
    d.line([(cx+62*1.6,cy-330),(cx-62*1.6,cy+330)],fill=w,width=5);d.text((cx+R+18,cy),'equator',font=F(56),fill=r,anchor='lm');d.text((cx+124,cy-300),'axis',font=F(56),fill=w,anchor='lm');d.text((1230,890),'Bring your permission slips',font=F(66),fill=y)
    q=np.array(L).astype(float);gr=np.clip(rnd.normal(.80,.24,(H,W))+np.array(Image.fromarray(rnd.normal(0,1,(H//5,W//5)).astype('f4')).resize((W,H),3))*.12,.15,1);m=(q.max(2)/255*gr)[...,None];dust=np.array(L.filter(ImageFilter.GaussianBlur(16))).astype(float)*.10
    save(Image.fromarray(np.clip(a*(1-m)+q*gr[...,None]*1.0*(m>0)*.96+dust,0,255).astype('u1')),'chalk',(1280,640))
def blue():   # a made-up gear drive, drawn the way workshops drew them
    W,H=2048,1380;im=paper(W,H,(74,126,182));d=ImageDraw.Draw(im,'RGBA');w=(226,236,244,235);t=(200,218,234,150)
    [d.line([(x,0),(x,H)],fill=(255,255,255,12),width=2) for x in range(0,W,64)];[d.line([(0,y),(W,y)],fill=(255,255,255,12),width=2) for y in range(0,H,64)]
    def gear(cx,cy,R,n,a0=0,sp=5):
        p=[]
        for i in range(n):
            for o,r in((-.27,R*.93),(-.15,R*1.05),(.15,R*1.05),(.27,R*.93)):a=a0+(i+o)*2*pi/n;p.append((cx+r*cos(a),cy+r*sin(a)))
        d.line(p+[p[0]],fill=w,width=5,joint='curve');[d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=w,width=k) for r,k in((R*.78,4),(R*.27,4),(R*.13,4))]
        for i in range(sp):
            a=a0+i*2*pi/sp
            for q in(-1,1):b=.055*R;d.line([(cx+R*.262*cos(a)-q*b*sin(a),cy+R*.262*sin(a)+q*b*cos(a)),(cx+R*.775*cos(a)-q*b*sin(a),cy+R*.775*sin(a)+q*b*cos(a))],fill=w,width=4)
        for i in range(90):a=i*2*pi/90;b=a+.045;d.line([(cx+R*cos(a),cy+R*sin(a)),(cx+R*cos(b),cy+R*sin(b))],fill=t,width=3)
        for u,v in((1,0),(0,1)):
            for k in range(-14,14):q=R*1.22/14;d.line([(cx+u*k*q,cy+v*k*q),(cx+u*(k+.62)*q,cy+v*(k+.62)*q)],fill=t,width=2)
    gear(560,600,330,36,0);gear(560+330+165,600,165,18,pi/18+pi,4);gear(1055,600+165+110,110,12,.12,3)
    x0,x1=1400,1880   # the side view: shafts, bearings and the wheels edge on
    for y,R,x in((600,330,1520),(600,165,1660),(875,110,1760)):
        for q in(-26,26):d.line([(x+q,y-R*1.05),(x+q,y+R*1.05)],fill=w,width=4)
        for q in(-1.05,-.93,.93,1.05):d.line([(x-26,y+R*q),(x+26,y+R*q)],fill=w,width=4)
        for k in range(int(-R*.9),int(R*.9),22):d.line([(x-26,y+k+14),(x+26,y+k-14)],fill=t,width=2)
    for y in(600,875):[d.line([(x0,y+q),(x1,y+q)],fill=w,width=4) for q in(-20,20)];[d.line([(x0+k*40-30,y),(x0+k*40-6,y)],fill=t,width=2) for k in range(14)];[d.rectangle((x-24,y-44,x+24,y+44),outline=w,width=4) for x in(x0+30,x1-30)]
    def dim(a,b,s,o):   # a measure with its arrows
        (ax,ay),(bx,by)=a,b;d.line([a,b],fill=w,width=3)
        for (x,y),q in((a,1),(b,-1)):
            u,v=(q,0) if ay==by else (0,q);d.polygon([(x,y),(x+u*22-v*7,y+v*22-u*7),(x+u*22+v*7,y+v*22+u*7)],fill=w)
        d.text(((ax+bx)/2+o[0],(ay+by)/2+o[1]),s,font=F(50),fill=w,anchor='mm')
    dim((560,1010),(1055,1010),'2 ft 1 in',(0,34));[d.line([(x,y),(x,1030)],fill=t,width=2) for x,y in((560,960),(1055,1000))];dim((x0,1010),(x1,1010),'2 ft 4 in',(0,34));[d.line([(x,920),(x,1030)],fill=t,width=2) for x in(x0,x1)]
    d.text((560,180),'36 teeth',font=F(54),fill=w,anchor='mm');d.text((1090,365),'18 teeth',font=F(54),fill=w,anchor='mm');d.text((1220,930),'12',font=F(54),fill=w,anchor='mm')
    d.rectangle((40,40,W-40,H-40),outline=w,width=6);d.line([(40,1160),(W-40,1160)],fill=w,width=4);[d.line([(x,1160),(x,H-40)],fill=w,width=4) for x in(1180,1640)]
    d.text((90,1250),'GEAR DRIVE FOR LOOM NO. 7',font=F(84),fill=w,anchor='lm');d.text((1410,1250),'Sheet 3 of 12',font=F(58),fill=w,anchor='mm');d.text((1824,1250),'1896',font=F(84),fill=w,anchor='mm');save(im,'blue',(1024,690))
def reeds():   # reeds and yellow flags in still water, a low sun behind (our own drawing)
    W,H=1240,1840;y,x=np.mgrid[0:H,0:W].astype(float);t=np.clip(y/(H*.52),0,1)[...,None];A=np.array([232,196,128.])*(1-t)+np.array([222,140,92.])*t;A=np.where(((x-W*.62)**2+(y-H*.36)**2<150**2)[...,None],[246,222,150],A);w=y>H*.52;q=((y-H*.52)/(H*.48))[...,None];rip=(.5+.5*np.sin((y-H*.52)/(9+q[...,0]*26)*1.9+1.6*np.sin(x/170+y/90)))[...,None]
    A=np.where(w[...,None],(np.array([92,136,132.])*(1-q)+np.array([38,82,92.])*q)*(.86+.2*rip)+np.array([70,44,16.])*((np.abs(x-W*.62)<120+70*np.sin(y/21))[...,None]*(rip>.62)*(1-q)),A);im=Image.fromarray(np.clip(A,0,255).astype('u1'));d=ImageDraw.Draw(im);g=np.random.RandomState(8);ink=(44,52,44)
    d.polygon([(0,H*.52)]+[(i*W/40,H*.52-34-26*sin(i*.5)-14*sin(i*1.3)) for i in range(41)]+[(W,H*.52)],fill=(120,116,110));d.line([(0,H*.52),(W,H*.52)],fill=ink,width=5)
    def blade(x0,y0,l,b,wd,c):
        L=[];R=[]
        for i in range(31):s=i/30;px=x0+b*s**2.2;py=y0-l*s*(1-.10*s);hw=wd*(sin(pi*min(s*.92+.12,1))**.7);L.append((px-hw,py));R.append((px+hw,py))
        d.polygon(L+R[::-1],fill=c);d.line(L+R[::-1]+[L[0]],fill=ink,width=5,joint='curve')
    G=[(84,122,88),(110,140,86),(58,98,86),(134,150,92)]
    for i in range(26):x0=g.choice([g.uniform(-20,W*.42),g.uniform(W*.74,W+20)]);blade(x0,H*(.86+.12*g.rand()),g.uniform(700,1380),g.uniform(-190,190),g.uniform(12,24),G[g.randint(4)])
    for x0,l,b in((250,1180,70),(1010,1010,-90),(90,960,60)):
        px,py=x0+b,H*.92-l;d.line([(x0+b*(s/20)**2,H*.92-l*s/20) for s in range(21)],fill=(70,106,72),width=17)
        for a,r,c in((-2.5,120,(232,180,58)),(-.64,120,(232,180,58)),(-1.57,140,(244,204,92)),(2.45,130,(216,150,40)),(.69,130,(216,150,40)),(1.57,150,(236,186,70))):
            P=[(px+r*(.5+.5*cos(k))*cos(a)-r*.30*sin(k)*sin(a)*(1.2-.5*cos(k)),py+r*(.5+.5*cos(k))*sin(a)+r*.30*sin(k)*cos(a)*(1.2-.5*cos(k))) for k in np.linspace(0,2*pi,33)];d.polygon(P,fill=c);d.line(P,fill=ink,width=5)
        d.ellipse((px-20,py-20,px+20,py+20),fill=(150,84,34),outline=ink,width=4)
    for cx,cy,r in((560,1600,120),(760,1700,150),(480,1760,110),(690,1510,80)):d.pieslice((cx-r,cy-r*.36,cx+r,cy+r*.36),20,335,fill=(104,142,92),outline=ink,width=5)
    save(im,'reeds',(690,1024))
if __name__=='__main__':
    import sys
    for k in sys.argv[1:] or 'wmap solar leaves chalk blue reeds'.split():globals()[k]()
