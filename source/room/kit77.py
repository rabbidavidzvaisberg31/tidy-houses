"""Hats, shoes, ties, belts, jewelry, folded clothes and the furniture of a dressing room. All our own designs; nothing says for whom it is (kit6's namespace, after kit70)."""
K77=len(KIT12);_c7=lambda *a:np.array(a,float);GO7=(1,.86,.5);SV7=(.86,.87,.90);BK7=(.05,.05,.055)
HA,HB=.080,.099   # half the width and the length of a head
def _join7(m,mat,P,F,U,C,off=.0022):_two(m,mat,P,F,U,C,off=off)
# ---------- hats: a crown, a brim, a ribbon
def crown7(m,mat,C,H,tap=.90,rnd=.030,crease=0,pinch=0,a=HA,b=HB,nu=60,nv=30,tele=0,dome=0,back=0,uvs=1.):
    s=np.linspace(0,1,nv+1);Rr=[];Yy=[]
    for t in s:
        if dome:q=t*pi/2;r=np.cos(q)**dome;y=H*np.sin(q)
        elif t<.5:r=1+(tap-1)*(t/.5);y=(H-rnd)*t/.5
        elif t<.72:q=(t-.5)/.22*pi/2;k=rnd/b;r=tap-k*(1-np.cos(q));y=H-rnd+rnd*np.sin(q)
        else:r=(tap-rnd/b)*(1-(t-.72)/.28);y=H
        Rr.append(r);Yy.append(y)
    u,v,F=grid(nu,nv);i=np.round(v*nv).astype(int);R=np.array(Rr)[i];y=np.array(Yy)[i];g=u*2*pi;x=a*R*sg(np.sin(g),.95);z=b*R*sg(np.cos(g),.95);h=np.clip(y/H,0,1)
    if crease:y=y-crease*np.exp(-(x/.017)**2)*np.clip((h-.55)/.45,0,1)*np.clip(1-(np.abs(z+.005)/(b*.98))**4,0,1)
    if tele:rr=np.hypot(x/a,z/b);y=y-tele*np.exp(-((rr-.52)/.13)**2)*(h>.75)
    if pinch:k=np.exp(-((h-.80)/.26)**2)*np.exp(-((z-b*.62)/.028)**2);x=x*(1-pinch*k);y=y-.010*np.clip(z/b,0,1)*h
    if back:y=y+back*np.clip(-z/b,0,1)*h
    P=np.stack([x,y,z],1);_join7(m,mat,P,F[:,::-1],np.stack([u*.56*uvs,(y+v*.02)*uvs],1),C);return m
def brim7(m,mat,C,w,lift,a=HA,b=HB,nu=72,nv=8,edge=.0022,ec=None,em=None,uvs=1.):   # w(g): how wide, lift(g,t): how high, g=0 is the front
    u,v,F=grid(nu,nv);g=u*2*pi;W=w(g);y=lift(g,v);x=(a+W*v)*np.sin(g);z=(b+W*v)*np.cos(g);P=np.stack([x,y,z],1);_join7(m,mat,P,F[:,::-1],np.stack([x,z],1)*uvs,C,off=.0025)
    e=np.linspace(0,2*pi,nu+1);W=w(e);tube(m,em or mat,np.stack([(a+W)*np.sin(e),lift(e,np.ones_like(e))-.001,(b+W)*np.cos(e)],1),edge,7,ec if ec is not None else C)
def ribbon7(m,C,h=.030,y=.004,mat='satnn',a=HA,b=HB,bow=1,tap=.985):
    u,v,F=grid(60,3);g=u*2*pi;k=(1+(tap-1)*v);x=(a+.0025)*k*sg(np.sin(g),.95);z=(b+.0025)*k*sg(np.cos(g),.95);_join7(m,mat,np.stack([x,y+h*v,z],1),F[:,::-1],np.stack([u*.56,h*v],1),C,.001)
    if bow:   # a flat bow at the side
        for s in(-1,1):b0(m,mat,.006,h*.86,.026,a+.004,y+h/2,.002+s*.016,C,r=.002)
        b0(m,mat,.009,h*.95,.010,a+.0045,y+h/2,.002,_c7(*C)*.8,r=.002)
snap7=lambda f,s,k=0:(lambda g,t:(s*np.sin(g)**2*t**1.6 - f*np.clip(np.cos(g),0,1)**1.5*t**1.3 + k*np.clip(-np.cos(g),0,1)*t))   # sides up, front down
def fedora7(C=(1,1,1),R=(.30,.28,.28),w=.060,mat='wool',H=.112,sn=(.012,.018,.014)):m=M();crown7(m,mat,C,H,crease=.022,pinch=.22,tap=.88);brim7(m,mat,C,lambda g:w+0*g,snap7(*sn));ribbon7(m,R);return m
def homburg7():m=M();crown7(m,'wool',(1,1,1),.118,crease=.026,pinch=.08,tap=.90);brim7(m,'wool',(1,1,1),lambda g:.044+0*g,lambda g,t:(.006+.024*np.sin(g)**2)*t**2.4,edge=.0036,ec=(.55,.55,.56),em='satnn');ribbon7(m,(.30,.30,.32),h=.036);return m
def bowler7():m=M();crown7(m,'wool',(1,1,1),.122,dome=.55);brim7(m,'wool',(1,1,1),lambda g:.040+0*g,lambda g,t:(.003+.030*np.sin(g)**2)*t**2.2-.006*np.cos(g)**2*t,edge=.0034);ribbon7(m,(.35,.35,.36),h=.022,tap=.97);return m
def tophat7():m=M();crown7(m,'satnn',(1,1,1),.158,tap=1.0,rnd=.004);brim7(m,'satnn',(1,1,1),lambda g:.042+0*g,lambda g,t:(.024*np.sin(g)**2)*t**2-.006*np.cos(g)**2*t,edge=.0032);ribbon7(m,(.45,.45,.46),h=.040,tap=1.);return m
def boater7():m=M();crown7(m,'jute',(1.25,1.10,.80),.078,tap=1.0,rnd=.003,a=.083,b=.100);brim7(m,'jute',(1.25,1.10,.80),lambda g:.056+0*g,lambda g,t:0*g,edge=.003,a=.083,b=.100);ribbon7(m,(.10,.16,.34),h=.040,a=.083,b=.100,tap=1.);b0(m,'satnn',.0012,.012,.001,0,0,0);return m
def panama7():m=M();c=(1.42,1.34,1.14);crown7(m,'jute',c,.110,crease=.020,pinch=.20,tap=.90,uvs=2);brim7(m,'jute',c,lambda g:.068+0*g,snap7(.010,.016,.010),uvs=2);ribbon7(m,(.07,.07,.075),h=.034);return m
def sunhat7():
    m=M();c=(1.25,1.08,.78);crown7(m,'jute',c,.105,dome=.42);brim7(m,'jute',c,lambda g:.135+0*g,lambda g,t:-.034*t**1.4+.012*np.sin(g*5+1)*t**2,edge=.003);ribbon7(m,(1,1,1),h=.040,mat='cotton',tap=.95,bow=0)
    for s in(-1,1):leaf(m,(0,.026,-HB-.004),-pi/2+s*.5,-.25,.15,.040,(.9,.9,.9),droop=.8,sh='blade',mat='cotton')
    S(m,'cotton',.015,(0,.026,-HB-.006),n=12);return m
def western7():
    m=M();crown7(m,'wool',(1,1,1),.128,crease=.030,pinch=.30,tap=.84);brim7(m,'wool',(1,1,1),lambda g:.092+.012*np.cos(g)**2,lambda g,t:.066*np.sin(g)**2*np.abs(np.sin(g))*t**1.8-.014*np.cos(g)**2*t,edge=.0024);ribbon7(m,(.42,.26,.16),h=.014,mat='leather',bow=0);b0(m,'brass',.006,.016,.022,HA+.004,.012,.0,GO7,r=.002);return m
def flatcap7():
    m=M();n=52;u,v,F=grid(n,22);g=u*2*pi;q=v*pi/2;r=np.cos(q)**.62;x=.096*r*np.sin(g);z=.128*r*np.cos(g)+.010;y=.012+.058*np.sin(q)*(1-.42*np.clip(z/.13,0,1))-.010*np.clip(z/.13,0,1);k=np.clip(1-v*3,0,1)**2;x*=1-.16*k;z=z-.010*k*np.cos(g);P=np.stack([x,y,z],1);_join7(m,'hbton',P,F[:,::-1],np.stack([x*1.3,z*1.3],1),(1,1,1))
    u,v,F=grid(26,6);g=(u-.5)*2.1;P=np.stack([(.082+.046*v)*np.sin(g)*1.0,.010-.016*v**1.6-.004*np.sin(g)**2,(.100+.046*v)*np.cos(g)-.004],1);_join7(m,'hbton',P,F[:,::-1],np.stack([P[:,0]*1.3,P[:,2]*1.3],1),(.92,.92,.92),.004);u,v,F=grid(50,2);g=u*2*pi;_join7(m,'cotton',np.stack([.083*np.sin(g),.004+.012*v,.104*np.cos(g)+.004],1),F[:,::-1],np.stack([u*.5,v*.01],1),(.25,.23,.22),.001);return m
def newsboy7():
    m=M();u,v,F=grid(64,22);g=u*2*pi;q=v*pi/2;r=np.cos(q)**.45;w=1-.035*np.abs(np.sin(g*4))**.3*0-.030*(np.abs(np.sin(g*4))<.10)*(v<.95);x=.128*r*np.sin(g)*w;z=.134*r*np.cos(g)*w+.004;y=.020+.060*np.sin(q)+.004*np.sin(g*3+1)*np.cos(q);k=np.clip(1-v*3.4,0,1)**2;x*=1-.34*k;z*=1-.22*k;P=np.stack([x,y,z],1);_join7(m,'glenc',P,F[:,::-1],np.stack([x*1.4,z*1.4],1),(1,1,1));S(m,'glenc',.010,(0,.082,.004),sy=.6,n=14)
    u,v,F=grid(26,6);g=(u-.5)*2.1;P=np.stack([(.084+.050*v)*np.sin(g),.014-.020*v**1.6,(.102+.050*v)*np.cos(g)],1);_join7(m,'glenc',P,F[:,::-1],np.stack([P[:,0]*1.4,P[:,2]*1.4],1),(.92,.92,.92),.004);u,v,F=grid(50,2);g=u*2*pi;_join7(m,'glenc',np.stack([.084*np.sin(g),.002+.020*v,.103*np.cos(g)],1),F[:,::-1],np.stack([u*.5,v*.02],1),(.85,.85,.85),.0015);return m
def beret7():
    m=M();u,v,F=grid(56,20);g=u*2*pi;q=v*pi/2;r=np.cos(q)**.40;x=.136*r*np.sin(g)+.018*np.cos(q)*0+.016*np.sin(q);z=.136*r*np.cos(g);y=.018+.034*np.sin(q)-.016*np.clip(x/.13,0,1)+.004*np.sin(g*4)*np.cos(q);k=np.clip(1-v*3.6,0,1)**2;x*=1-.38*k;z*=1-.26*k;_join7(m,'wool',np.stack([x,y,z],1),F[:,::-1],np.stack([x,z],1),(1,1,1));T(m,'wool',[(.016,.050,0),(.017,.060,.002),(.021,.066,.003)],.003,k=3);u,v,F=grid(48,2);g=u*2*pi;_join7(m,'leather',np.stack([.085*np.sin(g),.002+.018*v,.101*np.cos(g)],1),F[:,::-1],np.stack([u*.5,v*.02],1),(.10,.09,.09),.0012);return m
def beanie7():
    m=M();u,v,F=grid(72,34);g=u*2*pi;q=np.clip(v-.18,0,1)/.82*pi/2;r=np.clip(np.cos(q),0,1)**.62;rb=.0022*np.sin(g*30);x=(.082+rb)*r*np.sin(g);z=(.098+rb)*r*np.cos(g);y=.118*np.sin(q)+v*.18/.18*.0+np.clip(v/.18,0,1)*.030;_join7(m,'knit',np.stack([x,y,z],1),F[:,::-1],np.stack([u*.56,v*.24],1),(1,1,1));u,v,F=grid(72,5);g=u*2*pi;b=.006+.004*np.sin(v*pi);rb=.0022*np.sin(g*30);_join7(m,'knit',np.stack([(.082+b+rb)*np.sin(g),.052*v,(.098+b+rb)*np.cos(g)],1),F[:,::-1],np.stack([u*.56,v*.05],1),(.93,.93,.93));[S(m,'knit',.020,(.010*np.cos(i*1.05),.156+.006*np.sin(i*2),.010*np.sin(i*1.05)),n=10) for i in range(6)];return m
def bucket7():m=M();crown7(m,'cotton',(1,1,1),.088,tap=.88,rnd=.010);brim7(m,'cotton',(1,1,1),lambda g:.056+0*g,lambda g,t:-.036*t**1.1,edge=.0022);[ring7(m,'cotton',HA+.056*t,HB+.056*t,-.036*t**1.1+.0025,.0008,(.8,.8,.8)) for t in(.3,.5,.7,.88)];return m
def ring7(m,mat,a,b,y,r,C,n=60,q=5):e=np.linspace(0,2*pi,n+1);tube(m,mat,np.stack([a*np.sin(e),0*e+y,b*np.cos(e)],1),r,q,C)
def snapback7():
    m=M();u,v,F=grid(60,20);g=u*2*pi;q=v*pi/2;r=np.cos(q)**.50;y=.118*np.sin(q)**.86;x=.086*r*np.sin(g);z=.100*r*np.cos(g);fr=np.cos(g)>.35;Fc=fr[F].mean(1)>.5;P=np.stack([x,y,z],1);U=np.stack([u*.56,v*.18],1);_join7(m,'cotton',P,F[Fc][:,::-1],U,(1,1,1));_join7(m,'cotton',P,F[~Fc][:,::-1],U,(.62,.62,.62));S(m,'cotton',.008,(0,.119,0),(.62,.62,.62),sy=.6,n=12)
    u,v,F=grid(26,7);g=(u-.5)*1.95;P=np.stack([(.082+.060*v)*np.sin(g)*1.05,.006+.0*v,.030+(.070+.072*v)*np.cos(g*.93)],1);_join7(m,'cotton',P,F[:,::-1],np.stack([P[:,0],P[:,2]],1),(.62,.62,.62),.005);[T(m,'cotton',[((.082+.060*t)*np.sin(a)*1.05,.0115,.030+(.070+.072*t)*np.cos(a*.93)) for a in np.linspace(-.9,.9,15)],.0008,k=2,C=(.9,.9,.9)) for t in(.35,.55,.75)]
    a=np.linspace(0,2*pi,11)[:-1]+pi/2;rr=np.where(np.arange(10)%2==0,.024,.0105);zf=lambda x,y:.100*np.sqrt(np.clip(1-np.clip(y/.118,0,1)**4.6,.02,1))**1.0*np.sqrt(1-(x/.086)**2)+.0045;P=np.vstack([[0,.050,zf(0,.050)],np.stack([rr*np.cos(a),.050+rr*np.sin(a),zf(rr*np.cos(a),.050+rr*np.sin(a))],1)]);m.add('cotton',P,np.array([[0,1+i,1+(i+1)%10] for i in range(10)]),P[:,:2],(1.5,1.1,.35));return m
def cloche7():
    m=M();crown7(m,'wool',(1,1,1),.140,dome=.42);brim7(m,'wool',(1,1,1),lambda g:.026+.020*np.clip(np.cos(g),0,1),lambda g,t:-.030*t-.010*np.clip(np.cos(g),0,1)*t,edge=.0026);ribbon7(m,(.62,.60,.60),h=.030,bow=0,tap=.97)
    for i in range(3):a=1.15+i*.0;S(m,'satnn',.021-.005*i,((HA+.004+.004*i)*np.sin(a+.25),.030,(HB+.004+.004*i)*np.cos(a+.25)),(.62-.1*i,.60-.1*i,.60-.1*i),n=14,sy=1)
    return m
def fascin7():   # a small disc worn at a tilt, with a spray of loops and feathers, on a headband
    m=M();T(m,'satnn',[(.078*np.sin(a),.10*np.cos(a)-.004,0) for a in np.linspace(-2.05,2.05,25)],.0032,k=1,n=7,C=(.6,.6,.6));o=M();L(o,'satnn',[(0,-.004),(.066,-.004),(.070,0),(.052,.012),(0,.016)],n=36);r7=np.random.RandomState(4)
    for i in range(5):a=i*1.25;T(o,'satnn',[(0,.014,0),(.030*np.cos(a),.046,.030*np.sin(a)),(.052*np.cos(a+.5),.030,.052*np.sin(a+.5)),(.030*np.cos(a+.9),.016,.030*np.sin(a+.9)),(0,.014,0)],.0042,k=5,n=6)
    for i in range(9):leaf(o,(0,.016,0),i*.7,.9+.3*r7.rand(),.13+.05*r7.rand(),.018,(.8,.8,.8),droop=1.5,sh='lance',mat='cotton')
    S(o,'gloss',.007,(0,.024,0),(1.1,1.08,1.0),n=12);m.merge(o,(.050,.078,.020),rz=-.55,rx=.15);return stand0(m)
def stand0(m):   # rest it on the ground
    y=min(np.asarray(P)[:,1].min() for l in m.p.values() for P,*_ in l);o=M();o.merge(m,(0,-y,0));return o
def tiara7():
    m=M();n=22;[T(m,'chrome' if 0 else 'steel',[((.076+d)*np.sin(a),y,(.080+d)*np.cos(a)) for a in np.linspace(-1.9,1.9,41)],.0016,k=1,n=6) for y,d in((.002,0),(.009,.0005))]
    for i in range(n):
        a=-1.75+3.5*i/(n-1);h=.012+.040*np.exp(-(a/.75)**2)*(1 if i%2 else .72);p=lambda y,d=0:((.076+d)*np.sin(a),y,(.080+d)*np.cos(a));T(m,'steel',[p(.008),p(.008+h*.5,.003),p(.008+h)],.0011,k=3,n=5);S(m,'gloss' if i%2 else 'steel',.0034 if i%2 else .0022,p(.010+h),(1.1,1.12,1.18),n=9)
        if i<n-1:b=a+3.5/(n-1)/2;T(m,'steel',[p(.009),((.077)*np.sin(b),.009+h*.42,.081*np.cos(b)),((.076)*np.sin(b+.08),.009,.080*np.cos(b+.08))],.0009,k=4,n=5)
    S(m,'gloss',.0062,(0,.034,.083),(.25,.40,.95),sy=1.3,n=12);return m
def coronet7():
    m=M();L(m,'brass',[(.080,0),(.086,.002),(.086,.026),(.080,.028)],C=GO7,n=48);L(m,'velvet',[(.078,.004),(.080,.030),(.070,.062),(.040,.080),(0,.084)],n=40,sm=3)
    for i in range(8):a=i*pi/4;C=[(.75,.05,.12),(.08,.22,.75),(.05,.5,.25),(1.1,1.08,1.0)][i%4];S(m,'gloss',.0065,(.087*np.sin(a),.014,.087*np.cos(a)),C,sy=1.2,n=12);T(m,'brass',[(.084*np.sin(a),.026,.084*np.cos(a)),(.090*np.sin(a),.050,.090*np.cos(a)),(.086*np.sin(a),.066,.086*np.cos(a))],.0042,k=4,C=GO7);S(m,'brass',.0085,(.086*np.sin(a),.072,.086*np.cos(a)),GO7,n=12);b=a+pi/8;S(m,'gloss',.005,(.088*np.sin(b),.034,.088*np.cos(b)),(1.1,1.08,1.0),n=10)
    [T(m,'brass',[(.084*np.sin(a),.050,.084*np.cos(a)),(.060*np.sin(a),.094,.060*np.cos(a)),(0,.102,0),(-.060*np.sin(a),.094,-.060*np.cos(a)),(-.084*np.sin(a),.050,-.084*np.cos(a))],.0045,k=6,C=GO7) for a in(0,pi/2)];S(m,'brass',.013,(0,.114,0),GO7,n=16);u,v,F=grid(40,4);g=u*2*pi;_join7(m,'teddy',np.stack([(.086+.006*np.sin(v*pi))*np.sin(g),-.006+.020*v-.008,(.086+.006*np.sin(v*pi))*np.cos(g)],1),F[:,::-1],np.stack([u*.5,v*.03],1),(1.2,1.2,1.18),.001);return stand0(m)
# ---------- shoes. A pair stands heel to the back, toes to +z
def last7(H=0):   # half width, sideways drift and height of the sole, from heel (0) to toe (1)
    wd=lambda u:np.interp(u,[0,.10,.18,.38,.62,.75,.84,1],[.028,.0285,.029,.026,.040,.041,.0375,.030])*np.sqrt(np.clip(1-np.clip((.10-np.asarray(u,float))/.10,0,1)**2,0,1))*np.sqrt(np.clip(1-np.clip((np.asarray(u,float)-.82)/.18,0,1)**2.2,0,1));cx=lambda u:.006*np.sin(np.clip(u,0,1)*pi)*np.where(u>.4,1,.4)
    hs=lambda u:H*(1-1/(1+np.exp(-(u-.36)*13)))/(1-1/(1+np.exp(4.68))) if H else 0*u;return wd,cx,hs
def upper7(m,mat,C,ht,H=0,Ln=.285,op=(.05,.42),rim=.55,lin=(.55,.42,.30),pt=1.,base=.012,nu=54,nv=26,trim=None,wk=1.,toe=None):   # ht(u): height above the sole; op: where the foot goes in; toe: (start,colour) for a cap
    wd,cx,hs=last7(H);u,v,F=grid(nu,nv);u=.5-.5*np.cos(np.pi*u);a=v*pi;w=wd(u)*wk*np.where(u>.6,1-(1-pt)*((u-.6)/.4),1);z=(u-.40)*Ln;h=ht(u);P=np.stack([cx(u)+w*np.cos(a)*(1-.10*np.sin(a)),base+hs(u)+h*np.sin(a)**.80,z],1);um,vm=u[F].mean(1),v[F].mean(1)
    k=np.clip(np.minimum((um-op[0])/.05,(op[1]-um)/.10),0,1)**.5 if op else 0*um;hole=(np.abs(np.cos(vm*pi))<rim*k) if op else np.zeros(len(F),bool);U=np.stack([z,a*.05],1);C=_c7(*C)
    G=F[~hole];cc=np.repeat(C[None],len(P),0)
    if toe:cc=np.where((u>toe[0])[:,None],_c7(*toe[1])[None],cc)
    N=smooth(P,G);j=np.argmax(N[:,1]*0+np.abs(P[:,0]-cx(u))*(u>.5)*(u<.8))
    if N[j,0]*(P[j,0]-cx(u[j]))<0:G=G[:,::-1];N=-N
    m.add(mat,P+N*.0012,G,U,cc,N);m.add('leather',P-N*.0012,G[:,::-1],U,lin,-N)
    if op:   # a bound edge round the opening
        q=.5-.5*np.cos(np.pi*np.linspace(0,1,41));ue=np.concatenate([op[0]+(op[1]-op[0])*q,op[1]-(op[1]-op[0])*q[1:]]);s=np.concatenate([np.ones(41),-np.ones(40)]);kk=np.clip(np.minimum((ue-op[0])/.05,(op[1]-ue)/.10),0,1)**.5;ca=s*rim*kk;sa=np.sqrt(1-ca**2);w=wd(ue)*wk;E=np.stack([cx(ue)+w*ca*(1-.10*sa),base+hs(ue)+ht(ue)*sa**.80,(ue-.40)*Ln],1);tube(m,trim or mat,E,.0021,7,C*.85)
        ui,vi,Fi=grid(14,2);uu=op[0]+.01+(op[1]+.22-op[0])*ui;m.add('leather',np.stack([cx(uu)+(vi-.5)*2*wd(uu)*.90,base+hs(uu)+.004,(uu-.40)*Ln],1),Fi[:,::-1],np.stack([uu,vi*.05],1),_c7(*lin)*1.15)
def sole7(m,mat,C,t=.010,H=0,Ln=.285,ex=.003,lift=0,wk=1.,pt=1.,nu=40):
    wd,cx,hs=last7(H);T_=t if callable(t) else (lambda u:t+0*u);P=[];F=[]
    U_=.5-.5*np.cos(np.pi*np.linspace(0,1,nu+1))
    for i,u in enumerate(U_):
        w=(wd(u)*wk*(1-(1-pt)*max(0,(u-.6)/.4))+ex*min(1,20*u,20*(1-u)));z=(u-.40)*(Ln+2*ex)-.2*ex*0;y=hs(u)+lift;c=cx(u);P+=[(c-w,y,z),(c+w,y,z),(c+w,y+T_(u),z),(c-w,y+T_(u),z)]
    for i in range(nu):
        a=4*i;b=a+4
        for j in range(4):k=(j+1)%4;F+=[[a+j,b+j,b+k],[a+j,b+k,a+k]]
    P=np.array(P,float);F=np.array(F);F=F[np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)>1e-10];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);o=(n*(P[F].mean(1)-np.array([0,P[:,1].mean(),P[:,2].mean()]))).sum(1)
    if o.sum()<0:F=F[:,::-1]
    m.add(mat,P,F,P[:,[0,2]],C,flat(P,F))
def lace7(m,n,ht,u0,u1,C=(1,1,1),Ln=.285,H=0,base=.012,w=.016,mat='cotton',bow=True,r=.0018):
    wd,cx,hs=last7(H)
    for i in range(n):
        u=u0+(u1-u0)*i/(n-1);y=base+hs(u)+ht(u);z=(u-.40)*Ln;T(m,mat,[(cx(u)-w,y-.004,z),(cx(u),y+.0035,z),(cx(u)+w,y-.004,z)],r,k=4,n=6,C=C)
    if bow:u=u0;y=base+hs(u)+ht(u)+.004;z=(u-.40)*Ln;[T(m,mat,[(cx(u),y,z),(cx(u)+s*.018,y+.008,z+.006),(cx(u)+s*.030,y-.002,z+.004),(cx(u)+s*.016,y+.001,z+.001),(cx(u),y,z)],r,k=5,n=6,C=C) for s in(-1,1)];[T(m,mat,[(cx(u),y,z),(cx(u)+s*.016,y,z+.014),(cx(u)+s*.024,y-.008,z+.022)],r,k=4,n=6,C=C) for s in(-1,1)]
I7=lambda *q:(lambda u:np.interp(u,q[0],q[1]))
def pair7(f,gap=.056,ry=.07):
    def g():
        m=M()
        for s in(-1,1):
            o=M();f(o);q=M()
            for k,l in o.p.items():
                for P,F,U,C,N in l:P=np.asarray(P,float)*[s,1,1];q.add(k,P,F if s>0 else F[:,::-1],U,C,None if N is None else np.asarray(N,float)*[s,1,1])
            m.merge(q,(s*gap,0,0),ry=s*ry)
        return stand0(m)
    return g
LOW7=I7([0,.05,.25,.42,.55,.75,.92,1],[.052,.060,.046,.050,.048,.036,.026,.012])
def heelb7(m,C,h=.022,mat='black'):b0(m,mat,.052,h,.060,.001,h/2,-.082,C,r=.004)
def oxford7(cap=True,brogue=False):
    def f(m):
        sole7(m,'leather',(.20,.13,.09),.006,lift=.006);heelb7(m,(.10,.08,.07),.012,'plas');upper7(m,'leather',(1,1,1),LOW7,base=.012,toe=(.80,(.93,.93,.93)) if cap else None);lace7(m,4,LOW7,.45,.60,(.30,.24,.20))
        u=np.linspace(0,1,17);wd,cx,hs=last7();[T(m,'leather',[(cx(q)+wd(q)*np.cos(a)*1.02,.012+LOW7(q)*np.sin(a)**.8*1.02+.0012,(q-.40)*.285) for a in np.linspace(.12,pi-.12,17)],.0010,k=1,n=5,C=(.7,.7,.7)) for q in((.80,.45) if cap else (.45,))]
        if brogue:[S(m,'black',.0013,(cx(.77)+wd(.77)*np.cos(a)*1.03,.012+LOW7(.77)*np.sin(a)**.8*1.03+.0014,(.77-.40)*.285+.006*np.cos(a*7)),BK7,n=6) for a in np.linspace(.3,pi-.3,17)]
    return f
def loafer7(tassel=False):
    def f(m):
        h=I7([0,.05,.25,.44,.55,.75,.92,1],[.050,.056,.040,.044,.044,.036,.028,.012]);sole7(m,'leather',(.22,.15,.10),.006,lift=.005);heelb7(m,(.10,.08,.07),.011,'plas');upper7(m,'leather',(1,1,1),h,op=(.05,.50),base=.011);wd,cx,hs=last7()
        T(m,'leather',[(cx(u)+s*wd(u)*.72,.011+h(u)*.80,(u-.4)*.285) for s,us in((1,np.linspace(.50,.86,9)),(-1,np.linspace(.86,.50,9))) for u in us],.0022,k=3,n=6,C=(.85,.85,.85));u,v,F=grid(16,3);a=(.06+.88*u)*pi;q=.53+.07*v;P=np.stack([cx(q)+wd(q)*np.cos(a)*1.05,.0125+h(q)*np.sin(a)**.8*1.05+.0015,(q-.4)*.285],1);_two(m,'leather',P,F[:,::-1],np.stack([u*.1,v*.02],1),(.92,.92,.92),off=.001)
        if tassel:[T(m,'leather',[(cx(.55)+s*.004,.060,.043),(cx(.6)+s*.009,.056,.062+.002*i)],.0022,k=2,n=6,C=(.8,.8,.8)) for s in(-1,1) for i in range(3)]
        else:b0(m,'black',.014,.0015,.006,.006,.0605,.047,BK7,r=.0005,rx=.12)
    return f
def boot7(hs_=.16,mat='leather',C=(1,1,1),lace=0,heel=.020,sw=(.036,.046),elastic=False,western=False,sole=((.10,.09,.085),.012),fur=False,H=0,cut=0):
    def f(m):
        h=I7([0,.05,.25,.42,.55,.75,.92,1],[.070,.078,.074,.070,.054,.040,.032,.014]);t=sole[1];sole7(m,'plas',sole[0],t,lift=0 if H else heel*.35,H=H);y0=t+(0 if H else heel*.35)
        if H:L(m,'plas',[(.014,0),(.017,.002),(.024,H*.98)],c=(.001,0,-.086),C=sole[0],n=20)
        else:heelb7(m,sole[0],heel*.9,'plas')
        upper7(m,mat,C,h,op=None,base=y0,H=H);n=40;u,v,F=grid(n,18);g=u*2*pi;Y=.045+(hs_-.045)*v+H;a=np.interp(v,[0,.25,.6,1],[.030,.031,.034*sw[0]/.036,sw[0]]);b=np.interp(v,[0,.25,.6,1],[.046,.040,.041*sw[1]/.046,sw[1]]);zc=np.interp(v,[0,.3,1],[-.060,-.066,-.066]);y=Y+y0*0
        if western:y=y+(.020*np.cos(2*g)**2*np.sign(np.cos(2*g))-.006)*np.clip((v-.7)/.3,0,1)
        if cut:y=y-cut*np.clip(np.cos(g),0,1)**2*np.clip((v-.7)/.3,0,1)*0
        P=np.stack([a*np.sin(g),y,zc+b*np.cos(g)],1);_two(m,mat,P,F[:,::-1],np.stack([u*.24,Y],1),C,off=.003);top=P[np.abs(v-1)<1e-6];tube(m,mat,top,.0028,7,_c7(*C)*.85)
        if elastic:
            for s in(-1,1):u,v,F=grid(8,10);g=(u-.5)*.9+s*pi/2;yy=.055+(hs_-.062)*v;w=(.35+.65*v);g=(u-.5)*.95*w+s*pi/2;P=np.stack([.0372*np.sin(g)*np.interp(v,[0,1],[.90,1.03]),yy,-.066+.043*np.cos(g)],1);_two(m,'cord',P,F[:,::-1],np.stack([u*.05,yy],1),(.10,.10,.10),off=.001)
            T(m,mat,[(0,hs_-.006,-.112),(0,hs_+.022,-.120),(0,hs_+.022,-.114),(0,hs_-.010,-.108)],.0026,k=4,C=C)
        if lace:
            for i in range(lace):
                q=i/(lace-1);yy=.062+(hs_-.085)*q+H;zz=np.interp(q,[0,.35,1],[.026,-.016,-.022]);yy=np.interp(q,[0,.25,1],[.070,.088,hs_-.012])+H;T(m,'cotton',[(-.017,yy-.002,zz-.004),(0,yy+.002,zz+.005),(.017,yy-.002,zz-.004)],.0021,k=3,n=6,C=(.55,.42,.24) if mat!='plas' else (1,1,1));[S(m,'brass',.0026,(s*.018,yy-.001,zz-.003),n=7) for s in(-1,1)]
            [T(m,'cotton',[(0,hs_-.010+H,-.018),(s*.022,hs_-.004+H,-.008),(s*.030,hs_-.020+H,-.010),(0,hs_-.012+H,-.018)],.002,k=4,n=6,C=(.55,.42,.24)) for s in(-1,1)]
        if fur:u,v,F=grid(40,6);g=u*2*pi;_two(m,'teddy',np.stack([(sw[0]+.010*np.sin(v*pi)+.003)*np.sin(g),hs_-.030+.045*v,-.066+(sw[1]+.010*np.sin(v*pi)+.003)*np.cos(g)],1),F[:,::-1],np.stack([u*.3,v*.05],1),(1.15,1.10,1.0),off=.002)
        if western:
            [T(m,'cotton',[(s*(np.interp((.13+.12*t-.045)/(hs_-.045),[0,.25,.6,1],[.030,.031,.034*sw[0]/.036,sw[0]])+.0035)*np.cos(a),.13+.12*t,-.066+(np.interp((.13+.12*t-.045)/(hs_-.045),[0,.25,.6,1],[.046,.040,.041*sw[1]/.046,sw[1]])+.0035)*np.sin(a)) for t,a in zip(np.linspace(0,1,13),(.30*k-.25)+.35*np.sin(np.linspace(0,2*pi,13)))],.0011,k=2,n=5,C=(1.3,1.1,.75)) for s in(-1,1) for k in(0,1,2)]
            [T(m,mat,[(s*sw[0]*.98,hs_+.010,-.066-.008),(s*(sw[0]+.004),hs_+.030,-.066),(s*sw[0]*.98,hs_+.010,-.066+.008)],.003,k=4,C=C) for s in(-1,1)]
    return f
def sneak7(high=False,chunk=False,C2=(1.25,1.25,1.22)):
    def f(m):
        h=I7([0,.05,.22,.40,.55,.75,.92,1],[.070,.082,.066 if not high else .080,.070,.056,.042,.034,.016]);t=.030 if chunk else .020;sole7(m,'plas',(1.12,1.12,1.10),(lambda u:t+.010*np.exp(-(u/.25)**2)) if chunk else t,ex=.006);sole7(m,'plas',(.55,.42,.30) if not chunk else (.25,.25,.27),.004,ex=.0065);b=t+(.003 if not chunk else .005)
        if chunk:T(m,'plas',[(wx,.018+.004*np.sin(i*1.3),z) for i,(wx,z) in enumerate([(s*(last7()[0](u)+.0075)+last7()[1](u),(u-.4)*.285) for s,us in((1,np.linspace(.05,.95,14)),(-1,np.linspace(.95,.05,14))) for u in us])],.0022,k=3,n=6,C=(.35,.55,.85))
        upper7(m,'canvas' if not chunk else 'leather',(1,1,1),h,base=b,op=(.05,.45),toe=(.84,C2) if not chunk else (.80,(.80,.80,.80)),rim=.58);lace7(m,5,h,.49,.70,(1.2,1.2,1.18),base=b,w=.018,r=.0023);wd,cx,hs=last7()
        if high:
            u,v,F=grid(40,12);g=u*2*pi;keep=~((np.abs(np.angle(np.exp(1j*g[F].mean(1))))<.42));Y=.070+.060*v;P=np.stack([np.interp(v,[0,.3,1],[.031,.031,.036])*np.sin(g),Y,-.062+np.interp(v,[0,.4,1],[.044,.040,.042])*np.cos(g)],1);_two(m,'canvas',P,F[keep][:,::-1],np.stack([u*.24,Y],1),(1,1,1),off=.003);T(m,'canvas',[(.036*np.sin(a),.130,-.062+.042*np.cos(a)) for a in np.linspace(.42,2*pi-.42,31)],.0026,k=1,C=(.85,.85,.85));[T(m,'cotton',[(-.017,.080+.011*i,-.022-.001*i),(0,.083+.011*i,-.014-.001*i),(.017,.080+.011*i,-.022-.001*i)],.0022,k=3,n=6,C=(1.2,1.2,1.18)) for i in range(5)];b0(m,'canvas',.022,.062,.004,0,.106,-.0245,(.9,.9,.9),r=.0015,rx=-.08);cX=S(m,'plas',.012,(.034,.098,-.062),(1.15,1.15,1.12),sx=.25,n=16)
        else:
            for s in(-1,1):   # a bar of colour on the side
                P=[];us=np.linspace(.22,.62,9)
                for i,q in enumerate(us):
                    for e in(0,1):a=(.34+.30*e+.18*(i/8)*(1-2*e)*.0)*1.0;P.append((cx(q)+s*(wd(q)*np.cos(a)*(1-.1*np.sin(a))+.0022),b+h(q)*np.sin(a)**.8,(q-.4)*.285+.02*e))
                F=np.array([[2*i,2*i+2,2*i+1] for i in range(8)]+[[2*i+1,2*i+2,2*i+3] for i in range(8)]);P=np.array(P);_two(m,'leather',P,F if s<0 else F[:,::-1],P[:,[2,1]],(.12,.20,.42) if not chunk else (.85,.30,.22),off=.0008)
            b0(m,'leather',.030,.026,.004,0,b+.062,-.1135,(.12,.20,.42) if not chunk else (.85,.30,.22),r=.0015)
    return f
def pump7(H=.075,thin=True,mat='leather',pt=.55,strap=False,plat=0):
    def f(m):
        h=I7([0,.05,.25,.45,.62,.78,.92,1],[.050,.052,.030,.026,.034,.032,.026,.010]);sole7(m,'leather',(.16,.12,.10),.004+0*H,H=H,pt=pt,ex=.0005,lift=plat)
        if plat:sole7(m,mat,(.9,.9,.9),lambda u:plat*(u>.45)+.0001+0*u,ex=.0008,pt=pt)
        upper7(m,mat,(1,1,1),h,op=(.045,.72),rim=.80,H=H,pt=pt,base=.004+plat,wk=.94);r=(.0048,.019) if thin else (.017,.024);L(m,mat,[(r[0],0),(r[0]*1.05,.004),(r[0]*1.15+.001,(H+plat)*.45),(r[1],(H+plat)*1.0+.004)],c=(.001,0,-.092),C=(.9,.9,.9),n=20,sm=3)
        if strap:T(m,mat,[(.030,.040+H,-.080),(.027,.085+H*.92,-.066),(0,.092+H*.90,-.028),(-.027,.085+H*.92,-.066),(-.026,.040+H,-.080)],.0032,k=6,n=7);S(m,'brass',.005,(.028,.080+H*.92,-.062),n=10,sx=.4)
    return f
def flat7(m):
    h=I7([0,.05,.25,.45,.62,.78,.92,1],[.040,.042,.028,.026,.034,.032,.028,.012]);sole7(m,'leather',(.18,.13,.10),.005,ex=.0015);upper7(m,'leather',(1,1,1),h,op=(.045,.70),rim=.80,base=.005);wd,cx,hs=last7();[T(m,'satnn',[(cx(.72),.040,.090),(cx(.72)+s*.014,.047,.092),(cx(.72)+s*.018,.038,.093),(cx(.72),.039,.092)],.0024,k=4,n=6,C=(.9,.9,.9)) for s in(-1,1)]
def espad7(m):
    h=I7([0,.05,.25,.45,.62,.78,.92,1],[.046,.050,.040,.042,.042,.036,.030,.014]);sole7(m,'jute',(1.1,.95,.70),.020,ex=.005);[T(m,'jute',[(s*(last7()[0](u)+.0065)+last7()[1](u),y,(u-.4)*.285) for s,us in((1,np.linspace(.02,.98,16)),(-1,np.linspace(.98,.02,16))) for u in us],.0026,k=2,n=6,C=(1.0,.85,.60)) for y in(.005,.011,.017)];upper7(m,'canvas',(1,1,1),h,op=(.05,.52),base=.020)
def slide7(kind='slide'):
    def f(m):
        wd,cx,hs=last7();t=.024 if kind!='flip' else .016;sole7(m,'plas' if kind!='sandal' else 'leather',(1,1,1) if kind!='sandal' else (.42,.28,.18),t,ex=.007)
        def band(u0,u1,h,mat='plas',C=(.92,.92,.92),w=1.12):u,v,F=grid(20,4);a=u*pi;q=u0+(u1-u0)*v;P=np.stack([cx(q)+(wd(q)*w)*np.cos(a),t-.004+h*np.sin(a)**.75,(q-.4)*.285+.0*v],1);_two(m,mat,P,F[:,::-1],np.stack([u*.12,v*(u1-u0)*.28],1),C,off=.003)
        if kind=='slide':band(.50,.80,.052);[band(.56+.07*i,.585+.07*i,.0545,C=(1.5,1.5,1.5),w=1.16) for i in range(3)]
        elif kind=='flip':[T(m,'plas',[(cx(.80)-.004,t-.002,.112),(cx(.76)-.003,t+.022,.100),(cx(.6)+s*.030,t+.030,.050),(cx(.42)+s*.031,t-.004,.004)],.0050,k=6,n=8,C=(.75,.75,.75)) for s in(-1,1)]
        else:[band(a,b,h,'leather',(1,1,1)) for a,b,h in((.68,.80,.044),(.46,.56,.052))];band(.10,.14,.090,'leather',(1,1,1));[b0(m,'brass',.004,.014,.014,cx(q)+s_,t+y,(q-.4)*.285,GO7,r=.001) for q,s_,y in((.51,.036,.030),)]
    return f
def slip7(m):
    h=I7([0,.05,.25,.45,.60,.78,.92,1],[.018,.020,.018,.030,.056,.052,.040,.020]);sole7(m,'plas',(.42,.36,.32),.012,ex=.005);upper7(m,'wool',(1,1,1),h,op=(.0,.60),rim=.97,base=.012);wd,cx,hs=last7();u,v,F=grid(24,5);a=u*pi;q=.50+.055*v;P=np.stack([cx(q)+(wd(q)+.004+.008*np.sin(v*pi))*np.cos(a),.012+(.040+.012*np.sin(v*pi))*np.sin(a)**.8+.006,(q-.4)*.285],1);_two(m,'teddy',P,F[:,::-1],np.stack([u*.12,v*.03],1),(1.15,1.1,1.0),off=.002)
# ---------- ties, belts, gloves: hung on a hook by themselves, or lying in a drawer
def tier7():   # a rack for the wall with eight ties and two bow ties
    m=M();b0(m,'walnut',.50,.045,.018,0,.60,.009,r=.004);cy(m,'brass',.004,.46,(-.23,.598,.050),GO7,rz=-pi/2,n=12);[T(m,'brass',[(s*.225,.60,.016),(s*.225,.598,.050)],.004,n=8,C=GO7) for s in(-1,1)]
    K=[('satnn',(.10,.20,.42)),('pinst',(.45,.10,.14)),('dflor',(1,1,1)),('polka',(.30,.42,.75)),('satnn',(.55,.40,.10)),('glenc',(.75,.75,.8)),('awnst',(.25,.55,.40)),('knit',(.32,.34,.40))]
    for i,(k,C) in enumerate(K):
        x=-.20+.057*i;L1,L2=.46+.012*((i*3)%4),.40+.02*(i%3)
        for Lq,z,w,s in((L1,.0575,.034,1),(L2,.0425,.020,-1)):
            u,v,F=grid(4,16);ww=np.interp(v,[0,.12,.90,1],[.015,.016,w,.001]);y=.603-v*Lq;P=np.stack([x+(u-.5)*2*ww*.76,y,z+s*(.004*(1-(u*2-1)**2)+.004*np.sin(v*6+i))],1);_two(m,k,P,F[:,::-1],np.stack([(u-.5)*2*ww+y*.6,y],1),C,off=.0012)
        T(m,k,[(x,.602,.043),(x,.606,.050),(x,.602,.057)],.0052,k=4,n=8,C=C)
    return m
def ties7():   # rolled ties standing in a box with twelve places
    m=M();b0(m,'walnut',.34,.012,.26,0,.006,0,r=.002);[b0(m,'walnut',.34,.06,.010,0,.036,s*.125,r=.002) for s in(-1,1)];[b0(m,'walnut',.010,.06,.24,s*.165,.036,0,r=.002) for s in(-1,1)];[b0(m,'walnut',.004,.045,.24,-.0825+.0825*i,.034,0,r=.001) for i in range(3)];[b0(m,'walnut',.33,.045,.004,0,.034,-.04+.08*i,r=.001) for i in range(2)];K=['satnn','pinst','dflor','polka','brokd','glenc','awnst','knit','hound','satnn','bretn','hbton'];CC=[(.10,.20,.42),(.45,.10,.14),(1,1,1),(.30,.42,.75),(.7,.2,.25),(.75,.75,.8),(.25,.55,.40),(.32,.34,.40),(1,1,1),(.55,.40,.10),(1,1,1),(.6,.5,.4)]
    for i in range(12):
        x=-.124+.0825*(i%4);z=-.08+.08*(i//4);a=np.linspace(0,5*pi,46);r=.007+.0036*a/(pi)*1.25;P=np.stack([x+r*np.cos(a),0*a+.012,z+r*np.sin(a)],1);u,v,F=grid(45,2);j=np.round(u*45).astype(int);Q=P[j]+np.stack([0*v,v*.052,0*v],1);_two(m,K[i],Q,F,np.stack([u*.7,v*.05],1),CC[i],off=.0028)
    return m
def bows7():
    m=M()
    for i,(k,C) in enumerate([('satnn',(.05,.05,.055)),('velvet',(.40,.06,.10)),('polka',(.30,.42,.75)),('plaid',(1,1,1))]):q=M();bow7(q,k,C,z=.004,y=0);m.merge(lay('x',q,.005),(-.10+.20*(i%2),0,-.035+.07*(i//2)),ry=.12*((i*3)%4-1.5))
    HSPOT.pop('x',0);return stand0(m)
def belt7(coil=True):
    def f():
        m=M();a=np.linspace(0,4.2*pi,90);r=.030+.0045*a/pi*1.15;P=np.stack([r*np.cos(a),0*a,r*np.sin(a)],1);u,v,F=grid(89,2);j=np.round(u*89).astype(int);Q=P[j]+np.stack([0*v,v*.034,0*v],1);_two(m,'leather',Q,F,np.stack([u*1.,v*.034],1),(1,1,1),off=.0032);tube(m,'leather',P+[0,.034,0],.0017,5,(.8,.8,.8));e=P[-1];t=(P[-1]-P[-2]);an=np.arctan2(t[0],t[2]);o=M();[b0(o,'brass',*q,C=GO7,r=.0015) for q in((.004,.044,.006,0,.017,.0),(.004,.044,.006,0,.017,.042),(.004,.006,.046,0,.039,.021),(.004,.006,.046,0,-.005,.021),(.004,.004,.040,.002,.017,.020))];m.merge(o,tuple(e),ry=an);return stand0(m)
    return f
def beltw7():   # belts on a wall rack
    m=M();b0(m,'black',.44,.030,.012,0,1.02,.006,BK7,r=.003)
    for i,(k,C) in enumerate([('leather',(.12,.10,.10)),('leather',(.42,.24,.13)),('canvas',(.25,.33,.45)),('leather',(.70,.50,.32)),('canvas',(.60,.58,.40)),('leather',(.45,.10,.12))]):
        x=-.18+.072*i;T(m,'black',[(x,1.02,.010),(x,1.018,.044),(x,1.030,.048)],.0035,k=3,C=BK7);Lq=.92+.03*((i*2)%3);u,v,F=grid(2,20);y=1.012-v*Lq;w=np.interp(v,[0,.96,1],[.017,.017,.006]);P=np.stack([x+(u-.5)*2*w,y,.032-.014*v+.004*np.sin(v*5+i)],1);_two(m,k,P,F[:,::-1],np.stack([(u-.5)*.034,y],1),C,off=.0032);[b0(m,'brass' if i%2 else 'steel',a,b,.005,x+dx,1.022+dy,.034,GO7 if i%2 else SV7,r=.0015) for a,b,dx,dy in((.046,.005,0,.020),(.046,.005,0,-.020),(.005,.044,.021,0),(.005,.044,-.021,0))];[S(m,'black',.0016,(x,1.012-Lq*(.80+.03*j),.022),BK7,n=6) for j in range(5)]
    return m
def scarf7(id,mat='wool',C=(1,1,1),L_=.86,fr=True):   # doubled over a hook
    def f():
        m=M();T(m,'steel',[(0,-.0,0),(0,.004,0)],.0005)
        for s,z in((-1,-.014),(1,.014)):
            u,v,F=grid(22,30);w=np.interp(v,[0,.12,.5,1],[.030,.055,.085,.095]);x=(u-.5)*2*w+s*.030*v;y=-.005-v*(L_-.06*(s>0));zz=z*np.interp(v,[0,.2,1],[.4,1,1.5])+(.011*np.sin(u*13+s)+.005*np.sin(u*24+v*4))*np.interp(v,[0,.3,1],[.7,1,.8]);_two(m,mat,np.stack([x,y,zz],1),F[:,::-1],np.stack([(u-.5)*.34,y],1),C,off=.003)
            if fr:[T(m,mat,[((q-.5)*.19+s*.030,-.005-(L_-.06*(s>0)),z*1.5+.011*np.sin(q*13+s)),((q-.5)*.19+s*.030+.003*np.sin(q*40),-.045-(L_-.06*(s>0)),z*1.5+.011*np.sin(q*13+s))],.0019,n=5,C=C) for q in np.linspace(.02,.98,20)]
        T(m,mat,[(0,-.012,-.010),(0,.006,0),(0,-.012,.010)],.018,k=5,n=12,C=C);o=lay(id,m,.03);HSPOT[id]=[0,.03,.010];return o
    return f
def scarff7():   # a silk square folded, and one rolled
    m=M();[b0(m,'bflor',.20-.004*i,.005,.20-.003*i,.001*i,.0035+.0055*i,.001*i,r=.0024) for i in range(3)];q=M()
    a=np.linspace(0,7*pi,60);r=.005+.0022*a/pi;u,v,F=grid(59,2);j=np.round(u*59).astype(int);P=np.stack([r*np.cos(a),r*np.sin(a),0*a],1)[j]+np.stack([0*v,0*v,(v-.5)*.20],1);_two(q,'brokd',P,F,np.stack([u*.5,v*.2],1),(1,1,1),off=.0016);m.merge(q,(.155,.022,0),ry=.1);return stand0(m)
def pocks7():   # pocket squares, folded, in a tray
    m=M();b0(m,'leather',.30,.008,.20,0,.004,0,(.18,.13,.11),r=.002);[b0(m,'leather',.30,.022,.006,0,.013,s*.098,(.18,.13,.11),r=.002) for s in(-1,1)];[b0(m,'leather',.006,.022,.20,s*.148,.013,0,(.18,.13,.11),r=.002) for s in(-1,1)]
    for i,(k,C) in enumerate([('satnn',(1.1,1.08,1.05)),('polka',(.8,.25,.25)),('dflor',(1,1,1)),('brokd',(.35,.45,.75)),('awnst',(.35,.55,.45)),('linen',(.60,.75,.95))]):[b0(m,k,.082-.003*j,.004,.076-.003*j,-.095+.095*(i%3)+.002*j,.0115+.0045*j,-.045+.09*(i//2%2 if 0 else i//3)-.001*j,C,r=.0018,ry=.0) for j in range(3)]
    return m
def cufflk7():   # cufflinks in an open box
    m=M();b0(m,'leather',.20,.035,.14,0,.0175,0,(.14,.12,.13),r=.005);b0(m,'velvet',.186,.006,.126,0,.034,0,(.20,.24,.40),r=.002);q=M();b0(q,'leather',.20,.022,.14,0,.011,.07,(.14,.12,.13),r=.005);b0(q,'satnn',.184,.002,.124,0,-.0005,.07,(1.05,1.02,.96),r=.0008);m.merge(q,(0,.036,-.070),rx=-1.75)
    for i in range(4):
        for s in(-1,1):
            x=-.066+.044*i+s*.0095;z=.022 if i%2 else -.012;c=(x,.0415,z)
            if i==0:cy(m,'brass',.0075,.004,(x,.037,z),GO7,n=18);S(m,'gloss',.0055,(x,.0415,z),(.05,.05,.06),sy=.4,n=12)
            elif i==1:b0(m,'steel',.013,.005,.013,x,.0395,z,SV7,r=.0015);b0(m,'gloss',.009,.002,.009,x,.0425,z,(.08,.22,.70),r=.0008)
            elif i==2:[S(m,'brass',.0036,(x+.0042*np.cos(a),.040,z+.0042*np.sin(a)),GO7,n=8) for a in np.arange(5)*1.2566]
            else:cy(m,'steel',.0075,.004,(x,.037,z),SV7,n=18);S(m,'gloss',.0055,(x,.0415,z),(1.1,1.08,1.02),sy=.6,n=12)
    return stand0(m)
def susp7():
    m=M();q=lambda *p:T(m,'cord',p,.0,n=3)
    def web(P,w=.016):
        P=curve(P,6);P=np.array(P);u,v,F=grid(1,len(P)-1);i=np.round(v*(len(P)-1)).astype(int);t=np.gradient(P,axis=0);nx=np.stack([t[:,1],-t[:,0],0*t[:,0]],1);nx/=np.linalg.norm(nx,axis=1,keepdims=True)+1e-9;Q=P[i]+nx[i]*((u-.5)*2*w)[:,None];_two(m,'awnst',Q,F,np.stack([(u-.5)*.032,v*len(P)*.01],1),(1,1,1),off=.0015)
    for s in(-1,1):web([(s*.004,-.01,.008),(s*.030,-.20,.012),(s*.045,-.48,.014),(s*.050,-.80,.012)]);b0(m,'brass',.036,.020,.005,s*.043,-.42,.016,GO7,r=.002);b0(m,'brass',.026,.045,.007,s*.050,-.825,.012,GO7,r=.002)
    web([(0,-.01,-.004),(0,-.30,-.006),(0,-.62,-.006)]);b0(m,'leather',.060,.060,.006,0,-.03,.002,(.30,.18,.11),r=.002);b0(m,'brass',.026,.045,.007,0,-.645,-.006,GO7,r=.002);o=lay('cl_sus',m,.02);HSPOT['cl_sus']=[0,.024,.010];return o
def glove7(mat='leather',lace=0):
    def f():
        m=M()
        for s in(-1,1):
            o=M();u,v,F=grid(24,12);g=u*2*pi;y=v*.13;w=np.interp(v,[0,.35,.7,1],[.040,.036,.043,.044]);P=np.stack([w*sg(np.sin(g),.9),.016*sg(np.cos(g),.9)*np.interp(v,[0,.5,1],[1.1,.9,.8]),y],1);_two(o,mat,P,F,np.stack([u*.2,y],1),(1,1,1),off=.002)
            for i,(x,l,a) in enumerate(((-.033,.062,-.10),(-.011,.078,-.03),(.011,.074,.03),(.033,.055,.12))):T(o,mat,[(x,0,.118),(x+np.sin(a)*l*.5,-.001,.13+l*.5),(x+np.sin(a)*l,-.003,.13+l)],.0106,k=5,n=12);S(o,mat,.0106,(x+np.sin(a)*l,-.003,.13+l),n=12)
            T(o,mat,[(-.036,0,.045),(-.058,0,.075),(-.068,-.002,.108)],.0118,k=5,n=12);S(o,mat,.0118,(-.068,-.002,.108),n=12);[T(o,mat,[(x,.0135,.040),(x*1.1,.0150,.115)],.0011,n=5,C=(.8,.8,.8)) for x in(-.014,0,.014)];u,v,F=grid(26,3);g=u*2*pi;_two(o,'teddy' if mat!='knit' else mat,np.stack([.0425*sg(np.sin(g),.9),.0195*sg(np.cos(g),.9),-.004+.022*v],1),F,np.stack([u*.2,v*.02],1),(1.1,1.05,.98) if mat!='knit' else (.8,.8,.8),off=.002)
            q=M()
            for k,l in o.p.items():
                for P,F,U,C,N in l:P=np.asarray(P,float)*[s,1,1];q.add(k,P,F if s>0 else F[:,::-1],U,C,None if N is None else np.asarray(N,float)*[s,1,1])
            m.merge(q,(s*.062,.0+.010*(s>0),-.08+.02*s),ry=-s*.10)
        return stand0(m)
    return f
# ---------- watches, glasses, jewelry
def dial7(m,c,r,C=(.05,.10,.22),cs='steel',CC=SV7):   # a watch head facing up
    x,y,z=c;cy(m,cs,r,.008,(x,y,z),CC,n=30);cy(m,'enamel',r*.86,.001,(x,y+.0078,z),C,n=28)
    for i in range(12):a=i*pi/6;b0(m,'steel',.0012,.0006,.0035 if i%3 else .005,x+r*.70*np.sin(a),y+.0092,z+r*.70*np.cos(a),(1.2,1.2,1.2),r=.0002,ry=a,seg=1)
    for a,l in((2.2,.55),(-.9,.72)):b0(m,'steel',.0014,.0006,r*l,x+r*l*.42*np.sin(a),y+.0098,z+r*l*.42*np.cos(a),(1.3,1.3,1.3),r=.0002,ry=a,seg=1)
    cy(m,cs,.0022,.004,(x+r+.001,y+.004,z),CC,rz=-pi/2,n=10)
def watch7(m,x,z,C,strap,cs,CC,k=0):   # strap round a small cushion
    b0(m,'velvet',.044,.040,.052,x,.030,z,(.85,.82,.76),r=.014);w=.0095
    u,v,F=grid(2,30);a=v*2*pi;P=np.stack([x+(u-.5)*2*w,.030+.0235*sg(np.cos(a),.8),z+.0295*sg(np.sin(a),.8)],1)
    if strap=='metal':[b0(m,cs,.020,.0040,.0062,x,.030+.0240*sg(np.cos(q),.8),z+.0300*sg(np.sin(q),.8),CC,r=.0012,rx=q) for q in np.linspace(.45,2*pi-.45,22)]
    else:_two(m,'leather',P,F,np.stack([u*.02,v*.2],1),strap,off=.0016)
    dial7(m,(x,.0530,z),.0165,C,cs,CC)
def watchb7():
    m=M();b0(m,'walnut',.30,.075,.20,0,.0375,0,r=.004);b0(m,'velvet',.284,.004,.184,0,.0740,0,(.22,.20,.22),r=.001);o=M()
    for i,(C,st,cs,CC) in enumerate([((.05,.10,.30),'metal','steel',SV7),((1.1,1.08,1.02),(.45,.26,.14),'brass',GO7),((.04,.04,.05),(.10,.10,.11),'steel',SV7),((.06,.28,.20),'metal','brass',GO7),((1.1,1.08,1.02),(.16,.22,.42),'steel',SV7),((.45,.08,.10),(.25,.16,.11),'brass',GO7)]):watch7(o,-.092+.092*(i%3),-.045+.090*(i//3),C,st,cs,CC)
    m.merge(o,(0,.062,0));q=M();b0(q,'walnut',.30,.022,.012,0,.011,.006,r=.003);b0(q,'walnut',.30,.022,.012,0,.011,.194,r=.003);[b0(q,'walnut',.012,.022,.20,s*.144,.011,.10,r=.003) for s in(-1,1)];b0(q,'clear',.28,.003,.18,0,.014,.10,r=.0005);m.merge(q,(0,.077,-.10),rx=-1.35);return m
def watch1():m=M();watch7(m,0,0,(.05,.10,.30),(1,1,1),'steel',SV7);return stand0(m)
def sung7(k):
    def f():
        m=M();C=(1,1,1)
        for s in(-1,1):
            e=np.linspace(0,2*pi,33);w,h,p=((.0275,.021,.75),(.026,.026,1.),(.030,.026,.95))[k];x=s*.034+w*sg(np.cos(e),p);y=.028+h*sg(np.sin(e),p);y=y+(.007*np.clip(s*(x-s*.034)/w,0,1)*(np.sin(e)>0) if k==0 else 0*e)
            if k==2:x=s*.034+w*np.cos(e)+s*.004*np.sin(e);y=.026+h*np.sin(e)*np.where(np.sin(e)>0,.75,1.05)
            z=.060-.10*(x/.07)**2*.2;mt='gloss' if k<2 else 'brass';T(m,mt,list(zip(x,y,z)),.0030 if k<2 else .0014,n=8,C=C if k<2 else GO7);P=np.vstack([[s*.034,.027,.060],np.stack([x,y,z],1)[:-1]]);F=np.array([[0,1+i,1+(i+1)%32] for i in range(32)]);_two(m,'gloss',P,F if s>0 or 1 else F,P[:,:2],((.05,.05,.06),(.22,.13,.08),(.10,.16,.12))[k],off=.0008);T(m,mt,[(s*.0625,.038,.052),(s*.068,.038,.030),(s*.069,.037,-.040),(s*.066,.024,-.078)],.0022 if k<2 else .0012,k=6,n=7,C=C if k<2 else GO7)
        T(m,'gloss' if k<2 else 'brass',[(-.010,.034,.060),(0,.038,.062),(.010,.034,.060)],.0022 if k<2 else .0012,k=4,C=C if k<2 else GO7);return stand0(m)
    return f
def bust7(m,C=(.10,.10,.12),mat='velvet'):   # a neck and shoulders for a necklace
    u,v,F=grid(40,22);g=u*2*pi;w=np.interp(v,[0,.12,.35,.55,.72,.9,1],[.060,.082,.098,.080,.046,.042,.043]);d=np.interp(v,[0,.12,.35,.55,.72,.9,1],[.030,.040,.045,.042,.038,.038,.039]);y=.012+.235*v;m.add(mat,np.stack([w*sg(np.sin(g),.9),y,d*sg(np.cos(g),.9)-.02*v],1),F,np.stack([u*.3,y],1),C);cy(m,mat,.0425,.004,(0,.245,-.02),C,n=30);b0(m,'walnut',.15,.014,.10,0,.007,0,r=.004);return lambda x,y:(float(np.interp((y-.012)/.235,[0,.12,.35,.55,.72,.9,1],[.030,.040,.045,.042,.038,.038,.039]))*np.sqrt(max(.02,1-min(.98,abs(x)/float(np.interp((y-.012)/.235,[0,.12,.35,.55,.72,.9,1],[.060,.082,.098,.080,.046,.042,.043])))**2.2))-.02*(y-.012)/.235)
def neck7(k):
    def f():
        m=M();Z=bust7(m,(.10,.11,.16) if k!=2 else (1.05,1.0,.92))
        rows={0:[(.105,.052)],1:[(.055,.050),(.080,.050),(.115,.052)],2:[(.080,.050),(.062,.047)]}[k]
        for j,(d,wd) in enumerate(rows):
            t=np.linspace(-1,1,45 if k!=1 else 33+8*j);X=wd*np.sin(t*pi/2)*np.where(np.abs(t)>.8,1-.35*(np.abs(t)-.8)/.2,1);Y=.215-d*np.cos(t*pi/2)**.7
            for i,(x,y) in enumerate(zip(X,Y)):
                p=(x,y,Z(x,y)+.004)
                if k==0:S(m,'gloss',.0046,p,(1.10,1.06,.98),n=9)
                elif k==1:q=M();ring(q,'brass',.0056+.0006*j,.0017,(0,0,0),GO7,n=12,q=5);m.merge(q,p,rx=pi/2,ry=.6*(i%2),rz=t[i]*1.1)
                else:S(m,'steel' if j else 'gloss',.0032 if j else .0050,p,SV7 if j else ((.05,.45,.35) if i%3==0 else (1.12,1.14,1.2)),n=9)
            if k==1 and j==2:y=.215-d;cy(m,'brass',.017,.004,(0,y-.020,Z(0,y-.02)+.004),GO7,rx=pi/2,n=26);a=np.linspace(0,2*pi,11)[:-1]+pi/2;r=np.where(np.arange(10)%2==0,.011,.005);zz=Z(0,y-.02)+.0095;P=np.vstack([[0,y-.02,zz],np.stack([r*np.cos(a),y-.02+r*np.sin(a),0*a+zz-.001],1)]);m.add('gloss',P,np.array([[0,1+i,1+(i+1)%10] for i in range(10)]),P[:,:2],(1.1,1.12,1.2))
            if k==2 and j==0:y=.215-d;S(m,'gloss',.009,(0,y-.014,Z(0,y-.014)+.007),(.04,.42,.32),sy=1.35,n=14)
        return m
    return f
def earr7():   # earrings on a small screen
    m=M();b0(m,'walnut',.22,.014,.07,0,.007,0,r=.004);[T(m,'brass',[(s*.095,.012,0),(s*.095,.19,0)],.003,C=GO7) for s in(-1,1)];[T(m,'brass',[(-.095,.05+.045*i,0),(.095,.05+.045*i,0)],.0018,C=GO7) for i in range(4)]
    for i in range(4):
        for j in range(4):
            y=.05+.045*i-.004;x0=-.070+.047*j;kk=(i*3+j)%5
            for s in(-1,1):
                x=x0+s*.008
                if kk==0:q=M();ring(q,'brass',.0085,.0011,(0,0,0),GO7,n=20,q=5);m.merge(q,(x,y-.009,.004),rx=pi/2,ry=.5)
                elif kk==1:S(m,'gloss',.0042,(x,y-.002,.004),(1.1,1.06,.98),n=9)
                elif kk==2:T(m,'steel',[(x,y,.003),(x,y-.012,.003)],.0007,n=4,C=SV7);S(m,'gloss',.0040,(x,y-.017,.003),(.75,.08,.15),sy=1.5,n=9)
                elif kk==3:T(m,'steel',[(x,y,.003),(x,y-.022,.003)],.0007,n=4,C=SV7);[S(m,'gloss',.0022,(x,y-.006-.006*q,.0035),(1.1,1.12,1.2),n=7) for q in range(4)]
                else:b0(m,'brass',.007,.015,.0015,x,y-.011,.003,GO7,r=.0007)
    return m
def brace7():   # bangles and bracelets on a velvet bar
    m=M();b0(m,'walnut',.24,.014,.09,0,.007,0,r=.004);cy(m,'walnut',.010,.09,(0,.012,0),n=16);cy(m,'velvet',.026,.26,(-.13,.125,0),(.16,.18,.30),rz=-pi/2,n=26);Cs=[('brass',GO7),('steel',SV7),('gloss',(.75,.12,.18)),('brass',GO7),('gloss',(1.1,1.06,.98)),('steel',SV7),('gloss',(.10,.40,.42))]
    for i,(k,C) in enumerate(Cs):
        x=-.102+.034*i
        if i in(4,):[S(m,'gloss',.0042,(x,.125+.031*np.cos(a),.031*np.sin(a)),C,n=8) for a in np.linspace(0,2*pi,24)[:-1]]
        elif i in(1,):[b0(m,k,.012,.005,.0075,x,.125+.0305*np.cos(a),.0305*np.sin(a),C,r=.0014,rx=a) for a in np.linspace(0,2*pi,24)[:-1]]
        else:T(m,k,[(x+.0,.122+.031*np.cos(a),.031*np.sin(a)) for a in np.linspace(0,2*pi,33)],.0030+.0014*(i%3),n=8,C=C)
    return m
# ---------- bags
def tote7():
    m=M();u,v,F=grid(48,14);g=u*2*pi;y=.30*v;w=np.interp(v,[0,.06,1],[.150,.165,.19]);d=np.interp(v,[0,.06,1],[.055,.065,.060])*(1+.05*np.sin(g*3)*v);_two(m,'canvas',np.stack([w*sg(np.sin(g),.35),y,d*sg(np.cos(g),.35)],1),F,np.stack([u*1.0,y],1),(1,1,1),off=.004);b0(m,'leather',.30,.010,.11,0,.005,0,(.45,.27,.16),r=.003);[b0(m,'leather',.022,.10,.004,x,.24,z*.063,(.45,.27,.16),r=.001,rx=0) for x in(-.075,.075) for z in(-1,1)];[T(m,'leather',[(-.075,.27,z*.066),(-.070,.40,z*.05),(0,.47,z*.035),(.070,.40,z*.05),(.075,.27,z*.066)],.0065,k=7,n=10,C=(.45,.27,.16)) for z in(-1,1)];return m
def clutch7():m=M();b0(m,'sequn',.24,.13,.045,0,.065,0,r=.012);b0(m,'brass',.236,.008,.038,0,.134,0,GO7,r=.003);[S(m,'brass',.008,(s*.008,.146,0),GO7,n=12) for s in(-1,1)];[T(m,'brass',[(s*.115,.135,0),(s*.13,.10,.03),(s*.11,.03,.06),(0,.006,.085)],.0018,k=8,n=5,C=GO7) for s in(-1,1)];return m
def cross7():
    m=M();b0(m,'leather',.23,.16,.07,0,.08,0,r=.016);u,v,F=grid(14,10);x=(u-.5)*.234;y=.162-.105*v*np.where(1,1-.18*(2*u-1)**4,1);z=.037+.006*np.sin(np.clip(v*1.1,0,1)*pi);_two(m,'leather',np.stack([x,y,z],1),F[:,::-1],np.stack([x,y],1),(.93,.93,.93),off=.003);b0(m,'leather',.232,.004,.074,0,.162,0,(.93,.93,.93),r=.0015);b0(m,'brass',.034,.022,.006,0,.064,.044,GO7,r=.002);T(m,'leather',[(-.113,.14,0),(-.16,.19,-.02),(-.10,.25,-.05),(.05,.22,-.075),(.17,.19,-.04),(.113,.14,0)],.0048,k=8,n=8,C=(.9,.9,.9));return m
def weekb7():
    m=M();u,v,F=grid(44,30);g=u*2*pi;t=(v-.5)*2;r=np.where(np.abs(t)>.92,np.sqrt(np.clip(1-((np.abs(t)-.92)/.08)**2,0,1)),1);m.add('canvas',np.stack([t*.25,.135+.13*r*sg(np.cos(g),.7),.125*r*sg(np.sin(g),.8)],1),F,np.stack([t*.25,u*.8],1),(1,1,1));[T(m,'leather',[(x,.135+.134*sg(np.cos(a),.7),.129*sg(np.sin(a),.8)) for a in np.linspace(-pi*.98,pi*.98,41)],.008,k=1,n=8,C=(.40,.24,.14)) for x in(-.11,.11)];[T(m,'leather',[(-.11,.24,z*.09),(-.09,.33,z*.05),(0,.36,z*.035),(.09,.33,z*.05),(.11,.24,z*.09)],.0085,k=7,n=10,C=(.40,.24,.14)) for z in(-1,1)];T(m,'brass',[(-.21,.268,0),(.21,.268,0)],.003,C=GO7);b0(m,'leather',.40,.012,.16,0,.008,0,(.40,.24,.14),r=.004);return stand0(m)
def umbr7():   # closed umbrella hanging from its crook
    m=M();T(m,'walnut',[(.0,-.10,0),(0,-.035,0),(.012,-.006,0),(.034,.004,0),(.056,-.010,0),(.060,-.034,0)],.0085,k=7,n=12);T(m,'steel',[(0,-.10,0),(0,-.90,0)],.0045,n=8,C=(.2,.2,.21));u,v,F=grid(40,16);g=u*2*pi;y=-.13-.66*v;r=np.interp(v,[0,.05,.5,.9,1],[.012,.030,.026,.012,.006])*(1+.16*np.abs(np.sin(g*4+v*3)));_two(m,'cotton',np.stack([r*np.sin(g),y,r*np.cos(g)],1),F[:,::-1],np.stack([u*.3,y],1),(1,1,1),off=.001);T(m,'cotton',[(.031*np.sin(a),-.24,.031*np.cos(a)) for a in np.linspace(0,2*pi,21)],.004,k=1,n=6,C=(.8,.8,.8));o=lay('cl_umb',m,.035);HSPOT['cl_umb']=[.034,.035,.004];return o
# ---------- folded things
def fold7(rows,w=.30,d=.26,h=.030):   # rows: material and colour from the bottom
    def f():
        m=M();y=0
        for i,(k,C) in enumerate(rows):
            r=np.random.RandomState(i+3);ww,dd,hh=w-.012*r.rand(),d-.012*r.rand(),h*(.92+.16*r.rand());x=.006*(r.rand()-.5);C=_c7(*C)
            for j,(q,s) in enumerate(((0,1.),(.5,.985))):b0(m,k,ww*s,hh*.52,dd*s,x+.002*j,y+hh*(.26+q),(.003 if j else 0),C*(1 if j else .93),r=hh*.25,puff=.0)
            T(m,k,[(x-ww/2+.006,y+hh*.5,dd/2-.002),(x+ww/2-.006,y+hh*.5,dd/2-.002)],hh*.22,n=8,C=C*.93);y+=hh
        return m
    return f
def socks7():   # pairs rolled into balls in a divided box
    m=M();b0(m,'linen',.36,.010,.27,0,.005,0,(.55,.53,.50),r=.002);[b0(m,'linen',.36,.10,.008,0,.05,s*.131,(.55,.53,.50),r=.002) for s in(-1,1)];[b0(m,'linen',.008,.10,.27,s*.176,.05,0,(.55,.53,.50),r=.002) for s in(-1,1)];[b0(m,'linen',.004,.085,.26,-.088+.088*i,.045,0,(.50,.48,.46),r=.001) for i in range(3)];[b0(m,'linen',.35,.085,.004,0,.045,-.043+.087*i,(.50,.48,.46),r=.001) for i in range(2)]
    K=[('knit',(.12,.16,.30)),('argyl',(1,1,1)),('awnst',(.75,.25,.2)),('polka',(.30,.42,.75)),('knit',(.95,.93,.88)),('bretn',(1,1,1)),('knit',(.60,.12,.16)),('awnst',(.3,.55,.45)),('knit',(.32,.34,.36)),('polka',(.85,.55,.15)),('knit',(.25,.40,.32)),('dflor',(1,1,1))]
    for i,(k,C) in enumerate(K):x=-.132+.088*(i%4);z=-.087+.087*(i//4);S(m,k,.036,(x,.050,z),C,sy=.95,n=18);T(m,k,[(x+.022*np.cos(a),.078+.002*np.sin(a*3),z+.022*np.sin(a)) for a in np.linspace(0,2*pi,17)],.0085,k=1,n=8,C=_c7(*C)*.92)
    return m
def undies7():
    m=M();K=[('cotton',(1.05,1.03,1.0)),('awnst',(.45,.55,.7)),('cotton',(.25,.28,.36)),('polka',(.75,.35,.40)),('cotton',(.70,.72,.72))]
    for i,(k,C) in enumerate(K):b0(m,k,.052,.10,.17,-.12+.060*i,.050,0,C,r=.012);b0(m,'cord',.053,.018,.172,-.12+.060*i,.094,0,(.9,.9,.9),r=.005)
    [b0(m,'linen',.33,.075,.006,0,.0375,s*.093,(.55,.53,.50),r=.002) for s in(-1,1)];[b0(m,'linen',.006,.075,.19,s*.162,.0375,0,(.55,.53,.50),r=.002) for s in(-1,1)];b0(m,'linen',.33,.006,.19,0,.003,0,(.55,.53,.50),r=.001);return m
def hatb7():   # one round hat box, lid beside a sash
    m=M();L(m,'awnst',[(0,0),(.170,0),(.172,.004),(.172,.165),(0,.165)],n=56);L(m,'awnst',[(0,.150),(.178,.150),(.180,.153),(.180,.200),(.176,.205),(0,.205)],n=56);T(m,'satnn',[(.181*np.sin(a),.158,.181*np.cos(a)) for a in np.linspace(0,2*pi,49)],.0045,k=1,n=7,C=(.2,.2,.22));T(m,'satnn',[(-.176,.10,0),(-.180,.20,0),(-.10,.265,.01),(0,.285,.015),(.10,.265,.01),(.180,.20,0),(.176,.10,0)],.006,k=6,n=8,C=(.2,.2,.22));return m
# ---------- the dressing room itself
def shoew7(w=1.20,h=2.10,rows=8):   # slanting shelves with a lip, in a white frame
    m=M();[b0(m,'white',.022,h,.34,s*(w/2-.011),h/2,0,r=.002) for s in(-1,1)];b0(m,'white',.018,h-.08,.32,0,h/2+.03,.0,r=.002);b0(m,'white',w,.022,.34,0,h-.011,0,r=.002);b0(m,'white',w-.04,.07,.30,0,.035,-.01,r=.002);b0(m,'white',w-.03,h-.04,.008,0,h/2,-.165,(.94,.94,.93),r=.001)
    for i in range(rows):
        y=.12+i*(h-.24)/(rows-.35)
        for s in(-1,1):b0(m,'white',w/2-.032,.016,.31,s*(w/4-.001),y,.004,r=.002,rx=0);b0(m,'brass',w/2-.034,.012,.006,s*(w/4-.001),y+.013,.160,GO7,r=.002)
    return m
def shoetw7():   # turning tower of round shelves
    m=M();cy(m,'white',.21,.03,(0,0,0),n=48);cy(m,'steel',.018,1.52,(0,.03,0),n=18)
    for i in range(6):cy(m,'white',.31,.016,(0,.10+.27*i,0),n=56);ring(m,'steel',.305,.004,(0,.10+.27*i+.032,0),n=56,q=6);[T(m,'steel',[(.305*np.cos(a),.112+.27*i,.305*np.sin(a)),(.305*np.cos(a),.132+.27*i,.305*np.sin(a))],.003,n=6) for a in np.arange(6)*pi/3]
    S(m,'steel',.024,(0,1.56,0),n=16);return m
def shoebx7():   # six clear boxes, a pair in each
    m=M()
    for i in range(6):
        x,y=-.17+.34*(i%2),.0+.145*(i//2);[b0(m,'clear',*q,r=.0006) for q in((.33,.003,.24,x,y+.002,0),(.33,.003,.24,x,y+.139,0),(.003,.136,.24,x-.164,y+.070,0),(.003,.136,.24,x+.164,y+.070,0),(.33,.136,.003,x,y+.070,.1185))];b0(m,'plas',.33,.136,.003,x,y+.070,-.1185,(1.05,1.05,1.05),r=.0006);[b0(m,'plas',.334,.006,.006,x,y+q,z,(1.05,1.05,1.05),r=.001) for q in(.004,.139) for z in(-.118,.118)]
        o=M();[loafer7(),pump7(H=.055,thin=False),oxford7(),flat7,loafer7(True),espad7][i](o)
        for k,l in o.p.items():
            for P,F,U,C,N in l:
                Cc=np.asarray(C,float)*np.array([(.42,.24,.14),(.60,.08,.12),(.10,.09,.09),(.16,.22,.42),(.28,.12,.10),(.80,.66,.46)][i]) if k in('leather','canvas') and np.asarray(C).mean()>.6 else C
                m.add(k,np.stack([np.asarray(P)[:,2]*.95+x,np.asarray(P)[:,1]*.95+y+.004,-np.asarray(P)[:,0]*.95+.03],1),F,U,Cc,None if N is None else np.stack([np.asarray(N)[:,2],np.asarray(N)[:,1],-np.asarray(N)[:,0]],1))
    return m
def shoek7():   # shoe care: a wooden box with polish, brush, cloth and shoe horn
    m=M();b0(m,'oak',.32,.012,.20,0,.006,0,r=.002);[b0(m,'oak',.32,.10,.012,0,.05,s*.094,r=.002) for s in(-1,1)];[b0(m,'oak',.012,.17,.20,s*.154,.085,0,r=.004) for s in(-1,1)];cy(m,'oak',.010,.30,(-.15,.155,0),rz=-pi/2,n=14)
    for i,C in enumerate([(.06,.05,.05),(.35,.18,.09),(.45,.10,.10)]):x=-.105+.075*i;cy(m,'steel',.033,.024,(x,.012,.045),C,n=26);cy(m,'steel',.034,.010,(x,.036,.045),(.8,.7,.4),n=26)
    b0(m,'walnut',.16,.028,.050,.03,.075,-.045,r=.010);b0(m,'velvet',.15,.022,.044,.03,.052,-.045,(.10,.08,.07),r=.003);b0(m,'cotton',.09,.016,.08,.105,.022,.045,(1.0,.85,.45),r=.006);T(m,'steel',[(-.11,.02,-.05),(-.11,.12,-.055),(-.105,.20,-.062),(-.10,.235,-.07)],.009,k=5,n=9);return m
def bodyf7(m,mat,C,y0=.86,rows=None,cut=.0):   # a tailor's torso
    p=np.array(rows or [(0,.150,.100),(.05,.158,.110),(.14,.150,.104),(.26,.128,.092),(.36,.146,.108),(.46,.160,.115),(.54,.172,.092),(.60,.120,.070),(.63,.062,.056),(.69,.056,.054),(.71,.057,.055)],float);u,v,F=grid(54,40);g=u*2*pi;h=v*p[-1,0]
    from scipy.interpolate import PchipInterpolator as PC;w=PC(p[:,0],p[:,1])(h);d=PC(p[:,0],p[:,2])(h);P=np.stack([w*sg(np.sin(g),.92),y0+h,d*sg(np.cos(g),.90)],1);m.add(mat,P,F,np.stack([u*.9,h],1),C)
    f=lambda a,h:(float(PC(p[:,0],p[:,1])(h))*float(sg(np.sin(a),.92))*1.004,y0+h,float(PC(p[:,0],p[:,2])(h))*float(sg(np.cos(a),.90))*1.004);[T(m,mat,[f(a,h) for h in np.linspace(0,.60,25)],.0012,n=5,C=_c7(*C)*.75) for a in(0,.62,-.62,pi,pi/2,-pi/2,pi-.6,pi+.6)];return f
def stand7(m,h,C=(.60,.40,.24),mat='walnut'):   # turned post on three feet
    L(m,mat,[(.030,.10),(.034,.12),(.022,.16),(.018,.30),(.024,.45),(.018,.60),(.016,h)],C=C,n=24,sm=4);[T(m,mat,[(.0,.15,0),(.12*np.cos(a),.13,.12*np.sin(a)),(.22*np.cos(a),.05,.22*np.sin(a)),(.27*np.cos(a),.014,.27*np.sin(a))],.014,k=5,n=9,C=C) for a in(pi/2,pi/2+2.094,pi/2+4.189)]
def dressf7():m=M();stand7(m,.90);bodyf7(m,'linen',(1,1,1));L(m,'walnut',[(.056,1.565),(.060,1.570),(.050,1.585),(.018,1.600),(.022,1.615),(.012,1.640),(0,1.645)],C=(.60,.40,.24),n=24);L(m,'walnut',[(0,.845),(.146,.845),(.150,.852),(.150,.862),(0,.862)],C=(.60,.40,.24),n=40,sx=1) if 0 else None;return m
def suitf7():   # broad shouldered form wearing a waistcoat and tie
    m=M();stand7(m,.86);bodyf7(m,'linen',(.75,.72,.66),y0=.82,rows=[(0,.165,.105),(.06,.170,.112),(.16,.160,.108),(.26,.158,.106),(.38,.176,.116),(.48,.196,.116),(.56,.205,.090),(.61,.140,.070),(.645,.066,.060),(.70,.060,.058),(.72,.061,.059)]);L(m,'walnut',[(.060,1.540),(.064,1.546),(.050,1.560),(.018,1.575),(.022,1.590),(0,1.612)],C=(.60,.40,.24),n=24);q=M();vest7(q,'wool',L_=.62,d=.102,back='satnn',V=.25)
    for k,l in q.p.items():
        for P,F,U,C,N in l:P=np.asarray(P,float).copy();P[:,1]+=1.525;P[:,2]=P[:,2]*1.22+.004;P[:,0]*=1.03;m.add(k,P,F,U,C,None)
    b0(m,'satnn',.036,.034,.020,0,1.448,.062,(.45,.08,.12),r=.007);T(m,'satnn',[(0,1.43,.070),(0,1.35,.112),(0,1.24,.130)],.016,k=5,n=10,C=(.45,.08,.12));T(m,'steel',[(-.09,1.13,.128),(-.05,1.10,.138),(0,1.115,.142)],.0016,k=6,n=5,C=GO7);return m
def valet7():   # silent valet: shaped hanger, bar for trousers, tray, place for shoes
    m=M();[(T(m,'walnut',[(s*.17,.03,-.02),(s*.165,.55,-.03),(s*.13,.98,-.06)],.014,k=6,n=12),T(m,'walnut',[(s*.17,.02,.20),(s*.17,.025,0),(s*.17,.02,-.20)],.014,k=5,n=12)) for s in(-1,1)];[cy(m,'walnut',.010,.34,(-.17,y,z),rz=-pi/2,n=14) for y,z in((.10,.10),(.10,-.02),(.17,-.10),(.72,-.036))];x=np.linspace(-1,1,29);T(m,'walnut',[(.225*t,1.075-.060*abs(t)**1.6,-.060+.020*t*t) for t in x],.017,n=14);T(m,'walnut',[(0,1.06,-.06),(0,.99,-.06)],.016,n=12);b0(m,'walnut',.30,.014,.13,0,.98,-.005,r=.004);[b0(m,'walnut',.30,.026,.008,0,.995,z,r=.003) for z in(-.066,.058)];[b0(m,'walnut',.008,.026,.13,s*.148,.995,-.004,r=.003) for s in(-1,1)];b0(m,'velvet',.284,.003,.112,0,.989,-.004,(.16,.22,.34),r=.001);return m
def isle7():   # closet island: glass top over ties and watches, drawers on both sides
    m=M();w,d,h=1.40,.72,.92;b0(m,'white',w-.06,.08,d-.06,0,.04,0,(.90,.90,.89),r=.002);b0(m,'white',w,h-.20,d,0,.08+(h-.20)/2,0,r=.004)
    for z in(-1,1):
        for i in range(3):
            for j in range(3):x=-w/3+.0+i*w/3;y=.10+.225*j;b0(m,'white',w/3-.014,.212,.018,x*.985,y+.113,z*(d/2+.006),r=.003);b0(m,'white',w/3-.070,.150,.006,x*.985,y+.113,z*(d/2+.0165),(.95,.95,.94),r=.002);T(m,'brass',[(x*.985-.05,y+.113,z*(d/2+.018)),(x*.985-.05,y+.113,z*(d/2+.036)),(x*.985+.05,y+.113,z*(d/2+.036)),(x*.985+.05,y+.113,z*(d/2+.018))],.0045,n=8,C=GO7)
    t=.80;[b0(m,'white',w+.02,.10,.03,0,t+.05,z*(d/2-.005),r=.003) for z in(-1,1)];[b0(m,'white',.03,.10,d-.03,s*(w/2-.005),t+.05,0,r=.003) for s in(-1,1)];b0(m,'velvet',w-.03,.010,d-.03,0,t+.008,0,(.20,.22,.28),r=.001);[b0(m,'white',.012,.055,d-.04,-w/4+w/4*i,t+.036,0,r=.001) for i in range(3)];b0(m,'white',w-.04,.055,.012,0,t+.036,0,r=.001);b0(m,'clear',w+.01,.010,d+.01,0,t+.107,0,r=.002)
    K=[('satnn',(.10,.20,.42)),('pinst',(.45,.10,.14)),('polka',(.30,.42,.75)),('brokd',(.7,.2,.25)),('knit',(.32,.34,.40)),('dflor',(1,1,1))]
    for i,(k,C) in enumerate(K):cy(m,k,.028,.05,(-.60+.047*(i%3)*1.25+.0,t+.013,.08+.10*(i//3)),C,n=18)
    o=M();[watch7(o,x,z,C,st,cs,CC) for x,z,C,st,cs,CC in((-.27,.10,(.05,.10,.30),'metal','steel',SV7),(-.17,.10,(1.1,1.08,1.02),(.45,.26,.14),'brass',GO7),(-.27,.22,(.04,.04,.05),(.1,.1,.11),'steel',SV7),(-.17,.22,(.06,.28,.20),'metal','brass',GO7))];m.merge(o,(0,t+.006,0));[m.merge(sung7(q)(),(.17+.0*q,t+.014,.05+.0+.11*q-.0)) for q in(0,1,2)]
    for i in range(7):x=.42+.035*i;S(m,'gloss',.006,(x,t+.020,.12+.03*np.sin(i*2)),[(.75,.08,.15),(1.1,1.08,1.0),(.08,.22,.70),(.05,.45,.30)][i%4],n=9);ring7(m,'brass',.009,.009,t+.016,.0014,GO7,n=16)
    for i in range(5):[b0(m,['satnn','dflor','polka','linen','brokd'][i],.10,.006,.10,-.60+.13*i*0+.0+(i%2)*.13-.0,t+.016+.0065*(i//2),-.13,[(.6,.1,.15),(1,1,1),(.3,.4,.7),(.9,.95,1.1),(.3,.5,.4)][i],r=.002)]
    a=np.linspace(0,3.2*pi,50);P=np.stack([.03*0+.20+(.030+.004*a)*np.cos(a),0*a+t+.012,-.15+(.030+.004*a)*np.sin(a)],1);u,v,F=grid(49,2);j=np.round(u*49).astype(int);_two(m,'leather',P[j]+np.stack([0*v,v*.034,0*v],1),F,np.stack([u,v*.03],1),(.35,.2,.12),off=.003);return m
def mirr7():   # three tall mirrors, the outer ones turned in, on a low step
    m=M();H=1.95
    def pane(w):
        q=M();b0(q,'walnut',w,H,.024,0,H/2,-.012,r=.004);b0(q,'mirror',w-.07,H-.08,.003,0,H/2,.0015,r=.0005);[b0(q,'walnut',w,.040,.014,0,y,.005,r=.004) for y in(.020,H-.020)];[b0(q,'walnut',.036,H,.014,s*(w/2-.018),H/2,.005,r=.004) for s in(-1,1)];b0(q,'brass',w-.074,.003,.004,0,.042,.009,GO7,r=.001);return q
    m.merge(pane(.66),(0,.06,-.20));b0(m,'walnut',1.30,.06,.62,0,.03,.0,(.92,.92,.92),r=.006)
    for s in(-1,1):m.merge(pane(.50),(s*(.33+.25*np.cos(.62)+.004),.06,-.20+.25*np.sin(.62)),ry=-s*.62)
    return m
def hatw7():   # shelf over a rail with six round pegs for hats
    m=M();b0(m,'oak',1.10,.12,.022,0,.06,.011,r=.005);b0(m,'oak',1.16,.022,.22,0,.21,.11,r=.004);[b0(m,'oak',.022,.12,.16,s*.50,.16,.08,r=.004) for s in(-1,1)]
    for i in range(6):x=-.45+.18*i;q=M();cy(q,'oak',.011,.09,(0,0,0),n=14);S(q,'oak',.030,(0,.10,0),sy=.55,n=18);m.merge(q,(x,.055,.018),rx=pi/2-.18)
    return m
def hatst7():   # a turned stand for a single hat
    m=M();L(m,'walnut',[(0,0),(.085,0),(.088,.006),(.080,.016),(.030,.024),(.014,.040),(.011,.12),(.016,.17),(.012,.20),(.020,.225)],n=36,sm=0);S(m,'walnut',.062,(0,.245,0),sy=.62,n=26);return m
def jewc7():   # jewelry cabinet: tall, on slim legs, a mirror under the lid and felted drawers
    m=M();w,d=.42,.32;[T(m,'walnut',[(sx*(w/2-.02),.0,sz*(d/2-.02)),(sx*(w/2-.03),.30,sz*(d/2-.03))],.012,n=10) for sx in(-1,1) for sz in(-1,1)];b0(m,'walnut',w,.64,d,0,.62,0,r=.006)
    for i,h in enumerate((.07,.07,.09,.09,.12,.12)):y=.315+sum((.07,.07,.09,.09,.12,.12)[::-1][:i])+0;hh=(.07,.07,.09,.09,.12,.12)[::-1][i];b0(m,'walnut',w-.030,hh-.008,.014,0,y+hh/2,d/2+.004,(1.12,1.08,1.02),r=.003);S(m,'brass',.0085,(0,y+hh/2,d/2+.020),GO7,n=12)
    q=M();b0(q,'walnut',w,.026,d,0,.013,d/2,r=.005);b0(q,'mirror',w-.06,.002,d-.06,0,-.0008,d/2,r=.0003);m.merge(q,(0,.948,-d/2),rx=-1.86);b0(m,'velvet',w-.04,.006,d-.04,0,.942,0,(.36,.12,.18),r=.001);[S(m,'gloss' if i%2 else 'brass',.007,(-.12+.045*i,.952,.03*np.sin(i*1.9)),(.10,.35,.6) if i%2 else GO7,n=10) for i in range(6)];return m
def ottc7():   # round buttoned seat for the middle of the dressing room
    m=M();u,v,F=grid(72,20);g=u*2*pi;q=v*pi/2;r=.42*np.cos(q)**.22;y=.30+.13*np.sin(q);m.add('velvet',np.stack([r*np.sin(g),y,r*np.cos(g)],1),F[:,::-1] if 0 else F,np.stack([r*np.sin(g),r*np.cos(g)],1),(1,1,1));u,v,F=grid(96,6);g=u*2*pi;rr=.418+.006*np.abs(np.sin(g*24));m.add('velvet',np.stack([rr*np.sin(g),.05+.255*v,rr*np.cos(g)],1),F,np.stack([u*2.6,v*.25],1),(.94,.94,.94));ring7(m,'brass',.424,.424,.052,.010,GO7,n=64,q=8);ring7(m,'velvet',.424,.424,.305,.010,(.85,.85,.85),n=64,q=8);cy(m,'black',.38,.05,(0,0,0),n=48);[S(m,'velvet',.014,(.22*np.cos(a)*(i>0),.432-.004*(i>0),.22*np.sin(a)*(i>0)),(.8,.8,.8),sy=.5,n=12) for i,a in enumerate([0]+list(np.arange(6)*pi/3))];return m
def lintr7():   # lint roller and clothes brush
    m=M();cy(m,'plas',.012,.10,(-.05,0,0),(.25,.45,.75),n=16);cy(m,'white',.026,.11,(-.05,.10,0),n=26);cy(m,'plas',.024,.012,(-.05,.094,0),(.25,.45,.75),n=22);o=M();b0(o,'walnut',.050,.020,.24,0,.010,0,r=.009);b0(o,'velvet',.042,.018,.13,0,-.008,.045,(.10,.08,.07),r=.003);m2=M();m2.merge(o,(.05,.017,0));q=M()
    for k,l in m.p.items():
        for P,F,U,C,N in l:P=np.asarray(P,float);q.add(k,np.stack([P[:,0],P[:,2]+.026,.12-P[:,1]],1),F,U,C,None if N is None else np.stack([np.asarray(N)[:,0],np.asarray(N)[:,2],-np.asarray(N)[:,1]],1))
    q.merge(m2);return stand0(q)
def steam7():   # standing steamer for clothes
    m=M();b0(m,'plas',.30,.13,.24,0,.085,0,(1.1,1.1,1.1),r=.04);b0(m,'clear',.18,.15,.14,-.02,.215,-.02,(.7,.85,1),r=.03);[cy(m,'black',.022,.012,(x,.022,-.09),BK7,rz=-pi/2,n=18) for x in(-.13,.118)];T(m,'alu',[(.11,.14,0),(.11,1.45,0)],.009,n=12);cy(m,'plas',.022,.03,(.11,1.44,0),(.3,.55,.6),n=18);T(m,'alu',[(-.09,1.40,0),(.11,1.47,0),(.31,1.40,0)],.007,k=6,n=10);T(m,'plas',[(.0,.15,.10),(-.10,.55,.09),(-.02,1.0,.06),(.03,1.30,.05),(.09,1.33,.04)],.013,k=8,n=10,C=(.5,.5,.52));b0(m,'plas',.14,.050,.055,.11,1.36,.045,(1.1,1.1,1.1),r=.015);b0(m,'steel',.13,.040,.004,.11,1.36,.074,r=.002);S(m,'led',.004,(.09,.12,.121),(.3,1,.4),n=8);return m
FEL7=['#4a4038','#2b2c2e','#8a7663','#5d5f62','#1f2a44','#5a2f2a','#6b6a52','#c9b79c'];LEA7=['#6e3f24','#1c1b1c','#3b2219','#a8703e','#5a1f22','#22304a','#d8cdb8'];BRT7=['#ffffff','#26374a','#c8453c','#2f6652','#e0a63a','#3b3a3c','#8fb8c4','#d9a0a8'];CLT7=['#d9d2c5','#26374a','#7d3f4a','#2f6652','#c9a24f','#8f9a8b','#2b2c2e','#b9674a','#e3b9bd']
_h7='hat clothes closet wear head dress up ';HAT7=[('cl_fed','Felt fedora',_h7+'classic suit brim',fedora7,FEL7),('cl_tri','Trilby with a narrow brim',_h7+'classic',lambda:fedora7(w=.040,H=.104,sn=(.004,.022,.020)),FEL7),('cl_hom','Homburg with a bound edge',_h7+'classic formal suit',homburg7,['#2b2c2e','#5d5f62','#1f2a44','#4a4038','#6b6a52']),('cl_bow','Bowler hat',_h7+'classic round derby',bowler7,['#232325','#4a3526','#5d5f62','#1f2a44']),('cl_top','Silk top hat',_h7+'formal evening magic',tophat7,['#232327','#8b8d92','#efe9dc','#26406a']),('cl_boa','Straw boater',_h7+'summer flat boating',boater7,None),('cl_pan','Panama hat in fine straw',_h7+'summer white classic',panama7,None),('cl_shs','Wide sun hat',_h7+'summer beach straw garden',sunhat7,['#ffffff','#26374a','#c8453c','#2b2c2e','#e3b9bd']),('cl_wes','Western hat',_h7+'ranch wide brim country',western7,['#b99a74','#4a3526','#2b2c2e','#e8dcc4','#8a7663']),('cl_fla','Tweed flat cap',_h7+'classic country',flatcap7,['#b7a58c','#8a8478','#6f7680','#5d6b5c','#7a5a44']),('cl_new','Newsboy cap',_h7+'eight panels button classic',newsboy7,['#8c93a0','#6d6a66','#8a7763','#d8c7a4']),('cl_ber','Wool beret',_h7+'round soft artist',beret7,['#7a2430','#232325','#26374a','#c9a24f','#2f6652','#efe6d2']),('cl_bea','Knit beanie with a pompom',_h7+'winter warm wool',beanie7,CLT7),('cl_buc','Bucket hat',_h7+'street summer',bucket7,BRT7),('cl_snp','Snapback cap with a star',_h7+'baseball street flat brim',snapback7,['#26374a','#232325','#c8453c','#2f6652','#ffffff','#6a4a9c']),('cl_clo','Cloche with a felt rosette',_h7+'1920s bell round',cloche7,['#7d3f4a','#26374a','#8a7663','#2f5d56','#b9a3c9']),('cl_fas','Party hat of loops and feathers',_h7+'fascinator wedding races headband',fascin7,['#c8453c','#26406a','#e3b9bd','#2f6652','#232327','#efe6d2']),('cl_tia','Sparkling tiara',_h7+'crown royal ball costume jewels',tiara7,None),('cl_crn','Royal crown with a velvet cap',_h7+'king queen costume castle gold',coronet7,['#8f2036','#3a2a6a','#1f3f7a','#1f4a3a'])]
_s7='shoes footwear closet pair feet wear ';SHO7=[('sh_oxf','Oxford shoes with a cap toe',_s7+'formal suit laces classic',pair7(oxford7()),LEA7),('sh_brg','Brogues with punched holes',_s7+'classic suit wing laces',pair7(oxford7(True,True)),LEA7),('sh_loa','Penny loafers',_s7+'classic slip on',pair7(loafer7()),LEA7),('sh_tas','Tassel loafers',_s7+'classic slip on',pair7(loafer7(True)),LEA7),('sh_che','Chelsea boots',_s7+'elastic ankle',pair7(boot7(.155,elastic=True)),LEA7),('sh_wrk','Work boots with laces',_s7+'leather lace up sturdy',pair7(boot7(.175,lace=6,heel=.024,sole=((.30,.20,.12),.020))),['#b98a4e','#6e3f24','#1c1b1c','#5a1f22']),('sh_hik','Hiking boots',_s7+'mountain trail lace up',pair7(boot7(.150,'cordu',lace=5,heel=.018,sole=((.12,.12,.12),.024))),['#8a6a4c','#6f7d5f','#5a6a80','#4b4a4d']),('sh_wes','Western boots',_s7+'ranch stitched country',pair7(boot7(.32,western=True,heel=.036,sw=(.050,.062),sole=((.25,.16,.10),.008))),['#8a4f2c','#1c1b1c','#d8cdb8','#5a1f22','#22304a']),('sh_tal','Tall riding boots',_s7+'knee high horse',pair7(boot7(.42,heel=.024,sw=(.052,.064),sole=((.10,.09,.08),.008))),LEA7),('sh_heb','Ankle boots with a heel',_s7+'dressy block heel',pair7(boot7(.150,H=.060,sole=((.10,.08,.08),.006))),LEA7),('sh_win','Winter boots with fleece',_s7+'snow warm',pair7(boot7(.22,'canvas',fur=True,lace=6,sole=((.14,.13,.13),.026),heel=.012)),['#5a6a80','#7d5a44','#2b2c2e','#8f9a8b','#7d3f4a']),('sh_run','Running shoes',_s7+'sneakers sport street',pair7(sneak7(chunk=True)),BRT7),('sh_can','Canvas sneakers',_s7+'casual low laces',pair7(sneak7()),BRT7),('sh_hig','High-top sneakers',_s7+'basketball street canvas',pair7(sneak7(True)),['#232325','#c8453c','#ffffff','#26406a','#2f6652','#e0a63a']),('sh_pmp','Pumps with high heels',_s7+'stiletto dressy formal party',pair7(pump7()),['#c8453c','#1c1b1c','#d8b79a','#26406a','#7d3f4a','#c9ccd1','#2f6652']),('sh_gli','Sequin party heels',_s7+'glitter stiletto dance sparkle',pair7(pump7(H=.085,mat='sequn',strap=True)),['#c9ced6','#d9b75a','#b5434f','#3f5f9a','#eab7bf']),('sh_kit','Low heels with a strap',_s7+'dressy dance block heel office',pair7(pump7(H=.040,thin=False,strap=True,pt=.8)),LEA7+['#c8453c']),('sh_pla','Satin platform shoes',_s7+'disco dance high heel',pair7(pump7(H=.075,thin=False,mat='satnn',strap=True,plat=.030,pt=.85)),['#b9a3c9','#c8453c','#d9b75a','#2f6652','#232327']),('sh_flt','Ballet flats with a bow',_s7+'soft slip on',pair7(flat7),['#1c1b1c','#d8b79a','#c8453c','#e3b9bd','#26374a','#c9a24f']),('sh_esp','Espadrilles with rope soles',_s7+'summer beach canvas',pair7(espad7),CLT7),('sh_san','Leather sandals',_s7+'summer beach straps',pair7(slide7('sandal')),LEA7),('sh_sld','Pool slides',_s7+'summer shower stripes street',pair7(slide7()),BRT7),('sh_flp','Flip-flops',_s7+'summer beach pool',pair7(slide7('flip')),BRT7),('sh_slp','House slippers with a fleece edge',_s7+'warm felt bedroom',pair7(slip7),['#8a7663','#7d3f4a','#3c4757','#8f9a8b','#c9a7a0'])]
_a7='clothes closet accessory ';ACC7=[('cl_tir','Tie rack with eight ties',_a7+'necktie wall suit',tier7,None,'w'),('cl_tib','Rolled ties in a divided box',_a7+'necktie drawer suit',ties7,None),('cl_bws','Four bow ties',_a7+'formal suit',bows7,None),('cl_blt','Leather belt, rolled up',_a7+'buckle',belt7(),LEA7),('cl_blr','Belts on a wall rack',_a7+'buckle hooks',beltw7,None,'w'),('cl_sus','Striped suspenders',_a7+'braces suit hang',susp7,['#c8453c','#26406a','#2f6652','#8a7763','#d574a0'],'h'),('cl_scw','Wool scarf with a fringe',_a7+'winter warm hang plaid',scarf7('cl_scw','flann'),['#c8453c','#5a6a80','#5d6b5c','#c9a24f','#8a7763'],'h'),('cl_scs','Silk scarf with flowers',_a7+'hang light',scarf7('cl_scs','bflor',L_=.74,fr=False),['#ffffff','#ffd9d2','#e6f0ff'],'h'),('cl_scf','Silk scarves, folded and rolled',_a7+'drawer flowers',scarff7,None),('cl_psq','Pocket squares in a tray',_a7+'suit handkerchief',pocks7,None),('cl_cuf','Cufflinks in a box',_a7+'suit formal',cufflk7,None),('cl_glv','Leather gloves with fleece',_a7+'winter warm pair',glove7(),LEA7),('cl_glk','Knit gloves',_a7+'winter warm pair wool',glove7('knit'),CLT7),('cl_wtb','Watch box with six watches',_a7+'jewelry wrist time suit',watchb7,None),('cl_wt1','Watch on a cushion',_a7+'jewelry wrist time',watch1,None),('cl_sg1','Sunglasses',_a7+'summer beach street',sung7(0),['#232325','#6e3f24','#c8453c','#ffffff','#26406a']),('cl_sg2','Round sunglasses',_a7+'summer',sung7(1),['#8a5a3c','#232325','#d9b75a','#e3b9bd']),('cl_sg3','Gold sunglasses',_a7+'summer pilot wire',sung7(2),None),('cl_prl','Pearl necklace on a bust',_a7+'jewelry formal',neck7(0),None),('cl_chg','Gold chains on a bust',_a7+'jewelry street star necklace',neck7(1),None),('cl_emr','Green stone necklace on a bust',_a7+'jewelry evening formal sparkle',neck7(2),None),('cl_ear','Earrings on a stand',_a7+'jewelry',earr7,None),('cl_brc','Bracelets on a velvet bar',_a7+'jewelry bangles',brace7,None),('cl_tot','Canvas tote bag',_a7+'shopping beach',tote7,CLT7),('cl_clu','Sequin clutch bag',_a7+'evening party purse',clutch7,['#d9b75a','#c9ced6','#b5434f','#3f5f9a','#3a3b42']),('cl_crs','Shoulder bag with a flap',_a7+'purse leather',cross7,LEA7+['#c8453c']),('cl_wkb','Weekend bag',_a7+'travel duffel canvas',weekb7,['#5a6a80','#8a7763','#5d6b5c','#2b2c2e']),('cl_umb','Umbrella with a wooden crook',_a7+'rain hang',umbr7,['#26374a','#232325','#c8453c','#e0a63a','#2f6652'],'h'),('cl_hbx','Striped hat box',_a7+'round',hatb7,BRT7[1:]),
 ('cl_fje','Folded jeans',_a7+'stack denim',fold7([('denim',(.45,.55,.75)),('denim',(.75,.90,1.1)),('denim',(.30,.38,.55)),('denim',(.9,.9,.9))]),None),('cl_fsw','Folded sweaters',_a7+'stack knit',fold7([('cablk',(1.05,1.0,.9)),('knit',(.25,.35,.55)),('argyl',(1,1,1)),('knit',(.60,.22,.22)),('wool',(.45,.50,.42))],h=.046),None),('cl_fts','Folded T-shirts',_a7+'stack cotton',fold7([('cotton',(.95,.95,.93)),('cotton',(.25,.35,.55)),('bretn',(1,1,1)),('cotton',(.80,.45,.38)),('cotton',(.42,.55,.45)),('cotton',(.16,.16,.17))],h=.021,w=.27),None),('cl_fpj','Folded pajamas',_a7+'sleepwear night stack',fold7([('flann',(.75,.25,.25)),('awnst',(.55,.70,.90)),('dflor',(1,1,1))],h=.034),None),('cl_ftr','Folded trousers',_a7+'stack chinos',fold7([('cotton',(.72,.58,.40)),('cotton',(.24,.30,.40)),('cordu',(.60,.42,.28)),('linen',(.95,.92,.85))],h=.028,w=.24),None),('cl_soc','Socks in a divided box',_a7+'pairs drawer',socks7,None),('cl_und','Boxer shorts in a drawer box',_a7+'underwear folded',undies7,None)]
_d7='closet dressing room clothes store display ';FUR7=[('dr_wal','Shoe wall with sixteen shelves',_d7+'shoes shelving storage',shoew7,['#ffffff','#2b2c2e','#8d9a8c','#d8cfc0']),('dr_tow','Turning shoe tower',_d7+'shoes round shelves',shoetw7,None),('dr_box','Clear shoe boxes',_d7+'shoes stack storage',shoebx7,None),('dr_car','Shoe care box',_d7+'polish brush shine',shoek7,None),('dr_frm','Dress form',_d7+'mannequin sewing',dressf7,['#e9dfcc','#2b2c2e','#8f9a8b','#c79a96']),('dr_sut','Suit form with a vest and tie',_d7+'mannequin tailor classic',suitf7,['#3a4150','#6d6a66','#5a2f2a','#8a7763']),('dr_val','Valet stand',_d7+'suit hanger wooden classic',valet7,['#ffffff','#5a3524','#2b2523','#c98f60']),('dr_isl','Closet island with a glass top',_d7+'drawers ties watches jewelry display',isle7,['#ffffff','#2b2c2e','#8d9a8c','#46566b','#d8cfc0']),('dr_mir','Three-way mirror',_d7+'tailor fitting tall',mirr7,None),('dr_hts','Hat shelf with six pegs',_d7+'wall hooks',hatw7,['#ffffff','#b98f6a','#7a6656','#2b2523'],'w'),('dr_hst','Hat stand for one hat',_d7+'wooden',hatst7,['#ffffff','#c98f60','#5a3524','#2b2523']),('dr_jew','Jewelry cabinet with a mirror lid',_d7+'drawers armoire',jewc7,['#ffffff','#c98f60','#2b2523','#e9e4d6']),('dr_ott','Round velvet seat for the dressing room',_d7+'ottoman pouf stool',ottc7,['#7d3f4a','#2f5d56','#26374a','#c79a96','#b38a45','#777b80']),('dr_lin','Lint roller and clothes brush',_d7+'cleaning',lintr7,None),('dr_ste','Clothes steamer',_d7+'laundry wrinkles',steam7,None)]
for G_ in(HAT7,):add12('Classic','Clothes',[r[:5] for r in G_],'h')
add12('Classic','Clothes',[r[:5] for r in SHO7],'f')
for r in ACC7+FUR7:add12('Classic','Seating' if r[0]=='dr_ott' else 'Clothes',[r[:5]],r[5] if len(r)>5 else 'f')
HPEG['h'].update({i:(y,-(HB-.014),t) for i,y,t in(('cl_fed',.045,.078),('cl_tri',.045,.072),('cl_hom',.045,.080),('cl_bow',.050,.108),('cl_top',.055,.150),('cl_boa',.040,.070),('cl_pan',.045,.078),('cl_shs',.045,.092),('cl_wes',.045,.084),('cl_fla',.026,.040),('cl_new',.034,.066),('cl_ber',.022,.040),('cl_bea',.050,.128),('cl_buc',.040,.080),('cl_snp',.050,.108),('cl_clo',.050,.124),('cl_crn',.012,.068))})
HPEG['k']['dr_hts']=(.022,[(-.45+.18*i,.077,.072) for i in range(6)]);HPEG['s']['dr_hst']=(0,.284,0)
KIT2+=KIT12[K77:]
