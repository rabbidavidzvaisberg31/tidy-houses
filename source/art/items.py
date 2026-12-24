"""Every pick-up-able object. Origin = bottom centre (stand) or hook point (hang). tint=1 parts take the instance colour."""
from mesh import *
W='#ffffff'; K='#2b2530'; GOLD='#f2b84b'
I={}
def item(f): I[f.__name__]=f; return f
def eye(x,y,z,s=.016): return [ball(s,n=10,m=8,c=K,rough=.12).t(x,y,z), ball(s*.38,n=6,m=5,c=W,rough=.1).t(x+s*.35,y+s*.4,z+s*.75)]
def cheeks(x,y,z,s=.02,c='#ff8fa0'): return [ball(s,s*.6,s*.35,n=8,m=6,c=c,rough=.8).t(q*x,y,z) for q in(-1,1)]

# ---------- books, frames, decor
def book(w,h,d,k):
    c=dict(c=W,tint=1,rough=.45)
    out=[rbox(w,h,.022,.01,**c).t(0,0,d/2-.011),rbox(.018,h,d,.008,**c).t(-w/2+.009),rbox(.018,h,d,.008,**c).t(w/2-.009),
         rbox(w-.03,h-.03,d-.03,.004,c='#fff4dc',rough=.9).t(0,.015,-.008)]
    g=dict(c='#ffe9b0',rough=.3)
    if k%3==0: out+=[rbox(w*.8,.014,.01,.004,**g).t(0,h*q,d/2) for q in(.14,.2,.84)]
    if k%3==1: out+=[extrude(star(w*.3),.012,.004,**g).t(0,h*.75,d/2),rbox(w*.8,.05,.01,.004,c='#fff4dc').t(0,h*.12,d/2)]
    if k%3==2: out+=[rbox(w*.62,h*.42,.01,.004,c='#fff4dc').t(0,h*.4,d/2),extrude(heart(w*.2),.012,.004,c=W,tint=1).t(0,h*.62,d/2+.006)]
    return join(*out)
for i,(w,h) in enumerate([(.13,.30),(.12,.335),(.15,.37),(.12,.405),(.14,.44),(.13,.475)]): I[f'book{i}']=(lambda w=w,h=h,i=i:book(w,h,.27,i))

@item
def plant():
    o=[lathe([(0,0),(.075,0),(.09,.012),(.115,.14),(.125,.145),(.125,.17),(.105,.17),(.1,.15),(0,.15)],c=W,tint=1,rough=.3),cyl(.1,.012,c='#6b4632',rough=1).t(0,.148)]
    rng=np.random.RandomState(3)
    for i in range(15):
        a=i*2.4; L=.2+.12*rng.rand(); lean=.25+.75*rng.rand()
        def f(u,v,a=a,L=L,lean=lean):
            w=.05*np.sin(pi*np.clip(u*.97+.03,0,1))**.8*(v*2-1); r=lean*L*.8*u**1.4; y=.15+L*u-.12*lean*u**3*L*2
            y=y+.35*np.abs(w); return r*np.sin(a)+w*np.cos(a),y,r*np.cos(a)-w*np.sin(a)
        l=surf(f,9,5,rough=.35,pat=LEAF).grad('#2f9e5b','#8fe07a'); b=l.copy();b.F=b.F[:,::-1];b.N=-b.N; o+=[l,b]
    return join(*o)
@item
def cactus():
    o=[lathe([(0,0),(.08,0),(.11,.13),(.12,.135),(.12,.16),(0,.16)],c=W,tint=1,rough=.35)]
    def rib(r,h): return surf(lambda u,v:(r*(1+.09*np.cos(18*pi*u))*np.sin(2*pi*u)*np.sin(pi*(.04+.96*v)*.5+pi*.5*(1-0))*-1 if 0 else r*(1+.08*np.cos(20*pi*u))*np.sin(2*pi*u)*np.sqrt(np.clip(1-(2*v-1)**4,0,1)),h*v,r*(1+.08*np.cos(20*pi*u))*np.cos(2*pi*u)*np.sqrt(np.clip(1-(2*v-1)**4,0,1))),41,14,c='#4fb878',rough=.6)
    o+=[rib(.075,.26).t(0,.14),rib(.034,.12).t(.105,.25),tube([[.05,.25,0],[.09,.25,0],[.105,.28,0]],.026,c='#4fb878',rough=.6),rib(.03,.09).t(-.1,.21),tube([[-.05,.22,0],[-.085,.22,0],[-.1,.24,0]],.023,c='#4fb878',rough=.6)]
    for a in range(6): o.append(ball(.022,.012,.022,n=8,m=6,c='#ff7fa8',rough=.6).t(.026*cos(a),.405,.026*sin(a)))
    o.append(ball(.014,n=8,m=6,c='#ffd84d').t(0,.415)); return join(*o,*eye(-.028,.29,.076,.012),*eye(.028,.29,.076,.012),*cheeks(.045,.272,.066,.012))
@item
def frame():
    b=.035; o=[rbox(.30,b,.035,.012,c=W,tint=1,rough=.35),rbox(.30,b,.035,.012,c=W,tint=1,rough=.35).t(0,.365),rbox(b,.4,.035,.012,c=W,tint=1,rough=.35).t(-.133),rbox(b,.4,.035,.012,c=W,tint=1,rough=.35).t(.133),
      rbox(.25,.35,.01,.003,c='#fff8ea').t(0,.025,-.005),rbox(.18,.25,.006,.002,.02).grad('#ffb27a','#7fd0ff').t(0,.075,.002),ball(.035,.035,.004,c='#fff3b0',rough=.8).t(.03,.25,.005),
      ball(.07,.05,.004,c='#38a88f',rough=.8).t(-.03,.11,.007),ball(.05,.035,.004,c='#ffd890',rough=.8).t(.045,.1,.009)]
    return join(*o).r('x',-7).t(0,0,.02)
@item
def shell_fan():
    def f(u,v):
        a=(u-.5)*2.5; r=.17*(.12+.88*v)*(1+.03*np.cos(u*22*pi)*v); b=.05*np.sin(pi*v*.75)*(1+.12*np.cos(u*22*pi))*np.cos((u-.5)*2.4)
        return r*np.sin(a),r*np.cos(a)+.01,b
    m=surf(f,67,14,c=W,tint=1,rough=.28); m=m if m.N[:,2].mean()>0 else (setattr(m,'F',m.F[:,::-1]),setattr(m,'N',-m.N),m)[2]
    b=m.copy();b.F=b.F[:,::-1];b.N=-b.N;b.t(0,0,-.012)
    return join(m,b,rbox(.09,.04,.05,.015,c=W,tint=1,rough=.3)).s(1.25).r('x',-12).t(0,0,-.01)
@item
def shell_spiral():
    o=[]; N=9
    for i in range(N):
        t=i/(N-1); r=.098*(1-t)**.9+.008; y=.075+.27*t**.8; o.append(torus(r*.62,r*.5,26,10,c=W if i%2==0 else '#fff3df',tint=1-i%2,rough=.2).r('x',90).r('z',7).t(0,y))
    return join(*o,ball(.006,c='#fff3df').t(0,.36),ball(.062,.05,.03,c='#ffd9c9',rough=.15).r('z',-25).t(.035,.07,.075)).r('z',-10).t(0,.0)
@item
def starfish():
    m=extrude(star(.19,5,.42,6),.07,.034,c=W,tint=1,rough=.75).t(0,.165)
    d=[ball(.009,n=6,m=5,c='#fff0dc').t(cos(pi/2+i*2*pi/5)*r,.165+sin(pi/2+i*2*pi/5)*r,.034) for i in range(5) for r in(.04,.075,.11)]
    return join(m,*d,*eye(-.026,.18,.036,.012),*eye(.026,.18,.036,.012)).r('x',-10)
@item
def mug():
    b=lathe([(0,0),(.07,0),(.082,.012),(.086,.17),(.082,.178),(.076,.17),(.074,.03),(0,.03)],28,c=W,tint=1,rough=.15)
    return join(b,torus(.05,.013,18,8,ang=220,c=W,tint=1,rough=.15).r('z',-110).t(.088,.092),extrude(heart(.032),.01,.004,c=W,rough=.2).t(0,.095,.086))
@item
def vase():
    return join(lathe([(0,0),(.055,0),(.075,.01),(.11,.09),(.1,.17),(.045,.235),(.042,.27),(.06,.29),(.05,.29),(.034,.265),(0,.26)],32,c=W,tint=1,rough=.12),
      *[tube([[0,.26,0],[x*.5,.36,z*.5],[x,y,z]],.005,6,c='#4fa862') for x,y,z in((-.07,.43,0),(.06,.46,.02),(0,.51,-.01))],
      *[join(*[ball(.024,.013,.034,n=8,m=6,c=c,rough=.6).t(0,0,.028).r('y',a*72) for a in range(5)],ball(.015,n=8,m=6,c='#ffd84d').t(0,.006)).r('x',55).t(x,y,z) for x,y,z,c in((-.07,.43,.01,'#ff9db8'),(.06,.46,.03,'#ffffff'),(0,.51,0,'#ffc2a0'))])
@item
def candle():
    return join(lathe([(0,0),(.06,0),(.075,.008),(.078,.02),(.078,.2),(.074,.205),(.07,.2),(.069,.15),(0,.15)],28,c=W,tint=1,rough=.2),rbox(.09,.07,.004,.002,c='#fff8ea').t(0,.06,.077),
      cyl(.003,.03,.001,6,c=K).t(0,.15),ball(.013,.028,.013,n=10,m=8,c='#ffd27a',pat=UNLIT).t(0,.205),ball(.006,.014,.006,n=8,m=6,c='#fffbe0',pat=UNLIT).t(0,.196,.009))
@item
def lantern():
    o=[rbox(.2,.03,.2,.012,c=W,tint=1,rough=.4),rbox(.2,.03,.2,.012,c=W,tint=1,rough=.4).t(0,.3),lathe([(0,.33),(.09,.33),(.03,.4),(0,.4)],4,c=W,tint=1,rough=.4).r('y',0),torus(.035,.008,16,6,c=GOLD,rough=.25,pat=METAL).t(0,.43),
       cyl(.045,.13,c='#fff3dc',rough=.5).t(0,.03),ball(.018,.04,.018,n=10,m=8,c='#ffc95e',pat=UNLIT).t(0,.195)]
    o+=[rbox(.022,.28,.022,.008,c=W,tint=1,rough=.4).t(x,.025,z) for x in(-.086,.086) for z in(-.086,.086)]; return join(*o)
@item
def camera():
    return join(rbox(.24,.15,.09,.03,c=W,tint=1,rough=.35),rbox(.245,.05,.094,.02,c='#fff3df',rough=.4).t(0,.05),rbox(.09,.035,.07,.012,c='#fff3df').t(0,.145),cyl(.057,.05,.012,c=K,rough=.2).r('x',90).t(0,.076,.04),
      cyl(.045,.012,.004,c='#7fc6ff',rough=.05).r('x',90).t(0,.076,.085),ball(.012,.012,.004,c=W).t(-.015,.09,.098),cyl(.016,.02,.006,14,c='#ff6f61').t(.085,.148),rbox(.035,.025,.01,.005,c='#fff8c8',pat=UNLIT).t(-.085,.11,.045))
@item
def globe():
    m=ball(.13,n=32,m=20,c='#4db8e8',rough=.2); lon=np.arctan2(m.P[:,0],m.P[:,2]); lat=np.arcsin(np.clip(m.P[:,1]/.13,-1,1))
    land=np.sin(lon*2+1)*np.cos(lat*3)+.6*np.sin(lon*3.1-lat*4)+.3*np.cos(lat*6+lon)>.35; m.C[land]=hexc('#7ed37a')
    return join(cyl(.085,.03,.012,c=W,tint=1,rough=.3),cyl(.014,.07,.004,12,c=GOLD,pat=METAL,rough=.25).t(0,.03),torus(.147,.009,28,8,ang=180,c=GOLD,pat=METAL,rough=.25).r('z',70).t(0,.235),m.r('z',-20).t(0,.235))
def plush(body,ears,belly='#fff3df'):
    o=[ball(.105,.11,.09,c=W,tint=1,pat=FABRIC,rough=.95).t(0,.105),ball(.07,.075,.03,c=belly,pat=FABRIC,rough=.95).t(0,.1,.068),ball(.105,.095,.09,c=W,tint=1,pat=FABRIC,rough=.95).t(0,.265,.01),
       ball(.045,.034,.03,c=belly,pat=FABRIC,rough=.95).t(0,.245,.092),ball(.015,.011,.01,n=10,m=8,c=K,rough=.2).t(0,.258,.12),*eye(-.04,.285,.092,.014),*eye(.04,.285,.092,.014),*cheeks(.066,.25,.078,.017)]
    for s in(-1,1):
        o+=[ball(.042,.036,.055,c=W,tint=1,pat=FABRIC,rough=.95).t(s*.075,.036,.075),ball(.035,.065,.035,c=W,tint=1,pat=FABRIC,rough=.95).r('z',s*38).t(s*.112,.15,.03),ball(.02,.02,.006,n=10,m=6,c=belly).t(s*.078,.04,.127)]
        if ears=='bear': o+=[ball(.038,.038,.022,c=W,tint=1,pat=FABRIC,rough=.95).t(s*.077,.345),ball(.022,.022,.012,c='#ffb3b8').t(s*.077,.345,.016)]
        if ears=='bunny': o+=[ball(.03,.1,.02,c=W,tint=1,pat=FABRIC,rough=.95).r('z',-s*12).t(s*.05,.43),ball(.017,.075,.01,c='#ffb3c4').r('z',-s*12).t(s*.05,.43,.014)]
        if ears=='cat': o+=[lathe([(0,0),(.042,0),(.03,.03),(.004,.072),(0,.073)],12,c=W,tint=1,pat=FABRIC,rough=.95).r('z',-s*18).t(s*.066,.325)]
        if ears=='ele': o+=[ball(.075,.08,.018,c=W,tint=1,pat=FABRIC,rough=.95).t(s*.14,.28,-.01),ball(.05,.055,.012,c='#ffc0cc').t(s*.14,.28,.004)]
    if ears=='ele': o.append(tube([[0,.255,.09],[0,.23,.15],[0,.18,.165],[0,.16,.195]],[.034,.028,.022,.02],c=W,tint=1,pat=FABRIC,rough=.95))
    return join(*o)
for e in('bear','bunny','cat','ele'): I['plush_'+e]=(lambda e=e:plush(0,e))
@item
def pillow():
    def f(s):
        def g(u,v):
            x,y=u*2-1,v*2-1; h=(1-np.abs(x)**3.2)**.5*(1-np.abs(y)**3.2)**.5; k=1+.07*(x*x*y*y); return .21*x*k*(1-.06*(1-y*y)),.2+.2*y*k*(1-.06*(1-x*x)),s*.085*h
        return g
    a=surf(f(1),22,22,c=W,tint=1,pat=FABRIC,rough=.95); b=surf(f(-1),22,22,flip=True,c=W,tint=1,pat=FABRIC,rough=.95)
    p=np.linspace(0,1,60); sq=np.array([[*(np.array(f(1)(*q)))] for q in [(t*4,0) if t<.25 else (1,t*4-1) if t<.5 else (3-t*4,1) if t<.75 else (0,4-t*4) for t in p]]); sq[:,2]=0
    return join(a,b,tube(sq,.009,6,caps=False,c='#fff6e6',rough=.9),extrude(star(.075),.012,.005,c='#fff6e6',rough=.9).t(0,.2,.084)).r('x',-12).t(0,0,.03)
@item
def towels():
    return join(*[join(rbox(.34,.07,.25,.034,k=3,c=W,tint=1,pat=FABRIC,rough=1),rbox(.05,.072,.252,.034,k=3,c='#fffaf0',pat=FABRIC,rough=1).t(.09,-.001)) .t(0,i*.068) for i in range(3)])
@item
def basket():
    b=lathe([(0,0),(.13,0),(.145,.015),(.165,.17),(.172,.18),(.165,.19),(.152,.18),(.135,.02),(0,.02)],36,c='#e2b375',pat=STRIPE,rough=.85)
    return join(b,*[torus(.05,.011,14,6,ang=180,c='#c98f4f',rough=.8).t(s*.0,.18).r('y',90).t(s*.165) for s in(-1,1)],*[ball(.06,c=c,tint=q,pat=FABRIC,rough=.95).t(x,.17,z) for x,z,c,q in((-.06,.03,W,1),(.065,.04,'#fff0d8',0),(0,-.06,W,1))])
@item
def surfboard():
    L=1.25
    def f(s): 
        def g(u,v):
            w=.17*np.sin(pi*np.clip(v,.004,.996))**.55*(1-.25*(v-.35)**2); x=(u*2-1); return x*w,v*L,s*.028*np.sqrt(np.clip(1-x**4,0,1))*np.sin(pi*np.clip(v,.004,.996))**.3
        return g
    a=surf(f(1),23,40,c=W,tint=1,rough=.1);b=surf(f(-1),17,30,flip=True,c=W,tint=1,rough=.1)
    x=a.P[:,0];y=a.P[:,1]
    for lo,hi,c in((.3,.36,'#fffaf0'),(.38,.46,'#ffd45e'),(.48,.54,'#fffaf0')): a.T[(y>lo)&(y<hi)]=0; a.C[(y>lo)&(y<hi)]=hexc(c)
    m=np.abs(x)<.006; a.T[m]=0;a.C[m]=hexc('#fffaf0')
    return join(a,b,extrude(star(.06),.012,.004,c='#fffaf0').t(0,.86,.03)).r('x',-6).t(0,0,.06)
@item
def sunhat():   # hangs
    m=lathe([(0,.12),(.05,.118),(.09,.09),(.1,.03),(.11,.02),(.2,0),(.215,-.004),(.21,-.012),(.1,.008),(0,.01)][::-1],40,c='#f5d795',pat=STRIPE,rough=.85)
    b=lathe([(.103,.022),(.108,.03),(.104,.062),(.098,.062)],40,c=W,tint=1,rough=.6)
    return join(m,b,ball(.03,.022,.014,c=W,tint=1).t(.03,.045,.104),ball(.03,.022,.014,c=W,tint=1).t(-.03,.045,.104)).r('x',78).t(0,-.2,.01)
@item
def bag_tote(): # hangs
    return join(tube([[-.08,-.2,0],[-.07,-.08,0],[0,-.0,0],[.07,-.08,0],[.08,-.2,0]],.011,c='#fff3df',rough=.8),
      surf(lambda u,v:((.15+.015*np.cos(v*pi))*np.sin(2*pi*u),-.46+.27*v,(.045+.025*np.sin(pi*v))*np.cos(2*pi*u)),33,10,c=W,tint=1,pat=FABRIC,rough=.95),ball(.15,.03,.06,c=W,tint=1,pat=FABRIC).t(0,-.455),extrude(heart(.06),.012,.004,c='#fff3df').t(0,-.33,.07))
# ---------- food
@item
def bottle():
    return join(lathe([(0,0),(.055,0),(.066,.012),(.066,.2),(.055,.245),(.028,.29),(.026,.34),(0,.34)],28,c=W,tint=1,rough=.08),cyl(.032,.045,.008,20,c='#fffaf0',rough=.35).t(0,.335),
      lathe([(.0675,.07),(.0685,.075),(.0685,.17),(.0675,.175)],28,c='#fffaf0',rough=.5),extrude(heart(.03),.006,.002,c=W,tint=1).t(0,.125,.07))
@item
def milk():
    o=[rbox(.17,.27,.15,.015,c='#fffdf6',rough=.35),rbox(.172,.1,.152,.015,c=W,tint=1,rough=.35).t(0,.03)]
    g=surf(lambda u,v:((u-.5)*.165,.262+.085*v,.072*(1-v)),4,4,c=W,tint=1,rough=.35);h=g.copy().r('y',180); o+=[g,h,rbox(.165,.035,.014,.005,c='#fffdf6').t(0,.342),cyl(.024,.022,.006,16,c=W,tint=1).r('x',50).t(0,.297,.036)]
    for s in(-1,1): o.append(surf(lambda u,v:(np.full_like(u,s*.08),.262+.085*v,(u*2-1)*.07*(1-v)),4,4,flip=s>0,c='#fffdf6'))
    return join(*o,*eye(-.03,.2,.076,.011),*eye(.03,.2,.076,.011),*cheeks(.052,.18,.074,.012))
@item
def can():
    return join(cyl(.062,.17,.012,28,c=W,tint=1,rough=.12),cyl(.052,.006,.002,24,c='#e9edf5',pat=METAL,rough=.2).t(0,.168),ball(.02,.003,.012,c='#c9d0dc',pat=METAL).t(0,.176,.01),lathe([(.0622,.05),(.0632,.055),(.0632,.09),(.0622,.095)],28,c='#fffaf0',rough=.2),*[ball(.007,n=6,m=5,c='#ffffff',rough=.1).t(sin(a)*.062,y,cos(a)*.062) for a,y in((-.4,.12),(.2,.135),(.5,.115))])
@item
def yogurt():
    return join(lathe([(0,0),(.05,0),(.054,.006),(.07,.115),(.074,.12),(.074,.128),(0,.13)],26,c='#fffdf6',rough=.3),lathe([(.0585,.035),(.0605,.036),(.068,.092),(.066,.094)],26,c=W,tint=1,rough=.4),cyl(.074,.008,.003,26,c=W,tint=1,rough=.2).t(0,.124))
@item
def cheese():
    p=np.array([[-.14,0],[.13,0],[.13,.13],[-.14,.045]]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],7)[:-1] for i in range(4)])
    return join(extrude(p,.15,.012,c='#ffd24d',rough=.4),*[ball(r,r,.006,n=14,m=8,c='#e9a92c',rough=.6).t(x,y,.075) for x,y,r in((.07,.07,.022),(-.02,.04,.016),(.03,.03,.01),(.1,.03,.012))])
@item
def eggs():
    o=[rbox(.34,.06,.17,.02,c=W,tint=1,rough=.95)]
    for i in range(4):
        for j in range(2):
            o+=[cyl(.036,.03,.01,14,c=W,tint=1,rough=.95).t(-.12+.08*i,.05,-.04+.08*j),ball(.031,.041,.031,n=14,m=10,c=['#fff6e6','#f6d3ae'][(i+j)%2],rough=.35).t(-.12+.08*i,.095,-.04+.08*j)]
    return join(*o)
def stem(y,h=.03,leaf=True): return [tube([[0,y-.01,0],[.004,y+h*.5,0],[.012,y+h,0]],.006,6,c='#7a5230')]+([ball(.03,.006,.014,n=10,m=6,c='#63bf5e').r('z',25).t(.035,y+h*.7)] if leaf else [])
@item
def apple():
    m=surf(lambda u,v:(.085*np.sin(2*pi*u)*(np.sin(pi*v)**.8)*(1+.12*np.cos(pi*v)*-1),.082-.082*np.cos(pi*v)*(1-.35*np.exp(-((v-1)/.12)**2)-.25*np.exp(-(v/.1)**2)),.085*np.cos(2*pi*u)*(np.sin(pi*v)**.8)*(1+.12*np.cos(pi*v)*-1)),25,17,c=W,tint=1,rough=.15); return join(m,*stem(.115,.05))
@item
def orange(): return join(ball(.082,.078,.082,n=24,m=16,c='#ff9d2e',rough=.4,pat=FABRIC).t(0,.078),ball(.012,.004,.012,n=8,m=6,c='#5f9e45').t(0,.156),ball(.03,.005,.014,n=10,m=6,c='#63bf5e').r('z',15).t(.03,.163))
@item
def lemon(): return ball(.1,.07,.07,n=22,m=16,c='#ffe04a',rough=.35).warp(lambda P:P*np.stack([1+.0*P[:,0],1-.0*P[:,0],1+0*P[:,0]],1)+np.stack([np.sign(P[:,0])*.03*(np.abs(P[:,0])/.1)**8,0*P[:,0],0*P[:,0]],1)).t(0,.07)
@item
def avocado():
    f=lambda k:(lambda P:P*np.stack([1-.35*np.clip(P[:,1]/.11,-.2,1),np.ones(len(P)),1-.35*np.clip(P[:,1]/.11,-.2,1)],1))
    return join(ball(.08,.11,.055,c='#3f7d3c',rough=.5).warp(f(1)),ball(.07,.1,.02,c='#e6ef9a',rough=.35).warp(f(1)).t(0,0,.043),ball(.035,.036,.03,c='#9a5b32',rough=.15).t(0,-.03,.055),*eye(-.022,-.02,.083,.007),*eye(.022,-.02,.083,.007)).t(0,.11).r('x',-6)
@item
def carrots():
    o=[]
    for i,x in enumerate((-.07,0,.07)): o+=[lathe([(0,0),(.006,.004),(.022,.07),(.034,.16),(.036,.19),(.02,.205),(0,.206)],14,c='#ff8b33',rough=.45).r('z',-x*120).t(x*.6,0,.02*(i%2)),*[tube([[x*1.5,.2,0],[x*1.7+dx*.4,.27,0],[x*1.8+dx,.32,.02]],[.007,.009,.004],6,c='#55b85a') for dx in(-.035,0,.035)]]
    return join(*o,torus(.075,.009,20,6,c='#6aa7e8').s(1,.35,1).r('x',90).s(1,1,.6).t(0,.15,.012))
@item
def broccoli():
    rng=np.random.RandomState(1);o=[tube([[0,0,0],[0,.08,0],[0,.13,0]],[.03,.03,.045],12,c='#b5dd8a',rough=.6)]
    for i in range(26):
        a=i*2.4;y=i/25;r=.085*np.sqrt(1-y*y*.9);o.append(ball(.036+.01*rng.rand(),n=9,m=7,c=['#3f9e4d','#4db35a','#5cc268'][i%3],rough=.9).t(r*cos(a),.15+.075*y,r*sin(a)))
    return join(*o)
@item
def pepper():
    m=surf(lambda u,v:(.082*np.sin(2*pi*u)*np.sin(pi*v)**.55*(1+.09*np.cos(8*pi*u)),.18*v-.025*np.exp(-((v-1)/.12)**2),.082*np.cos(2*pi*u)*np.sin(pi*v)**.55*(1+.09*np.cos(8*pi*u))),41,16,c=W,tint=1,rough=.1)
    return join(m if m.N[len(m.N)//2]@m.P[len(m.P)//2]>0 else m,tube([[0,.15,0],[0,.19,0],[.012,.215,0]],[.016,.012,.013],8,c='#4f9e45'),ball(.032,.01,.032,n=10,m=6,c='#4f9e45').t(0,.157))
@item
def berries():
    rng=np.random.RandomState(5);o=[rbox(.2,.075,.15,.018,c=W,tint=1,rough=.3)]
    for i in range(12):
        x,z=(i%4-1.5)*.044,(i//4-1)*.042; o+=[lathe([(0,0),(.012,.006),(.027,.035),(.024,.048),(0,.05)],10,c='#ff3f5c',rough=.25).r('x',rng.randint(-35,35)).t(x,.068,z),ball(.014,.004,.014,n=8,m=5,c='#5cbf57').t(x,.118,z)]
    return join(*o)
@item
def cereal():
    return join(rbox(.2,.34,.095,.012,c=W,tint=1,rough=.45),rbox(.17,.09,.004,.002,c='#fffaf0').t(0,.225,.047),*[torus(.02,.008,12,6,c=c,rough=.6).t(x,.27,.05) for x,c in((-.05,'#ff8f6b'),(0,'#ffd24d'),(.05,'#7fd0a0'))],
      lathe([(0,0),(.03,0),(.07,.05),(.072,.055),(0,.05)],20,c='#fffaf0',rough=.3).s(1,1,.35).t(0,.07,.045),*[torus(.015,.0065,10,6,c=c,rough=.6).r('x',60).t(x,.128,.052) for x,c in((-.04,'#ffd24d'),(-.01,'#ff8f6b'),(.02,'#7fd0a0'),(.045,'#ffd24d'))])
@item
def tin():
    o=[cyl(.075,.19,.008,28,c='#dfe5ee',pat=METAL,rough=.25),lathe([(.0755,.025),(.077,.027),(.077,.163),(.0755,.165)],28,c=W,tint=1,rough=.45)]
    o+=[torus(.075,.0035,28,6,c='#cfd6e2',pat=METAL,rough=.25).r('x',90).t(0,y) for y in(.012,.178)]
    return join(*o,ball(.045,.045,.004,c='#fffaf0',rough=.5).t(0,.1,.076),extrude(star(.026),.006,.002,c=W,tint=1).t(0,.1,.083))
@item
def spice():
    return join(lathe([(0,0),(.042,0),(.048,.006),(.048,.1),(.04,.115),(0,.115)],22,c=W,tint=1,rough=.1),cyl(.046,.045,.008,22,c='#fffaf0',rough=.4).t(0,.112),lathe([(.0485,.03),(.0495,.031),(.0495,.075),(.0485,.076)],22,c='#fffaf0',rough=.6))
@item
def jam():
    c=surf(lambda u,v:((.062+.022*v+.006*v*np.cos(24*pi*u))*np.sin(2*pi*u),.168-.035*v**1.6,(.062+.022*v+.006*v*np.cos(24*pi*u))*np.cos(2*pi*u)),61,6,c=W,tint=1,pat=TILE,rough=.9); c=c if c.N[:,1].mean()>0 else (setattr(c,'F',c.F[:,::-1]),setattr(c,'N',-c.N),c)[2]
    return join(lathe([(0,0),(.066,0),(.076,.012),(.078,.1),(.062,.135),(.062,.165),(0,.168)],28,c=W,tint=1,rough=.05),c,cyl(.062,.004,.001,24,c=W,tint=1,pat=TILE).t(0,.166),torus(.066,.005,24,6,c='#fffaf0').r('x',90).t(0,.152),ball(.036,.032,.005,c='#fffaf0',rough=.6).t(0,.065,.077))
@item
def snack():
    def f(s): return lambda u,v:((u*2-1)*.115*(1-.06*np.sin(pi*v)),v*.32,s*.055*np.sin(pi*np.clip((v-.06)/.88,0,1))**.6*np.sqrt(np.clip(1-(u*2-1)**2,0,1)))
    a=surf(f(1),18,22,c=W,tint=1,rough=.15);b=surf(f(-1),18,22,flip=True,c=W,tint=1,rough=.15)
    return join(a,b,rbox(.23,.022,.008,.003,c='#fffaf0').t(0,.3),rbox(.23,.022,.008,.003,c='#fffaf0'),ball(.06,.05,.012,c='#fffaf0').t(0,.17,.05),*eye(-.02,.18,.064,.009),*eye(.02,.18,.064,.009),tube([[-.015,.158,.063],[0,.15,.064],[.015,.158,.063]],.003,6,c=K))
# ---------- toys / cottage
@item
def block():
    b=.17; o=[rbox(b,b,b,.022,c=W,tint=1,rough=.5)]
    for ry in(0,90,-90): o.append(join(rbox(.12,.12,.006,.003,c='#fff6e2').t(0,.025,b/2),extrude(star(.045),.012,.004,c=W,tint=1).t(0,.085,b/2+.005)).r('y',ry))
    return join(*o)
@item
def ball_toy():
    m=ball(.115,n=48,m=20,c=W,rough=.2); a=np.arctan2(m.P[:,0],m.P[:,2]); k=np.floor((a+pi)/(pi/3)).astype(int)%2==0; m.T[k]=1; m.C[~k]=hexc('#fff6e2'); m.C[np.abs(m.P[:,1])>.106]=hexc('#ffd24d'); m.T[np.abs(m.P[:,1])>.106]=0
    return m.r('z',22).r('x',18).t(0,.115)
@item
def train():
    o=[rbox(.32,.045,.14,.015,c='#c98f4f',pat=WOOD).t(0,.04),rbox(.12,.15,.13,.02,c=W,tint=1,rough=.4).t(.09,.08),rbox(.15,.025,.16,.01,c='#ffd24d').t(.09,.225),cyl(.055,.18,.015,c=W,tint=1,rough=.35).r('z',90).t(.05,.14),cyl(.022,.075,.006,16,r2=.03,c='#ffd24d').t(-.08,.185),ball(.02,c='#ffd24d').t(-.135,.14)]
    o+=[rbox(.06,.06,.004,.002,c='#bfe8ff').t(.09,.14,.065)]+[cyl(.042,.022,.006,18,c='#ff8f6b').r('x',90).t(x,.042,z-.01) for x in(-.1,0,.1) for z in(-.075,.08)]+[ball(.01,c='#fff6e2').t(x,.042,.096) for x in(-.1,0,.1)]
    return join(*o)
@item
def duck():
    return join(ball(.11,.08,.09,c=W,tint=1,rough=.2).t(0,.078),ball(.04,.03,.05,c=W,tint=1,rough=.2).t(-.1,.115),ball(.068,c=W,tint=1,rough=.2).t(.06,.185),ball(.035,.013,.035,c='#ff8b33',rough=.25).t(.125,.175),*eye(.085,.205,.055,.011),ball(.05,.03,.02,c=W,tint=1,rough=.2).t(-.02,.09,.085)).r('y',-30)
@item
def paint():
    return join(cyl(.07,.13,.01,c='#fff6e2',rough=.5),lathe([(.071,.03),(.0725,.031),(.0725,.09),(.071,.091)],24,c=W,tint=1,rough=.5),ball(.066,.025,.066,c=W,tint=1,rough=.08).t(0,.13),tube([[.02,.1,0],[.05,.24,0],[.06,.29,0]],.008,8,c='#c98f4f'),ball(.013,.03,.013,c=W,tint=1,rough=.2).r('z',-10).t(.064,.31))
@item
def boots():
    o=[]
    for s in(-1,1): o.append(join(ball(.052,.045,.095,c=W,tint=1,rough=.15).t(0,.045,.04),lathe([(0,.03),(.05,.03),(.047,.12),(.056,.23),(.06,.235),(.056,.24),(.046,.23),(.04,.13),(0,.12)],22,c=W,tint=1,rough=.15),rbox(.105,.02,.2,.01,c='#fff6e2').t(0,0,.03),lathe([(.0575,.2),(.0605,.202),(.0615,.222),(.0585,.224)],22,c='#fff6e2')).t(s*.07))
    return join(*o)
def shirt_mesh():
    return None
@item
def crumple():  # a scrunched garment
    m=ball(.15,.09,.13,n=48,m=26,c=W,tint=1,pat=FABRIC,rough=.95)
    def f(P):
        d=P/np.linalg.norm(P,axis=1,keepdims=True); n=sum(np.sin(d@np.random.RandomState(i).randn(3)*(3+i*1.1)+i*2)/(1+.35*i) for i in range(7)); q=np.abs(n)
        P=P*(1+.17*q-.12)[:,None]; P[:,1]=np.maximum(P[:,1],-.065); return P
    return m.warp(f).t(0,.065)
@item
def folded():
    return join(*[rbox(.27-.008*i,.042,.23-.006*i,.02,k=3,c=W,tint=1,pat=FABRIC,rough=.95).t(0,i*.038) for i in range(2)],rbox(.10,.012,.09,.006,c=W,tint=1,pat=FABRIC,rough=.95).t(0,.076,.06),torus(.045,.011,20,8,c='#fff6ea',pat=FABRIC).s(1,.6,1).r('x',90).t(0,.082,-.04))
def hanger(): return [torus(.022,.0055,16,6,ang=230,c=GOLD,pat=METAL,rough=.2).r('z',-60).t(0,-.022),tube([[0,-.04,0],[0,-.06,0]],.0055,6,c=GOLD,pat=METAL),tube([[-.115,-.105,0],[-.06,-.075,0],[0,-.058,0],[.06,-.075,0],[.115,-.105,0]],.009,8,c=GOLD,pat=METAL,rough=.2)]
@item
def coat():
    b=surf(lambda u,v:((.13+.05*v)*np.sign(np.sin(2*pi*u))*np.abs(np.sin(2*pi*u))**.7*(.55+.45*np.minimum(1,v*5)),-.09-.44*v,(.055+.03*v)*np.cos(2*pi*u)*(.4+.6*np.minimum(1,v*5))),41,18,c=W,tint=1,pat=FABRIC,rough=.9)
    b=b if np.mean(np.sum(b.N*(b.P*[1,0,1]),1))>0 else (setattr(b,'F',b.F[:,::-1]),setattr(b,'N',-b.N),b)[2]
    sl=[tube([[s*.115,-.13,0],[s*.175,-.25,.01],[s*.18,-.4,.02]],[.04,.042,.046],12,c=W,tint=1,pat=FABRIC,rough=.9) for s in(-1,1)]
    cu=[tube([[s*.18,-.39,.02],[s*.181,-.42,.021]],.049,12,c='#fff6e2',pat=FABRIC,rough=1) for s in(-1,1)]
    return join(*hanger(),b,*sl,*cu,ball(.18,.012,.085,c='#fff6e2',rough=1).t(0,-.53),torus(.065,.026,18,8,c='#fff6e2',pat=FABRIC,rough=1).s(1,.6,1).r('x',75).t(0,-.09,.01),*[ball(.013,.013,.007,c='#fff6e2',rough=.3).t(0,y,.075) for y in(-.2,-.29,-.38)],*[rbox(.07,.06,.012,.006,c=W,tint=1).t(s*.09,-.43,.078) for s in(-1,1)])
# ---------- castle
def gown(k):
    n=14 if k!=1 else 20; L=.86
    def f(u,v):
        w=np.clip((v-.3)/.7,0,1); r=np.where(v<.3,.082-.022*np.sin(pi*v/.6),.06+(.15+.03*(k==2))*w**(.75 if k!=2 else 1.5)); fold=1+(.02+.10*w)*np.cos(n*2*pi*u); y=-.12-L*v+.012*w*np.cos(n*2*pi*u)
        return r*fold*np.sin(2*pi*u),y,.72*r*fold*np.cos(2*pi*u)
    b=surf(f,n*8+1,26,flip=True,c=W,tint=1,pat=GLITTER if k!=1 else FABRIC,rough=.35)
    if np.mean(np.sum(b.N*(b.P*[1,0,1]),1))<0: b.F=b.F[:,::-1];b.N=-b.N
    o=[*hanger(),b,tube([[.064*sin(a),-.383,.05*cos(a)] for a in np.linspace(0,2*pi,30)],.011,6,caps=False,c='#ffe9a8',pat=METAL,rough=.25),extrude(heart(.03),.02,.008,c='#ffe9a8',pat=METAL,rough=.2).t(0,-.385,.062)]
    if k==0: o+=[ball(.042,.036,.04,c=W,tint=1,pat=GLITTER,rough=.4).t(s*.1,-.135) for s in(-1,1)]
    if k==1:
        for q,yy in((.55,1),(.8,1)):
            a=np.linspace(0,2*pi,61);w=(q-.3)/.7;r=.06+.15*w**.75; o.append(tube(np.stack([(r+.012)*np.sin(a),-.12-L*q+.014*np.cos(12*a),.74*(r+.012)*np.cos(a)],1),.014,6,caps=False,c='#fff6ea',rough=.8))
        o+=[tube([[s*.05,-.14,.03],[s*.07,-.08,0]],.007,6,c=W,tint=1) for s in(-1,1)]
    if k==2: o+=[tube([[s*.075,-.14,0],[s*.125,-.25,.01],[s*.13,-.36,.03]],[.026,.021,.024],10,c=W,tint=1,pat=GLITTER,rough=.35) for s in(-1,1)]
    return join(*o)
for i in range(3): I[f'gown{i}']=(lambda i=i:gown(i))
@item
def heels():
    o=[]
    for s in(-1,1):
        sole=lambda u,v:((u*2-1)*(.026+.02*np.sin(pi*np.clip(v,0,1))**.8),.012+.085*(1-v)**2.0,-.09+.21*v)
        a=surf(sole,9,16,c=W,tint=1,rough=.15);b=a.copy();b.F=b.F[:,::-1];b.N=-b.N;b.t(0,-.012)
        o.append(join(a,b,ball(.044,.034,.055,c=W,tint=1,pat=GLITTER,rough=.15).t(0,.028,.075),lathe([(0,0),(.009,0),(.008,.03),(.022,.09),(0,.095)],12,c=GOLD,pat=METAL,rough=.2).t(0,0,-.072),ball(.034,.036,.028,c=W,tint=1,rough=.15).t(0,.115,-.085),torus(.034,.005,18,6,c=W,tint=1).r('x',80).t(0,.15,-.07),extrude(heart(.017),.012,.005,c='#ffe9a8',pat=METAL).r('x',-40).t(0,.063,.085)).t(s*.056))
    return join(*o).r('y',-22).s(1.25)
@item
def handbag():
    b=surf(lambda u,v:((.135-.03*v)*np.sign(np.sin(2*pi*u))*np.abs(np.sin(2*pi*u))**.6,.2*v,(.06-.022*v)*np.sign(np.cos(2*pi*u))*np.abs(np.cos(2*pi*u))**.6),41,12,c=W,tint=1,rough=.3)
    if np.mean(np.sum(b.N*(b.P*[1,0,1]),1))<0: b.F=b.F[:,::-1];b.N=-b.N
    return join(b,ball(.13,.022,.058,c=W,tint=1,rough=.3).t(0,.008),rbox(.215,.022,.085,.01,c=GOLD,pat=METAL,rough=.2).t(0,.192),torus(.075,.011,26,8,ang=180,c=W,tint=1,rough=.3).s(1,1.25,1).t(0,.205),rbox(.17,.1,.02,.01,c=W,tint=1,rough=.3).t(0,.1,.045),extrude(heart(.03),.02,.008,c=GOLD,pat=METAL,rough=.2).t(0,.11,.062))
@item
def perfume():
    return join(lathe([(0,0),(.05,0),(.075,.03),(.082,.07),(.065,.115),(.02,.135),(.02,.155),(0,.155)],8,c=W,tint=1,rough=.03),cyl(.022,.018,.004,16,c=GOLD,pat=METAL,rough=.2).t(0,.15),extrude(heart(.045),.04,.016,c=W,tint=1,rough=.05).t(0,.215),ball(.03,.035,.005,c='#ffe9a8',pat=METAL,rough=.25).t(0,.07,.077))
@item
def necklace():
    b=lathe([(0,0),(.085,0),(.09,.012),(.04,.03),(.035,.05),(.1,.12),(.105,.17),(.045,.225),(.04,.3),(0,.31)],28,c='#fff1e6',pat=FABRIC,rough=.9).s(1,1,.75)
    a=np.linspace(-1.25,1.25,15); o=[b]
    for i,t in enumerate(a):
        q=1-abs(t)/1.25; o.append(ball(.0095+.006*q,n=10,m=8,c=W if i%2 else '#ffe9a8',tint=i%2,rough=.05,pat=PLAIN if i%2 else METAL).t(.075*sin(t)*1.05,.235-.085*q**.8,.03+.052*q**.55))
    return join(*o,extrude(heart(.026),.022,.009,c=W,tint=1,rough=.03).t(0,.118,.088))
@item
def tiara():
    a=np.linspace(0,2*pi,49); o=[lathe([(0,0),(.14,0),(.15,.02),(.13,.055),(0,.075)],30,c='#fff1e6',pat=FABRIC,rough=1),torus(.105,.011,40,8,c=GOLD,pat=METAL,rough=.15).r('x',90).t(0,.085)]
    for i in range(9):
        t=(i-4)*.33;h=.10-.012*abs(i-4); x,z=.105*sin(t),.105*cos(t); o+=[tube([[x*.98,.085,z*.98],[x*1.02,.085+h,z*1.02]],[.012,.004],8,c=GOLD,pat=METAL,rough=.15),ball(.015 if i%2==0 else .01,n=10,m=8,c=W,tint=1,rough=.02).t(x*1.02,.095+h,z*1.02),ball(.011,n=8,m=6,c=W,tint=1,rough=.02).t(x*1.1,.09,z*1.1)]
    return join(*o)
@item
def hatbox():
    return join(cyl(.15,.17,.01,32,c=W,tint=1,pat=STRIPE,rough=.5),cyl(.158,.05,.012,32,c='#fff6ea',rough=.5).t(0,.155),*[ball(.05,.026,.022,c=W,tint=1,rough=.4).r('z',s*20).t(s*.045,.225) for s in(-1,1)],ball(.018,c=W,tint=1).t(0,.222))
# ---------- unpacking props
@item
def _box():
    w,h,d,t=.62,.44,.5,.02;c=dict(c='#d9a066',rough=.9,pat=STRIPE);o=[rbox(w,t,d,.008,**c),rbox(w,h,t,.008,**c).t(0,0,d/2-t/2),rbox(w,h,t,.008,**c).t(0,0,-d/2+t/2),rbox(t,h,d,.008,**c).t(w/2-t/2),rbox(t,h,d,.008,**c).t(-w/2+t/2)]
    return join(*o,extrude(heart(.07),.008,.003,c='#ff7f7f').t(-.16,.2,d/2),rbox(.2,.02,.006,.002,c='#8a5a30').t(.12,.2,d/2),rbox(.14,.02,.006,.002,c='#8a5a30').t(.12,.25,d/2))
@item
def _flap(): return rbox(.6,.016,.245,.007,c='#e5b27a',rough=.9,pat=STRIPE).t(0,-.008,.1225)
@item
def _tape(): return rbox(.64,.006,.09,.003,c='#fff0c0',rough=.1)
@item
def _bag():
    m=surf(lambda u,v:((.2+.02*v)*np.sign(np.sin(2*pi*u))*np.abs(np.sin(2*pi*u))**.35*(1+.02*np.sin(9*v+8*pi*u)),.5*v,(.14+.015*v)*np.sign(np.cos(2*pi*u))*np.abs(np.cos(2*pi*u))**.35*(1+.02*np.sin(7*v+6*pi*u))),65,18,c='#e6bd85',rough=.95)
    if np.mean(np.sum(m.N*(m.P*[1,0,1]),1))<0: m.F=m.F[:,::-1];m.N=-m.N
    b=m.copy();b.F=b.F[:,::-1];b.N=-b.N;b.C*=.75
    return join(m,b,extrude(heart(.07),.008,.003,c='#ff6f91').t(0,.25,.158),*[ball(.05,.12,.03,c=c).t(x,.52,z) for x,z,c in((-.1,0,'#5cc268'),(.08,.04,'#7ed37a'))])
@item
def _trunk():
    return join(rbox(.8,.4,.5,.04,c='#a9487a',rough=.5),*[rbox(.06,.41,.52,.02,c=GOLD,pat=METAL,rough=.25).t(x,-.003) for x in(-.3,.3)],rbox(.82,.04,.52,.015,c=GOLD,pat=METAL,rough=.25).t(0,.37),extrude(heart(.07),.03,.012,c=GOLD,pat=METAL,rough=.2).t(0,.3,.26))
@item
def _trunklid():
    return join(surf(lambda u,v:((v-.5)*.8,.16*np.sin(pi*u),-.25+.25*np.cos(pi*u)),16,3,c='#c05a8e',rough=.5),surf(lambda u,v:((v-.5)*.8,.16*np.sin(pi*u),-.25+.25*np.cos(pi*u)),16,3,flip=True,c='#c05a8e',rough=.5),*[tube([[x,.165*sin(a),-.25+.255*cos(a)] for a in np.linspace(0,pi,14)],.022,8,c=GOLD,pat=METAL,rough=.25) for x in(-.39,-.3,.3,.39)])
@item
def _smudge():
    rng=np.random.RandomState(4);o=[]
    for i in range(9):
        a=rng.rand()*6.3;r=.1*rng.rand()**.5;o.append(ball(.05+.04*rng.rand(),.05+.03*rng.rand(),.006,n=12,m=6,c='#8d7a68',rough=1).t(r*cos(a),r*sin(a)))
    return join(*o)
@item
def _leaves():
    rng=np.random.RandomState(8);o=[]
    for i in range(12):
        a=rng.rand()*6.3;r=.15*rng.rand()**.5; m=ball(.055,.005,.026,n=10,m=6,c=['#e9963a','#d9632f','#f0b944'][i%3],rough=.7).r('x',rng.randint(-20,20)).r('y',rng.randint(0,360)).t(r*cos(a),.01+.018*rng.rand(),r*sin(a));o.append(m)
    return join(*o)
@item
def _jarglass(): return lathe([(.088,.0),(.1,.015),(.1,.25),(.09,.275),(.09,.29)],28,c=W,pat=GLASS,rough=.03)
@item
def _jarlid(): return join(cyl(.097,.04,.012,28,c='#e2b375',pat=WOOD,rough=.6),ball(.025,c='#e2b375',rough=.6).t(0,.055))
@item
def _jarfill():
    rng=np.random.RandomState(2);o=[cyl(.084,.98,.01,20,c=W,tint=1,rough=.6)]
    for i in range(70): a=rng.rand()*6.3;o.append(ball(.018,.07,.018,n=7,m=5,c=W if i%4 else '#fff6e2',tint=1 if i%4 else 0,rough=.4).t(.08*cos(a),.05+.9*rng.rand(),.08*sin(a)))
    return join(*o)
@item
def _bead(): return ball(.02,n=8,m=6,c=W,tint=1,rough=.4)
@item
def _picture():
    return join(rbox(.62,.48,.04,.018,c=W,tint=1,rough=.35),rbox(.54,.40,.02,.004,c='#fff8ea').t(0,.04,.014),rbox(.46,.32,.01,.003,.03).grad('#8fd8a8','#a5dcff').t(0,.08,.024),ball(.13,.08,.006,c='#5cb874').t(-.1,.14,.028),ball(.12,.06,.006,c='#7ed08c').t(.1,.13,.031),ball(.035,.035,.006,c='#fff0a0').t(.12,.32,.03)).t(0,-.24)
@item
def _ring(): return torus(.5,.035,40,6,c=W,pat=UNLIT)
