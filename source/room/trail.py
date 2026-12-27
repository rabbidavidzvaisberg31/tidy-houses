"""The trails: out of the turning circle into the woods, over a brook by a wooden bridge, up through the fields behind the houses, and down along the beach; wide enough for the golf cart. Part of street_base.py"""
import ast as _ast
def borrow(*names):   # a few plants and stones made for the lots
    t=_ast.parse(open('street_lot.py').read());m=_ast.Module([n for n in t.body if isinstance(n,_ast.FunctionDef) and n.name in names],[]);exec(compile(m,'street_lot.py','exec'),globals())
borrow('tris','pine','birch','rock','fan','flower')
TW=1.25   # half the width
ex_=lambda z:45.6+1.5*sin(2*pi*(z-ZB)/PIT);bx_=lambda z:gx(z)-3.9;wz_=lambda x:-45.5+2.6*sin(x*.10+.6)   # the field path, the beach path, the path through the woods
_z=np.arange(-45,117.01,1.);_w=np.arange(-41,46.5,1.)
WOOD=LineString([(x,wz_(x)) for x in _w]);FIELD=LineString([(45.8,wz_(45.8)),(46.6,-41),*[(ex_(z),z) for z in _z if z>-37]]);BEACH=LineString([(-40.9,wz_(-40.9)),*[(bx_(z),z) for z in _z if z>-41]]);ENDW=LineString([(bx_(112),112),(-39.6,116.4),(-36,118),(-25,118)])
SPUR=LineString([(0,-25),(.3,-30),(-1.4,-36),(-1.0,-41),(-.6,wz_(-.6))]);SHORE=LineString([(-8.0,-12),(-12,-8),(-18,-4.6),(-26,-3.9),(-34,-3.4),(bx_(-1.5),-1.5)]);CAMPP=LineString([(-15,wz_(-15)),(-16,-51)])
CAMP=Point(-17,-54.5).buffer(3.7,24);POND=Polygon([(17+5.0*cos(a)*(1+.10*sin(3*a+1)),-35.6+3.3*sin(a)*(1+.12*sin(2*a))) for a in np.linspace(0,2*pi,40,endpoint=False)])
BRK=[(15.4,-38.2),(14.2,-41),(14.6,-44),(13.4,-48),(14.6,-53),(13.0,-59),(14.0,-66.5)];BROOK=LineString(BRK);bxz=lambda z:float(np.interp(-z,[-q[1] for q in BRK],[q[0] for q in BRK]))
WATER=unary_union([POND,BROOK.buffer(.62)]).buffer(.35).buffer(-.35);BANK=WATER.buffer(.45)
_all=unary_union([WOOD,FIELD,BEACH,ENDW,SPUR,SHORE,CAMPP]).buffer(TW,quad_segs=6).buffer(1.2).buffer(-1.2)
TRAIL=unary_union([_all,CAMP]).difference(unary_union([road.buffer(.24),walkp,box(PIER[0],PIER[2]-PIER[3]-1.5,PIER[1],PIER[2]+PIER[3]+1.5)]))
BRG=(bxz(wz_(14)),wz_(14),float(-np.arctan(.26*cos(14*.10+.6))))   # the bridge: where, and which way
TREEFREE=unary_union([TRAIL.buffer(1.0),BANK.buffer(.3)])
def clear_(x,z,d=1.6,step=.5,towards=1):   # moves a tree off the trail
    for k in range(20):
        for s in(towards,-towards):
            if TREEFREE.distance(Point(x+s*k*step,z))>d-1.0:return x+s*k*step
    return x
def trail_ground():
    global NOG
    dry=TRAIL.difference(BANK);NOG=unary_union([NOG,TRAIL.buffer(.12),BANK.buffer(.1)]);flat('gravel',dry,.036,.036);flat('gravel',BANK.difference(WATER.buffer(-.1)).difference(TRAIL),.030,.03);flat('bed',WATER,.012)
    for t in cdt(WATER).geoms if hasattr(cdt(WATER),'geoms') else []:
        c=np.array(t.exterior.coords)[:3];P=np.c_[c[:,0],np.full(3,.024),c[:,1]];n=np.cross(P[1]-P[0],P[2]-P[0]);P=P if n[1]>0 else P[::-1];verts('tide',P,[[0,1,0]]*3,[[0,1,2]],local=False,h='')
def trail_things():
    global rnd
    keep=rnd;rnd=np.random.default_rng(11);cur[:]=['',np.eye(3),np.zeros(3)]
    # the bridge: a low rise of planks on two beams, a rail on both sides
    x,z,a=BRG;ca,sa=cos(a),sin(a);w2=lambda u,v:(x+u*ca+v*sa,z-u*sa+v*ca);L_,RP,HB,BW_=1.7,1.5,.30,1.35;yy=lambda u:HB*min(1,max(0,(L_+RP-abs(u))/RP))+.045
    for i in range(int(2*(L_+RP)/.17)+1):
        u=-(L_+RP)+.085+.17*i
        if u>L_+RP:break
        X,Z=w2(u,0);P=B('cedarc',.155,.05,2*BW_,(X,yy(u)-.02,Z),ry=a)
    for q in(-1,1):
        X,Z=w2(0,q*(BW_-.1));B('cedarc',2*L_+1.0,.16,.10,(X,HB-.10,Z),ry=a)
        for u in np.linspace(-L_-1.1,L_+1.1,5):X,Z=w2(u,q*(BW_+.04));B('cedarc',.09,1.05,.09,(X,yy(u)+.48,Z),ry=a)
        for h_ in(.55,.98):
            X,Z=w2(0,q*(BW_+.04));B('cedarc',2*L_+.1,.07,.05,(X,HB+.045+h_,Z),ry=a)
            for s in(-1,1):X,Z=w2(s*(L_+.55),q*(BW_+.04));d=np.arctan2(yy(L_)-yy(L_+1.1),1.1);bar_(X,HB+.045+h_-.55*np.tan(d),Z,1.18,.07,.05,a,-s*d)
        SOL.append(['r',x,z,a,-L_-1.15,L_+1.15,q*(BW_+.04)-.05,q*(BW_+.04)+.05,-1,1.4])
    FLR.append([x,z,a,-L_,L_,-BW_,BW_,HB+.045,HB+.045])
    for s in(-1,1):   # ramps run along x here, so they are given turned a quarter
        b=a+pi/2;FLR.append([x,z,b,-BW_,BW_,*((L_,L_+RP) if s>0 else (-L_-RP,-L_)),*((HB+.045,.03) if s>0 else (.03,HB+.045))])
    # ramps where the beach path crosses the boardwalk
    X=bx_(PIER[2])
    for q in(-1,1):
        z0=PIER[2]+q*PIER[3];RR_=1.5
        for i in range(9):v=(i+.5)/9*RR_;B('cedarc',2.7,.05,.155,(X,PIER[4]-.03-(PIER[4]+.03)*v/RR_,z0+q*v))
        FLR.append([0,0,0,X-1.35,X+1.35,min(z0,z0+q*RR_),max(z0,z0+q*RR_),*((PIER[4],0) if q>0 else (0,PIER[4]))])
    # a fire ring with four log benches
    cx,cz=CAMP.centroid.x,CAMP.centroid.y
    for k in range(11):t=2*pi*k/11;rock(cx+.62*cos(t),cz+.62*sin(t),.17,0,.7)
    B('bed' if 0 else 'black',.8,.04,.8,(cx,.05,cz));[cyl('bark',[(cx+.42*cos(t),.06,cz+.42*sin(t),.05),(cx-.05*cos(t),.42,cz-.05*sin(t),.035)],7,local=False,h='') for t in np.arange(0,2*pi,1.05)];SOL.append(['c',cx,cz,.72])
    for t in(.5,2.1,3.6,5.2):
        lx,lz=cx+2.3*cos(t),cz+2.3*sin(t);u=np.array([-sin(t),cos(t)]);cyl('bark',[(lx-u[0]*.85,.24,lz-u[1]*.85,.23),(lx,.25,lz,.22),(lx+u[0]*.85,.24,lz+u[1]*.85,.21)],12,local=False,h='');B('cedarc',1.62,.05,.30,(lx,.465,lz),ry=-np.arctan2(u[1],u[0]));SOL.append(['c',lx,lz,.45]);SOL.append(['c',lx-u[0]*.5,lz-u[1]*.5,.32]);SOL.append(['c',lx+u[0]*.5,lz+u[1]*.5,.32])
    # benches along the way: x, z, the way they face
    for x_,z_,t in((9.6,-33.4,.9),(bx_(-20)+2.1,-20,-pi/2),(bx_(ZB+20)+2.1,ZB+20,-pi/2),(ex_(ZB+7)-2.3,ZB+7,pi/2),(ex_(ZB+35)-2.3,ZB+35,pi/2),(ex_(ZB+63)-2.3,ZB+63,pi/2),(ex_(-20)-2.3,-20,pi/2)):
        PZ[0]=z_
        B('cedarc',1.6,.07,.45,(x_,.5,z_),ry=t);B('cedarc',1.6,.4,.05,(x_-sin(t)*.24,.8,z_-cos(t)*.24),ry=t);[B('black',.06,.5,.42,(x_+q*.65*cos(t),.25,z_-q*.65*sin(t)),ry=t) for q in(-1,1)];SOL.append(['c',x_,z_,.75]);PZ[0]=None
    # a post at every fork, with a green cap and an arm for each way
    for x_,z_,arms in((2.6,-28.4,(pi,)),(1.6,wz_(1.6)+2.0,(0,pi)),(-11.4,-11.6,(-2.4,)),(bx_(-1.5)+2.4,-5.4,(0.3,pi,)),(43.6,-41.4,(0,-pi/2)),(ex_(ZT+2)-2.2,ZT+2.5,(pi,)),(-32,115.6,(-pi/2,)),(-12.6,wz_(-12.6)-1.9,(pi,))):
        cyl('cedarc',[(x_,-.1,z_,.07),(x_,1.7,z_,.065)],8,local=False,h='');B('mgreen',.17,.05,.17,(x_,1.72,z_));SOL.append(['c',x_,z_,.10])
        for k,t in enumerate(arms):   # an arm with a pointed end
            y=1.48-.24*k;o=np.array([sin(t),cos(t)]);B('cedarc',.032,.17,.56,(x_+o[0]*.30,y,z_+o[1]*.30),ry=t);c=np.array([x_+o[0]*.58,z_+o[1]*.58]);n=np.array([o[1],-o[0]])
            for q in(-1,1):P=np.array([[c[0]+n[0]*.016*q,y-.085,c[1]+n[1]*.016*q],[c[0]+n[0]*.016*q,y+.085,c[1]+n[1]*.016*q],[c[0]+o[0]*.12+n[0]*.016*q,y,c[1]+o[1]*.12+n[1]*.016*q]]);nn=[n[0]*q,0,n[1]*q];verts('mgreen',P,[nn]*3,[[0,1,2] if np.cross(P[1]-P[0],P[2]-P[0])@nn>0 else [0,2,1]],local=False,h='')
            B('mgreen',.036,.04,.50,(x_+o[0]*.30,y,z_+o[1]*.30),ry=t)
    # the woods: firs, birches and leafy trees, thick by the brook, thin by the houses
    had=[s for s in SOL if s[0]=='c'];yards=unary_union([Point(H[h][0],H[h][1]).buffer(17.5) for h in('villa','craft')]+[Point(0,CZ).buffer(15)]);n=0;tries=0
    while n<46 and tries<4000:
        tries+=1;x_=rnd.uniform(-33,57);z_=rnd.uniform(-64,-31);p=Point(x_,z_)
        if yards.contains(p) or TREEFREE.distance(p)<.9 or any(np.hypot(s[1]-x_,s[2]-z_)<3.1 for s in had) or CAMP.distance(p)<2:continue
        k=rnd.random();n+=1
        if k<.56:pine(x_,z_,rnd.uniform(6.5,11))
        elif k<.80:birch(x_,z_,rnd.uniform(5.5,8))
        else:tree(x_,z_,rnd.uniform(6.5,9),'leafA')
        if SOL[-1][1]!=x_:SOL.append(['c',x_,z_,.3])
        had.append(SOL[-1])
    # the fields: a few trees on the far side, long grass flowers and stones by the path; every other stretch of the street the same
    for zb in(-32,-10,ZB-14,ZB,ZB+PIT,ZB+2*PIT,ZT+2,ZT+30):
        rnd=np.random.default_rng(40+int(zb==ZB+PIT)+(2 if zb<ZB or zb>=ZT else 0)*int(zb+99))
        for k,(dx,dz) in enumerate(((5.2,4),(9.5,11),(4.6,17.5),(8.4,24))):
            x_,z_=ex_(zb+dz)+dx+rnd.uniform(-.5,.8),zb+dz+rnd.uniform(-1.2,1.2)
            if any(np.hypot(s[1]-x_,s[2]-z_)<3 for s in SOL if s[0]=='c') or (111<z_<125):continue
            (pine if k%2==0 else birch if k==1 else tree)(x_,z_,rnd.uniform(6,9.5))
            if SOL[-1][1]!=x_:SOL.append(['c',x_,z_,.3])
        for k in range(3):
            fz=zb+4+8*k+rnd.uniform(-1,1);m=('flowW','flowY','flowP')[k];PZ[0]=fz
            for i in range(16):
                sd=1 if rnd.random()<.7 else -1;x_=ex_(fz)+sd*rnd.uniform(1.6,3.0);z_=fz+rnd.normal()*1.1
                if 113<z_<123:continue
                flower(x_,z_,rnd.uniform(.28,.5),m)
            PZ[0]=None
    for x_,z_,r in((5,wz_(5)-2.2,.6),(11.0,-33.2,.45),(22.6,-36.6,.6),(20.8,-32.0,.35),(12.4,-51,.5),(15.9,-49.6,.35),(-24,wz_(-24)+2.1,.55),(33,wz_(33)-2.3,.7)):rock(x_,z_,r)
    rnd=keep;seen=set()
    for L in(WOOD,FIELD,BEACH,ENDW,SPUR,SHORE,CAMPP):   # is there room for the cart everywhere
        for d in np.arange(0,L.length,.4):
            p=L.interpolate(d)
            for s in SOL:
                if s[0]=='c':g=np.hypot(p.x-s[1],p.y-s[2])-s[3]
                else:X_,Z_=p.x-s[1],p.y-s[2];c_,s_=cos(s[3]),sin(s[3]);lx=X_*c_-Z_*s_;lz=X_*s_+Z_*c_;g=np.hypot(max(s[4]-lx,0,lx-s[5]),max(s[6]-lz,0,lz-s[7]))
                if g<1.0 and tuple(s[:4]) not in seen and CAMP.distance(p)>.5:seen.add(tuple(s[:4]));print('narrow',[round(float(v),2) for v in s[1:3]],s[0],'by',round(float(g),2),'at',round(p.x,1),round(p.y,1))
    json.dump([[list(map(float,L.interpolate(d).coords[0])) for d in np.arange(0,L.length,1.)] for L in(WOOD,FIELD,BEACH,ENDW,SPUR,SHORE,CAMPP)],open(S+'trail.json','w'))
def bar_(x,y,z,l,h,d,a,p):   # a sloping rail: long along x, turned a, tipped p
    s=np.array([l,h,d]);P=[];N=[];F=[];R=rot(a*180/pi)@np.array([[cos(p),-sin(p),0],[sin(p),cos(p),0],[0,0,1]])
    for ax in range(3):
        for q in(1,-1):n=np.zeros(3);n[ax]=q;u=np.zeros(3);u[(ax+1)%3]=1;v=np.cross(n,u);b=len(P);P+=[(n*s+u*i*s+v*j*s)/2 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];N+=[n]*4;F+=[[b,b+1,b+2],[b,b+2,b+3]]
    verts('cedarc',np.array(P)@R.T+[x,y,z],np.array(N)@R.T,F,local=False,h='')
