"""One section of a Soviet panel apartment house, 1962: three floors instead of the usual five, homes cast in a factory and hoisted into place, small kitchens, one stair for everybody. Our own design in the manner of the time; no emblems."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PAR=(.56,.40,.22);LIN=(.45,.33,.22);TER=(.50,.49,.47);G=0;EXT=25;WOOD='white';U,V=2.85,5.70;H_=2.55;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H_:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-5.5,5.5;C,D=-4.6,4.6;S0,S1=-1.25,1.25;L1,R0=-1.37,1.37;Zm,Zk=-.9,-1.02;Zb=-1.72;Zr,Zq=-1.6,-1.72
PLAN=dict(H=H_,tx=.085,u0=.73,hdri='je_gray_park',style='sovi',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,8.6,8.2],path=[0,0,6.6],foot=[0,0,5.9,5.1],rooms=[
 R('stair','Stairwell',S0,S1,-1.6,D,TER,.2),R('living','One-room apartment',A,L1,Zm,D,PAR,.6),R('kitchen','Kitchen, first floor',A,L1,C,Zk,LIN,.5),R('bath','Bathroom, first floor',S0,S1,C,Zb,TER,0),
 R('store','Strollers, bicycles and cellar bins',R0,B_,Zr,D,TER,-.6),R('mech','Heat and water from the city',3.0,B_,C,Zq,TER,-.5),R('closet','Closet',R0,2.88,C,Zq,LIN,0),
 R('land','Second-floor landing',S0,S1,-1.6,D,TER,.2,U),R('livb','Living room, second floor left',A,L1,Zm,D,PAR,.6,U),R('kitb','Kitchen, second floor left',A,-3.0,C,Zk,LIN,.5,U),R('nook','Closet passage',-2.88,L1,C,Zk,LIN,0,U),R('bathb','Bathroom, second floor left',S0,-.06,C,Zb,TER,0,U),
 R('livc','Living room, second floor right',R0,B_,Zr,D,PAR,-.6,U),R('kitc','Kitchen, second floor right',3.0,B_,C,Zq,LIN,-.5,U),R('nookc','Closets',R0,2.88,C,Zq,LIN,0,U),R('bathc','Bathroom, second floor right',.06,S1,C,Zb,TER,0,U),
 R('top','Third-floor landing',S0,S1,-1.6,D,TER,.2,V),R('livd','Living room, third floor',A,L1,Zm,D,PAR,.6,V),R('kitd','Kitchen, third floor',A,L1,C,Zk,LIN,.5,V),R('bathd','Bathroom, third floor',S0,S1,C,Zb,TER,0,V),
 R('bed','Bedroom, third floor',R0,B_,Zr,D,PAR,-.6,V),R('kids','Children’s room',3.0,B_,C,Zq,PAR,-.5,V),R('cld','Third-floor closet',R0,2.88,C,Zq,LIN,0,V),
 R('stoop','Entrance step',-1.6,1.6,D+.14,D+1.7,TER,.2,G,2.6),R('balb','Second-floor balcony',-4.9,-2.0,D+.14,D+1.24,TER,.2,U,2.5),R('bald','Third-floor balcony',-4.9,-2.0,D+.14,D+1.24,TER,.2,V,2.5)],
 win=[(1,1,1.0,2.9,.80,2.20,2),(1,2,-4.6,-2.4,.80,2.20,3),(2,0,-4.5,-3.1,.85,2.20,2),(4,2,2.4,4.6,.80,2.20,3),(5,0,3.6,4.8,1.10,2.20,2),
  (8,1,1.0,2.9,.80,2.20,2),(8,2,-3.55,-2.25,.80,2.20,2),(9,0,-4.9,-3.5,.85,2.20,2),(12,2,2.4,4.6,.80,2.20,3),(12,3,1.0,2.9,.80,2.20,2),(13,0,3.5,4.9,.85,2.20,2),
  (17,1,1.0,2.9,.80,2.20,2),(17,2,-3.55,-2.25,.80,2.20,2),(18,0,-4.5,-3.1,.85,2.20,2),(20,2,2.4,4.6,.80,2.20,3),(20,3,1.0,2.9,.80,2.20,2),(21,0,3.5,4.9,.85,2.20,2),(7,2,-.7,.7,.95,2.10,2),(16,2,-.7,.7,.95,2.10,2)],
 doors=[(0,1,-.80,.05,2.05),(0,4,-1.50,-.65,2.05),(1,2,-3.0,-2.15,2.05),(2,3,-2.70,-1.90,2.05),(4,5,3.3,4.15,2.05),(4,6,1.75,2.55,2.05),(0,23,-.60,.60,2.12),
  (7,8,-.80,.05,2.05),(8,9,-4.0,-3.15,2.05),(8,10,-2.6,-1.8,2.05),(10,11,-2.70,-1.95,2.05),(7,12,-1.50,-.65,2.05),(12,13,3.3,4.15,2.05),(12,14,1.7,2.5,2.05),(14,15,-2.70,-1.95,2.05),
  (16,17,-.80,.05,2.05),(17,18,-3.0,-2.15,2.05),(18,19,-2.70,-1.90,2.05),(16,20,-1.50,-.65,2.05),(20,21,3.3,4.15,2.05),(20,22,1.7,2.5,2.05),(8,24,-4.65,-3.85,2.08),(17,25,-4.65,-3.85,2.08)],
 out={23:(5,),24:(5,),25:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=7,x0=.25,x1=S1,z0=-.55,z1=3.45,ax=1,s=-1,n=17,well=[.25,S1,-.55,3.2],rail=1,iron=1,mt='concr'),dict(a=7,b=16,x0=.25,x1=S1,z0=-.55,z1=3.45,ax=1,s=-1,n=17,well=[.25,S1,-.55,3.2],rail=1,iron=1,mt='concr')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Cellar bins',-1.25,5.5,-1.6,4.6,Bs.CO,-.4,'plain'),('mech','Heat and water from the city',-5.5,-1.37,-1.6,2.6,Bs.CO,.6,'plain')],[(0,1,-1.2,-.35,2.05)],Bs.below(0,.25,1.25,-.55,rail=1,under=1,frame='black',mt='concr'),('mech','stor','Drying room'))
EXT=25
X=5.64;ZF,ZB=D+.14,C-.14;RT=8.95;RY=8.62;I=.14
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.06,at);W(w,0,a,b,-.06,RT,at)
    s.PL.append((EXT,22,(-X+I,RY,ZB+I),(1,0,0),(0,0,1),2*(X-I),ZF-ZB-2*I,(0,1,0),COL[2],[]))
    W(2,0,-X+I,X-I,RY,RT,ZB+I);W(0,0,-X+I,X-I,RY,RT,ZF-I);W(3,0,ZB+I,ZF-I,RY,RT,-X+I);W(1,0,ZB+I,ZF-I,RY,RT,X-I)
    for w,a,b,at in((2,-1.6,1.6,D+1.7),(1,ZF,D+1.7,-1.6),(3,ZF,D+1.7,1.6)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;J='conc'
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(2,round(W/.72));H=hi-lo
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.068,.055,H,.036)
        u=a+W*(n-.5)/n;bar(w,u,hi-H*.30,at,-.068,W/n,.05,.036)   # one small pane that opens by itself, to let in winter air
        bar(w,c,lo-.025,at,.045,W+.10,.022,.13,'steel')
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.008,.06,H+.06,.02)
        bar(w,c,hi+.03,at,.008,W+.12,.06,.02)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo,.03)
        bar(w,c,hi+.04,at,.012,b-a+.16,.08,.03);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,J)
    # the joints between the panels, sealed with dark mortar
    for w,al,p,q,at,V_ in((2,1,-X,X,ZF,(-1.31,1.31)),(0,1,-X,X,ZB,(-2.94,-1.31,1.31,2.94)),(1,0,ZB,ZF,-X,(-.96,)),(3,0,ZB,ZF,X,(-1.66,))):
        for y in(-.06,U-.14,V-.14,8.45):
            seg=[(p,q)]
            for a,b,lo,hi in((a,b,lo,hi) for ww,a,b,lo,hi,aa in [*wins,*doors] if ww==w and abs(aa-at)<.1 and lo-.05<y<hi+.05):seg=[s for u,v in seg for s in((u,min(v,a-.05)),(max(u,b+.05),v)) if s[1]-s[0]>.05]
            for u,v in seg:bar(w,(u+v)/2,y,at,.004,v-u,.035,.012,'black')
        for u in V_:
            seg=[(-.06,RT-.10)]
            for lo,hi in((lo,hi) for ww,a,b,lo,hi,aa in [*wins,*doors] if ww==w and abs(aa-at)<.1 and a-.05<u<b+.05):seg=[s for e,f in seg for s in((e,min(f,lo-.05)),(max(e,hi+.05),f)) if s[1]-s[0]>.05]
            for e,f in seg:bar(w,u,(e+f)/2,at,.004,.030,f-e,.012,'black')
        bar(w,(p+q)/2,RT+.01,at,-.04,q-p+.10,.05,.26,'steel')
        for u in(p+.02,q-.02):bar(w,u,(RT-.1)/2,at,.006,.05,RT+.0,.012)
    # balconies: a slab, thin steel rails, panels of colored ribbed sheet
    for y in(U,V):
        x0,x1,z1=-4.9,-2.0,D+1.24
        B(x1-x0+.10,.14,z1-ZF+.05,((x0+x1)/2,y-.075,(ZF+z1)/2+.02),J)
        for a,b,al,at in((x0,x1,1,z1-.03),(ZF,z1,0,x0+.03),(ZF,z1,0,x1-.03)):
            p=(lambda u,h:(u,y+h,at)) if al else (lambda u,h:(at,y+h,u));r=0 if al else pi/2;L=b-a
            B(L,.045,.06,p((a+b)/2,1.03),'steel',ry=r);B(L,.03,.03,p((a+b)/2,.10),'steel',ry=r)
            for u in np.linspace(a+.03,b-.03,max(2,round(L/.95)+1)):B(.04,1.02,.04,p(u,.51),'steel')
            for i in range(int((L-.1)/.075)):B(.062,.78,.018 if i%2 else .034,p(a+.09+.075*i,.55),'trenc',ry=r)
        B(x1-x0+.10,.10,z1-ZF,((x0+x1)/2,y+2.62,(ZF+z1)/2),J) if y==V else None
    # the entrance: a slab on two pipes, a step
    B(3.5,.16,1.95,(0,2.72,ZF+.95),J);B(3.5,.03,1.95,(0,2.82,ZF+.95),'steel')
    for x in(-1.55,1.55):B(.07,2.68,.07,(x,1.32,D+1.55),'steel')
    t.steps(-1.2,1.2,D+1.7,1,2,J);B(3.2,.05,.06,(0,-.055,D+1.70),J)
    B(.42,.30,.04,(1.02,1.75,ZF+.03),'steel');B(.16,.30,.02,(-.86,1.55,ZF+.02),'white')
    # roof: the stair's hatch, vents, an aerial
    B(1.5,.55,1.3,(0,RY+.275,.4),J);B(1.7,.07,1.5,(0,RY+.58,.4),'steel')
    for x,z in((-3.6,-2.6),(3.6,-2.6),(-.4,-3.4)):B(.8,.70,.42,(x,RY+.35,z),J);B(.95,.06,.58,(x,RY+.76,z),'steel');[B(.12,.18,.43,(x+q*.2,RY+.52,z),'black') for q in(-1,0,1)]
    for x,z in((2.2,1.6),(-2.4,1.9)):
        B(.035,2.3,.035,(x,RY+1.15,z),'steel');B(.03,.03,1.1,(x,RY+2.15,z),'steel');[B(l,.02,.02,(x,RY+2.15,z-.5+.2*i),'steel') for i,l in enumerate((1.0,.86,.80,.74,.68,.62))]
    B(.09,RT-GY,.09,(-X+.22,(RT+GY)/2,ZB-.07),'steel');B(.09,RT-GY,.09,(X-.22,(RT+GY)/2,ZB-.07),'steel')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];h=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.055,.014,(x+p)/2,.0275,.007)
                x=k
REG=dict(n='Panel apartment house',model='Soviet panel apartment house',style='Panel apartment',look=2,after='bauh',heat='rad()',tp="[('bt_hold',None)]",ent=['stair',-.55,3.9,0],
 note='From the late 1950s, factories in the Soviet Union cast whole walls of concrete, and cranes stacked them into five-story houses with no elevator. The apartments were small and plain, but for millions of families they were the first home of their own after years in shared ones.',
 hs=dict(sky='sky2',yr=1962,sz='Large',d='One entrance of a panel house, three floors high instead of the usual five. Each floor shows another decade: a one-room apartment of the 1960s, two neighbors in the 1970s, and a bigger family home of the 1980s. Tiny kitchens, a glass-front wall unit, a carpet on the wall and jars of pickles on the balcony.'),
 lot="""n='Panel apartment house',D=17.6,gy=.45,dx=9.4,px=0.0,front=(0.0,7.0),drive=(-.5,1.5),ground='lawn',yard='sovi',lab=11.4,letter='mblue',
  body=[(-5.64,5.64,-4.74,4.74)],flat=[(-1.6,1.6,4.7,6.3)],step=[(-1.2,1.2,6.26,6.96,-.02,-.45)],low=[(-1.6,-1.48,6.08,6.2,0,2.7),(1.48,1.6,6.08,6.2,0,2.7)],
  path=[(0.0,7.2),(0.0,5.6)],back=[(4.2,-6.4),(4.2,-5.8)],wstep=[(-1.35,1.35,6.2,7.1)],edge=[(-5.66,5.66,-4.76,4.76),(-1.65,1.65,4.7,6.35)],
  lamps=[(-.86,4.9,2.35,.6)],park=[('car_classic',9.4,-.2,'#c8b98a',pi*0,.0)]""",
 yard="('binco',-6.6,-3.4,-P/2),('binga',-6.6,-2.5,-P/2),('gmetr',5.95,-3.6,P/2),('sb_bch',-3.0,7.3,P),('sb_bch',3.0,7.3,P),('sb_rug',-3.2,-9.2,.2),('sb_snd',2.6,-9.0,0),('sb_dom',6.6,-10.8,0)")
