"""Four big houses. Each room returns (opaque mesh, glass mesh, surfaces, light settings)."""
from items import *
RM=10.8; HT=5.2; FZ=3.6
A,B=-1.7,1.7
class Room:
    def __init__(s): s.m=[];s.g=[];s.S=[]
    def add(s,*a):
        for x in a: s.m+=x if isinstance(x,(list,tuple)) else [x]
    def surf(s,id,area,x,y,z,w,d,h,cols,acc,label,rows=1,kind='stand'): s.S.append(dict(id=id,area=area,x=x,y=y,z=z,w=w,d=d,h=h,cols=cols,rows=rows,accept=acc.split(),label=label,kind=kind))
def B_(x,y,z,w,h,d,rad=.02,seg=.14,**k): return rbox(w,h,d,rad,seg,**k).t(x,y,z)
def wall(c,holes=(),pat=WALL,h=HT,seg=.13,rough=.85,tint=1,**k):
    xs=sorted({-RM/2,RM/2,*[a for q in holes for a in(q[0],q[2])]}); ys=sorted({0,h,*[a for q in holes for a in(q[1],q[3])]}); o=[]
    for x0,x1 in zip(xs,xs[1:]):
        for y0,y1 in zip(ys,ys[1:]):
            if any(q[0]<=x0 and x1<=q[2] and q[1]<=y0 and y1<=q[3] for q in holes): continue
            p=panel(x1-x0,y1-y0,seg,c=c,pat=pat,rough=rough,tint=tint,**k).t((x0+x1)/2,y0,0); p.U=p.P[:,:2].copy(); o.append(p)
    return o
def floor(c,pat=WOOD,rough=.3,seg=.13):
    p=panel(RM,FZ,seg,c=c,pat=pat,rough=rough).r('x',-90).t(0,0,FZ); q=panel(RM+4,22,.6,c=c,pat=pat,rough=rough).r('x',-90).t(0,0,FZ+22); o=join(p,q); o.U=np.stack([o.P[:,0],o.P[:,2]],1); return o
def sides(c,**k):
    o=[]
    for s in(-1,1):
        p=panel(FZ,HT,.16,c=c,pat=WALL,rough=.85,tint=1).r('y',-90*s).t(s*RM/2,0,FZ/2); p.U=np.stack([p.P[:,2],p.P[:,1]],1); o.append(p)
    return o
def window(x0,y0,x1,y1,c='#fffdf6',nx=2,ny=2,t=.09,sill=True,arch=False,dep=.16):
    w,h=x1-x0,y1-y0; cx=(x0+x1)/2; o=[B_(x0,y0-t/2,0,t,h+t,dep,c=c,rough=.35),B_(x1,y0-t/2,0,t,h+t,dep,c=c,rough=.35),B_(cx,y1-t/2,0,w+t,t,dep,c=c,rough=.35),B_(cx,y0-t/2,0,w+t,t,dep,c=c,rough=.35)]
    o+=[B_(x0+w*i/nx,y0,-.01,.045,h,.07,.015,c=c,rough=.35) for i in range(1,nx)]+[B_(cx,y0+h*i/ny-.02,-.01,w,.045,.07,.015,c=c,rough=.35) for i in range(1,ny)]
    if sill: o.append(B_(cx,y0-.1,.06,w+.3,.06,.24,c=c,rough=.35))
    if arch:
        R=w/2-t/2+.02
        for s in(-1,1):   # corner infill turns the opening into a true arch
            def f(u,v,s=s):
                a=u*pi/2; ex,ey=np.cos(a)*R,np.sin(a)*R; k=np.maximum(np.cos(a),np.sin(a)); X,Y=np.cos(a)/k*R,np.sin(a)/k*R; return cx+s*(ex+(X-ex)*v),y1-w/2+ey+(Y-ey)*v,0*u+.03
            o.append(surf(f,25,3,flip=s>0,c=arch,rough=.8)); 
            if o[-1].N[:,2].mean()<0: o[-1].F=o[-1].F[:,::-1];o[-1].N=-o[-1].N
        o.append(torus(R,.055,40,10,ang=180,c=c,rough=.35).t(cx,y1-w/2,.05))
    return o
def sky(a,b,z=-6,w=34,h=17,y=-5):
    p=panel(w,h,.6,pat=UNLIT); return p.grad(a,b).t(0,y,z)
def cloud(x,y,z,s=1,c='#ffffff'): return [ball(.5*s*q,.32*s*q,.12*s,n=30,m=14,c=c,pat=CLOUD).t(x+dx*s,y+dy*s,z) for dx,dy,q in((-.55,0,.8),(0,.16,1.15),(.55,.02,.85),(1,-.06,.55),(-1,-.07,.5))]
def beam(x0,y0,z0,x1,y1,z1,t,c,**k):
    a,b=np.array([x0,y0,z0],float),np.array([x1,y1,z1],float); return tube([a+(b-a)*i/8 for i in range(9)],t,10,c=c,**k)
def rug(x,z,w,d,c,c2):
    o=[]; 
    for k,(q,col) in enumerate(((1,c),(.86,c2),(.76,c))): o.append(lathe([(0,.0),(1,.0),(1.01,.4),(1,.8),(.97,1),(.5,1),(0,1)],48,c=col,pat=FABRIC,rough=1).s(w/2*q,.022+.004*k,d/2*q).t(x,.001,z))
    return o
def pendant(x,y,z,c,r=.24,glow='#ffe2a0'): return [tube([[x,HT,z],[x,y+.3,z]],.012,6,c=K),lathe([(0,.0),(r*.98,0),(r,.02),(r*.85,.12),(r*.45,.24),(.04,.3),(0,.31)],30,c=c,rough=.3).t(x,y,z),ball(r*.42,c=glow,pat=UNLIT).t(x,y,z)]
def bigplant(x,z,s=1,pot='#ff9a7a'):
    o=[lathe([(0,0),(.17,0),(.2,.03),(.25,.4),(.27,.42),(.27,.47),(.23,.47),(.22,.42),(0,.42)],30,c=pot,rough=.4)]; rng=np.random.RandomState(int(abs(x*10)))
    for i in range(16):
        a=i*2.4;L=(.8+.6*rng.rand());ln=.35+.6*rng.rand()
        def f(u,v,a=a,L=L,ln=ln):
            w=.17*np.sin(pi*np.clip(u*1.15-.15,0,1))**.7*(v*2-1)+.008*(v*2-1);r=ln*L*u**1.5;y=.4+L*1.25*u-.5*ln*u**3*L+.3*np.abs(w); return r*np.sin(a)+w*np.cos(a),y,r*np.cos(a)-w*np.sin(a)
        l=surf(f,14,7,pat=LEAF,rough=.35).grad('#2c8f55','#7edb78');b=l.copy();b.F=b.F[:,::-1];b.N=-b.N;o+=[l,b]
    return [join(*o).s(s).t(x,0,z)]
def bookcase(R,area,cx,w,ys,top,d,c,back,spec,wid='c'):
    """spec[level][col]=(id,cols,accept,label[,rows])"""
    t=.07; R.add(B_(cx-w/2+t/2,0,d/2,t,top,d,c=c,rough=.35),B_(cx+w/2-t/2,0,d/2,t,top,d,c=c,rough=.35),B_(cx,top-.02,d/2+.01,w+.12,t,d+.08,.025,c=c,rough=.35),B_(cx,0,d/2+.01,w+.06,ys[0]-.03,d+.04,c=c,rough=.35))
    p=panel(w-.1,top,.1,c=back,rough=.8).t(cx,0,.02);R.add(p)
    for i,y in enumerate(ys):
        R.add(B_(cx,y-.05,d/2,w-.08,.05,d-.02,.015,c=c,rough=.35)); row=spec[i]; n=len(row); cw=(w-t*(n+1))/n; nxt=(ys+[top])[i+1]
        for j,q in enumerate(row):
            x=cx-w/2+t+cw/2+j*(cw+t)
            if j: R.add(B_(x-cw/2-t/2,y,d/2,t*.7,nxt-y,d-.03,.012,c=c,rough=.35))
            if q: R.surf(q[0],area,x,y,d*.54,cw-.04,d-.12,nxt-y-.07,q[1],q[2],q[3],q[4] if len(q)>4 else 1)

def beach():
    R=Room(); c='#fffaf0'
    holes=[(.3,1.12,2.2,2.72),(-5.1,.0,-3.7,3.2),(3.95,.9,5.15,3.4),(-1.0,3.75,1.0,4.6),(-3.0,3.75,-1.4,4.6),(1.4,3.75,3.0,4.6)]
    R.add(wall('#c9efe6',holes),sides('#c9efe6'),floor('#eac793'),sky('#fff2c9','#4fb9f2'))
    for h in holes: R.add(window(*h,nx=2 if h[2]-h[0]<1.5 else 3,ny=1 if h[1]>3 else 2,sill=h[1]>.5 and h[1]<3))
    # sea, sand, sails and palms
    sea=panel(30,3.4,.5,pat=UNLIT).grad('#38c6cf','#1f8fd0').t(0,-2.0,-5.6); R.add(sea,B_(0,-3,-4.6,30,2.75,.2,c='#ffe3a3',pat=UNLIT),[ball(3,.12,.05,c='#ffffff',pat=UNLIT).t(x,-.22,-4.5) for x in(-7,0,6)])
    for x,s,q in((1.6,.8,'#ff7d6b'),(-5.6,.9,'#ffd24d'),(5.7,.7,'#ffffff')): R.add(extrude([[0,0],[.62*s,0],[.06*s,1.5*s]],.03,.01,c=q,pat=UNLIT).t(x,1.42,-5.3),extrude([[-.5*s,0],[-.06*s,0],[-.06*s,1.2*s]],.03,.01,c='#fff8ea',pat=UNLIT).t(x,1.42,-5.3),ball(.5*s,.1*s,.06,c='#a35d3a',pat=UNLIT).t(x+.03,1.36,-5.25))
    R.add(cloud(.2,4.1,-5.8,.9),cloud(3.6,5.6,-5.8,1.2),cloud(-3.2,5.4,-5.8,1.3),cloud(-6,3.4,-5.8,.9),cloud(6.2,3.6,-5.8,.8))
    R.add([B_(x,HT-.28,FZ/2,.2,.26,FZ,.03,c='#fffaf0',rough=.5) for x in(-4.4,-2.2,0,2.2,4.4)],B_(0,HT-.02,FZ/2,RM,.06,FZ,c='#eafaf5'),B_(0,3.42,.04,RM,.12,.1,c=c,rough=.4),B_(-1.85,0,.03,3.5,.2,.07,c=c,rough=.4),B_(3.1,0,.03,1.6,.2,.07,c=c,rough=.4))
    bookcase(R,0,A,3.0,[.14,.86,1.5,2.14],2.78,.46,c,'#ff9e8c',[
        [('baskets',3,'basket','Baskets'),('lights',4,'lantern candle','Lanterns and candles')],[('mugs',4,'mug','Mugs'),('shells',4,'shell_fan shell_spiral starfish','Shells')],
        [('plants',3,'plant cactus','Plants'),('frames',4,'frame','Photos')],[('books1',6,'book','Books'),('books2',6,'book','Books')]])
    R.surf('top',0,A,2.83,.25,2.7,.34,.6,4,'vase globe camera','Treasures')
    # window seat
    R.add(B_(1.25,.50,.36,2.2,.09,.72,.03,c=c,rough=.35),[B_(1.25+x,0,.34,.07,.5,.66,c=c,rough=.35) for x in(-1.06,-.36,.36,1.06)],B_(1.25,0,.34,2.1,.07,.62,c=c,rough=.35),rbox(2.1,.13,.66,.06,.12,c='#2fb5b0',pat=FABRIC,rough=1).t(1.25,.58,.37))
    for i in range(3): R.surf(f'towel{i}',1,1.25+(i-1)*.71,.07,.34,.6,.5,.42,1,'towels','Towels')
    R.surf('seat',1,1.25,.71,.34,1.95,.4,.5,4,'pillow','Pillows'); R.add(B_(1.25,2.92,.16,2.1,.06,.3,c=c,rough=.35),[beam(1.25+s*.85,2.92,.22,1.25+s*.85,2.76,.02,.018,'#f2b84b',pat=METAL,rough=.25) for s in(-1,1)])
    R.surf('friends',1,1.25,2.98,.17,1.95,.24,.6,4,'plush','Stuffed friends')
    R.add(B_(2.98,2.28,.04,1.35,.13,.06,.025,c=c,rough=.35),[ball(.03,.03,.04,c='#f2b84b',pat=METAL,rough=.2).t(2.98+(i-1)*.43,2.34,.1) for i in range(3)]); R.surf('hats',1,2.98,2.34,.13,1.29,.1,.6,3,'sunhat bag_tote','Hats and totes',kind='hang')
    R.add(B_(2.98,0,.26,1.3,.12,.42,.03,c='#e2b375',pat=WOOD,rough=.5),B_(2.98,.75,.05,1.3,.09,.08,.02,c='#e2b375',pat=WOOD,rough=.5)); R.surf('boards',1,2.98,.12,.22,1.17,.2,1.5,3,'surfboard','Surfboards')
    # wings of the house
    R.add(bigplant(-4.6,.9,1.35),bigplant(4.75,1.0,1.0,'#3fb8c9'),pendant(A,4.0,1.4,'#ff8b7a',.32),pendant(B,4.0,1.4,'#ffd24d',.32),rug(A,1.65,3.1,1.5,'#ffe9c6','#ff9e8c'),rug(B,1.65,3.1,1.5,'#ffe9c6','#49c5c0'))
    R.add([torus(.3,.06,30,10,c='#ff7d6b',rough=.4).t(3.55,1.9,.08)],[rbox(.11,.13,.13,.03,c='#fffaf0').t(0,.235,0).r('z',i*90).t(3.55,1.9,.08) for i in range(4)])
    return R,dict(name='beach',key=[-.5,.72,.62],keyc=[1.0,.86,.66],env=[.80,.86,.90],sky=1.25)

def pent():
    R=Room(); c='#fff4f7'
    holes=[(-5.3,.12,-3.35,4.7),(3.45,.12,5.3,4.7),(-.18,1.1,.2,4.6)]
    R.add(wall('#ffd3df',holes[:2]),sides('#ffd3df'),floor('#fff3f3',MARBLE,.08),sky('#ffe0b8','#a9b4ff'))
    for h in holes[:2]: R.add(window(*h,nx=2,ny=3,c='#fffdfb',sill=False))
    rng=np.random.RandomState(7)
    for z,cols,n in((-5.4,('#d9b8f0','#c9c2ff','#f6c0dc'),26),(-4.6,('#a79af0','#f19ac5','#8fc4f5'),18)):
        for i in range(n):
            x=-12+24*i/n+rng.rand()*.4;h=2.2+rng.rand()*2.6+(1.0 if z<-5 else 0);w=.45+rng.rand()*.4;q=cols[i%3]; R.add(B_(x,-3,z,w,3+h,.2,.03,0,c=q,pat=UNLIT))
            for r in range(6):
                for k in(-1,1): R.add(rbox(w*.22,.12,.02,.005,k=1,c='#fff6cf',pat=UNLIT).t(x+k*w*.22,h-.35-r*.32,z+.11))
            if i%5==0: R.add(tube([[x,h,z],[x,h+.8,z]],[.03,.008],6,c=q,pat=UNLIT))
    R.add(cloud(-6.5,5.2,-5.8,1.1,'#fff2f6'),cloud(6.6,5.4,-5.8,1.2,'#fff2f6'))
    R.add(B_(0,HT-.02,FZ/2,RM,.06,FZ,c='#fff2f5'),[B_(x,HT-.12,1.4,2.6,.1,1.6,.04,c='#fffafc',rough=.3) for x in(A,B)],[B_(x,HT-.13,1.4,2.3,.03,1.3,.01,c='#fff0c8',pat=UNLIT) for x in(A,B)])
    # fridge
    w=2.3;d=.72;f=dict(c='#8fe3d2',rough=.08);x0=A
    R.add(B_(x0-w/2,0,d/2,.13,3.2,d,.05,**f),B_(x0+w/2,0,d/2,.13,3.2,d,.05,**f),B_(x0,3.08,d/2,w+.13,.16,d,.05,**f),B_(x0,0,d/2,w,.4,d,.05,**f),B_(x0,.2,d+.02,1.2,.04,.05,.02,c='#ffe2a6',pat=METAL,rough=.2))
    R.add(panel(w-.1,2.7,.1,c='#f4fdff',rough=.25).t(x0,.4,.04),B_(x0,3.045,.3,1.9,.03,.35,.01,c='#ffffff',pat=UNLIT),[B_(x0+s*(w/2-.09),.42,.36,.05,2.66,.6,.02,c='#f4fdff',rough=.25) for s in(-1,1)])
    ys=[.44,.98,1.40,1.80,2.36]; iw=w-.24
    for y in ys: R.add(B_(x0,y-.035,.36,iw,.03,.56,.01,c='#d4f3fb',rough=.05),B_(x0,y-.04,.65,iw,.042,.02,.008,c='#ffffff',rough=.1))
    R.g+=[B_(x0+s*iw/4,.46,.645,iw/2-.05,.17,.015,.006,c='#e4fbff',pat=GLASS,rough=.03) for s in(-1,1)]
    h2=iw/2-.05
    R.surf('fruit',0,x0-iw/4,.44,.37,h2,.4,.44,4,'apple orange lemon','Fruit drawer');R.surf('veg',0,x0+iw/4,.44,.37,h2,.4,.44,4,'avocado carrots broccoli pepper','Veggie drawer')
    R.surf('yog',0,x0-iw/4,.98,.37,h2,.4,.36,5,'yogurt','Yogurts');R.surf('cheese',0,x0+iw/4,.98,.37,h2+.04,.4,.36,3,'cheese eggs','Cheese and eggs')
    R.surf('cans',0,x0,1.40,.37,iw-.06,.4,.34,10,'can','Soda rainbow');R.surf('bottles',0,x0-iw/4+.12,1.80,.37,h2+.2,.4,.5,6,'bottle','Juice');R.surf('milk',0,x0+iw/4+.12,1.80,.37,h2-.2,.4,.5,4,'milk','Milk');R.surf('berry',0,x0,2.36,.37,iw-.1,.4,.6,5,'berries','Berry boxes')
    for s in(-1,):  # open door with bins; only the window side, so nothing blocks the shelves
        D=[rbox(1.12,2.62,.12,.05,.2,**f).t(.56,.42,0),rbox(.95,2.4,.03,.02,.2,c='#f4fdff',rough=.2).t(.56,.52,-.07)]
        D+=[rbox(.9,.16,.16,.03,c='#e9fbff',rough=.08).t(.56,y,-.15) for y in(.62,1.3,1.98)]+[tube([[.98,1.2,.1],[.98,2.1,.1]],.022,8,c='#ffe2a6',pat=METAL,rough=.2)]
        D=join(*D).r('y',-100); D=D if s>0 else D.s(-1,1,1); R.add(D.t(x0+s*(w/2+.02),0,d+.02))
    # pantry wall
    R.add(B_(B,0,.32,3.0,.86,.62,.03,c='#c9b6ff',rough=.2),B_(B,.86,.34,3.08,.09,.7,.035,c='#fffafc',pat=MARBLE,rough=.06))
    for i in range(4): R.add(B_(B-1.125+i*.75,.1,.635,.68,.68,.03,.015,c='#d9caff',rough=.2),ball(.03,c='#ffe2a6',pat=METAL,rough=.2).t(B-1.125+i*.75,.66,.68))
    t=panel(3.0,2.5,.08,c='#fff0f5',pat=TILE,rough=.1).t(B,.95,.012);R.add(t)
    for i,y in enumerate((1.62,2.08,2.56)): R.add(B_(B,y-.055,.2,3.0,.055,.38,.02,c='#fffafc',rough=.2),B_(B,y-.075,.2,2.8,.02,.3,.006,c='#ffe7b0',pat=UNLIT))
    R.add([B_(B+s*1.5,1.0,.2,.06,2.2,.38,.02,c='#fffafc',rough=.2) for s in(-1,1)],B_(B,3.16,.2,3.08,.06,.42,.02,c='#fffafc',rough=.2))
    R.surf('spice',1,B,1.62,.2,2.85,.28,.38,11,'spice','Spices');R.surf('jam',1,B-.75,2.08,.2,1.36,.28,.4,6,'jam','Jams');R.surf('tins',1,B+.75,2.08,.2,1.36,.28,.4,6,'tin','Tins');R.surf('cereal',1,B-.65,2.56,.2,1.55,.28,.5,6,'cereal','Cereal');R.surf('snack',1,B+.8,2.56,.2,1.25,.28,.5,4,'snack','Snacks')
    R.surf('counter',1,B+.95,.95,.36,1.0,.4,.6,3,'','Counter')
    R.add(rug(A,1.75,2.4,1.3,'#ffffff','#ffc2d4'),rug(B,1.75,3.0,1.4,'#ffffff','#c9b6ff'),bigplant(-4.6,1.0,1.25,'#ffffff'),bigplant(4.8,1.0,1.1,'#8fe3d2'))
    R.add([tube([[4.1,HT,1.2],[4.1,4.0,1.2]],.01,6,c=GOLD),ball(.24,c='#fff6d8',pat=UNLIT).t(4.1,3.85,1.2),tube([[-4.0,HT,1.2],[-4.0,3.7,1.2]],.01,6,c=GOLD),ball(.24,c='#fff6d8',pat=UNLIT).t(-4.0,3.5,1.2)])
    for i,(x,c1,c2) in enumerate(((-2.45,'#ffc2d4','#ff7fa8'),(-1.7,'#cfe6ff','#5aa9f0'),(-.95,'#fff0b8','#ffb63d'))): R.add(rbox(.62,.62,.05,.02,.1,c='#fffdfb',rough=.3).t(x,3.72,.02),rbox(.5,.5,.02,.005,.02,c=c1).t(x,3.78,.065),[extrude(heart(.17),.03,.012,c=c2,rough=.2).t(x,4.03,.085),extrude(star(.19),.03,.012,c=c2,rough=.2).t(x,4.02,.085),ball(.15,.15,.02,c=c2,rough=.2).t(x,4.03,.08)][(i*2)%3])
    for x in(1.0,1.7,2.4): R.add(pendant(x,3.62,1.1,['#ffb0c8','#8fe3d2','#ffd98a'][int(round((x-1)/.7))],.2))
    return R,dict(name='pent',key=[.45,.75,.66],keyc=[.95,.84,.80],env=[.95,.90,.98],sky=1.1)

def tree():
    R=Room(); c='#b9743f'; L='#e0a261'
    holes=[(.55,2.05,2.05,3.75),(-5.3,.9,-4.1,3.7),(4.35,.9,5.35,3.7)]
    R.add(wall('#f7d38c',holes),sides('#f7d38c'),floor('#c98a52',WOOD,.55),sky('#e8ffb8','#7fd6f5'))
    for h in holes: R.add(window(*h,nx=2,ny=2,c=c,arch='#f7d38c'))
    rng=np.random.RandomState(3)
    for i in range(70): 
        z=-5.5+2.2*(i/70); R.add(ball(.7+.7*rng.rand(),.6+.5*rng.rand(),.15,n=36,m=16,c=['#8fd873','#6cc466','#b6e67a','#4fae5e'][i%4],pat=UNLIT).t(-9+18*rng.rand(),-1.5+5.2*rng.rand()**1.6,z))
    for x in(-4.9,.9,4.9): R.add(tube([[x,-2,-3.4],[x+.1,2,-3.4],[x-.1,6,-3.4]],[.26,.2,.16],10,c='#8c5a3a',pat=UNLIT))
    # trunk growing through the house, beams, loft
    for x,rr in((-3.66,.31),(4.0,.25)): R.add(surf(lambda u,v,x=x,rr=rr:(x+(rr*(1+.9*np.exp(-v*9)+.5*np.exp((v-1)*7))*(1+.08*np.cos(14*pi*u)))*np.sin(2*pi*u),v*HT,.25+(rr*(1+.9*np.exp(-v*9)+.5*np.exp((v-1)*7))*(1+.08*np.cos(14*pi*u)))*np.cos(2*pi*u)),43,34,flip=True,c='#a8693c',pat=WOOD,rough=.85))
    for m in R.m[-2:]:
        if np.mean(m.N[:,2]*np.sign(m.P[:,2]-.25))<0: m.F=m.F[:,::-1];m.N=-m.N
    R.add([beam(x,HT-.1,0,x,HT-.1,FZ,.13,c,pat=WOOD,rough=.7) for x in(-4.5,-1.6,1.6,4.5)],beam(-RM/2,4.3,.15,RM/2,4.3,.15,.12,c,pat=WOOD,rough=.7),B_(0,HT-.02,FZ/2,RM,.06,FZ,c='#d99a5b',pat=WOOD))
    for i in range(15):
        x=-4.9+i*.7;y=4.02-.16*abs(sin(i*1.3));R.add(ball(.045,.06,.045,c=['#ffd45e','#ff9e6b','#ffe9a0'][i%3],pat=UNLIT).t(x,y,.3))
    R.add(tube([[x,4.08-.16*abs(sin((x+4.9)/.7*1.3)),.3] for x in np.linspace(-4.95,4.95,120)],.008,5,c='#5c3b26'))
    # vines
    for i in range(46):
        x=-5.2+10.4*rng.rand();y=4.35-.55*rng.rand()**2*(1.6 if abs(x)>3 else .6);R.add(ball(.09,.012,.055,n=9,m=6,c=['#5cb85a','#83d06a'][i%2],rough=.7).r('x',60+30*rng.rand()).r('z',360*rng.rand()).t(x,y,.3+.06*rng.rand()))
    bookcase(R,0,A,2.95,[.14,.80,1.46],2.12,.46,L,'#4fa39a',[[('blocks',5,'block','Blocks'),('toys',5,'ball_toy duck train','Toys')],[('plush',4,'plush','Stuffed friends'),('paints',5,'paint','Paint pots')],[('books1',6,'book','Storybooks'),('plants',3,'plant cactus','Plants')]])
    R.surf('top',0,A,2.17,.25,2.7,.34,.6,5,'globe camera lantern','Treasures')
    # sofa
    q=dict(c='#ef6f5e',pat=FABRIC,rough=1); R.add(rbox(2.0,.30,.8,.1,.14,**q).t(1.3,.16,.46),rbox(1.98,.85,.26,.12,.14,**q).t(1.3,.32,.16),[rbox(.26,.62,.82,.12,.14,**q).t(1.3+s*1.02,.14,.46) for s in(-1,1)],[rbox(.86,.17,.62,.075,.14,c='#ff8a76',pat=FABRIC,rough=1).t(1.3+s*.44,.42,.56) for s in(-1,1)],[lathe([(0,0),(.03,0),(.05,.16),(0,.16)],12,c=c).t(1.3+a*.85,0,.46+b*.28) for a in(-1,1) for b in(-1,1)])
    R.surf('sofa',1,1.3,.585,.55,1.75,.3,.6,4,'pillow','Pillows')
    R.add(B_(1.3,1.60,.17,2.1,.07,.32,.025,c=L,pat=WOOD,rough=.6),[beam(1.3+s*.8,1.6,.26,1.3+s*.8,1.42,.03,.025,c) for s in(-1,1)]);R.surf('mantel',1,1.3,1.67,.18,1.95,.26,.6,8,'candle mug','Candles and mugs')
    R.add(B_(2.95,2.62,.05,1.05,.15,.08,.03,c=L,pat=WOOD,rough=.6),[tube([[2.95+(i-1)*.36,2.68,.07],[2.95+(i-1)*.36,2.66,.17],[2.95+(i-1)*.36,2.71,.19]],.018,8,c=GOLD,pat=METAL,rough=.3) for i in range(3)]);R.surf('hooks',1,2.95,2.69,.19,1.08,.1,.7,3,'coat','Coats',kind='hang')
    R.add(B_(2.98,.0,.3,1.0,.12,.44,.03,c=L,pat=WOOD,rough=.6),B_(2.98,.62,.27,1.0,.06,.4,.02,c=L,pat=WOOD,rough=.6),[B_(2.98+s*.47,.1,.27,.06,.55,.38,.02,c=L,pat=WOOD,rough=.6) for s in(-1,1)]);R.surf('boots',1,2.98,.12,.29,.86,.3,.45,3,'boots','Boots');R.surf('bench',1,2.98,.68,.27,.9,.3,1.2,3,'hatbox basket','Baskets')
    ham=lathe([(0,0),(.23,0),(.25,.02),(.30,.44),(.315,.455),(.30,.47),(.28,.45),(.24,.05),(0,.05)],40,c='#e8c084',pat=STRIPE,rough=.9).t(-.02,0,.62);R.add(ham);R.surf('hamper',1,-.02,.30,.62,.34,.2,.9,3,'crumple','Laundry basket',2)
    R.add(rug(A,1.75,3.0,1.6,'#fff0cf','#e98b5c'),rug(B,1.75,3.1,1.6,'#fff0cf','#5fb08c'),bigplant(-4.75,1.0,1.15,'#e98b5c'),bigplant(4.95,1.1,1.05,'#f2b84b'),pendant(-2.75,3.5,1.5,'#6fb78a',.3),pendant(B,3.95,1.6,'#ef6f5e',.3))
    return R,dict(name='tree',key=[-.55,.7,.6],keyc=[1.1,.88,.55],env=[.86,.80,.66],sky=1.15)

def castle():
    R=Room(); c='#fff0f6'; G=dict(c='#f5c35c',pat=METAL,rough=.2)
    holes=[(-4.95,.9,-3.45,4.3),(3.45,.9,4.95,4.3)]
    R.add(wall('#b99cf0',holes),sides('#b99cf0'),floor('#f3dcf5',MARBLE,.06),sky('#ffb3a8','#5a4fc4'))
    for h in holes: R.add(window(*h,nx=2,ny=3,c='#fff0f6',arch='#b99cf0'))
    rng=np.random.RandomState(9)
    for i in range(60): x=-9+18*rng.rand();R.add(ball(.02+.03*rng.rand(),n=8,m=5,c='#fff8d8',pat=UNLIT).t(x,2.3+5*rng.rand(),-5.7))
    R.add(ball(.62,.62,.05,c='#fff3c9',pat=UNLIT).t(5.6,4.6,-5.6),[cloud(x,y,-5.3,s,q) for x,y,s,q in((-6.4,2.2,1.5,'#ffc9d8'),(5.4,1.9,1.6,'#ffc9d8'),(-5,.7,1.8,'#ffe0dc'),(6.9,.6,1.7,'#ffe0dc'))])
    for x,h,s in((-6.3,3.6,.9),(-5.4,2.7,.7),(6.5,3.2,.9),(5.2,2.3,.6)): R.add(cyl(.32*s,6+h-1,.02,14,c='#8a78de',pat=UNLIT).t(x,-5,-4.7),lathe([(0,0),(.46*s,0),(0,1.1*s)],14,c='#ff8fb8',pat=UNLIT).t(x,h,-4.7),B_(x,h-.6,-4.35,.1,.26,.05,.02,0,c='#ffe9a0',pat=UNLIT))
    # columns, cornice, chandeliers, drapes
    for x in(-3.32,0,3.32): R.add(cyl(.17,.22,.03,24,c=c,rough=.3).t(x,0,.2),lathe([(.115,.2),(.125,.3),(.115,3.7),(.13,3.75)],28,c=c,rough=.25).t(x,0,.2),torus(.13,.03,24,8,**G).r('x',90).t(x,.24,.2),lathe([(.115,0),(.13,.05),(.2,.2),(.21,.25),(0,.25)],24,**G).t(x,3.7,.2))
    R.add(B_(0,3.95,.12,RM,.16,.3,.05,c=c,rough=.3),B_(0,4.11,.12,RM,.05,.34,.02,**G),B_(0,HT-.02,FZ/2,RM,.06,FZ,c='#cdb6f7'),B_(0,0,.03,RM,.2,.07,c=c,rough=.3))
    for x in(A,B):
        R.add(tube([[x,HT,1.5],[x,4.3,1.5]],.014,6,**G),torus(.42,.022,36,8,**G).r('x',90).t(x,4.2,1.5),ball(.08,**G).t(x,4.3,1.5),[tube([[x,4.32,1.5],[x+.42*cos(a),4.2,1.5+.42*sin(a)]],.012,6,**G) for a in np.linspace(0,2*pi,8,endpoint=False)],[ball(.04,.075,.04,c='#ffeeb0',pat=UNLIT).t(x+.42*cos(a),4.32,1.5+.42*sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],[ball(.025,.045,.025,c='#ffd9f0',rough=.02).t(x+.42*cos(a),4.12,1.5+.42*sin(a)) for a in np.linspace(.4,2*pi+.4,8,endpoint=False)])
    # wardrobe A
    w=3.0;x0=A
    R.add(panel(w,3.55,.1,c='#ff9cc2',pat=STRIPE,rough=.7).t(x0,.1,.02),[B_(x0+s*(w/2),0,.28,.09,3.62,.56,.03,c=c,rough=.25) for s in(-1,1)],B_(x0,3.56,.28,w+.2,.1,.62,.04,**G),B_(x0,3.0,.26,w-.05,.06,.5,.02,c=c,rough=.25),B_(x0,0,.28,w,.16,.56,.03,c=c,rough=.25),B_(x0,.66,.27,w-.05,.06,.5,.02,c=c,rough=.25),B_(x0,1.24,.27,w-.05,.06,.5,.02,c=c,rough=.25))
    R.add(beam(x0-w/2+.03,2.80,.27,x0+w/2-.03,2.80,.27,.02,'#f5c35c',pat=METAL,rough=.2))
    R.surf('gowns',0,x0,2.82,.27,w-.32,.2,1.45,8,'gown','Gowns',kind='hang');R.surf('shoes1',0,x0,.72,.28,w-.2,.36,.48,7,'heels','Shoes');R.surf('shoes0',0,x0,.16,.28,w-.2,.36,.46,7,'heels','Shoes');R.surf('hats',0,x0,3.06,.26,w-.2,.4,.46,6,'hatbox','Hat boxes');R.surf('mid',0,x0,1.30,.28,w-.2,.36,.46,6,'handbag','Evening bags')
    # B left shelves
    x1=.98;w1=1.5
    R.add(panel(w1,2.8,.1,c='#7fd6d6',rough=.7).t(x1,.05,.02),[B_(x1+s*w1/2,0,.26,.08,2.85,.5,.03,c=c,rough=.25) for s in(-1,1)],[B_(x1,y,.25,w1-.05,.055,.46,.02,c=c,rough=.25) for y in(.1,.5,.92,1.5,2.1)],B_(x1,2.82,.26,w1+.16,.07,.54,.03,**G),B_(x1,0,.26,w1,.12,.5,.03,c=c,rough=.25))
    for i,(id,y,h,n,a,l) in enumerate((('fold0',.155,.32,4,'folded','Sweaters'),('fold1',.555,.34,4,'folded','Sweaters'),('bags0',.975,.5,4,'handbag','Handbags'),('bags1',1.555,.52,4,'handbag','Handbags'),('tiaras',2.155,.6,4,'tiara','Tiaras'))): R.surf(id,1,x1,y,.26,w1-.16,.34,h,n,a,l)
    # B vanity
    x2=2.52;w2=1.36
    R.add(B_(x2,.86,.32,w2+.04,.09,.6,.04,c=c,rough=.12),B_(x2,.55,.3,w2-.08,.3,.52,.04,c='#ff9cc2',rough=.25),[ball(.028,**G).t(x2+s*.32,.7,.58) for s in(-1,1)],[lathe([(0,0),(.03,0),(.022,.1),(.05,.55),(0,.56)],14,**G).t(x2+a*.56,0,.32+b*.2) for a in(-1,1) for b in(-1,1)])
    R.add(lathe([(0,0),(1,0),(1,.03),(0,.031)],48,c='#dff4ff',pat=METAL,rough=.02).s(.44,1,.44).r('x',90).t(x2,1.52,.03),torus(.45,.045,56,10,**G).t(x2,1.52,.07),[ball(.04,c='#fff0b8',pat=UNLIT).t(x2+.56*cos(a),1.52+.56*sin(a),.07) for a in np.linspace(-.5,pi+.5,9)],extrude(heart(.13),.06,.025,**G).t(x2,2.03,.08))
    R.surf('vanity',1,x2,.95,.36,w2-.08,.3,.4,6,'perfume','Perfume');R.add(B_(x2,2.28,.17,w2,.06,.32,.02,c=c,rough=.25),[beam(x2+s*.5,2.28,.25,x2+s*.5,2.12,.02,.018,'#f5c35c',pat=METAL,rough=.2) for s in(-1,1)]);R.surf('necks',1,x2,2.34,.18,w2-.06,.26,.6,5,'necklace','Necklaces')
    for s in(-1,1):
        for q in(-1,1):
            X=s*4.2+q*.92; m=surf(lambda u,v,X=X,q=q:(X+(u-.5)*(.5-.25*np.sin(pi*np.clip(v*1.05,0,1)))-q*.1*(v),.05+4.2*v,.16+.045*np.sin(u*8*pi)),41,30,c='#ff7fae',pat=FABRIC,rough=.8)
            if m.N[:,2].mean()<0: m.F=m.F[:,::-1];m.N=-m.N
            R.add(m)
    R.add(rug(A,1.75,3.0,1.5,'#fff0f6','#8f7be8'),rug(B,1.75,3.0,1.5,'#fff0f6','#ff9cc2'),bigplant(-4.6,1.3,.95,'#f5c35c'),bigplant(4.7,1.3,.95,'#f5c35c'))
    return R,dict(name='castle',key=[-.42,.76,.66],keyc=[1.0,.80,.82],env=[.88,.78,1.0],sky=1.15)
ROOMS=dict(beach=beach,pent=pent,tree=tree,castle=castle)
