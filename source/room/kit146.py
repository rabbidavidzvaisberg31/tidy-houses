"""Furniture and things for a town house in the Brazilian manner in Lagos, about 1895, with a cloth shop and a sewing workroom: turned dark wood and woven cane, bolts of printed cotton, a netted bed, rice and fried plantain. Our own designs; the prints on the cloth are our own shapes, nothing is copied and nothing carries writing."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K146=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
_v=open(__file__.replace('kit2.py','kit144.py')).read();exec(_v[_v.index('def f_('):_v.index('_b0=bowl')]);_b0=bowl
_v=open(__file__.replace('kit2.py','kit118.py')).read();exec(_v[_v.index('def bowl('):_v.index('def cnpan(')]);_sb=bowl;bowl=_b0
WA=(.34,.17,.085);WD=(.20,.10,.055);WL=(.46,.26,.13);WJ=(.40,.215,.105);IN=(.56,.42,.27);CR=(.88,.85,.77);SN=(.045,.05,.05);BZ=(.66,.46,.15);IR=(.06,.065,.065);CA=(.70,.53,.31);PL=(.80,.56,.25)
IG=(.045,.075,.20);RD=(.50,.07,.045);OC=(.80,.50,.09);GN=(.05,.27,.17);TQ=(.05,.36,.38);PK=(.72,.20,.28);OR=(.78,.24,.05)
def lvs(m,P,D,N,l,w,C):leaf_(m,[np.array(p,float) for p in P],[np.array(d,float) for d in D],[np.array(q,float) for q in N],l,w,[C]*len(P))
def turn(m,x,z,y0,y1,r=.022,C=WA,sq=0,mat='oak'):   # a turned leg or post: a ball foot, rings, a slim vase; sq: a square block at the top
    h=y1-y0;t=sq or 0;k=h-t;L(m,mat,[(0,0),(r*.8,0),(r*1.15,k*.03),(r*.7,k*.07),(r*.9,k*.09),(r*.55,k*.13),(r*1.05,k*.55),(r*1.15,k*.66),(r*.6,k*.76),(r*1.2,k*.80),(r*.6,k*.84),(r*1.0,k*.90),(r*.8,k),(0,k)],(x,y0,z),C,18)
    if t:b_(m,mat,r*2.3,t,r*2.3,x,y1-t/2,z,C,.004)
def cane(m,w,h,x,y,z,ax=1,C=CA,p=.030):   # woven cane: an open net of thin strips, both ways and aslant. ax 1 stands facing z, 0 lies flat
    def q(u,v,a,l,k):
        o=M();b_(o,'rattan',l,.0042,.0026,0,0,k,C,0);e=M();e.merge(o,(u,v,0),0,1,0,a);m.merge(e,(x,y,z),0,1,0 if ax else -pi/2)
    for i in range(1,round(w/p)):q(-w/2+p*i,0,pi/2,h,0)
    for i in range(1,round(h/p)):q(0,-h/2+p*i,0,w,.0016)
    for s in(-1,1):
        for i in range(1,round((w+h)/(p*1.5))):   # aslant, cut at the frame
            c=-(w+h)/2+p*1.5*i;u0=max(-w/2,c-h/2);u1=min(w/2,c+h/2)
            if u1-u0>.02:q(s*(u0+u1)/2,(u0+u1)/2-c,s*pi/4,(u1-u0)*sqrt(2),.0032*s)
def dor(m,w,h,x,y,z,s,op,C=WA,gl=0,ang=1.8,t=.022,mat='oak',D=None,mir=0):   # a framed door with a raised field (or glass); s: the side of its hinge, x the hinge, y the lower edge
    d=M();c=-s*w/2;e=.055;D=D or tuple(np.array(C)*1.18)
    for q in(-1,1):b_(d,mat,e,h,t,c+q*(w/2-e/2),h/2,0,C,.004);b_(d,mat,w-2*e+.002,e,t,c,h/2+q*(h/2-e/2),0,C,.004)
    if gl:b_(d,'clear',w-2*e+.01,h-2*e+.01,.004,c,h/2,0,(.9,.95,.94),0);b_(d,mat,.018,h-2*e,.014,c,h/2,0,C,0);[b_(d,mat,w-2*e,.018,.014,c,e+(h-2*e)*k/3,0,C,0) for k in(1,2)] if h>.5 else None
    elif mir:b_(d,'mirror',w-2*e+.004,h-2*e+.004,.006,c,h/2,0,(1,1,1),0);b_(d,mat,w-2*e,h-2*e,.004,c,h/2,-.008,C,0)
    else:f_(d,mat,w-2*e+.004,h-2*e+.004,.010,c,h/2,-.002,C);f_(d,mat,w-2*e-.05,h-2*e-.05,.016,c,h/2,.001,D)
    k=-s*(w-.028);S(d,'brass',.011,(k,h*(.75 if y<.5 else .35),t/2+.014),BZ,1,10);b_(d,'brass',.018,.05,.003,k,h*(.75 if y<.5 else .35),t/2+.002,BZ,0);m.merge(d,(x,y,z),s*ang if op else 0)
def drw(m,w,h,x,y,z,out=0,C=WA,dp=.34,mat='oak',n=2):   # a drawer with a raised field and brass pulls
    D=tuple(np.array(C)*1.18);b_(m,mat,w,h,.020,x,y,z+out,C,.004);f_(m,mat,w-.05,h-.05,.008,x,y,z+out+.012,D)
    for q in((-1,1) if n==2 else(0,)):S(m,'brass',.011,(x+q*w*.27,y,z+out+.028),BZ,1,10);cy(m,'brass',.004,.016,(x+q*w*.27,y-.0,z+out+.018),BZ,8) if 0 else None
    if out:
        for q in(-1,1):f_(m,mat,.012,h-.04,dp,x+q*(w/2-.02),y,z+out-dp/2-.01,IN)
        f_(m,mat,w-.04,.010,dp,x,y-h/2+.025,z+out-dp/2-.01,IN)
def top(m,W,D,y,C=WA,t=.028):b_(m,'oak',W,t,D,0,y-t/2,0,C,.009);b_(m,'oak',W-.03,.014,D-.03,0,y-t-.006,0,WD,.003)
# ---- printed cotton: flat shapes laid on a ground
GR=[(IG,CR,OC),(OC,RD,IG),(TQ,CR,OR),(RD,CR,OC),(GN,OC,CR),(CR,IG,OR),(PK,CR,IG),(OR,IG,CR)]   # ground, first and second color
def motif(k,u,v,c):   # a list of (polygon, color index) round (u,v) for a square of side c
    cir=lambda r,n=14,a=0,x=0,y=0:[(x+r*cos(a+2*pi*i/n),y+r*sin(a+2*pi*i/n)) for i in range(n)];P=[];s=c/2
    if k==0:P=[(cir(s*.78),1),(cir(s*.58),0),(cir(s*.36),2),(cir(s*.15),0)]+[(cir(s*.07,8,0,s*.68*cos(a),s*.68*sin(a)),0) for a in np.arange(10)*pi/5]
    elif k==1:P=[([(x0*s,-.9*s+j*.6*s),(x0*s+.5*s,-.6*s+j*.6*s),(x0*s+.5*s,-.42*s+j*.6*s),(x0*s,-.72*s+j*.6*s)] if (i%2)==0 else [(x0*s,-.6*s+j*.6*s),(x0*s+.5*s,-.9*s+j*.6*s),(x0*s+.5*s,-.72*s+j*.6*s),(x0*s,-.42*s+j*.6*s)],1+j%2) for j in range(3) for i,x0 in enumerate((-1,-.5,0,.5))]
    elif k==2:   # a fan of leaves
        for q in range(5):
            a=pi/2+(q-2)*.52;l=s*1.35;n_=(-sin(a),cos(a));o=(0,-.72*s);P.append(([(o[0]+cos(a)*l*t+n_[0]*w_*s,o[1]+sin(a)*l*t+n_[1]*w_*s) for t,w_ in((.14,0),(.45,-.13),(.78,-.12),(1,0),(.78,.12),(.45,.13))],1+q%2))
        P.append((cir(s*.16,10,0,0,-.72*s),2))
    elif k==3:P=[(cir(s*.82,4),1),(cir(s*.60,4),0),(cir(s*.38,4),2)]+[(cir(s*.16,4,0,x*s*.86,y*s*.86),2) for x in(-1,1) for y in(-1,1)]
    else:P=[([(cos(a)*s*.16-sin(a)*w_*s+.0,sin(a)*s*.16+cos(a)*w_*s) if 0 else (cos(a)*s*t-sin(a)*w_*s,sin(a)*s*t+cos(a)*w_*s) for t,w_ in((.18,0),(.45,-.17),(.80,-.12),(.90,0),(.80,.12),(.45,.17))],1) for a in np.arange(7)*2*pi/7]+[(cir(s*.20),2)]
    return [([(u+x,v+y) for x,y in p],q) for p,q in P]
def prnt(m,pt,W,H,k,g,c=.16,up=1):   # the pattern on a sheet: pt(u,v,lift) gives the place in space
    C=GR[g%len(GR)];nx,ny=max(1,round(W/c)),max(1,round(H/c));cx,cy_=W/nx,H/ny
    for i in range(nx):
        for j in range(ny):
            for q,(p,ci) in enumerate(motif(k%5,-W/2+cx*(i+.5),-H/2+cy_*(j+.5),min(cx,cy_))):
                p=[(min(max(a,-W/2),W/2),min(max(b,-H/2),H/2)) for a,b in p];V=np.array([pt(a,b,.0012+.0005*q) for a,b in p]);n=len(p);F=np.array([(0,t,t+1) for t in range(1,n-1)]);F=F if up else F[:,::-1];m.add('linen',V,F,np.array(p),np.tile(C[ci],(n,1)))
def sheet(m,pt,W,H,k,g,c=.16,nu=10,nv=10,two=0):   # a cloth: ground and pattern
    C=GR[g%len(GR)][0];U=[(-W/2+W*i/nu,-H/2+H*j/nv) for j in range(nv+1) for i in range(nu+1)];F=[f for j in range(nv) for i in range(nu) for f in((j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1),(j*(nu+1)+i,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i))]
    V=np.array([pt(u,v,0) for u,v in U]);F=np.array(F);m.add('linen',V,F,np.array(U),np.tile(C,(len(U),1)))
    if two:m.add('linen',V-0.0,F[:,::-1],np.array(U),np.tile(np.array(C)*.8,(len(U),1)))
    prnt(m,pt,W,H,k,g,c)
def fold(m,x,y,z,k,g,W=.30,D=.24,h=.034,ry=0,bare=0):   # folded cloth: a soft pad, the pattern on top and on the rounded fold in front
    o=M();b_(o,'linen',W,h,D,0,h/2,0,GR[g%len(GR)][0],h*.28) if bare else BW(o,'linen',W,h,D,(0,h/2,0),GR[g%len(GR)][0],r=h*.45,seg=1,puff=.001);bare or prnt(o,lambda u,v,l:(u,h+.0015+l,-v),W-.03,D-.03,k,g,.075);prnt(o,lambda u,v,l:(u,h/2+v,D/2+.001+l),W-.03,h*.5,1 if h<.05 else k,g,.02) if 0 else None
    for q in(.3,.7):b_(o,'linen',W-.012,.0016,.004,0,h*q,D/2-.0005,tuple(np.array(GR[g%len(GR)][0])*.55),0)
    m.merge(o,(x,y,z),ry)
def bolt(m,x,y,z,k,g,l=.62,r=.050,ax=0,lean=0):   # a roll of cloth on a board; ax 0 lies along x, 1 stands up, 2 lies along z with its end to the front
    o=M();C=GR[g%len(GR)];cy(o,'linen',r,l,(0,0,0),C[0],10 if lean else 22);P_=(lambda u,v,e:((r+e)*sin(u/r),l/2+v,(r+e)*cos(u/r)))
    if not lean:prnt(o,P_,2*pi*r*.999,l-.02,k,g,.095)
    for e in((l,) if lean else(0,l)):
        for q in((.66,) if lean else(.80,.55,.30)):ring(o,'linen',r*q,.0022,(0,e,0),tuple(np.array(C[1])*.8+.05),10 if lean else 20,0,3)
    for e in(-.004,l-.002):cy(o,'paint',r*.24,.006,(0,e,0),(.72,.58,.38),12)
    T_={0:((x-l/2,y,z),0,0,-pi/2),1:((x,y,z),0,0,0),2:((x,y,z-l/2),0,pi/2,0)}[ax];m.merge(o,T_[0],T_[1],1,T_[2],T_[3])
# ---- seats
def chr_(arm=0,W=.46):   # a cane-seated chair with a bent back
    m=M();D=.44;H=.455;a_=.20;bk=lambda y:-D/2-.11*max(0,y-H)
    for s in(-1,1):
        T(m,'oak',[(s*(W/2-.02),0,-D/2-.05),(s*(W/2-.02),.25,-D/2-.005),(s*(W/2-.02),H,-D/2),(s*(W/2-.03),.80,bk(.80)),(s*(W/2-.06),.96,bk(.96))],.016,10,WA);turn(m,s*(W/2-.01),D/2-.02,0,H-.01,.019,WA,.06)
        rod(m,'oak',(s*(W/2-.012),.17,-D/2-.01),(s*(W/2-.012),.17,D/2-.02),.009,WA,8)
    rod(m,'oak',(-W/2+.01,.20,D/2-.02),(W/2-.01,.20,D/2-.02),.010,WA,8);rod(m,'oak',(-W/2+.01,.27,-D/2),(W/2-.01,.27,-D/2),.009,WA,8)
    for s in(-1,1):b_(m,'oak',.050,.030,D+.01,s*(W/2-.018),H,0,WA,.008);b_(m,'oak',W-.08,.030,.050,0,H,s*(D/2-.018),WA,.008)
    cane(m,W-.09,D-.085,0,H+.006,0,0)
    T(m,'oak',[(-W/2+.055,.945,bk(.945)),(-W*.25,.985,bk(.98)),(0,1.00,bk(1.0)),(W*.25,.985,bk(.98)),(W/2-.055,.945,bk(.945))],.017,10,WA);rod(m,'oak',(-W/2+.03,.60,bk(.60)),(W/2-.03,.60,bk(.60)),.012,WA,9)
    o=M();w=W-.13;rw=.27;[T(o,'oak',[(s*w/2,-rw/2,0),(s*w/2,rw/2,0)],.009,8,WA) for s in(-1,1)];cane(o,w,rw+.02,0,0,0,1);m.merge(o,(0,.77,bk(.77)),0,1,-.11)
    if arm:
        for s in(-1,1):T(m,'oak',[(s*(W/2-.02),.70,bk(.70)),(s*(W/2+.03),.69,-.06),(s*(W/2+.035),.68,.10),(s*(W/2+.01),.66,.19),(s*(W/2+.01),.62,.20)],.016,10,WA);turn(m,s*(W/2+.012),.13,H,.68,.014,WA)
    return m
def sofa(n=3):   # a long cane settee: a back of three round-cornered frames, curved arms, loose cushions
    m=M();W=[.66,0,1.62][n-1] if n!=3 else 1.66;D=.60;H=.40;bk=lambda y:-D/2+.02-.16*max(0,y-H);k=n if n>1 else 1;cw=(W-.06)/k
    for i in range(k+1):x=-W/2+.03+cw*i;turn(m,x,D/2-.035,0,H,.024,WA,.07);T(m,'oak',[(x,0,-D/2-.05),(x,.2,-D/2+.01),(x,H,-D/2+.02),(x,.92,bk(.92))],.019,10,WA)
    for z in(-D/2+.03,D/2-.03):b_(m,'oak',W,.065,.045,0,H-.02,z,WA,.010)
    for s in(-1,1):b_(m,'oak',.045,.065,D-.05,s*(W/2-.022),H-.02,0,WA,.010)
    carve_=[S(m,'oak',.017,(-W/2+.10+.06*i,H-.02,D/2-.006),WL,.8,8) for i in range(int((W-.14)/.06))];f_(m,'oak',W-.06,.012,D-.08,0,H-.01,0,WD)
    for i in range(k):
        x=-W/2+.03+cw*(i+.5);o=M();w=cw-.06;h=.40;P=[(-w/2,-h/2),(-w/2,h*.30),(-w*.36,h*.46),(0,h*.52),(w*.36,h*.46),(w/2,h*.30),(w/2,-h/2),(-w/2,-h/2)];[rod(o,'oak',(*P[j],0),(*P[j+1],0),.014,WA,8) for j in range(7)];[S(o,'oak',.0142,(*p,0),WA,1,8) for p in P];cane(o,w,h*.86,0,-h*.04,0,1);lvs(o,[(0,h*.52,.012),(0,h*.52,.012),(0,h*.52,.012)],[(-.8,.5,0),(.8,.5,0),(0,1,0)],[(0,0,1)]*3,.075,.034,WL);m.merge(o,(x,.70,bk(.70)+.004),0,1,-.16)
        o=M();BW(o,'linen',cw-.03,.085,D-.09,(0,.0425,0),(1,1,1),r=.030,seg=1,puff=.014);m.merge(o,(x,H-.004,.02))
    T(m,'oak',[(-W/2+.03,.93,bk(.93)),(0,.95,bk(.95)),(W/2-.03,.93,bk(.93))],.020,10,WA)
    for s in(-1,1):x=s*(W/2-.03);T(m,'oak',[(x,.64,bk(.64)),(x+s*.02,.65,0),(x+s*.02,.635,.20),(x+s*.01,.60,.285),(x+s*.01,.555,.295),(x+s*.01,.535,.265)],.019,10,WA);turn(m,x+s*.005,.20,H,.625,.016,WA)
    for s in(-1,1) if n>1 else(1,):o=M();k_=0 if s<0 else 4;BW(o,'linen',.38,.11,.38,(0,0,0),GR[0 if s<0 else 1][0],r=.05,puff=.035);prnt(o,lambda u,v,l:(u,.066+.032*(1-(u/.19)**2)*(1-(v/.19)**2)+l,-v),.26,.26,k_,0 if s<0 else 1,.13);m.merge(o,(s*(W/2-.27) if n>1 else 0,.66,-.13),0,1,pi/2-.28,0)
    return m
def stool():   # a workroom stool with a worn round seat
    m=M();cy(m,'oak',.17,.032,(0,.44,0),WL,32);ring(m,'oak',.168,.006,(0,.456,0),WA,32,0,6)
    for k in range(4):a=pi/4+k*pi/2;T(m,'oak',[(.19*cos(a),0,.19*sin(a)),(.15*cos(a),.22,.15*sin(a)),(.11*cos(a),.44,.11*sin(a))],.015,9,WA);b=a+pi/2;rod(m,'oak',(.165*cos(a),.15,.165*sin(a)),(.165*cos(b),.15,.165*sin(b)),.008,WA,7)
    return m
def rock():   # a rocking chair of bent wood and cane
    m=M();W=.54
    for s in(-1,1):
        x=s*W/2;T(m,'oak',[(x,.05+.11*((z-.02)/.52)**2,z) for z in np.linspace(-.54,.50,15)],.017,10,WA)
        T(m,'oak',[(x,.075,.28),(x,.30,.27),(x,.42,.22),(x,.43,0),(x,.43,-.22),(x,.62,-.30),(x,.90,-.40),(x*.90,1.06,-.45)],.016,10,WA);T(m,'oak',[(x,.065,-.20),(x,.25,-.20),(x,.43,-.20)],.015,9,WA);T(m,'oak',[(x,.64,-.30),(x+s*.03,.66,-.10),(x+s*.03,.65,.14),(x,.58,.24),(x,.43,.20)],.015,10,WA)
        T(m,'oak',[(x,.43-.13*(1-cos(a)),-.02+.13*sin(a)) for a in np.linspace(0,2*pi,17)],.008,7,WA)
    for y,z in((.43,.215),(.43,-.215),(1.06,-.45),(.50,-.255),(.16,.276)):rod(m,'oak',(-W/2*(.9 if y>1 else 1),y,z),(W/2*(.9 if y>1 else 1),y,z),.014,WA,9)
    cane(m,W-.03,.41,0,.435,0,0);o=M();cane(o,W-.07,.58,0,0,0,1);m.merge(o,(0,.78,-.355),0,1,-.355);o=M();BW(o,'linen',W-.06,.06,.40,(0,.03,0),(1,1,1),r=.024,puff=.010);m.merge(o,(0,.440,.01));return m
# ---- tables
def parl():   # an oval parlor table on a turned column and three curled feet
    m=M();h=.73;n=44;P=[(.50*cos(2*pi*i/n),.34*sin(2*pi*i/n)) for i in range(n)]
    for k,y0,y1 in((1,h-.026,h),(.95,h-.046,h-.026)):
        V=np.array([(x*k,y,z*k) for y in(y0,y1) for x,z in P]+[(0,y0,0),(0,y1,0)]);F=[f for i in range(n) for f in((i,n+i,(i+1)%n),((i+1)%n,n+i,n+(i+1)%n),(2*n+1,n+(i+1)%n,n+i),(2*n,i,(i+1)%n))];m.add('oak',V,np.array(F),V[:,[0,2]],np.tile(WA if k==1 else WD,(len(V),1)))
    L(m,'oak',[(0,.16),(.060,.16),(.065,.20),(.036,.24),(.058,.34),(.050,.44),(.028,.52),(.044,.56),(.030,.60),(.070,h-.05),(0,h-.05)],(0,0,0),WA,26);S(m,'oak',.045,(0,.15,0),WD,.9,14)
    for k in range(3):a=pi/2+2*pi*k/3;T(m,'oak',[(.03*cos(a),.26,.03*sin(a)),(.14*cos(a),.24,.14*sin(a)),(.23*cos(a),.12,.23*sin(a)),(.31*cos(a),.030,.31*sin(a)),(.36*cos(a),.035,.36*sin(a)),(.355*cos(a),.07,.355*sin(a))],.021,10,WA)
    return m
def din(W=1.90,D=.96,h=.75):
    m=M();top(m,W,D,h)
    for s in(-1,1):b_(m,'oak',W-.24,.085,.024,0,h-.085,s*(D/2-.09),WA,.003);b_(m,'oak',.024,.085,D-.24,s*(W/2-.10),h-.085,0,WA,.003);[turn(m,s*(W/2-.10),t*(D/2-.09),0,h-.035,.038,WA,.12) for t in(-1,1)]
    [S(m,'oak',.012,(-W/2+.20+.05*i,h-.085,s*(D/2-.076)),WL,.8,7) for i in range(int((W-.36)/.05)) for s in(-1,1)];return m
def nst(o=0):
    m=M();W,D,h=.46,.40,.66;top(m,W,D,h,t=.022);[turn(m,s*(W/2-.045),t*(D/2-.045),0,h-.03,.020,WA,.18) for s in(-1,1) for t in(-1,1)]
    for s in(-1,1):b_(m,'oak',.016,.15,D-.10,s*(W/2-.045),h-.108,0,WA,.002)
    b_(m,'oak',W-.10,.15,.014,0,h-.108,-D/2+.045,WA,.002);b_(m,'oak',W-.10,.010,D-.10,0,h-.178,0,WD,0);drw(m,W-.145,.125,0,h-.106,D/2-.045,.17 if o else 0,WA,.26,n=1);b_(m,'oak',W-.07,.018,D-.07,0,.18,0,WA,.004);return m
def dsk(o=0,W=1.28,D=.66,h=.76):   # a writing desk with a low row of small drawers at the back
    m=M();top(m,W,D,h);f_(m,'leather',W-.16,.004,D-.30,0,h+.001,.07,(.10,.17,.12))
    for s in(-1,1):[turn(m,s*(W/2-.07),t*(D/2-.07),0,h-.034,.030,WA,.17) for t in(-1,1)];b_(m,'oak',.020,.14,D-.19,s*(W/2-.07),h-.105,0,WA,.002)
    b_(m,'oak',W-.19,.14,.018,0,h-.105,-D/2+.07,WA,.002);b_(m,'oak',W-.16,.010,D-.16,0,h-.178,0,WD,0);w=(W-.21)/3
    for q in(-1,0,1):drw(m,w-.006,.122,q*w,h-.104,D/2-.068,.22 if o and q==1 else 0,WA,.34,n=1 if q else 2)
    b_(m,'oak',W-.08,.018,.20,0,h+.168,-D/2+.11,WA,.005);b_(m,'oak',W-.10,.16,.010,0,h+.08,-D/2+.022,WA,0)
    for i in range(6):b_(m,'oak',.014,.158,.18,-W/2+.055+(W-.11)*i/5,h+.08,-D/2+.11,WA,.002)
    for i in(0,2,4):drw(m,(W-.11)/5-.018,.145,-W/2+.055+(W-.11)*(i+.5)/5,h+.08,-D/2+.195,.08 if o and i==2 else 0,WA,.14,n=1)
    for i in(1,3):[b_(m,'paper',.17,.003,.13,-W/2+.055+(W-.11)*(i+.5)/5,h+.006+.004*q,-D/2+.10+.004*(q%3),(.90,.86,.74),0) for q in range(6)]
    return m
def cut():   # the big table for cutting cloth: a length half laid out, chalk lines, shears, a yard stick, pins
    m=M();W,D,h=1.90,.90,.90;b_(m,'oak',W,.040,D,0,h-.02,0,WL,.008);[b_(m,'oak',.075,h-.04,.075,s*(W/2-.10),(h-.04)/2,t*(D/2-.10),WA,.005) for s in(-1,1) for t in(-1,1)]
    for s in(-1,1):b_(m,'oak',W-.20,.10,.025,0,h-.09,s*(D/2-.10),WA,.003);b_(m,'oak',.025,.10,D-.20,s*(W/2-.10),h-.09,0,WA,.003)
    b_(m,'oak',W-.20,.022,D-.16,0,.22,0,WL,.004)
    for i,(k,g) in enumerate(((0,2),(3,3),(4,4),(2,5))):fold(m,-.60+.36*i,.231,.02,k,g,.32,.42,.06);fold(m,-.60+.36*i,.293,.02,(k+2)%5,g+1,.31,.40,.05)
    bolt(m,-.72,h+.058,0,2,0,.72,.056,2);sheet(m,lambda u,v,l:(u+.02,h+.003+l,-v),1.38,.70,2,0,.17,2,2)
    P=[(.10,.0),(.14,.20),(.28,.26),(.46,.22),(.56,.02),(.54,-.22),(.16,-.24),(.10,0)];T(m,'paint',[(x,h+.007,z) for x,z in P],.0026,4,(.95,.94,.90),k=3)
    b_(m,'oak',.91,.006,.032,.10,h+.009,.395,(.72,.52,.26),0);[b_(m,'black',.0016,.0008,.014,-.34+.0455*i,h+.0125,.386,SN,0) for i in range(20)]
    for s in(-1,1):o=M();b_(o,'steel',.022,.004,.15,0,0,-.075,(.72,.73,.74),.001);T(o,'black',[(0,0,0),(-.01,0,.05),(-.035,0,.075),(-.04,0,.115),(-.012,0,.135),(.008,0,.10),(0,0,.05)],.006,7,IR);m.merge(o,(.76,h+.012+.003*s,.02),s*.17,1,0,0 if s>0 else pi)
    L(m,'velvet',[(0,0),(.035,0),(.048,.018),(.040,.038),(0,.045)],(.80,h,-.27),RD,20);r=np.random.RandomState(2);[(rod(m,'steel',(.80+.028*a,h+.036,-.27+.028*b),(.80+.040*a,h+.062,-.27+.040*b),.0009,(.8,.8,.8),4),S(m,'gloss',.0028,(.80+.040*a,h+.062,-.27+.040*b),[CR,OC,TQ,PK][i%4],1,6)) for i,(a,b) in enumerate(r.rand(12,2)*2-1)];return m
# ---- cupboards
def cnt(o=0):   # a shop counter: a glass case above three drawers, folded prints inside; open: the back slides and a drawer is out
    m=M();W,D,h=1.70,.62,.96;b_(m,'oak',W,.030,D,0,h-.015,0,WA,.007) if 0 else None
    for s in(-1,1):b_(m,'oak',.040,h,.040,s*(W/2-.02),h/2,D/2-.02,WA,.005);b_(m,'oak',.040,h,.040,s*(W/2-.02),h/2,-D/2+.02,WA,.005);b_(m,'oak',.022,.52,D-.06,s*(W/2-.020),.31,0,WA,.002);b_(m,'clear',.005,.34,D-.07,s*(W/2-.018),.75,0,(.9,.95,.94),0)
    b_(m,'oak',W-.02,.09,D-.03,0,.045,0,WD,.006);b_(m,'oak',W-.06,.020,D-.05,0,.575,0,WA,0);b_(m,'oak',W-.03,.020,D-.05,0,.10,0,WA,0)
    for s in(-1,1):b_(m,'oak',W,.040,.045,0,h-.020,s*(D/2-.022),WA,.007);b_(m,'oak',.045,.040,D-.08,s*(W/2-.022),h-.020,0,WA,.004)
    b_(m,'clear',W-.08,.006,D-.08,0,h-.008,0,(.9,.95,.94),0);b_(m,'clear',W-.07,.34,.005,0,.75,D/2-.018,(.9,.95,.94),0);b_(m,'oak',W-.07,.028,.030,0,.592,D/2-.022,WA,.003)
    w=(W-.08)/3
    for q in(-1,0,1):
        f_(m,'oak',w-.05,.38,.010,q*w,.335,D/2-.030,WA);f_(m,'oak',w-.13,.30,.018,q*w,.335,D/2-.026,tuple(np.array(WA)*1.2));
        for s in(-1,1):b_(m,'oak',.030,.47,.030,q*w+s*(w/2-.010),.335,D/2-.022,WA,.003)
    for y in(.12,.55):b_(m,'oak',W-.07,.040,.030,0,y,D/2-.022,WA,.003)
    for i in range(5):fold(m,-.64+.32*i,.586,.06,i,i,.27,.36,.045);fold(m,-.64+.32*i,.633,.03,(i+3)%5,i+4,.26,.30,.040)
    for q in(-1,0,1):drw(m,w-.01,.14,-q*w,.49,-D/2-.0,0,WA) if 0 else None
    o_=M();[drw(o_,w-.012,.215,q*w,.225+.225*k,0,(.26 if o and q==0 and k else 0),WA,.36) for q in(-1,0,1) for k in(0,1)]
    for q in(-1,1):b_(o_,'oak',W/2-.05,.33,.012,q*(W/4-.02)-(q>0 and o)*(W/2-.10),.750,.000-.014*(q>0),tuple(np.array(WA)*1.15),.003)
    m.merge(o_,(0,0,-D/2+.030),pi);return m
def rack():   # tall shelves full of cloth: rolls lying with their ends to the front, folded lengths above and below
    m=M();W,D,h=1.50,.50,2.25
    for s in(-1,1):b_(m,'oak',.030,h-.06,D,s*(W/2-.015),(h-.06)/2,0,WA,.004);turn(m,s*(W/2-.03),D/2+.004,.10,h-.10,.020,WA) if 0 else None
    b_(m,'oak',W+.06,.05,D+.03,0,h-.035,.012,WA,.012);b_(m,'oak',W+.02,.03,D+.012,0,h-.072,.005,WD,.004);b_(m,'oak',W-.05,h-.10,.010,0,(h-.06)/2,-D/2+.008,WD,0)
    for y in(.09,.52,.90,1.28,1.72):b_(m,'oak',W-.055,.024,D-.01,0,y,0,WA,.003)
    b_(m,'oak',W-.055,.08,.016,0,.04,D/2-.03,WA,0);b_(m,'oak',.022,1.18,D-.02,0,1.118 if 0 else .69,0,WA,.002) if 0 else None
    r=np.random.RandomState(7);g=0
    for y,n in((.532,2),(.912,2),(1.292,2)):
        for j in range(n):
            N=11-j
            for i in range(N):g+=1;bolt(m,-W/2+.095+.0655*j+(W-.19)/10*i,y+.058+.112*j,.0,int(r.randint(5)),int(r.randint(8)),.44,.0585,2,1)
    for y,n in((.102,5),(1.732,5)):
        for i in range(4):
            for j in range(n):fold(m,-.54+.36*i,y+.060*j,.02,int(r.randint(5)),int(r.randint(8)),.32,.42,.056,0,1)
    return m
def sid(o=0,W=1.62,D=.50,h=.96):   # a sideboard with a carved crest, three doors, three drawers
    m=M();top(m,W,D,h)
    for s in(-1,1):b_(m,'oak',.024,h-.16,D-.04,s*(W/2-.035),(h+.10)/2,0,WA,.003);turn(m,s*(W/2-.045),D/2-.030,.10,h-.035,.024,WL);[L(m,'oak',[(0,0),(.022,0),(.038,.03),(.040,.06),(.024,.10),(0,.10)],(s*(W/2-.06),0,t*(D/2-.06)),WA,18) for t in(-1,1)]
    b_(m,'oak',W-.07,.022,D-.05,0,.112,0,WA,.003);b_(m,'oak',W-.09,h-.16,.010,0,(h+.10)/2,-D/2+.025,WD,0);b_(m,'oak',W-.08,.018,D-.07,0,h-.225,0,WA,0);w=(W-.15)/3
    for q in(-1,0,1):drw(m,w-.008,.150,q*w,h-.132,D/2-.035,.20 if o and q==0 else 0,WA,.32);dor(m,w-.008,h-.36,(q+(-.5 if q<1 else .5))*w+(.004 if q<1 else -.004),.126,D/2-.035,-1 if q<1 else 1,o,WA)
    for q in(-.5,.5):b_(m,'oak',.018,h-.36,D-.08,q*w,.126+(h-.36)/2,-.01,WA,0)
    if o:
        b_(m,'oak',W-.10,.014,D-.12,0,.42,-.03,IN,0)
        for j in range(6):cy(m,'ceramic',.115,.010,(-w,.128+.011*j,-.02),[CR,(.20,.30,.46)][j==2],30)
        for i in range(3):L(m,'ceramic',[(0,0),(.05,0),(.095,.065),(.091,.066),(.048,.008),(0,.008)],(0,.128+.022*i,-.02),(CR,OC,CR)[i],28)
        L(m,'ceramic',[(0,0),(.055,0),(.085,.07),(.070,.14),(.034,.19),(.042,.23),(.034,.23),(0,.21)],(w,.128,-.02),(.20,.30,.46),26)
        for i in range(5):L(m,'clear',[(0,0),(.030,0),(.006,.008),(.005,.07),(.034,.10),(.036,.15),(.034,.15),(.030,.102),(0,.08)],(-w-.14+.075*i,.428,-.02+.04*(i%2)),(.82,.92,.90),16)
        fold(m,0,.428,-.02,3,5,.34,.28,.05);L(m,'brass',[(0,0),(.05,0),(.08,.06),(.05,.12),(.055,.14),(0,.14)],(w,.428,-.02),BZ,26)
    P=[(-W/2+.06,0),(-W/2+.06,.10),(-W*.30,.13),(-W*.18,.22),(0,.27),(W*.18,.22),(W*.30,.13),(W/2-.06,.10),(W/2-.06,0)]
    for (x0,y0),(x1,y1) in zip(P[1:-1],P[2:-1]):   # the crest: boards under a curve
        n=8
        for i in range(n):xa=x0+(x1-x0)*(i+.5)/n;ya=y0+(y1-y0)*(i+.5)/n;b_(m,'oak',abs(x1-x0)/n+.001,ya,.020,xa,h+ya/2,-D/2+.03,WA,0)
        rod(m,'oak',(x0,h+y0,-D/2+.032),(x1,h+y1,-D/2+.032),.014,WL,8)
    lvs(m,[(0,h+.10,-D/2+.045)]*9,[(cos(a),sin(a),.1) for a in np.linspace(.15,pi-.15,9)],[(0,0,1)]*9,.12,.050,WJ);S(m,'oak',.022,(0,h+.10,-D/2+.045),WL,.6,10);[lvs(m,[(s*(.20+.11*i),h+.07,-D/2+.045) for i in range(4)],[(s*.9,.35*(1 if i%2 else -.6),.1) for i in range(4)],[(0,0,1)]*4,.12,.040,WJ) for s in(-1,1)];return m
def war(o=0,W=1.26,h=2.10,D=.58):   # a wardrobe: a mirror door between two paneled ones, a curved top
    m=M();b_(m,'oak',W,.12,D,0,.06,0,WA,.008);b_(m,'oak',W+.06,.055,D+.04,0,h-.15,.01,WA,.014);b_(m,'oak',W-.02,.05,D,0,h-.20,0,WD,.004);H=h-.345
    for s in(-1,1):b_(m,'oak',.024,H,D-.02,s*(W/2-.014),.12+H/2,0,WA,.003);turn(m,s*(W/2-.022),D/2-.004,.125,h-.235,.018,WL)
    b_(m,'oak',W-.04,H,.010,0,.12+H/2,-D/2+.012,WD,0);b_(m,'oak',W-.04,.018,D-.03,0,.130,0,WA,0);w=(W-.09)/3;zf=D/2-.022
    for q in(-1,0,1):dor(m,w-.006,H-.03,(q+(-.5 if q<1 else .5))*w+(.003 if q<1 else -.003),.140,zf,-1 if q<1 else 1,o,WA,mir=q==0)
    for i in range(15):x=-W/2+.05+(W-.10)*(i+.5)/15;y=.13*(1-(2*x/W)**2)+.01;b_(m,'oak',(W-.10)/15+.001,y,.024,x,h-.125+y/2,D/2-.04,WA,0)
    T(m,'oak',[(x,h-.125+.13*(1-(2*x/W)**2)+.012,D/2-.038) for x in np.linspace(-W/2+.05,W/2-.05,11)],.014,8,WL);lvs(m,[(0,h-.105,D/2-.022)]*7,[(cos(a),sin(a),.1) for a in np.linspace(.2,pi-.2,7)],[(0,0,1)]*7,.085,.034,WJ)
    b_(m,'oak',.016,H-.03,D-.06,-w/2,.12+H/2,-.01,WA,0)
    if o:
        rod(m,'brass',(-w/2,h-.36,-.02),(W/2-.03,h-.36,-.02),.010,BZ,10);b_(m,'oak',W-.05,.016,D-.08,0,h-.30,-.02,IN,0)
        for y in(.50,.84,1.18,1.50):b_(m,'oak',w-.01,.014,D-.08,-w,y,-.02,IN,0)
        for i,y in enumerate((.140,.507,.847,1.187,1.507)):[fold(m,-w,y+.052*j,-.01,(i+j)%5,i*2+j,.30,.36,.050) for j in range(3)]
        for i,(k,g) in enumerate(((0,0),(None,0),(2,4),(3,3),(None,1),(4,6))):
            x=-w/2+.10+.115*i;T(m,'brass',[(x,h-.345,-.02),(x,h-.385,-.02)],.003,5,BZ);e=M();hh=1.10 if i%2 else 1.28;C=CR if k is None else GR[g][0];BW(e,'linen',.42,hh,.05,(0,-hh/2,0),C if k is not None else (.86,.84,.78),r=.022,seg=.8,puff=.005)
            if k is not None:[prnt(e,lambda u,v,l,s=s:(s*u,-hh/2+v,s*(.029+l)),.36,hh-.08,k,g,.14) for s in(-1,1)]
            m.merge(e,(x,h-.39,-.02),pi/2-.15)
    return m
# ---- beds
def bed(W=1.60,net=1,L_=2.02):   # turned posts, a carved headboard, printed spread; net: a frame with a white net drawn back at the corners
    m=M();H=2.10 if net else 1.16;zs=(-L_/2-.03,L_/2+.03)
    for s in(-1,1):
        x=s*(W/2+.02)
        for z in zs:
            h=H if net else(1.10 if z<0 else .74);b_(m,'oak',.080,.34,.080,x,.20,z,WA,.006);L(m,'oak',[(0,0),(.026,0),(.036,.03),(0,.03)],(x,0,z),WA,18);k=h-.37
            L(m,'oak',[(0,0),(.038,0),(.040,.03),(.026,.06),(.040,.10),(.030,.15),(.034,k*.40),(.024,k*.50),(.036,k*.54),(.022,k*.58),(.020,k*.92),(.030,k*.95),(.020,k),(0,k)],(x,.37,z),WA,20);S(m,'oak',.030,(x,h+.018,z),WL,1.2,14)
        b_(m,'oak',.030,.15,L_,x,.30,0,WA,.005)
    n=14
    for z,y0,y1,b in((zs[0],.36,.98,.20),(zs[1],.30,.56,.08)):
        b_(m,'oak',W-.03,y1-y0,.022,0,(y0+y1)/2,z,WA,.003)
        for i in range(n):x=-W/2+.02+(W-.04)*(i+.5)/n;y=b*cos(x/W*pi);b_(m,'oak',(W-.04)/n+.001,y,.022,x,y1+y/2-.001,z,WA,0)
        T(m,'oak',[(x,y1+b*cos(x/W*pi)+.008,z) for x in np.linspace(-W/2+.02,W/2-.02,13)],.016,8,WL)
        for q in((-1,0,1) if W>1.2 else(-.5,.5)):w=(W-.10)/(3 if W>1.2 else 2);[f_(m,'oak',w-.06,y1-y0-.10,.012,q*w,(y0+y1)/2+.01,z+t*.012,tuple(np.array(WA)*1.2)) for t in(1,)]
    lvs(m,[(0,1.00,zs[0]+.014)]*9,[(cos(a),sin(a),.1) for a in np.linspace(.1,pi-.1,9)],[(0,0,1)]*9,.15,.060,WJ)
    BW(m,'linen',W,.19,L_-.03,(0,.43,0),(.95,.94,.90),r=.05,seg=1.1,puff=.008);BW(m,'linen',W+.06,.045,L_*.70,(0,.535,L_*.15-.01),(1,1,1),r=.020,seg=1.2,puff=.004);BW(m,'linen',W+.062,.050,.20,(0,.537,-L_*.19),(.96,.95,.92),r=.020,seg=1.2,puff=.004)
    for s in(-1,1):b_(m,'linen',.006,.22,L_*.70,s*(W/2+.033),.43,L_*.15-.01,(1,1,1),0)
    for s in((-1,1) if W>1.2 else(0,)):
        o=M();ww=min(W/2-.08,.70) if s else .66;BW(o,'linen',ww,.13,.42,(0,0,0),(.96,.95,.92),r=.055,puff=.03);m.merge(o,(s*W/4,.60,-L_/2+.27),0,1,-.16)
    if net:
        for s in(-1,1):rod(m,'oak',(s*(W/2+.02),H-.02,zs[0]),(s*(W/2+.02),H-.02,zs[1]),.012,WA,8);rod(m,'oak',(-W/2-.02,H-.02,zs[0 if s<0 else 1]),(W/2+.02,H-.02,zs[0 if s<0 else 1]),.012,WA,8)
        NC=(.97,.97,.94)
        def curt(x0,z0,x1,z1,tie):   # one net gathered to the post at (x0,z0) from the rail toward (x1,z1)
            nu,nv=18,11;V=[];U=[]
            for j in range(nv+1):
                v=j/nv;y=H-.03-v*(H-.40);g=.10+.90*(1-sin(min(v/.62,1)*pi/2)**1.1) if v<.62 else .10+.10*(v-.62)
                for i in range(nu+1):
                    u=i/nu*g*tie;f=.018*sin(i*pi*.9)*(1 if g<.5 else .7);dx,dz=x1-x0,z1-z0;l=hypot(dx,dz);V.append((x0+dx*u-dz/l*f,y,z0+dz*u+dx/l*f));U.append((i*.05,v*2))
            F=[f for j in range(nv) for i in range(nu) for f in((j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1),(j*(nu+1)+i,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i))];V=np.array(V);F=np.array(F);m.add('sheer' if 0 else 'linen',V,np.r_[F,F[:,::-1]],np.array(U),np.tile(NC,(len(V),1)));ring(m,'linen',.040,.008,(x0+(x1-x0)*.05,H-.03-.62*(H-.40),z0+(z1-z0)*.05),(1,1,1),16,0,6)
        a=W/2+.02
        for s in(-1,1):curt(s*a,zs[1],0,zs[1],.98) if 0 else curt(s*a,zs[1],s*a,0,.98);curt(s*a,zs[0],s*a,0,.98);curt(s*a,zs[1],0,zs[1],.96);curt(s*a,zs[0],0,zs[0],.96)
        for i in range(9):x=-a+2*a*i/8;rod(m,'linen',(x,H-.012,zs[0]),(x,H-.012,zs[1]),.0022,NC,4)
        for i in range(11):z=zs[0]+(zs[1]-zs[0])*i/10;rod(m,'linen',(-a,H-.011,z),(a,H-.011,z),.0022,NC,4)
        for (x0,z0,x1,z1) in((-a,zs[1],a,zs[1]),(-a,zs[0],a,zs[0]),(-a,zs[0],-a,zs[1]),(a,zs[0],a,zs[1])):
            l=hypot(x1-x0,z1-z0);n=round(l/.11)
            for i in range(n):t=(i+.5)/n;o=M();b_(o,'linen',.112,.10,.005,0,0,0,NC,0);cy(o,'linen',.056,.005,(0,-.05,-.0025),NC,8,rx=pi/2);m.merge(o,(x0+(x1-x0)*t,H-.06,z0+(z1-z0)*t),0 if z0==z1 else pi/2)
    return m
# ---- the kitchen: painted cupboards with a wooden or stone top
def kitu(k,o=0):
    m=M();W,H,D=.90,.90,.60;C=(1,1,1);P='gloss';TP=(.62,.58,.52)
    b_(m,'black',W-.02,.09,D-.08,0,.045,-.03,SN,0);[b_(m,P,.022,H-.13,D-.02,s*(W/2-.011),(H-.13)/2+.09,-.01,C,.002) for s in(-1,1)];b_(m,P,W-.03,.016,D-.03,0,.10,-.01,CR,0);b_(m,P,W-.03,H-.14,.010,0,(H+.05)/2,-D/2+.010,CR,0);zf=D/2-.012;w=W/2
    if k==0:
        b_(m,'oak',W,.040,D+.03,0,H-.020,.015,WL,.006);b_(m,P,W-.04,.012,D-.06,0,.46,-.03,CR,0)
        for q in(-1,1):drw(m,w-.012,.150,q*w/2,.770,zf,.22 if o and q>0 else 0,C,.34,P,1);dor(m,w-.010,.575,q*(W/2-.007),.106,zf,q,o,C,mat=P,D=(.96,.96,.96))
        if o:[cy(m,'enamel',.13-.02*i,.10,(-.22,.466+.101*i,-.04),CR,28) for i in range(1)];S(m,'black',.014,(-.22,.58,-.04),SN,1,8);L(m,'black',[(0,0),(.09,0),(.13,.06),(.13,.14),(.125,.14),(.085,.008),(0,.008)],(.20,.466,-.04),SN,28);cy(m,'enamel',.15,.16,(-.22,.110,-.04),(.05,.12,.25),28);[L(m,'ceramic',[(0,0),(.05,0),(.10,.06),(.096,.061),(.048,.008),(0,.008)],(.20,.110+.02*i,-.04),CR,26) for i in range(4)]
    else:
        a,b=.27,.19;zb=.045;_sb(m,'ceramic',a,b,zb,H,.20,(.93,.92,.88))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2+.03),(a,W/2,-D/2,D/2+.03),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2+.03)):b_(m,'limest',x1-x0,.040,z1-z0,(x0+x1)/2,H-.020,(z0+z1)/2,TP,0)
        b_(m,P,W-.03,.16,.016,0,H-.125,zf,C,.003);z=-D/2+.06
        for s in(-1,1):cy(m,'brass',.019,.045,(s*.085,H,z),BZ,n=16);[rod(m,'brass',(s*.085-.030*cos(q),H+.052,z-.030*sin(q)),(s*.085+.030*cos(q),H+.052,z+.030*sin(q)),.006,BZ,7) for q in(0,pi/2)]
        cy(m,'brass',.024,.03,(0,H,z),BZ,n=18);T(m,'brass',[(0,H+.02,z),(0,H+.20,z),(0,H+.265,z+.05),(0,H+.255,z+.15),(0,H+.205,z+.175)],.0105,9,BZ)
        for s in(-1,1):dor(m,w-.010,H-.325,s*(W/2-.007),.106,zf,s,o,C,mat=P,D=(.96,.96,.96))
        if o:T(m,'plas',[(0,.69,.04),(0,.50,.04),(.03,.42,-.02),(0,.40,-.14),(0,.40,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.22,(-.26,.112,-.05),(.05,.12,.25),n=26);b_(m,'plas',.16,.20,.15,.25,.212,0,OC,.02)
    return m
def hang(o=0,W=.90,h=.72,D=.30):   # a hanging cupboard with glass doors for plates and jars. origin: wall, middle
    m=M();C=(1,1,1);P='gloss';z0=D/2
    for s in(-1,1):b_(m,P,.020,h,D,s*(W/2-.010),0,z0,C,.002);b_(m,P,W,.020,D,0,s*(h/2-.010),z0,C,.002)
    b_(m,P,W+.05,.030,D+.03,0,h/2+.010,z0+.015,C,.006);b_(m,P,W-.02,h-.02,.008,0,0,.006,CR,0);[b_(m,P,W-.04,.014,D-.05,0,y,z0-.02,CR,0) for y in(-.115,.115)]
    for s in(-1,1):dor(m,W/2-.006,h-.030,s*(W/2-.004),-h/2+.015,D+.001,s,o,C,gl=1,mat=P)
    for i in range(4):L(m,'clear',[(0,0),(.046,0),(.046,.10),(.030,.12),(.030,.135),(0,.135)],(-.33+.12*i,-.108,z0-.02),(.84,.92,.90),18);cy(m,'matte',.042,.085,(-.33+.12*i,-.106,z0-.02),[OR,(.62,.46,.24),(.86,.80,.62),(.35,.16,.07)][i],18);cy(m,'oak',.033,.018,(-.33+.12*i,.027,z0-.02),WL,16)
    for i in range(6):cy(m,'ceramic',.10,.010,(.24,-h/2+.022+.011*i,z0-.02),[CR,CR,OC,CR,TQ,CR][i],28)
    for i in range(3):L(m,'ceramic',[(0,0),(.045,0),(.085,.055),(.081,.056),(.043,.008),(0,.008)],(-.22,-h/2+.022+.022*i,z0-.02),[TQ,CR,OC][i],26)
    for i in range(6):L(m,'ceramic',[(0,0),(.024,0),(.038,.06),(.036,.06),(.022,.006),(0,.006)],(-.32+.125*i,.123,z0-.02),[CR,TQ][i%2],18)
    L(m,'brass',[(0,0),(.04,0),(.055,.05),(.035,.11),(.040,.13),(0,.13)],(.28,-.108,z0-.02),BZ,24);return m
# ---- lamps
LG=(1,.90,.72)
def pen():   # a hanging lamp: a milky shade over a glass bowl, three chains
    m=M();cy(m,'brass',.055,.022,(0,-.022,0),BZ,28);[rod(m,'brass',(.02*cos(a),-.02,.02*sin(a)),(.17*cos(a),-.42,.17*sin(a)),.0032,BZ,6) for a in np.arange(3)*2*pi/3];ring(m,'brass',.172,.007,(0,-.42,0),BZ,44,0,8)
    L(m,'white',[(.18,-.43),(.184,-.43),(.154,-.374),(.078,-.314),(.038,-.300),(.040,-.305),(.075,-.32),(.15,-.38),(.18,-.43)],(0,0,0),(.94,.92,.85),44);L(m,'glow',[(0,-.52),(.03,-.515),(.045,-.47),(.030,-.42),(.018,-.36),(0,-.36)],(0,0,0),LG,26);L(m,'brass',[(0,-.64),(.012,-.635),(.030,-.61),(.075,-.585),(.080,-.555),(.050,-.52),(0,-.52)],(0,0,0),BZ,30);[rod(m,'brass',(.078*cos(a),-.56,.078*sin(a)),(.170*cos(a),-.425,.170*sin(a)),.0045,BZ,7) for a in np.arange(3)*2*pi/3];return m
def cei():   # close to the ceiling: a ribbed glass bowl in a brass ring
    m=M();cy(m,'brass',.145,.022,(0,-.022,0),BZ,40);L(m,'glow',[(0,-.115),(.05,-.110),(.095,-.090),(.128,-.055),(.134,-.022),(0,-.022)],(0,0,0),LG,40);S(m,'brass',.013,(0,-.118,0),BZ,1,10);[T(m,'brass',[(.136*cos(a),-.022,.136*sin(a)),(.130*cos(a),-.056,.130*sin(a)),(.097*cos(a),-.092,.097*sin(a)),(.05*cos(a),-.1125,.05*sin(a)),(0,-.118,0)],.0028,5,BZ) for a in np.arange(6)*pi/3];return m
def sco():   # a wall lamp: a curled brass arm, a tulip of milky glass
    m=M();o=M();L(o,'brass',[(0,0),(.055,0),(.060,.008),(.035,.016),(0,.018)],(0,0,0),BZ,28);m.merge(o,(0,0,0),0,1,pi/2);T(m,'brass',[(0,0,.015),(0,-.05,.05),(0,-.06,.10),(0,-.02,.135),(0,.02,.135)],.007,9,BZ);T(m,'brass',[(0,-.045,.055),(0,-.085,.05),(0,-.095,.075),(0,-.075,.085)],.005,7,BZ);L(m,'brass',[(0,0),(.030,0),(.034,.014),(0,.018)],(0,.02,.135),BZ,22);S(m,'glow',.028,(0,.085,.135),LG,1.3,14);L(m,'white',[(.034,.03),(.052,.07),(.048,.11),(.064,.155),(.061,.155),(.045,.11),(.049,.07),(.031,.03)],(0,0,.135),(.95,.92,.85),30);return m
def owl():   # an outdoor lantern on an iron bracket. origin at the wall
    m=M();b_(m,'black',.07,.30,.012,0,0,.006,IR,.003);T(m,'black',[(0,.10,.01),(0,.17,.06),(0,.19,.14),(0,.16,.19)],.008,8,IR);T(m,'black',[(0,-.02,.01),(0,.03,.07),(0,.11,.11),(0,.17,.11)],.006,7,IR);o=M()
    for y,r in((-.15,.055),(.04,.085)):b_(o,'black',r*2,.012,r*2,0,y,0,IR,.002)
    for a in range(4):q=a*pi/2+pi/4;rod(o,'black',(.072*cos(q),-.145,.072*sin(q)),(.115*cos(q),.04,.115*sin(q)),.006,IR,6)
    L(o,'black',[(0,.125),(.018,.120),(.030,.085),(.105,.046),(0,.046)],(0,0,0),IR,4);L(o,'clear',[(.060,-.143),(.096,.033)],(0,0,0),(.95,.95,.9),4);S(o,'glow',.030,(0,-.055,0),LG,1.5,14);rod(o,'black',(0,.12,0),(0,.16,0),.004,IR,6);m.merge(o,(0,0,.19));return m
def flo():
    m=M();[T(m,'oak',[(0,.20,0),(.10*sin(a),.17,.10*cos(a)),(.18*sin(a),.05,.18*cos(a)),(.23*sin(a),.018,.23*cos(a))],.016,9,WA) for a in np.arange(3)*2*pi/3];L(m,'oak',[(0,.18),(.034,.18),(.038,.24),(.018,.30),(.030,.40),(.022,.60),(.014,.78),(.030,.82),(.016,.86),(.026,1.05),(.016,1.34),(0,1.34)],(0,0,0),WA,20);S(m,'glow',.040,(0,1.47,0),LG,1.1,14);C=(.90,.80,.60);L(m,'shade',[(.235,1.33),(.215,1.45),(.110,1.64),(.108,1.64),(.212,1.45),(.233,1.33)],(0,0,0),C,40);ring(m,'linen',.235,.007,(0,1.33,0),RD,40,0,6);ring(m,'linen',.110,.006,(0,1.64,0),RD,40,0,6)
    [rod(m,'linen',(.235*cos(a),1.325,.235*sin(a)),(.237*cos(a),1.28,.237*sin(a)),.0035,RD,4) for a in np.arange(44)*2*pi/44];return m
def lmp():   # a table lamp: a colored glass foot like an old oil lamp, a tall chimney and a shade
    m=M();L(m,'brass',[(0,0),(.070,0),(.072,.012),(.030,.030),(.018,.060),(.022,.09),(0,.09)],(0,0,0),BZ,28);L(m,'gloss',[(0,.088),(.030,.090),(.068,.120),(.066,.155),(.030,.180),(0,.180)],(0,0,0),(1,1,1),30);cy(m,'brass',.028,.026,(0,.180,0),BZ,22);S(m,'glow',.022,(0,.240,0),LG,1.5,12);L(m,'clear',[(.024,.206),(.034,.245),(.020,.310),(.018,.400)],(0,0,0),(.92,.95,.92),20);L(m,'shade',[(.130,.245),(.070,.345),(.068,.345),(.128,.245)],(0,0,0),(.95,.91,.80),36);[rod(m,'brass',(.026*cos(a),.206,.026*sin(a)),(.098*cos(a),.30,.098*sin(a)),.0025,BZ,5) for a in np.arange(3)*2*pi/3];return m
# ---- food and small things
def jol():   # red rice in a wide bowl, fried plantain on a plate, a small bowl of pepper sauce
    m=M();L(m,'enamel',[(0,0),(.07,0),(.155,.055),(.160,.055),(.152,.060),(.068,.008),(0,.008)],(0,0,0),CR,44);ring(m,'enamel',.157,.0035,(0,.057,0),(.05,.12,.35),44,0,6);r=np.random.RandomState(3);L(m,'matte',[(0,.030),(.125,.042),(.10,.068),(.05,.085),(0,.090)],(0,0,0),(.62,.19,.045),34)
    for i in range(430):a=r.rand()*2*pi;q=.128*sqrt(r.rand());y=.0905-.050*(q/.128)**2;o=M();b_(o,'matte',.0125,.0050,.0050,0,0,0,[(.76,.26,.06),(.70,.21,.05),(.82,.34,.09)][i%3],0);m.merge(o,(q*cos(a),y,q*sin(a)),r.rand()*3,1,r.rand()*.5)
    for i in range(14):a=r.rand()*2*pi;q=.10*sqrt(r.rand());b_(m,'gloss',.012,.006,.006,q*cos(a),.094-.050*(q/.128)**2,q*sin(a),[GN,(.70,.08,.04),OC][i%3],.001)
    c=(.27,0,.03);L(m,'enamel',[(0,0),(.06,0),(.105,.016),(.104,.019),(.058,.005),(0,.005)],c,CR,40);ring(m,'enamel',.1045,.003,(c[0],.0175,c[2]),(.05,.12,.35),40,0,6)
    for i in range(11):
        a=i*2.4;q=.018+.056*sqrt(i/11);o=M();L(o,'gloss',[(0,-.006),(.022,-.006),(.025,0),(.022,.006),(0,.006)],(0,0,0),(.80,.45,.08),18);L(o,'gloss',[(.0205,.0062),(.012,.0066),(0,.0068)],(0,0,0),(.90,.62,.16),18);o2=M();o2.merge(o,(0,0,0),0,1);m.merge(o2,(c[0]+q*cos(a),.016+.010*(i%3),c[2]+q*sin(a)),a,1,.25*((i%3)-1),.2)
    L(m,'ceramic',[(0,0),(.022,0),(.042,.030),(.039,.030),(.020,.005),(0,.005)],(.17,0,.16),OC,26);L(m,'gloss',[(.036,.024),(.02,.026),(0,.027)],(.17,0,.16),(.56,.05,.02),22);return m
def puf():   # a bowl of round fried dough balls dusted with sugar
    m=M();L(m,'ceramic',[(0,0),(.05,0),(.060,.010),(.120,.055),(.117,.057),(.056,.014),(0,.012)],(0,0,0),TQ,40);r=np.random.RandomState(9)
    for n,R,y in((8,.080,.052),(7,.066,.084) ,(4,.034,.112),(1,0,.134)):
        for i in range(n):a=2*pi*i/n+y*9;S(m,'matte',.0255,(R*cos(a),y,R*sin(a)),[(.62,.33,.11),(.70,.40,.15),(.56,.28,.09)][(i+n)%3],.93,14)
    for i in range(70):a=r.rand()*2*pi;q=.075*sqrt(r.rand());b_(m,'white',.0014,.0014,.0014,q*cos(a),.150-.055*(q/.075)**1.6,q*sin(a),(.96,.95,.92),0)
    return m
def stack():   # folded lengths of print, tied with a ribbon
    m=M();[fold(m,.006*(-1)**i,.047*i,0,[0,2,3,4,1][i],[0,1,2,3,4][i],.36,.28,.046,.05*(-1)**i) for i in range(5)];T(m,'linen',[(0,-.0,.147),(0,.238,.147)],.004,5,CR);T(m,'linen',[(0,.240,.147),(0,.2405,-.146)],.004,5,CR);return m
def rib():   # a little rack of ribbons and thread on pegs
    m=M();W=.50;b_(m,'oak',W,.018,.17,0,.009,0,WA,.004);[b_(m,'oak',.016,.40,.15,s*(W/2-.010),.205,0,WA,.003) for s in(-1,1)];C=[RD,OC,TQ,PK,GN,IG,OR,CR,(.35,.12,.30)]
    for j,(y,z) in enumerate(((.12,.02),(.24,0),(.35,-.02))):
        rod(m,'oak',(-W/2+.015,y,z),(W/2-.015,y,z),.006,WL,8)
        for i in range(8):
            w=(.018,.034,.026)[(i+j)%3];x=-W/2+.055+.056*i;c=C[(i*2+j*3)%9];o=M();cy(o,'linen',.042-.006*((i+j)%2),w,(0,-w/2,0),c,24);cy(o,'paper',.016,w+.004,(0,-w/2-.002,0),(.72,.58,.38),14);m.merge(o,(x,y,z),0,1,0,pi/2)
            if (i+j)%3==0:b_(m,'linen',w*.9,.07,.0012,x,y-.036,z+.040,c,0)
    return m
def patt():   # paper patterns hung on a rail: a sleeve, a skirt, a collar. origin: wall, middle
    m=M();W=1.10;b_(m,'oak',W,.07,.018,0,.36,.009,WA,.004);PC=(.78,.64,.42)
    Q=[(-.36,[(-.13,0),(.13,0),(.16,-.30),(.11,-.62),(-.11,-.62),(-.16,-.30)]),(0,[(-.08,0),(.08,0),(.21,-.66),(-.21,-.66)]),(.36,[(-.15,-.02),(-.06,0),(0,-.06),(.06,0),(.15,-.02),(.17,-.22),(.12,-.24),(.13,-.52),(-.13,-.52),(-.12,-.24),(-.17,-.22)])]
    for x,P in Q:
        rod(m,'brass',(x,.36,.018),(x,.35,.05),.004,BZ,6);P=[(a,b) for a,b in P];c=(0,-.25);V=np.array([(x+c[0],.33+c[1],.034)]+[(x+a,.33+b,.030+.006*abs(a)) for a,b in P]);n=len(P);F=np.array([(0,1+(i+1)%n,1+i) for i in range(n)]);m.add('paper',V,np.r_[F,F[:,::-1]],V[:,:2],np.tile(PC,(len(V),1)))
        for k in(.90,):q=[(x+c[0]+(a-c[0])*k,.33+c[1]+(b-c[1])*k,.0375) for a,b in P];[rod(m,'matte',tuple(np.array(q[i])+(np.array(q[(i+1)%n])-q[i])*t),tuple(np.array(q[i])+(np.array(q[(i+1)%n])-q[i])*(t+.06)),.0011,(.25,.16,.10),4) for i in range(n) for t in np.arange(0,.99,.125)]
    T(m,'linen',[(.49,.36,.03),(.50,.05,.03),(.48,-.25,.032)],.0045,5,OC,k=6);T(m,'linen',[(.49,.36,.03),(.46,.10,.03),(.47,-.10,.032)],.0045,5,OC,k=6);return m
def quilt():   # a framed wall hanging: squares of many prints sewn together. origin: wall, middle
    m=M();W,H=1.05,1.05;b_(m,'oak',W+.10,.05,.03,0,H/2+.025,.015,WA,.006);b_(m,'oak',W+.10,.05,.03,0,-H/2-.025,.015,WA,.006);n=4;c=W/n;r=np.random.RandomState(12)
    for i in range(n):
        for j in range(n):
            x,y=-W/2+c*(i+.5),-H/2+c*(j+.5);g=(i*3+j*5+i*j)%8;k=(i+2*j)%5;sheet(m,lambda u,v,l:(x+u,y+v,.016+.003*cos(u*pi/c)*cos(v*pi/c)+l),c*.985,c*.985,k,g,c if (i+j)%2 else c/2,4,4)
    b_(m,'linen',W,H,.010,0,0,.008,CR,0);return m
def frui():   # mangoes, a hand of plantains and a pineapple on a woven tray
    m=M();L(m,'rattan',[(0,0),(.17,0),(.215,.035),(.208,.038),(.165,.008),(0,.008)],(0,0,0),CA,44);[ring(m,'rattan',.03+.022*i,.0045,(0,.009,0),tuple(np.array(CA)*(.8+.2*(i%2))),36,0,5) for i in range(7)];ring(m,'rattan',.211,.007,(0,.037,0),(.50,.33,.16),44,0,6)
    for i,(x,z,a) in enumerate(((-.10,.05,.3),(-.05,.12,1.4),(-.13,-.04,2.2),(-.07,.035,.9))):o=M();S(o,'gloss',.038,(0,0,0),[(.82,.45,.06),(.70,.50,.08),(.80,.28,.06),(.55,.50,.10)][i],.88,18,sx=1.28);m.merge(o,(x,.044+(.055 if i==3 else 0),z),a,1,.1)
    for i in range(6):q=(i-2.5)*.033;T(m,'gloss',[(.055+.6*q,.030+.006*(i%2),-.14+.01*i),(.10+.9*q,.040,-.06),(.12+1.0*q,.045,.03),(.09+.9*q,.040,.11)],[.008,.019,.019,.007] if 0 else .0165,9,(.72,.60,.10),k=6)
    S(m,'matte',.022,(.055,.045,-.145),(.28,.20,.08),1,8);y=.0;c=(-.04,.075,-.10);S(m,'matte',.058,c,(.62,.40,.10),1.25,22);r=np.random.RandomState(1)
    for j in range(7):
        t=-1+.28*j+.16
        for i in range(12):a=2*pi*(i+.5*(j%2))/12;w=.058*sqrt(max(1-t*t,0));S(m,'matte',.0085,(c[0]+w*cos(a),c[1]+.0725*t,c[2]+w*sin(a)),(.70,.48,.14) if i%2 else (.52,.38,.12),1,5)
    Pp=[(c[0],c[1]+.066,c[2])]*16;lvs(m,Pp,[(.55*cos(i*2.4)*(.4+.6*i/16),1,.55*sin(i*2.4)*(.4+.6*i/16)) for i in range(16)],[(cos(i*2.4),.2,sin(i*2.4)) for i in range(16)],.10,.016,(.16,.34,.14));return m
def mang():   # a young mango tree in a big clay pot, fruit hanging on long stalks
    m=M();L(m,'terra',[(0,0),(.15,0),(.21,.30),(.235,.31),(.235,.36),(.205,.36),(.20,.31),(0,.31)],(0,0,0),(.72,.40,.26),34);L(m,'matte',[(.20,.325),(.10,.335),(0,.34)],(0,0,0),(.12,.075,.045),24);r=np.random.RandomState(6);T(m,'bark' if 0 else 'matte',[(0,.32,0),(.02,.70,.01),(-.01,1.05,0)],.024,9,(.30,.22,.15));P=[];D=[];N=[]
    E=[(.30*cos(a),1.55+.22*sin(3*a),.30*sin(a)) for a in np.arange(6)*pi/3+.2]+[(0,1.86,0),(.10,1.72,-.08)]
    for e in E:
        T(m,'matte',[(-.01,1.03,0),tuple(np.array((-.01,1.03,0))*.45+np.array(e)*.55+np.array((0,.06,0))),e],.011,7,(.30,.22,.15))
        for c in(e,tuple(np.array((-.01,1.03,0))*.35+np.array(e)*.65)):
            for i in range(20):a=i*2.4+r.rand();d=(cos(a),.25-.9*r.rand(),sin(a));P.append(c);D.append(d);N.append((.2*cos(a),1,.2*sin(a)))
    for k in range(3):lvs(m,P[k::3],D[k::3],N[k::3],.23,.052,[(.09,.25,.07),(.12,.31,.09),(.17,.34,.10)][k])
    for e in E[:6:1]:x,y,z=e;q=(x*1.15,y-.27,z*1.15);rod(m,'matte',(x,y,z),(q[0],q[1]+.035,q[2]),.003,(.35,.40,.15),5);S(m,'gloss',.036,q,(.78,.42,.07) if x>0 else (.60,.50,.10),1.25,14)
    return m
S_='Lagos 1890s';_h='lagos nigeria west africa 1890s town house yoruba coast';_h='lagos nigeria west africa 1890s town house';_w=['#ffffff','#d8b890','#a87a52','#6f4c34','#5a4a42'];_c=['#e9dfc6','#2f5f63','#a8402c','#c99a3c','#31466e','#5e7a4c','#b8667a'];_p=['#a9c3a8','#efe6d0','#d9b25e','#7fa3b5','#c98a6a','#ffffff','#3f6f5c'];_1=['#ffffff']
add12(S_,'Seating',[('lg_din','Dining chair with a cane back','kitchen desk side woven '+_h,chr_,_w),('lg_arm','Cane armchair with curved arms','desk reading woven '+_h,lambda:chr_(1,.52),_w),('lg_set','Cane settee for three','couch sofa living parlor woven cushions '+_h,sofa,_c),('lg_eas','Cane easy chair','armchair living parlor woven cushion '+_h,lambda:sofa(1),_c),('lg_rok','Rocking chair in bent wood and cane','porch balcony veranda nursery '+_h,rock,_c),('lg_stl','Workroom stool','kitchen sewing round seat '+_h,stool,_w)])
add12(S_,'Tables',[('lg_par','Oval parlor table on three feet','coffee tea lamp center '+_h,parl,_w),('lg_tab','Dining table with turned legs','kitchen '+_h,din,_w),('lg_nst','Nightstand with turned legs','bedside table drawer '+_h,nst,_w),('lg_dsk','Writing desk with small drawers','study homework '+_h,dsk,_w),('lg_cut','Cutting table with printed cloth','sewing tailor fabric shears pattern workroom '+_h,cut,_1)])
add12(S_,'Beds',[('lg_bed','Netted bed with turned posts','double mosquito net four poster bedroom '+_h,bed,_c),('lg_sgl','Single bed with turned posts','twin child guest bedroom '+_h,lambda:bed(.96,0),_c)])
add12(S_,'Storage',[('lg_cnt','Cloth shop counter with a glass case','store display fabric drawers '+_h,cnt,_1),('lg_rck','Tall shelves full of printed cloth','store fabric rolls bolts sewing '+_h,rack,_1),('lg_sid','Sideboard with a carved crest','buffet dining dishes drawers '+_h,sid,_w),('lg_war','Wardrobe with a mirror door','closet clothes armoire '+_h,war,_w)])
add12(S_,'Kitchen',[('lg_kit','Painted kitchen cabinet with a wooden top','counter base drawers '+_h,lambda:kitu(0),_p),('lg_snk','Painted sink cabinet with brass taps','kitchen sink '+_h,lambda:kitu(1),_p)])
add12(S_,'Kitchen',[('lg_hng','Hanging cupboard with glass doors','kitchen wall cabinet plates jars '+_h,hang,_p)],'w')
add12(S_,'Lamps',[('lg_pen','Hanging lamp with a milky shade','pendant dining parlor brass oil style '+_h,pen,_1),('lg_cei','Ribbed glass ceiling lamp','flush hall brass '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('lg_flo','Turned floor lamp with a fringe','standing reading '+_h,flo,_1),('lg_lmp','Glass table lamp in the old oil style','bedside desk reading '+_h,lmp,['#8fb7a4','#b5483a','#3f6fa0','#d3a94c'])])
add12(S_,'Lamps',[('lg_sco','Brass wall lamp with a glass tulip','sconce hall bathroom '+_h,sco,_1),('lg_owl','Iron lantern on a bracket','outdoor porch balcony veranda wall '+_h,owl,_1)],'w')
add12(S_,'Food',[('lg_jol','Jollof rice with fried plantain','dinner red rice pepper '+_h,jol,_1),('lg_puf','Bowl of puff-puff','fried dough snack sweet '+_h,puf,_1),('lg_fru','Mangoes, plantains and a pineapple','fruit tray '+_h,frui,_1)])
add12(S_,'Little things',[('lg_stk','Stack of printed cloth','folded fabric cotton gift sewing '+_h,stack,_1),('lg_rib','Rack of ribbons and thread','sewing notions spools '+_h,rib,_1)])
add12(S_,'Wall art',[('lg_pat','Paper sewing patterns on a rail','tailor dressmaking workroom '+_h,patt,_1),('lg_qul','Wall hanging of sixteen prints','patchwork textile cloth quilt '+_h,quilt,_1)],'w')
add12(S_,'Plants',[('lg_mng','Young mango tree in a pot','fruit veranda terrace yard '+_h,mang,_1)])
LAMP.update(lg_pen=(-.47,1.5),lg_cei=(-.10,1.2),lg_flo=(.88,1.2),lg_lmp=(.60,.7),lg_sco=(.72,.7),lg_owl=(.5,.9))
KIT2+=KIT12[K146:]
import opener
for _i,_f in dict(lg_nst=nst,lg_dsk=dsk,lg_cnt=cnt,lg_sid=sid,lg_war=war,lg_kit=lambda o:kitu(0,o),lg_snk=lambda o:kitu(1,o),lg_hng=hang).items():opener.OWN[_i]=lambda _f=_f:_f(1)
