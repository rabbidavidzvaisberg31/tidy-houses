"""A public park with a timber picnic pavilion and a small park building behind it: a nature room, a washroom and a tool room. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
CON=(.56,.55,.52);PLK=(.52,.40,.27);TIL=(.60,.61,.58);G=0;GY=-.15;EXT=3;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.55:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,B_,ZB_,ZF_=-4.9,4.9,-4.5,-.60
PLAN=dict(H=2.55,tx=.07,u0=.73,hdri='je_gray_park',style='prk',rail='oak',ground=1,gy=GY,lot=[0,0,8.6,8.4],path=[0,0,6.6],foot=[0,.5,6.0,6.0],rooms=[
 R('nature','Nature room',A,.90,ZB_,ZF_,PLK,.5),R('bath','Washroom',1.02,2.90,ZB_,ZF_,TIL,.2),R('mech','Tool and heater room',3.02,B_,ZB_,ZF_,CON,-.3),R('porch','Picnic pavilion',-5.0,5.0,ZF_+.14,5.6,CON,0,2.7)],
 win=[(0,0,-4.3,-2.9,.95,2.15,2),(0,0,-1.5,-.1,.95,2.15,2),(0,1,-3.7,-1.5,.95,2.15,3),(0,2,-4.4,-2.9,.95,2.15,2),(1,0,1.55,2.35,1.60,2.15,1),(2,3,-3.2,-2.0,1.40,2.15,1)],
 doors=[(0,3,-2.1,-.6,2.2),(1,3,1.5,2.4,2.1),(2,3,3.5,4.4,2.1)],out={3:(5,)},bare=[],sky=[],stairs=[])
X=5.04;ZB,ZF,ZP=-4.64,-.46,5.6;EV=2.75;SL=.5;CZ=(ZB+ZF)/2;HW=(ZF-ZB)/2;RB=EV+HW*SL;OV=.5;RP=EV+X*SL;STH=1.0
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-X,X,ZB),(2,-X,X,ZF),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.03,at);W(w,1,a,b,-.03,STH,at);W(w,0,a,b,STH,EV,at)
    for w,at in((1,-X),(3,X)):W(w,0,ZB,ZF,EV,RB,at,[(0,RB-EV),(2*HW,RB-EV),(HW,0)])
    for q,g in((-1,HW+.45),(1,HW)):s.slope((-X-.4,RB,CZ),(1,0,0),2*X+.8,(0,-g*SL,q*g),np.hypot(g,g*SL),(0,1,q*SL))
    s.gable_z(-X,X,ZF,ZP,EV,SL,OV,.45,walls=())   # the pavilion's roof, higher than the building behind it
    for w in(0,2):W(w,0,-X,X,EV,RP,ZF,[(0,RP-EV),(2*X,RP-EV),(X,0)])
    for w,a,b,at in((2,-5.0,5.0,ZP),(1,ZF,ZP,-5.0),(3,ZF,ZP,5.0)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;al=np.arctan(SL);hy=np.hypot(1,SL)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;L=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(L/.7))
        for i in range(1,n):bar(w,a+L*i/n,(lo+hi)/2,at,-.06,.045,hi-lo,.04,'oak')
        bar(w,c,lo+(hi-lo)*.68,at,-.06,L,.035,.035,'oak')
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.018,.10,hi-lo+.04,.05,'oak')
        bar(w,c,hi+.08,at,.026,L+.36,.14,.07,'oak');bar(w,c,lo-.04,at,.035,L+.26,.07,.11,'stonef')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.018,.12,hi-lo,.05,'oak')
        bar(w,(a+b)/2,hi+.08,at,.026,b-a+.40,.16,.07,'oak');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'stonef')
    # a cap on the stone, corner boards
    for w,p,q,at in((0,-X,X,ZB),(2,-X,X,ZF),(1,ZB,ZF,-X),(3,ZB,ZF,X)):
        cu=p
        for a,b in sorted((a-.11,b+.11) for ww,a,b,lo,hi,a2 in list(wins)+list(doors) if ww==w and abs(a2-at)<.2 and lo<STH)+[(q,q)]:
            if a-cu>.05:bar(w,(cu+a)/2,STH+.02,at,.03,a-cu,.06,.08,'stonef')
            cu=b
    for x in(-X,X):
        for z in(ZB,):B(.12,EV-STH-.05,.12,(x,(EV+STH)/2,z),'oak')
    for q in(-1,1):t.rake(0,X+OV,RP,SL,ZP+.45,.24,.05) if q<0 else None
    B(2*X+.8,.18,.05,(0,EV-.45*SL-.05,ZB-.45),'oak')
    # stone piers with timber posts
    P=[(x,z) for x in(-4.75,4.75) for z in(ZP-.25,(ZP+ZF)/2,ZF+.18)]+[(x,ZP-.25) for x in(-1.75,1.75)]
    for x,z in P:
        B(.46,.86,.46,(x,.43,z),'stonef');B(.54,.07,.54,(x,.895,z),'stonef');B(.22,EV-.93,.22,(x,(EV+.93)/2,z),'oak')
    # trusses, plates, purlins and boards under the roof
    for z in(ZP-.25,(ZP+ZF)/2,ZF+.18):
        B(9.7,.26,.16,(0,EV-.08,z),'oak');B(.18,RP-EV-.30,.16,(0,(RP+EV)/2-.12,z),'oak')
        for e in(-1,1):
            l=(X+OV)*hy;B(l,.20,.14,(e*(X+OV)/2,RP-(X+OV)*SL/2-.20,z),'oak',rz=-e*al)
            L=np.hypot(2.3,1.02);B(L,.15,.12,(e*1.20,EV+.66,z),'oak',rz=e*np.arctan2(1.02,2.3)) if 0 else B(np.hypot(2.2,1.1),.14,.12,(e*1.15,EV+.68,z),'oak',rz=e*np.arctan2(1.1,2.2)*1)
            B(.14,1.0,.12,(e*2.45,EV+.55,z),'oak')
        for x in(-4.75,4.75):e=np.sign(x);B(.95,.12,.10,(x-e*.36,EV-.46,z),'oak',rz=e*pi/4*-1)
    for x in(-4.75,4.75):
        B(.18,.24,ZP-ZF,(x,EV-.09,(ZP+ZF)/2),'oak')
        for z,q in((ZP-.25,-1),((ZP+ZF)/2,1),((ZP+ZF)/2,-1)):B(.10,.12,.90,(x,EV-.44,z+q*.34),'oak',rx=q*pi/4*1)
    for e in(-1,1):
        for u in(.12,.36,.62,.88):B(.10,.12,ZP-ZF+.7,(e*(X+OV)*u,RP-(X+OV)*u*SL-.075,(ZP+ZF)/2+.1),'oak',rz=-e*al)
        n=22;L=ZP-ZF+.40
        for i in range(n):u=(i+.5)/n;B((X+OV)*hy/n-.006,.018,L,(e*(X+OV)*u,RP-(X+OV)*u*SL-.018,(ZP+ZF)/2+.2),'pine',rz=-e*al)
    # lamps under the middle
    for z in(1.0,4.0):B(.02,.60,.02,(0,EV-.30+.0,z),'black');t.lathe([(0,0),(.17,-.02),(.20,-.06),(.06,.12),(0,.14)],(0,EV-.66,z),16,'black')
    t.lathe([(0,0),(.09,0),(.09,.75),(.15,.78),(.15,.82),(0,.92)],(3.9,RB-.45,-3.5),12,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        x0,x1,z0,z1=q[2:6]
        if r in OUT or q[0]=='mech':continue
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.016,(x+p)/2,.06,.008)
                x=k
        if q[0]=='nature':   # beams across
            for z in np.linspace(z0+.55,z1-.55,4):vic.bx(g((r,4),'oak'),'oak',x1-x0,.16,.12,((x0+x1)/2,HH[r]-.075,z))
REG=dict(n='Public park',model='Park with a picnic pavilion',style='Park',look=1,after='bunkr',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',0,4.6,0],
 note='In 1847 the people of Birkenhead, England, opened a large park laid out with public money and free to everyone. A visitor from America, Frederick Law Olmsted, saw it in 1850 and was amazed that the poorest had the same right to it as anyone else. Eight years later he and Calvert Vaux won the contest to design Central Park.',
 hs=dict(sky='sky2',yr=2010,sz='Medium',d='A park for the whole neighborhood: a timber pavilion for picnics, a nature room, a washroom, and all around it a playground, a splash pad and a pond with ducks. Move everything, or start from an empty lawn.'),
 lot="""n='Public park',D=20.2,gy=.15,dx=10.0,px=0,front=(0,6.2),drive=(2.4,1.5),ground='lawn',yard='prk',lab=7.6,letter='mgreen',
  body=[(-5.04,5.04,-4.64,-.46)],flat=[(-5.0,5.0,-.5,5.6)],step=[],
  low=[(x-.23,x+.23,z-.23,z+.23,0,2.6) for x in(-4.75,4.75) for z in(5.35,2.57,-.28)]+[(x-.23,x+.23,5.12,5.58,0,2.6) for x in(-1.75,1.75)],
  path=[(0,6.6),(0,4.6)],back=[],wstep=[(-5.0,5.0,5.55,5.95)],edge=[(-5.04,5.04,-4.64,-.4),(-5.02,5.02,-.5,5.62)],
  lamps=[(0,1.0,2.1,1.0),(0,4.0,2.1,1.0)],park=[]""",
 yard="('gmetr',5.4,-3.6,P/2)")
