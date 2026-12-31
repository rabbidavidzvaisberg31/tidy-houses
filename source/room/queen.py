"""A Queenslander: a timber house from Brisbane, Australia, about 1912, standing high on stumps for shade and moving air. A steep iron roof with a gabled bay, a deep verandah round two sides, a hall from the front door to the back, tongue-and-groove boards on every wall. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from dome import strut
G,L=0,-2.62;H1,HL=3.35,2.34;GY=-2.70;WOOD='white';BLOCKS=True
FLO=(.66,.46,.28);TIL=(.72,.74,.70);CON=(.56,.55,.52);DCK=(.55,.47,.38)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-5.6,5.6;ZR,ZF=-7.6,5.0;ZM=7.0;XV,ZV=8.0,7.6   # the core; the front of the big bedroom; the edges of the verandah
ROOMS=[R('hall','Hall',-.86,.86,-3.2,ZF,FLO,pi),R('sitting','Sitting room',.98,B_,.66,ZF,FLO,-.5),R('dining','Dining room',.98,B_,-3.2,.54,FLO,-.5),R('kitchen','Kitchen',1.60,B_,ZR,-3.32,FLO,-.4),
 R('main','Main bedroom',A,-.98,2.6,ZM,FLO,.5),R('two','Second bedroom',A,-.98,-.9,2.48,FLO,.5),R('bath','Bathroom',A,-.98,-3.2,-1.02,TIL,pi/2),R('three','Sewing and guest room',A,-3.0,ZR,-3.32,FLO,.3),R('back','Back hall',-2.88,1.48,ZR,-3.32,FLO,0),R('sleep','Sleep-out',5.74,XV,ZR,-3.32,FLO,0,G,2.5),
 R('rump','Rumpus room',-2.88,1.9,ZR,-1.6,CON,.3,L,HL),R('laun','Laundry',A,-3.0,ZR,-4.4,CON,.4,L,HL),R('mech','Tool and heater room',A,-3.0,-4.28,-1.6,CON,.4,L,HL),R('shop','Workshop',2.02,B_,ZR,-1.6,CON,-.4,L,HL),
 R('ver','Front verandah',-.84,XV,5.14,ZV,DCK,-pi/2,G,2.95),R('vers','Side verandah',5.76,XV,-3.18,5.02,DCK,0,G,2.6),R('under','Under the house',A,XV,-1.46,ZV,CON,.3,L,2.1),R('deck','Back landing',-1.7,1.5,-9.2,-7.74,DCK,pi,G,2.6),R('byard','Drying yard',A,1.9,-9.4,-7.74,CON,pi,L,2.4)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['ver'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi,n=2:(IX[r],w,c-b/2,c+b/2,lo,hi,n)
DOORS=[D_('hall','ver',-.47,.47,2.15),D_('hall','sitting',2.6,3.5,2.1),D_('hall','main',3.55,4.45,2.1),D_('hall','two',.6,1.5,2.1),D_('hall','dining',-1.9,-1.0,2.1),D_('hall','bath',-2.55,-1.7,2.1),D_('hall','back',-.60,.60,2.45),D_('sitting','dining',2.1,4.5,2.55),
 D_('dining','kitchen',2.3,3.2,2.1),D_('back','kitchen',-6.9,-6.0,2.1),D_('back','deck',-.5,.4,2.1),D_('back','three',-7.45,-6.65,2.1),D_('kitchen','sleep',-5.9,-5.05,2.1),D_('sleep','vers',6.4,7.25,2.1),
 D_('sitting','ver',2.55,3.95,2.35),D_('sitting','vers',1.9,3.3,2.35),D_('dining','vers',-2.0,-.6,2.35),D_('main','ver',5.40,6.70,2.35),
 D_('rump','laun',-7.45,-6.65,2.05),D_('rump','mech',-2.75,-1.95,2.05),D_('rump','shop',-5.0,-4.1,2.05),D_('rump','under',-.5,1.4,2.05),D_('shop','under',2.2,3.05,2.05),D_('laun','byard',-4.7,-3.85,2.05)]
WIN=[W_('hall',2,-.67,.26,.45,2.15,1),W_('hall',2,.67,.26,.45,2.15,1),W_('main',2,-3.29,2.1,.70,2.40,3),W_('main',1,4.8,1.3,.70,2.40),W_('two',1,.8,1.3,.70,2.40),W_('bath',1,-2.1,.75,1.45,2.40,1),W_('three',1,-5.4,1.2,.70,2.40),W_('three',0,-4.3,1.1,.70,2.40),W_('back',0,-1.6,.8,.95,2.40,1),W_('kitchen',0,3.6,1.7,1.12,2.40,2),
 W_('sleep',3,-6.55,1.5,.80,2.10,2),W_('sleep',3,-4.65,1.5,.80,2.10,2),W_('sleep',0,6.87,1.5,.80,2.10,2),W_('rump',0,.75,1.7,.85,1.95),W_('laun',1,-6.1,1.0,1.10,1.95),W_('mech',1,-2.95,.8,1.25,1.95,1),W_('shop',3,-4.6,1.8,.95,1.95),W_('shop',0,3.8,1.6,.95,1.95)]
SX0,SX1,SZ0,SZ1=-2.88,-1.92,-6.6,-3.1
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='queen',rail='white',midrail=False,ground=1,gy=GY,lot=[0,0,9,13],path=[0,0,12],foot=[1,0,8,9],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},way=[D_('ver','vers',5.80,XV-.05,2.5)],bare=[],sky=[],
 trans=[(IX['hall'],IX[r],2.75,3) for r in('sitting','main','two','dining','bath')]+[(IX['hall'],EXT,2.75,3)],
 stairs=[dict(a=IX['rump'],b=IX['back'],x0=SX0,x1=SX1,z0=SZ0,z1=SZ1,ax=1,s=-1,n=15,well=[SX0,SX1,SZ0,SZ1-.32],mt='oak',rail=1,frame='white')])
X0,X1,XS=-5.74,5.74,8.14;BK=-7.74;FR=5.14;FG=7.14;XG=-.84;LF=-1.46;EV=H1+.12;SL=.62;OV=.50;YV=3.08;SV=.19;OE=3.1   # planes of the outside walls; the low rooms' front; the roof; where the verandah roof starts, how steep, how deep
YE=EV-OV*SL;RD=6.24*SL+YE;fz=np.hypot(1,SL)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.28;EV=globals()['EV']-.03
    W(2,0,XG,X1,b,EV,FR);W(2,0,X0,XG,b,EV,FG);W(3,0,FR,FG,b,EV,XG);W(1,0,BK,FG,b,EV,X0);W(0,0,X0,X1,b,EV,BK);W(3,0,-3.18,FR,b,EV,X1)
    yo=YV-SV*(XS-X1);W(0,0,X1,XS,b,yo,BK);W(3,0,BK,-3.18,b,yo,XS);W(2,0,X1,XS,b,yo,-3.18);[W(w,0,X1,XS,yo,YV,at,[(0,0),(XS-X1,YV-yo),(0,YV-yo)]) for w,at in((0,BK),(2,-3.18))]
    for w,p,q,at in((0,X0,X1,BK),(2,X0,X1,LF),(1,BK,LF,X0),(3,BK,LF,X1)):W(w,1,p,q,GY,b,at)
    W(2,1,X0,XG,EV,EV+2.45*SL,FG,[(0,2.45*SL),(4.9,2.45*SL),(2.45,0)]);EV+=.03   # the gable over the big bedroom
    # the main roof, cut out where the gabled wing runs into it
    x0,x1,z0,z1=-6.24,6.24,BK-OV,FR+OV;h=6.24;Z=z1-z0;d=h*fz;D=(h,-h*SL)
    s.slope((x0,RD,z0+h),(1,0,0),12.48,(0,-h*SL,-h),d,(0,1,-SL),[(0,d),(12.48,d),(h,0)])
    s.slope((h-h,RD,z0),(0,0,1),Z,(h,-h*SL,0),d,(SL,1,0),[(0,d),(Z,d),(Z-h,0),(h,0)]);s.slope((0,RD,z0),(0,0,1),Z,(-h,-h*SL,0),d,(-SL,1,0),[(0,d),(Z,d),(Z-h,0),(h,0)])
    s.slope((x0,RD,z1-h),(1,0,0),12.48,(0,-h*SL,h),d,(0,1,SL),[(5.90,d),(12.48,d),(h,0),(2.95,d-2.95*fz)])
    rz=EV+2.45*SL;g=2.95;zb=z1-g;Lg=FG+.45-zb
    s.slope((-3.29,rz,zb),(0,0,1),Lg,(-g,-g*SL,0),g*fz,(-SL,1,0),[(g,g*fz),(Lg,g*fz),(Lg,0),(0,0)]);s.slope((-3.29,rz,zb),(0,0,1),Lg,(g,-g*SL,0),g*fz,(SL,1,0),[(g,g*fz),(Lg,g*fz),(Lg,0),(0,0)])
    # the verandah roof: lower and flatter, round the corner and on over the sleep-out
    f=np.hypot(OE,OE*SV);L1=X1+OE-XG;s.slope((XG,YV,FR),(1,0,0),L1,(0,-OE*SV,OE),f,(0,1,SV),[(0,f),(L1,f),(L1-OE,0),(0,0)])
    zb=BK-.35;L2=FR+OE-zb;s.slope((X1,YV,zb),(0,0,1),L2,(OE,-OE*SV,0),f,(SV,1,0),[(0,f),(L2,f),(L2-OE,0),(0,0)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;P='white';F='trenc';y=GY   # P white paint, F the accent color
    ZE,XE=ZV+.14,XS;low=lambda lo:lo<-.5
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.62));l=low(lo)
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.066,.05,hi-lo,.036,P)
        if W>.4:bar(w,c,lo+(hi-lo)*.70,at,-.066,W,.028,.030,P)
        for q in(a-.055,b+.055):bar(w,q,m,at,.018,.11,hi-lo+.04,.04,P)
        bar(w,c,hi+.07,at,.022,W+.30,.13,.05,P);bar(w,c,lo-.045,at,.05,W+.28,.055,.12,P)
        if l or W<.7 or (w==0 and abs(c+1.6)<.1) or at in(XS,) or (w==2 and at==FR):continue
        # a small tin hood on fretted brackets keeps the sun off the glass
        o=.62;k=.30;pt=t.pt(w,c,hi+.36,at,o/2);s_=1 if w>1 else -1;an=np.arctan2(k,o);B(*((W+.50,.03,np.hypot(o,k)) if w in(0,2) else (np.hypot(o,k),.03,W+.50)),pt,'steel',**(dict(rx=s_*an) if w in(0,2) else dict(rz=-s_*an)))
        bar(w,c,hi+.20,at,o-.01,W+.50,.07,.025,P);nn=round((W+.46)/.12)
        for i in range(nn):bar(w,c-(W+.46)/2+(W+.46)*(i+.5)/nn,hi+.135,at,o-.01,.075,.075,.020,P,**(dict(rz=pi/4) if w in(0,2) else {}))
        for q in(a-.17,b+.17):
            bar(w,q,hi+.12,at,.035,.05,.62,.06,P)
            for j in range(5):u=(j+.5)/5*pi/2;bar(w,q,hi-.16+.34*sin(u),at,.05+.50*(1-cos(u)),.036,.10+.06*sin(u),.10,P)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;l=low(lo)
        for q in(a-.055,b+.055):
            if not(w==2 and at==FR and abs(c)<.1):bar(w,q,(lo+hi)/2,at,.018,.11,hi-lo+.02,.04,P)
        if not(w==2 and at==FR and abs(c)<.1):bar(w,c,hi+.075,at,.022,b-a+.30,.14,.05,P)
        bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
    for q in(-.86,.86):bar(2,q,1.40,FR,.020,.09,2.80,.05,P)   # one frame round the front door, its side lights and the light above
    bar(2,0,2.82,FR,.024,1.95,.12,.06,P);[bar(2,q,1.1,FR,.012,.07,2.2,.03,P) for q in(-.505,.505)];bar(2,0,2.20,FR,.014,1.7,.07,.03,P)
    # belts, corner boards, soffits, gutter boards
    for w,p,q,at in((2,XG,X1,FR),(2,X0,XG,FG),(3,FR,FG,XG),(1,BK,FG,X0),(0,X0,XS,BK),(3,BK,-3.18,XS)):bar(w,(p+q)/2,-.19,at,.025,q-p+.05,.20,.06,P)
    for x,z,h in((X0,FG,EV),(XG,FG,EV),(X0,BK,EV),(XS,BK,2.62),(XS,-3.18,2.62)):B(.12,h+.17,.12,(x*1.0,(h-.33)/2,z),P)
    for w,p,q,at in((0,X0,X1,BK),(1,BK,LF,X0),(3,BK,LF,X1),(2,X0,X1,LF)):bar(w,(p+q)/2,GY+.07,at,.02,q-p+.06,.16,.06,'concr')
    for x,z in((X0,BK),(X1,BK),(X0,LF),(X1,LF)):B(.13,-.28-GY,.13,(x,(GY-.28)/2,z),P)
    yf=YE-.05;S_=lambda x0,x1,z0,z1,y_=yf:B(x1-x0,.02,z1-z0,((x0+x1)/2,y_,(z0+z1)/2),P)
    S_(-6.2,X0,BK-.46,FG+.41);S_(X1,6.2,BK-.46,FR+.46);S_(X0,X1,BK-.46,BK);S_(XG,X1,FR,FR+.46);S_(XG,XG+.46,FR,FG+.41)
    for w,p,q,at in((0,-6.24,6.24,BK-OV),(1,BK-OV,FG+.45,-6.24),(3,BK-OV,FR+OV,6.24),(2,XG+.5,6.24,FR+OV),(3,FR+OV,FG+.45,XG+.50)):bar(w,(p+q)/2,YE-.02,at,-.012,q-p,.15,.024,P)
    # the gable: battens, a fretted fan, a finial
    rz_=EV+2.45*SL;t.rake(-3.29,2.95,rz_,SL,FG+.44,.20,.04)
    for i in range(17):
        u=-3.29+(i-8)*.28;h=(2.45-abs(u+3.29))*SL-.06
        if h>.06:B(.045,h,.03,(u,EV+h/2,FG+.022),P)
    B(4.9,.13,.06,(-3.29,EV+.02,FG+.03),P);[t.B(.07,.30,.03,(-3.29+.44*cos(a),rz_-.62+.44*sin(a),FG+.42),P,rz=a-pi/2) for a in np.linspace(.35,pi-.35,7)];[B(.115,.03,.035,(-3.29+.60*cos(a),rz_-.62+.60*sin(a),FG+.42),P,rz=a-pi/2) for a in np.linspace(.42,pi-.42,16)] if 0 else None
    B(2.3,.07,.035,(-3.29,rz_-.72,FG+.42),P);t.lathe([(0,0),(.05,0),(.05,.55),(.09,.60),(.055,.68),(.03,.95),(0,1.08)],(-3.29,rz_-.28,FG+.44),14,P)
    for x,z in((0,BK-OV+6.24),(0,FR+OV-6.24)):t.lathe([(0,0),(.05,0),(.05,.16),(.09,.20),(.05,.28),(.025,.52),(0,.62)],(x,RD-.04,z),14,P)
    ax=lambda p,q,w=.17,h=.05,mat='steel':strut_(g,mat,p,q,w,h)   # rolled caps along the ridge and the hips
    up=.02
    for p,q in(((0,RD+up,BK-OV+6.24),(0,RD+up,FR+OV-6.24)),*(((sx*6.24,YE+up,z),(0,RD+up,z2)) for sx,z,z2 in((-1,BK-OV,BK-OV+6.24),(1,BK-OV,BK-OV+6.24),(1,FR+OV,FR+OV-6.24))),((-3.29,rz_+up,FR+OV-2.95),(0,RD+up,FR+OV-6.24)),((-3.29,rz_+up,FR+OV-2.95),(-3.29,rz_+up,FG+.45)),((X1+OE,YV-OE*SV+up,FR+OE),(X1,YV+up,FR))):ax(p,q)
    # ---- the verandah: posts with fretted brackets, a dowelled rail, a valance of slats, boards above
    ye=YV-OE*SV;yb=2.50;zp,xp=ZV+.02,XV+.02
    B(X1+OE-XG,.10,.024,((X1+OE+XG)/2,ye-.02,FR+OE-.012),P);B(.024,.10,FR+OE-BK+.35,(X1+OE-.012,ye-.02,(FR+OE+BK-.35)/2),P)
    q_=OE-.03;m_=g(EXT,P);dy=.035   # its lining of boards, mitred at the corner, seen from below
    for V in([(XG,YV-dy,FR),(X1,YV-dy,FR),(X1+q_,YV-q_*SV-dy,FR+q_),(XG,YV-q_*SV-dy,FR+q_)],[(X1,YV-dy,BK-.34),(X1+q_,YV-q_*SV-dy,BK-.34),(X1+q_,YV-q_*SV-dy,FR+q_),(X1,YV-dy,FR)]):
        V=np.array(V,float);n_=np.cross(V[1]-V[0],V[2]-V[0]);n_/=np.linalg.norm(n_);F_=np.array([(0,1,2),(0,2,3)]);F_=F_ if n_[1]<0 else F_[:,::-1];n_=n_ if n_[1]<0 else -n_;m_.add(P,V,F_,V[:,[0,2]],(1,1,1),np.tile(n_,(4,1)))
    for i in range(1,12):   # cover strips on it
        u=XG+.9*i-.2
        if u<X1:B(.045,.02,np.hypot(1,SV)*OE,(u,YV-OE*SV/2-.045,FR+OE/2),P,rx=np.arctan(SV))
        z=BK+.9*i
        if z<FR:B(np.hypot(1,SV)*OE,.02,.045,(X1+OE/2,YV-OE*SV/2-.045,z),P,rz=-np.arctan(SV))
    PF=[XG+.10,1.02,3.0,5.1,xp];PS=[-3.0,-.3,2.4,5.0]
    def post(x,z,h=yb):
        B(.115,h,.115,(x,h/2,z),P);B(.15,.10,.15,(x,.05,z),P);B(.15,.05,.15,(x,1.10,z),P);B(.16,.05,.16,(x,2.02,z),F);B(.145,.03,.145,(x,2.07,z),P)
    for x in PF:post(x,zp)
    for z in PS:post(xp,z)
    B(xp-XG,.13,.09,((xp+XG)/2,yb+.02,zp),P);B(.09,.13,zp+3.18,(xp,yb+.02,(zp-3.18)/2),P)
    def bay(p,q,al,at,rail=True):   # between two posts: brackets, valance, dowels
        c=(p+q)/2;W=q-p-.115;pt=(lambda u,y_,o=0:(u,y_,at+o)) if al else (lambda u,y_,o=0:(at+o,y_,u));ry=0 if al else pi/2
        B(W,.04,.04,pt(c,yb-.30),P,ry=ry);k=round(W/.10)
        for i in range(k):B(.018,.24,.018,pt(c-W/2+W*(i+.5)/k,yb-.17),P,ry=ry)
        for s_ in(-1,1):   # a quarter-round bracket, pierced
            e=c+s_*W/2
            arc=[pt(e-s_*(.44-.44*sin(u)),yb-.33-(.46-.46*cos(u))) for u in np.linspace(.06,pi/2,7)];[strut_(g,P,p_,q_,.030,.030) for p_,q_ in zip(arc,arc[1:])]
            B(.40,.030,.026,pt(e-s_*.20,yb-.345),P,ry=ry);B(.030,.40,.026,pt(e-s_*.025,yb-.52),P,ry=ry)
            for r,q_ in((.052,(.13,.13)),(.032,(.24,.075)),(.032,(.075,.24))):
                cc=[pt(e-s_*(q_[0]+r*cos(v)),yb-.345-(q_[1]+r*sin(v))) for v in np.linspace(0,2*pi,9)];[strut_(g,P,p_,w_,.020,.016) for p_,w_ in zip(cc,cc[1:])]
        if rail:
            B(W,.055,.12,pt(c,1.03),P,ry=ry);B(W,.05,.05,pt(c,.93),P,ry=ry);B(W,.055,.06,pt(c,.12),P,ry=ry);k=round(W/.105)
            for i in range(k):B(.026,.78,.026,pt(c-W/2+W*(i+.5)/k,.53),P,ry=ry)
    for p,q in zip(PF,PF[1:]):bay(p,q,True,zp,p>0)
    for p,q in zip(PS,PS[1:]+[zp]):bay(p,q,False,xp)
    B(xp-XG+.08,.05,ZE-FR+.03,((xp+XG)/2+.03,-.030,(ZE+FR)/2),'pine');B(XE-X1+.03,.05,FR+3.18,((XE+X1)/2,-.030,(FR-3.18)/2),'pine')
    B(xp-XG+.10,.24,.05,((xp+XG)/2+.02,-.17,ZE+.02),P);B(.05,.24,ZE+3.18,(XE+.02,-.17,(ZE-3.18)/2),P)
    # ---- under the house: boards and joists, tarred stumps with tin caps, screens of battens
    def sheet(x0,x1,z0,z1,y_=-.285):B(x1-x0,.02,z1-z0,((x0+x1)/2,y_,(z0+z1)/2),'pine');n=round((x1-x0)/.62);[B(.05,.13,z1-z0,(x0+(x1-x0)*(i+.5)/n,y_-.07,(z0+z1)/2),'pine') for i in range(n)]
    sheet(X0,XG,LF,FG);sheet(XG,X1,LF,FR);sheet(XG,XE,FR,ZE,-.20);sheet(X1,XE,-3.18,FR,-.20);sheet(X1,XE,BK,-3.18)
    def stump(x,z,h=-.40):B(.21,h-GY,.21,(x,(h+GY)/2,z),'bark');B(.30,.012,.30,(x,h+.006,z),'steel');[B(.30,.05,.008,(x,h-.018,z+q*.152),'steel') for q in(-1,1)];[B(.008,.05,.30,(x+q*.152,h-.018,z),'steel') for q in(-1,1)]
    for x,z in [(X0+.14,z) for z in(1.3,4.1,FG-.14)]+[(-2.95,z) for z in(1.3,4.1,FG-.14)]+[(-.72,z) for z in(1.3,4.1,FG-.14)]+[(2.75,z) for z in(1.3,4.6,ZE-.16)]+[(XE-.16,z) for z in(-3.04,-.4,2.4,5.0,ZE-.16)]+[(XE-.16,BK+.14),(X1+.02,1.3) if 0 else (XE-.16,-5.4)]:stump(x,z)
    for z in(1.3,4.1):B(XG-X0+.0,.12,.12,((X0+XG)/2,-.46 if 0 else -.42,z),'pine')
    for p,q in(((X0+.06),( -3.0)),):pass
    def battens(al,p,q,at,y0=GY+.12,y1=-.42):
        k=round((q-p)/.135);c=(p+q)/2;ry=0 if al else pi/2;pt=(lambda u,y_,o=0:(u,y_,at+o)) if al else (lambda u,y_,o=0:(at+o,y_,u))
        for i in range(k):B(.066,y1-y0,.022,pt(p+(q-p)*(i+.5)/k,(y0+y1)/2),P,ry=ry)
        for y_ in(y0+.10,(y0+y1)/2,y1-.05):B(q-p,.06,.035,pt(c,y_,.028),P,ry=ry)
    battens(False,LF+.07,FG-.26,X0+.05);battens(True,X0+.26,-3.07,FG-.05);battens(False,-3.0+.10,2.28,XE-.06);battens(True,-2.83,-.84,FG-.05) if 0 else None
    # ---- the front stairs, the back landing and its stairs
    def flight(x0,x1,z,q,n=15,run=.255):   # open timber treads on two stringers, with a dowelled rail on both sides
        ri=-GY/n;c=(x0+x1)/2
        for i in range(n-1):B(x1-x0-.10,.045,.29,(c,-ri*(i+1)-.022,z+q*(.13+run*i)),'pine')
        l=run*(n-1)+.05;h=ri*(n-1);d=np.hypot(l,h);an=np.arctan2(h,l)
        for x in(x0,x1):
            B(.055,.27,d+.05,(x,-h/2-.10,z+q*(l/2)),P,rx=q*an)
            for yy,w_,h_ in((1.00,.11,.05),(.90,.045,.045),(.16,.05,.05)):B(w_,h_,d,(x,-h/2+yy-.03,z+q*l/2),P,rx=q*an)
            k=round(l/.115)
            for i in range(k):u=(i+.5)/k*l;B(.024,.74,.024,(x,-h*u/l+.50,z+q*u),P)
            for u,b_ in((l+.03,.30),(l*.5,.12)):yy=-h*u/l;B(.115,1.12+b_,.115,(x,yy+.56-b_/2,z+q*u),P);B(.15,.045,.15,(x,yy+1.14,z+q*u),P);t.lathe([(0,0),(.035,0),(.06,.05),(.045,.10),(0,.125)],(x,yy+1.16,z+q*u),14,P)
        B(x1-x0+.5,.10,.55,(c,GY+.03,z+q*(l+.24)),'concr')
    flight(-.72,.98,ZE+.04,1);B(-.72-XG-.0,.9,.05,((XG-.72)/2,.55,zp),P) if 0 else None
    B(3.36,.05,1.62,(-.10,-.030,-8.55),'pine');B(3.44,.20,.05,(-.10,-.15,-9.36),P);[B(.05,.20,1.62,(x,-.15,-8.55),P) for x in(-1.80,1.60)];[stump(x,-9.22,-.20) for x in(-1.68,1.48)];n=6;[B(.05,.12,1.56,(-1.7+3.2*(i+.5)/n,-.12,-8.55),'pine') for i in range(n)]
    flight(-.62,.62,-9.36,-1)
    def rl(p,q):
        p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);c=(p+q)/2;al=abs(p[1]-q[1])<.01;ry=0 if al else pi/2;pt=lambda u,y_:(c[0]+(u if al else 0),y_,c[1]+(0 if al else u))
        B(l,.055,.12,pt(0,1.03),P,ry=ry);B(l,.05,.05,pt(0,.93),P,ry=ry);B(l,.055,.06,pt(0,.12),P,ry=ry);k=round(l/.105)
        for i in range(k):B(.026,.78,.026,pt(-l/2+l*(i+.5)/k,.53),P)
        for u in(-l/2,l/2):B(.10,1.10,.10,pt(u,.55),P);B(.135,.04,.135,pt(u,1.12),P)
    rl((-1.72,-9.30),(-.67,-9.30));rl((.67,-9.30),(1.52,-9.30));rl((-1.72,-9.30),(-1.72,-7.82));rl((1.52,-9.30),(1.52,-7.82))
    B(3.7,.03,1.95,(-.10,2.52,-8.66),'steel',rx=-.16);[B(.09,2.36,.09,(x,1.18,-9.30),P) for x in(-1.72,1.52)];B(3.4,.12,.07,(-.10,2.32,-9.30),P)   # a tin roof over the back landing
    # the kitchen stove's chimney, a vent on the ridge, lamps
    B(.62,3.3,.62,(4.85,5.30,-6.9),'brick');[B(.70+.08*i,.09,.70+.08*i,(4.85,6.72+.09*i,-6.9),'brick') for i in range(3)];[t.lathe([(0,0),(.12,0),(.10,.34),(.125,.36),(.125,.40),(0,.40)],(4.85+q*.15,6.94,-6.9),14,'terra') for q in(-1,1)]
    t.lathe([(0,0),(.19,0),(.19,.32),(.30,.34),(.30,.40),(.05,.62),(0,.62)],(0,RD-.05,-1.6),20,'steel')
    for w,c,at,yy in((2,-.98 if 0 else 1.12,FR,1.80),(0,.62,BK,1.80)):p=t.pt(w,c,yy,at,.12);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],yy+.12,p[2]),'black');B(.03,.03,.12,t.pt(w,c,yy+.16,at,.06),'black')
def strut_(g,mat,p,q,w,h):strut(g(EXT,mat),mat,np.array(p,float),np.array(q,float),(0,1.,0),w,h)
def fret(put_,W,h):   # a pierced panel over a door: rows of rings and lozenges
    n=max(3,round(W/.15))
    for i in range(n+1):put_(-W/2+W*i/n,0,.016,h,0)
    for i in range(n):
        u=-W/2+W*(i+.5)/n
        for s in(-1,1):put_(u,0,.016,np.hypot(W/n,h*.92),s*np.arctan2(W/n,h*.92))
        put_(u,0,.062,.062,pi/4)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0]
        if n in('laun','mech','shop','rump'):
            m=g((r,4),'pine');k=max(2,round((x1-x0)/.62))   # bare joists overhead
            for i in range(k):
                u=x0+(x1-x0)*(i+.5)/k
                if n=='rump' and u<SX1+.06:continue
                vic.bx(m,'pine',.05,.12,z1-z0-.01,(u,y+h-.06,(z0+z1)/2))
            continue
        for w in range(4):   # a belt rail half way up the boards, a small cornice
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);x=lo;pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c)
            put(r,w,hi-lo,.09,.03,(lo+hi)/2,h-.045,.015) if 0 else None
        if n in('hall','sitting','dining','main','two','three','kitchen','back','sleep'):   # flat ceiling boards with cover strips
            m=g((r,4),'white');al=(x1-x0)>=(z1-z0);Lg=(x1-x0) if al else (z1-z0);k=max(2,round(Lg/.92))
            for i in range(1,k):
                u=(x0 if al else z0)+Lg*i/k;lo,hi=(z0,z1) if al else (x0,x1);vic.bx(m,'white',*((.045,.014,hi-lo) if al else (hi-lo,.014,.045)),((u,y+h-.007,(lo+hi)/2) if al else ((lo+hi)/2,y+h-.007,u)))
    R_=ROOMS
    for a,b,p,q,hh in DOORS:   # fretwork over the bedroom doors, where the air moves through, and across the wide openings
        A_,B__=R_[a],R_[b];wide=(A_[0],B__[0]) in(('sitting','dining'),('hall','back'));tr=a==IX['hall'] and B__[0] in('sitting','main','two','dining','bath')
        if not(wide or tr):continue
        al=not(abs(A_[3]-B__[2])<.2 or abs(B__[3]-A_[2])<.2);at=((A_[4]+B__[5])/2 if abs(A_[4]-B__[5])<.2 else (A_[5]+B__[4])/2) if al else ((A_[3]+B__[2])/2 if abs(A_[3]-B__[2])<.2 else (B__[3]+A_[2])/2)
        w=[k for k in range(4) if abs((A_[4],A_[2],A_[5],A_[3])[k]-at)<.1][0];m=g((a,w),'white');c=(p+q)/2;W=q-p;y=0
        def bit(u,dy,ww,hh_,rot,o=0,yc=0):vic.bx(m,'white',*((ww,hh_,.018) if al else (.018,hh_,ww)),((c+u,yc+dy,at+o) if al else (at+o,yc+dy,c+u)),**(dict(rz=rot) if al else dict(rx=rot)))
        if tr:
            for o in(-.045,.045):fret(lambda u,dy,ww,h_,rot:bit(u,dy,ww,h_,rot,o,2.45),W-.06,.50)
        else:
            y1=hh-.02;bit(0,0,W,.05,0,0,y1-.42);bit(0,0,W,.05,0,0,y1);k=round(W/.075);[bit(-W/2+W*(i+.5)/k,0,.022,.36,0,0,y1-.21) for i in range(k)]
            for s in(-1,1):   # and a curved bracket in each corner
                r_=.52 if W>2 else .30;P3=lambda v:(c+s*(W/2-r_+r_*sin(v)),y1-.44-r_+r_*cos(v));L3=[(q_[0],y+q_[1],at) if al else (at,y+q_[1],q_[0]) for q_ in map(P3,np.linspace(0,pi/2,10))];[strut(m,'white',np.array(i_,float),np.array(j_,float),(0,1.,0) if 0 else (0,0,1.) if al else (1.,0,0),.03,.024) for i_,j_ in zip(L3,L3[1:])]
REG=dict(n='Queenslander on stumps',model='Queenslander on stumps',style='Queenslander',look=9,after='jer',heat='AC',tp="[('bt_wood',None)]",ent=['hall',0,3.6,0],
 note='A timber house from Queensland, Australia, that stands on stumps the height of a room. Air moves underneath and through the hall, and most of life happens on the verandah.',
 hs=dict(sky='sky2',yr=1912,sz='Large',d='A family house from Brisbane, Australia, lifted a whole storey into the breeze on timber stumps. A deep verandah wraps two sides, French doors open every room, and carved panels over the doors let the air wander through. Underneath: a car, a hammock, a workshop and a cool rumpus room.'),
 lot="""n='Queenslander on stumps',D=20.6,gy=2.7,dx=5.4,px=.13,front=(.13,12.0),drive=(7.4,1.6),ground='lawn',yard='queen',lab=11.4,letter='mblack',
  body=[],flat=[(-.98,8.14,5.1,7.76),(5.7,8.14,-3.2,5.16),(-1.8,1.6,-9.38,-7.7)],step=[(-.74,1.0,7.74,11.45,-.02,-2.7),(-.64,.64,-13.05,-9.34,-2.7,-.02)],
  low=[(-5.76,-.82,-7.76,7.16,-.3,3.4),(-.84,5.76,-7.76,5.16,-.3,3.4),(5.7,8.16,-7.76,-3.16,-.3,2.6),(-5.76,5.76,-7.76,-1.44,-2.7,-.2),(1.0,8.16,7.55,7.70,0,1.05),(7.95,8.10,-3.2,7.7,0,1.05),(-5.80,-5.62,-1.46,7.0,-2.7,-.4),(-5.7,-3.0,7.0,7.16,-2.7,-.4),(8.0,8.16,-3.0,2.3,-2.7,-.4),(-1.78,-.64,-9.38,-9.22,0,1.05),(.64,1.58,-9.38,-9.22,0,1.05),(-1.8,-1.64,-9.38,-7.7,0,1.05),(1.44,1.6,-9.38,-7.7,0,1.05),(-.80,-.66,7.8,11.5,-2.7,1.0),(.92,1.06,7.8,11.5,-2.7,1.0),(-.70,-.58,-13.0,-9.4,-2.7,1.0),(.58,.70,-13.0,-9.4,-2.7,1.0)],
  path=[(.13,12.6),(.13,11.5)],back=[],wstep=[(-.85,1.1,7.7,12.0),(-.8,.8,-13.4,-9.3)],edge=[(-5.76,5.76,-7.76,-1.44),(-5.76,8.12,-1.5,7.55),(-5.7,1.95,-9.45,-7.7)],
  lamps=[(1.12,5.3,1.8,.6),(.62,-7.9,1.8,.5),(2.7,3.0,-.6,.6)],park=[('car_classic',5.4,3.4,'#7fb0a4',pi*0,.0)]""",
 yard="('acout',2.75,-8.35,-P),('binga',7.0,-8.5,0),('binre',7.8,-8.5,0),('binco',8.6,-8.5,0),('gmetr',-5.98,-2.5,-P/2),('qu_tan',-7.05,-4.6,0),('qu_lin',-11.2,-6.6,0),('qu_bbq',-14.6,-13.2,0),('qu_fra',-9.6,5.6,0),('qu_cri',-11.4,1.2,.4),('obench',-13.2,4.6,P/2),('je_ger',-7.0,8.0,0)")
PV={'ext.0':(.62,.72,.65),'ext.1':(.88,.86,.78),'ext.2':(.58,.28,.22),'ext.3':(.6,.6,.58),'trenc':(.15,.32,.26),'bark':(.25,.2,.16),'brick':(.6,.35,.27)}
