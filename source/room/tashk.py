"""A courtyard house of old Tashkent, late 1800s: plain clay walls to the lane, one carved gate, and everything else turned to a planted court. Timber frame packed with sun-dried brick, a heavy earth roof with a deep cornice, two porches with slim carved columns, painted ceilings, and a light room upstairs over the gate. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from arches import fill
from dome import strut
G,U=0,3.75;H1,H2=3.2,2.7;GY=-.45;WOOD='oak#b39a7e';DK='oak#87705a';GN='trenc';BLOCKS=True
CLY=(.62,.50,.36);BRK=(.62,.44,.30);WHT=(.80,.76,.68);STO=(.58,.50,.40)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-10.4,9.0;CL,CR,CB,CF=-3.56,7.0,-4.26,2.1;AW=3.4;AB=-6.6;FB=4.06;UL=-1.34   # the court, half the width of the family porch, its back wall, the wall behind the guest porch, where the upper floor begins
ROOMS=[R('entry','Entry passage',-1.2,1.2,4.2,ZF_,BRK,pi),R('guest','Guest room',A,-1.34,4.2,ZF_,CLY,.5),R('stair','Stair hall',1.34,B_,4.2,6.0,BRK,-pi/2),R('bathg','Guest bathroom',1.34,3.9,6.14,ZF_,WHT,0),R('mech','Laundry and utility room',4.04,B_,6.14,ZF_,STO,0),
 R('dahliz','Winter porch and dining room',A,-3.7,CB,-.20,CLY,pi/2),R('kitchen','Kitchen',A,-3.7,-.06,FB,BRK,.4),R('khona','Family room',-AW,AW,ZB_,-6.74,CLY,pi),R('main','Main bedroom',A,-3.54,ZB_,-6.74,CLY,.5),R('bathm','Main bathroom',A,-3.54,AB,-4.4,WHT,0),
 R('two','Second bedroom',3.54,B_,ZB_,-6.74,CLY,-.4),R('bathb','Second bathroom',3.54,B_,AB,-4.4,WHT,0),
 R('hallu','Upstairs hall',-1.2,B_,4.2,6.0,CLY,-pi/2,U,H2),R('bolo','Room over the gate',-1.2,3.9,6.14,ZF_,CLY,.4,U,H2),R('bathu','Upstairs bathroom',4.04,B_,6.14,ZF_,WHT,0,U,H2),
 R('front','Step at the gate',-1.7,1.7,9.14,10.2,BRK,.1,G,3.0),R('ayvan','Family porch',-AW,AW,AB,CB,BRK,0,G,3.2),R('court','Court garden',CL,CR,CB,CF,BRK,pi,G,3.3),R('ayvang','Guest porch',CL,CR,CF,FB,BRK,pi,G,3.2),R('back','Back step',-1.8,1.8,-11.7,-10.54,BRK,pi,G,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
COLA=(-3.22,-1.12,1.12,3.22);COLG=(-3.38,-1.35,1.35,3.2,5.0,6.84)   # where the columns of the two porches stand
DOORS=[D_('entry','front',-.75,.75,2.45),D_('entry','guest',5.5,6.45,2.15),D_('entry','stair',5.14,5.94,2.1),D_('entry','ayvang',-.75,.75,2.45),D_('guest','ayvang',-3.25,-2.15,2.3),D_('guest','kitchen',-5.9,-5.0,2.1),D_('stair','bathg',1.6,2.45,2.1),D_('stair','mech',4.8,5.65,2.1),
 D_('kitchen','court',.45,1.40,2.2),D_('dahliz','kitchen',-5.9,-4.8,2.15),D_('dahliz','court',-2.95,-1.55,2.35),D_('khona','ayvan',-.62,.62,2.35),D_('khona','main',-8.1,-7.2,2.1),D_('khona','two',-8.1,-7.2,2.1),D_('main','bathm',-5.7,-4.85,2.1),D_('two','bathb',4.85,5.7,2.1),D_('khona','back',-.5,.5,2.2),
 D_('hallu','bolo',1.7,2.6,2.1),D_('hallu','bathu',5.6,6.45,2.1)]
WIN=[W_('guest',2,-5.75,.75,1.15,2.45),W_('guest',2,-4.17,.75,1.15,2.45),W_('guest',2,-2.59,.75,1.15,2.45),W_('guest',0,-1.72,.52,.75,2.3),W_('stair',0,6.55,.60,.95,2.3),W_('bathg',2,2.62,.70,1.55,2.45),W_('mech',2,5.52,.70,1.55,2.45),
 W_('dahliz',3,-3.62,.90,.45,2.35),W_('dahliz',3,-.82,.90,.45,2.35),W_('kitchen',3,2.95,.90,1.05,2.3),W_('khona',2,-2.05,1.05,.45,2.35),W_('khona',2,2.05,1.05,.45,2.35),W_('khona',0,-2.05,.95,.75,2.3),W_('khona',0,2.05,.95,.75,2.3),W_('main',0,-5.27,1.05,.75,2.3),W_('two',0,5.27,1.05,.75,2.3),
 W_('bathm',3,-5.45,.62,1.55,2.3),W_('bathb',2,5.27,.70,1.45,2.3),*[W_('hallu',0,c,.86,.80,2.2) for c in(-.42,1.02,2.46,3.90,5.34,6.4)],*[W_('bolo',2,c,.74,.50,2.2) for c in(-.62,.36,1.34,2.32,3.30)],W_('bolo',1,7.5,.90,.60,2.2),W_('bathu',2,5.52,.70,1.35,2.2)]
SX0,SX1,SZ0,SZ1=1.75,6.20,4.2,5.06
gapw=lambda cs,o=.12:[(a+o,b-o) for a,b in zip(cs,cs[1:])]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='tashk',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,13],path=[0,0,11],foot=[0,-.7,7.2,10],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('ayvan','court',a,b,2.7) for a,b in gapw(COLA)]+[D_('ayvang','court',a,b,2.7) for a,b in gapw(COLG)],bare=[],sky=[],
 stairs=[dict(a=IX['stair'],b=IX['hallu'],x0=SX0,x1=SX1,z0=SZ0,z1=SZ1,ax=0,s=1,n=20,well=[SX0+.35,SX1,SZ0,SZ1],mt=WOOD,rail=1,frame=WOOD)])
X=7.14;ZB,ZF=-10.54,9.14;RL=H1+.55;RU=U+H2+.52;BW=2.75;EV=.46;TH=.27   # tops of the low and the high roof, the garden wall, how far the cornice stands out, how thick its edge is
RED,GRN,YEL,BLU,CRM,OCH=(.52,.10,.06),(.07,.30,.20),(.80,.56,.14),(.08,.24,.42),(.86,.80,.66),(.62,.36,.12)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(2,3,-X,X,GY,.32,ZF);W(2,0,-X,X,.32,RL,ZF);W(2,0,UL,X,RL,RU,ZF);W(0,3,-X,X,GY,.32,ZB);W(0,0,-X,X,.32,RL,ZB);W(1,0,ZB,ZF,GY,RL,-X)
    for a,b,y in((ZB,CB,RL),(CB,CF,BW),(CF,FB,RL),(FB,ZF,RU)):W(3,0,a,b,GY,y,X)
    W(1,0,FB,ZF,RL-.3,RU,UL);W(0,0,UL,X,RL-.3,RU,FB)
    y0,y1=-.02,H1+.02
    W(2,1,-AW,AW,y0,y1,AB);W(3,1,AB,CB,y0,y1,-AW);W(1,1,AB,CB,y0,y1,AW);W(2,1,AW,CR,y0,y1,CB);W(2,1,CL,-AW,y0,y1,CB);W(3,1,CB,FB,y0,y1,CL);W(0,1,CL,CR,y0,y1,FB);W(1,1,CB,CF,y0,BW,CR);W(1,1,CF,FB,y0,y1,CR)
    # the earth roofs, out to the edge of the cornice
    top=lambda x0,x1,z0,z1,y:s.PL.append((EXT,20,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    top(-X,X,ZB-EV,CB+EV,RL);top(-X,CL+EV,CB+EV,CF-EV,RL);top(-X,X,CF-EV,FB,RL);top(-X,UL,FB,ZF+EV,RL);top(UL-EV,X,FB-EV,ZF+EV,RU)
def pbox(m,w,h,d,c,col,ry=0,rz=0,rx=0,mat='stain'):   # a painted block
    P=np.array([(x,y,z) for x in(-w/2,w/2) for y in(-h/2,h/2) for z in(-d/2,d/2)],float);Q=((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3));V=[];N=[];F=[]
    Rm=np.eye(3)
    if rz:Rm=np.array([[cos(rz),-sin(rz),0],[sin(rz),cos(rz),0],[0,0,1]])@Rm
    if rx:Rm=np.array([[1,0,0],[0,cos(rx),-sin(rx)],[0,sin(rx),cos(rx)]])@Rm
    if ry:Rm=np.array([[cos(ry),0,sin(ry)],[0,1,0],[-sin(ry),0,cos(ry)]])@Rm
    P=P@Rm.T+np.array(c,float);cc=np.array(c,float)
    for q in Q:
        p=P[list(q)];n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);k=len(V)
        if n@(p.mean(0)-cc)<0:n=-n;F+=[[k,k+2,k+1],[k,k+3,k+2]]
        else:F+=[[k,k+1,k+2],[k,k+2,k+3]]
        V+=list(p);N+=[n]*4
    m.add(mat,np.array(V),np.array(F),np.zeros((len(V),2)),col,np.array(N))
def ceil_(gs,gw,x0,x1,z0,z1,y,step=.62,well=None,cols=(RED,GRN,YEL)):   # a painted ceiling: beams the short way, half-round sticks packed side by side on top of them
    al=(x1-x0)>=(z1-z0);L=(x1-x0) if al else (z1-z0);n=max(2,round(L/step));o=x0 if al else z0;a,b=(z0,z1) if al else (x0,x1);q=L/n;hb=.15
    for i in range(n+1):
        u=min(max(o+q*i,o+.045),o+L-.045);w_=.11 if 0<i<n else .09
        for lo,hi in ([(a,b)] if well is None or not(well[0]-.05<(u if al else 0)<well[1]+.05 or not al) else [(max(a,well[3]),b)]):
            if hi-lo<.2:continue
            c=(lo+hi)/2;vic.bx(gw,WOOD,*((w_,hb,hi-lo) if al else (hi-lo,hb,w_)),((u,y-.045-hb/2,c) if al else (c,y-.045-hb/2,u)))
            pbox(gs,*((w_+.004,.022,hi-lo) if al else (hi-lo,.022,w_+.004)),(u,y-.045-hb*.30,c) if al else (c,y-.045-hb*.30,u),CRM);k=max(2,round((hi-lo)/.24))
            for j in range(k):v=lo+(hi-lo)*(j+.5)/k;pbox(gs,*((.055,.004,.055) if al else (.055,.004,.055)),(u,y-.045-hb-.002,v) if al else (v,y-.045-hb-.002,u),(YEL,CRM)[j%2],ry=pi/4)
    V=[];N=[];F=[];C=[];m=max(3,round((b-a)/.085));d=(b-a)/m;ph=np.linspace(pi,2*pi,5)
    for i in range(n):
        u0,u1=o+q*i,o+q*(i+1)
        for j in range(m):
            v=a+d*(j+.5)
            if well and al and well[0]-.02<(u0+u1)/2<well[1]+.02 and v<well[3]+.02:continue
            col=np.array(cols[(j+i)%len(cols)])*(.92+.16*((j*7+i*3)%5)/4)
            for t in range(4):
                k=len(V)
                for uu in(u0,u1):
                    for tt in(t,t+1):p=(v+d*.47*cos(ph[tt]),y+.004+.046*sin(ph[tt]));V.append((uu,p[1],p[0]) if al else (p[0],p[1],uu));nn=(0,sin(ph[tt]),cos(ph[tt])) if al else (cos(ph[tt]),sin(ph[tt]),0);N.append(nn);C.append(col)
                p=[np.array(V[k+z]) for z in range(3)];F+=[[k,k+1,k+3],[k,k+3,k+2]] if np.cross(p[1]-p[0],np.array(V[k+3])-p[0])@np.array(N[k])>0 else [[k,k+3,k+1],[k,k+2,k+3]]
    gs.add('stain',np.array(V),np.array(F),np.zeros((len(V),2)),np.array(C),np.array(N,float))
def pointed(a,b,y1,rise,m=.04):   # the line of a gently pointed arch
    c=(a+b)/2;r=(b-a)/2-m
    def f(u):
        t=min(1,abs(u-c)/r) if r>0 else 1;return y1-m-rise+rise*(max(0,1-t**2.3))**.62
    return f
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;sm=g(EXT,'stain');gw=g(EXT,WOOD)
    pb=lambda w,u,y,at,o,W,h,d,col,**k:pbox(sm,*((W,h,d) if w in(0,2) else (d,h,W)),t.pt(w,u,y,at,o),col,**k)
    def lattice(w,a,b,y0,y1,at,o,p=.13,mat=WOOD,b_=.016):   # a wooden screen: slanting laths both ways and small squares where they cross
        W=b-a;H=y1-y0;n=max(2,round(W/p));q=W/n;k=max(1,round(H/q));r=H/k;P=lambda u,y:np.array(t.pt(w,u,y,at,o),float);N=np.array(((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w],float);M=g(EXT,mat)
        for i in range(-k+1,n):
            j0,j1=max(0,-i),min(k,n-i)
            if j1>j0:strut(M,mat,P(a+q*(i+j0),y0+r*j0),P(a+q*(i+j1),y0+r*j1),N,b_,.022);strut(M,mat,P(b-q*(i+j0),y0+r*j0),P(b-q*(i+j1),y0+r*j1),N,b_,.022)
        for y in(y0,y1):bar(w,(a+b)/2,y,at,o,W+.02,.035,.040,mat)
        for u in(a,b):bar(w,u,(y0+y1)/2,at,o,.035,H,.040,mat)
    def shutter(w,a,b,y0,y1,at,o,rows=3,mat=DK):   # one carved leaf standing open against the wall
        c=(a+b)/2;bar(w,c,(y0+y1)/2,at,o,b-a,y1-y0,.032,mat);h=(y1-y0-.10)/rows
        for j in range(rows):
            y=y0+.05+h*(j+.5);bar(w,c,y,at,o+.021,b-a-.09,h-.06,.012,WOOD);s=min(b-a-.16,h-.14)
            for z in(0,pi/4):bar(w,c,y,at,o+.030,s*.66,s*.66,.010,DK,**dict(rz=z))
    def frieze(w,a,b,y,at,o=.0,h=.20,cols=(GRN,RED)):   # a white plaster band cut with a row of pointed leaves
        bar(w,(a+b)/2,y,at,o+.010,b-a,h,.020,GN);n=max(1,round((b-a)/.21))
        for e in(-1,1):bar(w,(a+b)/2,y+e*(h/2+.018),at,o+.024,b-a,.036,.048,GN)
        for i in range(n):
            u=a+(b-a)*(i+.5)/n
            for z in(0,pi/4):bar(w,u,y,at,o+.024,h*.46,h*.46,.012,GN,**dict(rz=z))
            pb(w,u,y,at,o+.0315,h*.22,h*.22,.004,cols[i%2],**(dict(rz=pi/4) if w in(0,2) else dict(rx=pi/4)))
    def eave(w,a,b,at,y,dp=EV,inn=0,br=.46,mat=DK):   # the deep cornice: the edge of the earth roof on a board, and the ends of the beams under it
        s=1 if w>1 else -1;c=(a+b)/2;L=b-a;bar(w,c,y-TH/2-.004,at,(dp-inn)/2,L,TH,dp+inn,'skin');bar(w,c,y-TH-.022,at,(dp-inn)/2+.012,L+.02,.036,dp+inn,mat);n=max(1,round(L/br))
        for i in range(n):
            u=a+L*(i+.5)/n;bar(w,u,y-TH-.105,at,(dp-.09)/2,.105,.13,dp-.09,WOOD);bar(w,u,y-TH-.20,at,dp*.22,.085,.075,dp*.44,WOOD)
    crt=lambda w,a,b,at:(w==2 and at<CB+.1 and at>AB-.1) or (w==0 and abs(at-FB)<.05) or (w==3 and at<0 and abs(at)<X-.2 and a>AB) or (w==1 and abs(at-AW)<.05)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at,1);street=w==2 and at>ZF-.1;up=lo>U;low=lo<U and lo<.9
        for q in(a+.02,b-.02)+((c,) if W>.6 else ()):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,WOOD)
        for y in(lo+.02,hi-.38,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WOOD)
        lattice(w,a+.03,b-.03,hi-.37,hi-.03,at,-.045,.11)
        for e in(-1,1):bar(w,c+e*(W/2+.045),(lo+hi)/2,at,.012,.09,hi-lo+.02,.05,WOOD)
        bar(w,c,hi+.055,at,.016,W+.24,.11,.06,WOOD);bar(w,c,lo-.035,at,.03,W+.20,.06,.11,WOOD)
        if street and not up:lattice(w,a+.03,b-.03,lo+.04,hi-.40,at,.012,.12)
        if up and w==2 and W>.72:bar(w,c,lo+.30,at,.03,W,.035,.035,WOOD);[bar(w,u,lo+.17,at,.03,.020,.26,.020,WOOD) for u in np.linspace(a+.06,b-.06,6)]
        if crt(w,a,b,at) and not up and hi-lo>1.5:   # leaves folded back beside the low windows on the porches
            for e in(-1,1):
                u=c+e*(W/2+.09+.20)
                if not any(ww==w and abs(p-at)<.05 and a1-.10<u+.2 and b1+.10>u-.2 for ww,a1,b1,l2,h2,p in doors) and not(w==3 and (u-.2<CB+.02 or u+.2>CF+1.9)):shutter(w,u-.18,u+.18,lo,hi,at,.030)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,WOOD)
        for e in(-1,1):bar(w,c+e*(W/2+.055),(lo+hi)/2,at,.014,.11,hi-lo,.05,WOOD)
        bar(w,c,hi+.06,at,.018,W+.26,.12,.06,WOOD)
        if crt(w,a,b,at) or w==2 and at>ZF-.1:
            lattice(w,a+.0,b-.0,hi+.15,hi+.45,at,.022,.13);bar(w,c,hi+.50,at,.022,W+.20,.07,.06,WOOD)
            pb(w,c,hi+.30,at,.004,W+.02,.32,.006,BLU if w!=2 or at<ZF-.1 else GRN)
    # the gate to the lane: a stepped frame of carved wood in a plaster arch
    z=ZF;zz=ZF+.0
    for e in(-1,1):
        bar(2,e*.95,1.30,z,.035,.18,2.60,.07,DK);[bar(2,e*.95,.18+.20*i,z,.075,.095,.095,.012,WOOD,rz=pi/4) for i in range(13)]
        bar(2,e*1.24,1.52,z,.05,.34,3.04,.10,GN);bar(2,e*1.24,1.62,z,.105,.20,2.30,.014,'skin')
        for i in range(9):bar(2,e*1.24,.62+.25*i,z,.115,.14,.14,.012,GN,rz=pi/4);pb(2,e*1.24,.62+.25*i,z,.1225,.055,.055,.004,(GRN,RED)[i%2],rz=pi/4)
    bar(2,0,3.16,z,.05,2.82,.26,.10,GN);frieze(2,-1.36,1.36,3.16,z,.10,.17);bar(2,0,3.0,z,.035,1.90,.06,.07,DK)
    for x in(-1.62,1.62):B(.03,.03,.24,(x,2.34,ZF+.12),'black');B(.16,.03,.16,(x,2.25,ZF+.22),'black');B(.12,.25,.12,(x,2.11,ZF+.22),'brass');B(.16,.03,.16,(x,1.97,ZF+.22),'black')
    # the upper floor toward the lane shows a hint of its timber frame: posts and a belt rail
    for u in(UL+.09,3.97,X-.09):bar(2,u,(RL+RU-TH)/2,ZF,.018,.15,RU-TH-RL,.05,WOOD)
    bar(2,(UL+X)/2,RL+.02,ZF,.03,X-UL,.16,.08,WOOD);bar(2,(UL+X)/2,U+2.42,ZF,.018,X-UL,.10,.05,WOOD);bar(2,(UL+3.97)/2,U+.33,ZF,.018,3.97-UL-.15,.09,.05,WOOD)
    bar(0,(UL+X)/2,U+.62,FB,.018,X-UL,.10,.05,WOOD);bar(0,(UL+X)/2,U+2.40,FB,.018,X-UL,.10,.05,WOOD)
    # the cornices
    eave(2,-X,UL,ZF,RL);eave(0,-X,X,ZB,RL);eave(2,UL-EV,X,ZF,RU);eave(0,UL-EV,X,FB,RU);eave(1,FB,ZF,UL,RU)
    eave(2,CL+EV,X-.14,CB,RL,inn=.22);eave(3,CB+EV,CF-EV,CL,RL);eave(0,CL+EV,X-.14,CF,RL,inn=.22)
    bar(2,0,.335,ZF,.012,2*X,.05,.03,'stonef');bar(0,0,.335,ZB,.012,2*X,.05,.03,'stonef')
    B(.30,.10,CF-CB-2*EV,(X-.07,BW+.04,(CB+CF)/2),'skin');B(.20,.06,CF-CB-2*EV,(X-.07,BW+.11,(CB+CF)/2),'skin')
    # the porches: stone bases, slim carved columns, a bracket on each and a painted beam
    PR=[(0,0),(.085,0),(.092,.03),(.070,.07),(.060,.10),(.105,.19),(.128,.30),(.118,.42),(.080,.52),(.062,.56),(.078,.585),(.078,.61),(.062,.635),(.092,.72),(.090,1.00),(.074,1.72),(.060,2.16),(.075,2.18),(.075,2.21),(.056,2.24),(0,2.24)]
    def colu(x,z,al):
        t.lathe([(0,0),(.17,0),(.17,.06),(.125,.10),(.115,.19),(.14,.23),(.14,.27),(0,.27)],(x,0,z),12,'stonef');t.lathe([(r,.26+y) for r,y in PR],(x,0,z),14,WOOD)
        for i in range(10):q=2*pi*i/10;strut(gw,DK,np.array((x+.121*cos(q),.50,z+.121*sin(q))),np.array((x+.121*cos(q+.35),.72,z+.121*sin(q+.35))),np.array((cos(q),0,sin(q))),.020,.022)
        for j,(L,h) in enumerate(((.42,.07),(.68,.07),(.96,.08))):B(*((L,h,.15) if al else (.15,h,L)),(x,2.525+.07*j,z),(DK,WOOD,DK)[j])
    for cs,zc in((COLA,CB-.10),(COLG,CF+.10)):
        for x in cs:colu(x,zc,True)
        a,b=cs[0]-.2,cs[-1]+.2;x0,x1=(-AW,AW) if zc<0 else (CL,CR);c=(x0+x1)/2;L=x1-x0;B(L,.20,.17,(c,2.80,zc),WOOD);w=2 if zc<0 else 0;f=zc+(.085 if zc<0 else -.085)
        n=round(L/.30)
        for i in range(n):
            u=x0+L*(i+.5)/n;pbox(sm,.15,.15,.008,(u,2.80,f),(RED,GRN)[i%2],rz=pi/4);pbox(sm,.075,.075,.012,(u,2.80,f),YEL,rz=pi/4)
        for y in(2.705,2.895):pbox(sm,L,.018,.010,(c,y,f),CRM)
        for a_,b_ in zip(cs,cs[1:]):   # a pointed wooden arch, pierced, between the brackets
            fill(gw,WOOD,True,zc+.025,zc-.025,a_+.07,b_-.07,2.70,pointed(a_+.07,b_-.07,2.70,.30,.015),17)
    B(2*AW,.30,.12,(0,3.04,CB-.10),WOOD);B(CR-CL,.30,.12,((CL+CR)/2,3.04,CF+.10),WOOD)
    ceil_(sm,gw,-AW,AW,AB,CB-.02,H1+.02);ceil_(sm,gw,CL,CR,CF+.02,FB,H1+.02)
    # white plaster bands on the walls of the porches and round the court
    for w,a,b,at in((2,-AW,AW,AB),(3,AB,CB-.2,-AW),(1,AB,CB-.2,AW),(0,CL,CR,FB)):frieze(w,a,b,2.98,at,0,.18)
    frieze(3,CF+.2,FB,2.98,CL,0,.18);frieze(1,CF+.2,FB,2.98,CR,0,.18)
    for w,at,a,b in((2,AB,-AW,AW),(3,-AW,AB,CB),(1,AW,AB,CB),(2,CB,AW,CR),(3,CL,CB,FB),(0,FB,CL,CR),(1,CR,CB,FB)):   # a line of fired brick along the foot of the walls, cut at the doors
        cut=sorted((a1-.11,b1+.11) for ww,a1,b1,lo,hi,p in doors if ww==w and abs(p-at)<.03 and lo<.1);u=a
        for p,q in cut+[(b,b)]:
            if p-u>.03 and p>=a:bar(w,(u+min(p,b))/2,.10,at,.012,min(p,b)-u,.22,.024,'brick');bar(w,(u+min(p,b))/2,.222,at,.018,min(p,b)-u,.03,.036,'stonef')
            u=max(u,q)
    # the painted plaster panels either side of the family room door
    for e in(-1,1):
        u=e*2.98 if 0 else e*1.07
        for i in range(0):pass
    # the water channel through the court, with a small square basin
    CX=.55;yw=-.0
    def pool(x0,x1,z0,z1):V=np.array([(x0,.045,z0),(x1,.045,z0),(x1,.045,z1),(x0,.045,z1)],float);sm.add('stain',V,np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),(.10,.27,.27),np.tile((0,1.,0),(4,1)))
    zc=-1.1;x0,x1=.0,1.9;pool(x0,x1,zc-.75,zc+.75)
    for a_,b_,c_,d_ in((x0-.16,x1+.16,zc-.91,zc-.75),(x0-.16,x1+.16,zc+.75,zc+.91),(x0-.16,x0,zc-.75,zc-.17),(x0-.16,x0,zc+.17,zc+.75),(x1,x1+.16,zc-.75,zc-.17),(x1,x1+.16,zc+.17,zc+.75)):B(b_-a_,.12,d_-c_,((a_+b_)/2,.06,(c_+d_)/2),'stonef')
    for a_,b_ in((CL+.02,x0),(x1,CR-.02)):
        pool(a_,b_,zc-.13,zc+.13)
        for e in(-1,1):B(b_-a_-(.16),.085,.09,((a_+b_)/2+(-.08 if a_<0 else .08),.0425,zc+e*.175),'brick')
    # steps
    B(3.4,.40,1.06,(0,-.02-.20,9.14+.53),'brick');t.steps(-1.2,1.2,10.2,1,2,'brick');B(3.6,.40,1.16,(0,-.02-.20,-10.54-.58),'brick');t.steps(-1.0,1.0,-11.7,-1,2,'brick')
    # wooden spouts that throw rain clear of the walls
    for w,u,at,y in((0,-4.2,ZB,RL),(0,4.2,ZB,RL),(2,-6.4,ZF,RL),(2,6.3,ZF,RU),(2,-.9,ZF,RU)):bar(w,u,y-.05,at,EV+.12,.13,.05,.62,DK);[bar(w,u+e*.055,y-.01,at,EV+.12,.022,.07,.62,DK) for e in(-1,1)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];fine=n in('guest','khona','dahliz','bolo','main','two')
        if n in('bathg','mech','bathm','bathb','bathu','kitchen','stair','entry','hallu'):
            for w in range(4):al=w in(0,2);put(r,w,(x1-x0) if al else (z1-z0),.06,.030,(x0+x1)/2 if al else (z0+z1)/2,h-.03,.015)
            if n not in('entry','kitchen'):continue
        if fine:   # a cornice of cut plaster in three steps
            for w in range(4):
                al=w in(0,2);L=(x1-x0) if al else (z1-z0);c=(x0+x1)/2 if al else (z0+z1)/2;b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;pt=lambda u,yy,o:(u,y+yy,b+s*o) if al else (b+s*o,y+yy,u);yt=h-.205
                for hh,dd,o in((.045,.055,0),(.15,.020,.10),(.035,.045,.20)):put(r,w,L,hh,dd,c,yt-o,dd/2)
                k=max(3,round(L/.20));m=g((r,w),'white');sm=g((r,w),'stain')
                for i in range(k):
                    u=c-L/2+L*(i+.5)/k
                    for z in(0,pi/4):vic.bx(m,'white',*((.085,.085,.012) if al else (.012,.085,.085)),pt(u,yt-.10,.026),**(dict(rz=z) if al else dict(rx=z)))
                    pbox(sm,*((.038,.038,.004) if al else (.004,.038,.038)),pt(u,yt-.10,.034),(GRN,RED,BLU)[i%3] if n!='main' else (BLU,GRN)[i%2],**(dict(rz=pi/4) if al else dict(rx=pi/4)))
        cols=dict(guest=(RED,GRN,YEL),khona=(GRN,RED,YEL),dahliz=(BLU,CRM,OCH),bolo=(GRN,YEL,CRM),main=(BLU,CRM,GRN),two=(OCH,CRM,GRN),entry=(OCH,CRM),kitchen=(CRM,OCH))[n]
        ceil_(g((r,4),'stain'),g((r,4),WOOD),x0,x1,z0,z1,y+h,.60,None,cols)
REG=dict(n='Tashkent courtyard house',model='Tashkent courtyard house',style='Old Tashkent',look=10,after='himal',heat='AC',tp="[('bt_wood',None)]",ent=['entry',0,8.2,0],
 note='From the lane you see little more than clay walls and one carved gate. The house turns to its court: a guest porch on one side, the family porch on the other, a water channel and fruit trees between them. Ceilings are painted, and rooms keep their things in niches instead of cupboards.',
 hs=dict(sky='sky2',yr=1890,sz='Large',d='A family house from the old town of Tashkent, Uzbekistan, turned away from the lane and built round a garden court with a water channel. Two porches on slim carved columns face each other, ceilings are painted in red, green and gold, walls hold rows of arched niches, and one light room sits upstairs over the gate.'),
 lot="""n='Tashkent courtyard house',D=20.6,gy=.45,dx=9.9,px=0,front=(0,11.2),drive=(-1.5,1.4),ground='sand',yard='tashk',lab=11.4,letter='mterra',
  body=[(-7.14,7.14,-10.9,9.5)],flat=[(-1.7,1.7,9.48,10.56),(-1.8,1.8,-12.06,-10.88)],step=[(-1.2,1.2,10.54,11.14,-.02,-.45),(-1.0,1.0,-12.66,-12.04,-.45,-.02)],low=[],
  path=[(0,12.0),(0,10.9)],back=[],wstep=[(-1.3,1.3,10.5,11.2)],edge=[(-7.16,7.16,-10.92,9.52),(-1.75,1.75,9.48,10.6),(-1.85,1.85,-12.1,-10.88)],
  lamps=[(-1.62,9.8,2.1,.6),(1.62,9.8,2.1,.6)],park=[]""",
 yard="('binga',7.6,-7.6,P/2),('binre',7.6,-6.8,P/2),('binco',7.6,-6.0,P/2),('gmetr',7.3,-2.0,P/2),('acout',5.6,-11.6,P)")
