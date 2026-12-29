"""An eight-sided house of 1854: smooth plastered walls, a deep porch all the way round, a winding stair in the middle that climbs from the cellar to a glass lookout on the roof. Our own design; the eight-sided plan was printed in a book of 1848 for anybody to build."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt,tan
from ext import *
import spiral,ringw
from dome import strut
from sanfr import face
OAK=(.50,.36,.23);PIN=(.62,.47,.31);TIL=(.56,.54,.50);STO=(.52,.50,.47);G=0;U=3.5;T=6.75;HG=3.2;HU=2.9;HC=2.55;GY=-.90;EXT=19;T8=tan(pi/8)
A=5.9;KH=A*T8;D=A-KH;AO=A+.40;C=1.75;CD=1.025;CO=C+.14;VO=8.05;IN=1.87   # the walls inside: from the middle to a side, half a side, what a slanting side cuts off; the stair hall; the edge of the porch; where the outer rooms begin
P0,P1=-.50,-.62   # the partitions stand like the sails of a mill, so that every door in the middle finds its own room
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HG:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
fl,bl,br,fr=(-A,-IN,P0,A),(-A,-IN,-A,P1),(IN,A,-A,-P0),(IN,A,-P1,A);cut=lambda k,d=D:dict(kind=('cut',{k:d}));MID=dict(kind=('cut',{i:CD for i in range(4)}))
FC=[-A+D*.27,-A+D*.73];W_=.336   # windows of the slanting sides, along x: wider in truth, by the slant
dg=lambda r,w,q,lo,hi:[(r,w,q*c-W_,q*c+W_,lo,hi,1) for c in FC]
XP=-4.04   # between dressing room and bath
_s=lambda a,b,n:spiral.plan(a,b,0.,0.,.95,125,s=1,n=n,frame='oak#6b5845',mt='oak#a59078',hr='oak#5e4c3c',bal=1,r0=.07)
PLAN=dict(H=HG,tx=.10,u0=.73,hdri='lakeside',style='octa',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,0,17,17],path=[0,0,10],foot=[0,0,12.4,12.4],rooms=[
 R('hall','Entry hall',-C,C,IN,A,OAK,.05),R('stair','Stair hall',-C,C,-C,C,OAK,.1),R('parlor','Parlor',*fl,OAK,.6),R('lib','Library',*bl,OAK,2.6),R('kitchen','Kitchen',*br,PIN,-2.6),R('dining','Dining room',*fr,OAK,-.6),
 R('bhall','Back hall',-.62,C,-A,-IN,TIL,pi),R('wc','Guest bathroom',-C,-.74,-A,-3.95,TIL,pi),R('closet','Coat closet',-C,-.74,-3.83,-IN,TIL,pi/2),
 R('landu','Stair hall, Level 2',-C,C,-C,C,OAK,.1,U,HU),R('main','Main bedroom',*fl,OAK,.6,U,HU),R('dress','Dressing room',-A,XP-.06,-A-KH-XP+.08,P1,OAK,1.2,U,HU),R('mbath','Main bathroom',XP+.06,-IN,-A,P1,TIL,2.9,U,HU),
 R('two','Blue bedroom',*br,OAK,-2.6,U,HU),R('three','Garden bedroom',*fr,OAK,-.6,U,HU),R('nook','Sewing and reading nook',-C,C,IN,A,OAK,.05,U,HU),R('bath','Bathroom',-C,.62,-A,-IN,TIL,pi,U,HU),R('clos','Closet',.74,C,-A,-IN,OAK,pi/2,U,HU),
 R('cup','Lookout',-C,C,-C,C,OAK,.3,T,HC),
 R('porch','Porch all the way round',-VO,VO,-VO,VO,PIN,.05,G,2.6)],
 win=[(0,2,-1.10,-.74,.30,2.30,1),(0,2,.74,1.10,.30,2.30,1),*dg(2,2,1,.55,2.70),(2,1,.88,1.72,.55,2.70,1),*dg(3,0,1,.55,2.70),(3,1,-1.72,-.88,.55,2.70,1),*dg(4,0,-1,1.15,2.70),(4,3,-1.72,-.88,1.15,2.70,1),*dg(5,2,-1,.55,2.70),(5,3,.88,1.72,.55,2.70,1),(7,0,-1.50,-1.0,1.45,2.30,1),
  *dg(10,2,1,.50,2.35),(10,1,.88,1.72,.50,2.35,1),(11,0,FC[0]-W_,FC[0]+W_,.50,2.35,1),(11,1,-1.72,-.88,.50,2.35,1),(12,0,FC[1]-W_,FC[1]+W_,1.05,2.35,1),*dg(13,0,-1,.50,2.35),(13,3,-1.72,-.88,.50,2.35,1),*dg(14,2,-1,.50,2.35),(14,3,.88,1.72,.50,2.35,1),
  (15,2,-1.27,-.43,.50,2.35,1),(15,2,.43,1.27,.50,2.35,1),(16,0,-1.27,-.57,1.05,2.35,1),(17,0,.90,1.60,1.05,2.35,1),
  *[(18,w,-.46,.46,.98,2.22,1) for w in range(4)],*[(18,w,q*1.2375-.325,q*1.2375+.325,.98,2.22,1) for w in(0,2) for q in(-1,1)]],
 trans=[(0,1,2.8,3),(1,2,2.66,3),(1,4,2.66,3),(1,6,2.66,3),(9,10,2.54,3),(9,13,2.54,3),(9,16,2.54,3),(9,15,2.62,3)],doors=[(0,19,-.52,.52,2.30),(0,1,-.46,.46,2.35),(0,2,3.1,4.3,2.35),(0,5,3.1,4.3,2.35),(1,2,-.35,.49,2.2),(1,4,-.49,.35,2.2),(1,6,-.42,.42,2.2),(2,3,-3.05,-2.10,2.2),(4,5,2.10,3.05,2.2),(4,6,-3.4,-2.5,2.2),(6,7,-4.95,-4.17,2.1),(6,8,-3.25,-2.45,2.1),(6,19,.13,1.05,2.25),
  (9,10,-.35,.49,2.1),(9,13,-.49,.35,2.1),(9,15,-.44,.44,2.2),(9,16,-.44,.40,2.1),(10,11,-5.72,-4.90,2.1),(10,12,-2.85,-2.03,2.1),(13,17,-3.3,-2.48,2.1),(14,15,2.7,3.55,2.1)],
 out={19:(5,)},bare=[],sky=[],stairs=[_s(1,9,18),_s(9,18,17)],
 round={1:MID,9:MID,18:MID,2:cut(3),10:cut(3),3:cut(0),4:cut(1),13:cut(1),5:cut(2),14:cut(2),11:cut(0,-A*-1+XP-.06-.02),12:cut(0,-KH-XP-.06),19:dict(kind=('cut',{i:VO*(1-T8) for i in range(4)}),hole=(0.,0.,AO,8),dw={0:2,6:0})})
KI=len(PLAN['rooms'])
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar stair hall',-C,C,-C,C,STO,0,'plain'),('game','Music and games room',*fl,OAK,.6,'fin'),('mech','Furnace room',*br,Bs.CO,-2.6,'raw'),('laun','Laundry',-C,C,IN,A,TIL,.05,'plain'),('root','Root cellar',*fr,STO,-.6,'vault'),('wine','Preserves and wine',*bl,STO,2.6,'vault')],
 [(0,1,-.35,.49,2.05),(0,2,-.49,.35,2.05),(0,3,-.42,.42,2.05),(3,4,2.7,3.55,2.05),(1,5,-3.05,-2.10,2.05)],_s(0,1,13))
PLAN['round'].update({KI:MID,KI+1:cut(3),KI+2:cut(1),KI+4:cut(2),KI+5:cut(0)})
YW=6.52;RE=AO+.82;YE=6.64;RS=.155;YR=YE+(RE-CO)*RS;TT=T+HC+.12;PE=8.32;PH,PL_=3.16,2.74   # top of the wall; the main roof: its edge, height there, slope, height at the lookout; top of the lookout; the porch roof: edge, height at the wall and at the edge
nf=lambda k:np.array([cos(k*pi/4),0,sin(k*pi/4)]);tf=lambda k:np.array([-sin(k*pi/4),0,cos(k*pi/4)])
def facing(n):return int(round(np.arctan2(n[1],n[0])/(pi/4)))%8
def opens(tw):   # every opening in the outer walls: which of the eight sides, from, to (along it), bottom, top
    o=[]
    for r,w,a,b,lo,hi,_ in PLAN['win']+[(0,2,-.52,.52,0,2.30,0),(6,0,.13,1.05,0,2.25,0)]:
        if r in PLAN['round']:p,n=tw.SIDE(r,w).at([a,b,(a+b)/2],0);k=facing(-n[2]);p=p[:2]
        else:z=A if w==2 else -A;p=np.array([(a,z),(b,z)]);k=2 if w==2 else 6
        t=tf(k);u=sorted(float(q[0]*t[0]+q[1]*t[2]) for q in p);y=tw.Y0[r];o.append((r,k,*u,y+lo,y+hi))
    return o
def eight(PL,w,ap,y0,y1,ops=(),col=(.8,.8,.8)):   # a ring of eight upright walls
    L=2*ap*T8
    for k in range(8):
        n,t=nf(k),tf(k);s=1 if np.cross(t,(0,-1.,0))@n<0 else -1;o=n*ap-t*s*L/2;h=[]
        for r,q,a,b,lo,hi in ops:
            if q!=k or lo>=y1-.02 or hi<=y0+.02:continue
            a,b=(a,b) if s>0 else (-b,-a);h.append((a+L/2,b+L/2,max(0,y1-hi),min(y1-lo,y1-y0)))
        PL.append((EXT,w,(o[0],y1,o[2]),tuple(t*s),(0,-1.,0),L,y1-y0,tuple(n),col,h))
def planes(PL,wins,doors,tw):
    o=opens(tw);eight(PL,23,AO,GY,-.10);eight(PL,20,AO,-.10,YW,[q for q in o if q[0]!=18]);eight(PL,20,CO,YR-.12,TT,[q for q in o if q[0]==18])
    for k in range(8):
        n,t=nf(k),tf(k);q=lambda ap,y,s:tuple(n*ap+t*s*ap*T8+np.array([0,y,0]))
        face(PL,[q(CO-.02,YR,-1),q(CO-.02,YR,1),q(RE,YE,1),q(RE,YE,-1)]);face(PL,[q(AO-.02,PH,-1),q(AO-.02,PH,1),q(PE,PL_,1),q(PE,PL_,-1)]);face(PL,[(0,TT+1.02,0),q(CO+.46,TT+.12,1),q(CO+.46,TT+.12,-1)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SH='trenc'
    def at(k,s,ap,y):n,u=nf(k),tf(k);p=n*ap+u*s;return (p[0],y,p[2])
    def b_(k,s,ap,y,w,h,d,mat='ext'):B(w,h,d,at(k,s,ap,y),mat,ry=pi/2-k*pi/4)   # a block on one of the eight sides: s along it, its middle ap from the middle of the house
    def ring(ap,y,h,d,mat='ext',ks=range(8)):[b_(k,0,ap-d/2,y,2*ap*T8,h,d,mat) for k in ks]   # a board all the way round, its face ap away
    def under(r0,y0,r1,y1,mat='ext'):   # the boarded underside of a roof
        m=t.g(EXT,mat) if mat!='ext' else t.m
        for k in range(8):
            P=np.array([at(k,-r0*T8,r0,y0),at(k,r0*T8,r0,y0),at(k,r1*T8,r1,y1),at(k,-r1*T8,r1,y1)]);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);F=np.array([[0,1,2],[0,2,3]]);F,n=(F,n) if n[1]<0 else (F[:,::-1],-n);m.add(mat,P,F,np.zeros((4,2)),N=np.tile(n,(4,1)))
    def dress(T_,w,a,b,lo,hi,at_,gl,q=1.,shut=1,head=1):   # q: how much shorter things along a slanting wall are drawn, so that they come out right
        ba=T_.bar;c=(a+b)/2;W=b-a;m=(lo+hi)/2;h=hi-lo;gl.append((w,a,b,lo,hi,at_-(.09 if w>1 else -.09)))
        for u in(a+.02*q,b-.02*q):ba(w,u,m,at_,-.075,.04*q,h,.03)
        for y in(lo+.02,hi-.02):ba(w,c,y,at_,-.075,W,.04,.03)
        ba(w,c,m,at_,-.07,W,.045,.04);ba(w,c,m,at_,-.07,.026*q,h,.03)
        for u in(a-.05*q,b+.05*q):ba(w,u,m,at_,.018,.10*q,h+.02,.045)
        for u,l in((a+.006*q,.012*q),(b-.006*q,.012*q)):ba(w,u,m,at_,-.07,l,h,.14)
        for y in(lo+.006,hi-.006):ba(w,c,y,at_,-.07,W,.012,.14)
        ba(w,c,lo-.035,at_,.045,W+.26*q,.055,.13)
        if head:ba(w,c,hi+.10,at_,.024,W+.20*q,.18,.055);ba(w,c,hi+.205,at_,.06,W+.34*q,.045,.13);[ba(w,u,hi+.12,at_,.06,.06*q,.13,.075) for u in(a-.05*q,b+.05*q)]
        if shut:
            sw=min(.36,(b-a)/q/2)*q
            for e in(-1,1):
                u=c+e*(W/2+.10*q+sw/2+.01*q);[ba(w,u+f*(sw/2-.028*q),m,at_,.028,.055*q,h+.02,.035,SH) for f in(-1,1)];[ba(w,u,y,at_,.028,sw-.10*q,hh,.035,SH) for y,hh in((lo+.045,.09),(m,.07),(hi-.035,.07))]
                n=max(4,round(h/.105))
                for i in range(n):
                    y=lo+.09+(h-.16)*(i+.5)/n
                    if abs(y-m)>.05:ba(w,u,y,at_,.024,sw-.10*q,.075,.014,SH)
    Y0=[r[8] for r in PLAN['rooms']]
    for r,w,a,b,lo,hi,n in PLAN['win']:
        z=PLAN['rooms'][r];lo+=Y0[r];hi+=Y0[r];o_=.14 if r==18 else AO-A;k=(z[4]-o_,z[2]-o_,z[5]+o_,z[3]+o_)[w];sl=r in PLAN['round'] and w in(0,2) and not(r==18 and abs(a+b)<.1);q=sqrt(.5) if sl else 1.;gl=[]
        if r in PLAN['round']:dress(Trim(g,(EXT,100+10*r+w),GY),w,a,b,lo,hi,k,gl,q,r!=18,r!=18);glass.append(('r',r,*gl[0]))
        elif r==0:
            gl=[];c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,k-.09));[bar(w,u,m,k,-.075,.04,hi-lo,.03) for u in(a+.02,b-.02)];[bar(w,c,y,k,-.075,b-a,.035,.03) for y in np.linspace(lo+.02,hi-.02,5)];[bar(w,u,m,k,-.07,.012,hi-lo,.14) for u in(a+.006,b-.006)];bar(w,c,lo-.17,k,.02,b-a+.04,.26,.04)
        else:dress(t,w,a,b,lo,hi,k,glass,1.,r in(15,),1)
    # the front door between its narrow windows: pilasters, a deep head
    for x in(-1.20,-.63,.63,1.20):B(.14 if abs(x)>1 else .12,2.42,.06,(x,1.21,AO+.03));B(.17,.07,.09,(x,2.40,AO+.045));B(.17,.16,.08,(x,.08,AO+.04))
    B(2.66,.24,.07,(0,2.56,AO+.035));B(2.86,.06,.17,(0,2.71,AO+.085))
    for x in(.07,1.11):B(.12,2.37,.05,(x,1.185,-AO-.025))
    B(1.30,.16,.055,(.59,2.36,-AO-.028));B(1.40,.05,.12,(.59,2.46,-AO-.06))
    # base course, a belt over the porch roof, quoins at the eight corners
    ring(AO+.05,-.08,.16,.05);ring(AO+.035,PH+.14,.12,.035)
    for k in range(8):
        a=(k+.5)*pi/4;r=AO/cos(pi/8);n=20
        for i in range(n):
            y=.10+i*(YW-.55-.10)/n+.14
            if PH-.24<y<PH+.24:continue
            for e in(-1,1):kk=k if e>0 else (k+1)%8;l=.30 if (i+(e>0))%2 else .20;b_(kk,e*(AO*T8-l/2+.008),AO+.010,y,l,.265,.028)
    # the main cornice: a frieze, long scrolled brackets in pairs, a wide boarded eave with a gutter
    ring(AO+.04,YW-.24,.40,.04);ring(AO+.09,YW-.45,.05,.09);under(AO,YW-.03,RE,YW-.03);ring(RE,YE-.09,.17,.05);ring(RE+.06,YE-.01,.06,.12)
    for k in range(8):
        for s in(-2.28,-2.08,-.72,-.52,.52,.72,2.08,2.28):
            for i in range(5):d=.62-.115*i;b_(k,s,AO+.04+d/2,YW-.075-.088*i,.075,.09,d)
            b_(k,s,AO+.075,YW-.56,.085,.10,.075)
    # the lookout: pilasters at its corners, sills, a cornice on small brackets, a finial
    for k in range(8):
        L=CO*T8
        for e in(-1,1):b_(k,e*(L-.05),CO+.012,(YR+TT)/2,.11,TT-YR,.03)
        for s in(-.52,0,.52):[b_(k,s,CO+.03+(.34-.09*i)/2,TT-.07-.07*i,.055,.07,.34-.09*i) for i in range(3)]
    ring(CO+.03,YR+.07,.14,.03);ring(CO+.03,TT-.10,.18,.03);under(CO,TT-.01,CO+.46,TT-.01);ring(CO+.46,TT+.055,.13,.05);ring(CO+.50,TT+.115,.05,.09)
    t.lathe([(0,0),(.20,0),(.16,.06),(.07,.10),(.05,.18),(.12,.27),(.15,.36),(.11,.46),(.04,.54),(.03,.70),(.055,.76),(.02,.84),(.008,1.25),(0,1.26)],(0,TT+.98,0),16)
    # two chimneys where the fireplaces stand back to back
    for x,z in((-3.95,(P0+P1)/2),(3.95,-(P0+P1)/2)):
        y0=YE+(RE-3.95)*RS-.35;B(.95,1.95,.56,(x,y0+.97,z),'brickt');[B(.95+.08*i,.085,.56+.08*i,(x,y0+1.60+.085*i,z),'brickt') for i in(1,2,3)];B(1.22,.06,.84,(x,y0+1.93,z),'concr');[t.lathe([(0,0),(.105,0),(.09,.10),(.082,.36),(.11,.40),(.11,.45),(0,.45)],(x+o,y0+1.96,z),10,'terra') for o in(-.26,.26)]
    # the porch: floor boards, lattice below, square posts with caps, scrolled brackets, a rail of flat sawn balusters
    m=t.g(EXT,'cedar');bw=.142;n=int((VO-AO)/bw)
    for i in range(n+1):
        r0,r1=AO+(VO-AO)*i/(n+1)+.004,AO+(VO-AO)*(i+1)/(n+1)-.004
        for k in range(8):P=np.array([at(k,-r0*T8,r0,-.012),at(k,r0*T8,r0,-.012),at(k,r1*T8,r1,-.012),at(k,-r1*T8,r1,-.012)]);c=.93+.12*((i*5+k*3)%7)/6;F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(P[1]-P[0],P[2]-P[0])[1]>0 else F[:,::-1];m.add('cedar',P,F,np.zeros((4,2)),(c,c,c),np.tile((0,1.,0),(4,1)))
    under(AO,-.05,VO,-.05,'black');ring(VO+.02,-.09,.17,.04);ring(VO+.04,-.012,.035,.09)
    PR=VO-.10;NS=4;SW=.98   # posts stand this far out; the steps
    fronts={2:0.,6:.59}   # where the steps are: the side, and the place along it
    under(AO,PH-.09,PE-.02,PL_-.09);ring(PE,PL_-.04,.15,.05);ring(PE+.05,PL_+.02,.05,.10);ring(PR+.07,PL_-.20,.22,.14)
    def post(p,ry):
        x,z=p;B(.15,2.55,.15,(x,1.265,z),ry=ry);B(.21,.24,.21,(x,.12,z),ry=ry);B(.20,.04,.20,(x,.26,z),ry=ry);B(.21,.05,.21,(x,2.32,z),ry=ry);B(.18,.04,.18,(x,2.26,z),ry=ry);B(.19,.04,.19,(x,1.00,z),ry=ry)
    def rail(k,a,b):
        L=b-a;c=(a+b)/2;b_(k,c,PR,.965,L,.055,.09);b_(k,c,PR,.92,L,.04,.05);b_(k,c,PR,.115,L,.05,.05);n=round(L/.125)
        for i in range(n):
            s=a+L*(i+.5)/n;b_(k,s,PR,.52,.030,.76,.022);b_(k,s,PR,.64,.066,.20,.022);b_(k,s,PR,.36,.052,.12,.022)
    for k in range(8):
        L=PR*T8;a=(k+.5)*pi/4;post((PR/cos(pi/8)*cos(a),PR/cos(pi/8)*sin(a)),pi/2-a);n=nf(k);s0=fronts.get(k);ps=[-1.10,1.10] if s0 is None else [s0-SW-.02,s0+SW+.02]
        for s in ps:p=at(k,s,PR,0);post((p[0],p[2]),pi/2-k*pi/4)
        q=[-L+.03,*ps,L-.03]
        for i in range(3):
            if s0 is not None and i==1:continue
            rail(k,q[i]+.075,q[i+1]-.075)
        for i in range(3):   # the brackets, left and right of every post
            for s,e in((q[i]+.075,1),(q[i+1]-.075,-1)):
                for j in range(6):th=j/5*pi/2;l=.34*(1-sin(th))+.03;b_(k,s+e*l/2,PR,PL_-.335-.058*j,l,.06,.045)
        t_=nf(k)*(VO-.02);
        for s in np.linspace(-VO*T8+.06,VO*T8-.06,5):b_(k,s,VO-.03,(GY-.17)/2,.09,-GY-.17,.05)
        b_(k,0,VO-.09,(GY-.17)/2,2*VO*T8-.12,-GY-.17,.02,'black');b_(k,0,VO-.03,GY+.05,2*VO*T8-.02,.09,.05);n_=46
        for i in range(n_):
            for e in(-1,1):
                s=-VO*T8+.08+(2*VO*T8-.16)*(i+.5)/n_;o=K.M();vic.bx(o,'ext',.022,(-GY-.22)*1.30,.008,(0,0,0),rz=e*.70);t.m.merge(o,at(k,s,VO-.055-.006*e,(GY-.17)/2),ry=pi/2-k*pi/4)
    RI=-GY/(NS+1)
    for q,c in((1,0.),(-1,.59)):   # the steps, front and back, between solid cheeks with a rail
        t.steps(c-SW+.10,c+SW-.10,q*VO,q,NS,'cedar')
        for e in(-1,1):
            x=c+e*(SW+.02);zz=q*(VO+.30*NS+.02);B(.15,1.10,.15,(x,GY+.55,zz));B(.21,.05,.21,(x,GY+1.12,zz));t.lathe([(0,0),(.05,0),(.035,.03),(.07,.09),(.075,.13),(.05,.18),(0,.20)],(x,GY+1.14,zz),12)
            za,zb=q*(PR+.08),zz-q*.075;ya,yb=.0-RI*.2,GY+RI*.55
            for h,w,h_ in((.965,.09,.055),(.92,.05,.04),(.115,.05,.05)):strut(t.m,'ext',(x,ya+h,za),(x,yb+h,zb),(0,1,0),w,h_)
            n=9
            for i in range(n):f=(i+.5)/n;z=za+(zb-za)*f;y=ya+(yb-ya)*f;B(.022,.76,.030,(x,y+.52,z));B(.022,.20,.066,(x,y+.64,z));B(.022,.12,.052,(x,y+.36,z))
            for i in range(NS):y=-RI*(i+1);B(.06,y-GY+.02,.31,(c+e*(SW-.07),(y+GY)/2,q*(VO+.17+.30*i)))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)}
    for n,x,z,r in(('parlor',-3.6,2.0,.46),('dining',3.6,2.6,.42),('lib',-3.3,-2.6,.40),('hall',0,4.0,.34),('main',-3.6,2.0,.38)):i=I[n];vic.medallion(g((i,4),'white'),x,Y0[i]+HH[i],z,r)
REG=dict(n='Octagon house',model='Eight-sided house',style='Octagon house',look=0,after='afram',heat='rad()',tp="[('bt_porc','#f4efe4')]",ent=['porch',0,7.0,0],
 note='In 1848 a lecturer named Orson Fowler wrote a book that told people to build houses with eight sides. An eight-sided wall holds more room than a square one of the same length, he said, and lets in more light. For about ten years Americans tried it, and then they went back to corners that fit their furniture.',
 hs=dict(sky='sky2',yr=1854,sz='Large',r0=0,d='Eight equal sides, a porch all the way round, and a winding stair in the middle that climbs from the cellar to a glass lookout on the roof. Parlor, library, dining room and kitchen each have a slanting wall of windows; three bedrooms above.'),
 lot="""n='Octagon house',D=17.8,gy=.90,dx=9.6,px=0,front=(0,9.2),drive=(2.0,1.4),ground='lawn',yard='octa',lab=13.0,letter='mblack',
  body=[(-6.04,6.04,-2.5,2.5),(-5.27,5.27,-3.27,3.27),(-4.27,4.27,-4.27,4.27),(-3.27,3.27,-5.27,5.27),(-2.5,2.5,-6.04,6.04)],flat=[(-7.85,7.85,-3.25,3.25),(-6.9,6.9,-4.2,4.2),(-6.0,6.0,-5.1,5.1),(-5.1,5.1,-6.0,6.0),(-4.2,4.2,-6.9,6.9),(-3.25,3.25,-7.85,7.85)],
  step=[(-.88,.88,7.85,9.05,-.02,-.90),(-.29,1.47,-9.05,-7.85,-.90,-.02)],
  low=[],path=[(0,10.9),(0,10.1),(0,9.0)],back=[(.59,-11.0),(.59,-10.2),(.59,-9.4)],wstep=[(-.88,.88,7.7,10.6),(-.29,1.47,-10.6,-7.7)],edge=[(-7.85,7.85,-3.25,3.25),(-6.9,6.9,-4.2,4.2),(-6.0,6.0,-5.1,5.1),(-5.1,5.1,-6.0,6.0),(-4.2,4.2,-6.9,6.9),(-3.25,3.25,-7.85,7.85)],
  lamps=[(-.98,6.2,2.0,.6)],park=[('car_classic',9.6,1.2,'#3f5a52',0,.0)]""",
 yard="")
