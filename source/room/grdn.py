"""A community garden: a white greenhouse beside a brick garden house with a kitchen, a bathroom, a seed and tool room and a terrace in front. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
BRK=(.52,.30,.21);TIL=(.60,.61,.58);GRV=(.55,.53,.48);G=0;GY=-.15;EXT=5;WOOD='white'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.5:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,M0,M1,B_,ZB_,ZM,ZF_=-6.4,-.90,-.78,5.4,-3.2,-.96,3.2
PLAN=dict(H=2.5,tx=.07,u0=.73,hdri='je_gray_park',style='grdn',rail='white',ground=1,gy=GY,lot=[-.5,0,9.0,8.4],path=[2.1,0,7.0],foot=[-.5,.9,6.4,5.6],rooms=[
 R('green','Greenhouse',A,M0,ZB_,ZF_,GRV,.4),R('kitchen','Garden kitchen',M1,B_,ZM+.06,ZF_,BRK,-.4),R('bath','Bathroom',M1,1.20,ZB_,ZM-.06,TIL,.3),R('store','Seed and tool room',1.32,3.40,ZB_,ZM-.06,BRK,0),R('mech','Water and heater room',3.52,B_,ZB_,ZM-.06,GRV,-.3),
 R('porch','Terrace',-6.54,5.54,ZF_+.14,6.2,BRK,0,2.6)],
 win=[(0,2,-6.15,-3.35,.50,2.38,4),(0,1,-3.0,-1.1,.50,2.38,3),(0,1,-.95,.95,.50,2.38,3),(0,1,1.1,3.0,.50,2.38,3),(0,0,-6.15,-3.75,.50,2.38,4),(0,0,-3.55,-1.15,.50,2.38,4),
  (1,2,-.45,.95,.95,2.15,2),(1,2,3.25,4.9,.95,2.15,2),(1,3,.1,2.4,.95,2.15,3),(2,0,-.25,.65,1.55,2.15,1),(3,0,1.85,2.85,1.35,2.15,2),(4,3,-2.7,-1.6,1.40,2.15,1)],
 doors=[(0,5,-2.95,-1.55,2.2),(0,1,.5,1.7,2.15),(1,5,1.35,2.85,2.2),(1,2,-.35,.50,2.1),(1,3,1.9,2.8,2.1),(1,4,4.0,4.85,2.1)],
 out={5:(5,)},bare=[],sky=[(0,a,b,c,d) for a,b in((-6.2,-3.76),(-3.54,-1.1)) for c,d in((-3.0,-1.64),(-1.46,-.09),(.09,1.46),(1.64,3.0))],stairs=[])
X0,XM,X1,ZB,ZF,ZP=-6.54,-.84,5.54,-3.34,3.34,6.2;EV=2.80;SB=.62;SG=.72;CX=(X0+XM)/2;HG=(XM-X0)/2;RG=EV+HG*SG;HB=(ZF-ZB)/2;RB=EV+HB*SB
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,X0,XM,ZB),(2,X0,XM,ZF),(1,ZB,ZF,X0)):W(w,3,a,b,GY,-.03,at);W(w,1,a,b,-.03,.44,at);W(w,0,a,b,.44,EV,at)
    for w,a,b,at in((0,XM,X1,ZB),(2,XM,X1,ZF),(3,ZB,ZF,X1)):W(w,3,a,b,GY,-.03,at);W(w,1,a,b,-.03,EV,at)
    for w,at in((0,ZB),(2,ZF)):W(w,0,X0,XM,EV,RG,at,[(0,RG-EV),(2*HG,RG-EV),(HG,0)])
    for w,at in((1,XM),(3,X1)):W(w,1,ZB,ZF,EV,RB,at,[(0,RB-EV),(2*HB,RB-EV),(HB,0)])
    g=HB+.40
    for q in(1,-1):s.slope((XM-.12,RB,0),(1,0,0),X1-XM+.52,(0,-g*SB,q*g),np.hypot(g,g*SB),(0,1,q*SB))
    for w,a,b,at in((2,X0,X1,ZP),(1,ZF,ZP,X0),(3,ZF,ZP,X1)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ag=np.arctan(SG);hg=np.hypot(1,SG)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;L=b-a;t.sash(glass,w,a,b,lo,hi,at);gh=lo<.6;n=max(1,round(L/(.62 if gh else .55)))
        for i in range(1,n):bar(w,a+L*i/n,(lo+hi)/2,at,-.04 if gh else -.06,.035,hi-lo,.05,'white')
        for v in((.74,) if gh else (.5,)):bar(w,c,lo+(hi-lo)*v,at,-.04 if gh else -.06,L,.035,.045,'white')
        if gh:
            for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.02,.11,hi-lo+.02,.05,'white')
            bar(w,c,lo-.03,at,.03,L+.24,.07,.12,'stonef')
        else:
            for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo+.02,.05,'white')
            bar(w,c,hi+.09,at,.012,L+.24,.17,.05,'brick' if 0 else 'white');bar(w,c,lo-.04,at,.035,L+.2,.07,.11,'stonef')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.018,.10,hi-lo,.05,'white')
        bar(w,(a+b)/2,hi+.09,at,.022,b-a+.30,.16,.06,'white');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'stonef')
    # the glass roof: bars with panes between them, a crest along the ridge
    L=ZF-ZB+.16
    for e in(-1,1):
        l=HG*hg;c=(CX+e*HG/2,(RG+EV)/2);x0,x1=(CX,CX+e*HG);q=[(x0,RG+.03,-L/2),(x0,RG+.03,L/2),(x1,EV+.03,L/2),(x1,EV+.03,-L/2)];glass.append(('q',q if e>0 else q[::-1]))
        for i in range(12):z=-L/2+.03+(L-.06)*i/11;B(l+.02,.065,.036,(c[0],c[1]+.025,z),'white',rz=-e*ag)
        for v in(.02,.5,.97):B(.05,.055,L,(CX+e*HG*v,RG-HG*v*SG+.02,0),'white',rz=-e*ag)
    B(.10,.09,L+.06,(CX,RG+.03,0),'white');B(.16,.10,L+.02,(X0-.06,EV-.02,0),'white');B(.16,.10,ZF-ZB,(XM-.02,EV+.02,0),'steel')
    for i in range(27):z=-L/2+.08+(L-.16)*i/26;B(.018,.16 if i%2 else .22,.018,(CX,RG+.15,z),'white')
    B(.018,.018,L-.1,(CX,RG+.17,0),'white')
    for z in(-L/2,L/2):t.lathe([(0,0),(.035,0),(.02,.06),(.045,.11),(.02,.17),(.008,.34),(0,.36)],(CX,RG+.06,z*.985),10,'white')
    for z,q in((ZF,1),(ZB,-1)):   # glazing bars in the gables, drawn over the white boards
        t.rake(CX,HG+.05,RG+.04,SG,z+q*.03,.12,.05)
        for i in range(1,8):
            x=X0+2*HG*i/8;h=(HG-abs(x-CX))*SG
            if h>.2:B(.035,h-.05,.03,(x,EV+h/2,z+q*.02),'white')
        B(2*HG,.10,.05,(CX,EV,z+q*.025),'white')
    # brick house: boards along the gable, gutters, a chimney pipe
    t.rakex(0,HB+.40,RB,SB,X1+.40,.20,.05)
    for q in(1,-1):B(X1-XM+.5,.10,.11,((X1+XM)/2+.12,EV-.40*SB-.03,q*(ZF+.42)),'white')
    t.lathe([(0,0),(.09,0),(.09,.95),(.15,.98),(.15,1.02),(0,1.12)],(4.5,RB-1.35,-1.9),12,'black')
    for x in(X1+.05,):B(.07,EV-.2,.07,(x,(EV-.2)/2,ZF-.10),'white')
    # a pergola over half of the terrace
    a,b=-.55,5.30
    for x in(a,2.4,b):B(.13,2.48,.13,(x,1.24,5.95),'white');B(.20,.10,.20,(x,.05,5.95),'white')
    B(b-a+.7,.16,.07,((a+b)/2,2.44,5.90),'white');B(b-a+.7,.16,.07,((a+b)/2,2.44,6.02),'white');B(b-a+.5,.14,.05,((a+b)/2,2.42,ZF+.06),'white')
    for i in range(13):x=a-.1+(b-a+.2)*i/12;B(.05,.13,3.15,(x,2.58,4.80),'white')
    for x in(-1.0,):B(.02,.02,.02,(x,2.3,ZF+.1),'white')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        x0,x1,z0,z1=q[2:6]
        if r in OUT or q[0] in('mech','green'):continue
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.016,(x+p)/2,.06,.008)
                x=k
REG=dict(n='Community garden',model='Community garden with a greenhouse',style='Community garden',look=1,after='prk',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',2.1,5.2,0],
 note='In the 1970s much of New York’s Lower East Side was rubble. In 1973 Liz Christy and her neighbors cleared an empty lot, brought in good soil and planted sixty raised beds. The city rented it to them for a dollar a month. It is still there, and it helped start hundreds of community gardens.',
 hs=dict(sky='sky2',yr=2005,sz='Medium',d='A garden that neighbors share: raised beds, a pumpkin patch, compost, bees and a farm stand. In the middle stand a white greenhouse and a small brick house with a kitchen for the harvest. Plan the beds your own way.'),
 lot="""n='Community garden',D=20.2,gy=.15,dx=10.0,px=2.1,front=(2.1,6.8),drive=(2.4,1.5),ground='lawn',yard='grdn',lab=6.8,letter='mterra',
  body=[(-6.54,5.54,-3.34,3.34)],flat=[(-6.54,5.54,3.3,6.2)],step=[],
  low=[(x-.10,x+.10,5.85,6.05,0,2.5) for x in(-.55,2.4,5.30)],
  path=[(2.1,7.2),(2.1,5.2)],back=[],wstep=[(-6.54,5.54,6.15,6.55)],edge=[(-6.54,5.54,-3.34,3.4),(-6.56,5.56,3.3,6.22)],
  lamps=[(.2,3.6,2.2,.6),(4.0,3.6,2.2,.6)],park=[]""",
 yard="('gmetr',5.9,-2.4,P/2)")
