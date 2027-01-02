"""A gingerbread house in the hills of Port-au-Prince, Haiti, about 1905: a timber frame filled with brick below and boarded above, deep galleries on two floors trimmed with fretwork, tall louvered
shutters, a steep metal roof, an eight-sided tower with a pointed hat, and a big attic under it all. Our own design in the manner of the time; it copies no building."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from dome import strut
G=0;H0=3.7;U1,H1=4.0,3.4;U2=7.7;GY=-1.05;WOOD='white'
OAK=(.50,.34,.22);TIL=(.72,.66,.58);DCK=(.55,.45,.36);STO=(.60,.56,.50)
XL,XR,ZB,ZF=-5.6,5.6,-6.0,4.5;E=.14;XH=1.35;GX,GZ=-7.9,7.3;TX,TZ,HT=3.1,6.34,1.7
SL=.95;RY=8.05+5.74*SL;CP=RY-.30;FC=U2+3.05
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
r_=lambda q:ID[q]
R('hall','Entrance hall',-XH,XH,ZB,ZF,TIL,0);R('salon','Salon',1.47,XR,-.20,ZF,OAK,-.5);R('dining','Dining room',1.47,XR,-4.20,-.34,OAK,-.5);R('pantry','Pantry',1.47,XR,ZB,-4.34,TIL,-.5)
R('study','Library',XL,-1.47,.70,ZF,OAK,.5);R('music','Music room',XL,-1.47,-3.76,.56,OAK,.5);R('bathg','Guest bathroom',-3.30,-1.47,ZB,-3.90,TIL,0);R('laun','Laundry',XL,-3.44,ZB,-3.90,TIL,0);R('kitchen','Kitchen',1.47,XR,-10.3,-6.14,TIL,pi,G,3.1)
R('land','Landing',-XH,XH,ZB,ZF,OAK,0,U1,H1);R('main','Main bedroom',1.47,XR,-.20,ZF,OAK,-.5,U1,H1);R('dress','Dressing room',1.47,XR,-2.20,-.34,OAK,-.5,U1,H1);R('mbath','Main bathroom',1.47,XR,ZB,-2.34,TIL,-.5,U1,H1)
R('two','Mango bedroom',XL,-1.47,.70,ZF,OAK,.5,U1,H1);R('three','Hibiscus bedroom',XL,-1.47,-3.76,.56,OAK,.5,U1,H1);R('bathu','Bathroom',XL,-1.47,ZB,-3.90,TIL,0,U1,H1)
R('attic','Attic landing',-XH,XH,ZB,ZF,OAK,0,U2,3.05);R('art','Painting and kite room',-4.45,-1.47,ZB,ZF,OAK,.4,U2,3.05);R('play','Games attic',1.47,4.45,ZB,ZF,OAK,-.4,U2,3.05)
for i,n,y,h in(('twa','Tower corner',G,H0),('twb','Tower reading room',U1,H1),('twc','Tower lookout',U2,2.75)):R(i,n,TX-HT,TX+HT,TZ-HT,TZ+HT,OAK,pi,y,h)
EXT=len(RM)
R('gal','Front gallery',GX,1.26,ZF+E,GZ,DCK,0,G,3.64);R('gals','Side gallery',GX,XL-E,ZB,ZF,DCK,-pi/2,G,3.64);R('ugal','Upper front gallery',GX,1.26,ZF+E,GZ,DCK,0,U1,2.75);R('ugals','Upper side gallery',GX,XL-E,ZB,ZF,DCK,-pi/2,U1,2.75);R('bgal','Back gallery',XL,1.31,-8.3,ZB-E,DCK,pi,G,2.85)
W=[];D=[];TW_=('twa','twb','twc')
def win(i,w,c,hw,y0,y1,n=2):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
win('study',2,(-4.45,-2.6),.50,.35,2.75);win('salon',3,(1.0,3.3),.50,.35,2.75);win('dining',3,(-1.45,-3.1),.50,.35,2.75);win('pantry',3,(-5.15,),.36,1.15,2.55,1);win('laun',1,(-4.95,),.36,1.15,2.55,1);win('bathg',0,(-2.4,),.34,1.45,2.55,1)
win('kitchen',3,(-7.3,-9.1),.45,1.15,2.45);win('kitchen',0,(3.55,),.50,1.15,2.45)
win('two',2,(-4.45,-2.6),.46,.35,2.50);win('main',3,(1.0,3.3),.50,.55,2.60);win('dress',3,(-1.27,),.40,.85,2.55);win('mbath',3,(-4.1,),.40,1.10,2.55);win('mbath',0,(3.5,),.40,1.10,2.55);win('bathu',0,(-3.5,),.40,1.10,2.55);win('land',0,(0,),.50,.75,2.55)
win('attic',2,(-.52,.52),.36,.55,2.45,1);win('attic',0,(0,),.50,.75,2.35);win('art',2,(-2.55,),.42,.60,2.05);win('art',0,(-2.55,),.42,.75,2.05);win('play',0,(2.55,),.42,.75,2.05)
for i,a,b in(('twa',.45,2.85),('twb',.50,2.60),('twc',.70,2.15)):win(i,2,(TX,),.46,a,b);[win(i,w,(TZ,),.46,a,b) for w in(1,3)]
door('hall','gal',0,.70,2.55);door('hall','salon',2.2,.80,2.65);door('hall','dining',-2.3,.60,2.65);door('hall','study',3.68,.45,2.2);door('hall','music',-3.25,.42,2.2);door('hall','bathg',-4.95,.40,2.1);door('hall','bgal',.55,.50,2.3);door('salon','dining',3.5,.95,2.65);door('salon','twa',TX,.55,2.65)
door('dining','pantry',2.4,.44,2.2);door('pantry','kitchen',3.6,.50,2.2);door('kitchen','bgal',-7.2,.45,2.15);door('laun','bgal',-4.5,.42,2.1);door('study','gals',2.5,.62,2.45);door('study','music',-3.5,.70,2.45);door('music','gals',-1.6,.62,2.45)
door('land','ugal',0,.62,2.35);door('land','main',3.60,.45,2.15);door('land','two',3.68,.45,2.15);door('land','three',-3.25,.42,2.15);door('land','bathu',-4.95,.42,2.1);door('main','dress',2.5,.50,2.2);door('dress','mbath',2.5,.42,2.1);door('land','mbath',-4.9,.42,2.1);door('main','twb',TX,.55,2.45);door('two','ugals',2.5,.60,2.3);door('three','ugals',-1.6,.60,2.3)
door('attic','art',-4.2,.45,2.1);door('attic','play',-.5,.60,2.3);door('play','twc',TX,.40,2.0)
ST=lambda a,b,n,**k:dict(a=r_(a),b=r_(b),x0=-XH,x1=-.29,z0=-2.70,z1=3.0,ax=1,s=-1,n=n,well=[-XH,-.29,-2.70,2.45],rail=1,frame='white',mt='oak',stack=1,**k)
PLAN=dict(clip=99.,cliptop=.02,H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='haiti',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-1,16,18],path=[0,0,13.],foot=[0,-2.,15.,18.],rooms=RM,win=W,doors=D,out={i:(5,) for i in range(EXT,len(RM))},bare=[],sky=[],
 stairs=[ST('hall','land',23),ST('land','attic',21)],way=[(r_('gal'),r_('gals'),GX+.05,XL-E-.05,2.9),(r_('ugal'),r_('ugals'),GX+.05,XL-E-.05,2.45)],round={r_(i):dict(flat=.70,kind='oct') for i in TW_},
 trans=[(r_('hall'),r_(k),3.25,3) for k in('study','music','bathg')]+[(r_('hall'),r_('gal'),3.25,5)],
 vault={r_('art'):dict(p=[(SL,0.,CP),(0.,0.,FC)]),r_('play'):dict(p=[(-SL,0.,CP),(0.,0.,FC)])})
X0,X1,Z0,Z1=XL-E,XR+E,ZB-E,ZF+E;EV=RY-SL*(5.74);OV=.62;GR=.255;YU=7.50;YG=3.62;RT=(HT+E)/cos(pi/8)
TT=U2+2.95;TS=2.15   # the tower: top of its wall, how steep its hat is
OPN=[(2,TX-.708,TX+.708,0,U1-.17,Z1),(2,TX-.708,TX+.708,U1,U2-.06,Z1)]
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+OPN,EXT);T=s.wall;C=COL[0];B_=U1-.16
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1),(2,X0,X1,Z1)):T(w,3,a,b,GY,B_,at);T(w,0,a,b,B_,U2-.05 if w in(0,2) else EV,at)
    h=EV-U2+.05
    for w,at in((2,Z1),(0,Z0)):
        # the gable in strips, so that its windows are cut out cleanly
        for a,b in((X0,-3.2),(-3.2,-1.3),(-1.3,1.3),*(((1.3,3.95),(3.95,X1)) if w==0 else ((1.3,TX-.708),(TX+.708,X1)))):
            n=1;ya,yb=(RY-SL*abs(q)-.03 for q in(a,b));top=max(ya,yb,RY-.03 if a<0<b else 0);P=[(0,top-U2+.05),(b-a,top-U2+.05),(b-a,top-yb)]+([(-a,0)] if a<0<b else [])+[(0,top-ya)];lo=U2-.05;cut=U2+2.62
            if (a,b)==(-1.3,1.3):T(w,0,a,b,lo,cut,at);T(w,0,a,b,cut,top,at,[(0,top-cut),(b-a,top-cut),(b-a,top-yb),(-a,0),(0,top-ya)]);continue
            m=min(ya,yb)
            if m>U2+.1:T(w,0,a,b,lo,m,at);T(w,0,a,b,m,top,at,[(0,top-m),(b-a,top-m),(b-a,0)] if yb>ya else [(0,top-m),(b-a,top-m),(0,0)])
            else:T(w,0,a,b,lo,top,at,P)
    for w,a,b,at in((1,-10.44,Z0,1.33),(3,-10.44,Z0,X1),(0,1.33,X1,-10.44)):T(w,3,a,b,GY,3.35,at)
    b=(RY-.03-TT)/SL;T(2,0,TX-.70,b,TT,RY-.03-SL*(TX-.70),Z1,[(0,RY-.03-SL*(TX-.70)-TT),(b-TX+.70,RY-.03-SL*(TX-.70)-TT),(0,0)])   # the sliver of gable above the tower's wall
    kx=(1.33+X1)/2;ks=.44;kr=3.35+2.205*ks;T(0,0,1.33,X1,3.35,kr-.03,-10.44,[(0,kr-3.38),(X1-1.33,kr-3.38),((X1-1.33)/2,0)])
    g_=2.205+.34;d=g_*np.hypot(1,ks)
    for q in(1,-1):s.slope((kx,kr,-10.84),(0,0,1),10.84+Z0,(q*g_,-g_*ks,0),d,(q*ks,1,0))
    for i,y0,y1 in(('twa',-.04,B_),('twb',B_,U2-.12),('twc',U2-.12,TT)):tw.wall(r_(i),3 if i=='twa' else 0,y0,y1,C,(1,2,3),.14);tw.wall(r_(i),0,y0,y1,C,(0,),.05)
    tw.wall(r_('twa'),3,GY,-.04,C,(1,2,3),.14)
    g_=5.74+OV;d=g_*np.hypot(1,SL);Lz=Z1-Z0+1.5
    k_=np.hypot(1,SL);A_=Z1-.05-(Z0-.75);s.slope((0,RY,Z0-.75),(0,0,1),Lz,(-g_,-g_*SL,0),d,(-SL,1,0))
    s.slope((0,RY,Z0-.75),(0,0,1),A_,(g_,-g_*SL,0),d,(SL,1,0))   # the right side stops at the tower: its overhang is two pieces, one to either side
    for P_ in([(0,2.30*k_),(.05,2.30*k_),(.80,1.55*k_),(.80,0),(0,0)],[(0,d),(.80,d),(.80,4.75*k_),(.05,4.00*k_),(0,4.00*k_)]):s.slope((0,RY,Z1-.05),(0,0,1),.80,(g_,-g_*SL,0),d,(SL,1,0),P_)
    # roofs of the upper gallery: a gentle slope round the corner
    oe=GZ+.55-Z1;f=np.hypot(oe,oe*GR);L1=1.25-(X0-oe);s.slope((X0-oe,YU,Z1),(1,0,0),L1,(0,-oe*GR,oe),f,(0,1,GR),[(0,f),(L1,f),(L1,0),(oe,0)])
    L2=Z1+oe-(Z0-.3);s.slope((X0,YU,Z0-.3),(0,0,1),L2,(-oe,-oe*GR,0),f,(-GR,1,0),[(0,f),(L2,f),(L2-oe,0),(0,0)])
    bo=2.65;s.slope((X0-.25,YG,Z0),(1,0,0),1.33-X0+.25,(0,-bo*.20,-bo),np.hypot(bo,bo*.2),(0,1,-.20))
    # the tower's hat: eight steep faces over a flatter skirt
    for r0,r1,y0,y1 in((RT+.62,RT-.02,TT-.16,TT+.34),(RT-.02,.05,TT+.34,TT+.34+RT*TS)):
        for k in range(8):
            a,b=(pi/8+pi/4*(k+j) for j in(0,1));p=lambda r,t,y:np.array([TX+r*cos(t),y,TZ+r*sin(t)]);A,B,Q,S_=p(r0,a,y0),p(r0,b,y0),p(r1,a,y1),p(r1,b,y1);u=B-A;L=np.linalg.norm(u);u/=L;m=(Q+S_)/2;dn=(A+B)/2-m;d=np.linalg.norm(dn);n=np.cross(u,dn/d);n=n if n[1]>0 else -n;l=np.linalg.norm(S_-Q)
            s.slope(m-u*L/2,tuple(u),L,tuple(dn/d),d,n,[(0,d),(L,d),((L+l)/2,0),((L-l)/2,0)])
P='white';F='trenc';TB='white#f3ead6'
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;st=lambda p,q,w,h,mat=P:strut(g(EXT,mat),mat,np.array(p,float),np.array(q,float),(0,1.,0) if abs(np.array(q)-np.array(p))[1]<.9*np.linalg.norm(np.array(q,float)-np.array(p,float)) else (1.,0,.3),w,h)
    def shut(tr,w,u,lo,hi,at,wd):   # one leaf of a pair of louvered shutters, folded back on the wall
        for q in(u-wd/2+.025,u+wd/2-.025):tr.bar(w,q,(lo+hi)/2,at,.05,.05,hi-lo,.035,F)
        for y in(lo+.03,(lo+hi)/2,hi-.03):tr.bar(w,u,y,at,.05,wd,.06,.035,F)
        n=round((hi-lo)/.095)
        for j in range(n):tr.bar(w,u,lo+(hi-lo)*(j+.5)/n,at,.046,wd-.09,.075,.012,F,rx=.55 if w in(0,2) else 0,rz=0 if w in(0,2) else .55)
    def casing(tr,gl,w,a,b,lo,hi,at,sh=True,small=False):
        c=(a+b)/2;V=b-a;tr.sash(gl,w,a,b,lo,hi,at);tr.bar(w,c,(lo+hi)/2,at,-.066,.05,hi-lo,.036,P) if V>.6 else None;tr.bar(w,c,lo+(hi-lo)*.72,at,-.066,V,.034,.03,P);tr.bar(w,c,lo+(hi-lo)*.36,at,-.066,V,.026,.026,P)
        for q in(a-.05,b+.05):tr.bar(w,q,(lo+hi)/2,at,.018,.10,hi-lo+.02,.045,P)
        tr.bar(w,c,hi+.065,at,.022,V+.26,.13,.055,P);tr.bar(w,c,hi+.15,at,.045,V+.34,.04,.10,P);tr.bar(w,c,lo-.045,at,.045,V+.26,.055,.11,P)
        if not small:
            for j in range(5):q=(j-2)/2;tr.bar(w,c+q*V*.42,hi+.19+.05*(1-q*q),at,.03,.07,.10+.10*(1-q*q),.025,P)   # a little carved crest
        if sh:
            for k in(-1,1):shut(tr,w,(a if k<0 else b)+k*(.115+V/4),lo,hi,at,V/2)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;V=b-a;casing(t,glass,w,a,b,lo,hi,at,sh=V>.8 and not(w==2 and lo>U2) and not(at==-10.44),small=w==2 and lo>U2 and abs(c)<1)
    CR={r_(i) for i in TW_}
    for k,w,a,b,lo,hi,_ in W:
        if k in CR:gl=[];y=RM[k][8];casing(Trim(g,(EXT,100+10*k+w),GY),gl,w,a,b,lo+y,hi+y,(TZ-HT-E,TX-HT-E,TZ+HT+E,TX+HT+E)[w],sh=False);glass.append(('r',k,*gl[0]))
    for w,a,b,lo,hi,at in doors:
        if any(abs(a-o[1])<.01 and abs(lo-o[3])<.05 and w==o[0] for o in OPN):continue
        c=(a+b)/2;V=b-a;T_=3.38 if (w==2 and lo<1) else hi
        for q in(a-.055,b+.055):bar(w,q,(lo+T_)/2,at,.018,.11,T_-lo+.02,.045,P)
        bar(w,c,T_+.075,at,.022,V+.30,.14,.055,P);bar(w,c,T_+.165,at,.045,V+.38,.045,.10,P);bar(w,c,lo-.021,at,-.07,V+.02,.05,.17,'pine')
        if V>1.1 and w==1:[shut(t,w,(a if k<0 else b)+k*(.125+V/4),lo+.03,hi,at,V/2) for k in(-1,1)]
    # ---- the frame: painted timbers with brick between them, on the ground floor
    ops=[(w,a-.20,b+.20,lo,hi,at) for w,a,b,lo,hi,at in list(wins)+[d for d in doors]+OPN]
    def frame(w,a,b,y0,y1,at,skip=()):
        al=w in(0,2);q=[o for o in ops if o[0]==w and abs(o[5]-at)<.02 and o[3]<y1-.1 and o[1]<b and o[2]>a];hd=2.98
        for y,h in((y0+.10,.20),(hd+.06,.14),(y1-.09,.18)):
            cu=sorted((o[1]+.08,o[2]-.08) for o in q if o[3]<y<o[4]+.12 or (o[0]==2 and abs(o[1]+o[2])<.5 and y<3.5)) if y<y1-.2 else [];x=a
            for p,r in cu+[(b,b)]:
                if p-x>.05:bar(w,(x+p)/2,y,at,.012,p-x,h,.05,TB)
                x=max(x,r)
        fr=[];x=a
        for o in sorted(q,key=lambda o:o[1]):fr.append((x,o[1]+.10));x=o[2]-.10
        fr.append((x,b))
        for p,r in fr:
            if r-p<.12:continue
            n=max(1,round((r-p)/.95));[bar(w,min(max(p+(r-p)*j/n,a+.07),b-.07),(y0+y1)/2,at,.016,.14,y1-y0-.02,.055,TB) for j in range(n+1)]
            for j in range(n):
                u,v=p+(r-p)*j/n+.07,p+(r-p)*(j+1)/n-.07
                if v-u<.35:continue
                yy=(y0+.20,hd-.01);m=(yy[0]+yy[1])/2;bar(w,(u+v)/2,m,at,.010,v-u,.11,.046,TB);s=1 if (u+v)/2<(a+b)/2 else -1
                for e0,e1 in((yy[0],m-.05),(m+.05,yy[1])):H_=e1-e0;V_=v-u;bar(w,(u+v)/2,(e0+e1)/2,at,.008,np.hypot(V_,H_)-.08,.09,.042,TB,**({'rz':s*np.arctan2(H_,V_)*(1 if al else 1)} if al else {'rz':s*np.arctan2(H_,V_)}))
    Y1=U1-.16
    for w,a,b,at in((0,X0,1.33,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1),(2,X0,1.25,Z1)):frame(w,a,b,0,Y1,at)
    for w,a,b,at in((1,-10.44,Z0,1.33),(3,-10.44,Z0,X1),(0,1.33,X1,-10.44)):frame(w,a,b,0,3.35,at)
    # belts, corner boards, and boards along the eaves
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1),(2,X0,1.3,Z1),(2,4.95,X1,Z1)):bar(w,(a+b)/2,U1-.10,at,.03,b-a+.06,.22,.07,P);bar(w,(a+b)/2,U1+.04,at,.05,b-a+.10,.05,.12,P)
    for x,z in((X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1)):B(.15,EV-U1,.15,(x,(EV+U1)/2,z),P)
    for w,x in((1,X0),(3,X1)):bar(w,(Z0+Z1)/2,EV-.27,x,.03,Z1-Z0,.26,.06,P)
    for q in(-1,1):B(OV,.02,Z1-Z0+1.42,(q*(5.74+OV/2),EV-.09,(Z0+Z1)/2),P,rz=-q*np.arctan(SL)) if 0 else None
    # ---- fretwork
    def drop(tr,w,u,y,at,o,s=1.,mat=P):   # a pointed drop with a ring in it
        tr.bar(w,u,y-.07*s,at,o,.10*s,.10*s,.022,mat,rz=pi/4);tr.bar(w,u,y-.17*s,at,o,.045*s,.045*s,.022,mat,rz=pi/4);tr.bar(w,u,y-.008,at,o,.15*s,.05*s,.024,mat)
    def fringe(w,a,b,y,at,o,s=1.):
        n=max(1,round((b-a)/(.17*s)))
        for j in range(n):drop(t,w,a+(b-a)*(j+.5)/n,y,at,o,s)
    def vergeb(at,sg,x0=0.,ry=RY,hw=5.74+OV,sl=SL,ov=.75,k=1.,hide=None):   # the carved boards of a gable
        z=at+sg*ov;an=np.arctan(sl);l=hw*np.hypot(1,sl)
        for e in(-1,1):
            for u0,u1 in (((0,hide[0]),(hide[1],hw)) if hide and e>0 else ((0,hw),)):
                um=(u0+u1)/2;l=(u1-u0)*np.hypot(1,sl);B(l,.30*k,.05,(x0+e*um,ry-um*sl-.16*k,z),P,rz=-e*an);B(l,.06,.10,(x0+e*um,ry-um*sl+.015,z),F,rz=-e*an)
            n=round(hw*np.hypot(1,sl)/(.24*k))
            for j in range(n):
                f=(j+.5)/n
                if f>.985 or hide and e>0 and hide[0]-.05<hw*f<hide[1]+.05:continue
                x=x0+e*hw*f;y=ry-hw*sl*f-.40*k;B(.15*k,.15*k,.026,(x,y,z),P,rz=pi/4);B(.06*k,.06*k,.026,(x,y-.14*k,z),F,rz=pi/4)
        t.lathe([(0,0),(.055,0),(.055,.55),(.11,.62),(.06,.72),(.035,1.15),(.07,1.22),(.02,1.34),(0,1.60)],(x0,ry-.30,z),12,P)
        B(.11*k,1.5*k,.06,(x0,ry-.85*k,z),P);yb=ry-1.55*k-.0;hb=(1.55*k)/sl-.06;B(2*hb,.10*k,.05,(x0,yb,z),P)   # king post, tie, and a sunburst between them
        for j in range(1,10):
            a=pi*j/10;ra=min(.95*k,(hb*sl-.0)/(sin(a)+sl*abs(cos(a)))-.10);ra>.3 and st((x0+.16*k*cos(a),yb+.16*k*sin(a),z),(x0+ra*cos(a),yb+ra*sin(a),z),.035,.03)
        for a in np.linspace(0,pi,9)[:-1]:st((x0+.18*k*cos(a),yb+.18*k*sin(a),z),(x0+.18*k*cos(a+pi/8),yb+.18*k*sin(a+pi/8),z),.045,.035,F)
        n=round(2*hb/.17)
        for j in range(n):x=x0-hb+2*hb*(j+.5)/n;B(.10,.10,.022,(x,yb-.10,z),P,rz=pi/4)
    vergeb(Z1,1,hide=(1.60,4.72));vergeb(Z0,-1)
    vergeb(-10.44,-1,(1.33+X1)/2,3.35+2.205*.44,2.545,.44,.40,.55)
    for q in(-1,1):   # eaves of the big roof
        x=q*(5.74+OV);y=RY-SL*(5.74+OV);B(.05,.20,Z1-Z0+1.5,(x,y-.08,(Z0+Z1)/2),P)
        n=round((Z1-Z0+1.4)/.20)
        for j in range(n):B(.022,.11,.11,(x,y-.24,Z0-.7+(Z1-Z0+1.4)*(j+.5)/n),P,rx=pi/4)
        B(OV*np.hypot(1,SL),.02,Z1-Z0+1.44,(q*(5.74+OV/2),EV-OV*SL/2-.05,(Z0+Z1)/2),P,rz=-q*np.arctan(SL))
    for q in(-.008,):B(.24,.05,Z1-Z0+1.52,(-.09,RY+.0,(Z0+Z1)/2),'steel#8d4a40',rz=np.arctan(SL));B(.24,.05,Z1-Z0+1.52,(.09,RY+.0,(Z0+Z1)/2),'steel#8d4a40',rz=-np.arctan(SL))
    # ---- the galleries
    oe=GZ+.55-Z1;zp,xp=GZ-.02,GX+.02;ye=YU-oe*GR;XE=1.18
    for zz,l,cx in((GZ+.55,XE-(X0-oe),(XE+X0-oe)/2),):B(l,.18,.03,(cx,ye-.07,zz),P)
    B(.03,.18,GZ+.55-Z0+.3,(X0-oe,ye-.07,(GZ+.55+Z0-.3)/2),P);fringe(2,X0-oe,XE,ye-.16,GZ+.55,0,.8);fringe(1,Z0-.3,GZ+.55,ye-.16,X0-oe,0,.8)
    m_=g(EXT,P);dy=.035;q_=oe-.03
    for V in([(XE,YU-dy,Z1),(X0,YU-dy,Z1),(X0-q_,YU-q_*GR-dy,Z1+q_),(XE,YU-q_*GR-dy,Z1+q_)],[(X0,YU-dy,Z0-.28),(X0-q_,YU-q_*GR-dy,Z0-.28),(X0-q_,YU-q_*GR-dy,Z1+q_),(X0,YU-dy,Z1)],[(X0-.24,YG-dy,Z0),(1.31,YG-dy,Z0),(1.31,YG-2.62*.2-dy,Z0-2.62),(X0-.24,YG-2.62*.2-dy,Z0-2.62)]):
        V=np.array(V,float);n_=np.cross(V[1]-V[0],V[2]-V[0]);n_/=np.linalg.norm(n_);F_=np.array([(0,1,2),(0,2,3)]);F_=F_ if n_[1]<0 else F_[:,::-1];n_=n_ if n_[1]<0 else -n_;m_.add(P,V,F_,V[:,[0,2]],(1,1,1),np.tile(n_,(4,1)))
    def post(x,z,y0,h):
        B(.13,h,.13,(x,y0+h/2,z),P);B(.18,.16,.18,(x,y0+.08,z),P);B(.18,.05,.18,(x,y0+1.12,z),P)
        for q,w_,m in((h-.62,.17,F),(h-.56,.20,P),(h-.04,.20,P)):B(w_,.05,w_,(x,y0+q,z),m)
    def bay(p,q,al,at,y0,yb,rail=True,br=.62):   # between two posts: a spindle frieze, curled brackets, a rail of turned staves
        c=(p+q)/2;V=q-p-.13;pt=(lambda u,y_,o=0:(u,y_,at+o)) if al else (lambda u,y_,o=0:(at+o,y_,u));ry=0 if al else pi/2;yb=y0+yb
        B(V,.045,.045,pt(c,yb-.34),P,ry=ry);k=max(2,round(V/.13))
        for i in range(k):u=c-V/2+V*(i+.5)/k;B(.022,.28,.022,pt(u,yb-.18),P,ry=ry);B(.05,.05,.03,pt(u,yb-.18),F if i%2 else P,ry=ry,rx=0)
        r=min(br,V*.36)
        for s_ in(-1,1):
            e=c+s_*V/2;f=lambda a_,rr:pt(e-s_*(r-rr*cos(a_)),yb-.36-(r-rr*sin(a_)))
            arc=[f(a_,r) for a_ in np.linspace(.02,pi/2-.02,8)];[st(p_,q2,.032,.034) for p_,q2 in zip(arc,arc[1:])]
            for cc_,rr in((.30,.105),(.60,.055),(.13,.055)):   # rings in the corner, like a curl of vine
                o=(r*(.30 if cc_==.30 else .12 if cc_==.60 else .58),r*(.30 if cc_==.30 else .58 if cc_==.60 else .12));C=[pt(e-s_*(o[0]+rr*r/.62*cos(a_)),yb-.36-(o[1]+rr*r/.62*sin(a_))) for a_ in np.linspace(0,2*pi,9)];[st(p_,q2,.022,.020) for p_,q2 in zip(C,C[1:])]
        n=max(1,round((V-2*r)/.17))
        if V-2*r>.3:
            for j in range(n):u=c-(V-2*r)/2+(V-2*r)*(j+.5)/n;B(.10,.10,.022,pt(u,yb-.42),P,ry=ry,rz=0) if 0 else B(.07,.10,.022,pt(u,yb-.41),P,ry=ry)
        if rail:
            B(V,.055,.11,pt(c,y0+1.04),P,ry=ry);B(V,.05,.05,pt(c,y0+.94),P,ry=ry);B(V,.05,.06,pt(c,y0+.12),P,ry=ry);k=round(V/.115)
            for i in range(k):u=c-V/2+V*(i+.5)/k;B(.024,.78,.024,pt(u,y0+.53),P,ry=ry);B(.058,.20,.022,pt(u,y0+.53),P if i%2 else F,ry=ry)
    PX=[xp,-5.75,-3.55,-1.25,1.17];PZ_=[Z0+.02,-3.6,-1.0,1.7,4.6]
    for y0,h in((0,3.34),(U1,2.62)):
        for x in PX:post(x,zp,y0,h)
        for z in PZ_:post(xp,z,y0,h)
        for a,b in zip(PX,PX[1:]):bay(a,b,True,zp,y0,h,not(y0==0 and a==-1.25))
        for a,b in zip(PZ_,PZ_[1:]+[zp]):bay(a,b,False,xp,y0,h)
        bay(xp,X0,True,Z0+.02,y0,h,True,.5) if y0 else bay(xp,X0,True,Z0+.02,y0,h,True,.5)
        B(XE-xp+.14,.14,.11,((XE+xp)/2,y0+h+.05,zp),P);B(.11,.14,zp-Z0+.1,(xp,y0+h+.05,(zp+Z0)/2),P)
    for y in(-.03,U1-.03):   # floors of boards, with a beam along the edge
        B(XE-GX+.16,.05,GZ-Z1+.10,((XE+GX)/2+.02,y,(GZ+Z1)/2+.03),'pine');B(X0-GX+.05,.05,Z1-Z0,((X0+GX)/2-.03,y,(Z0+Z1)/2),'pine')
        B(XE-GX+.16,.26,.06,((XE+GX)/2,y-.15,GZ+.06),P);B(.06,.26,GZ-Z0+.1,(GX-.05,y-.15,(GZ+Z0)/2),P);B(X0-GX,.26,.06,((X0+GX)/2,y-.15,Z0-.0),P)
    B(XE-GX,.02,GZ-Z1,((XE+GX)/2,U1-.25,(GZ+Z1)/2),P);B(X0-GX,.02,Z1-Z0,((X0+GX)/2,U1-.25,(Z0+Z1)/2),P)
    for j in range(8):B(.07,.10,GZ-Z1-.1,(GX+.6+1.1*j,U1-.30,(GZ+Z1)/2),P)
    for j in range(8):B(X0-GX-.1,.10,.07,((X0+GX)/2,U1-.30,Z0+.7+1.25*j),P)
    for x in PX:B(.42,-GY-.10,.42,(x,(GY-.10)/2,zp-.06),'limest#c9bda6')
    for z in PZ_:B(.42,-GY-.10,.42,(xp+.06,(GY-.10)/2,max(z,Z0+.2)),'limest#c9bda6')
    for a,b in zip(PX,PX[1:]):
        if a!=-1.25:t.skirt(a+.2,b-.2,True,GZ+.02,1,P)
    for a,b in zip(PZ_,PZ_[1:]+[zp]):t.skirt(a+.2,b-.2,False,GX-.02,-1,P)
    t.skirt(xp+.2,X0,True,Z0-.0,-1,P)
    # ---- steps, front and back
    def stepd(x0,x1,z,q,n=6,run=.30):
        ri=-GY/n
        for i in range(n-1):B(x1-x0,ri*(n-1-i)+.0,run+.01,((x0+x1)/2,GY+ri*(n-1-i)/2,z+q*(run*(i+.5))),'limest#c9bda6');B(x1-x0+.06,.045,run+.05,((x0+x1)/2,GY+ri*(n-1-i)-.01,z+q*(run*(i+.5)+.01)),'limest#dccfb6')
        for x in(x0-.16,x1+.16):
            L_=run*(n-1);h=ri*(n-1);an=np.arctan2(h,L_);B(.24,.55,L_/cos(an)+.15,(x,-.5*h-.30,z+q*L_/2),'limest#c9bda6',rx=q*an) if 0 else None
            for i in range(n-1):B(.26,ri*(n-1-i)+.12,run+.005,(x,GY+(ri*(n-1-i)+.12)/2,z+q*(run*(i+.5))),'limest#c9bda6')
            for yy,w_ in((.98,.07),(.20,.045)):st((x,yy-.04,z),(x,yy-.04-h,z+q*L_),w_,.06)
            k=round(L_/.13)
            for i in range(k):u=(i+.5)/k;B(.024,.76,.024,(x,.56-h*u,z+q*L_*u),P)
            u=1.02;B(.13,1.22,.13,(x,.56-h,z+q*L_*u),P);t.lathe([(0,0),(.05,0),(.085,.07),(.06,.14),(0,.19)],(x,1.17-h,z+q*L_*u),14,F)
    stepd(-1.02,.94,GZ+.10,1);stepd(-3.7,-2.3,-8.42,-1)
    # ---- the back gallery
    B(1.31-XL,.05,2.2,((1.31+XL)/2,-.03,-7.24),'pine');B(1.31-XL,.24,.06,((1.31+XL)/2,-.17,-8.33),P);B(.06,.24,2.2,(XL-.02,-.17,-7.24),P);QX=[XL+.06,-3.86,-2.14,-.4,1.22]
    for x in QX:post(x,-8.22,0,2.78);B(.34,-GY-.1,.34,(x,(GY-.1)/2,-8.20),'limest#c9bda6')
    for a,b in zip(QX,QX[1:]):bay(a,b,True,-8.22,0,2.78,a!=-3.86,.46);a!=-3.86 and t.skirt(a+.16,b-.16,True,-8.30,-1,P)
    bay(-8.22,Z0+.05,False,XL+.06,0,2.78,True,.46);t.skirt(-8.2,Z0,False,XL-.02,-1,P);B(1.31-XL+.2,.12,.09,((1.31+XL)/2,2.84,-8.22),P);B(1.33-X0+.25,.14,.03,((1.33+X0-.25)/2,YG-.60,Z0-2.65),P);fringe(0,X0-.25,1.33,YG-.66,Z0-2.65,0,.7)
    # ---- the tower
    k8=[(TX+RT*cos(pi/8+pi/4*j),TZ+RT*sin(pi/8+pi/4*j)) for j in range(8)]
    def ringb(y,h,o,mat=P,d=.06):
        for j in range(8):
            a=pi/4*(j+1)
            if abs(a%(2*pi)-3*pi/2)<.1:continue
            r=HT+E+o;l=2*(r)*np.tan(pi/8);B(l,h,d,(TX+r*cos(a),y,TZ+r*sin(a)),mat,ry=pi/2-a)
    for y,h,o,m in((U1-.10,.22,.03,P),(U1+.04,.05,.06,P),(U2-.16,.20,.03,P),(U2-.03,.05,.06,P),(TT-.12,.26,.03,P),(-.02,.14,.03,P),(3.02,.10,.015,F),(U1+2.95,.10,.015,F)):ringb(y,h,o,m)
    for x,z in k8:
        if z<TZ-HT+.3:continue
        a=np.arctan2(z-TZ,x-TX);B(.13,TT+.10,.13,(x,TT/2-.05,z),P,ry=pi/2-a)
        for j in range(7):u=(j+.5)/7*pi/2;r=RT+.07+.50*(1-cos(u));B(.05,.05,.10,(TX+r*cos(a),TT-.72+.58*sin(u),TZ+r*sin(a)),P,ry=pi/2-a)
    for j in range(8):
        a=pi/4*j;r=(RT+.62)*cos(pi/8);l=2*r*np.tan(pi/8);B(l,.16,.03,(TX+r*cos(a),TT-.24,TZ+r*sin(a)),P,ry=pi/2-a);n=round(l/.17)
        for i in range(n):u=-l/2+l*(i+.5)/n;B(.10,.10,.022,(TX+r*cos(a)-u*sin(a),TT-.36,TZ+r*sin(a)+u*cos(a)),P,ry=pi/2-a,rz=pi/4)
        b=pi/8+a;st((TX+(RT+.62)*cos(b),TT-.14,TZ+(RT+.62)*sin(b)),(TX+(RT-.02)*cos(b),TT+.36,TZ+(RT-.02)*sin(b)),.09,.05,'steel#8d4a40');st((TX+(RT-.02)*cos(b),TT+.36,TZ+(RT-.02)*sin(b)),(TX,TT+.38+RT*TS,TZ),.08,.05,'steel#8d4a40')
    V=[(TX+(RT+.60)*cos(pi/8+pi/4*j),TT-.18,TZ+(RT+.60)*sin(pi/8+pi/4*j)) for j in range(8)];V=np.array(V);m_.add(P,V,np.array([(0,j,j+1) for j in range(1,7)]),V[:,[0,2]],(1,1,1),np.tile((0,-1.,0),(8,1)))
    t.lathe([(0,0),(.16,0),(.12,.10),(.05,.20),(.05,.42),(.14,.52),(.14,.60),(.04,.72),(.03,1.25),(0,1.5)],(TX,TT+.30+RT*TS-.10,TZ),14,F)
    # the kitchen's chimney, and wall lamps' brackets come with the furniture
    B(.60,2.05,.60,(2.1,4.25,-9.7),'brickt');[B(.68+.08*i,.09,.68+.08*i,(2.1,5.22+.09*i,-9.7),'brickt') for i in range(3)]
def fret(pb,c,V,y,h):pass
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        if i in('salon','dining','main','study','music','hall','land'):   # a ceiling of boards between flat ribs
            m=g((r,4),P);al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);n=max(3,round((a1-a0)/.85))
            for k in range(1,n):
                c=a0+(a1-a0)*k/n
                if i in('hall','land') and -2.8<c<2.6:vic.bx(m,P,(x1+.20),.05,.09,((x1-.20)/2,y+h-.025,c),r=.006,seg=.9);continue
                vic.bx(m,P,.09 if al else b1-b0,.05,b1-b0 if al else .09,(c,y+h-.025,(b0+b1)/2) if al else ((b0+b1)/2,y+h-.025,c),r=.006,seg=.9)
    for a,(u0,u1),z,yy in(('salon',(3.5-.95,3.5+.95),-.20,2.65),('study',(-4.2,-2.8),.70,2.45)):   # a fretwork spandrel in the two wide openings
        k=r_(a);m=g((k,0),P);c=(u0+u1)/2;V=u1-u0
        for s in(-1,1):
            R_=.42;f=lambda t_:(c+s*(V/2-R_+R_*cos(t_)),yy-R_+R_*sin(t_)-.02,z-.06);A=[f(v) for v in np.linspace(.02,pi/2-.02,8)]
            for p,w in zip(A,A[1:]):strut(m,P,np.array(p),np.array(w),(0,0,1.),.03,.03)
            for o,rr in((.13,.085),(.29,.05)):
                C=[(c+s*(V/2-(o if rr>.06 else .07)-rr*cos(v)),yy-(o if rr>.06 else o)-rr*sin(v),z-.06) for v in np.linspace(0,2*pi,9)];[strut(m,P,np.array(p),np.array(w),(0,0,1.),.02,.02) for p,w in zip(C,C[1:])]
REG=dict(n='Haitian gingerbread house',model='Haitian gingerbread house',style='Haitian gingerbread house',look=2,after='haban',heat='AC',tp="[('bt_wood','#8a5f3c')]",ent=['gal',0,6.4,0],
 note='Between about 1880 and 1925, some three hundred gingerbread houses went up in Port-au-Prince and its hills. Haitian builders took patterns from Europe and North America and made them their own: tall rooms, deep galleries for shade, steep roofs that shed the rain, heavy shutters against storms, and lacework cut from wood. Many of them came through the great earthquake of 2010, because a timber frame bends before it breaks. This house is our own design in that manner.',
 hs=dict(sky='sky2',r0=0,yr=1905,sz='Large',d='A tall wooden house from the hills of Port-au-Prince, Haiti, with lacework cut from wood along every edge. Galleries wrap two floors, an eight-sided tower climbs past the roof, and the attic holds a room for games and a room for paint and kites. Inside: a music room, a library, a salon and a big kitchen. Outside: a mango tree, hibiscus, a vegetable garden and a court for football.'),
 lot="""n='Haitian gingerbread house',D=18.6,gy=1.05,dx=9.1,px=0,front=(0,9.0),drive=(3.0,1.45),ground='lawn',yard='haiti',lab=17.0,letter='mblack',
  body=[(-5.74,5.74,-6.14,4.64),(1.33,5.74,-10.44,-6.1),(1.26,4.94,4.6,8.18)],flat=[(-7.9,1.26,4.64,7.35),(-7.9,-5.74,-6.14,4.64),(-5.6,1.33,-8.33,-6.14)],step=[(-1.02,.94,7.38,8.9,0,-1.05),(-3.7,-2.3,-9.92,-8.40,-1.05,0)],
  low=[(-7.95,-1.25,7.22,7.34,0,1.05),(-7.95,-7.82,-6.14,7.3,0,1.05),(-7.9,-5.74,-6.18,-6.06,0,1.05),(-5.6,-3.9,-8.3,-8.15,0,1.05),(-2.1,1.3,-8.3,-8.15,0,1.05),(-5.62,-5.48,-8.3,-6.14,0,1.05),(-1.30,-1.05,7.4,8.9,-1.05,.5),(.97,1.22,7.4,8.9,-1.05,.5),(-3.98,-3.73,-9.92,-8.4,-1.05,.5),(-2.27,-2.02,-9.92,-8.4,-1.05,.5)],
  path=[(0,11.4),(0,8.8)],back=[(-3.0,-12.2),(-3.0,-9.85)],wstep=[(-1.35,1.25,7.3,9.0),(-4.0,-2.0,-10.0,-8.3)],edge=[(-8.1,1.3,4.5,7.55),(-8.1,-5.7,-6.4,4.64),(-5.8,6.05,-6.4,4.9),(1.05,6.05,-10.75,-6.1),(-5.8,1.4,-8.5,-6.1),(1.0,5.2,4.6,8.45)],
  lamps=[(-.9,2.2,5.0,.7),(.9,2.2,5.0,.7)],park=[('car_wagon',9.1,4.4,'#3f6b75',0,0)]""",
 yard="('binga',7.9,-3.0,P/2)")
