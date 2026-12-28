"""A geodesic dome home of 1973: one great dome of triangles over a round living room, three smaller ones for sleeping, for guests and for growing things, joined by low cedar links. Our own design; the geometry of the geodesic dome is free for anyone to use."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
import spiral,vault,ringw
OAK=(.52,.37,.23);CRK=(.60,.44,.29);TIL=(.58,.42,.30);STO=(.52,.50,.47);G=0;EXT=14;WOOD='oak';H=2.45;GY=-.45;U=2.8
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
HT=6.25;RC=hypot(HT,.75);RO=RC+.14   # the great dome: half its square, its radius inside and out
EX,EH=12.59,3.3;ER=hypot(EH,.75);WX,WH=-12.19,2.9;WR=hypot(WH,.75);GZ,GH=-13.72,2.6;GR=hypot(GH,.75);ZB=-11.0
def fit(cx,cz,r,low,top,f,turn=0.):   # the dome whose lowest edge meets the wall at that height
    t=np.linspace(0,2*pi,360);b=None
    for ys in np.arange(low-.2,low+1.,.01):
        D=vault.Dome(cx,cz,r,ys,top,f,turn);h=vault.top(D.planes(),cx+r*np.cos(t),cz+r*np.sin(t)).min();e=abs(h-low)+(h<low-.03)
        if b is None or e<b[0]:b=(e,D)
    return b[1]
DM=fit(0,0,RC,2.42,7.0,3,pi/10);DL=fit(EX,0,ER,U+.62,U+3.75,3,pi/10);DW=fit(WX,0,WR,2.34,5.05,3,-pi/2.5);DG=fit(0,GZ,GR,2.24,4.35,3,0)
def star(D,az,el,n=6):   # the triangles that meet in the corner nearest to that direction
    a,e=az*pi/180,el*pi/180;d=np.array([cos(a)*cos(e),sin(e),sin(a)*cos(e)]);C=D.T.reshape(-1,3);k=np.argmax((C-(D.cx,D.yc,D.cz))@d);return [i for i,t in enumerate(D.T) if (np.linalg.norm(t-C[k],axis=1)<.02).any()]
OM=star(DM,0,90)+star(DM,90,42)+star(DM,205,38);OL=star(DL,0,90);OW=star(DW,180,50);OG=list(range(len(DG.T)))
DOMES={0:(DM,OM),3:(DL,OL),7:(DW,OW),13:(DG,OG)}
r2=lambda c,o,w:(c+o-w/2,c+o+w/2)
PLAN=dict(H=H,tx=.09,u0=.73,hdri='je_gray_park',style='dome',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-4,33,26],path=[0,0,13],foot=[0,-2,16.4,9],clip=99.,cliptop=.02,rooms=[
 R('great','Great dome',-HT,HT,-HT,HT,OAK,.15,G,7.0),R('lnke','East link',6.37,9.17,-.85,.85,CRK,-pi/2),R('main','Main bedroom',EX-EH,EX+EH,-EH,EH,CRK,-.6,G,2.5),R('loft','Stargazing loft',EX-EH,EX+EH,-EH,EH,CRK,.4,U,3.75),
 R('dress','Dressing room',6.37,9.17,-3.3,-.97,CRK,.1),R('mbath','Main bathroom',6.37,9.17,.97,3.3,TIL,pi),R('lnkw','West link',-9.17,-6.37,-.85,.85,CRK,pi/2),R('two','Round guest bedroom',WX-WH,WX+WH,-WH,WH,CRK,.5,G,5.05),
 R('closet','Closet',-9.17,-6.37,-2.9,-.97,CRK,.1),R('study','Study',-9.17,-6.37,.97,2.9,CRK,pi),R('hall','Back hall',-1.0,1.0,ZB,-6.37,TIL,0),R('bath','Bathroom',1.12,4.1,ZB,-6.37,TIL,.2),R('mud','Mudroom and laundry stairs',-4.1,-1.12,ZB,-6.37,TIL,.2),
 R('green','Greenhouse dome',-GH,GH,GZ-GH,GZ+GH,STO,.3,G,4.35),
 R('porch','Front deck',-2.1,2.1,6.39,8.7,CRK,.1,G,2.6),R('terr','Bedroom deck',EX-2.3,EX+2.3,3.44,6.1,CRK,.1,G,2.6),R('bporch','Back step',-4.1,-2.15,-12.3,-11.14,CRK,pi,G,2.6),R('sporch','Garden step',-.95,.95,-17.5,-16.46,CRK,pi,G,2.6)],
 win=[(0,2,*r2(0,q*2.62,1.86),.50,2.05,2) for q in(-1,1)]+[(0,2,*r2(0,q*5.02,1.3),.50,2.05,1) for q in(-1,1)]+[(0,w,*r2(0,5.35,.86),.50,2.05,1) for w in(1,3)]+[(0,w,*r2(0,-5.35,.86),1.12,2.05,1) for w in(1,3)]
  +[(2,2,*r2(EX,q*2.25,.86),.55,2.05,1) for q in(-1,1)]+[(2,3,*r2(0,0,1.5),.55,2.05,2),(2,3,*r2(0,2.35,.8),.55,2.05,1),(2,3,*r2(0,-2.35,.8),.55,2.05,1),(2,0,*r2(EX,1.35,.8),.55,2.05,1)]
  +[(4,0,7.4,8.2,1.35,2.1,1),(5,2,7.35,8.25,1.25,2.1,1),(9,2,-8.55,-7.0,.75,2.1,2)]
  +[(7,1,*r2(0,0,1.4),1.32,2.05,2),(7,2,*r2(WX,0,1.3),.70,2.05,2),(7,0,*r2(WX,0,1.1),.90,2.05,1),(7,1,*r2(0,1.95,.74),.55,2.05,1),(7,1,*r2(0,-1.95,.74),.55,2.05,1)]
  +[(11,3,-9.6,-8.7,1.3,2.1,1),(11,0,2.3,3.2,1.3,2.1,1)]
  +[(13,w,*r2(GZ,o,1.06),.72,2.02,1) for w in(1,3) for o in(-1.74,0,1.74)]+[(13,0,*r2(0,o,1.06),.72,2.02,1) for o in(-1.74,1.74)],
 doors=[(0,1,-.62,.62,2.12),(0,6,-.62,.62,2.12),(0,10,-.62,.62,2.12),(0,14,-.5,.5,2.1),(1,2,-.44,.44,2.05),(1,4,7.35,8.2,2.05),(1,5,7.35,8.2,2.05),(6,7,-.44,.44,2.05),(6,8,-8.2,-7.35,2.05),(6,9,-8.2,-7.35,2.05),
  (10,11,-8.35,-7.5,2.05),(10,12,-8.35,-7.5,2.05),(10,13,-.46,.46,2.05),(12,16,-3.02,-2.2,2.05),(2,15,EX-.44,EX+.44,2.05),(13,17,-.44,.44,2.05)],
 out={14:(5,),15:(5,),16:(5,),17:(5,)},bare=[],sky=[],stairs=[spiral.plan(2,3,EX-1.62,-1.50,.86,60.,1,300.,n=13,hr='oak#8a5a34',mt='oak#a9733f',frame='black')],
 round={0:dict(flat=.75),2:dict(flat=.75),3:dict(flat=.75),7:dict(flat=.75),13:dict(flat=.75,cas=.06)},
 vault={k:dict(p=D.planes().tolist(),open=o) for k,(D,o) in DOMES.items()},
 xvault=[(D.cx,D.cz,D.R+.3,y0,D.planes(.17).tolist()) for y0,D in((-1,DM),(U,DL),(-1,DW),(-1,DG))])
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar hall',-4.1,-1.5,ZB,-4.37,STO,0,'plain'),('base','Game room under the dome',-4.25,4.25,-4.25,4.2,CRK,.3,'fin'),('mech','Mechanical room',-1.38,4.1,ZB,-7.75,Bs.CO,.4,'raw'),('laun','Laundry and pantry',-1.38,4.1,-7.63,-4.37,TIL,.3,'plain')],
 [(0,1,-2.95,-2.0,2.05),(0,2,-9.4,-8.5,2.05),(0,3,-6.3,-5.4,2.05)],Bs.below(12,-4.1,-3.10,-10.05,main=1))
RT=2.80;SH_=.17   # the flat roofs of the links; how far the shingles lie outside the ceiling
def planes(PL,wins,doors,tw):
    from shapely.geometry import Polygon,Point
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for r,c,ro,top in((0,(0,0),RO,3.0),(2,(EX,0),ER+.14,U-.05),(7,(WX,0),WR+.14,2.95),(13,(0,GZ),GR+.14,2.85)):
        tw.wall(r,3,GY,-.06);tw.wall(r,0,-.06,top)
    tw.wall(3,0,U-.05,U+1.3)
    xs=lambda R_,z:sqrt(R_*R_-z*z)
    for w,z in((2,3.44),(0,-3.44)):
        for m,a,b in((3,GY,-.06),(0,-.06,RT)):W(w,m,xs(RO,3.44)-.02,EX-xs(ER+.14,3.44)+.02,a,b,z)
    for w,z in((2,3.04),(0,-3.04)):
        for m,a,b in((3,GY,-.06),(0,-.06,RT)):W(w,m,WX+xs(WR+.14,3.04)-.02,-xs(RO,3.04)+.02,a,b,z)
    for m,a,b in((3,GY,-.06),(0,-.06,RT)):
        for w,x in((1,-4.24),(3,4.24)):W(w,m,ZB-.14,-xs(RO,4.24)+.02,a,b,x)
        k=xs(GR+.14,abs(ZB-.14-GZ))-.03;W(0,m,-4.24,-k,a,b,ZB-.14);W(0,m,k,4.24,a,b,ZB-.14)
    def flat(x0,x1,z0,z1,holes):   # a flat roof that ends where it runs into the domes
        P=Polygon([(x0,z0),(x1,z0),(x1,z1),(x0,z1)])
        for c in holes:P=P.difference(Point(c[0],c[1]).buffer(c[2],32))
        P=max(getattr(P,'geoms',[P]),key=lambda q:q.area);q=np.array(P.exterior.coords)[:-1];PL.append((EXT,21,(x0,RT+.02,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),(.4,.4,.4),[],[(a-x0,b-z0) for a,b in q]))
    flat(5.2,12.2,-3.44,3.44,[(0,0,RC-.02),(EX,0,ER+.05)]);flat(-11.8,-5.4,-3.04,3.04,[(0,0,RC-.02),(WX,0,WR-.02)]);flat(-4.24,4.24,ZB-.14,-4.5,[(0,0,RC-.02),(0,GZ,GR-.02)])
    for D,O,eave in((DM,OM,.26),(DL,OL,.24),(DW,OW,.24)):   # the shingled triangles
        V=D.planes(SH_);low=YL[id(D)]
        for k,c in vault.faces(V,vault.ring(D.cx,D.cz,D.R+.14+eave,72)):
            if k in O:continue
            c=vault.cut(c,c[:,1]-low)
            if len(c)<3:continue
            for c in apart(c):
              n=D.n[k];h=np.array([-n[2],0,n[0]]);h=h/np.linalg.norm(h) if np.linalg.norm(h)>.02 else np.array([1.,0,0]);v=np.cross(n,h);v=v if v[1]<=0 else -v;o=c.mean(0);uv=np.stack([(c-o)@h,(c-o)@v],1);m=uv.min(0);uv-=m;o=o+h*m[0]+v*m[1];L=uv.max(0)
              PL.append((EXT,22,tuple(o),tuple(h),tuple(v),float(L[0]),float(L[1]),tuple(n),(.3,.3,.3),[],[tuple(q) for q in uv]))
    for q in(-1,1):s.slope((0,3.46,5.55),(0,0,1),2.95,(q*1.62,-1.22,0),hypot(1.62,1.22),(q*1.22,1.62,0),[(.55,0),(2.95,0),(2.95,hypot(1.62,1.22)),(.75,hypot(1.62,1.22))])   # the pointed hood over the front door
    for w,a,b,at in((2,-2.1,2.1,8.7),(1,6.2,8.7,-2.1),(3,6.2,8.7,2.1),(2,EX-2.3,EX+2.3,6.1),(1,2.6,6.1,EX-2.3),(3,2.6,6.1,EX+2.3),(0,-4.1,-2.15,-12.3),(1,-12.3,ZB-.14,-4.1),(3,-12.3,ZB-.14,-2.15),(0,-.95,.95,-17.5),(1,-17.5,-16.3,-.95),(3,-17.5,-16.3,.95)):W(w,3,a,b,GY,-.02,at)
def apart(c,Y=2.5):   # what stays of a triangle where the flat-roofed links stand under it
    o=[vault.cut(c,c[:,1]-Y)];L=[vault.cut(c,Y-c[:,1])]
    for x0,x1,z0,z1 in((5.2,12.2,-3.44,3.44),(-11.8,-5.4,-3.04,3.04),(-4.24,4.24,ZB-.14,-4.5)):
        M_=[]
        for q in L:
            for i,k,g in((0,x0,1),(0,x1,-1),(2,z0,1),(2,z1,-1)):
                if len(q)<3:break
                M_.append(vault.cut(q,g*(k-q[:,i])));q=vault.cut(q,g*(q[:,i]-k))
        L=M_
    return [q for q in o+L if len(q)>2 and np.linalg.norm(np.cross(q[1:-1]-q[0],q[2:]-q[0]).sum(0))>2e-3]
YL={id(DM):2.22,id(DL):U-.12,id(DW):2.20}   # how low the shingles come down
def rim(D,eave):   # the line where the shingles end: under a circle, but never lower than that
    V=D.planes(SH_);t=np.arange(144)/144*2*pi;o=[]
    for a in t:
        R_=np.linspace(D.R+.05,D.R+.14+eave,40);h=vault.top(V,D.cx+R_*cos(a),D.cz+R_*sin(a));k=np.nonzero(h>=YL[id(D)]-1e-6)[0];k=k[-1] if len(k) else 0;o.append((D.cx+R_[k]*cos(a),h[k],D.cz+R_[k]*sin(a)))
    return np.array(o)
def strut(m,mat,a,b,n,w,h):   # a square bar from a to b, w wide, h deep to either side of the line along n
    a,b,n=(np.asarray(q,float) for q in(a,b,n));d=b-a;L=np.linalg.norm(d)
    if L<.03:return
    d/=L;n=n-d*(n@d);n/=np.linalg.norm(n);s=np.cross(d,n)
    for nn,t,k,g in((n,s,h/2,w/2),(-n,s,h/2,w/2),(s,n,w/2,h/2),(-s,n,w/2,h/2)):
        P=np.array([a+nn*k-t*g,b+nn*k-t*g,b+nn*k+t*g,a+nn*k+t*g]);F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(P[1]-P[0],P[2]-P[0])@nn>0 else F[:,::-1];m.add(mat,P,F,np.zeros((4,2)),N=np.tile(nn,(4,1)))
def trimmed(D,a,b,r):   # the part of a strut that lies within r of the dome's middle
    a,b=np.array(a),np.array(b);d=b-a;c=np.array([D.cx,0,D.cz]);A=d[0]**2+d[2]**2;e=a-c;B=2*(e[0]*d[0]+e[2]*d[2]);C=e[0]**2+e[2]**2-r*r;q=B*B-4*A*C
    if q<=0:return None
    t0,t1=sorted(((-B-sqrt(q))/(2*A),(-B+sqrt(q))/(2*A)));t0,t1=max(0,t0),min(1,t1);return (a+d*t0,a+d*t1) if t1-t0>.02 else None
def frame(m,mat,D,r,off,w,h,hub=None):
    for a,b,n in D.edges():
        q=trimmed(D,a+n*off,b+n*off,r)
        if q:strut(m,mat,q[0],q[1],n,w,h)
    if hub:
        for c in {tuple(p.round(3)) for a,b,_ in D.edges() for p in(a,b)}:
            c=np.array(c);n=c-(D.cx,D.yc,D.cz);n/=np.linalg.norm(n);e=c+n*(off-.02)
            if hypot(e[0]-D.cx,e[2]-D.cz)<r-.1:
                t=np.cross(n,(0,0,1.) if abs(n[2])<.9 else (1.,0,0));t/=np.linalg.norm(t);b_=np.cross(n,t);k=8;P=np.array([e-n*(h/2+.012)+(t*cos(2*pi*i/k)+b_*sin(2*pi*i/k))*hub for i in range(k)]+[e-n*(h/2+.012)]);F=np.array([[8,i,(i+1)%k] for i in range(k)]);F=F if np.cross(P[1]-P[0],P[8]-P[0])@-n>0 and np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]])@-n>0 else F[:,::-1];m.add('black',P,F,np.zeros((9,2)),N=np.tile(-n,(9,1)))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='ext';CD='cedar';BL='black'
    for D,O,mat,eave in((DM,OM,ST,.26),(DL,OL,ST,.24),(DW,OW,ST,.24)):
        r=D.R+.14+eave;V=D.planes(SH_);m=g(EXT,mat) if mat!='ext' else t.m
        for a,b,n in D.edges():
            q=trimmed(D,a+n*(SH_+.008),b+n*(SH_+.008),r-.01)
            if q:
                p,q=q;lo_=YL[id(D)]+.01
                if max(p[1],q[1])<=lo_:continue
                if p[1]<lo_:p=p+(q-p)*(lo_-p[1])/(q[1]-p[1])
                if q[1]<lo_:q=q+(p-q)*(lo_-q[1])/(p[1]-q[1])
                strut(m,mat,p,q,n,.085,.030)
        Q=rim(D,eave)
        for i in range(144):p,q=Q[i]-(0,.03,0),Q[(i+1)%144]-(0,.03,0);o=(p+q)/2-(D.cx,(p[1]+q[1])/2,D.cz);strut(m,mat,p,q,o,.09,.03)   # the edge of the eaves
        for k in O:   # glass triangles, with a frame through the thickness of the roof
            c=D.T[k];n=D.n[k];o=c+n*(SH_+.012);glass.append(('q',[tuple(o[0]),tuple(o[1]),tuple(o[2]),tuple(o[2])]))
            for i in range(3):
                a,b=c[i],c[(i+1)%3];s_=np.cross(b-a,n);s_/=np.linalg.norm(s_);s_=s_ if s_@(c.mean(0)-a)>0 else -s_;P=np.array([a-n*.01,b-n*.01,b+n*(SH_+.01),a+n*(SH_+.01)])+s_*.012;F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(P[1]-P[0],P[2]-P[0])@s_>0 else F[:,::-1];g((3 if D is DL else 0 if D is DM else 7,4),'white').add('white',P,F,np.zeros((4,2)),N=np.tile(s_,(4,1)))
    r=GR+.14;m=g(EXT,'white')   # the greenhouse: glass all over, thin white bars
    frame(m,'white',DG,r,.05,.045,.05)
    for k,c in vault.faces(DG.planes(.035),vault.ring(0,GZ,r,48)):
        c=np.array([p for i,p in enumerate(c) if np.linalg.norm(p-c[i-1])>.03]);n=DG.n[k]
        if len(c)<3:continue
        c=c if vault.newell(c)@n>0 else c[::-1]
        for i in range(1,len(c)-1,2):q=[c[0],c[i],c[i+1],c[min(i+2,len(c)-1)]];glass.append(('q',[tuple(p) for p in q]))
    Rr=vault.ring(0,GZ,r,48);h=vault.top(DG.planes(.05),Rr[:,0],Rr[:,1])
    for i in range(48):j=(i+1)%48;p=np.array([Rr[i,0],h[i],Rr[i,1]]);q=np.array([Rr[j,0],h[j],Rr[j,1]]);strut(m,'white',p,q,(p+q)/2-(0,(p[1]+q[1])/2,GZ),.07,.05)
    for r,ws,HF,C in((0,(1,2,3),HT,(0,0)),(2,(0,2,3),EH,(EX,0)),(7,(0,1,2),WH,(WX,0)),(13,(0,1,3),GH,(0,GZ))):   # the windows of the round walls
        for w in ws:
            T_=Trim(g,(EXT,100+10*r+w),GY);b_=T_.bar;mt='white' if r==13 else ST
            for q,k,a,b,lo,hi,_ in PLAN['win']:
                if (q,k)!=(r,w):continue
                at=(C[1]-HF-.14,C[0]-HF-.14,C[1]+HF+.14,C[0]+HF+.14)[w];c=(a+b)/2;W=b-a;m=(lo+hi)/2;H_=hi-lo;gl=[];T_.sash(gl,w,a,b,lo,hi,at);glass.append(('r',r,*gl[0]))
                b_(w,c,lo-.045,at,.03,W+.20,.07,.10,mt);b_(w,c,hi+.05,at,.016,W+.20,.10,.05,mt);[b_(w,q_,m,at,.016,.09,H_,.045,mt) for q_ in(a-.045,b+.045)];W>1.2 and b_(w,c,m,at,-.065,.05,H_,.05,mt)
                for q_,l,h_ in((a+.006,.012,H_),(b-.006,.012,H_),(c,W,.012)):[b_(w,q_,yy,at,-.07,l,h_,.14,mt) for yy in((m,) if h_==H_ else (lo+.006,hi-.006))]
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H_=hi-lo;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,lo-.045,at,.03,W+.20,.07,.10);bar(w,c,hi+.05,at,.016,W+.20,.10,.05);[bar(w,q,m,at,.016,.09,H_,.045) for q in(a-.045,b+.045)];W>1.2 and bar(w,c,m,at,-.065,.05,H_,.05)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;[bar(w,q,(lo+hi)/2,at,.018,.10,hi-lo,.05) for q in(a-.05,b+.05)];bar(w,c,hi+.05,at,.018,b-a+.22,.10,.05)
    xs=lambda R_,z:sqrt(R_*R_-z*z)   # boards round the flat roofs
    for z,q in((3.44,1),(-3.44,-1)):a,b=xs(RO,3.44)-.1,EX-xs(ER+.14,3.44)+.1;B(b-a,.30,.05,((a+b)/2,RT-.03,z+q*.03));B(b-a,.04,.12,((a+b)/2,RT+.13,z+q*.02))
    for z,q in((3.04,1),(-3.04,-1)):a,b=WX+xs(WR+.14,3.04)-.1,-xs(RO,3.04)+.1;B(b-a,.30,.05,((a+b)/2,RT-.03,z+q*.03));B(b-a,.04,.12,((a+b)/2,RT+.13,z+q*.02))
    a,b=ZB-.14,-xs(RO,4.24)+.1
    for q in(-1,1):B(.05,.30,b-a,(q*4.27,RT-.03,(a+b)/2));B(.12,.04,b-a+.05,(q*4.26,RT+.13,(a+b)/2))
    k=xs(GR+.14,abs(ZB-.14-GZ))-.05
    for q in(-1,1):B(4.24-k,.30,.05,(q*(4.24+k)/2,RT-.03,ZB-.17));B(4.24-k+.06,.04,.12,(q*(4.24+k)/2,RT+.13,ZB-.16))
    # decks, their steps and rails
    def rail(P):
        for (x0,z0),(x1,z1) in zip(P,P[1:]):
            L=hypot(x1-x0,z1-z0);al=abs(x1-x0)>abs(z1-z0);n=max(1,round(L/1.25))
            for i in range(n+1):f=i/n;B(.075,1.02,.075,(x0+(x1-x0)*f,.51,z0+(z1-z0)*f),CD)
            for y,h_ in((1.03,.045),(.12,.05)):B(*((L+.08,h_,.09) if al else (.09,h_,L+.08)),((x0+x1)/2,y,(z0+z1)/2),CD)
            for i in range(1,round(L/.11)):f=i/round(L/.11);B(.022,.86,.022,(x0+(x1-x0)*f,.575,z0+(z1-z0)*f),BL)
    rail([(-1.0,8.62),(-2.02,8.62),(-2.02,6.55)]);rail([(1.0,8.62),(2.02,8.62),(2.02,6.55)]);rail([(EX-.8,6.02),(EX-2.22,6.02),(EX-2.22,3.62)]);rail([(EX+.8,6.02),(EX+2.22,6.02),(EX+2.22,3.62)]);rail([(-4.02,-11.25),(-4.02,-12.22),(-3.45,-12.22)])
    for x0,x1,z,q in((-.95,.95,8.7,1),(EX-.75,EX+.75,6.1,1),(-3.35,-2.45,-12.3,-1),(-.8,.8,-17.5,-1)):t.steps(x0,x1,z,q,2,CD)
    for x0,x1,z0,z1 in((-2.1,2.1,6.4,8.7),(EX-2.3,EX+2.3,3.45,6.1),(-4.1,-2.15,-12.3,-11.15),(-.95,.95,-17.5,-16.4)):
        zf=z1 if z1>0 else z0;B(x1-x0+.06,.10,.045,((x0+x1)/2,-.055,zf+(.02 if z1>0 else -.02)),CD);[B(.045,.10,z1-z0,(x,-.055,(z0+z1)/2),CD) for x in(x0-.02,x1+.02)]
    # the hood over the front door: a frame of cedar and a triangle of glass
    A,Z=np.array([0,3.40,8.38]),8.38
    for q in(-1,1):strut(g(EXT,CD),CD,(0,3.36,Z),(q*1.52,2.215,Z),(q*.6,.8,0),.10,.14);B(.12,2.24,.12,(q*1.42,1.12,Z),CD)
    B(2.9,.12,.10,(0,2.22,Z),CD);strut(g(EXT,CD),CD,(0,3.32,6.19),(0,3.32,8.42),(0,1,0),.09,.14)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    OC='oak#b98550'
    frame(g((0,4),OC),OC,DM,RC-.01,-.045,.075,.09,.13);frame(g((3,4),OC),OC,DL,ER-.01,-.035,.06,.07,.10);frame(g((7,4),OC),OC,DW,WR-.01,-.035,.06,.07,.10);frame(g((13,4),'white'),'white',DG,GR-.01,-.02,.04,.05)
    for r,D,off in((0,DM,-.02),(3,DL,-.02),(7,DW,-.02)):   # a band of oak where the wall ends and the triangles begin
        import sys;SD=getattr(sys.modules['__main__'],'SDW',{});c=np.array([D.cx,D.cz])   # along the wall as it really runs: flat behind the windows
        P=np.vstack([SD[r,k].Q[:,1:3] for k in range(4)]) if (r,0) in SD else vault.ring(D.cx,D.cz,D.R,72);P=P[np.argsort(np.arctan2(P[:,1]-c[1],P[:,0]-c[0]))];P=P[np.linalg.norm(P-np.roll(P,1,0),axis=1)>.01];h=vault.top(D.planes(),P[:,0],P[:,1]);Q=c+(P-c)*(1-.045/D.R)
        for i in range(len(P)):
            j=(i+1)%len(P)
            if hypot(*(Q[j]-Q[i]))>.02:strut(g((r,4),OC),OC,(Q[i,0],h[i]-.05,Q[i,1]),(Q[j,0],h[j]-.05,Q[j,1]),(0,1,0),.075,.11)
REG=dict(n='Geodesic dome',model='Geodesic dome home',style='Geodesic dome',look=0,after='bunkr',heat="one(('regis',None))",tp="[('bt_porc','#f4efe4')]",ent=['porch',0,8.2,0],
 note='A geodesic dome is a ball made of triangles. Triangles cannot be pushed out of shape, so the shell holds itself up without a single post inside. In the 1970s many people built such homes from kits. They soon learned that round walls are lovely, and that ordinary furniture was made for corners.',
 hs=dict(sky='sky2',yr=1973,sz='Large',r0=0,d='One great dome of triangles over a round living room, with cedar links to three smaller domes: a bedroom with a stargazing loft, a guest room, and a greenhouse made all of glass. A game room below.',f='L'),
 lot="""n='Geodesic dome',D=17.6,gy=.45,dx=8.6,px=0,front=(0,9.4),drive=(4.0,1.55),ground='meadow',yard='dome',lab=9.4,letter='mblack',
  body=[(-15.3,-6,-3.0,3.0),(6,16.1,-3.4,3.4),(-6.4,6.4,-2.6,2.6),(-4.6,4.6,-4.6,4.6),(-2.6,2.6,-6.4,6.4),(-4.24,4.24,-11.14,-5),(-2.6,2.6,-16.4,-11)],flat=[(-2.1,2.1,6.3,8.7),(10.29,14.89,3.3,6.1),(-4.1,-2.15,-12.3,-11.0),(-.95,.95,-17.5,-16.2)],
  step=[(-.95,.95,8.7,9.3,-.02,-.45),(11.84,13.34,6.1,6.7,-.02,-.45),(-3.35,-2.45,-12.9,-12.3,-.45,-.02),(-.8,.8,-18.1,-17.5,-.45,-.02)],
  low=[],path=[(0,10.4),(0,9.6),(0,8.6)],back=[(-2.9,-14.4),(-2.9,-13.2),(-2.7,-11.0)],wstep=[(-1.0,1.0,8.6,11.2)],edge=[(-2.1,2.1,6.2,8.7),(-2.67,2.67,-6.45,6.45),(-4.56,4.56,-4.56,4.56),(-6.45,6.45,-2.67,2.67),(-10.2,10.2,-3.05,3.05),(6,10.2,-3.44,3.44),(-13.35,-11.03,-3.1,3.1),(-14.4,-9.98,-2.2,2.2),(-15.33,-9.05,-1.1,1.1),(11.0,14.2,-3.6,3.6),(10.0,15.2,-2.55,2.55),(9,16.2,-1.35,1.35),(10.29,14.89,3.3,6.1),(-4.24,4.24,-11.14,-4.4),(-1.05,1.05,-16.5,-11),(-2.0,2.0,-15.72,-11.0),(-2.78,2.78,-14.8,-11),(-4.1,-2.15,-12.3,-11.1),(-.95,.95,-17.5,-16.4)],
  lamps=[(-.95,6.7,1.95,.6)],park=[('car_wagon',8.6,7.1,'#c98a3c',0,.0)]""",
 yard="[]")
