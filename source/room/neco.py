"""A New England coastal house of about 1890: gray cedar shingles, a big gambrel roof turned to the street, white trim, a glazed sunroom, a back porch with a sea balcony on top. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.62,.50,.36);TIL=(.62,.62,.60);GRY=(.55,.58,.58);G=0;EXT=16;WOOD='white';U=3.35;H1,H2,HK=3.0,2.5,2.4;GY=-.60
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-5.6,5.6,-4.6,4.6;L_,R_=-1.62,1.62;X=4.85
F1=[(-4.95,-4.0),(-3.25,-2.3),(2.3,3.25),(4.0,4.95)];F2=[(-4.35,-3.45),(-2.95,-2.05),(2.05,2.95),(3.45,4.35)]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='neco',rail='oak',ground=1,gy=GY,lot=[0,-.4,10.4,8.6],path=[0,0,8.4],foot=[-.5,-.5,9,7],rooms=[
 R('hall','Front hall',-1.5,1.5,C,D,PIN,0),R('living','Living room',A,L_,-.2,D,PIN,.6),R('den','Library',A,L_,C,-.32,PIN,.6),R('kitchen','Kitchen',R_,B_,-.88,D,PIN,-.6),R('dining','Dining room',R_,B_,C,-1.0,PIN,-.6),
 R('sun','Sunroom',-9.0,-5.72,-3.2,1.6,TIL,.6,G,HK),R('mud','Mudroom and laundry',5.72,8.0,-1.4,1.4,TIL,-.3,G,HK),R('wash','Guest bathroom',5.72,8.0,-4.4,-1.52,TIL,-.3,G,HK),
 R('landing','Upstairs hall',-1.5,1.5,C,D,PIN,pi,U,H2),R('main','Main bedroom',-X,L_,.8,D,PIN,.6,U,H2),R('closet1','Main bedroom closet',-X,L_,-.5,.68,PIN,.5,U,H2),R('bathu','Bathroom',-X,L_,C,-.62,TIL,.5,U,H2),
 R('bunk','Bunk room',R_,X,.8,D,PIN,-.6,U,H2),R('closet2','Bunk room closet',R_,3.15,-.5,.68,PIN,-.3,U,H2),R('closet3','Guest closet',3.27,X,-.5,.68,PIN,-.3,U,H2),R('guest','Guest bedroom',R_,X,C,-.62,PIN,-.6,U,H2),
 R('porch','Front porch',-1.6,1.6,4.74,6.3,GRY,0,G,2.5),R('bporch','Back porch',A,B_,-7.2,-4.74,GRY,pi,G,2.86),R('balc','Sea balcony',-3.4,3.4,-7.2,-4.74,GRY,pi,U,2.5),R('stoop','Side stoop',5.86,8.0,1.54,2.7,GRY,-pi/2,G,2.4)],
 win=[(1,2,a,b,.95,2.45,1) for a,b in F1[:2]]+[(3,2,a,b,.95,2.45,1) for a,b in F1[2:]]+[(1,1,1.95,2.65,.75,2.45,1),(1,1,3.9,4.45,.75,2.45,1),(2,0,-4.95,-4.05,.75,2.45,1),(2,0,-3.3,-2.4,.75,2.45,1),(3,3,2.45,3.65,1.05,2.4,1)]
  +[(5,1,a,a+1.32,.55,2.2,1) for a in(-2.95,-1.46,.03)]+[(5,w,a,a+1.25,.55,2.2,1) for w in(0,2) for a in(-8.75,-7.3)]+[(6,3,-.45,.45,.95,2.15,1),(7,0,6.45,7.25,1.2,2.1,1),(7,3,-3.4,-2.6,1.2,2.1,1)]
  +[(9,2,a,b,.6,2.1,1) for a,b in F2[:2]]+[(12,2,a,b,.6,2.1,1) for a,b in F2[2:]]+[(8,2,-.5,.5,.6,2.1,1),(11,0,-4.0,-2.7,.95,2.1,1),(15,0,3.65,4.5,.6,2.1,1)],
 doors=[(0,1,2.4,3.9,2.3),(0,2,-3.9,-3.0,2.12),(1,2,-5.1,-4.2,2.12),(0,3,2.6,3.5,2.12),(0,4,-4.3,-3.4,2.12),(3,4,2.3,3.8,2.3),(1,5,.15,1.4,2.12),(2,5,-2.5,-1.6,2.12),(3,6,.1,1.0,2.1),(6,7,6.35,7.15,2.05),
  (8,9,2.4,3.25,2.05),(9,10,-3.9,-3.05,2.05),(8,11,-4.3,-3.45,2.05),(8,12,2.4,3.25,2.05),(12,13,2.0,2.8,2.05),(14,15,3.7,4.5,2.05),(8,15,-4.3,-3.45,2.05),(0,16,-.5,.5,2.15),(0,17,-1.15,-.2,2.12),(4,17,2.7,4.5,2.2),(8,18,-.95,-.05,2.08),(6,19,6.35,7.25,2.1)],
 out={16:(5,),17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=.42,x1=1.5,z0=-2.6,z1=1.8,ax=1,s=-1,n=18,well=[.42,1.5,-2.6,1.4],flip=1,cap=2.96,main=1)])
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-1.5,5.6,-4.4,2.6,Bs.ST,-.5,'raw'),('mech','Furnace room',-5.6,-1.62,-4.4,.6,Bs.CO,.6,'raw')],[(0,1,-1.0,-.1,2.05)],Bs.below(0,.42,1.5,-2.6))
XA=5.74;ZB,ZF=-4.74,4.74;XK,YK=5.02,5.98;S1=.56;RY=YK+XK*S1;XE,YE=5.98,3.16;OV=.36;YS=YK-(XA-XK)*(YK-YE)/(XE-XK);WT,WL=3.10,.145
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-XA,XA,ZB),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(2,-XA,XA,ZF)):W(w,3,a,b,GY,-.06,at)
    for w,at in((0,ZB),(2,ZF)):   # the gable walls in pieces: windows are only cut out of the square ones
        W(w,0,-XK,XK,-.06,YK,at);W(w,0,-XK,XK,YK,RY,at,[(0,RY-YK),(2*XK,RY-YK),(XK,0)])
        for q in(-1,1):a,b=sorted((q*XK,q*XA));W(w,0,a,b,-.06,YS,at);W(w,0,a,b,YS,YK,at,[(0,YK-YS),(XA-XK,YK-YS),(XA-XK if q<0 else 0,0)])
    for w,at,z0,z1 in((1,-XA,-3.34,1.74),(3,XA,-4.54,1.54)):W(w,0,ZB,z0,-.06,YS,at);W(w,0,z1,ZF,-.06,YS,at);W(w,0,z0,z1,2.75,YS,at)
    d=np.hypot(XK+.12,(XK+.12)*S1)
    for q in(-1,1):
        s.slope((0,RY+.03,ZB-OV),(0,0,1),ZF-ZB+2*OV,(q*1,-S1,0),d,(q*S1,1,0));s.slope((q*(XK-.02),YK+.03,ZB-OV),(0,0,1),ZF-ZB+2*OV,(q*(XE-XK),YE-YK,0),np.hypot(XE-XK,YK-YE),(q*(YK-YE),XE-XK,0))
    for q,xo,z0,z1,w in((-1,9.14,-3.34,1.74,1),(1,8.14,-4.54,1.54,3)):   # the two low wings
        yo=WT-(xo-XA)*WL;W(w,3,z0,z1,GY,-.06,q*xo);W(w,0,z0,z1,-.06,yo,q*xo);a,b=sorted((q*XA,q*xo));L=b-a;h=WT-yo
        for w2,at in((0,z0),(2,z1)):W(w2,3,a,b,GY,-.06,at);W(w2,0,a,b,-.06,yo,at);W(w2,0,a,b,yo,WT,at,[(0,h),(L,h),(0 if q>0 else L,0)])
        s.slope((q*XA,WT+.03,z0-.28),(0,0,1),z1-z0+.56,(q,-WL,0),(xo-XA+.30)*np.hypot(1,WL),(q*WL,1,0))
    s.gable_z(-1.6,1.6,ZF+.19,6.3,2.76,.62,.22,.24,walls=(2,),mat=1)
    for w,a,b,at in((2,-1.6,1.6,6.3),(1,ZF,6.3,-1.6),(3,ZF,6.3,1.6),(0,-XA,XA,-7.2),(1,-7.2,ZB,-XA),(3,-7.2,ZB,XA),(2,5.86,8.0,2.7),(3,1.54,2.7,8.0)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,m,at,-.066,W,.045,.05);[bar(w,c+W*q,lo+H*.75,at,-.070,.020,H*.48,.03) for q in(-.25,0,.25)];bar(w,c,lo+H*.75,at,-.070,W,.020,.03)
        for q in(a-.055,b+.055):bar(w,q,m,at,.016,.11,H+.02,.045)
        bar(w,c,hi+.075,at,.020,W+.24,.15,.05);bar(w,c,hi+.165,at,.045,W+.32,.03,.11);bar(w,c,lo-.04,at,.045,W+.28,.06,.13)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.018,.12,hi-lo,.045)
        bar(w,c,hi+.09,at,.022,b-a+.28,.18,.05);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
    for q in(-1,1):   # corner boards
        for z in(ZB,ZF):sz=np.sign(z);B(.14,YS+.02,.03,(q*(XA-.06),YS/2-.04,z+sz*.013));B(.03,YS+.02,.14,(q*(XA+.013),YS/2-.04,z-sz*.06))
    def edge(p,q,z,w=.20,h=.045):p,q=np.array(p),np.array(q);l=np.hypot(*(q-p));a=np.arctan2(q[1]-p[1],q[0]-p[0]);n=np.array([-np.sin(a),np.cos(a)]);n=n if n[1]>0 else -n;c=(p+q)/2-n*w/2;B(l+.03,w,h,(c[0],c[1],z),rz=a)
    for z in(ZB-OV,ZF+OV):   # boards along the edges of the roof
        for q in(-1,1):edge((0,RY+.02),(q*(XK+.10),YK-.03),z);edge((q*XK,YK+.02),(q*XE,YE),z)
    for z,sz in((ZB,-1),(ZF,1)):
        bar(2 if sz>0 else 0,0,3.12,z,.022,2*XA+.06,.20,.05);bar(2 if sz>0 else 0,0,3.235,z,.05,2*XA+.12,.035,.12)   # a band between the floors
        bar(2 if sz>0 else 0,0,YK-.02,z,.020,2*XK-.1,.14,.045)
        K_=16;p=[(np.cos(i*pi/K_),np.sin(i*pi/K_)) for i in range(K_+1)]   # a half-round window in the peak
        for (a,b),(c,d) in zip(p,p[1:]):B(np.hypot(c-a,d-b)*.62+.02,.09,.06,((a+c)*.31,6.92+(b+d)*.31,z+sz*.03),rz=np.arctan2(d-b,c-a))
        for i in range(8):v=.58*(i+.5)/8;B(2*np.sqrt(.60**2-v*v),.58/8+.004,.02,(0,6.92+v,z+sz*.012),'trenc')
        B(1.44,.08,.09,(0,6.88,z+sz*.04));[B(.58,.022,.03,(.29*np.cos(a),6.92+.29*np.sin(a),z+sz*.03),rz=a) for a in(pi/4,pi/2,3*pi/4)]
    for q,xo,z0,z1 in((-1,9.14,-3.34,1.74),(1,8.14,-4.54,1.54)):   # trim of the low wings
        yo=WT-(xo-XA)*WL
        for z in(z0,z1):sz=1 if z==z1 else -1;B(.12,yo,.03,(q*(xo-.05),yo/2-.04,z+sz*.013));B(.03,yo,.12,(q*(xo+.013),yo/2-.04,z-sz*.05));edge((q*XA,WT+.02),(q*(xo+.30),WT-(xo+.3-XA)*WL+.02),z+sz*.28,.15)
        B(.04,.15,z1-z0+.56,(q*(xo+.30),yo-.30*WL-.05,(z0+z1)/2));B(.05,.18,z1-z0,(q*(xo+.02),yo-.10,(z0+z1)/2))
    # the front porch: two pairs of square posts, a fan in the little gable, side rails, steps
    for q in(-1,1):
        for x in(1.48,1.18):B(.13,2.5,.13,(q*x,1.25,6.18));B(.19,.10,.19,(q*x,.05,6.18));B(.19,.07,.19,(q*x,2.46,6.18))
        B(.13,2.5,.07,(q*1.48,1.25,ZF+.04));B(.14,.26,1.56,(q*1.52,2.63,5.52))
    B(3.18,.26,.14,(0,2.63,6.23));t.rake(0,1.82,2.76+1.6*.62,.62,6.54,.15,.04);B(3.2,.05,.12,(0,2.79,6.32))
    for i in range(1,8):a=pi*i/8;B(.50,.028,.03,(.25*np.cos(a),2.86+.25*np.sin(a)*.98,6.335),rz=a)
    B(3.1,.03,1.5,(0,2.52,5.52))
    def rail(p,q,y=0.):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);al=abs(q[1]-p[1])<.01;c=(p+q)/2;S=lambda h,d,v:B(L if al else d,h,d if al else L,(c[0],y+v,c[1]));S(.05,.09,.98);S(.045,.05,.86);S(.05,.06,.12);n=max(2,round(L/.115))
        for i in range(1,n):u=p+(q-p)*i/n;B(.028,.72,.028,(u[0],y+.49,u[1]))
    for q in(-1,1):rail((q*1.48,ZF+.06),(q*1.48,6.10))
    def hand(x,z,s):B(.055,.055,1.16,(x,.62,z+s*.50),rx=s*.50);B(.09,1.0,.09,(x,-.12,z+s*1.02));[B(.026,.70,.026,(x,.28-.155*i,z+s*(.10+.28*i))) for i in range(4)]
    t.steps(-1.05,1.05,6.3,1,3);[hand(q*1.14,6.3,1) for q in(-1,1)]
    # the back porch and the balcony on top of it
    PX=[-5.45,-3.3,-1.25,1.25,3.3,5.45];ZP=-7.06
    for x in PX:B(.15,2.86,.15,(x,1.43,ZP));B(.21,.12,.21,(x,.06,ZP));B(.21,.08,.21,(x,2.80,ZP))
    for a,b in zip(PX,PX[1:]):
        if a!=-1.25:rail((a+.075,ZP),(b-.075,ZP))
    for q in(-1,1):rail((q*5.45,ZB-.05),(q*5.45,ZP+.075));B(.15,.24,2.3,(q*5.45,2.98,-5.88))
    B(2*XA-.4,.24,.15,(0,2.98,ZP));B(2*XA+.10,.10,2.56,(0,3.15,-5.99));B(2*XA+.26,.12,.05,(0,3.17,-7.29));[B(.05,.12,2.56,(q*(XA+.07),3.17,-5.99)) for q in(-1,1)]
    B(7.0,.14,2.46,(0,3.265,-5.97));QX=[-3.4,-1.7,0,1.7,3.4]
    for x in QX:B(.13,1.10,.13,(x,U+.55,-7.13));B(.19,.05,.19,(x,U+1.12,-7.13));t.lathe([(0,0),(.05,0),(.075,.07),(.05,.14),(0,.16)],(x,U+1.14,-7.13),10)
    for a,b in zip(QX,QX[1:]):rail((a+.07,-7.13),(b-.07,-7.13),U)
    for q in(-1,1):rail((q*3.4,ZB-.04),(q*3.4,-7.06),U)
    t.steps(-1.1,1.1,-7.2,-1,3);[hand(q*1.19,-7.2,-1) for q in(-1,1)]
    # the side stoop
    t.steps(6.2,7.5,2.7,1,3);hand(6.10,2.7,1);hand(7.60,2.7,1);rail((7.92,1.62),(7.92,2.62));rail((7.62,2.62),(7.92,2.62));B(1.5,.06,.95,(6.80,2.46,1.98),rx=.18);[B(.06,.06,.80,(x,2.18,1.88),rx=-.75) for x in(6.15,7.45)]
    # stone chimney on the side wall, a second one of brick, and a cupola with a copper cap
    B(1.30,2.5,.78,(0,0,0)) if 0 else None
    for y0,y1,w,dp in((GY,2.9,1.35,.62),(2.9,3.5,1.10,.62),(3.5,8.9,.80,.62)):B(dp,y1-y0,w,(-XA-dp/2+.02,(y0+y1)/2,3.28),'brickt')
    B(.76,.12,.94,(-XA-.29,8.92,3.28),'brickt');t.lathe([(0,0),(.13,0),(.11,.32),(0,.32)],(-XA-.29,8.98,3.28),12,'brickt')
    B(.60,2.6,.60,(2.6,7.9,-2.3),'brickt');B(.72,.10,.72,(2.6,9.12,-2.3),'brickt');t.lathe([(0,0),(.12,0),(.10,.30),(0,.30)],(2.6,9.17,-2.3),12,'brickt')
    y0=RY-.30;B(1.36,.42,1.36,(0,y0+.10,0));B(1.50,.06,1.50,(0,y0+.33,0))
    for a in(-1,1):
        for b in(-1,1):B(.12,.86,.12,(a*.54,y0+.78,b*.54))
    for w in range(4):
        for i in range(8):q=.54*(1 if w>1 else -1);B(*((.98,.05,.03) if w%2==0 else (.03,.05,.98)),(0 if w%2==0 else q,y0+.42+.10*i,q if w%2==0 else 0),rx=.5*np.sign(q) if w%2==0 else 0,rz=-.5*np.sign(q) if w%2 else 0)
    B(.90,.80,.90,(0,y0+.78,0),'trenc');B(1.44,.10,1.44,(0,y0+1.24,0));t.lathe([(.86,0),(.62,.10),(.40,.30),(.18,.58),(.05,.80),(0,.84)],(0,y0+1.29,0),24,'copper');B(.02,.66,.02,(0,y0+2.40,0),'black');t.lathe([(0,0),(.06,.05),(0,.12)],(0,y0+2.30,0),10,'brass')
    B(.72,.025,.025,(0,y0+2.62,0),'black');B(.16,.13,.02,(.32,y0+2.62,0),'black',rz=pi/4);B(.18,.16,.02,(-.36,y0+2.62,0),'black')
COVE=[(0,-.10),(.016,-.10),(.030,-.060),(.060,-.025),(.072,-.015),(.072,0)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];clo=q[0].startswith('closet');bd=q[0] in('kitchen','mud','wash','bathu','sun','hall','dining')
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            if not clo and r!=5:b=(z0,x0,z1,x1)[w];sg=1 if w<2 else -1;vic.mold(g((r,w),'white'),'white',COVE,x,hi,(lambda y_,b,sg,al:(lambda c,v,o:(c,y_+v,b+sg*o) if al else (b+sg*o,y_+v,c)))(y+h,b,sg,al))
            hs=sorted((a-.12,b_+.12) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<1.12)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    put(r,w,p-x,.16,.020,(x+p)/2,.08,.010);put(r,w,p-x,.03,.028,(x+p)/2,.175,.014)
                    if bd:
                        u=x
                        for a,c in [v for v in hs if v[1]>x and v[0]<p]+[(p,p)]:
                            if a-u>.05:put(r,w,a-u,.05,.040,(u+a)/2,1.10,.020);put(r,w,a-u,.05,.022,(u+a)/2,1.05,.011);n=max(1,round((a-u)/.11));[put(r,w,.010,.86,.008,u+(a-u)*i/n,.61,.004) for i in range(1,n)]
                            u=max(u,c)
                x=k
REG=dict(n='New England coastal house',model='New England coastal house',style='New England coast',look=5,after='greek',heat='rad()',tp="[('bt_wood','#c9b08c')]",ent=['porch',0,5.5,0],
 note='Cedar shingles turn silver gray by themselves in salt air, so houses by the sea often go without paint except on the trim. The roof with two slopes on each side is called a gambrel; it leaves room for nearly a whole floor of bedrooms.',
 hs=dict(sky='sky2',yr=1890,sz='Large',d='Silver gray shingles, white trim and a great double-sloped roof with a cupola. A library, a sunroom full of windows, a kitchen with white boards, a bunk room for cousins, and a balcony that looks out to sea.'),
 lot="""n='New England coastal house',D=18.8,gy=.60,dx=10.6,px=0,front=(0,7.6),drive=(-1.5,1.4),ground='lawn',yard='neco',lab=12.2,letter='mblack',
  body=[(-5.74,5.74,-4.74,4.74),(-9.14,-5.74,-3.34,1.74),(5.74,8.14,-4.54,1.54),(-6.4,-5.7,2.6,3.96)],flat=[(-1.6,1.6,4.7,6.3),(-5.74,5.74,-7.2,-4.7),(5.86,8.0,1.5,2.7)],step=[(-1.05,1.05,6.27,7.2,-.02,-.60),(-1.1,1.1,-8.12,-7.17,-.60,-.02),(6.2,7.5,2.67,3.6,-.02,-.60)],
  low=[(-1.6,-1.36,4.7,6.3,0,1.),(1.36,1.6,4.7,6.3,0,1.),(-1.24,-1.08,6.3,7.4,-.60,.6),(1.08,1.24,6.3,7.4,-.60,.6),(-5.6,-1.12,-7.2,-6.92,0,1.),(1.12,5.6,-7.2,-6.92,0,1.),(-5.6,-5.34,-7.2,-4.7,0,1.),(5.34,5.6,-7.2,-4.7,0,1.),(-1.28,-1.12,-8.3,-7.2,-.60,.6),(1.12,1.28,-8.3,-7.2,-.60,.6),(7.84,8.0,1.5,2.7,0,1.),(7.55,8.0,2.54,2.7,0,1.),(6.02,6.16,2.7,3.8,-.60,.6),(7.54,7.68,2.7,3.8,-.60,.6),(5.86,6.02,2.5,2.7,0,1.)],
  path=[(0,7.1),(0,5.0)],back=[(0,-8.9),(0,-7.6),(0,-5.8)],wstep=[(-1.15,1.15,6.2,7.35),(-1.2,1.2,-8.3,-7.1),(6.1,7.6,2.6,3.75)],edge=[(-5.76,5.76,-4.76,4.76),(-9.16,-5.7,-3.36,1.76),(5.7,8.16,-4.56,1.56),(-1.64,1.64,4.7,6.34),(-5.76,5.76,-7.24,-4.7),(5.84,8.04,1.5,2.74),(-6.42,-5.7,2.58,3.98)],
  lamps=[(0,5.5,2.4,.8),(0,-5.8,2.6,.6),(6.8,1.9,2.3,.4)],park=[('car_suv',10.6,.6,'#33566b',pi*0,.0)]""",
 yard="('lh_hyd',-2.2,7.1,0),('lh_hyd',2.2,7.1,1.2),('lh_ych',-4.2,-10.6,-2.7),('lh_ych',-2.6,-10.8,2.8),('lh_buo',0,0,0) if 0 else ('lh_crt',7.4,-6.2,.5),('lh_ych',3.0,-10.8,-2.9),('lh_sid',-3.4,-10.9,0),('firwd',-7.2,-4.2,P/2),('lh_buy',-9.4,6.6,0)")
