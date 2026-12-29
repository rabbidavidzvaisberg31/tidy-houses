"""An American farmhouse of about 1905: two stories of white boards under a tin roof, a porch across the whole front, a gable in the middle, and a kitchen wing behind with a mudroom. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.55,.40,.24);TIL=(.62,.62,.60);GRY=(.55,.58,.58);G=0;EXT=17;WOOD='white';U=3.35;H1,H2,HK=3.0,2.6,2.6;GY=-.60
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-5.6,5.6,-3.8,3.8;L_,R_=-1.62,1.62;KA,KB,KZ0,KZ1=-3.4,3.9,-8.6,-3.92
FL=[(-4.75,-3.85),(-3.35,-2.45)];FR=[(2.45,3.35),(3.85,4.75)]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='farmh',rail='oak',ground=1,gy=GY,lot=[0,-1.2,8.4,10.4],path=[0,0,8.6],foot=[0,-1,6.4,7.8],rooms=[
 R('hall','Front hall',-1.5,1.5,C,D,PIN,0),R('parlor','Parlor',A,L_,.5,D,PIN,.6),R('sew','Sewing and quilting room',A,L_,C,.38,PIN,.6),R('dining','Dining room',R_,B_,-.2,D,PIN,-.6),R('office','Farm office',R_,B_,C,-.32,PIN,-.6),
 R('kitchen','Farm kitchen',KA,.9,KZ0,KZ1,PIN,.5,G,HK),R('mud','Mudroom and laundry',1.02,KB,-5.9,KZ1,TIL,-.3,G,HK),R('pantry','Pantry',1.02,2.4,KZ0,-6.02,PIN,-.3,G,HK),R('wash','Guest bathroom',2.52,KB,KZ0,-6.02,TIL,-.3,G,HK),
 R('landing','Upstairs hall',-1.5,1.5,C,D,PIN,pi,U,H2),R('main','Main bedroom',A,L_,.1,D,PIN,.6,U,H2),R('closet1','Main bedroom closet',A,L_,-1.58,-.02,PIN,.5,U,H2),R('bathu','Bathroom',A,L_,C,-1.7,TIL,.5,U,H2),
 R('two','Second bedroom',R_,B_,.3,D,PIN,-.6,U,H2),R('closet2','Second bedroom closet',R_,3.3,-.9,.18,PIN,-.3,U,H2),R('closet3','Third bedroom closet',3.42,B_,-.9,.18,PIN,-.3,U,H2),R('three','Third bedroom',R_,B_,C,-1.02,PIN,-.6,U,H2),
 R('porch','Front porch',A,B_,3.94,6.3,GRY,.1,G,2.6),R('stoop','Side stoop',4.04,5.4,-5.4,-3.94,GRY,-pi/2,G,2.5)],
 win=[(1,2,a,b,.6,2.45,1) for a,b in FL]+[(3,2,a,b,.6,2.45,1) for a,b in FR]+[(1,1,1.7,2.6,.6,2.45,1),(2,1,-1.3,-.4,.6,2.45,1),(2,1,-3.1,-2.2,.6,2.45,1),(2,0,-4.9,-4.0,.75,2.45,1),(3,3,1.35,2.25,.6,2.45,1),(4,3,-2.5,-1.6,.6,2.45,1),(4,0,4.4,5.25,.75,2.45,1)]
  +[(5,1,-8.0,-7.1,1.05,2.2,1),(5,1,-5.7,-4.8,1.05,2.2,1),(5,0,-2.75,-1.95,1.05,2.2,1),(5,0,-.85,-.05,1.05,2.2,1),(7,0,1.4,2.0,1.25,2.15,1),(8,3,-7.7,-7.0,1.2,2.15,1)]
  +[(10,2,a,b,.6,2.2,1) for a,b in FL]+[(13,2,a,b,.6,2.2,1) for a,b in FR]+[(9,2,-.5,.5,.6,2.2,1),(10,1,1.5,2.4,.6,2.2,1),(13,3,1.5,2.4,.6,2.2,1),(12,1,-3.1,-2.3,.95,2.2,1),(12,0,-4.75,-3.95,.95,2.2,1),(16,3,-2.8,-1.9,.6,2.2,1),(16,0,4.35,5.2,.75,2.2,1),(9,0,-.4,.4,1.25,2.2,1)],
 doors=[(0,1,2.3,3.2,2.12),(0,2,-3.5,-2.6,2.12),(1,2,-4.4,-2.9,2.2),(0,3,2.3,3.2,2.12),(0,4,-3.6,-2.75,2.12),(3,4,3.6,4.5,2.12),(0,5,-1.2,-.3,2.1),(5,6,-5.3,-4.4,2.1),(5,7,-7.75,-6.95,2.1),(6,8,2.75,3.55,2.05),
  (9,10,2.5,3.35,2.05),(9,12,-3.45,-2.6,2.05),(10,11,-4.4,-3.55,2.05),(9,13,2.5,3.35,2.05),(13,14,2.1,2.9,2.05),(15,16,4.1,4.9,2.05),(9,16,-3.6,-2.75,2.05),(0,17,-.48,.48,2.15),(6,18,-5.1,-4.2,2.1)],
 out={17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=9,x0=.42,x1=1.5,z0=-2.6,z1=1.8,ax=1,s=-1,n=18,well=[.42,1.5,-2.6,1.4],flip=1,cap=2.96)])
import base as Bs
Bs.cellar(PLAN,[('base','Root cellar',-1.5,5.6,-3.6,2.6,Bs.ST,-.5,'raw'),('mech','Furnace room',-5.6,-1.62,-3.6,.6,Bs.CO,.6,'raw')],[(0,1,-1.0,-.1,2.05)],Bs.below(0,.42,1.5,-2.6))
XA=5.74;ZB,ZF=-3.94,3.94;EV=6.12;SL=.72;ZP=6.3;ZK=-8.74;KL,KR=-3.54,4.04;KE=2.74;KS=.46;XP=[-5.45,-3.3,-1.15,1.15,3.3,5.45];ZC=6.16;PR,PE=3.50,2.86
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-XA,XA,ZB),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(2,-XA,XA,ZF)):
        W(w,3,a,b,GY,-.06,at)
        if w:W(w,0,a,b,-.06,EV,at)
    W(0,0,-XA,KL,-.06,EV,ZB);W(0,0,KR,XA,-.06,EV,ZB);W(0,0,KL,KR,2.68,EV,ZB)   # not behind the kitchen wing
    s.gable_x(-XA,XA,ZB,ZF,EV+.045,SL,.40,.36,mat=0);s.gable_z(-1.95,1.95,.6,ZF,EV,1.02,.34,.36,walls=(2,),mat=1)
    for w,at in((1,KL),(3,KR)):W(w,3,ZK,ZB,GY,-.06,at);W(w,0,ZK,ZB,-.06,KE,at)
    W(0,3,KL,KR,GY,-.06,ZK);W(0,0,KL,KR,-.06,KE,ZK);s.gable_z(KL,KR,ZK,ZB-.34,KE+.03,KS,.34,.30,walls=(0,),mat=0)
    k=(PR-PE)/(ZP+.30-ZF);s.slope((-XA-.22,PR,ZF),(1,0,0),2*XA+.44,(0,-(PR-PE),ZP+.30-ZF),np.hypot(ZP+.30-ZF,PR-PE),(0,1,k))
    for w,at in((1,-XA+.10),(3,XA-.10)):h=k*(ZP-ZF);W(w,0,ZF,ZP,PR-.06-h,PR-.06,at,[(0,0),(0,h),(ZP-ZF,h)])
    for w,a,b,at in((2,-XA,XA,ZP),(1,ZF,ZP,-XA),(3,ZF,ZP,XA),(0,KR,5.4,-5.4),(3,-5.4,ZB,5.4)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,m,at,-.066,W,.045,.05);bar(w,c,m,at,-.070,.022,H,.03)
        for q in(a-.055,b+.055):bar(w,q,m,at,.016,.11,H+.02,.045)
        bar(w,c,hi+.075,at,.020,W+.24,.15,.05);bar(w,c,hi+.165,at,.045,W+.32,.03,.11);bar(w,c,lo-.04,at,.045,W+.28,.06,.13)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.018,.12,hi-lo,.045)
        bar(w,c,hi+.09,at,.022,b-a+.28,.18,.05);bar(w,c,hi+.195,at,.045,b-a+.36,.03,.11);bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
    for x in(-XA,XA):   # corner boards, the frieze under the eaves
        for z in(ZB,ZF):sx,sz=np.sign(x),np.sign(z);B(.14,EV+.04,.03,(x-sx*.06,EV/2-.04,z+sz*.013));B(.03,EV+.04,.14,(x+sx*.013,EV/2-.04,z-sz*.06))
    for w,at in((0,ZB),(2,ZF)):bar(w,0,EV-.16,at,.016,2*XA+.04,.26,.035)
    for x in(KL,KR):sx=np.sign(x);B(.12,KE,.03,(x-sx*.05,KE/2-.04,ZK-.013));B(.03,KE,.12,(x+sx*.013,KE/2-.04,ZK+.05));B(.03,.18,ZB-ZK,(x+sx*.014,KE-.10,(ZK+ZB)/2))
    ry=EV+.045+3.94*SL;[t.rakex(0,4.34,ry,SL,x,.18,.04) for x in(-XA-.35,XA+.35)];t.rake(0,2.29,EV+1.95*1.02,1.02,ZF+.35,.18,.04);t.rake((KL+KR)/2,(KR-KL)/2+.34,KE+(KR-KL)/2*KS,KS,ZK-.29,.16,.04)
    y0=EV+.55   # a round-topped louvre in the middle gable, one in each end
    for q in(-1,1):B(.05,.86,.05,(q*.30,y0+.38,ZF+.03))
    B(.70,.06,.10,(0,y0-.06,ZF+.05));B(.60,.86,.02,(0,y0+.38,ZF+.012),'trenc');[B(.54,.05,.03,(0,y0+.04+.09*i,ZF+.030)) for i in range(9)];B(.72,.08,.07,(0,y0+.85,ZF+.04))
    for x in(-XA,XA):
        sx=np.sign(x);B(.02,.80,.66,(x+sx*.012,7.35,0),'trenc');[B(.05,.90,.07,(x+sx*.025,7.35,q*.36)) for q in(-1,1)];[B(.06,.08,.84,(x+sx*.03,v,0)) for v in(6.93,7.79)];[B(.03,.05,.64,(x+sx*.028,7.02+.09*i,0)) for i in range(8)]
    # the cut-out work under the peak of the middle gable
    for q in(-1,1):B(1.05,.07,.04,(q*.46,EV+1.95*1.02-.62,ZF+.33),rz=-q*.78)
    B(1.30,.07,.045,(0,EV+1.30,ZF+.33));B(.07,.95,.045,(0,EV+1.62,ZF+.33))
    # the porch: turned posts with curved brackets, a rail with thin balusters, steps
    TP=[(0,0),(.075,0),(.075,.52),(.050,.56),(.062,.62),(.042,.70),(.058,1.25),(.044,1.86),(.062,1.92),(.050,1.98),(.075,2.02),(.075,2.58),(0,2.58)]
    B(2*XA-.10,.24,.16,(0,2.69,ZC));[B(.16,.24,ZC-ZF,(q*(XA-.13),2.69,(ZC+ZF)/2)) for q in(-1,1)];B(2*XA-.3,.04,ZP-ZF-.02,(0,2.80,(ZP+ZF)/2));B(2*XA+.40,.14,.03,(0,PE-.06,ZP+.29))
    for x in XP:
        t.lathe(TP,(x,0,ZC),12)
        for q in(-1,1):
            if abs(x+q*.3)<5.5:
                for i in range(5):a0=pi/2*i/5;a1=pi/2*(i+1)/5;p=[(x+q*(.07+.34*(1-np.cos(v))),2.20+.36*np.sin(v)) for v in(a0,a1)];B(np.hypot(p[1][0]-p[0][0],p[1][1]-p[0][1])+.02,.045,.035,((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2,ZC),rz=np.arctan2(p[1][1]-p[0][1],p[1][0]-p[0][0]))
    def rail(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);al=abs(q[1]-p[1])<.01;c=(p+q)/2;S=lambda h,d,y:B(L if al else d,h,d if al else L,(c[0],y,c[1]));S(.05,.08,.92);S(.045,.05,.80);S(.05,.06,.14);n=max(2,round(L/.12))
        for i in range(1,n):u=p+(q-p)*i/n;B(.026,.62,.026,(u[0],.47,u[1]))
    for a,b in((0,1),(1,2),(3,4),(4,5)):rail((XP[a]+.07,ZC),(XP[b]-.07,ZC))
    for q in(-1,1):
        rail((q*5.45,ZF+.05),(q*5.45,ZC-.07));t.steps(-1.05,1.05,ZP,1,3) if q>0 else None
        B(.055,.055,1.16,(q*1.15,.62,ZP+.50),rx=.50);B(.09,1.0,.09,(q*1.15,-.12,ZP+1.02));[B(.026,.70,.026,(q*1.15,.28-.155*i,ZP+.10+.28*i)) for i in range(4)]
    # the side stoop: a little roof on brackets, a rail, steps down toward the back
    B(1.20,.06,1.30,(4.62,2.52,-4.65),rz=-.16);[B(.06,.06,.95,(0,0,0)) for _ in()]
    for z in(-5.2,-4.1):B(.07,.60,.07,(4.09,2.10,z));B(.95,.06,.06,(4.46,2.20,z),rz=.62)
    rail((5.33,-5.33),(5.33,-3.96)) ;t.steps(4.10,5.25,-5.4,-1,3);B(.09,1.05,.09,(5.33,.50,-5.36))
    for x in(4.08,5.33):B(.055,.055,1.16,(x,.62,-5.90),rx=-.50);B(.09,1.0,.09,(x,-.12,-6.42));[B(.026,.70,.026,(x,.28-.155*i,-5.50-.28*i)) for i in range(4)]
    # seams of the tin roof
    a=np.arctan(SL);l=4.34*np.hypot(1,SL)
    for x in np.arange(-6.0,6.01,.50):
        for q in(-1,1):B(.022,.030,l,(x,ry-2.17*SL+.012,q*2.17),'steel',rx=q*a)
    B(2*XA+.74,.05,.16,(0,ry+.012,0),'steel')
    k=(PR-PE)/(ZP+.30-ZF);l=np.hypot(ZP+.30-ZF,PR-PE)
    for x in np.arange(-5.75,5.76,.50):B(.022,.030,l,(x,(PR+PE)/2+.012,(ZF+ZP+.30)/2),'steel',rx=np.arctan(k))
    cx=(KL+KR)/2;g_=(KR-KL)/2+.34;rk=KE+.03+(KR-KL)/2*KS;l=g_*np.hypot(1,KS)
    for z in np.arange(ZK-.2,ZB-.05,.50):
        for q in(-1,1):B(l,.030,.022,(cx+q*g_/2,rk-g_*KS/2+.012,z),'steel',rz=-q*np.arctan(KS))
    # two brick chimneys
    for x,z,y0,h in((-4.4,-.9,EV+2.2,1.9),(.45,-7.0,3.7,1.9)):
        B(.55,h,.55,(x,y0+h/2,z),'brickt');B(.66,.10,.66,(x,y0+h-.12,z),'brickt');B(.62,.08,.62,(x,y0+h,z),'brickt');t.lathe([(0,0),(.12,0),(.10,.30),(0,.30)],(x,y0+h+.03,z),12,'brickt')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];wet=q[0] in('kitchen','mud','pantry','wash','bathu')
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1);hs=sorted((a-.12,b_+.12,lo_) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<1.)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    put(r,w,p-x,.16,.020,(x+p)/2,.08,.010)
                    if wet:   # boards halfway up, with a ledge on top
                        u=x
                        for a,c,l_ in [v for v in hs if v[1]>x and v[0]<p]+[(p,p,0)]:
                            if a-u>.05:put(r,w,a-u,.05,.034,(u+a)/2,1.02,.017);put(r,w,a-u,.03,.020,(u+a)/2,.985,.010);n=max(1,round((a-u)/.14));[put(r,w,.012,.81,.008,u+(a-u)*i/n,.565,.004) for i in range(1,n)]
                            u=max(u,c)
                x=k
REG=dict(n='Farmhouse',model='Farmhouse',style='Farmhouse',look=5,after='greek',heat='rad()',tp="[('bt_wood','#c9b08c')]",ent=['porch',0,5.5,0],
 note='A farmhouse was planned around work. The kitchen was the biggest and warmest room, the back door saw far more boots than the front door, and the porch was the place to shell peas, mend tools and watch the weather come in.',
 hs=dict(sky='sky2',yr=1905,sz='Large',d='White boards, a tin roof and a porch across the whole front. A big kitchen with a wood range, a pantry, a mudroom for boots, a quilting room and a farm office. Outside: a barn, chickens, a vegetable garden and an apple tree.'),
 lot="""n='Farmhouse',D=18.6,gy=.60,dx=8.7,px=0,front=(0,7.5),drive=(-1.5,1.4),ground='lawn',yard='farmh',lab=11.2,letter='mblack',
  body=[(-5.74,5.74,-3.94,3.94),(-3.54,4.04,-8.74,-3.94)],flat=[(-5.74,5.74,3.9,6.3),(4.0,5.4,-5.4,-3.9)],step=[(-1.05,1.05,6.27,7.2,-.02,-.60),(4.10,5.25,-6.32,-5.37,-.60,-.02)],
  low=[(-5.6,-1.10,6.05,6.27,0,1.),(1.10,5.6,6.05,6.27,0,1.),(-5.6,-5.34,3.9,6.27,0,1.),(5.34,5.6,3.9,6.27,0,1.),(5.24,5.42,-5.4,-3.9,0,1.),(-1.24,-1.08,6.3,7.4,-.60,.6),(1.08,1.24,6.3,7.4,-.60,.6),(5.25,5.42,-6.5,-5.4,-.60,.6),(3.99,4.12,-6.5,-5.4,-.60,.6)],
  path=[(0,7.1),(0,5.0)],back=[(4.67,-7.0),(4.67,-5.0),(4.4,-4.65)],wstep=[(-1.15,1.15,6.2,7.35),(4.0,5.3,-6.5,-5.3)],edge=[(-5.76,5.76,-3.96,3.96),(-3.56,4.06,-8.76,-3.9),(-5.76,5.76,3.9,6.34),(4.0,5.44,-5.44,-3.9)],
  lamps=[(0,5.2,2.6,.8),(4.6,-4.6,2.4,.5)],park=[('car_pickup',8.7,.6,'#7d3a30',pi*0,.0)]""",
 yard="('coop',-8.4,-8.6,P/2),('shedb',8.8,-11.4,0),('trk_tractor',5.0,-12.6,-.5),('tappl',-8.4,2.6,0),('barro',-5.0,-9.6,.8),('cg_mug',0,0,0) if 0 else ('beehv',-10.2,-13.2,.4),('sunfr',-7.0,-14.6,0),('wcan',-4.4,-7.4,0),('potcl',-1.9,5.7,0),('gr_wel',1.2,-12.2,0)")
