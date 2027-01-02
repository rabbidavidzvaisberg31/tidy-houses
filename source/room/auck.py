"""A New Zealand bay villa of about 1905: one floor of painted weatherboards under an iron roof, a gabled wing with a slanted bay beside a deep verandah with a rounded roof and fretwork, one long hall down the middle, a lean-to with
a sunroom behind, and a washhouse by the back porch. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,atan2
from ext import *
from dome import strut
G=0;H=3.35;GY=-.60;WOOD='white';HL=2.50
OAK=(.50,.36,.22);TIL=(.72,.70,.66);DCK=(.56,.48,.40);CON=(.52,.51,.49)
A,B_=-5.9,5.9;XH=.9;ZB,ZF,ZW=-6.0,5.0,6.7;E=.14;CX=-3.47
CUT=.62;BX0,BX1=CX-1.65,CX+1.65;BZ0,BZ1=ZW+.16,ZW+1.16;BC=CX;KN=('bay',CUT);YB=3.06
OV=.36;SL=.70;WT=3.62;YE=WT-OV*SL;X0,X1,Z0,Z1,Z2=A-E,B_+E,ZB-E,ZF+E,ZW+E;XL,XR_,RB,RF,RW=X0-OV,X1+OV,Z0-OV,Z1+OV,Z2+.50
HD=(RF-RB)/2;RZ=(RF+RB)/2;RY=YE+HD*SL;WG=CX-XL;RG=YE+WG*SL;LB=-9.10;LZ=LB-E;LS=.17;LT=3.34;LE=LT-LS*(Z0-LZ);VZ=7.02;VP=6.90
WX,WB=3.0,-11.9;KX=(WX+B_)/2;KH=B_+E-KX;KE=2.50;KS=.52;KR=KE+KH*KS
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
r_=lambda q:ID[q]
R('hall','Long hall',-XH,XH,ZB,ZF,OAK,0);R('parlor','Front parlor',A,-1.04,2.1,ZW,OAK,.4);R('bay','Bay window',BX0,BX1,BZ0,BZ1,OAK,pi-.01,G,2.95);R('dining','Dining room and library',A,-1.04,-1.90,1.96,OAK,.5);R('kitchen','Kitchen',A,-1.04,ZB,-2.04,OAK,.5)
R('main','Verandah bedroom',1.04,B_,.90,ZF,OAK,-.5);R('bath','Bathroom',1.04,B_,-1.30,.76,TIL,-1.5);R('two','Garden bedroom',1.04,B_,ZB,-1.44,OAK,-.5)
R('sun','Sunroom',A,XH,LB,Z0,OAK,.1,G,HL);R('wc','Back bathroom',1.04,2.86,LB,Z0,TIL,0,G,HL);R('three','Bunk room',3.0,B_,LB,Z0,OAK,-.5,G,HL);R('wash','Washhouse',WX,B_,WB,LZ,CON,-1.,G,2.35)
EXT=len(RM)
R('ver','Front verandah',-.90,X1-.02,Z1,VZ,DCK,0,G,3.02);R('deck','Back porch',A,WX-E,-11.3,LZ,DCK,pi,G,2.6)
W=[];D=[]
def win(i,w,c,hw,y0,y1,n=1):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
win('hall',2,(-.71,.71),.13,.72,2.12);win('bay',2,(BC-.46,BC+.46),.36,.62,2.62);[win('bay',w,(BZ0+.52,),.29,.62,2.62) for w in(1,3)]
win('parlor',1,(4.4,),.48,.62,2.62);win('dining',1,(-.85,.95),.46,.62,2.62);win('kitchen',1,(-3.25,-4.85),.50,1.12,2.50,2);win('main',2,(2.62,4.42),.50,.50,2.62);win('main',3,(2.95,),.48,.62,2.62);win('bath',3,(-.27,),.40,1.15,2.55);win('two',3,(-2.75,-4.65),.48,.62,2.62)
win('sun',0,(-4.25,),1.35,.85,2.22,4);win('sun',0,(.05,),.60,.85,2.22,2);win('sun',1,(-7.62,),.95,.85,2.22,3);win('wc',0,(1.95,),.36,1.20,2.15);win('three',3,(-7.62,),.62,.85,2.20,2);win('wash',3,(-10.6,),.50,1.10,2.05,2);win('wash',0,(4.45,),.45,1.10,2.05,2)
door('hall','ver',0,.48,2.15);door('hall','parlor',2.95,.45,2.10);door('hall','main',2.95,.45,2.10);door('hall','dining',-.55,.45,2.10);door('hall','bath',-.27,.42,2.10);door('hall','kitchen',-3.9,.45,2.10);door('hall','two',-3.9,.45,2.10);door('hall','sun',0,.46,2.10)
door('parlor','bay',CX,1.45,2.72);door('dining','kitchen',-1.80,.45,2.10);door('kitchen','sun',-2.1,.45,2.10);door('sun','wc',-7.62,.40,2.05);door('two','three',4.45,.44,2.05);door('sun','deck',-1.72,.72,2.15);door('wash','deck',-10.45,.44,2.0)
PLAN=dict(clip=99.,H=H,tx=.085,u0=.73,hdri='je_gray_park',style='auck',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-1,16,18],path=[0,0,12.],foot=[0,-2.2,15.,20.],rooms=RM,win=W,doors=D,out={i:(5,) for i in range(EXT,len(RM))},bare=[],sky=[],stairs=[],
 round={r_('bay'):dict(kind=KN)},trans=[(r_('hall'),r_('ver'),2.82,3)]+[(r_('hall'),r_(k),2.72,2) for k in('parlor','main','dining','bath','kitchen','two')],under={r_('wash'):'raw'})
WX0,WX1=BX0-.17,BX1+.17
def face(PL,P,w=22,col=None):   # one flat piece of roof with any outline
    P=np.array(P,float);n=np.zeros(3)
    for a,b in zip(P,np.roll(P,-1,0)):n+=np.cross(a,b)
    n/=np.linalg.norm(n);n=n if n[1]>0 else -n;v=np.array([0,-1.,0]);v-=n*(v@n);v/=np.linalg.norm(v);u=np.cross(v,n);u=u if np.allclose(np.cross(u,v),-n,atol=1e-6) else -u
    a,b=P@u,P@v;o=P[0]+u*(a.min()-a[0])+v*(b.min()-b[0]);PL.append((EXT,w,tuple(o),tuple(u),tuple(v),float(np.ptp(a)),float(np.ptp(b)),tuple(n),col or ROOF,[],[(float(p-a.min()),float(q-b.min())) for p,q in zip(a,b)]))
def bayq(off,z=None):   # the corners of the bay's outline, so far outside its inner face; the two at the house cut off at z
    V_=[np.array(v,float) for v in((BX0,BZ0),(BX1,BZ0),(BX1-CUT,BZ1),(BX0+CUT,BZ1))];n=[]
    for i in range(4):t=V_[(i+1)%4]-V_[i];t/=hypot(*t);n.append(np.array([t[1],-t[0]]))
    q=[V_[i]+(n[i-1]+n[i])/(1+n[i-1]@n[i])*off for i in range(4)]
    if z is not None:
        for a,b in((0,3),(1,2)):q[a]=q[b]+(q[a]-q[b])*((z-q[b][1])/(q[a][1]-q[b][1]))
    return q
VR=[(Z1,3.24)]+[(6.40+.62*sin(t),2.33+.62*cos(t)*1.0+.02) for t in np.linspace(.14,pi/2-.06,8)]   # the verandah's roof from the wall to its rounded edge
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,doors,EXT);T=s.wall;b=-.10
    for w,p,q,at in((0,X0,X1,LZ),(1,LZ,Z2,X0),(3,LZ,Z1,X1),(2,CX+2.57,X1,Z1),(3,Z1,Z2,CX+2.57)):T(w,3,p,q,GY,b,at)
    T(1,0,Z0,Z2,b,WT,X0);T(3,0,Z0,Z1,b,WT,X1);T(2,0,CX+2.57,X1,b,WT,Z1);T(3,0,Z1,Z2,b,WT,CX+2.57);T(0,0,X0,X1,LE,WT,Z0)
    for p,q in((X0,WX0),(WX1,CX+2.57)):T(2,3,p,q,GY,b,Z2);T(2,0,p,q,b,YB,Z2)
    T(2,0,X0,CX+2.57,YB,WT,Z2);h=2.57*SL;T(2,1,X0,CX+2.57,WT,WT+h,Z2,[(0,h),(5.14,h),(2.57,0)])
    tw.wall(r_('bay'),3,GY,b,sides=(1,2,3));tw.wall(r_('bay'),0,b,YB,sides=(1,2,3))
    T(0,0,X0,WX-E,b,LE,LZ);T(0,0,WX-E,X1,2.37,LE,LZ)   # none inside the washhouse
    for w,at in((1,X0),(3,X1)):T(w,0,LZ,Z0,b,LE,at);h=LT-LE;T(w,0,LZ,Z0,LE,LT,at,[(0,h),(Z0-LZ,h),(Z0-LZ,0)])
    # the big roof: a hip with the gabled wing running out of it, all at one slope
    p=lambda x,z,y=None:(x,y if y is not None else YE+SL*min(x-XL if x<0 else XR_-x,z-RB,RF-z),z);a,c=XL+HD,XR_-HD;v=(CX,RG,RF-WG);e=(CX+WG,YE,RF)
    face(PL,[(XL,YE,RB),(a,RY,RZ),v,(CX,RG,RW),(XL,YE,RW)]);face(PL,[(a,RY,RZ),(c,RY,RZ),(XR_,YE,RF),e,v]);face(PL,[v,e,(CX+WG,YE,RW),(CX,RG,RW)]);face(PL,[(a,RY,RZ),(c,RY,RZ),(XR_,YE,RB),(XL,YE,RB)]);face(PL,[(XR_,YE,RB),(c,RY,RZ),(XR_,YE,RF)])
    o=.30;L=Z0-LZ+o+.3;s.slope((X0-.25,LT+.3*LS,Z0+.3),(1,0,0),X1-X0+.5,(0,-L*LS,-L),L*hypot(1,LS),(0,1,-LS))   # the lean-to
    for (z0,y0),(z1,y1) in zip(VR,VR[1:]):dz,dy=z1-z0,y1-y0;s.slope((CX+2.57,y0,z0),(1,0,0),X1+.16-CX-2.57,(0,dy,dz),hypot(dz,dy),(0,dz,-dy))
    a,b_,c,d=bayq(.42,Z2);yo,yi=YB+.16,YB+.62;q_=lambda q,y:(q[0],y,q[1]);T0,T1=(BX0+.60,yi,Z2),(BX1-.60,yi,Z2)
    face(PL,[q_(d,yo),q_(c,yo),T1,T0]);face(PL,[q_(a,yo),q_(d,yo),T0]);face(PL,[q_(b_,yo),T1,q_(c,yo)])
    # the washhouse
    zb=WB-E
    for w,p,q,at in((0,WX-E,X1,zb),(1,zb,LZ,WX-E),(3,zb,LZ,X1)):T(w,3,p,q,GY,b,at);T(w,0,p,q,b,KE,at)
    T(0,0,WX-E,X1,KE,KR,zb,[(0,KR-KE),(2*KH,KR-KE),(KH,0)]);g_=KH+.24;d=g_*hypot(1,KS)
    for q in(1,-1):s.slope((KX,KR,zb-.26),(0,0,1),Z0-zb+.0,(q*g_,-g_*KS,0),d,(q*KS,1,0))
P='white';F='trenc'
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    st=lambda p,q,w,h,mat=P:strut(g(EXT,mat),mat,np.array(p,float),np.array(q,float),(0,1.,0) if abs(np.array(q)-np.array(p))[1]<.9*np.linalg.norm(np.array(q,float)-np.array(p,float)) else (1.,0,.3),w,h)
    def dress(t,gl,w,a,b,lo,hi,at,n=1,big=True):   # a sash window: flat casings, a sill on blocks, a small cornice
        bar=t.bar;c=(a+b)/2;V=b-a;t.sash(gl,w,a,b,lo,hi,at,n,cross=n==1);[bar(w,a+V*i/n,(lo+hi)/2,at,-.066,.05,hi-lo,.036,P) for i in range(1,n)]
        for u in(a-.055,b+.055):bar(w,u,(lo+hi)/2,at,.018,.11,hi-lo+.02,.045,P)
        bar(w,c,lo-.04,at,.05,V+.28,.05,.12,P);bar(w,c,hi+.08,at,.022,V+.24,.15,.05,P)
        if big:bar(w,c,lo-.11,at,.02,V+.18,.09,.04,F);[bar(w,u,lo-.11,at,.045,.06,.09,.07,P) for u in(a,b)];bar(w,c,hi+.08,at,.052,V+.06,.055,.012,F);bar(w,c,hi+.175,at,.055,V+.34,.045,.12,P);bar(w,c,hi+.215,at,.04,V+.24,.03,.08,P)
    for (w,a,b,lo,hi,at),q in zip(wins,[q for q in W if q[0]!=r_('bay')]):
        dress(t,glass,w,a,b,lo,hi,at,q[6],b-a<1.4 and at in(X0,X1,Z1) and lo<1 and b-a>.5 and not(w in(1,3) and a<Z0))
    AT=lambda w:(0,BX0-.14,BZ1+.14,BX1+.14)[w];ts={w:Trim(g,(EXT,100+10*r_('bay')+w),GY) for w in(1,2,3)}
    for r,w,a,b,lo,hi,_ in W:
        if r==r_('bay'):gl=[];dress(ts[w],gl,w,a,b,lo,hi,AT(w));glass.append(('r',r,*gl[0]))
    def course(y,h,d,mat=P,off=0.):   # one board running round the bay
        e=d+.14+off
        for w in(1,2,3):lo,hi=(BX0,BX1) if w==2 else (BZ0,BZ1);a_=lo-(e*.577 if w==2 else 0);ts[w].bar(w,(a_+hi+e*.577)/2,y,AT(w),off+d/2-.004,hi+e*.577-a_,h,d,mat)
    for w in(1,2,3):
        lo,hi=(BX0+CUT,BX1-CUT) if w==2 else (BZ0+.02,BZ1)
        for u in((lo+.05,hi-.05) if w==2 else (hi-.04,)):ts[w].bar(w,u,(YB+GY)/2,AT(w),.012,.10,YB-GY,.032,P)
        for a,b in([(BC-.82,BC-.10),(BC+.10,BC+.82)] if w==2 else [(BZ0+.23,BZ0+.81)]):ts[w].bar(w,(a+b)/2,.24,AT(w),.014,b-a+.04,.40,.028,P);ts[w].bar(w,(a+b)/2,.24,AT(w),.030,b-a-.10,.28,.014,F)
    course(-.07,.20,.05);course(.02,.04,.09);course(YB-.06,.20,.035);course(YB+.06,.06,.16);course(YB+.13,.07,.30);course(YB-.17,.035,.05,F)
    for w in(1,2,3):
        for u in(np.linspace(BX0+CUT+.06,BX1-CUT-.06,7) if w==2 else np.linspace(BZ0+.20,BZ1-.06,3)):[ts[w].bar(w,u,YB+.01-.06*i,AT(w),.035+(.17-.05*i)/2,.05,.06,.17-.05*i,P) for i in range(3)]
    for w,a,b,lo,hi,at in doors:
        if abs(at-Z1)<.02 and w==2:   # the front door: one wide frame round door, sidelights and fanlight
            for u in(-.92,-.52,.52,.92):bar(w,u if abs(u)<.9 else u*.985,1.45,at,.018,.08,2.90,.05,P)
            bar(w,0,3.02,at,.02,1.95,.12,.06,P);bar(w,0,2.20,at,.02,1.0,.06,.05,P);[bar(w,u,.34,at,.014,.30,.60,.03,P) for u in(-.71,.71)];[bar(w,u,.34,at,.032,.20,.44,.014,F) for u in(-.71,.71)];bar(w,0,-.02,at,-.05,.98,.05,.17,'pine');continue
        c=(a+b)/2;V=b-a
        for u in(a-.055,b+.055):bar(w,u,(lo+hi)/2,at,.018,.11,hi-lo+.02,.045,P)
        bar(w,c,hi+.075,at,.022,V+.26,.14,.055,P);bar(w,c,hi+.16,at,.05,V+.34,.04,.10,P);bar(w,c,lo-.021,at,-.07,V+.02,.05,.17,'pine')
    # ---- corner boards, the frieze under the eaves with paired brackets, gutters are drawn elsewhere
    for x,z,y in((X0,Z2,WT),(CX+2.57,Z2,WT),(X1,Z1,WT),(X0,Z0+.06,WT),(X1,Z0+.06,WT),(X0,LZ,LE),(X1,LZ,LE)):B(.15,y-b0,.15,(x-.06*np.sign(x-CX) if z==Z2 else x-.06*np.sign(x),(y+b0)/2,z-.06*np.sign(z)),P)
    for w,a,b,at in((1,Z0,Z2,X0),(3,Z0,Z1,X1),(2,CX+2.57,X1,Z1),(3,Z1,Z2,CX+2.57)):
        bar(w,(a+b)/2,YE+.08,at,.02,b-a,.24,.04,P)
        n=max(2,round((b-a)/.95))
        for i in range(n):
            for u in(-.07,.07):
                q=a+(b-a)*(i+.5)/n+u
                if w==2 or w==3 and a==Z1:continue
                [bar(w,q,YE-.03-.055*j,at,.04+(.25-.07*j)/2,.045,.055,.25-.07*j,P) for j in range(3)]
    for w,a,b,at in((1,LZ,Z2,X0),(3,LZ,Z1,X1),(0,X0,X1,LZ),(2,CX+2.57,X1,Z1)):bar(w,(a+b)/2,-.10,at,.02,b-a+.04,.16,.05,P)
    for a,b in((X0,WX0+.05),(WX1-.05,CX+2.57)):bar(2,(a+b)/2,-.10,Z2,.02,b-a,.16,.05,P)
    # ---- the gable of the wing: carved boards with drops, a collar with a fan over it, a turned finial
    zg=RW-.02;an=atan2(SL,1);k=hypot(1,SL)
    for e in(-1,1):
        L=WG*k;B(L+.02,.28,.045,(CX+e*WG/2,RG-WG*SL/2-.16,zg),P,rz=-e*an);B(L+.04,.055,.10,(CX+e*WG/2,RG-WG*SL/2+.005,zg),F,rz=-e*an);n=13
        for j in range(n):
            f=(j+.6)/n
            if f>.965:continue
            x=CX+e*WG*f;y=RG-WG*SL*f;B(.15,.15,.030,(x,y-.37,zg),P,rz=pi/4);B(.055,.055,.032,(x,y-.37,zg+.004),F,rz=pi/4);B(.07,.07,.018,(x,y-.17,zg+.03),F,rz=pi/4)
    hw=1.40;yc=RG-hw*SL-.30;B(2*hw-.2,.10,.06,(CX,yc,zg-.02),P);B(.11,1.55,.09,(CX,RG-.62,zg+.01),P);R0=.20
    for i in range(1,12):
        th=pi*i/12
        if i==6:continue
        l=min(.72,(RG-.36-yc)/(sin(th)+SL*abs(cos(th)))-.02)
        if l>R0+.06:st((CX+R0*cos(th),yc+.05+R0*sin(th),zg-.02),(CX+l*cos(th),yc+.05+l*sin(th),zg-.02),.034,.028,P if i%2 else F)
    for a in np.linspace(0,pi,9)[:-1]:st((CX+R0*cos(a),yc+.05+R0*sin(a),zg-.02),(CX+R0*cos(a+pi/8),yc+.05+R0*sin(a+pi/8),zg-.02),.04,.03)
    t.lathe([(0,0),(.055,0),(.055,.30),(.10,.36),(.06,.44),(.035,.80),(.075,.88),(.05,.98),(.015,1.18),(0,1.20)],(CX,RG-.10,zg+.01),12,P);t.lathe([(0,0),(.03,.05),(.06,.14),(.04,.22),(.05,.26),(0,.27)],(CX,RG-1.66,zg+.01),10,P)
    for u in np.arange(-2.25,2.26,.45):   # battens on the gable
        h=(2.57-abs(u))*SL-.10
        if h>.1:bar(2,CX+u,WT+h/2,Z2,.012,.05,h,.026,P)
    bar(2,CX,WT+.0,Z2,.03,5.14,.14,.06,P)
    # ridges and hips capped, three chimneys
    a,c=XL+HD,XR_-HD;cap=lambda p,q:st((p[0],p[1]+.02,p[2]),(q[0],q[1]+.02,q[2]),.20,.035,'steel')
    cap((a-.05,RY,RZ),(c+.05,RY,RZ));cap((c,RY,RZ),(XR_,YE,RF));cap((c,RY,RZ),(XR_,YE,RB));cap((a,RY,RZ),(XL,YE,RB));cap((a,RY,RZ),(CX,RG,RF-WG));cap((CX,RG,RF-WG),(CX,RG,RW));cap((KX,KR,WB-E-.26),(KX,KR,Z0-1.2))
    def chim(x,z,w,d,y0,y1,pots):
        B(w,y1-y0,d,(x,(y0+y1)/2,z),'brickt')
        for o,h,y in((.10,.10,y1-.34),(.05,.07,y1-.42),(.14,.12,y1-.04)):B(w+o,h,d+o,(x,y,z),'brickt')
        B(w+.06,.05,d+.06,(x,y1+.04,z),'concr')
        for i in range(pots):t.lathe([(0,0),(.13,0),(.14,.06),(.105,.10),(.10,.42),(.13,.46),(.13,.52),(.085,.52),(.085,.30),(0,.30)],(x+(i-(pots-1)/2)*.34,y1+.05,z),12,'#b5654a')
    chim(CX,2.03,1.05,.55,4.9,7.55,3);chim(3.4,.83,.72,.50,5.0,8.25,2);chim(-4.0,-1.97,.72,.50,4.6,8.10,2);B(.34,2.0,.34,(5.35,3.1,-9.55),'brickt');B(.42,.08,.42,(5.35,4.12,-9.55),'brickt');t.lathe([(0,0),(.11,0),(.085,.05),(.08,.32),(.10,.36),(.06,.36),(.06,.2),(0,.2)],(5.35,4.16,-9.55),10,'#b5654a')
    # ---- the verandah
    PX=[-.78,1.02,2.66,4.30,5.92];yb=2.42;vx0,vx1=CX+2.57,X1+.10
    def post(x,z):
        B(.13,.80,.13,(x,.40,z),P);B(.155,.05,.155,(x,.83,z),F);t.lathe([(0,.85),(.055,.85),(.066,.90),(.045,.95),(.058,1.02),(.062,1.20),(.045,1.72),(.060,1.78),(.045,1.83),(0,1.83)],(x,0,z),12,P);B(.13,yb-1.83+.10,.13,(x,(yb+.10+1.83)/2,z),P);B(.155,.04,.155,(x,1.86,z),F)
    def lace(p,q,al,at,rail=True):   # between two posts: a beam, a row of spindles, pierced brackets, a balustrade
        c=(p+q)/2;V=q-p-.13;pt=(lambda u,y_,o=0:(u,y_,at+o)) if al else (lambda u,y_,o=0:(at+o,y_,u));ry=0 if al else pi/2
        B(V,.045,.045,pt(c,yb-.24),P,ry=ry);k_=round(V/.11)
        for i in range(k_):B(.022,.20,.022,pt(c-V/2+V*(i+.5)/k_,yb-.13),P if i%2 else F,ry=ry)
        for s_ in(-1,1):
            e=c+s_*V/2;y=yb-.265
            arc=[pt(e-s_*(.42-.42*sin(u)),y-(.44-.44*cos(u))) for u in np.linspace(.06,pi/2,7)];[st(i_,j_,.032,.032) for i_,j_ in zip(arc,arc[1:])]
            B(.38,.03,.028,pt(e-s_*.19,y-.012),P,ry=ry);B(.03,.38,.028,pt(e-s_*.015,y-.19),P,ry=ry)
            for r,q_ in((.060,(.125,.125)),(.034,(.235,.065)),(.034,(.065,.235))):
                cc=[pt(e-s_*(q_[0]+r*cos(v)),y-(q_[1]+r*sin(v))) for v in np.linspace(0,2*pi,9)];[st(i_,j_,.020,.016) for i_,j_ in zip(cc,cc[1:])]
        if rail:
            B(V,.055,.11,pt(c,1.03),P,ry=ry);B(V,.045,.05,pt(c,.94),P,ry=ry);B(V,.05,.055,pt(c,.11),P,ry=ry);k_=round(V/.115)
            for i in range(k_):B(.042,.80,.022,pt(c-V/2+V*(i+.5)/k_,.53),P,ry=ry);B(.07,.07,.024,pt(c-V/2+V*(i+.5)/k_,.56),P,ry=ry,rz=0 if not al else pi/4)
    for x in PX:post(x,VP)
    post(PX[-1],Z1+.08)
    for p,q in zip(PX,PX[1:]):lace(p,q,True,VP,p>0)
    lace(Z1+.08,VP,False,PX[-1]);bar(3,(Z1+VP)/2,1.0,CX+2.57,.02,.02,.02,.02,P) if 0 else None
    B(vx1-vx0-.05,.14,.10,((vx0+vx1)/2-.05,yb+.05,VP),P);B(.10,.14,VP-Z1,(PX[-1],yb+.05,(VP+Z1)/2),P)
    for x in np.arange(vx0+.35,vx1,.85):st((x,VR[0][1]-.07,Z1),(x,VR[2][1]-.07,VR[2][0]),.045,.07)   # rafters
    Q=[(Z1,yb+.12)]+[(VR[-1][0]-.04,yb+.12)]+[(z-.03,y-.03) for z,y in VR[::-1]];m=g(EXT,P)   # the end of the roof, boarded in
    V_=np.array([(X1+.09,y,z) for z,y in Q]);F_=[[0,i,i+1] for i in range(1,len(Q)-1)];n_=np.cross(V_[1]-V_[0],V_[2]-V_[0]);F_=F_ if n_[0]>0 else [f[::-1] for f in F_];m.add(P,V_,np.array(F_),V_[:,1:],N=np.tile((1.,0,0),(len(V_),1)));m.add(P,V_-(.02,0,0),np.array([f[::-1] for f in F_]),V_[:,1:],N=np.tile((-1.,0,0),(len(V_),1)))
    zc=(Z1+VZ)/2;B(vx1-vx0,.05,VZ-Z1+.06,((vx0+vx1)/2,-.030,zc+.02),'pine');B(vx1-vx0,.20,.05,((vx0+vx1)/2,-.15,VZ+.01),P);B(.05,.20,VZ-Z1,(vx1-.03,-.15,zc),P)
    def lattice(al,p,q,at):
        n=round((q-p)/.16);ry=0 if al else pi/2
        for i in range(n):u=p+(q-p)*(i+.5)/n;B(.05,-GY-.25,.022,(u,(GY-.25)/2,at) if al else (at,(GY-.25)/2,u),P,ry=ry)
    lattice(True,1.10,vx1-.05,VZ-.01);lattice(False,Z1+.05,VZ,vx1-.05)
    x0,x1=-.72,.98;t.steps(x0,x1,VZ+.02,1,3,'pine')
    for x in(x0-.02,x1+.04):   # two newels and a sloping rail
        B(.13,1.25,.13,(x,GY+.625,VZ+1.02),P);t.lathe([(0,0),(.05,0),(.035,.03),(.07,.09),(.055,.16),(0,.18)],(x,GY+1.25,VZ+1.02),10,P);st((x,1.0,VP+.05),(x,GY+1.12,VZ+1.0),.06,.09)
        for i in range(6):f=(i+.5)/6;z=VP+.1+(VZ+1.0-VP-.1)*f;yt=1.0+(GY+.12)*f;yl=-.02+(GY+.06)*f;B(.035,yt-yl-.10,.022,(x,(yt+yl)/2,z),P)
    # ---- the back porch: boards, rail, steps into the garden, a slatted roof for a vine
    dx0,dx1,dz0=A-.02,WX-E,-11.3;B(dx1-dx0,.05,LZ-dz0+.04,((dx0+dx1)/2,-.03,(LZ+dz0)/2-.02),'pine');B(dx1-dx0,.20,.05,((dx0+dx1)/2,-.15,dz0-.01),P);B(.05,.20,LZ-dz0,(dx0,-.15,(LZ+dz0)/2),P);lattice(True,dx0,-2.6,dz0+.01);lattice(True,-.8,dx1,dz0+.01);lattice(False,dz0,LZ,dx0+.02)
    def rl(al,p,q,at):
        n=max(1,round((q-p)/1.6));V=q-p;c=(p+q)/2;pt=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));ry=0 if al else pi/2
        [B(.09,1.05,.09,pt(p+V*i/n,.52),P) for i in range(n+1)];B(V+.1,.05,.11,pt(c,1.04),P,ry=ry);B(V,.045,.05,pt(c,.12),P,ry=ry);k_=round(V/.13);[B(.035,.86,.022,pt(p+V*(i+.5)/k_,.58),P,ry=ry) for i in range(k_)]
    rl(True,dx0+.06,-2.50,dz0+.06);rl(True,-.90,dx1-.06,dz0+.06);rl(False,dz0+.06,LZ-.10,dx0+.06);t.steps(-2.42,-.98,dz0-.02,-1,3,'pine')
    for x in(-2.50,-.90):B(.09,1.05,.09,(x,GY+.52,dz0-1.0),P);st((x,1.02,dz0+.04),(x,GY+1.02,dz0-1.0),.05,.08);[B(.03,.86,.022,(x,.52+GY*f,dz0-1.0*f),P) for f in(.2,.4,.6,.8)]
    for x in(dx0+.3,-2.50,-.90):B(.10,2.35,.10,(x,1.175,dz0+.06),P)
    B(4.9+.4,.14,.07,(-3.35,2.38,dz0+.06),P);B(5.3,.12,.05,(-3.35,2.40,LZ-.03),P)
    for x in np.arange(-5.8,-.75,.42):B(.045,.10,LZ-dz0+.35,(x,2.50,(LZ+dz0)/2-.12),P)
b0=-.10
import arches
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('wash','bay'):continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];m=g((r,4),'white');wd,dp=x1-x0,z1-z0
        if q[0] in('parlor','main','dining'):   # a pressed ceiling: squares with a raised ring in each, and a rose
            nx,nz=round(wd/.81),round(dp/.80)
            for i in range(1,nx):vic.bx(m,'white',.045,.022,dp-.02,(x0+wd*i/nx,y+h-.011,(z0+z1)/2))
            for i in range(1,nz):vic.bx(m,'white',wd-.02,.022,.045,((x0+x1)/2,y+h-.011,z0+dp*i/nz))
            for i in range(nx):
                for j in range(nz):
                    u,v=x0+wd*(i+.5)/nx,z0+dp*(j+.5)/nz
                    for s in(-1,1):vic.bx(m,'white',.40,.014,.024,(u,y+h-.007,v+s*.20));vic.bx(m,'white',.024,.014,.40,(u+s*.20,y+h-.007,v))
                    vic.bx(m,'white',.15,.018,.15,(u,y+h-.009,v),ry=pi/4)
        else:   # boards with cover battens
            al=wd>=dp;L=wd if al else dp;k=max(2,round(L/.62))
            for i in range(1,k):
                u=(x0 if al else z0)+L*i/k;vic.bx(m,'white',*((.05,.016,dp-.01) if al else (wd-.01,.016,.05)),((u,y+h-.008,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.008,u)))
    # the arch half way down the hall: where the callers' end stops and the family's begins
    r=r_('hall');z=1.62;m=g((r,4),'white');w_=.18
    for s in(-1,1):
        for h_,b,yy in((.30,.24,.15),(2.10,.16,1.25),(.10,.22,2.30),(.05,.26,2.37)):vic.bx(m,'white',b,h_,w_+(.06 if b>.2 else 0),(s*(XH-b/2),yy,z))
    arches.fill(m,'white',True,z-w_/2,z+w_/2,-XH,XH,H-.005,lambda u:2.38+.62*np.sqrt(np.maximum(0,1-(u/XH)**2)),20)
    for s in(-1,1):   # fretted corners in the arch
        for a in range(5):
            th=.16+a*.24;p=np.array((s*(XH-.02)*cos(th),2.38+.60*sin(th)));q=np.array((s*.46,2.42+.05*a));strut(m,'white',np.array((p[0],p[1],z)),np.array((q[0],q[1],z)),(0,0,1.),.026,.028)
        c=[(s*(.46+.07*cos(v)),2.50+.07*sin(v),z) for v in np.linspace(0,2*pi,11)];[strut(m,'white',np.array(a_),np.array(b_),(0,0,1.),.026,.022) for a_,b_ in zip(c,c[1:])]
REG=dict(n='New Zealand villa',model='New Zealand villa',style='New Zealand villa',look=2,after='queen',heat='AC',tp="[('bt_porc','#f4efe4')]",ent=['ver',0,6.3,0],
 note='Steam-driven saws and lathes made this house possible: posts, brackets and carved boards came ready from the factory. Visitors saw the front of the long hall; past the arch the family had its own end of the house.',
 hs=dict(sky='sky2',yr=1905,sz='Large',f='ML',d='One floor of painted boards under an iron roof, with a slanted bay, a deep verandah full of fretwork and a hall that runs from the front door to the sunroom. Three bedrooms, a parlor, a library for dinners, a kitchen with an iron range, a washhouse by the back porch and a long garden for vegetables, fruit and ball games.'),
 lot="""n='New Zealand villa',D=17.6,gy=.60,dx=8.9,px=.13,front=(.13,8.2),drive=(-2.0,1.5),ground='lawn',yard='auck',lab=10.6,letter='mblack',
  body=[(-6.04,6.04,-9.24,5.14),(-6.04,-.90,5.1,6.84),(-5.0,-1.9,6.8,7.98),(2.86,6.04,-12.04,-9.2)],flat=[(-.90,6.12,5.1,7.04),(-5.92,2.90,-11.32,-9.2)],step=[(-.72,.98,7.0,7.95,-.02,-.6),(-2.42,-.98,-12.3,-11.3,-.6,-.02)],
  low=[(1.0,6.0,6.84,6.96,0,1.05),(5.86,5.98,5.1,6.96,0,1.05),(-.84,-.72,7.0,8.1,-.6,1.0),(.98,1.10,7.0,8.1,-.6,1.0),(-5.90,-2.46,-11.3,-11.18,0,1.05),(-.94,2.86,-11.3,-11.18,0,1.05),(-5.92,-5.80,-11.3,-9.2,0,1.05),(-2.55,-2.45,-12.35,-11.3,-.6,1.0),(-.95,-.85,-12.35,-11.3,-.6,1.0)],
  path=[(.13,10.2),(.13,9.2),(.13,8.4)],back=[(-1.7,-14.0),(-1.7,-13.2),(-1.7,-12.5)],wstep=[(-.72,.98,7.0,9.4),(-2.42,-.98,-13.0,-11.3)],edge=[(-6.06,6.06,-12.06,5.16),(-6.06,-.88,5.1,6.86)],
  lamps=[(1.2,5.3,2.1,.6),(-.45,-9.4,2.0,.6)],park=[('car_wagon',8.9,-1.6,'#7f9a8c',0,-.6)]""",
 yard="")
