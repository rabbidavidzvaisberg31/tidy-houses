"""The desert ranch, 1950s: one long low roof, a carport, breeze blocks, a wall of glass to the patio"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.50,.36,.27);TIL=(.70,.69,.66);CON=(.52,.49,.45);G=0;EXT=7;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.6:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=2.6,tx=.085,u0=.73,hdri='je_gray_park',style='ranch',ground=1,gy=-.30,lot=[.6,0,11,6.5],path=[2.67,.9,5.6],foot=[.6,-.4,11,5.6],rooms=[
 R('living','Living and dining room',-3.6,3.4,-4.4,3.6,FLO,.55),R('kitchen','Kitchen',3.52,7.2,-4.4,-.4,FLO,-.5),R('hall','Bedroom hall',-5.18,-3.72,-2.4,2.4,FLO,.1),
 R('bed','Main bedroom',-9.6,-5.3,-4.4,-1.1,FLO,.5),R('closet','Main closet',-5.18,-3.72,-4.4,-2.52,FLO,.3),R('mbath','Main bathroom',-9.6,-7.5,-.98,1.0,TIL,.5),R('bath','Hall bathroom',-7.38,-5.3,-.98,1.0,TIL,.5),
 R('two','Bedroom two',-9.6,-5.3,1.12,3.6,FLO,2.6),R('closet2','Bedroom two closet',-5.18,-3.72,2.52,3.6,FLO,2.7),R('laundry','Laundry',5.42,7.2,-.28,3.6,TIL,2.8),R('mech','Mechanical room',3.52,5.3,-.28,3.6,CON,2.8),
 R('porch','Front entry',.9,4.5,3.74,5.2,(.47,.42,.36),.3,G,2.45),R('patio','Patio',-3.74,7.34,-7.9,-4.54,(.50,.45,.39),pi-.3,G,2.45),R('carport','Carport',7.34,11.0,-4.54,4.6,CON,2.75,G,2.6)],
 win=[(0,2,-2.9,1.5,.35,2.3,3),(0,0,-3.2,-.95,0,2.3,2),(0,0,1.4,3.1,0,2.3,2),(1,0,4.2,6.4,1.1,2.2,3),(1,3,-3.7,-2.1,1.1,2.2,2),(3,0,-9.0,-6.6,.9,2.2,3),(3,1,-3.7,-2.0,1.45,2.2,2),(5,1,-.45,.45,1.5,2.2,1),
  (7,2,-8.8,-6.2,.9,2.2,3),(7,1,1.75,2.95,1.45,2.2,2),(9,2,5.85,6.85,1.3,2.2,1),(10,2,3.9,4.9,1.5,2.2,1)],
 doors=[(0,1,-3.6,-1.2,2.3),(0,2,-.55,.6,2.1),(2,3,-2.2,-1.35,2.08),(3,4,-4.1,-3.2,2.08),(3,5,-8.95,-8.1,2.08),(2,6,-.42,.43,2.08),(2,7,1.3,2.15,2.08),(7,8,2.62,3.42,2.08),(1,9,5.8,6.65,2.08),(9,10,1.0,1.85,2.08),
  (0,11,2.2,3.15,2.1),(0,12,-.6,1.1,2.3),(9,13,.6,1.5,2.08)],
 out={11:(0,5),12:(2,5),13:(1,4,5)},bare=[],sky=[],stairs=[])
X0,X1,Z0,Z1=-9.74,7.34,-4.54,3.74;CX=11.0;EV=2.74;SL=.16;GY=-.30
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);ry=EV+(Z1-Z0)/2*SL
    s.wall(1,3,Z0,Z1,GY,-.06,X0);s.wall(1,0,Z0,Z1,-.06,EV,X0);s.wall(3,3,Z0,Z1,GY,0,X1);s.wall(3,0,Z0,Z1,2.6,EV,X1)
    s.wall(0,3,X0,X1,GY,-.06,Z0);s.wall(0,0,X0,-3.74,-.06,EV,Z0);s.wall(0,0,-3.74,X1,2.45,EV,Z0)
    s.wall(2,3,X0,X1,GY,-.06,Z1);s.wall(2,3,X0,-5.24,-.06,.62,Z1);s.wall(2,0,X0,-5.24,.62,EV,Z1);s.wall(2,1,-5.24,-3.3,-.06,EV,Z1);s.wall(2,0,-3.3,.9,-.06,EV,Z1);s.wall(2,0,.9,4.5,2.45,EV,Z1);s.wall(2,0,4.5,X1,-.06,EV,Z1)
    s.gable_x(X0,CX,Z0,Z1,EV,SL,1.25,1.05,walls=(1,),mat=1);p=[(0,ry-EV),(Z1-Z0,ry-EV),((Z1-Z0)/2,0)];s.wall(3,1,Z0,Z1,EV,ry,X1,p)
    # the drive: level under the carport, then down to the ground
    z1,z2,yb=4.6,7.2,GY+.045;L=np.hypot(yb,z2-z1);up=unit((0,z2-z1,-yb));s.PL.append((EXT,26,(7.5,0,z1),(1,0,0),unit((0,yb,z2-z1)),3.36,L,up,CON,[]))
    q=[(0,-GY),(0,0),(z2-z1,-yb),(z2-z1,-GY)]
    for w,x in((1,7.5),(3,10.86)):s.wall(w,3,z1,z2,GY,0,x,q)
    for w,a,b,at in((2,7.34,7.5,4.6),(2,10.86,11.0,4.6),(3,Z0,4.6,11.0),(0,7.34,11.0,Z0)):s.wall(w,3,a,b,GY,0,at)
def breeze(t,o,al,n,m,s=.30,d=.10):   # pierced concrete blocks: a ring in every square, with a bar across
    A=np.linspace(0,2*pi,17);r=s*.41;P=[];F=[];N=[];sq=lambda a:np.array([np.cos(a),np.sin(a)])/max(abs(np.cos(a)),abs(np.sin(a)))*s*.485
    def quad(p,nn):
        k=len(P);P.extend(p);N.extend([nn]*4);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0]);F.extend([[k,k+1,k+2],[k,k+2,k+3]] if v@np.array(nn)>0 else [[k,k+2,k+1],[k,k+3,k+2]])
    w3=(lambda u,y,z:(o[0]+u,o[1]+y,o[2]+z)) if al else (lambda u,y,z:(o[0]+z,o[1]+y,o[2]+u));nz=(lambda q:(0,0,q)) if al else (lambda q:(q,0,0));nr=(lambda a:(-np.cos(a),-np.sin(a),0)) if al else (lambda a:(0,-np.sin(a),-np.cos(a)))
    for i in range(n):
        for j in range(m):
            u,y=(i+.5)*s,(j+.5)*s
            for a,b in zip(A[:-1],A[1:]):
                p,q=(u+r*np.cos(a),y+r*np.sin(a)),(u+r*np.cos(b),y+r*np.sin(b));e,f=sq(a)+[u,y],sq(b)+[u,y]
                for z in(d/2,-d/2):quad([w3(*p,z),w3(*q,z),w3(*f,z),w3(*e,z)],nz(1. if z>0 else -1.))
                quad([w3(*p,-d/2),w3(*q,-d/2),w3(*q,d/2),w3(*p,d/2)],nr((a+b)/2))
            g=(i+j)%2*pi/2+pi/4;c,s_=np.cos(g),np.sin(g);h=.014
            for z in(d*.3,-d*.3):quad([w3(u+c*r-s_*h,y+s_*r+c*h,z),w3(u+c*r+s_*h,y+s_*r-c*h,z),w3(u-c*r+s_*h,y-s_*r-c*h,z),w3(u-c*r-s_*h,y-s_*r+c*h,z)],nz(1. if z>0 else -1.))
    t.m.add('ext',np.array(P,float),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
    L=n*s;H=m*s;f=(lambda w,h,z,u,y:t.B(w,h,z,w3(u,y,0),ry=0 if al else pi/2));f(L+.06,.05,d+.03,L/2,H+.022);[f(.05,H,d+.02,u,H/2) for u in(-.022,L+.022)]
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # thin frames, no fuss
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/1.1))
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.008,.06,hi-lo+.12,.03)
        for q in(lo-.03,hi+.03):bar(w,c,q,at,.012 if q>1 else .03,W+.12,.06,.035 if q>1 else .08)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.052,hi-lo,.036)
    ry=EV+(Z1-Z0)/2*SL;gz=(Z1-Z0)/2+1.25;cz=(Z0+Z1)/2
    for x in(X0-1.05+.03,CX+1.05-.03):t.rakex(cz,gz,ry,SL,x,.20,.05)
    ye=ry-gz*SL
    for z,q in((cz+gz,1),(cz-gz,-1)):B(CX-X0+2.1,.20,.04,((X0+CX)/2,ye-.10,z-q*.02))   # the long eaves
    B(CX-X0+1.7,.18,.12,((X0+CX)/2,ry-.14,cz))
    for x in np.arange(X0+.05,CX+.1,1.52):   # beams that run out under the eaves
        for q in(1,-1):
            a=np.arctan(SL);l=1.22/np.cos(a);z=(Z1 if q>0 else Z0)+q*.60;B(.09,.16,l,(x,EV-.60*SL-.165,z),'walnut',rx=q*a)
    # boards over battens beside the front windows
    for x in np.arange(-5.18,-3.3,.24):bar(2,x,EV/2-.09,Z1,.026,.035,EV-.06,.028)
    for z in np.arange(Z0+.18,Z1,.30):
        h=(gz-1.25-abs(z-cz))*SL
        if h>.06:bar(1,z,EV+h/2,X0,.022,.03,h,.022);bar(3,z,EV+h/2,X1,.022,.03,h,.022)
    bar(1,cz,EV-.005,X0,.025,Z1-Z0+.05,.10,.05)
    # the entry: slab, two thin posts, a screen of breeze blocks
    y=-.07;B(3.6,.14,1.46,(2.7,y-.005,4.47),'ext');[B(.07,2.50,.07,(x,1.25,5.10),'black') for x in(.98,4.42)]
    breeze(t,(3.30,0,5.10),True,3,7);B(3.6,GY+.44,.03,(2.7,-.20,5.185))
    t.steps(1.55,3.10,5.2,1,1)
    # planter under the picture window
    for p in((4.1,.52,.14,(-1.25,GY+.26,4.62)),(4.1,.52,.10,(-1.25,GY+.26,3.80)),(.14,.52,.74,(-3.24,GY+.26,4.20)),(.14,.52,.74,(.74,GY+.26,4.20))):bx(g(EXT,'brickt'),'brickt',*p)
    B(4.0,.03,.72,(-1.25,GY+.44,4.2),'soil')
    # carport: posts, a beam, a screen at the back and along the side
    for z in(4.20,1.45,-1.5,-4.4):B(.10,2.62,.10,(10.90,1.31,z),'black')
    B(.12,.16,8.7,(10.90,2.52,-.1),'walnut');breeze(t,(10.90,0,-4.30),False,9,7);breeze(t,(7.62,0,-4.46),True,10,7);B(3.6,.14,.12,(9.17,2.54,-4.46),'walnut')
    # patio: a step along the edge, and a slatted shade over half of it
    B(11.12,.30,.05,(1.8,-.155,-7.915));[B(.05,.30,3.36,(x,-.155,-6.22)) for x in(-3.76,7.36)];t.steps(-.9,1.5,-7.92,-1,1)
    for x in(2.3,4.75,7.2):B(.10,2.31,.10,(x,1.155,-7.72),'black')
    B(5.3,.16,.09,(4.75,2.38,-7.72),'walnut');[B(.05,.13,2.5,(x,2.40,-6.62),'walnut') for x in np.arange(2.2,7.35,.27)]
    # the chimney, broad and plain
    bx(g(EXT,'brickt'),'brickt',.75,1.5,1.7,(-3.66,3.62,-2.9) if 0 else (-3.70,3.55,-3.35));B(.86,.07,1.8,(-3.70,4.32,-3.35));B(.34,.14,1.1,(-3.70,4.42,-3.35),'black')
    for q in(-1,1):B(.10,.26,.10,(2.67+q*.72,1.95,Z1+.07),'black')
    t.lathe([(0,0),(.105,0),(.105,1.25),(.15,1.31),(.15,1.37),(.02,1.49),(0,1.49)],(-3.05,2.75,2.9),16,'enamel');t.lathe([(0,0),(.20,0),(.115,.10),(0,.10)],(-3.05,2.86,2.9),16,'black')   # the flue of the cone fireplace
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.065,.012,(x+p)/2,.032,.006)
                x=k
    for r,n in((0,5),(1,3),(3,3),(7,3)):   # open beams, on the same lines as those outside
        x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),'walnut');xs=[x for x in np.arange(X0+.05,CX,1.52) if x0+.1<x<x1-.1]
        for x in xs:vic.bx(m,'walnut',.10,.16,z1-z0,(x,2.6-.08,(z0+z1)/2))
