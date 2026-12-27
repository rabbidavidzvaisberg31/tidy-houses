"""Cars, cut from solid bodies: a lower body, a cabin, wheel arches, windows let into the cabin, doors scored in. Front faces +Z, metres."""
import numpy as np,manifold3d as mf; from manifold3d import Manifold as MF,Mesh as MH; from math import pi; from scipy.interpolate import PchipInterpolator as PC
from make import M,grid,smooth
def solid(P,F):
    m=MF(MH(np.asarray(P,'f4'),np.asarray(F,'u4')));assert m.status()==mf.Error.NoError,m.status();return m if m.volume()>0 else MF(MH(np.asarray(P,'f4'),np.asarray(F,'u4')[:,::-1]))
def loft(zs,sec,k=56):   # sec(z)->(half width, low, high, sharpness, narrowing at the top) ; superellipse sections, capped
    t=np.linspace(0,2*pi,k,endpoint=False)+pi/k;P=[]
    for z in zs:
        w,y0,y1,q,tp=sec(z);c,s=np.cos(t),np.sin(t);x=np.sign(c)*abs(c)**(2/q);y=np.sign(s)*abs(s)**(2/q);yy=(y+1)/2;P+=[*np.c_[w*x*(1-tp*yy**1.15),y0+(y1-y0)*yy,np.full(k,z)]]
    n=len(zs);F=[]
    for i in range(n-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[[a,b,b+k],[a,b+k,a+k]]
    for e,z in((0,zs[0]),(n-1,zs[-1])):
        c=len(P);P.append(np.mean(P[e*k:e*k+k],0))
        F+=[[c,e*k+(j+1)%k,e*k+j] if e==0 else [c,e*k+j,e*k+(j+1)%k] for j in range(k)]
    return solid(P,F)
def rod(r,w,x,y,z,n=48):return MF.cylinder(w,r,r,n,True).rotate([0,90,0]).translate([x,y,z])   # along x
def bx(w,h,d,c):return MF.cube([w,h,d],True).translate(list(c))
def prism(poly,x0,x1):   # outline in (z,y) carried across x
    p=np.array(poly,float);a=np.roll(p,-1,0);p=p if (p[:,0]*a[:,1]-a[:,0]*p[:,1]).sum()>0 else p[::-1]
    return mf.CrossSection([p]).extrude(x1-x0).transform([[0,0,1,x0],[0,1,0,0],[1,0,0,0]]) if 0 else MF.extrude(mf.CrossSection([p]),x1-x0).transform(np.array([[0,0,1,x0],[0,1,0,0],[1,0,0,0]],float))
def rnd_(poly,r):   # soften the corners of an outline
    from shapely.geometry import Polygon;q=Polygon(poly).buffer(-r,join_style=2).buffer(r,quad_segs=5);p=np.array(q.exterior.coords)[:-1];a=np.roll(p,-1,0);return p if (p[:,0]*a[:,1]-a[:,0]*p[:,1]).sum()>0 else p[::-1]
def put(m,mat,s,C=(1,1,1),ang=32,uv=1.):   # solid -> faces, smooth only across shallow edges
    if s.is_empty():return
    s=s.simplify(.0007)
    g=s.to_mesh();P=np.asarray(g.vert_properties,float)[:,:3];F=np.asarray(g.tri_verts,int);k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].ravel()[F]
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ar=np.linalg.norm(n,axis=1);ok=ar>1e-10;F,k,n,ar=F[ok],k[ok],n[ok],ar[ok];u=n/ar[:,None];L={}
    for f in range(len(F)):
        for c in range(3):L.setdefault(k[f,c],[]).append(f)
    ca=np.cos(ang*pi/180);NN=np.zeros((len(F),3,3))
    for f in range(len(F)):
        for c in range(3):
            q=np.array(L[k[f,c]]);q=q[u[q]@u[f]>ca];v=n[q].sum(0);NN[f,c]=v/(np.linalg.norm(v)+1e-12)
    A=np.c_[P[F].reshape(-1,3),NN.reshape(-1,3)];U,i=np.unique(np.round(A,4),axis=0,return_inverse=True);Q=U[:,:3];Nn=U[:,3:];Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9;m.add(mat,Q,i.ravel().reshape(-1,3),np.c_[Q[:,0]+Q[:,2],Q[:,1]]*uv,C,Nn)
def lathe(m,mat,pr,x,y,z,q,n=36,C=(1,1,1),ref=(.33,-.30)):   # outline of (radius, outwards) round the axle, q=side
    pr=np.array(pr,float);u,v,F=grid(n,len(pr)-1);a=u*2*pi;i=np.round(v*(len(pr)-1)).astype(int);P=np.c_[x+q*pr[i,1],y+pr[i,0]*np.cos(a),z+pr[i,0]*np.sin(a)];n0=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);c=P[F].mean(1);r0,h0=ref;b=np.arctan2(c[:,2]-z,c[:,1]-y);o=np.c_[np.full(len(c),x+q*h0),y+r0*np.cos(b),z+r0*np.sin(b)];F=np.where((((c-o)*n0).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,P,F,np.c_[u*3,v],C)
def wheel(m,x,y,z,q,R=.33,w=.21,rim=.225,sp=5,style='alloy'):   # x: outer face of the tyre
    h=w/2;lathe(m,'tyre',[(rim,-w),(R-.05,-w),(R-.012,-w+.02),(R,-w+.05),(R,-.05),(R-.012,-.018),(R-.045,-.002),(rim+.012,-.006),(rim,-.016)],x,y,z,q,ref=((R+rim)/2,-w/2))
    lathe(m,'carsil',[(rim+.002,-.012),(rim-.008,-.004),(rim-.018,-.010),(rim-.026,-.05),(rim-.03,-w+.02)],x,y,z,q);lathe(m,'carblk',[(rim-.02,-.10),(.02,-.10)],x,y,z,q);lathe(m,'carsil',[(.145,-.075),(.13,-.066),(.05,-.064)],x,y,z,q,C=(.55,.55,.57))
    if style=='alloy':
        for i in range(sp):
            a=i*2*pi/sp
            for d in(-.13,.13):
                s=bx(.022,rim-.045,.030,(0,(rim-.045)/2+.03,0)).translate([0,0,d*.12]).rotate([d*62,0,0]).rotate([a*180/pi,0,0]).translate([x-q*.024,y,z]);put(m,'carsil',s)
        lathe(m,'carsil',[(.062,-.05),(.060,-.018),(.045,-.010),(0.001,-.008)],x,y,z,q,24)
    else:   # steel wheel with a bright cover
        lathe(m,'carsil',[(rim-.03,-.03),(rim-.05,-.016),(.13,-.022),(.10,-.006),(.06,.004),(.001,.008)],x,y,z,q)
def car(L=4.75,W=1.84,wb=2.8,R=.335,y0=.20,hood=(),w=None,cab=(),side=(),doors=(),bed=None,rails=False,lampf=(),lampr=(),grille=None,taper=.13,sp=5,style='alloy',two=False,belt=None,q=4.6,qs=5.,gr2=True,wh=None,arch=.055,clad=False,chrome=False,plate=True,fend=0.):
    """hood: (z, height of the body); cab: (z, height of the cabin) from the windscreen foot back; side: window outlines (z,y); doors: z of the door cuts"""
    m=M();H=L/2;h=PC(*np.array(sorted(hood)).T);W2=W/2;sw=PC(*np.array(sorted(w or [(-H,.72),(-H+.04,.83),(-H+.12,.91),(-H+.35,.965),(-H+.9,1),(H-1.1,1),(H-.45,.955),(H-.14,.88),(H-.04,.78),(H,.66)])).T);und=PC([-H,-H+.12,-H+.7,H-.7,H-.12,H],[y0+.16,y0+.07,y0,y0,y0+.03,y0+.12])
    zs=np.unique(np.round(np.r_[H*np.sin(np.linspace(-pi/2,pi/2,46)),np.linspace(-H+.2,H-.2,26)],4));body=loft(zs,lambda z:(W2*float(sw(z)),float(und(z)),float(h(z)),q,.10),60)
    ax=(wb/2+.06,-wb/2+.06) if wh is None else wh;A=R+arch;top=MF()
    if cab:
        cz=np.array(sorted(cab));cy=PC(*cz.T);z0,z1=cz[0,0],cz[-1,0];bl=belt or .9;ww=lambda z:W2*(.945-.10*np.clip((z-(z1-.9))/.9,0,1)**2-.075*np.clip((z0+.6-z)/.6,0,1)**2)
        full=loft(np.linspace(z0,z1,46),lambda z:(ww(z),bl-.22,max(float(cy(z)),bl-.17),qs,taper),52);inn=loft(np.linspace(z0+.012,z1-.012,30),lambda z:(ww(z)-.014,bl-.2,max(float(cy(z))-.013,bl-.18),qs,taper),40)
        cut=MF()
        for s in side:cut+=prism(rnd_(s,.035),-W,W)
        # front and rear glass: seen from the front, a rounded outline
        for sg,(ya,yb,xa,xb) in(gl_ for gl_ in((1,front_glass(cy,z1,bl,W2,1)),(-1,front_glass(cy,z0,bl,W2,-1)))):
            o=rnd_([(-xa,ya),(xa,ya),(xb,yb),(-xb,yb)],.05);p=MF.extrude(mf.CrossSection([np.array(o)]),max(3.2,z1-z0)).translate([0,0,(z1+z0)/2+.25 if sg>0 else (z1+z0)/2-.25-max(3.2,z1-z0)]);roofz=bx(3,3,8,(0,0,0));cut+=p-prism(rnd_([(z0-1,bl+.02),(z1+1,bl+.02),(z1+1,bl+.03),(z0-1,bl+.03)],.001),-.001,.001)
        keep=full-cut;keep-=bx(.9*0+.001,.001,.001,(0,9,0));put(m,'carglass',inn-body)
        shell=(keep-inn.scale([1,1,1]))+(keep^bx(W,3,L,(0,0,0)))-inn;top=shell if not two else MF();put(m,'carroof',(shell-body)) if two else None
    for z in ax:body-=rod(A,W+.4,0,R-.005,z)-bx(W-.52,2,4,(0,0,z))
    if bed:body-=bx(bed[0],1.2,bed[2]-bed[1],(0,bed[3]+.6,(bed[1]+bed[2])/2))
    paint=body+top if not two else body
    for z,ya,yb in doors:paint-=bx(.010,yb-ya,.007,(0,(ya+yb)/2,z)).scale([W/.010+.2 if 0 else 1,1,1]) if 0 else (bx(W+.2,yb-ya,.008,(0,(ya+yb)/2,z))-bx(W*.90,3,1,(0,0,z)))
    if len(doors)>1:
        z_=[d[0] for d in doors];ya=min(d[1] for d in doors);paint-=bx(W+.2,.008,max(z_)-min(z_),(0,ya,(max(z_)+min(z_))/2))-bx(W*.90,3,9,(0,0,0))
    hz=cab and max(c[0] for c in cab);big=body.scale([1.004,1.002,1.0025])
    def patch(mat,sh,C=(1,1,1),grow=big):put(m,mat,(grow^sh)-body.scale([.985,.985,.985]),C)
    seen=MF()
    for x,y,w_,h_,sl in lampf:
        for s_ in(-1,1):o=rnd_([(s_*(x-w_/2),y-h_/2),(s_*(x+w_/2),y-h_/2+sl),(s_*(x+w_/2),y+h_/2+sl),(s_*(x-w_/2),y+h_/2)],min(w_,h_)*.3);p=MF.extrude(mf.CrossSection([o]),.75).translate([0,0,H-.55]);patch('carlamp',p);seen+=p
    for x,y,w_,h_,sl in lampr:
        for s_ in(-1,1):o=rnd_([(s_*(x-w_/2),y-h_/2),(s_*(x+w_/2),y-h_/2+sl),(s_*(x+w_/2),y+h_/2+sl),(s_*(x-w_/2),y+h_/2)],min(w_,h_)*.25);p=MF.extrude(mf.CrossSection([o]),.45).translate([0,0,-H-.1]);patch('cartail',p)
    if grille:
        x,y,w_,h_=grille;o=rnd_([(-w_/2,y-h_/2),(w_/2,y-h_/2),(w_/2*.94,y+h_/2),(-w_/2*.94,y+h_/2)],.03);patch('carblk',MF.extrude(mf.CrossSection([o]),.6).translate([0,0,H-.5]),grow=body.scale([1,1,1.0015]))
        for i in range(4):patch('carsil' if chrome else 'carblk',bx(w_*.92,.010,.5,(0,y-h_/2+h_*(i+.8)/4.6,H-.2)),(1,1,1) if chrome else (2.2,2.2,2.3),grow=body.scale([1,1,1.004]))
    if gr2:patch('carblk',bx(W*.62,.10,.5,(0,y0+.15,H-.2)),grow=body.scale([1,1,1.002]))
    lo=bx(W+1,.115 if not clad else .20,L+1,(0,y0+(.0 if not clad else .02),0));put(m,'carblk',(body.scale([1.003,1,1.0015])^lo))
    if clad:
        for z in ax:put(m,'carblk',((rod(A+.055,W+.4,0,R-.005,z)-rod(A,W+.5,0,R-.005,z))^body.scale([1.010,1.001,1.002]))-bx(W*.86,3,9,(0,0,0)))
    put(m,'gloss',paint)
    under=bx(W-.5,.10,L-.5,(0,y0+.06,0));put(m,'carblk',under)
    for z in ax:put(m,'carblk',(rod(A+.004,W-.10,0,R-.005,z)-rod(A-.006,W,0,R-.005,z))^bx(W,2 if not bed else R*2-.14,2,(0,R+1.0-.12 if not bed else R-.12+R-.07,z)),ang=50);[wheel(m,s_*(W2*float(sw(z))-.022+fend),R,z,s_,R,.22 if R<.37 else .25,R*.68,sp,style) for s_ in(-1,1)]
    bl=belt or .9
    for s_ in(-1,1):   # mirrors and handles
        if cab:
            z=hz-.62;a=loft(np.linspace(-.05,.05,9),lambda q_:(.095*(1-(q_/.052)**4*.5),-.065*(1-(q_/.052)**4*.4),.065*(1-(q_/.052)**4*.4),4,0),24).translate([s_*(W2+.045),bl+.10,z]);put(m,'gloss',a);put(m,'carblk',bx(.12,.03,.05,(s_*(W2-.04),bl+.055,z)));put(m,'carmir',bx(.15,.09,.006,(s_*(W2+.045),bl+.10,z-.052)))
        for z in [d[0]+.13 for d in doors[1:]]:
            put(m,'carsil' if chrome else 'gloss',bx(.022,.026,.15,(s_*(W2*.992),bl-.115,z)))
    if rails:
        for s_ in(-1,1):
            z0r,z1r=rails;put(m,'carsil',bx(.03,.025,z1r-z0r,(s_*W2*.70,float(cy((z0r+z1r)/2))+.030,(z0r+z1r)/2)));[put(m,'carblk',bx(.03,.12,.06,(s_*W2*.70,float(cy((z0r+z1r)/2))-.03,z_))) for z_ in(z0r+.05,(z0r+z1r)/2,z1r-.05)]
    if plate:put(m,'plas',bx(.31,.15,.012,(0,y0+.40 if not bed else y0+.33,-H-.002)),(.9,.9,.88));put(m,'carblk',bx(.20,.05,.004,(0,y0+.40 if not bed else y0+.33,-H-.009)),(.8,1.2,2.2))
    if chrome:
        for s_ in(-1,1):put(m,'carsil',loft(np.linspace(-.06,.06,7),lambda q_:(W2*.93,-.06*(1-(q_/.065)**2*.7),.06*(1-(q_/.065)**2*.7),5,0),32).translate([0,y0+.21,s_*(H+.005)]))
    return m
def front_glass(cy,z,bl,W2,s):
    f=lambda y:y;zz=np.linspace(0,1.2,60);top=max(float(cy(z-s*t)) for t in zz);return bl+.035,top-(.075 if s>0 else .115),W2*.80,W2*.655
CARS=dict(
sedan=dict(L=4.75,W=1.84,wb=2.82,hood=[(-2.375,.72),(-2.30,.93),(-2.0,1.02),(-1.5,1.03),(.8,.98),(1.3,.93),(1.95,.82),(2.25,.70),(2.375,.56)],cab=[(-1.95,.94),(-1.45,1.20),(-.85,1.405),(-.2,1.455),(.25,1.42),(.75,1.18),(1.22,.90)],belt=.94,
  side=[[(.98,.99),(.36,1.345),(-.10,1.365),(-.10,1.0)],[(-.17,1.0),(-.17,1.365),(-.75,1.335),(-1.10,1.20),(-1.10,1.01)],[(-1.16,1.02),(-1.16,1.17),(-1.52,1.04)]],doors=[(.93,.32,.96),(-.135,.32,1.0),(-1.02,.50,1.0)],lampf=[(.66,.69,.34,.10,.04)],lampr=[(.68,.86,.36,.12,.0)],grille=(0,.56,.80,.17)),
suv=dict(L=4.70,W=1.90,wb=2.76,R=.365,y0=.27,w=[(-2.35,.86),(-2.31,.93),(-2.2,.97),(-1.7,1),(1.3,1),(1.95,.955),(2.24,.87),(2.35,.68)],hood=[(-2.35,.99),(-2.32,1.09),(-2.0,1.11),(.75,1.08),(1.2,1.06),(1.9,.98),(2.2,.86),(2.35,.66)],cab=[(-2.30,1.02),(-2.22,1.28),(-1.98,1.62),(-1.2,1.70),(-.2,1.72),(.25,1.66),(.75,1.38),(1.18,1.02)],belt=1.05,taper=.12,
  side=[[(.92,1.10),(.36,1.545),(-.12,1.59),(-.12,1.11)],[(-.20,1.11),(-.20,1.59),(-1.05,1.575),(-1.18,1.12)],[(-1.28,1.13),(-1.16,1.565),(-1.66,1.53),(-1.86,1.14)]],doors=[(.90,.42,1.06),(-.16,.42,1.1),(-1.12,.62,1.1)],lampf=[(.70,.83,.32,.12,.03)],lampr=[(.80,.92,.22,.24,.0)],grille=(0,.76,.86,.20),clad=True,rails=(-1.75,.05)),
pickup=dict(L=5.75,W=1.98,wb=3.68,R=.395,y0=.34,hood=[(-2.875,.98),(-2.83,1.13),(-2.4,1.15),(-.9,1.15),(1.3,1.15),(2.3,1.12),(2.72,1.02),(2.875,.78)],w=[(-2.875,.90),(-2.80,.97),(-2.4,1),(2.0,1),(2.62,.96),(2.80,.88),(2.875,.76)],cab=[(-.98,1.12),(-.90,1.50),(-.70,1.80),(-.2,1.86),(.5,1.86),(.86,1.78),(1.25,1.48),(1.62,1.12)],belt=1.12,q=6.,taper=.12,
  side=[[(1.36,1.17),(.92,1.66),(.42,1.72),(.42,1.18)],[(.34,1.18),(.34,1.72),(-.55,1.70),(-.62,1.18)]],doors=[(1.36,.50,1.13),(.38,.50,1.17),(-.66,.62,1.17)],bed=(1.44,-2.78,-1.02,.72),lampf=[(.80,.92,.20,.20,.0)],lampr=[(.90,.98,.12,.30,.0)],grille=(0,.90,1.10,.26),clad=False,sp=6),
minivan=dict(L=5.10,W=1.98,wb=3.05,R=.35,y0=.22,w=[(-2.55,.86),(-2.51,.93),(-2.4,.97),(-1.9,1),(1.5,1),(2.15,.955),(2.44,.87),(2.55,.68)],hood=[(-2.55,.94),(-2.52,1.03),(-2.2,1.05),(1.0,1.02),(1.5,.98),(2.05,.88),(2.4,.74),(2.55,.56)],cab=[(-2.50,.98),(-2.43,1.28),(-2.22,1.64),(-1.4,1.73),(-.2,1.76),(.55,1.68),(1.1,1.38),(1.72,.96)],belt=.98,taper=.11,
  side=[[(1.36,1.04),(.70,1.54),(.10,1.60),(.10,1.05)],[(.02,1.05),(.02,1.60),(-1.0,1.60),(-1.0,1.06)],[(-1.09,1.06),(-1.09,1.60),(-1.92,1.55),(-2.10,1.09)]],doors=[(1.18,.36,1.0),(.06,.36,1.04),(-1.04,.36,1.05)],lampf=[(.72,.72,.34,.12,.04)],lampr=[(.86,.86,.18,.26,.0)],grille=(0,.56,.92,.16)),
hatch=dict(L=4.05,W=1.76,wb=2.55,R=.32,y0=.20,w=[(-2.025,.86),(-1.985,.93),(-1.88,.97),(-1.4,1),(1.0,1),(1.62,.955),(1.92,.87),(2.025,.68)],hood=[(-2.025,.87),(-1.99,.97),(-1.75,.99),(.7,.95),(1.1,.90),(1.6,.79),(1.9,.66),(2.025,.50)],cab=[(-1.98,.90),(-1.88,1.14),(-1.62,1.42),(-.9,1.49),(-.1,1.50),(.25,1.44),(.72,1.17),(1.12,.88)],belt=.92,taper=.13,
  side=[[(.88,.97),(.34,1.355),(-.14,1.405),(-.14,.98)],[(-.22,.98),(-.22,1.405),(-.92,1.38),(-1.02,.99)],[(-1.10,1.0),(-1.0,1.36),(-1.24,1.31),(-1.44,1.02)]],doors=[(.82,.32,.94),(-.18,.32,.97),(-.98,.52,.97)],lampf=[(.64,.68,.26,.15,.04)],lampr=[(.72,.82,.20,.18,.0)],grille=(0,.40,.80,.09)),
classic=dict(L=5.05,W=1.90,wb=2.92,R=.355,y0=.24,hood=[(-2.525,.80),(-2.47,.98),(-2.1,1.04),(-1.4,1.05),(.9,1.03),(1.4,1.02),(2.15,.98),(2.42,.90),(2.525,.72)],w=[(-2.525,.86),(-2.44,.95),(-2.0,1),(2.0,1),(2.40,.95),(2.48,.90),(2.525,.82)],cab=[(-1.35,.98),(-1.10,1.28),(-.80,1.46),(-.2,1.53),(.35,1.50),(.62,1.38),(1.02,.98)],belt=.99,q=5.2,taper=.10,two=True,
  side=[[(.74,1.05),(.44,1.38),(-.16,1.41),(-.16,1.06)],[(-.24,1.06),(-.24,1.41),(-.74,1.37),(-.96,1.07)]],doors=[(.84,.40,1.02),(-.20,.40,1.04),(-.98,.58,1.04)],lampf=[(.70,.82,.20,.20,.0)],lampr=[(.80,.86,.14,.22,.0)],grille=(0,.70,1.00,.24),style='steel',chrome=True,gr2=False),
)
def make_car(k):return car(**CARS[k])
PAINT=['#f3f2ee','#17181b','#8d9196','#a3211f','#1f3f73','#33533f','#c9b083','#5b2330','#e2a21b','#6fa3b5'];w_='car vehicle automobile garage driveway street park drive '
CAR=[('car_'+k,n,w_+w,'f','Cars',(lambda k=k:make_car(k)),PAINT[i:]+PAINT[:i]) for i,(k,n,w) in enumerate((('sedan','Sedan','four door family'),('suv','SUV','crossover family roof rails'),('pickup','Pickup truck','truck bed haul work'),('minivan','Minivan','van family sliding doors'),('hatch','Small electric hatchback','ev electric compact city'),('classic','Fifties classic car','vintage antique chrome two tone')))]
if __name__=='__main__':
    import sys,time
    for k in sys.argv[1:] or CARS:
        t=time.time();m=make_car(k);print(k,sum(len(F) for l in m.p.values() for _,F,*_ in l),list(m.p),round(time.time()-t,1))
