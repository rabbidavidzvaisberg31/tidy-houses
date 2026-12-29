"""A New Orleans cottage of 1895: one room wide, every door in a line from the street to the garden, a deep front porch under a gable with cut-wood brackets. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.58,.38,.22);TIL=(.70,.72,.70);CON=(.50,.48,.45);G=0;EXT=7;WOOD='white';GY=-.75;H1=3.4
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-2.6,2.6;DA,DB=-2.25,-1.35
PLAN=dict(H=H1,tx=.075,u0=.73,hdri='je_gray_park',style='shot',ground=1,gy=GY,lot=[0,0,4.6,10.6],path=[-1.8,0,11.4],foot=[0,0,3.6,9.4],rooms=[
 R('living','Front parlor',A,B_,2.2,6.4,PIN,.35),R('bed','Bedroom',A,B_,-1.6,2.08,PIN,.35),R('hall','Back hall',A,-1.12,-4.2,-1.72,PIN,.1),R('bath','Bathroom',-1.0,.9,-4.2,-1.72,TIL,.4),R('closet','Closet',1.02,B_,-2.63,-1.72,PIN,.1),R('mech','Mechanical room',1.02,B_,-4.2,-2.75,CON,.1),
 R('kitchen','Kitchen',A,B_,-8.0,-4.32,PIN,.35),R('porch','Front porch',-2.74,2.74,6.54,8.5,PIN,.1,G,3.3),R('stoop','Back porch',-2.74,2.74,-10.2,-8.14,PIN,pi,G,3.0)],
 win=[(0,2,-.55,.45,.45,2.65,2),(0,2,1.05,2.05,.45,2.65,2),(0,1,3.7,4.7,.7,2.6,2),(0,3,3.7,4.7,.7,2.6,2),(1,1,-.3,.7,.7,2.6,2),(1,3,-.3,.7,.7,2.6,2),(2,1,-3.4,-2.6,.95,2.45,1),(6,1,-6.8,-5.8,1.05,2.6,2),(6,3,-6.8,-5.8,1.15,2.6,2),(6,0,.5,1.6,1.15,2.6,2)],
 trans=[(0,1,2.86,3),(1,2,2.86,3),(2,6,2.86,3),(2,3,2.62,3)],doors=[(0,7,DA,DB,2.35),(0,1,DA,DB,2.3),(1,2,DA,DB,2.3),(2,6,DA,DB,2.3),(6,8,DA,DB,2.35),(2,3,-3.3,-2.5,2.1),(1,4,1.4,2.2,2.1),(5,6,1.25,2.05,2.1)],
 out={7:(5,),8:(5,)},bare=[],sky=[],stairs=[])
XA=2.74;ZF,ZB=6.54,-8.14;ZP,ZQ=8.5,-10.2;EV=3.62;SL=.74;ZR=ZP+.10
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;rz=EV+XA*SL;gb=[(0,rz-EV),(2*XA,rz-EV),(XA,0)]
    for w,a,b,at in((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(0,-XA,XA,ZB),(3,ZB,ZF,XA)):W(w,0,a,b,-.06,EV,at)
    for w,at in((2,ZR),(0,ZB)):W(w,1,-XA,XA,EV,rz,at,gb)
    for q in(1,-1):s.slope((0,rz,ZB-.35),(0,0,1),ZR+.35-ZB+.35,(q*(XA+.42),-(XA+.42)*SL,0),(XA+.42)*np.hypot(1,SL),(q*SL,1,0))
    s.slope((-XA-.10,3.10,ZB+.0),(1,0,0),2*XA+.2,(0,-.42,ZQ-.22-ZB),np.hypot(.42,ZQ-.22-ZB),(0,ZB-ZQ+.22,-.42))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;rz=EV+XA*SL;q_=[(0,.0),(.09,0),(.09,.10),(.055,.13),(.05,.20),(.07,.26),(.052,.34)]
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at)
        for u in(a-.06,b+.06):bar(w,u,m,at,.014,.12,hi-lo+.10,.04)
        bar(w,c,hi+.09,at,.02,W+.34,.16,.05);bar(w,c,hi+.18,at,.045,W+.42,.035,.10);bar(w,c,lo-.05,at,.035,W+.32,.06,.09);bar(w,c,m,at,-.07,W,.05,.04);bar(w,c,m,at,-.074,.035,hi-lo,.03)
        if W>.9:   # louvered shutters folded back against the wall
            for e in(-1,1):
                x=c+e*(W/2+.12+.25);H=hi-lo;bar(w,x,m,at,.018,.48,H,.012,mat='trenc')
                for u in(-.215,.215):bar(w,x+u,m,at,.034,.055,H,.028,mat='trenc')
                for y in(lo+.035,m,hi-.035):bar(w,x,y,at,.034,.40,.07,.028,mat='trenc')
                for y in np.arange(lo+.10,hi-.08,.062):
                    if abs(y-m)>.05:bar(w,x,y,at,.033,.38,.014,.030,mat='trenc')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.08,b+.08):bar(w,u,(lo+hi)/2+.04,at,.02,.16,hi-lo+.08,.06)
        bar(w,c,hi+.12,at,.024,b-a+.40,.20,.06);bar(w,c,hi+.235,at,.05,b-a+.50,.035,.12)
    # brick piers under the sills, dark behind, lattice between
    for w,a,b,at in((2,-XA,XA,ZP),(1,ZQ,ZP,-XA),(3,ZQ,ZP,XA),(0,-XA,XA,ZQ)):
        al=w in(0,2);n=max(2,round((b-a)/2.4));s_=1 if w>1 else -1
        t.skirt(a,b,al,at-s_*.03,s_,mat='white')
        for i in range(n+1):x=a+.17+(b-a-.34)*i/n;bar(w,x,GY/2-.02,at,-.10,.34,-GY-.02,.30,mat='brickt')
        bar(w,(a+b)/2,-.10,at,.01,b-a+.03,.20,.05,mat='white')
    # corner boards and the band under the eaves
    for x in(-XA,XA):
        for z in(ZF,ZB):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.13,EV+.04,.13,(x-sx*.045,EV/2-.02,z-sz*.045),'white')
    for q in(1,-1):
        B(.05,.24,ZP-ZB+.1,(q*(XA+.012),EV-.17,(ZP+ZB)/2),'white');B(.04,.15,ZR-ZB+.68,(q*(XA+.40),rz-(XA+.42)*SL-.07,(ZR+ZB)/2),'white')
        for z in np.arange(ZB+.3,ZP,.55):B(.34,.07,.05,(q*(XA+.20),EV-.375,z),'white')
    for z,q in((ZR+.34,1),(ZB-.34,-1)):t.rake(0,XA+.42,rz,SL,z,.20,.045)
    B(.16,.06,ZR-ZB+.72,(0,rz+.012,(ZR+ZB)/2),'black')
    # the porch: boarded ceiling, turned posts, brackets of cut wood, a spindle row, a rail
    B(2*XA,.05,ZR-ZF,(0,3.36,(ZR+ZF)/2),'white');B(2*XA+.02,.22,.16,(0,3.27,ZP-.08),'white');[B(.14,.22,ZP-ZF,(q*(XA-.07),3.27,(ZP+ZF)/2),'white') for q in(1,-1)]
    B(2*XA+.02,EV-3.36,.10,(0,(EV+3.36)/2,ZR-.05),'white')
    X_=[-2.60,-1.12,.74,2.60];z=ZP-.14
    PST=[(0,0),(.075,0),(.075,.62),(.055,.66),(.062,.72),(.048,.80),(.056,1.3),(.046,1.9),(.058,1.98),(.046,2.04),(.07,2.10),(.07,3.17),(0,3.17)]
    for x in X_:t.lathe(PST,(x,0,z),14,mat='white');B(.19,.10,.19,(x,.05,z),'white')
    for a,b in zip(X_,X_[1:]):
        L=b-a;B(L,.05,.06,((a+b)/2,3.12,z),'white');B(L,.05,.06,((a+b)/2,2.90,z),'white')
        for u in np.arange(a+.12,b-.06,.10):t.lathe([(0,2.92),(.012,2.92),(.022,2.97),(.012,3.01),(.022,3.05),(.012,3.10),(0,3.10)],(u,0,z),8,mat='trenc')
        for e,x in((1,a),(-1,b)):   # a quarter ring, a bud and a brace on each side of a post
            for (r0,r1) in((.34,.045),(.20,.035)):
                for k in range(7):p=pi/2*(k+.5)/7;B(r0*pi/14+.02,r1,.045,(x+e*(.07+r0*(1-np.sin(p))) if 0 else x+e*(.07+r0-r0*np.cos(p)),2.875-r0+r0*np.sin(p),z),'white',rz=e*(pi/2-p))
            t.lathe([(0,-.045),(.032,-.02),(.032,.02),(0,.045)],(x+e*.17,2.70,z),8,mat='trenc')
    def rail(a,b,al,at,y0=0):
        p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));L=b-a;r=0 if al else pi/2
        for y,h in((.90,.06),(.14,.05)):B(L,h,.07,p((a+b)/2,y),'white',ry=r)
        for u in np.arange(a+.07,b-.02,.115):t.lathe([(0,.16),(.014,.16),(.024,.28),(.014,.46),(.024,.64),(.014,.87),(0,.87)],p(u,0),7,mat='white')
    rail(-1.05,.67,True,z);rail(.81,2.52,True,z);[rail(ZF+.02,ZP-.22,False,q*2.60) for q in(1,-1)]
    # gable: fish-scale shingles come with the wall; a round vent in the peak
    c=rz-1.02;zz=ZR+.03
    for k in range(20):q=2*pi*k/20;B(.115,.07,.05,(.34*np.cos(q),c+.34*np.sin(q),zz),'white',rz=q+pi/2)
    for y in np.arange(-.27,.28,.062):L=2*np.sqrt(max(.31**2-y*y,.0004));B(L,.040,.030,(0,c+y,zz-.01),'trenc')
    # chimney between the two front rooms, back porch, steps
    B(.62,1.45,.62,(.65,rz+.25,2.14),'brickt');B(.74,.12,.74,(.65,rz+1.0,2.14),'brickt');[t.lathe([(0,0),(.10,0),(.08,.30),(.10,.32),(0,.32)],(.65+q*.15,rz+1.06,2.14),12,mat='brickt') for q in(1,-1)]
    for x in(-2.60,-.4,2.60):B(.12,2.62,.12,(x,1.31,ZQ+.12),'white')
    B(2*XA,.16,.12,(0,2.62,ZQ+.12),'white');B(2*XA+.16,.13,.035,(0,2.66,ZQ-.20),'white');rail(-.33,2.54,True,ZQ+.12);rail(ZQ+.18,ZB-.02,False,2.60);rail(ZQ+.18,ZB-.02,False,-2.60)
    for q in(1,-1):B(.04,.13,np.hypot(.42,ZB-ZQ+.22),(q*(XA+.09),2.84,(ZB+ZQ-.22)/2),'white',rx=-np.arctan(.42/(ZB-ZQ+.22)))
    t.steps(-2.50,-1.20,ZP,1,3,mat='white');t.steps(-2.45,-.50,ZQ,-1,3,mat='white')
    for x in(-2.60,-1.12):   # hand rails down the front steps
        B(.09,.98,.09,(x,GY+.47,ZP+.98),'white');B(.16,.05,.16,(x,GY+.98,ZP+.98),'white');B(.05,.06,1.22,(x,.52,ZP+.44),'white',rx=np.arctan(.70/1.02))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('living','bed','kitchen','hall')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);x=lo;pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'white')
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'white',p-x,.17 if good else .11,.020,pt((x+p)/2,.085 if good else .055,.010),ry=ry);good and vic.bx(m,'white',p-x,.025,.032,pt((x+p)/2,.18,.016),ry=ry)
                x=k
            if good:
                for d,v,t_ in((.10,.022,.044),(.055,.075,.062),(.03,.135,.06)):vic.bx(m,'white',hi-lo,t_,d,pt((lo+hi)/2,h-v,d/2),ry=ry)
