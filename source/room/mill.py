"""A tower windmill of about 1800 made into a home: a round brick tower that widens towards the ground, a deck all the way round it on tall braces, a thatched cap shaped like an upturned boat, and four latticed sails that still turn. Our own design in the manner of the Dutch town mills."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt,tan,asin,exp
from ext import *
import spiral,ringw
from dome import strut
OAK=(.50,.36,.23);PIN=(.62,.47,.31);TIL=(.56,.54,.50);STO=(.52,.50,.47);G=0;GY=-.45;H0,H1,H2,H3,H4=3.0,2.75,2.75,2.65,3.50;U=3.3;T=6.35;L_=9.4;C=12.35;EXT=16
R0,R1,R2,R3=4.66,4.30,4.12,4.02;HX=1.72;FL=.58   # the round floors, smaller as they go up; half the stair hall
RO=lambda y:4.10+1.40*exp(-y/4.6)   # the outside of the tower at a height
DR=lambda y:-1.40/4.6*exp(-y/4.6)
HB,VS=4.46,6.22   # the deck: from here to there
CX_,CZ_=2.9,3.75   # half the room under the cap
HUB=(0.,14.75,5.42);LS=6.15   # where the sails turn, and how long each one is
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
pie=lambda r:dict(kind=('pie',0.,0.,r),flat=FL)
hy=lambda r:hypot(r,FL)   # the true radius: sides without a door reach all the way out, so that the corners close
fr=lambda r:(-hy(r),hy(r),.06,r);ha=lambda r:(-HX,HX,-r,-.06);lb=lambda r:(-hy(r),-HX-.12,-hy(r),-.06);rb=lambda r:(HX+.12,hy(r),-hy(r),-.06)
rooms=[R('living','Living room and kitchen',*fr(R0),OAK,.4),R('hall','Stair hall',*ha(R0),TIL,pi),R('wc','Guest bathroom',*lb(R0),TIL,2.4),R('pantry','Pantry and coat closet',*rb(R0),TIL,-2.4),
 R('two','Tulip bedroom',-hy(R1),-.06,.06,hy(R1),OAK,.7,U,H1),R('three','Sky bedroom',.06,hy(R1),.06,hy(R1),OAK,-.7,U,H1),R('landu','Stair hall, Level 2',*ha(R1),OAK,pi,U,H1),R('bathu','Bathroom',*lb(R1),TIL,2.4,U,H1),R('clos','Linen and clothes closet',*rb(R1),OAK,-2.4,U,H1),
 R('main','Main bedroom',*fr(R2),OAK,.2,T,H2),R('landv','Stair hall, Level 3',*ha(R2),OAK,pi,T,H2),R('mbath','Main bathroom',*lb(R2),TIL,2.4,T,H2),R('dress','Dressing room',*rb(R2),OAK,-2.4,T,H2),
 R('lib','Round library',-R3,R3,-R3,R3,OAK,.4,L_,H3),R('cap','Room under the cap',-CX_,CX_,-CZ_,CZ_,PIN,.4,C,H4),R('spare','',0,.1,0,.1,OAK,0),
 R('porch','Front step',-.93,.93,R0+.14,6.85,STO,.05,G,2.5),R('bporch','Back step',-.93,.93,-6.65,-R0-.14,STO,pi,G,2.5),R('stage','Deck all the way round',-VS,VS,-VS,VS,PIN,.05,T,2.5)]
rooms=[r for r in rooms if r[0]!='spare'];EXT=15
I={r[0]:i for i,r in enumerate(rooms)}
def W(n,w,deg,wd,lo,hi,m=1):   # a window, placed by its angle round the tower
    r=rooms[I[n]];c=ringw.pie_c(r,w,('pie',0.,0.,{G:R0,U:R1,T:R2}[r[8]]),FL,deg);return (I[n],w,c-wd/2,c+wd/2,lo,hi,m)
_s=lambda a,b,n:spiral.plan(a,b,-.72,-2.1,.95,120,s=1,n=n,frame='oak#6b5845',mt='oak#a59078',hr='oak#5e4c3c',bal=1,r0=.08)
ARCH=[(-2.9,1.5),(-2.55,2.35),(-1.85,3.05),(-.85,3.5),(.85,3.5),(1.85,3.05),(2.55,2.35),(2.9,1.5)]
VLT=[((q[1]-p[1])/(q[0]-p[0]),0.,C+p[1]-p[0]*(q[1]-p[1])/(q[0]-p[0])) for p,q in zip(ARCH,ARCH[1:])]
D=lambda a,b,p,q,h:(I[a],I[b],p,q,h)
PLAN=dict(H=H0,tx=.08,u0=.73,hdri='lakeside',style='mill',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,0,14,14],path=[0,0,8],foot=[0,0,11,11],rooms=rooms,
 win=[W('living',2,62,.86,.80,2.35),W('living',2,118,.86,.80,2.35),W('living',3,25,.86,1.10,2.35),W('living',1,155,.86,.80,2.35),W('wc',1,207,.56,1.35,2.25),W('pantry',3,333,.56,1.35,2.25),
  W('two',2,112,.80,.70,2.15),W('two',1,157,.80,.70,2.15),W('three',2,68,.80,.70,2.15),W('three',3,23,.80,.70,2.15),W('landu',0,270,.74,.70,2.15),W('bathu',1,207,.56,1.15,2.15),
  W('main',2,56,.80,.60,2.15),W('main',2,124,.80,.60,2.15),W('main',3,20,.80,.60,2.15),W('main',1,160,.80,.60,2.15),W('mbath',1,207,.56,1.15,2.15),W('dress',3,333,.56,1.15,2.15),
  (I['lib'],2,-.45,.45,.60,2.10,1),(I['lib'],3,-.42,.42,.60,2.10,1),(I['lib'],1,-.42,.42,.60,2.10,1),(I['lib'],0,1.38,2.22,.60,2.10,1),
  (I['cap'],2,-2.02,-1.22,.75,1.95,1),(I['cap'],2,1.22,2.02,.75,1.95,1),(I['cap'],0,-.70,.70,.65,2.05,2)],
 doors=[D('living','porch',-.50,.50,2.15),D('living','hall',-.70,.70,2.30),D('hall','wc',-1.02,-.24,2.08),D('hall','pantry',-1.02,-.24,2.08),D('hall','bporch',-.45,.45,2.12),
  D('landu','two',-1.38,-.56,2.05),D('landu','three',.56,1.38,2.05),D('landu','bathu',-1.02,-.24,2.05),D('landu','clos',-1.02,-.24,2.05),
  D('landv','main',.50,1.34,2.05),D('main','mbath',-3.02,-2.22,2.05),D('main','dress',2.22,3.02,2.05),D('main','stage',-.46,.46,2.10),D('landv','stage',-.42,.42,2.10)],
 out={i:(5,) for i in(15,16,17)},bare=[],sky=[],stairs=[_s(I['hall'],I['landu'],18),_s(I['landu'],I['landv'],17),_s(I['landv'],I['lib'],17),_s(I['lib'],I['cap'],16)],
 vault={I['cap']:dict(p=VLT,open=[])},
 round={**{I[n]:pie(R0) for n in('living','hall','wc','pantry')},**{I[n]:pie(R1) for n in('two','three','landu','bathu','clos')},**{I[n]:pie(R2) for n in('main','landv','mbath','dress')},I['lib']:dict(flat=FL),I['stage']:dict(flat=.5,hole=(0.,0.,HB),dw={I['main']:2,I['landv']:0})})
KI=len(rooms)
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar stair hall',*ha(R0),STO,pi,'plain'),('game','Games and music cellar',*fr(R0),OAK,.4,'fin'),('mech','Furnace room',*lb(R0),Bs.CO,2.4,'raw'),('laun','Laundry',*rb(R0),TIL,-2.4,'plain')],
 [(0,1,.50,1.34,2.05),(0,2,-1.02,-.24,2.05),(0,3,-1.02,-.24,2.05)],_s(0,1,14))
PLAN['round'].update({KI+i:pie(R0) for i in range(4)})
Y0=[r[8] for r in PLAN['rooms']]
TOP=C-.06;ZC=4.32   # top of the brick; the ends of the cap
cw=lambda z:4.62*(1-.27*(abs(z)/ZC)**2.6);ch=lambda z:4.55-.10*((z-.4)/ZC)**2-(.45*max(0,-z)/ZC);cy_=lambda x,z:C-.10+ch(z)*max(0,1-(abs(x)/cw(z))**2.2)**.62   # the cap: half its width and its height along its length, and the height of the thatch over a spot
def places(SIDE):   # every opening in the tower: room, side, direction out (angle), half width, bottom, top, how far the wall inside stands from the middle, a door?
    o=[]
    for r,w,a,b,lo,hi,d in [(*q[:6],0) for q in PLAN['win'] if q[0]!=I['cap']]+[(I['living'],2,-.50,.50,0,2.15,1),(I['hall'],0,-.45,.45,0,2.12,1),(I['main'],2,-.46,.46,0,2.10,1),(I['landv'],0,-.42,.42,0,2.10,1)]:
        p,n=SIDE(r,w).at([a,b,(a+b)/2],0);m=(p[0]+p[1])/2;o.append((r,w,float(np.arctan2(m[1],m[0])),(b-a)/2,Y0[r]+lo,Y0[r]+hi,float(hypot(*m)),d))
    return o
OPN=[]
def planes(PL,wins,doors,tw):
    OPN[:]=places(tw.SIDE)
    s=Shell(PL,wins,[],EXT);s.wall(2,3,-1.2,1.2,GY-.02,GY-.01,.4)
def outside(g,wins,doors,glass):
    from shapely.geometry import Polygon,box,Point
    import shapely
    t=Trim(g,EXT,GY);B=t.B;gm=lambda mt:t.g(EXT,mt) if mt!='ext' else t.m
    def quad(mt,P,out):   # a flat piece, its good side towards "out"
        P=np.asarray(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);F=np.array([[0,i,i+1] for i in range(1,len(P)-1)])
        if n@np.asarray(out,float)<0:n=-n;F=F[:,::-1]
        gm(mt).add(mt,P,F,np.zeros((len(P),2)),N=np.tile(n,(len(P),1)))
    def tri(poly):
        q=[np.array(x.exterior.coords)[:3] for x in shapely.constrained_delaunay_triangles(poly).geoms];return q
    P_=lambda th,r,y:np.array([r*cos(th),y,r*sin(th)])
    def shell(mt,y0,y1,holes=(),off=0.,n=72,dy=.75):   # the round wall, wider below, with its openings
        V=[];N=[];ys=np.linspace(y0,y1,max(1,round((y1-y0)/dy))+1)
        hs=[]
        for th,h,lo,hi in holes:
            yy=np.linspace(lo,hi,5)
            for k in(-2*pi,0,2*pi):hs.append(Polygon([(th+k-asin(h/RO(y)),y) for y in yy]+[(th+k+asin(h/RO(y)),y) for y in yy[::-1]]))
        rings=[h.buffer(.035,join_style=2) for h in hs]   # a narrow band round every opening, so that its shadow stays close to it
        def flatp(q):return [q] if q.geom_type=='Polygon' else [z for p in getattr(q,'geoms',[]) for z in flatp(p)]
        for i in range(n):
            a,b=-pi+2*pi*i/n,-pi+2*pi*(i+1)/n;near=[h for h in hs if h.bounds[0]<b and h.bounds[2]>a]
            for c,d in zip(ys,ys[1:]):
                q=box(a,c,b,d)
                for h in near:q=q.difference(h)
                if q.is_empty or q.area<1e-6:continue
                rg=[k_ for k_ in rings if k_.intersects(q)]
                if rg:
                    k_=shapely.union_all(rg);q=shapely.GeometryCollection([z for z in(q.intersection(k_),q.difference(k_)) if z.area>1e-7])
                T_=[np.array([(a,c),(b,c),(b,d)]),np.array([(a,c),(b,d),(a,d)])] if q.geom_type=='Polygon' and abs(q.area-(b-a)*(d-c))<1e-9 else [z for p in flatp(q) for z in tri(p)]
                for z in T_:
                    p=np.array([P_(u,RO(y)+off,y) for u,y in z]);nn=np.array([(cos(u),-DR(y),sin(u)) for u,y in z]);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
                    if np.cross(p[1]-p[0],p[2]-p[0])@nn[0]<0:p,nn=p[::-1],nn[::-1]
                    V.append(p);N.append(nn)
        V=np.concatenate(V);N=np.concatenate(N);k,ix=np.unique(np.round(np.c_[V,N],5),axis=0,return_inverse=True);ix=ix.ravel();gm(mt).add(mt,k[:,:3],ix.reshape(-1,3),k[:,[0,1]],N=k[:,3:])
    def band(mt,r0,r1,y0,y1,n=72):   # a flat ring with an upright outer face; r may be a number
        for i in range(n):spiral.wedge(gm(mt),mt,0,0,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    REC={(I['living'],2):(.95,2.55),(I['hall'],0):(.95,2.50)}   # the two outer doors stand back in a wide niche
    holes=[]
    for r,w,th,h,lo,hi,d,door in OPN:
        hh,top=(REC[(r,w)] if door and (r,w) in REC else (h+.02,hi-lo+.02));holes.append((th,hh,lo-(.10 if door else .02),lo+top))
    shell('skin',GY-.05,TOP,holes);shell('black',GY-.05,.10,[q for q in holes if q[2]<.05],.018,dy=.5)
    for r,w,th,h,lo,hi,d,door in OPN:
        n=np.array([cos(th),0,sin(th)]);u=np.array([-sin(th),0,cos(th)]);hh,top=(REC[(r,w)] if door and (r,w) in REC else (h+.02,hi-lo+.02));y0,y1=lo-(.0 if door else .02),lo+top;d0=d+.13
        f=lambda s,y,o=0.:n*(sqrt(RO(y)**2-s*s)+o)+u*s+np.array([0,y,0]);g_=lambda s,y:n*d0+u*s+np.array([0,y,0]);mt='ext'
        ys=np.linspace(y0,y1,5)
        for e in(-1,1):
            for a,b in zip(ys,ys[1:]):quad(mt,[g_(e*hh,a),f(e*hh,a,.012),f(e*hh,b,.012),g_(e*hh,b)],-e*u)
        for a,b in zip(*(lambda q:(q,q[1:]))(np.linspace(-hh,hh,5))):quad(mt,[g_(a,y1),f(a,y1,.012),f(b,y1,.012),g_(b,y1)],(0,-1,0))
        rp=lambda s,y,wd,hy,dp,at,m_:B(wd,hy,dp,tuple(n*at+u*s+np.array([0,y,0])),m_,ry=pi/2-th)   # a block on the wall there
        # a rim of soldier bricks round the opening, a stone sill
        for e in(-1,1):
            for a,b in zip(ys,ys[1:]):
                m=(a+b)/2;L=b-a;q0,q1=f(e*(hh+.05),a,.01),f(e*(hh+.05),b,.01);strut(gm('ext'),'ext',q0,q1,n,.10,.04)
        k=max(4,round(2*hh/.24))
        for i in range(k):s=-hh-.10+(2*hh+.20)*(i+.5)/k;c=f(s,y1+.10,.012);B((2*hh+.20)/k+.004,.20,.05,tuple(c),'ext',ry=pi/2-th)
        c=f(0,y1+.28,.0)
        if not door:
            for s0,s1 in((-hh-.10,.012),(-.012,hh+.10)):a_,b_=f(s0,y0-.03,.03),f(s1,y0-.03,.03);strut(gm('stonec'),'stonec',a_,b_,n,.07,.14)
            quad('stonec',[g_(-hh,y0),f(-hh,y0,.03),f(0,y0,.03),f(hh,y0,.03),g_(hh,y0)],(0,1,0))
        else:
            if (r,w) in REC:   # panels beside and over the door, at the back of the niche
                for s0,s1,a,b in((-hh,-h,y0,y1),(h,hh,y0,y1),(-h,h,hi,y1)):quad('ext',[g_(s0,a),g_(s1,a),g_(s1,b),g_(s0,b)],n)
                for e in(-1,1):
                    s=e*(h+hh)/2;rp(s,lo+1.60,hh-h-.18,1.10,.03,d0+.006,'mgreen');rp(s,lo+.55,hh-h-.18,.60,.03,d0+.006,'mgreen');rp(e*(h+.045),lo+1.10,.09,2.24,.05,d0+.02,'ext')
                rp(0,hi+.045,2*h+.18,.09,.05,d0+.02,'ext');rp(0,(hi+.09+y1)/2,2*h-.10,y1-hi-.16,.03,d0+.006,'mgreen')
                c=n*(d0+.30)+u*0+np.array([0,y1-.02,0]);t.lathe([(0,0),(.02,0),(.02,-.10),(0,-.10)],tuple(c),8,'black');t.lathe([(0,-.38),(.05,-.38),(.075,-.34),(.075,-.16),(.10,-.15),(.03,-.09),(0,-.09)],tuple(c),8,'lampg')
            else:
                for e in(-1,1):rp(e*(h+.0),(lo+hi)/2,.03,hi-lo,.06,d0+.02,'ext')
    for r,w,a,b,lo,hi,_ in PLAN['win']:   # the windows themselves
        lo+=Y0[r];hi+=Y0[r];q=PLAN['rooms'][r];at=(q[4]-.14,q[2]-.14,q[5]+.14,q[3]+.14)[w];cp=r==I['cap'];T_=t if cp else Trim(g,(EXT,100+10*r+w),GY);ba=T_.bar;c=(a+b)/2;wd=b-a;m=(lo+hi)/2;h=hi-lo;(glass.append((w,a,b,lo,hi,at-(.07 if w>1 else -.07))) if cp else glass.append(('r',r,w,a,b,lo,hi,at-(.07 if w>1 else -.07))))
        for s in(a+.03,b-.03):ba(w,s,m,at,-.05,.06,h,.05)
        for y in(lo+.03,hi-.03):ba(w,c,y,at,-.05,wd,.06,.05)
        ba(w,c,m,at,-.045,wd,.05,.05);ba(w,c,m,at,-.05,.028,h,.035);[ba(w,c,y,at,-.05,wd,.024,.035) for y in((lo+m)/2,(hi+m)/2)]
        for s in(a+.006,b-.006):ba(w,s,m,at,-.07,.012,h,.14)
        for y in(lo+.006,hi-.006):ba(w,c,y,at,-.07,wd,.012,.14)
    # the deck: boards in rings on joists, each joist on a long brace from the brickwork
    m=t.g(EXT,'cedar');nb=12;n=48
    for i in range(nb):
        r0,r1=HB+(VS-HB)*i/nb+.005,HB+(VS-HB)*(i+1)/nb-.005
        for k in range(n):
            a,b=2*pi*k/n,2*pi*(k+1)/n;P=np.array([P_(a,r0,T-.012),P_(b,r0,T-.012),P_(b,r1,T-.012),P_(a,r1,T-.012)]);c=.90+.14*(((i*5+(k//6)*3)%7)/6);F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(P[1]-P[0],P[2]-P[0])[1]>0 else F[:,::-1];m.add('cedar',P,F,np.zeros((4,2)),(c,c,c),np.tile((0,1.,0),(4,1)))
    band('mgreen',HB-.10,VS,T-.075,T-.045,n);band('ext',VS-.01,VS+.045,T-.20,T+.015,n);band('ext',RO(4.4)-.05,RO(4.4)+.05,4.30,4.44)
    for k in range(24):
        a=(k+.5)*pi/12;v=np.array([cos(a),0,sin(a)]);y=lambda q:np.array([0,q,0]);strut(gm('mgreen'),'mgreen',v*(RO(T)-.05)+y(T-.15),v*(VS-.02)+y(T-.15),(0,1,0),.10,.15);strut(gm('mgreen'),'mgreen',v*(RO(4.4)+.02)+y(4.42),v*(VS-.42)+y(T-.22),np.cross(v,(0,1,0)),.12,.10)
        B(.085,1.06,.085,tuple(v*(VS-.07)+y(T+.52)),'ext',ry=-a);t.lathe([(0,0),(.05,0),(.035,.02),(.045,.05),(.02,.09),(0,.095)],tuple(v*(VS-.07)+y(T+1.05)),8)
        w=np.array([cos(a+pi/12),0,sin(a+pi/12)]);p,q=v*(VS-.07),w*(VS-.07);c=(p+q)/2;nn=c/np.linalg.norm(c)
        for h,wd,hh in((1.02,.075,.055),(.93,.04,.045),(.13,.045,.05)):strut(gm('ext'),'ext',p+y(T+h),q+y(T+h),(0,1,0),wd,hh)
        d_=(q-p)/np.linalg.norm(q-p);j=round(np.linalg.norm(q-p)/.125)
        for i in range(1,j):c=p+(q-p)*i/j;B(.030,.80,.030,tuple(c+y(T+.53)),'mgreen',ry=pi/2-a-pi/24)
    # under the cap: a white band, a curb of dark green timber, the boarded underside
    band('ext',RO(TOP)-.05,RO(TOP)+.05,TOP-.62,TOP-.40);band('mgreen',RO(TOP)-.05,RO(TOP)+.10,TOP-.20,TOP+.0)
    zs=np.linspace(-ZC,ZC,25);ol=[(cw(z),z) for z in zs]+[(-cw(z),z) for z in zs[::-1]]
    for p in tri(Polygon(ol).difference(Point(0,0).buffer(RO(TOP)-.02,24))):quad('mgreen',[(x,C-.12,z) for x,z in p],(0,-1,0))
    # the thatch: one curved skin, a thick rounded lip along its lower edge, a ridge with scalloped edges
    nz_,nx=26,26;fx=np.sin(np.linspace(-pi/2,pi/2,2*nx+1));Q=np.array([[(cw(z)*f,cy_(cw(z)*f*.99999,z),z) for f in fx] for z in np.linspace(-ZC-.16,ZC+.16,nz_+1)])
    du=np.gradient(Q,axis=0);dv=np.gradient(Q,axis=1);N=np.cross(du,dv);N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9);N*=np.where((N[...,1:2]*1.+ (N[...,0:1]*Q[...,0:1])*.3)<0,-1,1)
    M_=2*nx+1;F=[(i*M_+j,i*M_+j+1,(i+1)*M_+j+1) for i in range(nz_) for j in range(2*nx)]+[(i*M_+j,(i+1)*M_+j+1,(i+1)*M_+j) for i in range(nz_) for j in range(2*nx)];F=np.array(F);V=Q.reshape(-1,3);Nv=N.reshape(-1,3);fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*Nv[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1]
    gm('trenc').add('trenc',V,F,V[:,[0,2]],N=Nv)
    for e in(-1,1):   # the lip
        pr=[(0,.02),(.05,-.05),(.055,-.14),(.0,-.21),(-.10,-.22),(-.30,-.17)];zz=np.linspace(-ZC-.16,ZC+.16,25);V=np.array([[(e*(cw(z)+a),C-.10+b,z) for a,b in pr] for z in zz]);kk=len(pr);dp=np.gradient(np.array(pr),axis=0);nn=np.array([(e*-d[1],d[0],0) for d in dp]);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        F=np.array([q for i in range(24) for j in range(kk-1) for q in((i*kk+j,i*kk+j+1,(i+1)*kk+j+1),(i*kk+j,(i+1)*kk+j+1,(i+1)*kk+j))]);V=V.reshape(-1,3);N=np.tile(nn,(25,1));fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];gm('trenc').add('trenc',V,F,V[:,[1,2]],N=N)
    for z0,z1 in zip(*(lambda q:(q,q[1:]))(np.linspace(-ZC-.18,ZC+.18,19))):   # the ridge
        for e in(-1,1):
            f=lambda x,z:np.array([e*x,cy_(x,z)+.055,z]);zm=(z0+z1)/2;P=[f(0,z0),f(.42,z0),f(.60,zm),f(.42,z1),f(0,z1)];quad('trenc',[P[0],P[1],P[3],P[4]],(e*.4,1,0));quad('trenc',[P[1],P[2],P[3]],(e*.6,1,0))
    for q in(1,-1):   # the ends of the cap: upright boards in a white frame that follows the thatch
        z=q*ZC;xs=np.linspace(-1,1,41);sh=.985;prf=[(cw(z)*sin(x*pi/2)*sh,cy_(cw(z)*sin(x*pi/2)*sh,z)-.03) for x in xs];ho=[box(a-.02,C+lo-.02,b+.02,C+hi+.02) for r,w,a,b,lo,hi,_ in PLAN['win'] if r==I['cap'] and (w==2)==(q>0)];pg=Polygon(prf+[(cw(z)*sh,C-.12),(-cw(z)*sh,C-.12)]).buffer(0)
        for h_ in ho:pg=pg.difference(h_)
        for p in tri(pg):quad('mgreen',[(x,y,z) for x,y in p],(0,0,q))
        for x in np.arange(-3.0,3.01,.30):
            y1=cy_(x,z)-.10;cuts=[(C-.12,y1)]
            for h_ in ho:
                a,lo,b,hi=h_.bounds
                if a-.09<x<b+.09:cuts=[(C-.12,lo-.08),(hi+.08,y1)]
            for a,b in cuts:
                if b-a>.05:B(.035,b-a,.022,(x,(a+b)/2,z+q*.012),'mgreen')
        for (x0,y0),(x1,y1) in zip(prf,prf[1:]):strut(gm('ext'),'ext',(x0*.985,y0-.05,z+q*.05),(x1*.985,y1-.05,z+q*.05),(0,0,1),.17,.08)
        B(2*cw(z)*sh,.22,.09,(0,C-.03,z+q*.05))
        for h_ in ho:   # deep frames that reach in to the glass
            a,lo,b,hi=h_.bounds;zi=q*(CZ_+.13);zo=z+q*.012
            quad('ext',[(a,lo,zi),(a,lo,zo),(a,hi,zo),(a,hi,zi)],(1,0,0));quad('ext',[(b,lo,zi),(b,lo,zo),(b,hi,zo),(b,hi,zi)],(-1,0,0));quad('ext',[(a,hi,zi),(b,hi,zi),(b,hi,zo),(a,hi,zo)],(0,-1,0));quad('ext',[(a,lo,zi),(b,lo,zi),(b,lo,zo),(a,lo,zo)],(0,1,0))
            for x in(a-.05,b+.05):B(.10,hi-lo+.20,.05,(x,(lo+hi)/2,z+q*.03))
            for y in(lo-.05,hi+.05):B(b-a+.20,.10,.05,((a+b)/2,y,z+q*.03))
    # behind: the tail, with which the cap was turned into the wind: two long poles and two short ones down to a winch on the deck
    y=lambda x,q,z:np.array([x,q,z],float);w0=y(0,T+.75,-VS+.42)
    strut(gm('ext'),'ext',y(0,C+.35,-ZC+.1),w0,(1,0,0),.20,.24)
    for e in(-1,1):strut(gm('ext'),'ext',y(e*cw(-1.2),C+.02,-1.2),w0+y(e*.10,.25,.05),(0,1,0),.12,.14);strut(gm('ext'),'ext',y(e*cw(-ZC)*.96,C+.02,-ZC-.02),w0+y(e*.08,1.05,.25),(0,1,0),.10,.12)
    B(4.62*1.55,.24,.24,(0,C+.02,-1.2),'mgreen') if 0 else None
    P,F,U_=K.lathe([(0,-.05),(.40,-.05),(.40,.05),(0,.05)],20);w=w0+y(.17,-.05,0);gm('mgreen').add('mgreen',np.stack([w[0]+P[:,1],w[1]+P[:,0],w[2]+P[:,2]],1),F,U_)
    for i in range(8):a=i*pi/4;strut(gm('ext'),'ext',w+y(.07,.36*sin(a),.36*cos(a)),w+y(.07,.56*sin(a),.56*cos(a)),(1,0,0),.045,.05)
    # steps at both doors, slabs of stone
    for q,ze in((1,6.85),(-1,-6.65)):
        z0=R0+.14;zc=(q*z0+ze)/2;l=abs(ze-q*z0);B(1.86,.14,l,(0,-.075,zc),'stonec');B(1.80,-GY-.10,l-.06,(0,(GY-.14)/2,zc),'brickt');t.steps(-.93,.93,ze,q,2,'stonec')
        for e in(-1,1):   # a rail either side
            for zz,y_ in((q*(RO(.5)+.10),0),(ze-q*.05,0)):B(.045,.95,.045,(e*.88,y_+.47,zz),'black')
            a,b=q*(RO(.5)+.10),ze-q*.05;B(.05,.045,abs(b-a)+.05,(e*.88,.95,(a+b)/2),'black');B(.03,.03,abs(b-a),(e*.88,.14,(a+b)/2),'black');k=5
            for i in range(1,k):B(.016,.80,.016,(e*.88,.54,a+(b-a)*i/k),'black')
            zf=ze+q*.60;B(.045,.95,.045,(e*.88,GY+.47,zf),'black');strut(gm('black'),'black',(e*.88,.95,b),(e*.88,GY+.95,zf),(0,1,0),.05,.045);strut(gm('black'),'black',(e*.88,.14,b),(e*.88,GY+.14,zf),(0,1,0),.03,.03)
            for i in(1,2,3):f=i/4;B(.016,.80,.016,(e*.88,.54+(GY)*f,b+(zf-b)*f),'black')
    sails(gm)
def sails(gm):   # four latticed sails on two long stocks; they turn on the street
    X,Y,Z=HUB;sw,sd,sr='sailw','saild','sailr';q=K.M();V=np.array;ax=V([0,0,1.])
    for k in range(4):
        a=pi/4+k*pi/2;d=V([cos(a),sin(a),0]);e=np.cross(ax,d);c=V([X,Y,Z+(.13 if k%2 else -.13)]);pt=lambda l,s,o=0.:c+d*l+e*s*cos(.17)+ax*(s*sin(.17)+.13+o)
        for l0,l1,h in((0,2.2,.24),(2.2,4.2,.20),(4.2,LS,.15)):strut(gm(sd),sd,c+d*l0,c+d*l1,ax,h,h)
        strut(gm(sw),sw,c+d*(LS-.5),c+d*LS,ax,.16,.16)
        ls=np.arange(1.30,LS-.02,.345)
        for l in ls:strut(gm(sw),sw,pt(l,-.42),pt(l,1.42),ax,.035,.030)
        for s,w in((-.42,.05),(.50,.035),(.96,.035),(1.42,.05)):strut(gm(sw),sw,pt(1.25,s,.02),pt(LS-.10,s,.02),ax,w,.030)
        P=[pt(1.30,-.42,.045),pt(LS-.12,-.42,.045),pt(LS-.12,-.10,.045),pt(1.30,-.10,.045)];n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n)
        for s in(1,-1):F=np.array([[0,1,2],[0,2,3]]);gm(sr).add(sr,V(P)+n*.004*s,F if s>0 else F[:,::-1],np.zeros((4,2)),N=np.tile(n*s,(4,1)))
    def cyl(mt,r,z0,z1,n=20):P,F,U_=K.lathe([(0,0),(r,0),(r,z1-z0),(0,z1-z0)],n);gm(mt).add(mt,np.stack([X+P[:,0],Y-P[:,2],z0+P[:,1]],1),F,U_)
    cyl(sd,.24,ZC-.3,Z-.30);cyl(sr,.34,Z-.32,Z+.32);cyl(sw,.20,Z+.32,Z+.36);cyl(sd,.10,Z+.36,Z+.44)
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # under the cap: ribs of oak; oak beams across the ceilings of the round rooms
    WD='oak#8d745a';m=g((I['cap'],4),WD)
    for z in(-3.0,-1.5,0.,1.5,3.0):
        for (x0,y0),(x1,y1) in zip(ARCH,ARCH[1:]):s=.975;strut(m,WD,(x0*s,C+y0-.03,z),(x1*s,C+y1-.05,z),(0,0,1),.13,.12)
        for e in(-1,1):B_=vic.bx(m,WD,.12,1.5,.13,(e*(CX_-.055),C+.75,z))
    for n,r,xs in(('living',R0,(-3.3,-1.65,0,1.65,3.3)),('main',R2,(-2.8,-1.4,0,1.4,2.8))):
        i=I[n];m=g((i,4),WD);y=Y0[i]+HH[i]-.085
        for x in xs:
            z1=sqrt(hypot(r,FL)**2-(abs(x)+.08)**2)-.01;vic.bx(m,WD,.15,.17,z1-.07,(x,y,.07+(z1-.07)/2))
REG=dict(n='Windmill home',model='Windmill home',style='Windmill',look=0,after='octa',heat='rad()',tp="[('bt_porc','#f4efe4')]",ent=['porch',0,6.2,0],
 note='In towns the wind blows above the rooftops, so town millers built their mills tall, with a deck partway up to reach the sails from. Millers also spoke with their sails: how they were left standing could tell the whole neighborhood of a wedding, a birth or a time of mourning.',
 hs=dict(sky='sky2',yr=1800,sz='Large',r0=0,d='A round brick tower with a deck all the way round, a thatched cap and four sails that turn in the wind. Living room and kitchen below, two bedrooms, a main bedroom that opens onto the deck, a round library, and a room under the cap beside the old wooden gear.'),
 lot="""n='Windmill home',D=17.0,gy=.45,dx=9.6,px=0,front=(0,7.6),drive=(1.0,1.4),ground='lawn',yard='wmill',edger=5.72,lab=18.6,letter='mblack',
  body=[(-5.4,5.4,-1.6,1.6),(-4.95,4.95,-2.7,2.7),(-4.1,4.1,-3.8,3.8),(-3.1,-.95,-4.65,4.65),(.95,3.1,-4.65,4.65),(-2.0,-.95,-5.2,5.2),(.95,2.0,-5.2,5.2)],flat=[(-.93,.93,4.8,6.85),(-.93,.93,-6.65,-4.8)],
  step=[(-.93,.93,6.85,7.45,-.02,-.45),(-.93,.93,-7.25,-6.65,-.45,-.02)],
  low=[],path=[(0,9.6),(0,8.6),(0,7.4)],back=[(0,-9.6),(0,-8.4),(0,-7.2)],wstep=[(-.93,.93,6.7,9.0),(-.93,.93,-8.8,-6.5)],edge=[(-5.4,5.4,-1.6,1.6),(-4.95,4.95,-2.7,2.7),(-4.1,4.1,-3.8,3.8),(-3.1,3.1,-4.65,4.65),(-.93,.93,4.8,6.85),(-.93,.93,-6.65,-4.8)],
  lamps=[(0,2.2,5.1,.6)],park=[('car_pickup',9.6,1.2,'#6b7f8a',0,.0)]""",
 yard="")
if __name__=='__main__':print([round(RO(y),2) for y in(GY,0,3,6.05,6.35,9.1,12.05)],KI)
