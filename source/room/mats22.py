"""For the Tudor cottage, own designs: oak panels carved like folded linen, slates of many colors, clinker brick, odd-shaped flagstones, a briar-rose wallpaper; two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['linfo','slatv','clink','flagt','briar']");exec(src);g=np.random.RandomState(1927)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(27)
import json as _j;_K=_j.load(open('site/mats.json'))
# ---------- oak panels, each carved in upright folds
nx,ny=3,2;fx,fy=(x*nx)%1,(y*ny)%1;ix,iy=np.floor(x*nx).astype(int),np.floor(y*ny).astype(int);fr=.115;fv=.115*ny/nx*1.0;ins=(fx>fr)&(fx<1-fr)&(fy>fv)&(fy<1-fv);u=np.clip((fx-fr)/(1-2*fr),0,1);v=np.clip((fy-fv)/(1-2*fv),0,1);fold=(.5+.5*np.cos(u*2*pi*4))**1.5
edge=.055+.030*np.cos(u*2*pi*4);inn=(v>edge)&(v<1-edge)&(u>.035)&(u<.965);h=np.where(ins,np.where(inn,.35+.75*fold,.12),1.25);bev=np.minimum(np.minimum(fx-fr,1-fr-fx)*nx**-1,np.minimum(fy-fv,1-fv-fy)/ny)
gu=nz(1.,1.,(60,1.));gs=nz(1.,1.,(1.,60));gr=np.where(ins|((fx<fr)|(fx>1-fr)),nz(1.,1.,(26,.8)) if 0 else nz(1.,1.,(.8,26)) if 0 else gu,gs);sh=np.where(ins,np.where(inn,.70+.30*fold,.62),1.);sh=np.where((np.abs(bev)<.0035),.42,sh);jt=(np.abs(fx-0)<.0)|(((fx<fr)|(fx>1-fr))&False);tone=(R.rand(ny,nx)*.14-.07)[iy,ix]
A=np.array([.445,.315,.21])[None,None]*(1+np.where(ins,tone,0)+.055*gr+nz(1.,.012))[...,None]*(sh**.8)[...,None];j2=(np.abs(((x*nx+.5)%1)-.5)<.0035)&True;A=np.where(j2[...,None]&~ins[...,None],A*.55,A)
save('linfo','Oak panels like folded linen','Walls',np.clip(A,0,1),gf(h*5.5+gr*.10,1.3,mode='wrap'),.46+.04*gr,1.62,['#ffffff','#a98a70','#e8c9a0','#6f5a4a'],2.2,ks=.45)
# ---------- slates of green, purple, gray and rust, no two alike
nr=9;row=np.floor(y*nr).astype(int);fy=(y*nr)%1;A=np.zeros(x.shape+(3,));H=np.zeros_like(x);ln=np.zeros_like(x);PAL=[(.40,.43,.46),(.35,.38,.42),(.44,.47,.43),(.45,.40,.44),(.39,.45,.41),(.50,.49,.46),(.52,.42,.35),(.32,.34,.38),(.42,.42,.50)]
for r in range(nr):
    w=R.uniform(.7,1.35,7);e=np.r_[0,np.cumsum(w/w.sum())];o=R.rand();X=(x-o)%1;last=-1
    for i in range(7):
        k=R.randint(len(PAL));k=(k+1)%len(PAL) if k==last else k;last=k;mm=(row==r)&(X>=e[i])&(X<e[i+1]);c=np.array(PAL[k])*R.uniform(.86,1.12);A[mm]=c;low=R.uniform(0,.05);H=np.where(mm,(fy)*1.0+R.uniform(-.10,.10)+(X-e[i])*R.uniform(-1.4,1.4),H);ln=np.where(mm&((X-e[i]<.0032)|(fy>1-.020-low*.6)),1,ln)
rf=nz(1.,1.,(22,22));f2=nz(1.,1.,(5,40));A=A*(1+.055*rf+.05*f2-.18*np.exp(-fy/.07))[...,None];A=np.where(ln[...,None]>0,A*.36,A);save('slatv','Slate of many colors','Outside',np.clip(A,0,1),gf(np.where(ln>0,-1.2,H*2.4)+rf*.16+f2*.12,1.,mode='wrap'),.58-.05*rf,1.95,None,1.9,ks=.4)
# ---------- clinker brick: overburnt, crooked, some of them standing out
nr=12;row=np.floor(y*nr).astype(int);fy=(y*nr)%1;A=np.zeros(x.shape+(3,));H=np.zeros_like(x);wob=nz(1.,.0022,(26,26));PAL=[(.52,.27,.19),(.46,.22,.16),(.57,.32,.21),(.38,.19,.16),(.30,.18,.18),(.60,.38,.26),(.42,.26,.22),(.24,.16,.17)];M_=np.ones_like(x)>1
for r in range(nr):
    for i in range(4):
        x0=(i+(.5 if r%2 else 0))/4;dx=((x-x0+wob+.5)%1)-.5;yc=(r+.5)/nr;dy=y+wob*.7-yc+R.uniform(-.10,.10)/nr*.4;a=R.uniform(-.018,.018);dx2,dy2=dx+dy*a,dy-dx*a;hw,hh=.125-.0062-R.uniform(0,.004),.5/nr-.0062-R.uniform(0,.004);d=np.minimum(hw-np.abs(dx2),hh-np.abs(dy2));mm=(d>0)&(row==r) if 0 else d>0;k=R.randint(len(PAL)) if R.rand()<.9 else 7;c=np.array(PAL[k])*R.uniform(.9,1.1);A[mm]=c;out=R.choice([0,0,0,.5,1.2]);H=np.where(mm,1.2+out+np.clip(d/.006,0,1)*.6+dx2*R.uniform(-3,3)+dy2*R.uniform(-9,9),H);M_|=mm
b1=nz(1.,1.,(24,24));b2=nz(1.,1.,(90,90));bl=np.clip((nz(1.,1.,(12,12))-.9)/1.1,0,1);A=A*(1+.10*b1+.07*b2)[...,None];A=A*(1-(bl*M_)[...,None]*np.array([.40,.40,.32]));A=np.where(M_[...,None],A,np.array([.60,.56,.49])*(1+.05*b2)[...,None]);save('clink','Clinker brick','Brick',np.clip(A,0,1),gf(H*2.+b2*.12,1.,mode='wrap'),.72-.12*bl*M_+.04*b1,.93,None,2.3,ks=.3)
# ---------- flagstones of odd shapes fitted together
n=5;pt=np.array([((i+.5+R.uniform(-.36,.36))/n,(j+.5+R.uniform(-.36,.36))/n) for i in range(n) for j in range(n)]);wx,wy=x+nz(1.,.004,(18,18)),y+nz(1.,.004,(18,18));D_=[]
for p in pt:D_.append(np.hypot(((wx-p[0]+.5)%1)-.5,((wy-p[1]+.5)%1)-.5))
D_=np.stack(D_);o=np.argsort(D_,0)[:2];d1=np.take_along_axis(D_,o[:1],0)[0];d2=np.take_along_axis(D_,o[1:2],0)[0];c0,c1=pt[o[0]],pt[o[1]];dl=c0-c1;dl=((dl+.5)%1)-.5;gap=(d2**2-d1**2)/(2*np.hypot(dl[...,0],dl[...,1])+1e-9);PL=np.array([(.70,.65,.55),(.62,.59,.53),(.66,.58,.47),(.57,.56,.53),(.74,.68,.57),(.60,.53,.45),(.65,.63,.58)]);C=PL[R.randint(len(PL),size=len(pt))]*R.uniform(.92,1.07,(len(pt),1));A=C[o[0]];st=gap>.0085;b1=nz(1.,1.,(14,14));b2=nz(1.,1.,(60,60));b3=nz(1.,1.,(5,18))
A=A*(1+.05*b1+.035*b2+.03*b3)[...,None];A=np.where(st[...,None],A*(1-.22*np.exp(-(gap-.0085)/.006))[...,None],np.array([.50,.46,.39])*(1+.06*b2)[...,None]);save('flagt','Odd-shaped flagstones','Stone',np.clip(A,0,1),gf(np.where(st,1.3+np.clip((gap-.0085)/.010,0,1)*.7,0)*1.6+b1*.20+b2*.08,1.1,mode='wrap'),.70+.04*b1,1.9,['#ffffff','#cfc6b8','#b9bcc0','#d9c3a0'],1.7,ks=.35)
# ---------- briar-rose wallpaper: one wandering stem with leaves, thorns, buds and open roses
Z=1600;im=Image.new('RGB',(Z,Z),hx('#efe6cf'));D=ImageDraw.Draw(im);GR=[hx('#5f7a55'),hx('#7d9468'),hx('#4a6349')];ST=hx('#6b5a40')
def al(f):
    for ox in(-Z,0,Z):
        for oy in(-Z,0,Z):f(ox,oy)
def lf(X,Y,a,l,c):
    t=np.linspace(0,1,9);w=l*.30*np.sin(t*pi)**.8;ca,sa=np.cos(a),np.sin(a);P=[(X+l*t_*ca-w_*sa,Y+l*t_*sa+w_*ca) for t_,w_ in zip(t,w)]+[(X+l*t_*ca+w_*sa,Y+l*t_*sa-w_*ca) for t_,w_ in zip(t[::-1],w[::-1])];al(lambda ox,oy:(D.polygon([(p+ox,q+oy) for p,q in P],fill=c),D.line([(X+ox,Y+oy),(X+l*.9*ca+ox,Y+l*.9*sa+oy)],fill=tuple(int(k*.78) for k in c),width=3)))
def tw(P,w,c):al(lambda ox,oy:D.line([(p+ox,q+oy) for p,q in P],fill=c,width=w,joint='curve'))
def rose(X,Y,r,a,A_,B):
    for k in range(5):
        q=a+k*2*pi/5;P=[]
        for t in np.linspace(-1,1,15):th=q+t*.66;rr=r*(1.0-.10*np.cos(t*pi*2)*0-.13*np.exp(-(t/.18)**2)-.30*abs(t)**4);P.append((X+rr*np.cos(th),Y+rr*np.sin(th)))
        al(lambda ox,oy:(D.polygon([(X+ox,Y+oy)]+[(p+ox,s+oy) for p,s in P],fill=A_),D.line([(p+ox,s+oy) for p,s in P],fill=B,width=4)))
        for z in(-.28,0,.28):al(lambda ox,oy:D.line([(X+ox+r*.30*np.cos(q+z),Y+oy+r*.30*np.sin(q+z)),(X+ox+r*.66*np.cos(q+z*.8),Y+oy+r*.66*np.sin(q+z*.8))],fill=B,width=3))
    al(lambda ox,oy:D.ellipse([X+ox-r*.24,Y+oy-r*.24,X+ox+r*.24,Y+oy+r*.24],fill=hx('#d9a441')))
    for k in range(12):q=k*pi/6;al(lambda ox,oy:D.ellipse([X+ox+r*.31*np.cos(q)-5,Y+oy+r*.31*np.sin(q)-5,X+ox+r*.31*np.cos(q)+5,Y+oy+r*.31*np.sin(q)+5],fill=hx('#b9822f')))
PK=[(hx('#d98f8c'),hx('#b3605f')),(hx('#e8bdb0'),hx('#c98a7c')),(hx('#c9706e'),hx('#96474a'))];ros=[]
for s,x0 in((1,.25),(-1,.75)):
    cx=lambda t:x0*Z+120*np.sin(2*pi*t);T_=np.linspace(0,1,120);tw([(cx(t),t*Z) for t in T_],13,ST)
    for k in range(6):
        t=(k+.5)/6;sd=(1,-1)[k%2];X,Y=cx(t),t*Z;a0=(0 if sd>0 else pi);u=np.linspace(0,1,24);L_=285+35*((k+(s>0))%3);cur=[(X+sd*L_*q*(1-.25*q),Y-150*np.sin(q*2.2)*(1,.7,.85)[k%3]) for q in u];tw(cur,8,ST)
        for i in(4,8,12,16,20):px,py=cur[i];dxy=np.arctan2(cur[i+1][1]-py,cur[i+1][0]-px);[lf(px,py,dxy+e*R.uniform(.7,1.1),R.uniform(62,88),GR[(i//4+k)%3]) for e in(1,-1)]
        ros.append((*cur[-1],(98,78,88)[k%3],R.uniform(0,6),PK[(k+(s>0))%3]))
        for i in(7,14):px,py=cur[i];q=dxy+R.uniform(-1.9,-1.3);bx,by=px+80*np.cos(q),py+80*np.sin(q);tw([(px,py),(bx,by)],5,ST);al(lambda ox,oy:(D.ellipse([bx+ox-19,by+oy-23,bx+ox+19,by+oy+17],fill=PK[k%3][0]),D.pieslice([bx+ox-21,by+oy-12,bx+ox+21,by+oy+26],0,180,fill=GR[2])))
    for t in np.arange(0,1,1/22):sd=1 if R.rand()<.5 else -1;lf(cx(t),t*Z,(0 if sd>0 else pi)+R.uniform(-.7,.7),R.uniform(58,84),GR[R.randint(3)])
[rose(*r[:4],*r[4]) for r in ros]
Zq=x.shape[0];im=im.filter(ImageFilter.GaussianBlur(1.0)).resize((Zq,Zq),Image.LANCZOS);A=np.asarray(im,float)/255*(1+nz(1.,.010,(2,2))[...,None]);save('briar','Briar roses','Wallpaper',np.clip(A,0,1),nz(1.,.05,(60,60)),.86+nz(3,.02),1.05,['#ffffff','#c9d8c4','#c6d2dc','#e6cfa4'],.4,ks=.2)
# ---------- rugs
def rug(c):
    im=Image.new('RGB',(2400,1600),hx(c));return im,ImageDraw.Draw(im)
def wool(im,s=6.):A=np.asarray(im,float);tw_=((np.add.outer(np.arange(1600),np.arange(2400))//4)%2*2-1)*3.;return Image.fromarray(np.clip(A+tw_[...,None]+R.normal(0,s,A.shape[:2])[...,None],0,255).astype('u1'))
def ros5(D,X,Y,r,a,c,e,m_):
    for k in range(5):q=a+k*2*pi/5;D.ellipse([X+r*.56*np.cos(q)-r*.46,Y+r*.56*np.sin(q)-r*.46,X+r*.56*np.cos(q)+r*.46,Y+r*.56*np.sin(q)+r*.46],fill=c,outline=e,width=max(2,int(r*.06)))
    D.ellipse([X-r*.26,Y-r*.26,X+r*.26,Y+r*.26],fill=m_,outline=e,width=max(2,int(r*.05)))
def lv(D,X,Y,a,l,c,w=.27):t=np.linspace(0,1,9);wd=l*w*np.sin(t*pi);ca,sa=np.cos(a),np.sin(a);D.polygon([(X+l*q*ca-k*sa,Y+l*q*sa+k*ca) for q,k in zip(t,wd)]+[(X+l*q*ca+k*sa,Y+l*q*sa-k*ca) for q,k in zip(t[::-1],wd[::-1])],fill=c)
# a meadow of small plants on dark blue-green, no two rows the same, with a red border of leaves
im,D=rug('#7a2b28');D.rectangle([120,120,2279,1479],fill=hx('#1f3a3b'));FL=['#d8c49a','#c9584a','#d99a3f','#8fb0b8','#cf8f86','#e6dcc0'];LG=[hx('#6f8a58'),hx('#4f6f50'),hx('#8a9a5f')]
for j in range(9):
    for i in range(14):
        X=230+i*150+(75 if j%2 else 0)+R.uniform(-14,14);Y=215+j*143+R.uniform(-12,12)
        if X>2190:continue
        k=(i*3+j*5)%4;c=hx(FL[(i+j*2)%6]);st=LG[(i+j)%3];D.line([(X,Y+58),(X,Y)],fill=st,width=6);[lv(D,X,Y+58-q*17,-pi/2+e*(1.05-.12*q),44-6*q,st) for q in range(3) for e in(-1,1)]
        if k==0:ros5(D,X,Y-16,30,-pi/2,c,hx('#1f3a3b'),hx('#e0b04a'))
        elif k==1:[D.ellipse([X+dx-12,Y+dy-12,X+dx+12,Y+dy+12],fill=c) for dx,dy in((0,-34),(-20,-14),(20,-14),(0,-6))]
        elif k==2:[lv(D,X,Y+4,-pi/2+a,46,c,.20) for a in(-.7,-.35,0,.35,.7)]
        else:[(D.line([(X,Y+8),(X+dx,Y-22)],fill=st,width=4),D.ellipse([X+dx-14,Y-46,X+dx+14,Y-16],fill=c)) for dx in(-26,0,26)]
for sd in range(2):
    for y0 in((60,1540)[sd],):
        for i in range(30):X=40+i*80;s_=(1,-1)[i%2];D.line([(X,y0+18*s_),(X+80,y0-18*s_)],fill=hx('#d8c49a'),width=6);lv(D,X+40,y0,s_*1.1,52,LG[2]);i%3==0 and ros5(D,X+40,y0,22,0,hx('#d8c49a'),hx('#7a2b28'),hx('#d99a3f'))
    for x0 in((60,2340)[sd],):
        for i in range(1,19):Y=40+i*80;s_=(1,-1)[i%2];D.line([(x0+18*s_,Y),(x0-18*s_,Y+80)],fill=hx('#d8c49a'),width=6);lv(D,x0,Y+40,pi/2+s_*1.1,52,LG[2]);i%3==0 and ros5(D,x0,Y+40,22,0,hx('#d8c49a'),hx('#7a2b28'),hx('#d99a3f'))
[D.rectangle([o,o,2399-o,1599-o],outline=hx('#d8c49a'),width=7) for o in(8,116)];picz('rugtp',wool(im),1152,768)
# green, crossed by golden bands like a plaster ceiling, with a rose in every field
im,D=rug('#2f4a39');G=hx('#c2a05a');G2=hx('#8a6f3a');D.rectangle([150,150,2249,1449],fill=hx('#3b5a46'))
ly=Image.new('RGB',(2400,1600),hx('#3b5a46'));Dl=ImageDraw.Draw(ly);px,py=350,325
for i in range(-8,16):
    for w,c in((34,G2),(22,G),(6,hx('#3b5a46'))):
        for e in(1,-1):Dl.line([(150+i*px,150),(150+i*px+e*px*4,150+py*4)],fill=c,width=w)
for i in range(13):
    for j in range(9):
        X,Y=150+i*px/2,150+j*py/2
        if (i+j)%2:(ros5(Dl,X,Y,62,-pi/2,hx('#b5473f'),hx('#6e2524'),hx('#e6cf8a')),[lv(Dl,X+66*np.cos(a),Y+66*np.sin(a),a,40,hx('#9fb06a')) for a in np.arange(5)*2*pi/5-pi/2+pi/5],ros5(Dl,X,Y,30,pi/2,hx('#e6d9b8'),hx('#6e2524'),hx('#e0b04a')))
        else:Dl.ellipse([X-22,Y-22,X+22,Y+22],fill=G,outline=G2,width=5)
im.paste(ly.crop((150,150,2250,1450)),(150,150))
for i in range(24):
    for y0 in(75,1525):X=100+i*2200/23;ros5(D,X,y0,30,0,G if i%2 else hx('#b5473f'),hx('#22382b'),hx('#e6d9b8'))
for i in range(1,15):
    for x0 in(75,2325):Y=75+i*1450/15;ros5(D,x0,Y,30,0,G if i%2 else hx('#b5473f'),hx('#22382b'),hx('#e6d9b8'))
[D.rectangle([o,o,2399-o,1599-o],outline=G,width=8) for o in(12,140)];picz('rugtu',wool(im),1152,768)
M['darkw']={'t':'walnut','rep':1.0,'fab':0,'c':[.36,.25,.175],'r':1,'m':0}   # old dark oak for trim
print(len(L))
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
