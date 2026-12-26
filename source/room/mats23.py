"""For the treehouse, own designs: bark shingles, mossy shakes, planks in many paints, leaf-shaped tiles, a canopy wallpaper; two rugs -> site/mats, finishes.json"""
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'barks','mossy','plkmx','leaft','canop'").replace('1927','41').replace('RandomState(27)','RandomState(41)'))
exec('\n'.join(_s[[i for i,l in enumerate(_s) if l.startswith('def al(f)')][0]:[i for i,l in enumerate(_s) if l.startswith('def rose')][0]]))
# ---------- shingles of bark, thick and furrowed
nr=5;row=np.floor(y*nr).astype(int);fy=(y*nr)%1;A=np.zeros(x.shape+(3,));H=np.zeros_like(x);ln=np.zeros_like(x);PAL=[(.40,.31,.24),(.34,.27,.21),(.46,.37,.29),(.37,.32,.27),(.43,.32,.23),(.31,.25,.20)]
fur=nz(1.,1.,(30,3.2));fu2=nz(1.,1.,(60,9));fin=nz(1.,1.,(8,1.5));wx=x+nz(1.,.0016,(10,30))
for r in range(nr):
    w=R.uniform(.7,1.4,6);e=np.r_[0,np.cumsum(w/w.sum())];o=R.rand();X=(wx-o)%1
    for i in range(6):c=np.array(PAL[R.randint(6)])*R.uniform(.9,1.1);mm=(row==r)&(X>=e[i])&(X<e[i+1]);A[mm]=c;H=np.where(mm,fy+R.uniform(-.12,.12),H);ln=np.where(mm&((X-e[i]<.0042)|(fy>.972-.03*R.rand())),1,ln)
g_=np.clip(fur*.6+fu2*.5,-1.6,1.6);A=A*(1+.20*g_+.05*fin-.20*np.exp(-fy/.06))[...,None];li=np.clip((nz(1.,1.,(12,12))-1.35)/.8,0,1)[...,None]*.55;A=A*(1-li)+np.array([.55,.60,.48])*li;A=np.where(ln[...,None]>0,A*.32,A)
save('barks','Bark shingles','Outside',np.clip(A,0,1),gf(np.where(ln>0,-1.6,H*2.4+g_*.9)+fin*.12,.9,mode='wrap'),.82-.03*g_,2.1,['#ffffff','#d8c0a4','#b7a99a'],2.4,ks=.25)
# ---------- cedar shakes with moss along their edges
nr=8;row=np.floor(y*nr).astype(int);fy=(y*nr)%1;A=np.zeros(x.shape+(3,));H=np.zeros_like(x);ln=np.zeros_like(x);PAL=[(.45,.40,.34),(.40,.36,.31),(.50,.44,.36),(.36,.33,.29),(.47,.39,.31)]
for r in range(nr):
    w=R.uniform(.55,1.5,10);e=np.r_[0,np.cumsum(w/w.sum())];o=R.rand();X=(x-o)%1
    for i in range(10):c=np.array(PAL[R.randint(5)])*R.uniform(.88,1.12);q=.985-.075*R.rand();mm=(row==r)&(X>=e[i])&(X<e[i+1]);A[mm]=c;H=np.where(mm,fy+R.uniform(-.1,.1),H);ln=np.where(mm&((X-e[i]<.0032)|(fy>q)),1,ln)
gr=nz(1.,1.,(26,1.3));A=A*(1+.10*gr-.20*np.exp(-fy/.08))[...,None];big=nz(1.,1.,(46,46));sm=nz(1.,1.,(6,6));ms=np.clip(big*.9+sm*.45+1.1*np.exp(-((1-fy)/.22)**2)-1.15,0,1);gn=np.array([.36,.46,.20])*(1+.16*sm+.10*nz(1.,1.,(2,2)))[...,None];A=np.where(ln[...,None]>0,A*.34,A);A=A*(1-ms[...,None])+gn*ms[...,None]
save('mossy','Mossy shakes','Outside',np.clip(A,0,1),gf(np.where(ln>0,-1.2*(1-ms),H*2.6)+gr*.14+ms*(1.0+.35*sm),.9,mode='wrap'),.78+.10*ms,1.9,['#ffffff','#cfd6c0','#c9b59a'],2.,ks=.25)
# ---------- planks painted many colors, worn at the edges
n=9;ix=np.floor(x*n).astype(int);fx=(x*n)%1;PAL=[hx(c) for c in('#8fb0a4','#e4d6b4','#d99a5c','#6f97a8','#b9c79a','#c9745c','#efe8d6','#8a9fb5','#e0bd6c')];C=np.array(PAL)/255.;A=C[ix];gr=nz(1.,1.,(40,1.4));kn=nz(1.,1.,(46,7));wr=np.clip(gr*.45+kn*.55+1.3*np.exp(-np.minimum(fx,1-fx)/.05)-1.55,0,1)[...,None];WD=np.array([.60,.47,.33])*(1+.10*gr)[...,None];A=A*(1+.035*gr+.02*kn)[...,None];A=A*(1-wr)+WD*wr;ed=(fx<.022)|(fx>.978);jy=np.zeros_like(x)>1
for i in range(n):q=R.rand();jy|=(ix==i)&(np.abs(((y-q+.5)%1)-.5)<.0022)
A=np.where((ed|jy)[...,None],A*.42,A);save('plkmx','Planks in nine paints','Walls',np.clip(A,0,1),gf(np.where(ed|jy,-1.4,0)+gr*.16-wr[...,0]*.35,.8,mode='wrap'),.55+.22*wr[...,0]+.02*gr,1.35,['#ffffff','#dfe6e2','#e9d7bd'],2.,ks=.4)
# ---------- leaf-shaped tiles standing in rows
nx,ny=8,4;A=np.ones(x.shape+(3,))*np.array([.86,.85,.78]);H=np.zeros_like(x)-.9;b1=nz(1.,1.,(18,18));PAL=[(.23,.42,.30),(.30,.50,.34),(.19,.36,.29),(.40,.56,.36),(.27,.47,.40),(.47,.60,.38)]
for j in range(2*ny):
    for i in range(nx):
        cx=(i+(.5 if j%2 else 0))/nx;cy_=(j)/(2*ny);dx=((x-cx+.5)%1)-.5;dy=((y-cy_+.5)%1)-.5;u=dy/(1/(2*ny));hw=(.5/nx)*np.cos(np.clip(u,-1,1)*pi/2)**1.0-.0052;mm=(np.abs(u)<.955)&(np.abs(dx)<hw);c=np.array(PAL[R.randint(6)])*R.uniform(.9,1.12);d=np.clip((hw-np.abs(dx))/.012,0,1);ve=np.exp(-(dx/.0016)**2)*(np.abs(u)<.8);A=np.where(mm[...,None],c*(1+.10*b1+.10*(1-d)-.20*ve)[...,None],A);H=np.where(mm,d**.5*1.2-ve*.5,H)
A=A*.70+.30*np.array([.80,.83,.72]);save('leaft','Leaf-shaped tiles','Tile',np.clip(A,0,1),gf(H*2.+b1*.10,1.,mode='wrap'),np.where(H>-.5,.16,.8),.95,['#ffffff','#bcd2e0','#e9d3a0','#e6b9a2'],2.,ks=.6)
# ---------- looking up into leaves, small birds among them
Z=1600;im=Image.new('RGB',(Z,Z),hx('#e9efe2'));D=ImageDraw.Draw(im)
for cs,k,l0,l1 in((['#d3dfcb','#c9d8c2'],150,110,170),(['#aac29a','#b7cba4','#9db890'],150,90,140),(['#7d9f6c','#8fae78','#6b8f60','#a9b86c'],110,75,120)):
    for q in range(k):lf(R.uniform(0,Z),R.uniform(0,Z),R.uniform(0,6.28),R.uniform(l0,l1),hx(cs[R.randint(len(cs))]))
BR=hx('#7a6248')
for k in range(5):
    X,Y=(k*.2+.1)*Z,((k*2)%5*.2+.1)*Z;a=.35*(-1)**k;P=[(X+t*330*np.cos(a),Y+t*330*np.sin(a)-60*np.sin(t*pi)) for t in np.linspace(0,1,20)];tw(P,11,BR)
    for i in range(3,20,3):[lf(*P[i],a+e*R.uniform(.6,1.1),R.uniform(80,115),hx(['#5f8455','#7a9c62','#4f7550'][R.randint(3)])) for e in(1,-1)]
    bx_,by=P[9][0],P[9][1]-34;c=[hx('#d98a4a'),hx('#5f8fa8'),hx('#d0b04a')][k%3];s=1 if k%2 else -1
    al(lambda ox,oy:(D.ellipse([bx_+ox-42,by+oy-28,bx_+ox+42,by+oy+28],fill=c),D.polygon([(bx_+ox-s*36,by+oy-6),(bx_+ox-s*104,by+oy+12),(bx_+ox-s*98,by+oy+30),(bx_+ox-s*30,by+oy+16)],fill=tuple(int(v*.72) for v in c)),D.ellipse([bx_+ox+s*34-23,by+oy-48,bx_+ox+s*34+23,by+oy-2],fill=c),D.polygon([(bx_+ox+s*54,by+oy-32),(bx_+ox+s*80,by+oy-24),(bx_+ox+s*54,by+oy-16)],fill=hx('#4a3a2c')),D.ellipse([bx_+ox+s*40-4,by+oy-33,bx_+ox+s*40+4,by+oy-25],fill=hx('#22201c')),D.chord([bx_+ox-34,by+oy-22,bx_+ox+20,by+oy+22],0,180,fill=tuple(int(v*.82) for v in c))))
Zq=x.shape[0];im=im.filter(ImageFilter.GaussianBlur(1.0)).resize((Zq,Zq),Image.LANCZOS);A=np.asarray(im,float)/255*(1+nz(1.,.010,(2,2))[...,None]);save('canop','Leaves and small birds','Wallpaper',np.clip(A,0,1),nz(1.,.05,(60,60)),.86+nz(3,.02),1.25,['#ffffff','#c9d8e4','#ecd9b0'],.4,ks=.2)
# ---------- rugs
exec('\n'.join(_s[[i for i,l in enumerate(_s) if l.startswith('def rug(c)')][0]:][:3]))
def LF(D,X,Y,a,l,c,v,wd=.36):
    t=np.linspace(0,1,21);w=l*wd*np.sin(t**.85*pi)**.9;ca,sa=np.cos(a),np.sin(a);f=lambda u,z:(X+u*ca-z*sa,Y+u*sa+z*ca);D.polygon([f(l*q,k) for q,k in zip(t,w)]+[f(l*q,-k) for q,k in zip(t[::-1],w[::-1])],fill=c);D.line([f(-l*.10,0),f(l*.93,0)],fill=v,width=9)
    for q in(.22,.38,.54,.70):k=l*wd*np.sin(q**.85*pi)**.9*.80;[D.line([f(l*q,0),f(l*(q+.13),s*k)],fill=v,width=6) for s in(-1,1)]
im,D=rug('#e6dcc2');CL=['#5f7f58','#8aa06a','#c98a4a','#3f6b62','#d3ae5a','#b5674a']
for j in range(4):
    for i in range(7):X=(i+.5+(.25 if j%2 else -.25))*2400/7;Y=(j+.5)*1600/4;a=(-1.1 if (i+j)%2 else -2.0)+R.uniform(-.25,.25);l=300;LF(D,X-l*.45*np.cos(a),Y-l*.45*np.sin(a),a,l,hx(CL[(i*2+j*3)%6]),hx('#e6dcc2'))
for o,c,w in((0,'#3f5f4f',46),(66,'#c98a4a',12)):D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w)
picz('ruglf',wool(im),1152,768)
im,D=rug('#b98d5e');cx,cy_=1010,860;t=np.linspace(0,2*pi,240);PH=R.uniform(0,6,(3,));cs=['#d9b585','#c79c6a','#e2c496','#bd8f5c']
for k in range(26,0,-1):
    rr=k*66*(1+.05*np.sin(2*t+PH[0])+.035*np.sin(3*t+PH[1]+k*.03)+.018*np.sin(7*t+PH[2]+k*.05));D.polygon([(cx+q*np.cos(a)*1.18,cy_+q*np.sin(a)) for q,a in zip(rr,t)],fill=hx(cs[k%4]));D.line([(cx+q*np.cos(a)*1.18,cy_+q*np.sin(a)) for q,a in zip(rr,t)],fill=hx('#8a6038'),width=(9,5,7,4)[k%4])
D.line([(cx,cy_),(cx+520,cy_-300),(cx+900,cy_-560)],fill=hx('#8a6038'),width=8);[D.rectangle([o,o,2399-o,1599-o],outline=hx(c),width=w) for o,c,w in((0,'#4f3a28',50),(50,'#6f8f5a',16))];picz('rugrn',wool(im),1152,768)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))

import json as _j;_m=_j.load(open('site/mats.json'));_m['ropeb']=dict(t='cord',rep=.12,fab=1,c=[.86,.62,.36],r=1,m=0);_m['footg']=dict(t='stone',rep=.9,fab=0,c=[.46,.45,.42],r=.9,m=0);_j.dump(_m,open('site/mats.json','w'),separators=(',',':'))   # rope and grey footing stone, for the outside of the treehouse
