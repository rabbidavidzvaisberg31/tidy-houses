"""Straight flights of stairs, each in the manner of its house. vic.stair hands over any flight that has a style (st='...').
A flight climbs towards -z from z1 to z0; its wall is at x0 and its open side at x1 unless the rooms say otherwise (vic.stair mirrors it when flip is set).
Everything on a railing is drawn in (u, h, o): u along the run, h above the line through the front edges of the treads (or above the floor, on the level),
o outwards. So a pattern drawn once leans with the stairs, the way a smith or joiner makes it. A material may carry a color: 'loop#7a2b2b'."""
import numpy as np,make as K
from math import pi,sin,cos,atan2,hypot,sqrt
def put(m,mat,P,F,N):   # triangles turned so that they face the way their normals point
    P=np.asarray(P,float);F=np.asarray(F,int);N=np.asarray(N,float);c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);w=(c*N[F].mean(1)).sum(1)<0;F=F.copy();F[w]=F[w][:,::-1];m.add(mat,P,F,np.zeros((len(P),2)),N=N)
_C=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)]);_Q=[((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((0,2,6,4),(0,0,-1)),((1,5,7,3),(0,0,1))]
_BP=np.array([_C[i] for q,_ in _Q for i in q]);_BN=np.array([n for _,n in _Q for _ in range(4)],float);_BF=np.array([[k,k+1,k+2] for k in range(0,24,4)]+[[k,k+2,k+3] for k in range(0,24,4)])
def box(m,mat,x0,x1,y0,y1,z0,z1):put(m,mat,_BP*[x1-x0,y1-y0,z1-z0]+[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],_BF,_BN)
def quad(m,mat,a,b,c,d,n):put(m,mat,[a,b,c,d],[[0,1,2],[0,2,3]],[n]*4)
def sweep(m,mat,P,w,d,side,tw=None,cap=True):   # a flat bar along a line: w across the line in the plane of the railing, d through it
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12;n=np.cross(np.asarray(side,float),T);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;s=np.cross(T,n)
    if tw is not None:c,q=np.cos(tw)[:,None],np.sin(tw)[:,None];n,s=n*c+s*q,s*c-n*q
    k=len(P);V=[];N=[];F=[];E=[(1,1),(-1,1),(-1,-1),(1,-1)]
    for i in range(4):
        a,b=E[i],E[(i+1)%4];o=len(V)*0+sum(len(v) for v in V);nn=s if i==0 else -n if i==1 else -s if i==2 else n
        V+=[P+n*a[0]*w/2+s*a[1]*d/2,P+n*b[0]*w/2+s*b[1]*d/2];N+=[nn,nn];j=np.arange(k-1);F+=[np.stack([o+j,o+j+1,o+k+j+1],1),np.stack([o+j,o+k+j+1,o+k+j],1)]
    if cap:
        for e,sg in((0,-1),(-1,1)):o=sum(len(v) for v in V);V.append(np.array([P[e]+n[e]*a*w/2+s[e]*b*d/2 for a,b in E]));N.append(np.tile(T[e]*sg,(4,1)));F.append(np.array([[o,o+1,o+2],[o,o+2,o+3]]))
    put(m,mat,np.concatenate(V),np.concatenate(F),np.concatenate(N))
def spin(m,mat,prof,at,n=8):   # a turned piece: (radius, height) pairs
    P,F,U=K.lathe([(r,h) for r,h in prof],n);m.merge(K.M().add(mat,P,F,U),at)
SPH=[(0,-1),(.5,-.866),(.866,-.5),(1,0),(.866,.5),(.5,.866),(0,1)]
def ball(m,mat,at,r,n=8):spin(m,mat,[(a*r,b*r) for a,b in(SPH if n>6 else SPH[::2])],at,n)
class Run:   # one stretch of railing
    def __init__(s,g,room,org,dr,m,L,out,H,td=0.,shoe=None):
        s.g=lambda mt:g(room,mt);s.o=np.asarray(org,float);s.d=np.asarray(dr,float);s.m=m;s.L=L;s.out=np.asarray(out,float);s.H=H;s.td=td;s.shoe=shoe   # shoe: balusters stand on a rail this high instead of on the treads
    def w(s,u,h,o=0.):u=np.asarray(u,float);h=np.asarray(h,float);return s.o+np.multiply.outer(u,s.d)+np.multiply.outer(h+s.m*u,[0,1.,0])+np.multiply.outer(np.zeros_like(u)+o,s.out)
    def base(s,u):return s.shoe if s.shoe is not None else 0. if not s.td else -s.m*(u%s.td)
    def slots(s,u0,u1,p=.118,k=2):
        if s.td:q=[s.td*(i+(j+.5)/k) for i in range(int(round(s.L/s.td))) for j in range(k)];return [u for u in q if u0+.02<u<u1-.02]
        n=max(1,round((u1-u0)/p));return [u0+(u1-u0)*(i+.5)/n for i in range(n)]
    def path(s,mat,Q,w=.014,d=None,tw=None,cap=False):Q=np.asarray([(*q,0.)[:3] for q in Q],float);sweep(s.g(mat),mat,s.w(Q[:,0],Q[:,1],Q[:,2]),w,d or w,s.out,tw,cap)
    def bar(s,mat,u,h0,h1,w=.016,d=None):s.path(mat,[(u,h0),(u,h1)],w,d)
    def tube(s,mat,Q,r,n=6):Q=np.asarray([(*q,0.)[:3] for q in Q],float);K.tube(s.g(mat),mat,s.w(Q[:,0],Q[:,1],Q[:,2]),r,n)
    def line(s,mat,h,u0,u1,w,d):s.path(mat,[(u0,h),(u1,h)],w,d,cap=True)   # a rail along the run
    def turn(s,mat,u,h0,h1,prof,r=1.,n=8):spin(s.g(mat),mat,[(a*r,h0*0+b*(h1-h0)) for a,b in prof],s.w(u,h0),n)
    def ball(s,mat,u,h,r,n=6,o=0.):ball(s.g(mat),mat,s.w(u,h,o),r,n)
    def rail(s,mat,prof,u0,u1,h):   # a moulded handrail: prof goes round its section as (o, h)
        Q=np.array(prof,float);k=len(Q);e=np.roll(Q,-1,0)-Q;en=np.stack([e[:,1],-e[:,0]],1);en/=np.linalg.norm(en,axis=1,keepdims=True);c=Q.mean(0)
        if ((Q+np.roll(Q,-1,0))/2-c)[0]@en[0]<0:en=-en
        P=[];N=[];F=[]
        for i in range(k):
            a,b=Q[i],Q[(i+1)%k];na,nb=(en[i]+en[i-1] if en[i]@en[i-1]>.6 else en[i]),(en[i]+en[(i+1)%k] if en[i]@en[(i+1)%k]>.6 else en[i]);o=len(P)
            for q,n in((a,na),(b,nb)):
                for u in(u0,u1):P.append(s.w(u,h+q[1],q[0]));N.append(s.out*n[0]+np.array([0,1.,0])*n[1])
            F+=[[o,o+1,o+3],[o,o+3,o+2]]
        for u,sg in((u0,-1),(u1,1)):o=len(P);P+=[s.w(u,h+q[1],q[0]) for q in Q];N+=[s.d*sg]*k;F+=[[o,o+i,o+i+1] for i in range(1,k-1)]
        put(s.g(mat),mat,P,F,N)
    def shape(s,mat,u,h0,h1,f,t,rows=24):   # a flat sawn board: f(v) gives the solid stretches [(a,b),...] of its width at height v (0..1); level across, even on a slope
        P=[];N=[];F=[];V=np.linspace(0,1,rows+1);S=[f(v) for v in V];m=s.g(mat);b=s.w(u,h0);D=s.d;O=s.out;Y=np.array([0,1.,0])
        def q4(a,b_,c,d_,n):o=len(P);P.extend([a,b_,c,d_]);N.extend([n]*4);F.extend([[o,o+1,o+2],[o,o+2,o+3]])
        for i in range(rows):
            A,B=S[i],S[i+1]
            if len(A)!=len(B):A=B=max(A,B,key=len)
            y0,y1=V[i]*(h1-h0),V[i+1]*(h1-h0)
            for (a0,a1),(b0,b1) in zip(A,B):
                p=lambda x,y,z:b+D*x+Y*y+O*z
                for z,n in((t/2,O),(-t/2,-O)):q4(p(a0,y0,z),p(a1,y0,z),p(b1,y1,z),p(b0,y1,z),n)
                for x0,x1,sg in((a0,b0,-1),(a1,b1,1)):n=D*sg*(y1-y0)-Y*sg*(x1-x0);q4(p(x0,y0,-t/2),p(x0,y0,t/2),p(x1,y1,t/2),p(x1,y1,-t/2),n/(np.linalg.norm(n)+1e-9))
        put(m,mat,P,F,N)
# ---------- lines
def arc(c,r,a0,a1,n=10,ry=None):return [(c[0]+r*cos(a),c[1]+(ry or r)*sin(a)) for a in np.linspace(a0,a1,n)]
def curl(c,r,a0,turns,n=14,k=.22):return [(c[0]+r*(1-(1-k)*t)*cos(a0+turns*2*pi*t),c[1]+r*(1-(1-k)*t)*sin(a0+turns*2*pi*t)) for t in np.linspace(0,1,n)]   # a scroll winding inwards
def scroll(u,h,w,ht,s=1,n=12):   # a C scroll, open to the side s, curled in at both ends
    r=w*.42;top=curl((u+s*(w*.5-r)*0+s*(w/2-r)*0,h+ht/2-r),r,pi if s>0 else 0,-1.1*s,n);bot=curl((u,h-ht/2+r),r,pi if s>0 else 0,1.1*s,n);return bot[::-1]+top
def ell(c,a,b,n=16):return [(c[0]+a*cos(t),c[1]+b*sin(t)) for t in np.linspace(0,2*pi,n+1)]
# ---------- handrails, as (o, h) round the section
OVAL=[(.032*cos(a),.024+.024*sin(a)) for a in np.linspace(0,2*pi,11)[:-1]]
ROUND=lambda r,n=8:[(r*cos(a),r+r*sin(a)) for a in np.linspace(0,2*pi,n+1)[:-1]]
MOLD=[(-.022,0),(.022,0),(.026,.014),(.036,.022),(.036,.040),(.026,.056),(.010,.064),(-.010,.064),(-.026,.056),(-.036,.040),(-.036,.022),(-.026,.014)]
FLAT=lambda w,t:[(-w/2,0),(w/2,0),(w/2,t),(-w/2,t)]
CAPR=lambda w,t:[(-w/2+.012,0),(w/2-.012,0),(w/2,.012),(w/2,t-.012),(w/2-.012,t),(-w/2+.012,t),(-w/2,t-.012),(-w/2,.012)]
# ---------- turned balusters: (radius, height 0..1)
VASE=[(.021,0),(.021,.13),(.013,.15),(.019,.17),(.013,.19),(.012,.21),(.021,.32),(.020,.38),(.012,.52),(.010,.62),(.012,.70),(.019,.73),(.012,.76),(.017,.80),(.017,1)]
SLIM=[(.012,0),(.0125,.3),(.011,.7),(.0085,1)]
BULB=[(.022,0),(.022,.12),(.012,.15),(.020,.18),(.012,.22),(.026,.36),(.020,.46),(.012,.50),(.020,.53),(.012,.57),(.015,.72),(.012,.82),(.020,.85),(.020,1)]
COLM=[(.021,0),(.021,.13),(.012,.145),(.019,.165),(.012,.185),(.016,.20),(.0165,.22),(.0165,.40),(.0105,.88),(.016,.90),(.011,.92),(.015,.95),(.015,1)]
SPOOL=[(.014,0),(.014,.08),(.008,.11),(.016,.17),(.008,.23),(.013,.42),(.008,.60),(.016,.66),(.008,.72),(.013,.80),(.013,1)]
# ---------- what fills a railing. each gets (R, u0, u1)
def turned(prof,mat,n=8,p=.118,k=2):
    def f(R,u0,u1):
        for u in R.slots(u0,u1,p,k):R.turn(mat,u,R.base(u),R.H+.006,prof,n=n)
    return f
def three(mat,p=.105):   # three different balusters on every step, always in the same order: a slim column, a rope twist, a vase
    def f(R,u0,u1):
        for i,u in enumerate(R.slots(u0,u1,p,3)):
            b=R.base(u);T=R.H+.006;h=T-b
            if i%3!=1:R.turn(mat,u,b,T,(COLM,VASE)[i%3>0],n=8);continue
            R.turn(mat,u,b,b+h*.20,[(.021,0),(.021,.66),(.012,.74),(.019,.86),(.012,1)],n=8);R.turn(mat,u,b+h*.90,T,[(.012,0),(.017,.22),(.012,.42),(.015,.62),(.015,1)],n=8);t=np.linspace(0,1,15);R.path(mat,[(u,b+h*(.19+.72*v)) for v in t],.024,tw=t*2.5*pi)
    return f
def twist(R,u,h0,h1,mat='black',w=.015):   # an iron bar, square at its ends and twisted between
    a,b=h0+(h1-h0)*.22,h1-(h1-h0)*.22;n=13;R.bar(mat,u,h0,a+.01,w);R.path(mat,[(u,h) for h in np.linspace(a,b,n)],w,tw=np.linspace(0,1.5*pi,n));R.bar(mat,u,b-.01,h1,w)
def basket(R,u,h0,h1,mat='black',w=.015):   # four rods that open into a cage
    c=(h0+h1)/2;q=.105;R.bar(mat,u,h0,c-q+.01,w);R.bar(mat,u,c+q-.01,h1,w);t=np.linspace(0,1,9)
    for i in range(4):a=i*pi/2+t*pi;r=.031*np.sin(pi*t)**.8;R.path(mat,list(zip(u+r*np.cos(a),c-q+2*q*t,r*np.sin(a))),.0075)
    for e in(-1,1):R.path(mat,[(u,c+e*q-.012),(u,c+e*q+.012)],.026,cap=True)
def spanish(R,u0,u1):   # twisted bars, a cage on every third, collars, and pairs of scrolls standing between
    B='black';R.line(B,.085,u0,u1,.012,.026) if not R.td else 0;S=R.slots(u0,u1)
    for i,u in enumerate(S):
        h0=R.base(u);(basket if i%3==1 else twist)(R,u,h0,R.H)
        if i%3!=1:
            for h in(h0+(R.H-h0)*.22,R.H-(R.H-h0)*.22):R.path(B,[(u,h-.010),(u,h+.010)],.025,cap=True)
        if R.td:R.path(B,[(u,h0),(u,h0+.012)],.034,cap=True)
def bombe(R,u0,u1):   # bars that belly outwards, as on a balcony over a hot street, with a collar at the waist
    B='black';R.line(B,.05,u0,u1,.010,.028) if not R.td else 0;S=R.slots(u0,u1);t=np.linspace(0,1,12)
    for i,u in enumerate(S):
        h0=R.base(u);h=h0+(R.H-h0)*t;o=.085*np.exp(-((t-.26)/.17)**2)-.012*np.exp(-((t-.62)/.12)**2);R.path(B,list(zip(t*0+u,h,o)),.014,cap=True);R.path(B,[(u,h0+(R.H-h0)*.62-.012),(u,h0+(R.H-h0)*.62+.012)],.026,.022,cap=True)
def whip(R,u0,u1):   # iron drawn like the stems of a plant in moving water
    B='black';S=R.slots(u0,u1);t=np.linspace(0,1,13)
    for i,u in enumerate(S):h0=R.base(u);a=.026*(1 if i%2 else -1);R.path(B,list(zip(u+a*np.sin(2*pi*t)*(.4+.6*t),h0+(R.H-h0)*t)),.013,.016)
    n=max(1,round((u1-u0)/.95));w=(u1-u0)/n
    for i in range(n):
        c=u0+w*(i+.5);T=np.linspace(0,1,20)
        R.path(B,[(c-w*.46+w*.72*a,.16+.36*sin(pi*.5*a)**2+.10*sin(2*pi*a)) for a in T]+curl((c+w*.26,.52-.075),.075,pi/2,-1.35,16,.15),.020,.010)
        R.path(B,[(c+w*.46-w*.66*a,.70-.34*sin(pi*.5*a)**2-.06*sin(2*pi*a)) for a in T]+curl((c-w*.20,.36+.055),.055,-pi/2,-1.35,14,.15),.016,.010)
        for q,h,s in((c-w*.05,.40,1),(c+w*.10,.47,-1)):R.path('brass',[(q+.055*(a-.5)*s,h+.05*sin(pi*a)*s) for a in np.linspace(0,1,7)],.020,.006)
def deco(R,u0,u1):   # rising suns between upright bars
    n=max(1,round((u1-u0)/.74));w=(u1-u0)/n;M_='brass';B='black';R.line(B,.10,u0,u1,.016,.022);R.line(B,R.H-.05,u0,u1,.016,.022)
    for i in range(n):
        c=u0+w*(i+.5);r=w*.5-.10;b=.108;t=R.H-.058
        for e in(-1,1):
            for q in(.0,.036,.072):R.bar(B if q!=.036 else M_,c+e*(w/2-.012-q),b,t,.012,.018)
        for a in np.linspace(pi*.06,pi*.94,9):
            k=min(r/abs(cos(a)) if abs(cos(a))>1e-6 else 9,(t-b)/sin(a));R.path(B,[(c+.09*cos(a),b+.09*sin(a)),(c+k*cos(a),b+k*sin(a))],.010,.014)
        R.path(M_,arc((c,b),.09,0,pi,13),.014,.022);R.path(M_,arc((c,b),r*.98,0,pi,21,min(r*1.0,t-b-.01)),.009,.018);R.path(B,arc((c,b),.045,0,pi,9),.05,.012)
    if R.td:
        for u in R.slots(u0,u1,k=1)[::3]:R.bar(B,u,R.base(u),.10,.016)
def slats(mat,w,t,p,holes=None,grp=None,dark='black'):   # flat boards; holes: little squares let into some of them; grp: how they stand together, as offsets in a repeat
    def f(R,u0,u1):
        n=max(1,round((u1-u0)/p));q=(u1-u0)/n;b=R.shoe if R.shoe is not None else .10 if not R.td else None
        if not R.td:R.line(mat,.075,u0,u1,.04,t+.02)
        for i in range(n):
            for j,o in enumerate(grp or[0]):
                u=u0+q*(i+.5)+o;h0=b if b is not None else R.base(u);R.bar(mat,u,h0-.01,R.H+.005,w,t)
                if holes and i%holes[0]==0 and (not grp or j==len(grp)//2):
                    for h in holes[1]:R.path(dark,[(u,h*R.H-holes[2]/2),(u,h*R.H+holes[2]/2)],holes[2],t+.004,cap=True)
    return f
def prairie(R,u0,u1):   # oak slats in threes between level bands, so that the eye runs along and not up
    W='oak' if 0 else 'walnut';b=R.shoe if R.shoe is not None else .06;R.line(W,b+.02,u0,u1,.05,.05)
    for h,w in((b+.13,.022),(R.H-.17,.022),(R.H-.10,.022)):R.line(W,h,u0,u1,w,.034)
    n=max(1,round((u1-u0)/.27));q=(u1-u0)/n
    for i in range(n):
        for o in(-.055,0,.055):R.bar(W,u0+q*(i+.5)+o,b+.03,R.H+.005,.026,.022)
        R.path('brass',[(u0+q*(i+.5),R.H-.158),(u0+q*(i+.5),R.H-.112)],.040,.030,cap=True)
def koshi(R,u0,u1):   # the fine upright lattice of a town house front
    W='cedar' if 0 else 'walnut'
    for u in R.slots(u0,u1,.075,3):R.bar(W,u,R.base(u) if R.td else .06,R.H+.005,.014,.026)
    for h in(.30,.62):R.line(W,h,u0,u1,.016,.012)
    if not R.td:R.line(W,.06,u0,u1,.035,.035)
def secession(R,u0,u1):   # upright bars in pairs, a band of squares, gilded where they cross
    B='black';n=max(1,round((u1-u0)/.40));q=(u1-u0)/n;b=.075;R.line(B,b,u0,u1,.012,.022);R.line(B,R.H-.17,u0,u1,.010,.018);R.line(B,R.H-.02,u0,u1,.010,.018)
    for i in range(n):
        c=u0+q*(i+.5)
        for o in(-.155,-.125,-.045,.045,.125,.155):R.bar(B,c+o,b,R.H-.17 if abs(o)<.1 else R.H,.010,.016)
        R.path('brass',[(c,R.H-.125),(c,R.H-.055)],.070,.010,cap=True);[R.bar(B,c+o,R.H-.17,R.H-.02,.010,.016) for o in(-.045,.045)]
        R.path('brass',ell((c,(b+R.H-.17)/2),.038,.038,14),.010,.016)
        for h in(-.075,.075):R.path('brass',[(c,(b+R.H-.17)/2+h-.018),(c,(b+R.H-.17)/2+h+.018)],.036,.010,cap=True)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::3]:R.bar(B,u,R.base(u),b,.018)
def lattice(mat,p=.118,w=.013,bead=.013):   # turned-wood screen work: crossing bars with a bead at each crossing
    def f(R,u0,u1):
        b=R.shoe if R.shoe is not None else .07;t=R.H;R.line(mat,b,u0,u1,.03,.032);H=t-b;n=max(1,round((u1-u0)/p));q=(u1-u0)/n;k=max(1,round(H/p));r=H/k
        for i in range(-k,n):
            for s in(1,-1):
                a=max(0,-i);e=min(k,n-i)
                if e>a:Q=[(u0+q*(i+j),b+r*j) if s>0 else (u0+q*(i+j),t-r*j) for j in(a,e)];R.path(mat,Q,w,w)
        for i in range(n):
            for j in range(k):
                R.ball(mat,u0+q*(i+.5),b+r*(j+.5),bead,6)
                if j and i:R.ball(mat,u0+q*i,b+r*j,bead,6)
    return f
def screen(mat,p=.150,w=.022):   # a pierced stone screen of slanting bars, as in the balconies
    def f(R,u0,u1):
        b=(R.shoe if R.shoe is not None else .07)+.01;t=R.H-.02;R.line(mat,b,u0,u1,.05,.05);H=t-b;n=max(1,round((u1-u0)/p));q=(u1-u0)/n;k=max(1,round(H/p));r=H/k
        for i in range(-k+1,n):
            a=max(0,-i);e=min(k,n-i)
            if e>a:
                for s in(1,-1):R.path(mat,[(u0+q*(i+a),b+r*a),(u0+q*(i+e),b+r*e)] if s>0 else [(u0+q*(i+a),t-r*a),(u0+q*(i+e),t-r*e)],w,.040)
    return f
def wires(R,u0,u1):cables(R,u0,u1,'steel')
def cables(R,u0,u1,B='black'):   # stretched steel wire
    n=max(1,round((u1-u0)/1.05))
    for i in range(1,n):u=u0+(u1-u0)*i/n;R.bar(B,u,R.base(u),R.H+.01,.040,.010)
    for h in np.arange(.11,R.H-.03,.085):R.tube('steel',[(u0,h),(u1,h)],.0032,4)
def splats(mat,f,p,t,rows=26,b=None):   # sawn boards
    def g(R,u0,u1):
        n=max(1,round((u1-u0)/p));q=(u1-u0)/n;h0=R.shoe if R.shoe is not None else .09
        if not R.td:R.line(mat,.075,u0,u1,.04,t+.024)
        for i in range(n):R.shape(mat,u0+q*(i+.5),h0-.01-(R.m*p*.5),R.H+.004+R.m*0,f,t,rows)
    return g
def sp_tudor(v):   # a flat vase with a slot through it
    w=.055 if v<.07 or v>.93 else .020+.036*max(0,sin(pi*(v-.07)/.5))**1.5*(v<.57)+.022*max(0,sin(pi*(v-.60)/.33))*(v>.60);return [(-w,w)] if not .20<v<.44 else [(-w,-.010),(.010,w)]
def sp_heart(v):   # a heart above, a drop below, waisted between
    w=.052-.020*max(0,sin(pi*(v-.42)/.16))*(.42<v<.58)-.012*max(0,sin(pi*(v-.05)/.12))*(.05<v<.17)-.012*max(0,sin(pi*(v-.83)/.12))*(.83<v<.95)
    a=(v-.62)/.14
    if 0<a<1:
        r=.030*min(1,a/.62)**.85
        if a<=.62:return [(-w,-r),(r,w)]
        k=sqrt(max(0,1-((a-.62)/.38)**2))*.015
        return [(-w,-.015-k),(-.015+k,.015-k),(.015+k,w)] if k<.0145 else [(-w,-.030),(.030,w)]
    a=(v-.24)/.14
    return [(-w,-.016*sin(pi*a**.7)-1e-4),(.016*sin(pi*a**.7)+1e-4,w)] if 0<a<1 else [(-w,w)]
def sp_square(v):   # a square standing on its corner near the top, a smaller one below, cusps at the edges
    w=.053-.011*abs(sin(v*5*pi))*(.02<v<.98)
    for c,h,r in((.70,.085,.031),(.33,.060,.021)):
        k=r*(1-abs(v-c)/h)
        if k>.0004:return [(-w,-k),(k,w)]
    return [(-w,w)]
def sp_wave(v):w=.040+.012*sin(v*4*pi-pi/2);return [(-w,w)] if not .45<v<.55 else [(-w,-.014*sin(pi*(v-.45)/.1)-1e-4),(.014*sin(pi*(v-.45)/.1)+1e-4,w)]
def branches(R,u0,u1):   # peeled branches, no two alike
    rd=np.random.RandomState(int(abs(R.o.sum())*97)%9999);t=np.linspace(0,1,6)
    for i,u in enumerate(R.slots(u0,u1,.135)):
        h0=R.base(u);a,b=rd.uniform(-.018,.018,2);r=rd.uniform(.012,.018);Q=[(u+a*sin(pi*x)+b*sin(2*pi*x),h0+(R.H+.01-h0)*x,rd.uniform(-.006,.006)) for x in t];R.tube('pine',Q,r,6)
        if i%3==1:s=rd.choice([-1,1]);k=Q[3];R.tube('pine',[k,(k[0]+s*.045,k[1]+.12,0),(k[0]+s*.075,R.H+.01,0)],r*.62,5)
def poles(R,u0,u1):   # peeled poles, thicker in the middle
    rd=np.random.RandomState(int(abs(R.o.sum())*31)%9999)
    for u in R.slots(u0,u1,.15,2 if R.td<.26 else 2):h0=R.base(u) if R.shoe is None else R.shoe;r=rd.uniform(.021,.027);R.tube('pine',[(u,h0),(u,h0+.05),(u+rd.uniform(-.004,.004),(h0+R.H)/2),(u,R.H-.05),(u,R.H+.01)],r,7)
def boards(R,u0,u1):   # two wide boards along the run, held by square posts
    n=max(1,round((u1-u0)/1.1))
    for i in range(1,n):u=u0+(u1-u0)*i/n;R.bar('walnut',u,R.base(u),R.H+.005,.050,.050)
    for h in(.20,.42,.64):R.line('oak',h,u0,u1,.135,.024)
def quatre(R,u0,u1):   # twisted bars under a row of rings
    B='black';b=.075;R.line(B,b,u0,u1,.014,.024);R.line(B,R.H-.14,u0,u1,.012,.020);n=max(1,round((u1-u0)/.13));q=(u1-u0)/n
    for i in range(n):
        u=u0+q*(i+.5);(twist(R,u,b,R.H-.14) if i%2 else R.bar(B,u,b,R.H-.14,.015));c=(u,R.H-.07)
        for a in range(4):R.path(B,[(c[0]+.027*cos(a*pi/2)+.027*cos(x),c[1]+.027*sin(a*pi/2)+.027*sin(x)) for x in np.linspace(a*pi/2-pi*.62,a*pi/2+pi*.62,7)],.007,.012)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::2]:R.bar(B,u,R.base(u),b,.018)
def louis(R,u0,u1):   # panels of scrolls round a gilded rose, with straight bars between
    B='black';b=.075;R.line(B,b,u0,u1,.014,.026);R.line(B,R.H-.03,u0,u1,.012,.020);n=max(1,round((u1-u0)/.60));q=(u1-u0)/n;m=(b+R.H-.03)/2;ht=R.H-.03-b
    for i in range(n):
        c=u0+q*(i+.5);w=q/2-.045
        for e in(-1,1):
            R.bar(B,c+e*(q/2-.018),b,R.H-.03,.014)
            R.path(B,[(c+e*x,y) for x,y in curl((w-.075,m+ht*.5-.085),.075,pi*.5,1.25,14,.2)][::-1]+[(c+e*(w-.075-.10*sin(pi*t)*0-(w-.115)*t),m+ht*.5-.010-(ht*.5-.055)*t**1.6) for t in np.linspace(.1,1,8)],.013,.016)
            R.path(B,[(c+e*x,y) for x,y in curl((w-.075,m-ht*.5+.085),.075,-pi*.5,-1.25,14,.2)][::-1]+[(c+e*(w-.075-(w-.115)*t),m-ht*.5+.010+(ht*.5-.055)*t**1.6) for t in np.linspace(.1,1,8)],.013,.016)
        R.path('brass',ell((c,m),.034,.034,12),.012,.016);[R.path('brass',[(c+.012*cos(a),m+.012*sin(a)),(c+.03*cos(a),m+.03*sin(a))],.015,.012) for a in np.arange(6)*pi/3]
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::2]:R.bar(B,u,R.base(u),b,.018)
def arches(mat):   # thin turned spindles joined by little pointed arches
    def f(R,u0,u1):
        b=.07 if R.shoe is None else R.shoe;R.line(mat,b,u0,u1,.03,.034);n=max(1,round((u1-u0)/.125));q=(u1-u0)/n;t=R.H-.14
        for i in range(n+1):R.turn(mat,min(max(u0+q*i,u0+.008),u1-.008),b,R.H,SPOOL,n=6)
        for i in range(n):
            c=u0+q*(i+.5);R.path(mat,[(c-q/2,t),(c-q*.40,t+.045),(c-q*.2,t+.085),(c,t+.12),(c+q*.2,t+.085),(c+q*.40,t+.045),(c+q/2,t)],.016,.014)
    return f
def pipes(mats,hs,r,every=1.0,post='black'):   # tubes along the run
    def f(R,u0,u1):
        n=max(1,round((u1-u0)/every))
        for i in range(1,n):u=u0+(u1-u0)*i/n;R.tube(post,[(u,R.base(u)),(u,R.H+.02)],r*1.1,8)
        for h,mt in zip(hs,mats):R.tube(mt,[(u0,h),(u1,h)],r,8)
    return f
def half(mat,t=.11,color=None):   # a low wall instead of a railing
    def f(R,u0,u1):b=-.30 if R.td else -.02;R.path(mat,[(u0,(b+R.H)/2),(u1,(b+R.H)/2)],1,t,cap=True) if 0 else R.rail(mat,[(-t/2,b),(t/2,b),(t/2,R.H+.004),(-t/2,R.H+.004)],u0,u1,0)
    return f
def panel50(R,u0,u1):   # thin iron, a long diamond in every second bay, a brass ball where its corners meet
    B='black';S=R.slots(u0,u1,.13);b=.07;R.line(B,b,u0,u1,.010,.018)
    for i,u in enumerate(S):
        if i%3==1:
            c=(b+R.H)/2;w=.050
            R.path(B,[(u,b),(u-w,c),(u,R.H)],.010,.010);R.path(B,[(u,b),(u+w,c),(u,R.H)],.010,.010);R.ball('brass',u,c,.017,8);R.path(B,[(u-w,c),(u+w,c)],.006)
        else:R.bar(B,u,b,R.H,.011)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::3]:R.bar(B,u,R.base(u),b,.016)
def plain_iron(R,u0,u1):   # flat uprights with a lozenge now and then
    B='black#8a9098' if 0 else 'black';b=.075;R.line(B,b,u0,u1,.008,.030);R.line(B,R.H-.13,u0,u1,.008,.026);S=R.slots(u0,u1,.115)
    for i,u in enumerate(S):
        R.bar(B,u,b,R.H-.13,.014)
        if i%4==1:c=(b+R.H-.13)/2;R.path(B,[(u,c-.13),(u-.040,c),(u,c+.13),(u+.040,c),(u,c-.13)],.010,.012)
        if i%2:R.path(B,ell((u,R.H-.065),.052,.052,12),.009,.012)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::3]:R.bar(B,u,R.base(u),b,.018)
def chambrana(c1,c2):   # the crossed wooden railings of coffee farm galleries
    def f(R,u0,u1):
        b=.09 if R.shoe is None else R.shoe;R.line(c1,b,u0,u1,.045,.040);t=R.H;m=(b+t)/2;R.line(c1,t-.15,u0,u1,.028,.030);n=max(1,round((u1-u0)/.44));q=(u1-u0)/n;t-=.15;m=(b+t)/2
        for i in range(n):
            a,e=u0+q*i,u0+q*(i+1);c=(a+e)/2
            for s in(1,-1):R.path(c2,[(a,b if s>0 else t),(e,t if s>0 else b)],.026,.020 if s>0 else .017)
            R.path(c2,[(c,b),(a,m),(c,t),(e,m),(c,b)],.026,.014);R.path(c1,[(c,m-.024),(c,m+.024)],.048,.028,cap=True)
            for o in(-1,0,1):R.bar(c2,c+o*q/3,t,R.H,.022,.018)
            if i:R.bar(c1,a,b,R.H,.036,.036)
    return f
def rings(R,u0,u1):   # cast iron: uprights with a collar, under a row of rings
    B='black';b=.07;R.line(B,b,u0,u1,.012,.024);R.line(B,R.H-.115,u0,u1,.010,.022);n=max(1,round((u1-u0)/.118));q=(u1-u0)/n
    for i in range(n):
        u=u0+q*(i+.5);R.turn(B,u,b,R.H-.115,[(.007,0),(.014,.03),(.007,.07),(.008,.30),(.017,.34),(.008,.38),(.007,.90),(.014,.97),(.007,1)],n=6);R.path(B,ell((u,R.H-.056),.050,.050,12),.009,.014)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::3]:R.bar(B,u,R.base(u),b,.018)
def mesh(R,u0,u1):   # expanded metal in a frame of pipe
    B='black';b=.12;n=max(1,round((u1-u0)/1.15))
    for i in range(1,n):u=u0+(u1-u0)*i/n;R.tube(B,[(u,R.base(u)),(u,R.H+.02)],.019,8)
    R.tube(B,[(u0,b),(u1,b)],.014,6);R.tube(B,[(u0,R.H-.09),(u1,R.H-.09)],.014,6);p=.075;k=max(1,round((R.H-.09-b)/(p*1.0)));r=(R.H-.09-b)/k;q=(u1-u0)/max(1,round((u1-u0)/p));N=round((u1-u0)/q)
    for i in range(-k,N):
        a=max(0,-i);e=min(k,N-i)
        if e>a:
            for s in(1,-1):R.path('steel',[(u0+q*(i+j),b+r*j) if s>0 else (u0+q*(i+j),R.H-.09-r*j) for j in(a,e)],.004,.003)
def play(R,u0,u1):   # a grid of squares and shapes in cheerful colors
    n=max(1,round((u1-u0)/.36));q=(u1-u0)/n;b=.10;t=R.H-.02;T='white#2f9d97';P='white#e8829b';Y='white#f2b632';R.line(T,b,u0,u1,.026,.026)
    for i in range(n+1):R.bar(T,min(max(u0+q*i,u0+.012),u1-.012),b,t,.022,.022)
    m=(b+t)/2
    for i in range(n):
        c=u0+q*(i+.5);k=i%3
        if k==0:R.path(P,ell((c,m),q*.36,q*.36,18),.024,.022);R.bar(T,c,b,m-q*.36,.014);R.bar(T,c,m+q*.36,t,.014);[R.bar(T,c+o,b,t,.010) for o in(-q*.42,q*.42)]
        elif k==1:R.path(Y,[(c-q*.38,b+.02),(c-q*.13,b+.02),(c-q*.13,m-.10),(c+q*.13,m-.10),(c+q*.13,m+.10),(c+q*.38,m+.10),(c+q*.38,t-.02)],.022,.022);[R.bar(T,c+o,b,t,.010) for o in(-q*.26,q*.26)]
        else:
            for o in(-q*.25,0,q*.25):R.bar(T,c+o,b,t,.012);R.ball(P if o else Y,c+o,m+(.09 if o else -.09),.026,8)
    if R.td:
        for u in R.slots(u0,u1,k=1)[1::3]:R.bar(T,u,R.base(u),b,.022)
def sheets(R,u0,u1):   # clear glass, each sheet cut to the slope, held at its foot
    n=max(1,round((u1-u0)/1.25));q=(u1-u0)/n;b=.045
    for i in range(n):
        a,e=u0+q*i+.012,u0+q*(i+1)-.012;R.rail('clear',[(-.005,b),(.005,b),(.005,R.H+.004),(-.005,R.H+.004)],a,e,0)
        for u in(a+.14,e-.14):R.path('steel',[(u,b-.03 if not R.td else b-.06),(u,b+.055)],.05,.034,cap=True)
def pickets(mat,w=.026):
    def f(R,u0,u1):
        if not R.td:R.line(mat,.08,u0,u1,.035,.04)
        for u in R.slots(u0,u1,.12):R.bar(mat,u,R.base(u) if R.td else .08,R.H+.005,w,w)
    return f
def roman(mt):   # crossed bars with a ring where they meet, between pairs of uprights
    def f(R,u0,u1):
        b=.075;t=R.H-.085;R.line(mt,b,u0,u1,.016,.030);R.line(mt,t,u0,u1,.014,.026);n=max(1,round((u1-u0)/.40));q=(u1-u0)/n;m=(b+t)/2
        for i in range(n):
            a,e=u0+q*i+.035,u0+q*(i+1)-.035;c=(a+e)/2
            for u in(a,e):R.bar(mt,u,b,t,.018)
            for s in(1,-1):R.path(mt,[(a,b if s>0 else t),(e,t if s>0 else b)],.014,.016 if s>0 else .012)
            R.path(mt,ell((c,m),.072,.072,18),.014,.022);R.ball(mt,c,m,.026,8);R.path(mt,[(c,b),(c,m-.07)],.010);R.path(mt,[(c,m+.07),(c,t)],.010)
            for k in range(3):R.path(mt,ell((a+(e-a)*(k+.5)/3,(t+R.H)/2-.01),.030,.030,10),.008,.014)
        if R.td:
            for u in R.slots(u0,u1,k=1)[1::3]:R.bar(mt,u,R.base(u),b,.020)
    return f
# ---------- posts. each gets (m(material) -> mesh, x, y, z, height of the rail)
def n_box(mat,s=.10,cap=.035,over=.10,squares=None,pyr=0):
    def f(g,x,y,z,h):
        m=g(mat);H=h+over;box(m,mat,x-s/2,x+s/2,y,y+H,z-s/2,z+s/2);e=cap/2+s/2;box(m,mat,x-e,x+e,y+H,y+H+.026,z-e,z+e);box(m,mat,x-s/2-.008,x+s/2+.008,y,y+.12,z-s/2-.008,z+s/2+.008)
        if pyr:a=s/2+.004;P=[(x-a,y+H+.026,z-a),(x+a,y+H+.026,z-a),(x+a,y+H+.026,z+a),(x-a,y+H+.026,z+a),(x,y+H+.026+pyr,z)];[put(m,mat,[P[i],P[(i+1)%4],P[4]],[[0,1,2]],[(lambda n:n/np.linalg.norm(n)*(1 if n[1]>0 else -1))(np.cross(np.subtract(P[i],P[4]),np.subtract(P[(i+1)%4],P[4])))]*3) for i in range(4)]
        if squares:
            d=g(squares[0]);k=squares[1]
            for j in range(3):
                Y=y+H-.10-j*k*1.7
                for a,b in((1,0),(0,1)):box(d,squares[0],x-(s/2+.002 if a else k/2),x+(s/2+.002 if a else k/2),Y-k,Y,z-(s/2+.002 if b else k/2),z+(s/2+.002 if b else k/2))
    return f
def n_turn(mat,s=.105,prof=None,over=.09,top=None):   # square foot and head, turned between, a ball or acorn on top
    pf=prof or[(.9,0),(.95,.05),(.6,.09),(.98,.14),(.62,.19),(.56,.24),(.98,.42),(.92,.52),(.60,.70),(.52,.80),(.90,.85),(.56,.90),(.95,.95),(.9,1)]
    def f(g,x,y,z,h):
        m=g(mat);H=h+over;a=H*.34;b=H*.80;box(m,mat,x-s/2,x+s/2,y,y+a,z-s/2,z+s/2);box(m,mat,x-s/2-.010,x+s/2+.010,y,y+.13,z-s/2-.010,z+s/2+.010);spin(m,mat,[(r*s*.46,v*(b-a)) for r,v in pf],(x,y+a,z),12);box(m,mat,x-s/2,x+s/2,y+b,y+H,z-s/2,z+s/2)
        for i,(e,t0,t1) in enumerate(((.012,0,.016),(.024,.016,.034))):box(m,mat,x-s/2-e,x+s/2+e,y+H+t0,y+H+t1,z-s/2-e,z+s/2+e)
        tp=top or mat;spin(g(tp),tp,[(0,0),(.030,0),(.022,.014),(.040,.034),(.050,.062),(.044,.088),(.026,.106),(.010,.116),(0,.118)],(x,y+H+.034,z),12)
    return f
def n_iron(over=.07,top='black',scr=1):   # a heavier iron bar on a foot, with a ball
    def f(g,x,y,z,h):
        m=g('black');H=h+over;box(m,'black',x-.016,x+.016,y,y+H,z-.016,z+.016);box(m,'black',x-.035,x+.035,y,y+.014,z-.035,z+.035)
        for q in(.16,.5,.82):box(m,'black',x-.023,x+.023,y+H*q-.014,y+H*q+.014,z-.023,z+.023)
        spin(g(top),top,[(0,0),(.018,0),(.010,.010),(.028,.026),(.034,.044),(.026,.064),(0,.078)],(x,y+H,z),12)
    return f
def n_stone(mat='limest',s=.20,over=.08,top=True):
    def f(g,x,y,z,h):
        m=g(mat);H=h+over;box(m,mat,x-s/2,x+s/2,y,y+H,z-s/2,z+s/2);e=s/2+.022;box(m,mat,x-e,x+e,y,y+.14,z-e,z+e);box(m,mat,x-e,x+e,y+H,y+H+.045,z-e,z+e)
        if top:spin(m,mat,[(0,0),(.045,0),(.032,.018),(.040,.03),(.072,.07),(.080,.105),(.070,.145),(.04,.172),(0,.182)],(x,y+H+.045,z),14)
    return f
def n_log(r=.075,over=.10):
    def f(g,x,y,z,h):spin(g('pine'),'pine',[(r*1.04,0),(r,.3*h),(r*.97,h),(r*.98,h+over-.03),(r*.80,h+over),(r*.45,h+over+.016),(0,h+over+.02)],(x,y,z),12)
    return f
def n_pipe(r=.021,mat='black',over=.02):
    def f(g,x,y,z,h):m=g(mat);spin(m,mat,[(r,0),(r,h+over)],(x,y,z),10);spin(m,mat,[(r*2.2,0),(r*2.2,.008),(0,.008)],(x,y,z),12);ball(m,mat,(x,y+h+over,z),r*1.05,8)
    return f
def n_toy(g,x,y,z,h):   # a column of stacked shapes
    Y=y
    for mt,p in(('white#f2b632',[(.085,0),(.085,.16),(0,.16)]),('white#2f9d97',[(.045,0),(.045,.30),(0,.30)]),('white#e8829b',[(0,0),(.05,.012),(.075,.05),(.075,.07),(.05,.108),(0,.12)]),('black',[(.040,0),(.040,h-.60),(0,h-.60)]),('white#2f9d97',[(.075,0),(.075,.05),(0,.05)]),('white#f2b632',[(.0,0),(.045,.008),(.070,.045),(.075,.075),(.062,.115),(.03,.14),(0,.148)])):spin(g(mt),mt,p,(x,Y,z),14);Y+=p[-1][1]
def n_low(mat,cap,s=.13):
    def f(g,x,y,z,h):m=g(mat);box(m,mat,x-s/2,x+s/2,y,y+h+.02,z-s/2,z+s/2);c=g(cap);box(c,cap,x-s/2-.02,x+s/2+.02,y+h+.02,y+h+.055,z-s/2-.02,z+s/2+.02)
    return f
# ---------- painted tiles for the front of a step: one per step, in turn
def tiles(cols,ground='gloss#f3ead6'):
    A,B,C=(f'gloss#{c}' for c in cols)
    def f(g,x0,x1,y0,y1,z,k):
        n=max(1,round((x1-x0)/(y1-y0)));w=(x1-x0)/n;h=y1-y0;quad(g(ground),ground,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(0,0,1))
        def pol(mt,cx,Q,e):   # Q in -1..1 of the tile
            P=[(cx+a*w/2,(y0+y1)/2+b*h/2,z+e) for a,b in Q];put(g(mt),mt,P,[[0,i,i+1] for i in range(1,len(P)-1)],[(0,0,1)]*len(P))
        ci=lambda r,c=(0,0),m=8,o=0.:[(c[0]+r*cos(o+2*pi*i/m),c[1]+r*sin(o+2*pi*i/m)) for i in range(m)]
        for i in range(n):
            c=x0+w*(i+.5);v=k%4
            if v==0:   # quarter rounds at the corners, a diamond between
                for a in(-1,1):
                    for b in(-1,1):pol(A,c,[(a,b)]+[(a-a*.62*cos(t),b-b*.62*sin(t)) for t in np.linspace(0,pi/2,4)],.0010)
                pol(B,c,[(-.52,0),(0,-.52),(.52,0),(0,.52)],.0014);pol(C,c,ci(.22),.0020)
            elif v==1:   # an eight-pointed star
                pol(B,c,ci(.86,m=4,o=pi/4),.0010);pol(B,c,ci(.86,m=4),.0012);pol(ground,c,ci(.46),.0018);pol(A,c,ci(.30),.0024)
                for a in(-1,1):
                    for b in(-1,1):pol(C,c,[(a,b),(a*.66,b),(a,b*.66)],.0014)
            elif v==2:   # four petals
                for a in range(4):q=a*pi/2+pi/4;pol(A if a%2 else C,c,[(1.25*r*cos(q)-s*sin(q),1.25*r*sin(q)+s*cos(q)) for r,s in((.10,0),(.42,-.24),(.72,-.18),(.98,0),(.72,.18),(.42,.24))],.0010)
                pol(B,c,ci(.20),.0018)
                for a,b in((0,1),(1,0),(0,-1),(-1,0)):pol(B,c,[(a-.22*b,b-.22*a),(a*.62,b*.62),(a+.22*b,b+.22*a)],.0012)
            else:   # points
                pol(C,c,[(-1,-1),(0,.55),(1,-1)],.0010);pol(A,c,[(-.62,-1),(0,.05),(.62,-1)],.0016);pol(B,c,[(-1,1),(-1,-.10),(-.55,1)],.0012);pol(B,c,[(1,1),(1,-.10),(.55,1)],.0012);pol(B,c,ci(.13,(0,.80)),.0014)
    return f
def paint(mat):return lambda g,x0,x1,y0,y1,z,k:box(g(mat),mat,x0,x1,y0,y1,z-.018,z)
# ---------- the styles. tread (material, thickness, front edge over the step below, over the open side); riser; side: how the edge is closed; under: what is below
IRON='black';W0='white'
STY=dict(
 spanish=dict(tread=('terra',.030,.022,.016),riser=tiles(('1f4e8c','c9772b','2f7d5b')),side='mass',mass='white#f4ecdc',inf=spanish,rail=('black',FLAT(.044,.014)),post=n_iron(),arch=1,wall='black'),
 villa=dict(tread=('limest',.034,.024,.020),riser=tiles(('2b6a8f','d2a13a','7a9a4d'),'gloss#f6f0e2'),side='mass',mass='white#efe6d3',inf=bombe,rail=('walnut',MOLD),post=n_iron(.06,'brass'),wall='walnut'),
 cave=dict(tread=('limest',.045,.02,.0),riser=paint('limest'),side='mass',mass='limest',inf=lambda R,a,b:[R.bar('black',u,R.base(u),R.H,.014) for u in R.slots(a,b,.13)],rail=('black',FLAT(.040,.012)),post=n_iron(.03),wall='black'),
 colon=dict(tread=('walnut',.030,.030,.030),riser=paint(W0),side='cut',str=W0,inf=three(W0),rail=('walnut',MOLD),post=n_turn('walnut',.105,[(.95,0),(.95,.03),(.58,.07),(.92,.13),(.98,.20),(.62,.30),(.54,.34),(.70,.36),(.66,.60),(.52,.88),(.72,.91),(.90,.95),(.9,1)],.06),runner=('55684f','d8c9a2')),
 singa=dict(tread=('oak#5a3a24',.032,.028,.020),riser=paint('oak#6b4730'),side='cut',str='oak#4f3220',inf=turned(SLIM,'oak#5a3a24',7),rail=('oak#4a2d1c',MOLD),post=n_turn('oak#4a2d1c',.115),wall='oak#4a2d1c'),
 baire=dict(tread=('limest#efe9dc',.036,.026,.020),riser=paint('limest#e6dfd0'),side='mass',mass='white#f1eadb',inf=rings,rail=('walnut',MOLD),post=n_iron(.05),wall='walnut'),
 cape=dict(tread=('oak',.030,.028,.026),riser=paint(W0),side='cut',str=W0,inf=pickets(W0,.024),rail=('walnut',OVAL),post=n_turn('walnut',.090,[(.80,0),(.80,.20),(.50,.24),(.78,.30),(.46,.36),(.62,.62),(.40,.82),(.74,.86),(.74,1)],.07)),
 vic=dict(tread=('walnut',.030,.030,.030),riser=paint(W0),side='cut',str=W0,inf=turned(VASE,W0),rail=('walnut',MOLD),post=n_turn('walnut',.13),post2=n_turn(W0,.095,top='walnut'),runner=('6d1f2a','c9a25a'),wall=None),
 plainw=dict(tread=('oak',.032,.024,0),riser=paint(W0),side='closed',str=W0,inf=pickets(W0),rail=('oak',CAPR(.06,.045)),post=n_box(W0,.085),wall='oak'),
 plaino=dict(tread=('oak',.032,.024,0),riser=paint('oak'),side='closed',str='oak',inf=pickets('oak'),rail=('oak',CAPR(.06,.045)),post=n_box('oak',.09),wall='oak'),
 craft=dict(tread=('oak',.036,.028,.0),riser=paint('oak'),side='closed',str='oak',shoe=.10,inf=slats('oak',.062,.020,.30,(1,(.80,.70),.026),(-.095,0,.095),'walnut'),rail=('oak',CAPR(.085,.040)),post=n_box('oak',.125,.055,.12,('walnut',.026)),wall='oak'),
 brown=dict(tread=('walnut',.032,.030,.030),riser=paint('walnut'),side='cut',str='walnut',inf=turned(BULB,'walnut'),rail=('walnut',[(a*1.25,b*1.2) for a,b in MOLD]),post=n_turn('walnut',.155,over=.14),post2=n_turn('walnut',.11),runner=('2f4a3a','b8975a'),belly=('walnut','walnut')),
 greek=dict(tread=('walnut',.030,.030,.030),riser=paint(W0),side='cut',str=W0,inf=turned(SLIM,W0,6),rail=('walnut',OVAL),post=n_turn('walnut',.085,[(.62,0),(.95,.04),(.62,.08),(.70,.12),(.62,.5),(.52,.88),(.70,.92),(.95,.96),(.62,1)],.05,'brass')),
 paris=dict(tread=('limest',.040,.032,.030),riser=paint('limest'),side='cut',str=W0,inf=louis,rail=('walnut',MOLD),post=n_iron(.08,'brass'),runner=('8c2430','d8b468')),
 deco=dict(tread=('nero',.030,.024,.0),riser=paint('limest'),side='closed',str='limest',inf=deco,rail=('brass',OVAL),post=n_box('black',.075,.02,.03,('brass',.020)),wall='brass'),
 barca=dict(tread=('limest',.036,.028,.024),riser=paint('white#7fb0a8'),side='curve',str=W0,inf=whip,rail=('oak',OVAL),post=n_iron(.05,'brass'),wall='oak'),
 glas=dict(tread=('walnut',.030,.024,0),riser=paint(W0),side='closed',str='walnut',shoe=.10,inf=slats('walnut',.050,.018,.36,(1,(.86,.78,.70),.024),(-.115,0,.115),'white#d9a3b5'),rail=('walnut',CAPR(.07,.034)),post=n_box('walnut',.095,.06,.42,('white#d9a3b5',.026))),
 pomo=dict(tread=('black',.032,.024,0),riser=paint('white#f6f1e6'),side='closed',str='white#e8829b',inf=play,rail=('white#f2b632',ROUND(.028,10)),post=n_toy),
 prair=dict(tread=('walnut',.034,.028,0),riser=paint('walnut'),side='closed',str='walnut',shoe=.10,inf=prairie,rail=('walnut',CAPR(.15,.036)),post=n_box('walnut',.17,.11,.10,('brass',.030)),runner=('8a4b2a','c8963e'),nopan=1),
 kyoto=dict(tread=('cedar',.034,.014,0),riser=paint('cedar'),side='chest',str='cedar',inf=koshi,rail=('walnut',CAPR(.045,.035)),post=n_box('walnut',.060,.006,.03)),
 vien=dict(tread=('limest',.040,.030,.026),riser=paint('limest'),side='cut',plainb=1,str=W0,inf=secession,rail=('walnut',CAPR(.06,.045)),post=n_box('black',.055,.02,.04,('brass',.022)),wall='walnut'),
 riad=dict(tread=('cedar',.045,.020,.010),riser=tiles(('1f6f6b','1b3f7a','c98a2b'),'gloss#f2efe4'),side='mass',mass='white#ecd9bd',inf=lattice('cedar'),rail=('cedar',CAPR(.075,.045)),post=n_box('cedar',.095,.03,.06,pyr=.05),wall='cedar',arch=2),
 cargo=dict(tread=('oak',.045,.0,-.03),riser=None,side='steel',str='black',inf=cables,rail=('oak',CAPR(.055,.032)),post=n_box('black',.045,.0,.0)),
 tudor=dict(tread=('darkw',.036,.028,0),riser=paint('darkw'),side='closed',str='darkw',shoe=.10,inf=splats('darkw',sp_tudor,.155,.030),rail=('darkw',[(a*1.2,b*1.15) for a,b in MOLD]),post=n_turn('darkw',.14,[(.9,0),(.7,.06),(.95,.13),(.6,.2),(.9,.35),(.95,.5),(.7,.66),(.5,.78),(.9,.88),(.9,1)],.12),wall=None),
 dutch=dict(tread=('oak#6b432a',.036,.028,0),riser=paint('oak#6b432a'),side='closed',str='oak#6b432a',shoe=.10,inf=splats('oak#6b432a',sp_tudor,.155,.030),rail=('oak#6b432a',[(a*1.2,b*1.15) for a,b in MOLD]),post=n_turn('oak#6b432a',.14,[(.9,0),(.7,.06),(.95,.13),(.6,.2),(.9,.35),(.95,.5),(.7,.66),(.5,.78),(.9,.88),(.9,1)],.12),wall=None),
 treeh=dict(tread=('oak',.050,.012,.03),riser=None,side='logs',str='pine',inf=branches,rail=('pine',ROUND(.030,8)),post=n_log(.055)),
 lodge=dict(tread=('pine',.085,.012,.03),riser=None,side='logs',str='pine',inf=poles,rail=('pine',ROUND(.040,10)),post=n_log(.080),logt=1),
 seven=dict(tread=('oak',.060,.0,0),riser=None,side='mono',str='black',inf=boards,rail=('oak',CAPR(.11,.040)),post=n_box('walnut',.075,.0,.0),carpet='b5622e'),
 castle=dict(tread=('limest',.060,.024,.020),riser=paint('limest'),side='mass',mass='limest',inf=quatre,rail=('black',FLAT(.05,.018)),post=n_stone(),runner=('6a1c26','b98d3e'),wall='black',arch=1),
 persi=dict(tread=('limest#efdcb8',.045,.022,.012),riser=tiles(('2a8f8d','2a4f8f','c98a2b'),'gloss#efe6cf'),side='mass',mass='limest#d9b586',inf=screen('limest#d9b586'),rail=('limest#efdcb8',CAPR(.100,.060)),post=n_box('limest#d9b586',.150,.045,.10,('gloss#2a8f8d',.05),pyr=.07),wall='oak#74563a',H=.95),
 tashk=dict(tread=('oak#a5764a',.040,.026,.012),riser=paint('oak#7d5533'),side='mass',mass='oak#a5764a',inf=screen('oak#a5764a'),rail=('oak#7d5533',CAPR(.080,.055)),post=n_box('oak#7d5533',.105,.045,.10,('oak#a5764a',.035),pyr=.06),wall='oak#7d5533',H=.95),
 nasr=dict(tread=('limest#f6efe2',.045,.022,.012),riser=tiles(('2f5a96','c9973a','3f8a6a'),'gloss#f4eedd'),side='mass',mass='limest#f4e8d0',inf=screen('limest#f6efe2'),rail=('limest#f6efe2',CAPR(.100,.060)),post=n_box('limest#f6efe2',.150,.045,.10,('gloss#2f5a96',.05),pyr=.07),wall='oak#5a3922',H=.95),
 djen=dict(tread=('limest#b89470',.035,.012,.020),riser=paint('plast#c4a07a'),side='mass',mass='plast#c4a07a',inf=slats('oak#8f7048',.040,.040,.11),rail=('oak#5c4029',CAPR(.075,.055)),post=n_box('oak#5c4029',.11,.05,.10,('oak#7d5a3a',.035),pyr=.05),wall='oak#5c4029',H=.95),
 oasis=dict(tread=('oak#a8855a',.045,.022,.010),riser=paint('plast#f4ecdc'),side='mass',mass='plast#f4ecdc',inf=slats('oak#8f7048',.045,.022,.10),rail=('oak#7a5a38',CAPR(.080,.055)),post=n_box('oak#7a5a38',.105,.045,.10,('oak#a8855a',.035),pyr=.06),wall='oak#7a5a38',H=.95),
 cairo=dict(tread=('oak#a8794e',.040,.026,.012),riser=paint('limest#ead9b4'),side='mass',mass='limest#ead9b4',inf=screen('oak#9a6f48',.120,.018),rail=('oak#6e4a2e',CAPR(.080,.055)),post=n_box('oak#6e4a2e',.105,.045,.10,('oak#9a6f48',.035),pyr=.06),wall='oak#6e4a2e',H=.95),
 havel=dict(tread=('limest#fbdcae',.045,.022,.012),riser=paint('limest#ecc698'),side='mass',mass='limest#ecc698',inf=screen('limest#fbdcae'),rail=('limest#fbdcae',CAPR(.100,.060)),post=n_box('limest#fbdcae',.150,.045,.10,('limest#ecc698',.05),pyr=.07),wall='oak#9a7450',H=.95),
 himal=dict(tread=('oak#9a7450',.055,.022,0),riser=paint('oak#9a7450'),side='closed',str='oak#9a7450',shoe=.11,inf=splats('oak#9a7450',sp_square,.122,.024,40),rail=('oak#9a7450',CAPR(.080,.050)),post=n_box('oak#9a7450',.120,.032,.10,('pine',.034),pyr=.05),wall='oak#9a7450'),
 chalet=dict(tread=('oak',.045,.024,0),riser=None,side='closed',str='pine',shoe=.11,inf=splats('pine',sp_heart,.128,.022,34),rail=('pine',CAPR(.075,.045)),post=n_box('pine',.115,.03,.09,pyr=.06),wall='pine'),
 palaf=dict(tread=('pine',.036,.022,0),riser=paint('white#e9e2cd'),side='closed',str='pine',shoe=.10,inf=splats('white#e9e2cd',sp_wave,.125,.020,24),rail=('pine',CAPR(.07,.045)),post=n_box('pine',.10,.03,.07,pyr=.045),wall='pine'),
 swah=dict(tread=('walnut',.040,.020,.010),riser=paint('white#efe7d6'),side='mass',mass='white#f1eadb',inf=arches('darkw'),rail=('darkw',CAPR(.07,.045)),post=n_turn('darkw',.10,over=.07),wall='darkw',niche=1),
 bauh=dict(tread=('nero',.035,.015,0),riser=paint(W0),side='mass',mass=W0,inf=pipes(('black',)*3,(.22,.44,.66),.0095,.95),rail=('mred',ROUND(.021,10)),post=n_pipe(.021),wall='black'),
 eigh=dict(tread=('loop#c99aa0',.030,.018,0),riser=paint('loop#c99aa0'),side='closed',str=W0,inf=half(W0),rail=('oak',CAPR(.15,.040)),post=n_low(W0,'oak',.14),wall='brass'),
 splt=dict(tread=('oak',.050,.012,-.03),riser=None,side='steel',str='black',inf=panel50,rail=('oak',CAPR(.06,.03)),post=n_pipe(.015,'black',.03)),
 sovi=dict(tread=('concr',.050,.018,.0),riser=paint('concr'),side='closed',str='concr',inf=plain_iron,rail=('white#5c2a20',CAPR(.055,.028)),post=n_box('black',.032,.0,.012)),
 fires=dict(tread=('concr',.050,.020,.0),riser=paint('white#48554f'),side='closed',str='white#48554f',belly=('white','white#48554f'),nopan=1,inf=plain_iron,rail=('steel',ROUND(.021,10)),post=n_box('black',.040,.0,.014),wall='steel',H=.80),   # the enclosed stair of a tall building: steel, concrete steps, iron bars
 libr=dict(tread=('limest',.042,.028,.0),riser=paint('limest'),side='mass',mass='limest',inf=roman('brass#7d5f38'),rail=('brass#8c6b3e',[(a*1.15,b*1.1) for a,b in MOLD]),post=n_stone('limest',.24),wall='brass#8c6b3e'),
 libri=dict(tread=('stonef',.034,.020,.0),riser=paint('white#3d4a45'),side='closed',str='white#3d4a45',nopan=1,belly=('white#3d4a45','white#3d4a45'),inf=rings,rail=('oak',MOLD),post=n_iron(.05),wall='oak'),   # iron with slate steps
 gyre=dict(tread=('limest',.050,.020,.0),riser=paint('limest'),side='closed',str='brass',nopan=1,belly=('white','brass'),inf=sheets,rail=('brass',ROUND(.024,12)),post=n_box('brass',.036,.0,.0),wall='brass',H=1.20),
 hoop=dict(tread=('oak',.050,.020,.0),riser=paint('oak'),side='closed',str='black',nopan=1,belly=('oak','black'),inf=sheets,rail=('oak',CAPR(.055,.034)),post=n_box('black',.036,.0,.0),wall='oak',H=1.20),
 recre=dict(tread=('oak',.050,.020,.0),riser=paint('oak'),side='closed',str='black',nopan=1,belly=('oak','black'),inf=sheets,rail=('oak',CAPR(.060,.034)),post=n_box('black',.042,.0,.0),wall='oak'),
 recrt=dict(tread=('oak',.050,.020,.0),riser=paint('oak'),side='closed',str='black',inf=mesh,rail=('oak',CAPR(.075,.040)),post=n_box('black',.042,.0,.0),wall='oak'),   # round the track: strong wire mesh
 school=dict(tread=('stonef',.036,.024,.0),riser=paint('oak'),side='closed',str='oak',inf=rings,rail=('oak',[(a*1.15,b*1.1) for a,b in MOLD]),post=n_turn('oak',.13,over=.10),wall='oak'),
 factory=dict(tread=('steel#8d9196',.030,.0,-.03),riser=None,side='steel',str='black',inf=mesh,rail=('black',ROUND(.021,10)),post=n_pipe(.021)),
 yach=dict(tread=('nero',.045,.0,0),riser=None,side='mono',str='steel',inf=sheets,rail=('steel',CAPR(.045,.022)),post=n_box('steel',.040,.0,.0),led=1),
 gate=dict(tread=('oak',.060,.0,0),riser=None,side='mono',str='black',inf=sheets,rail=('oak',CAPR(.055,.030)),post=n_box('black',.040,.0,.0),led=1),
 stak=dict(tread=('oak',.060,.0,0),riser=None,side='mono',str='white',inf=sheets,rail=('steel',CAPR(.050,.026)),post=n_box('steel',.036,.0,.0)),
 onda=dict(tread=('oak#6b432a',.045,.0,0),riser=None,side='mono',str='white',inf=sheets,rail=('oak#6b432a',CAPR(.060,.034)),post=n_box('white',.050,.0,.0)),
 sail=dict(tread=('oak',.036,.0,-.03),riser=None,side='steel',str='steel',inf=sheets,rail=('oak',CAPR(.050,.030)),post=n_box('steel',.036,.0,.0)),
 hbot=dict(tread=('oak',.042,.0,-.03),riser=None,side='steel',str='steel',inf=wires,rail=('oak',CAPR(.055,.032)),post=n_box('steel',.042,.0,.0)),
 tiny=dict(bays=2,tread=('oak',.032,.012,0),riser=paint('oak'),side='mass',mass='oak',inset=.016,inf=lambda R,a,b:[R.tube('black',[(u,R.base(u) if R.td else 0),(u,R.H+.01)],.0055,6) for u in R.slots(a,b,.10)],rail=('oak',CAPR(.042,.030)),post=n_box('oak',.045,.0,.0)),
 finca=dict(tread=('oak',.042,.024,.010),riser=tiles(('a5382c','2d6e8a','d9a136'),'gloss#f4eedd'),side='mass',mass='white#f5f0e3',band='white#a5382c',inf=chambrana('white#a5382c','white#f3e8cf'),rail=('white#a5382c',CAPR(.075,.045)),post=n_box('white#a5382c',.095,.03,.07,pyr=.045),wall='oak'),
)
def panels(g,mt,q,x,z0,z1,ya,ri,m,Ha,wood=None):   # raised panels below a flight, their heads cut to its slope
    M_=g(q['a'],mt);p=z0+.16;n=max(1,round((z1-.75-p)/.62));w=(z1-.75-p)/n
    for i in range(n):
        a,b=p+w*i+.05,p+w*(i+1)-.05;hh=lambda z:min(ya+ri+m*(z1-z)-.50,ya+Ha-.14);y=ya+.24
        if hh(b)-y<.10:continue
        Q=[(x+.006,y,a),(x+.006,y,b),(x+.006,hh(b),b)]+([(x+.006,ya+Ha-.14,z1-(Ha-.14+.50-ri)/m)] if hh(a)>=ya+Ha-.141 and hh(b)<ya+Ha-.141 else [])+[(x+.006,hh(a),a)]
        for r,w_,d in((0,.030,.020),(.055,.012,.026)):
            c=np.mean(Q,0);R_=[tuple(c+(np.array(v)-c)*(1-r*2.2)) for v in Q];[sweep(M_,mt,[u,v],w_,d,(1,0,0),cap=True) for u,v in zip(R_,R_[1:]+R_[:1])]
def draw(g,q,ya,yb,room=None):
    T=STY[q['st']];n=q['n'];x0,x1,z0,z1=q['x0'],q['x1'],q['z0'],q['z1'];L=z1-z0;ri=(yb-ya)/(n+1);td=L/n;m=ri/td;Ha=q.get('Ha',9.);A=lambda mt:g(q['a'],mt);tm,tt,ns,ov=T['tread'];wb,wt,wn=T.get('wall'),0,0
    ra=q.get('ra');main=q.get('main') or q.get('sq') or (q['b']==9 and not q.get('rail'));op=[s for s,o in((-1,not main and (not ra or x0-ra[1]>.25)),(1,main or not ra or ra[2]-x1>.25)) if o]   # its open sides
    xa=x0-(ov if -1 in op else -.004);xb=x1+(ov if 1 in op else -.004);yt=lambda k:ya+ri*(k+1);zf=lambda k:z1-td*k   # the top of step k and its front
    mass=T['side']=='mass' and not main;bel=main and T['side']!='chest'
    if bel:
        import vic;W,O=T.get('mass',T.get('belly',('white','walnut'))[0]),T.get('belly',('white','walnut'))[1];vic.belly(g,q,x0,x1,z0,z1,ya,yb,Ha,W,O,2)
        if 'mass' not in T and not T.get('nopan'):panels(g,W,q,x1+.06,z0,z1,ya,ri,m,Ha)
    lo=q.get('lo',0);zl=z1-lo*td   # the first steps may be open at the side: the railing begins above them
    # steps
    for k in range(n):
        y,z=yt(k),zf(k)
        if T.get('logt'):
            P=[(y-.004,z+ns),(y,z+ns-.02),(y,z-td-.01+.02),(y-.004,z-td+.01)]+[(y-.075*sin(a)-.004,z-td/2+ns/2+(td/2-.01+ns/2)*-cos(a)) for a in np.linspace(.12*pi,.88*pi,7)];mm=A(tm)
            for i in range(len(P)):
                a,b=P[i],P[(i+1)%len(P)];nn=np.array([0,-(b[1]-a[1]),b[0]-a[0]]);c=(np.mean([p[0] for p in P]),np.mean([p[1] for p in P]));nn=nn if nn@np.array([0,(a[0]+b[0])/2-c[0],(a[1]+b[1])/2-c[1]])>0 else -nn;quad(mm,tm,(xa,a[0],a[1]),(xb,a[0],a[1]),(xb,b[0],b[1]),(xa,b[0],b[1]),nn/(np.linalg.norm(nn)+1e-9))
            for x,s in((xa,-1),(xb,1)):put(mm,tm,[(x,a,b) for a,b in P],[[0,i,i+1] for i in range(1,len(P)-1)],[(s,0,0)]*len(P))
        else:
            r=min(.010,tt*.3);mm=A(tm);zq=z-td-(.012 if T['riser'] else -.0);S=[(y-tt,zq),(y-tt,z+ns-r),(y-tt+r,z+ns),(y-r,z+ns),(y,z+ns-r),(y,zq)];cx=(y-tt/2,(zq+z)/2)   # a board with its front edge eased
            for i in range(5):a,b=S[i],S[i+1];nn=np.array([0,-(b[1]-a[1]),b[0]-a[0]]);nn=nn if nn@np.array([0,(a[0]+b[0])/2-cx[0],(a[1]+b[1])/2-cx[1]])>0 else -nn;quad(mm,tm,(xa,*a),(xb,*a),(xb,*b),(xa,*b),nn/np.linalg.norm(nn))
            if not T['riser']:quad(mm,tm,(xa,y-tt,zq),(xb,y-tt,zq),(xb,y,zq),(xa,y,zq),(0,0,-1))
            for x,s in((xa,-1),(xb,1)):put(mm,tm,[(x,*p) for p in S],[[0,i,i+1] for i in range(1,5)],[(s,0,0)]*6)
        if T.get('carpet'):c='loop#'+T['carpet'];box(A(c),c,x0+.09,x1-.09,y+.0,y+.012,z-td+.02,z+ns+.004);box(A(c),c,x0+.09,x1-.09,y-tt-.004,y+.012,z+ns,z+ns+.012)
    if T['riser']:
        for k in range(n+1):T['riser'](A,x0+.004,x1-.004,ya+ri*k+.0,(yt(k)-tt if k<n else yb-.012),zf(k),k)
    # the sides
    slo=atan2(ri,td);side=T['side'];pit=lambda z:ya+ri+m*(z1-z)
    def strip(mt,x,s,f0,f1,zs):   # an upright face between two outlines
        M_=A(mt);P=[];F=[]
        for a,b in zip(zs,zs[1:]):
            e=1e-6;p=[(x,f0(a-e),a),(x,f0(b+e),b),(x,f1(b+e),b),(x,f1(a-e),a)]
            if p[3][1]-p[0][1]<1e-4 and p[2][1]-p[1][1]<1e-4:continue
            o=len(P);P+=p;F+=[[o,o+1,o+2],[o,o+2,o+3]]
        if P:put(M_,mt,P,F,[(s,0,0)]*len(P))
    top=lambda z:ya+ri*(min(n-1,int((z1-z)/td))+1)-tt if z<z1 else ya
    cuts=[z1-td*i for i in range(n+1)]
    if side=='mass':
        mt=T['mass']
        if bel:strip(mt,x1+.002,1,lambda z:pit(z)-.34,top,cuts)
        for s in op if mass else []:
            x=x1-T.get('inset',0) if s>0 else x0+T.get('inset',0);Hm=min(yb-ya,Ha)-.0;ar=T.get('arch') and L>2.6;zs=list(cuts);lo_=lambda z:ya
            capm=lambda z:min(top(z),ya+Ha-.002)
            if ar:   # an arched recess where there is room for one
                wa=min(1.15,L*.30);zc=z0+wa/2+.30;hs=min((pit(zc+wa/2)-ya)-.42-wa/2*(1 if ar==1 else .9),1.55)
                if hs>.35:
                    rise=wa/2 if T['arch']==1 else wa*.62
                    def cur(z):
                        v=abs(z-zc)/(wa/2)
                        return hs+rise*sqrt(max(0,1-v*v)) if T['arch']==1 else hs+rise*max(0,1-v**1.7)
                    lo_=lambda z:ya+cur(z) if abs(z-zc)<wa/2 else ya
                    az=np.linspace(zc-wa/2,zc+wa/2,17);zs=sorted(set(zs)|set(az),reverse=True);dp=min(.34,(x1-x0)*.4);xi=x-s*dp;M_=A(mt)
                    for a,b in zip(az,az[1:]):
                        ha,hb=ya+cur(a+1e-6),ya+cur(b-1e-6);quad(M_,mt,(xi,ya,a),(xi,ya,b),(xi,hb,b),(xi,ha,a),(s,0,0));nn=np.array([0,-(b-a),hb-ha]);quad(M_,mt,(x,ha,a),(x,hb,b),(xi,hb,b),(xi,ha,a),nn/np.linalg.norm(nn))
                    for a,sg in((zc-wa/2,1),(zc+wa/2,-1)):quad(M_,mt,(x,ya,a),(xi,ya,a),(xi,ya+hs,a),(x,ya+hs,a),(0,0,sg))
            if T.get('bays'):   # boxes under the steps, so many steps wide each, open to the room
                nb=T['bays'];BY=[(z1-td*k-.012,z1-td*(k+nb)+.012,ya+ri*(k+1)-tt-.022) for k in range(0,n-nb+1,nb)];lo_=lambda z,BY=BY:next((h for a,b,h in BY if b<z<a),ya);zs=sorted(set(zs)|{v for a,b,_ in BY for v in(a,b)});M_=A(mt);xi=(x0 if s>0 else x1)+s*.012
                for a,b,h in BY:
                    quad(M_,mt,(xi,ya,a),(xi,ya,b),(xi,h,b),(xi,h,a),(s,0,0));quad(M_,mt,(x,h,a),(x,h,b),(xi,h,b),(xi,h,a),(0,-1,0))
                    for z_,sg in((a,-1),(b,1)):quad(M_,mt,(x,ya,z_),(xi,ya,z_),(xi,h,z_),(x,h,z_),(0,0,sg))
            zs=sorted(zs,reverse=True);strip(mt,x,s,lo_,capm,zs)
            if T.get('band'):
                bz=[z for z in zs if z<=z1-td*2.2] ;strip(T['band'],x+s*.004,s,lo_,lambda z:max(lo_(z),min(capm(z)-.10,ya+.46)),bz)
            if T.get('niche'):   # shallow plaster niches in rows, as in the walls of the stone towns
                M_=A(mt)
                for i,zc in enumerate(np.arange(z0+.42,z1-1.0,.52)):
                    for j in range(3):
                        yy=ya+.46+j*.56
                        if yy+.42>pit(zc+.17)-.34 or yy+.4>ya+Ha:continue
                        fr=[(x+s*.012,yy,zc-.15),(x+s*.012,yy,zc+.15)];w=.15
                        ot=[(zc-w,yy),(zc+w,yy)]+[(zc+w*cos(a),yy+.24+.13*sin(a)) for a in np.linspace(0,pi,9)];K.tube(M_,mt,[(x+s*.004,b,a) for a,b in ot+[ot[0]]],.014,5);d='white#c9b99b';put(A(d),d,[(x+s*.003,b,a) for a,b in ot],[[0,i,i+1] for i in range(1,len(ot)-1)],[(s,0,0)]*len(ot))
        zk=z0+.0;M_=A(mt);hb_=min(yb-ya,Ha)-.004;mass and quad(M_,mt,(x0,ya,zk),(x1,ya,zk),(x1,ya+hb_,zk),(x0,ya+hb_,zk),(0,0,-1))   # its back
    elif side in('closed','cut','curve','chest'):
        mt=T.get('str');dn=.30 if side!='curve' else .34;t=.034
        for s,x in((-1,x0),(1,x1)):
            o=s in op;f0=lambda z:max(ya+.0,pit(z)-dn+(.10*sin(pi*3*(z1-z)/L)**2 if side=='curve' else 0));zs=sorted(set(cuts)|({z1-L*i/40 for i in range(41)} if side=='curve' else {z1-(dn-ri)/m}),reverse=True) if o else list(cuts)
            f1=(lambda z:pit(z)+(.045 if T.get('shoe') is None else T['shoe']-.03) if z<zl else top(z)) if side=='closed' or not o else top
            xx=x+s*(.0 if o else -.020)
            if not o:strip(mt,x0+.022 if s<0 else x1-.022,-s,lambda z:top(z),lambda z:pit(z)+.10,cuts);continue
            strip(mt,x+s*.004,s,f0,f1,zs);strip(mt,x-s*t,-s,f0,f1,zs)
            M_=A(mt)
            for a,b in zip(zs,zs[1:]):
                if f0(a)>ya+1e-3 or f0(b)>ya+1e-3:nn=np.array([0,-(a-b),-(f0(b)-f0(a))]);quad(M_,mt,(x+s*.004,f0(a-1e-6),a),(x+s*.004,f0(b+1e-6),b),(x-s*t,f0(b+1e-6),b),(x-s*t,f0(a-1e-6),a),nn/np.linalg.norm(nn))
            if side=='closed':
                nn=(0,cos(slo),sin(slo));zc_=zl-1e-6;quad(M_,mt,(x+s*.004,f1(zc_),zl),(x+s*.004,f1(z0),z0),(x-s*t,f1(z0),z0),(x-s*t,f1(zc_),zl),nn);quad(M_,mt,(x+s*.004,ya+ri*lo-tt*(lo>0),zl),(x-s*t,ya+ri*lo-tt*(lo>0),zl),(x-s*t,f1(zc_),zl),(x+s*.004,f1(zc_),zl),(0,0,1))
                for h,w,d in((T.get('shoe') or .075,.022,.016),(-dn+.055,.026,.012)):   # a bead along the top and the foot of the board
                    a_=zl if h>0 else z1-max(0,(dn-ri)/m);sweep(M_,mt,[(x+s*(.004+d/2),pit(a_)+h-.03,a_),(x+s*(.004+d/2),pit(z0)+h-.03,z0)],w,d,(s,0,0))
            elif side in('cut','curve') and not T.get('plainb'):   # a carved scroll under the end of every tread
                for k in range(n):
                    zz=zf(k)-td*.52;yy=yt(k)-tt-.012;r=min(ri*.24,.040);Q=[(zz+td*.36,yy-.012)]+[(zz+td*(.36-.30*u),yy-.012-ri*.42*u**1.4) for u in np.linspace(.2,.9,4)];c=curl((zz-td*.06,yy-r-.030),r,pi*.1,1.15,11,.2);sweep(M_,mt,[(x+s*.010,b,a) for a,b in Q[:3]+c],.013,.012,(s,0,0))
        # the slanting underside
        if side!='chest' and not q.get('belly'):
            ys=lambda z:max(pit(z)-dn+.03,ya);a_=z1-(dn-ri-.03)/m;nn=(0,-cos(slo),-sin(slo));quad(A(mt),mt,(x0+.004,ys(a_),a_),(x1-.004,ys(a_),a_),(x1-.004,ys(z0),z0),(x0+.004,ys(z0),z0),nn) if T['riser'] else 0
        if side=='chest':   # a stack of chests with drawers and sliding doors, stepping up as the stairs do
            strip(mt,x1+.004,1,lambda z:ya,top,cuts);M_=A(mt);hb_=min(yb-ya-tt,Ha)-.004;quad(M_,mt,(x0,ya,z0),(x1,ya,z0),(x1,ya+hb_,z0),(x0,ya+hb_,z0),(0,0,-1));B='black';D='walnut'
            nc=max(3,round(L/.62))
            for i in range(nc):
                a,b=z1-L*i/nc,z1-L*(i+1)/nc;hc=min(top(a-1e-4)-ya,Ha-.02)
                if hc<.18:continue
                rows=max(1,round(hc/.36));Y=np.linspace(ya+.05,ya+hc-.015,rows+1)
                for j in range(rows):
                    y0_,y1_=Y[j]+.012,Y[j+1]-.012;box(A('cedar'),'cedar',x1+.004,x1+.016,y0_,y1_,b+.014,a-.014)
                    for e,f in((y0_,y0_+.012),(y1_-.012,y1_)):box(A(D),D,x1+.004,x1+.020,e,f,b+.014,a-.014)
                    for e in(b+.014,a-.026):box(A(D),D,x1+.004,x1+.020,y0_,y1_,e,e+.012)
                    if (i+j)%3==2 and y1_-y0_>.25:   # a sliding door in two leaves
                        box(A(D),D,x1+.004,x1+.021,y0_,y1_,(a+b)/2-.008,(a+b)/2+.008)
                        for e in(-.05,.05):spin(A(B),B,[(0,0),(.016,0),(.016,.004),(0,.004)],(x1+.016,(y0_+y1_)/2,(a+b)/2+e),10)
                    else:
                        c=((y0_+y1_)/2,(a+b)/2);K.tube(A(B),B,[(x1+.026,c[0]+.012-.030*sin(v),c[1]+.045*cos(v)) for v in np.linspace(0,pi,9)],.0045,5);box(A(B),B,x1+.015,x1+.019,c[0]-.005,c[0]+.030,c[1]-.058,c[1]+.058)
    elif side=='steel':   # a channel on each side
        mt=T['str']
        for s,x in((-1,x0),(1,x1)):
            xx=x-s*.006;P=[(xx,ya+.0,z1+.03),(xx,pit(z0)-.115,z0)];hh=.23;c=[(xx,pit(z1+.02)-.125,z1+.02),(xx,pit(z0)-.125,z0)];sweep(A(mt),mt,c,hh,.010,(s,0,0),cap=True)
            for e in(-1,1):sweep(A(mt),mt,[(a-s*.028,b+e*hh/2/cos(slo),z) for a,b,z in c],.010,.062,(s,0,0),cap=True)
            for k in range(0,n):spin(A('steel'),'steel',[(0,0),(.009,0),(.009,.004),(0,.007)],(0,0,0),6) if 0 else box(A(mt),mt,min(xx+s*.004,xx+s*.010),max(xx+s*.004,xx+s*.010),yt(k)-tt/2-.010,yt(k)-tt/2+.010,zf(k)-td*.5-.010,zf(k)-td*.5+.010)
    elif side=='logs':
        for x in(x0+.10,x1-.10):K.tube(A('pine'),'pine',[(x,pit(z)-.235,z) for z in np.linspace(z1-.10,z0+.0,5)],.075,10)
    elif side=='mono':
        mb=T['str'];xc=(x0+x1)/2;c=[(xc,pit(z)-.26,z) for z in(z1-.10,z0)];sweep(A(mb),mb,c,.20,.11,(1,0,0),cap=True)
        for k in range(n):T.get('led') and box(A('led'),'led',xa+.03,xb-.03,yt(k)-tt-.006,yt(k)-tt,zf(k)-.045,zf(k)-.030);box(A(mb),mb,xc-.20,xc+.20,yt(k)-tt-.012,yt(k)-tt,zf(k)-td*.80,zf(k)-td*.18);box(A(mb),mb,xc-.05,xc+.05,yt(k)-tt-.13,yt(k)-tt-.01,zf(k)-td*.72,zf(k)-td*.30)
    # a carpet up the middle, held by rods
    if T.get('runner'):
        a,b=('loop#'+c for c in T['runner']);xc=(x0+x1)/2;w=min((x1-x0)*.64,.86)/2;e=.009
        for k in range(n):
            y,z=yt(k),zf(k)
            for mt,p,r in((a,-w,w),(b,-w,-w+.030),(b,w-.030,w),(b,-w+.050,-w+.058),(b,w-.058,w-.050)):
                f=e if mt==a else e+.0012;M_=A(mt);quad(M_,mt,(xc+p,y+f,z+ns),(xc+r,y+f,z+ns),(xc+r,y+f,z-td),(xc+p,y+f,z-td),(0,1,0));quad(M_,mt,(xc+p,y-tt-.004,z+ns+f),(xc+r,y-tt-.004,z+ns+f),(xc+r,y+f,z+ns),(xc+p,y+f,z+ns),(0,.3,.95));quad(M_,mt,(xc+p,y-ri+e,z+f),(xc+r,y-ri+e,z+f),(xc+r,y-tt-.004,z+f),(xc+p,y-tt-.004,z+f),(0,0,1))
            if k:K.tube(A('brass'),'brass',[(xc-w-.035,y-ri+.016,z+.016),(xc+w+.035,y-ri+.016,z+.016)],.0062,6);[ball(A('brass'),'brass',(xc+s*(w+.038),y-ri+.016,z+.016),.0125,6) for s in(-1,1)]
    # railings: along each open side up to where the ceiling is reached, then bars up to it
    H=T.get('H',.86);rm,rp=T['rail'];ur=(Ha-ri-H-.075)/m;top_u=L if q.get('wide') else min(L,ur)   # wide: beside an open shaft no ceiling is in the way
    for s in op:
        x=x1-s*0-.045 if s>0 else x0+.045
        if T['side']=='chest' or mass:x=x
        R=Run(g,q['a'],(x,ya+ri,z1),(0,0,-1),m,L,(s,0,0),H,td,T.get('shoe'));ul=lo*td;u0=ul+.055+.05*(lo>0);T['inf'](R,u0,top_u)
        R.rail(rm,rp,ul-.045*(lo==0),top_u,H);T['post'](A,x,ya+ri*lo,zl+.045*(1 if lo==0 else -1),ri+H-m*.045*(1 if lo==0 else -1))
        if top_u<L-.05:
            f=T.get('fill') or (lambda R,u,a,b:R.bar(FM,u,a,b,.016));fm=next((c for c in(T.get('fm'),) if c),None);FM=fm or('steel' if T['inf'] in(sheets,wires) else 'black' if T['inf'] in(spanish,bombe,whip,deco,secession,quatre,louis,rings,mesh,cables,panel50,plain_iron) or T['post'].__qualname__.startswith(('n_iron','n_pipe')) else rm)
            if T['inf'].__qualname__.startswith('half'):
                zz=[z1-top_u-(L-top_u)*i/6 for i in range(7)];[strip(W0,x+e*.055,e,lambda z:pit(z)-.30,lambda z:max(ya+Ha-.002,pit(z)-.30),zz) for e in(-1,1)]
            else:
                for u in R.slots(top_u,L,.118):
                    h=ya+Ha-(ya+ri+m*u);b=R.base(u)
                    if h-b>.10:R.bar(FM,u,b,h,.012 if T.get('led') else .016)
        elif q.get('ys') or q.get('wide') or Ha>8:T.get('post2',T['post'])(A,x,yb,z0+.02,H-.0)
    for s in(-1,1):   # and a handrail on the wall
        if s in op or not T.get('wall') or (x1-x0)<.8:continue
        x=x0+.065 if s<0 else x1-.065;e=min(L,L);mt=T['wall'];K.tube(A(mt),mt,[(x,pit(z1-.05)+H,z1-.05)]+[(x,pit(z0+.04)+H,z0+.04)],.019,8);[ball(A(mt),mt,(x,pit(z)+H,z),.019,8) for z in(z1-.05,z0+.04)]
        for z in np.linspace(z1-.35,z0+.35,max(2,round(L/1.1))):K.tube(A('brass' if mt!='black' else 'black'),'brass' if mt!='black' else 'black',[(x,pit(z)+H-.018,z),(x,pit(z)+H-.07,z),(x+s*.03,pit(z)+H-.085,z),(x+s*.062,pit(z)+H-.085,z)],.007,5)
    if q.get('ys') or room is None or not q.get('well') or q.get('cov') or not(main or q.get('rail')):return   # cov: the next flight, closed below, stands on this opening
    # round the opening in the floor above
    B_=lambda mt:g(q['b'],mt);a,b,c,d=q['well'];e=.045;p2=T.get('post2',T['post']);H2=.90
    lf=not q.get('sides') and not(q.get('under') and a-room[1]<.3) and a-room[1]>.3;rt=room[2]-b>.3;fz=d+e;run=[]
    xl=a-e if lf else max(a-e,room[1]+.03);xr=b+e if rt else min(b+e,room[2]-.03)
    if lf and not q.get('wide'):run.append(((a-e,yb,c),(0,0,1),d+e-c,(1,0,0)))
    kv=q.get('cover')   # the next flight, closed below, stands on part of the opening
    if rt and not kv and not q.get('wide'):run.append(((b+e,yb,c),(0,0,1),d+e-c,(-1,0,0)))
    if rt and kv and kv[0]-c>.3:run.append(((b+e,yb,c),(0,0,1),kv[0]-c,(-1,0,0)))
    nx=q.get('nx');done=set()   # nx: the next flight, open below, starts here: its foot stays free, and the railing ends at its newel
    if not q.get('under') and room[4]-d>.2 and not(kv and kv[1]>=d):
        for p_,q_ in([(xl,xr)] if not nx else [(xl,nx[0]+.03),(nx[1]-.03,xr)]):
            if q_-p_>.14:run.append(((p_,yb,fz),(1,0,0),q_-p_,(0,0,-1)))
        if nx:done|={(round(v,2),round(fz,2)) for v in(nx[0]+.03,nx[1]-.03)}
    for org,dr,l_,out in run:
        R=Run(g,q['b'],org,dr,0.,l_,out,H2);i=(l_>.3)*.05;T['inf'](R,i,l_-i);R.rail(rm,rp,0,l_,H2)
        for u in(0,l_):
            p=R.w(u,0.);k=(round(p[0],2),round(p[2],2))
            if k in done:continue
            done.add(k);wall=abs(p[0]-room[1])<.05 or abs(p[0]-room[2])<.05
            if not wall:p2(B_,*p,H2)
def gallery(g,st,room,p,q,y,at,al,into,H=.95):   # the railing of an opening high in a tall room, in the style of its stair: from p to q along x (al) or z; into: which way the tall room lies
    if st=='onda':H=1.10   # Brazil asks for 1.10 m
    if st in('hoop','gyre'):H=1.20   # South Korea
    if st in('recre','recrt'):H=1.07   # 42 inches: a building that is open to everybody
    T=STY[st];o=(0,0,float(into)) if al else (float(into),0,0);R=Run(g,room,(p,y,at) if al else (at,y,p),(1,0,0) if al else (0,0,1),0.,q-p,o,H);T['inf'](R,.03,q-p-.03);R.rail(*T['rail'],0,q-p,H)
# which house has which, flight by flight (winding ones not counted)
STY['hanoi']=dict(STY['spanish'],arch=0,tread=('stonef#b9a58e',.030,.022,.010),riser=paint('white#efe7d8'),mass='white#efe7d8',rail=('oak#7a3f26',[(-.032,0),(-.032,.030),(-.020,.045),(.020,.045),(.032,.030),(.032,0)]))
STY['colona']={**STY['cape'],'belly':(W0,W0)}
STY['tower']={k:v for k,v in STY['castle'].items() if k!='runner'}
STY['lagos']={**STY['colon'],'runner':('7a3b2a','d9b25e')}
STY['sydn']={**STY['brown'],'runner':('5b2430','c7a566')}
STY['telav']=dict(tread=('limest#cfc6b4',.035,.022,.006),riser=paint('limest#ddd4c2'),side='mass',mass='white#efe8da',inf=lambda R,a,b:[R.bar('gloss#33463f',u,R.base(u),R.H,.016) for u in R.slots(a,b,.105)],rail=('oak#7a4a2c',ROUND(.027,10)),post=n_iron(.040),wall='gloss#33463f')
USE=dict(haban=['spanish'],singa=['singa'],baire=['baire'],haiti=['colon']*2,lagos=['lagos']*2,telav=['telav']*4,sydn=['sydn']*2,pueb=['spanish']*2,hanoi=['hanoi']*3,djen=['djen'],nasr=['nasr'],andal=['spanish']*2,gyre=['fires']*6,gyrea=['fires']*8,gyreb=['fires']*8,gyrec=['fires']*6,oasis=['oasis']*3,cairo=['cairo'],stak=['stak']*4,marin=['recre'],tokyo=['fires']*5,hoop=['fires']*5,hoopa=['fires']*6,hoopb=['fires']*6,hoopc=['fires']*4,tashk=['tashk','tashk'],persi=['persi']*5,havel=['havel','havel'],himal=['himal','himal'],cape=['cape','plaino'],queen=['cape'],colon=['colon','colon','colona','plaino'],recre=['recre']*4+['fires']*4,libr=['libr']*3+['libri']*5,svalb=['plainw','plainw'],torf=['lodge'],pent=['fires']*2,penta=['fires']*3,pentb=['fires']*3,pentc=['fires']*3,pentd=['fires']*2,cotta=['tudor','plaino'],dacha=['chalet','plaino'],cabo=['tiny'],dome=['seven'],afram=['splt','splt'],tiny=['tiny'],bunkr=['gate'],sailb=['sail'],yach=['yach','yach'],hbot=['hbot'],vic=['vic','plainw'],craft=['craft'],villa=['villa','cave'],lodge=['lodge','lodge'],school=['school','school'],factory=['factory'],barca=['barca']*3,deco=['deco'],greek=['greek'],glas=['glas'],pomo=['pomo'],prair=['prair'],kyoto=['kyoto'],vien=['vien','vien','cave'],brown=['brown','brown','plaino'],sanfr=['vic','plainw','plaino'],riad=['riad'],cargo=['cargo'],tudor=['tudor','tudor'],dutch=['dutch']*3,treeh=['treeh','treeh'],seven=['seven'],castle=['castle','tower'],paris=['paris','paris'],chalet=['chalet'],spanish=['spanish'],finca=['finca'],palaf=['palaf'],swah=['swah'],bauh=['bauh'],eigh=['eigh'],splt=['splt','splt'],sovi=['sovi','sovi'])
def use(h,stairs):
    q=[s for s in stairs if 'cx' not in s and not s.get('own')]
    for s,t in zip(q,USE.get(h,())):s['st']=t
