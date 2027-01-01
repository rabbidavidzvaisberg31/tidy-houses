"""A teak house of the river plain of central Thailand, lived in today: small houses on posts round an open terrace, each under its own steep tiled roof with curved boards along the gables. Rooms, veranda and terrace step down one from the next; underneath is a shady floor of its own. Our own design in the manner of the region; nothing in it belongs to a shrine or a palace."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot
from ext import *
from dome import strut
import vault
TEK=(.46,.27,.16);DCK=(.42,.30,.21);TIL=(.62,.60,.54);CON=(.55,.54,.51);WOOD='oak#7a4729'
TK,TD,TP,RTL='oak#7a4729','oak#4e2c1a','oak#8a5533','terra#a8482c'   # frames, dark boards, panels, ridge tiles
G,V,T,GY=0,-.17,-.34,-2.75;SL=1.35
A,B_=-4.9,4.9;ZA0,ZA1=-7.4,-3.8;CX0,CX1=5.04,8.5   # the big house at the back; the two at its sides stand between CX0 and CX1, left and right
HA,HC=3.02,2.72;PA=HA+SL*1.8;PC=HC+SL*1.73;ZM=-5.6;XM=6.77   # wall heights inside, heights under the ridge, where the ridges run
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.6:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
ROOMS=[R('ver','Veranda',A,B_,-3.66,-1.70,TEK,0,V,2.5),R('main','Main bedroom',A,-.06,ZA0,ZA1,TEK,.4,G,PA),R('living','Book and music room',.06,B_,ZA0,ZA1,TEK,-.4,G,PA),
 R('kitchen','Kitchen',-CX1,-CX0,-5.0,-1.7,TEK,.3,G,PC),R('bath','Bathroom',-CX1,-CX0,ZA0,-5.12,TIL,.3,G,PC),R('bathb','Guest bathroom',CX0,CX1,ZA0,-5.5,TIL,-.3,G,PC),R('three','Kites bedroom',CX0,CX1,-5.38,-1.7,TEK,-.3,G,PC),R('two','Orchid bedroom',CX0,CX1,.20,4.6,TEK,-.3,G,PC),
 R('mech','Pump and laundry room',-8.3,-5.1,-7.2,-4.0,CON,.3,GY,2.18),
 R('chan','Open terrace',-4.5,2.96,-1.56,4.6,DCK,0,T,2.6),R('verb','Side veranda',3.10,B_,-1.56,4.6,TEK,0,V,2.5),R('sala','Sitting pavilion',-8.5,-4.64,.40,4.6,TEK,0,V,2.6),R('jar','Water-jar deck',-8.5,-4.64,-1.56,.26,DCK,.3,T,2.6),
 R('under','Under the house',-4.96,8.5,-7.3,4.5,CON,0,GY,2.20),R('undw','Under the kitchen',-8.5,-5.10,-3.86,4.5,CON,0,GY,2.20)]
OUTS=('ver','chan','verb','sala','jar','under','undw')
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=0;D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi,n=2:(IX[r],w,c-b/2,c+b/2,lo,hi,n)
DOORS=[D_('main','ver',-2.95,-2.0,2.10),D_('living','ver',1.6,3.3,2.20),D_('kitchen','ver',-3.15,-2.25,2.10),D_('three','ver',-3.10,-2.20,2.10),D_('kitchen','jar',-7.25,-6.35,2.10),
 D_('main','bath',-7.05,-6.20,2.05),D_('living','bathb',-7.05,-6.20,2.05),D_('three','bathb',7.25,8.10,2.05),D_('two','verb',1.95,2.90,2.10),D_('mech','undw',-7.2,-6.3,2.0)]
WIN=[W_('main',2,-4.05,.95,.62,2.10),W_('main',2,-.95,.95,.62,2.10),W_('main',0,-3.55,.95,.62,2.10),W_('main',0,-1.25,.95,.62,2.10),W_('living',0,1.25,.95,.62,2.10),W_('living',0,3.55,.95,.62,2.10),W_('living',2,4.25,.8,.62,2.10),
 W_('kitchen',1,-3.9,1.5,1.10,2.10,3),W_('kitchen',2,-5.75,.75,1.10,2.10,1),W_('bath',1,-6.2,.7,1.45,2.10,1),W_('bath',0,-6.8,.7,1.45,2.10,1),W_('bathb',0,6.8,.7,1.45,2.10,1),W_('bathb',3,-6.4,.7,1.45,2.10,1),
 W_('three',3,-4.4,.9,.62,2.10),W_('three',3,-2.7,.9,.62,2.10),W_('three',2,6.77,1.4,.62,2.10,3),W_('two',3,1.5,.9,.62,2.10),W_('two',3,3.4,.9,.62,2.10),W_('two',2,6.77,1.4,.62,2.10,3),W_('two',0,6.77,1.0,.62,2.10),W_('two',1,3.9,.8,.62,2.10),
 W_('mech',1,-5.6,1.0,1.35,1.90)]
pz=lambda z0,h,hw:[(0.,SL,h-SL*z0),(0.,-SL,h+SL*z0)];px=lambda x0,h,hw:[(SL,0.,h-SL*x0),(-SL,0.,h+SL*x0)]
PLAN=dict(H=2.6,tx=.085,u0=.73,hdri='je_gray_park',style='thai',rail=TK,midrail=False,ground=1,gy=GY,lot=[0,0,11,11],path=[-.9,0,10],foot=[0,-1.4,9,7],clip=99.,cliptop=.02,rooms=ROOMS,win=WIN,doors=DOORS,out={IX[k]:(5,) for k in OUTS},bare=[],sky=[],stairs=[],
 way=[D_('ver','chan',-4.45,2.90,2.45),D_('ver','verb',3.15,4.85,2.45),D_('chan','verb',-1.5,4.5,2.45),D_('chan','sala',.46,4.5,2.45),D_('chan','jar',-1.5,.20,2.45),D_('jar','sala',-8.35,-4.80,2.45),D_('under','undw',-3.8,4.4,2.18)],
 vault={IX[k]:dict(p=v) for k,v in dict(main=pz(ZM,PA,0),living=pz(ZM,PA,0),kitchen=px(-XM,PC,0),bath=px(-XM,PC,0),bathb=px(XM,PC,0),three=px(XM,PC,0),two=px(XM,PC,0)).items()})
# ---- outside: wall planes, the three pitches of a roof (steepest at the top, easy at the eaves)
XO,XI=8.64,4.97;ZB,ZF=-7.54,-3.66;ZC,ZD,ZE=-1.56,.06,4.74;EA,EC=3.30,3.00;OV=.66
def prof(hw,ev):   # half of a roof seen from the gable: (distance from the ridge, height)
    ry=ev+SL*hw;m=hw*.52;return [(0,ry),(m,ry-m*1.56),(hw,ev),(hw+OV*.5,ev-OV*.5*.92),(hw+OV,ev-OV*.5*.92-OV*.5*.62)]
def roof(s,al,c,a,b,hw,ev,cut=()):   # al: the ridge runs along x; c its place, from a to b; cut: (side, reach) where another house stands close
    P=prof(hw,ev)
    for q in(-1,1):
        mx=dict(cut).get(q,9)
        for (d0,y0),(d1,y1) in zip(P,P[1:]):
            if d0>=mx-1e-6:continue
            n=hypot(d1-d0,y1-y0)
            if al:s.slope((a,y0,c+q*d0),(1,0,0),b-a,(0,y1-y0,q*(d1-d0)),n,(0,d1-d0,q*(y0-y1)))
            else:s.slope((c+q*d0,y0,a),(0,0,1),b-a,(q*(d1-d0),y1-y0,0),n,(q*(y0-y1),d1-d0,0))
def gable(s,w,c,hw,ev,at,mat=0):
    P=prof(hw,ev)[:3];H=P[0][1]-ev;s.wall(w,mat,c-hw,c+hw,ev,ev+H,at,[(hw-P[2][0],H),(hw+P[2][0],H),(hw+P[1][0],ev+H-P[1][1]),(hw,0),(hw-P[1][0],ev+H-P[1][1])])
ROOFS=[(1,ZM,-5.34,5.34,1.94,EA,()),(0,-XM,ZB-.42,ZC+.28,1.87,EC,((1,1.87),)),(0,XM,ZB-.42,ZC+.28,1.87,EC,((-1,1.87),)),(0,XM,ZD-.42,ZE+.42,1.87,EC,()),(0,-6.57,.10,ZE+.42,2.02,2.30,())]
LEAN=[(1,ZF,A-.05,B_+.05,2.72,2.34,.24,1),(0,CX0-.14,ZC-.55,ZE+.10,2.62,2.02,.24,-1)]   # veranda roofs against a wall: along x?, the wall, from, to, height, depth, slope, which way
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.46
    W(0,0,-XI,XI,b,EA,ZB);W(2,0,-XI,XI,b,EA,ZF);[W(w,0,ZB,ZF,EC-.25,EA,at) for w,at in((1,-XI),(3,XI))]
    for q,w in((-1,1),(1,3)):
        W(w,0,ZB,ZC,b,EC,q*XO);W(4-w,0,ZF,ZC,b,EC,q*(CX0-.14));lo,hi=sorted((q*(CX0-.14),q*XO));W(0,0,lo,hi,b,EC,ZB);W(2,0,lo,hi,b,EC,ZC)
    W(3,0,ZD,ZE,b,EC,XO);W(1,0,ZD,ZE,b,EC,CX0-.14);W(0,0,CX0-.14,XO,b,EC,ZD);W(2,0,CX0-.14,XO,b,EC,ZE)
    for w,a_,b_,at in((0,-8.44,-4.96,-7.34),(2,-8.44,-4.96,-3.86),(1,-7.34,-3.86,-8.44),(3,-7.34,-3.86,-4.96)):W(w,1,a_,b_,GY,-.46,at)
    for R_ in ROOFS:roof(s,*R_)
    gable(s,1,ZM,1.94,EA,-XI);gable(s,3,ZM,1.94,EA,XI)
    for c,z0,z1 in((-XM,ZB,ZC),(XM,ZB,ZC),(XM,ZD,ZE)):gable(s,0,c,1.87,EC,z0);gable(s,2,c,1.87,EC,z1)
    for al,at,a,c,y,d,sl,q in LEAN:
        n=hypot(d,d*sl)
        if al:s.slope((a,y,at),(1,0,0),c-a,(0,-d*sl,q*d),n,(0,1,q*sl))
        else:s.slope((at,y,a),(0,0,1),c-a,(q*d,-d*sl,0),n,(q*sl,1,0))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;S_=lambda p,q,w,h,m=TK,up=(0,1.,0):strut(g(EXT,m),m,np.array(p,float),np.array(q,float),up,w,h)
    cy=lambda x,z,y0,y1,r,m=TK,r2=None,n=14:t.lathe([(0,0),(r,0),(r2 or r,y1-y0),(0,y1-y0)],(x,y0,z),n,m)
    H_=[(w,a,b,lo,hi,at) for w,a,b,lo,hi,at in [*wins,*doors]]
    # ---- walls of boards in frames: tall narrow fields between posts, and broad ones below the sills
    def frame(w,a,b,at,top,bot=-.02):
        hs=[q for q in H_ if q[0]==w and abs(q[5]-at)<.2 and q[1]<b and q[2]>a and q[4]>-.3]
        def free(p,q,y0,y1):   # the pieces of a strip that no window or door stands in
            L=[(p,q)]
            for _,c,d,lo,hi,_a in hs:
                if lo-.10<y1 and hi+.10>y0:L=[(u,v) for s0,s1 in L for u,v in((s0,min(s1,c-.09)),(max(s0,d+.09),s1)) if v-u>.05]
            return L
        for y,h,d in((-.13,.26,.075),(.60,.07,.045),(1.42,.05,.035),(2.20,.07,.045),(top-.06,.13,.055)):
            for u,v in free(a,b,y-h/2,y+h/2):bar(w,(u+v)/2,y,at,d/2,v-u,h,d,TK)
        n=max(2,round((b-a)/.42))
        for i in range(1,n):
            u=a+(b-a)*i/n
            for y0,y1,k in((.0,.58,2),(.62,1.40,1),(1.44,2.18,1),(2.23,top-.12,2)):
                if i%k or y1-y0<.1:continue
                if free(u-.02,u+.02,y0,y1)==[(u-.02,u+.02)]:bar(w,u,(y0+y1)/2,at,.016,.042,y1-y0,.032,TK)
    for w,a,b,at,top in((0,-XI,XI,ZB,EA),(2,-XI,XI,ZF,2.66),(1,ZB,ZC,-XO,EC),(3,ZB,ZC,XO,EC),(0,-XO,-XI,ZB,EC),(0,XI,XO,ZB,EC),(2,-XO,-XI,ZC,EC),(2,XI,XO,ZC,EC),(3,ZF,ZC,-(CX0-.14),2.70),(1,ZF,ZC,CX0-.14,2.70),(3,ZD,ZE,XO,EC),(1,ZD,ZE,CX0-.14,2.54),(0,CX0-.14,XO,ZD,EC),(2,CX0-.14,XO,ZE,EC)):frame(w,a,b,at,top)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;low=lo<-.3;t.sash(glass,w,a,b,lo,hi,at);n=2 if W>.7 else 1
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.066,.055,hi-lo,.036,TK)
        for q in(a-.05,b+.05):bar(w,q,m,at,.035,.10,hi-lo+.10,.07,TK if not low else 'concr')
        bar(w,c,hi+.07,at,.04,W+.34,.12,.085,TK);bar(w,c,lo-.06,at,.06,W+.30,.10,.13,TK)
        if low or lo>1.2:continue
        for i in range(round(W/.14)):bar(w,a+W*(i+.5)/round(W/.14),lo+.16,at,-.02,.05,.30,.022,TK)   # a little screen of slats across the foot of the window
        bar(w,c,lo+.33,at,-.02,W,.04,.03,TK)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;m='concr' if lo<-.6 else TK
        for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.035,.14,hi-lo+.02,.08,m)
        bar(w,c,hi+.09,at,.045,b-a+.44,.17,.10,m)
        if lo>-.6:bar(w,c,-.03,at,.01,b-a+.26,.10,.20,TK)
    # ---- the gables: a border, fields between upright laths; over the kitchen open rays that let the smoke out
    def gab(w,c,hw,ev,at,sun=False):
        P=prof(hw,ev)[:3];top=lambda u:np.interp(abs(u),[p[0] for p in P],[p[1] for p in P]);bar(w,c,ev+.03,at,.045,2*hw+.10,.15,.10,TK)
        for q in(-1,1):
            for (d0,y0),(d1,y1) in zip(P,P[1:]):S_(t.pt(w,c+q*d0,y0-.10,at,.03),t.pt(w,c+q*d1,y1-.10,at,.03),.06,.14)
        if sun:
            n=13
            for i in range(n):
                v=pi*(i+.5)/n;r=.34
                while ev+.12+r*sin(v)<top(r*cos(v))-.16 and r<3:r+=.02
                S_(t.pt(w,c+.30*cos(v),ev+.12+.30*sin(v),at,.03),t.pt(w,c+r*cos(v),ev+.12+r*sin(v),at,.03),.05,.045,TK,(0,0,1.) if w in(0,2) else (1.,0,0))
            for i in range(10):S_(t.pt(w,c+.30*cos(pi*i/10),ev+.11+.30*sin(pi*i/10),at,.04),t.pt(w,c+.30*cos(pi*(i+1)/10),ev+.11+.30*sin(pi*(i+1)/10),at,.04),.05,.06)
            B(*((.56,.28,.02) if w in(0,2) else (.02,.28,.56)),t.pt(w,c,ev+.22,at,.015),TD)
        else:
            k=round(2*hw/.36)
            for i in range(1,k):
                u=-hw+2*hw*i/k;h=top(u)-.14-ev
                if h>.15:bar(w,c+u,ev+.08+h/2-.04,at,.018,.045,h-.06,.034,TK)
            for y in(.95,1.75):
                u=np.interp(-(ev+y),[-p[1] for p in P],[p[0] for p in P])-.06;bar(w,c,ev+y,at,.022,2*u,.07,.042,TK)
    for w,at in((1,-XI),(3,XI)):gab(w,ZM,1.94,EA,at)
    for c,z0,z1,sun in((-XM,ZB,ZC,True),(XM,ZB,ZC,False),(XM,ZD,ZE,False)):gab(0,c,1.87,EC,z0,sun);gab(2,c,1.87,EC,z1,sun)
    # ---- curved boards along the edge of every roof, ending low down in a plain fish tail, and a pointed board at the peak
    def board(al,c,at,o,hw,ev,cut=()):   # al: the gable faces along x
        P=prof(hw,ev);d=np.linspace(0,hw+OV+.02,15);y=np.interp(d,[p[0] for p in P],[p[1] for p in P]);y=y-.05*np.sin(pi*d/d[-1]);pt=(lambda u,y_,k=0:(at+k,y_,c+u)) if al else (lambda u,y_,k=0:(c+u,y_,at+k));up=(1.,0,0) if al else (0,0,1.)
        for q in(-1,1):
            mx=dict(cut).get(q,9)
            L=[(u,v) for u,v in zip(d,y) if u<mx+.1]
            for (u0,y0),(u1,y1) in zip(L,L[1:]):S_(pt(q*u0,y0-.02),pt(q*(u1+.012),y1-.02-.012),.24,.045,TK,up)
            if mx>8:
                e,f=L[-1];[S_(pt(q*(e+.10*i),f-.02+h0),pt(q*(e+.10*(i+1)+.01),f-.02+h1),w_,.045,TK,up) for i,h0,h1,w_ in((0,0,-.01,.25),(1,-.01,.03,.22),(2,.03,.11,.17),(3,.11,.24,.09))];S_(pt(q*(e+.12),f-.08),pt(q*(e+.30),f-.16),.09,.044,TK,up)
        r=y[0];[S_(pt(0,r+h0),pt(0,r+h1),w_,.05,TK,up) for h0,h1,w_ in((-.12,.16,.20),(.15,.34,.12),(.33,.52,.055))]
    board(True,ZM,-5.36,0,1.94,EA);board(True,ZM,5.36,0,1.94,EA)
    for c,z0,z1,cut in((-XM,ZB-.44,ZC+.30,((1,1.87),)),(XM,ZB-.44,ZC+.30,((-1,1.87),)),(XM,ZD-.44,ZE+.44,())):board(False,c,z0,0,1.87,EC,cut);board(False,c,z1,0,1.87,EC,cut)
    board(False,-6.57,.08,0,2.02,2.30);board(False,-6.57,ZE+.44,0,2.02,2.30)
    # ridge caps, rows of tile ends, gutters where two roofs meet
    for al,c,a,b,hw,ev,cut in ROOFS:
        ry=ev+SL*hw
        for o,w_ in((0,.26),(.035,.16)):B(*((b-a-.02,.06,w_) if al else (w_,.06,b-a-.02)),((a+b)/2,ry+.012+o,c) if al else (c,ry+.012+o,(a+b)/2),RTL)
        P=prof(hw,ev)
        for q in(-1,1):
            if dict(cut).get(q):continue
            e,y=P[-1];B(*((b-a-.06,.10,.03) if al else (.03,.10,b-a-.06)),((a+b)/2,y-.055,c+q*(e-.03)) if al else (c+q*(e-.03),y-.055,(a+b)/2),TK)
    for q in(-1,1):
        B(.20,.03,ZF-ZB+.9,(q*(XI+.03),EC+.01,(ZF+ZB)/2+.30),'copper');[B(.02,.10,ZF-ZB+.9,(q*(XI+.03+k*.10),EC+.05,(ZF+ZB)/2+.30),'copper') for k in(-1,1)]
    # ---- veranda roofs: rafters, a beam, posts
    for al,at,a,c,y,d,sl,q in LEAN:
        n=round((c-a)/.62);L=d-.03
        for i in range(n+1):
            u=a+.05+(c-a-.10)*i/n;p0,p1=((u,y-.085,at+q*.02),(u,y-L*sl-.085,at+q*L)) if al else ((at+q*.02,y-.085,u),(at+q*L,y-L*sl-.085,u));S_(p0,p1,.055,.10)
        m=g(EXT,TP);dy=.030;Q=[(a,y-dy,at),(c,y-dy,at),(c,y-L*sl-dy,at+q*L),(a,y-L*sl-dy,at+q*L)] if al else [(at,y-dy,a),(at,y-dy,c),(at+q*L,y-L*sl-dy,c),(at+q*L,y-L*sl-dy,a)]
        Q=np.array(Q,float);nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);nn/=np.linalg.norm(nn);F=np.array([(0,1,2),(0,2,3)]);F=F if nn[1]<0 else F[:,::-1];nn=nn if nn[1]<0 else -nn;m.add(TP,Q,F,Q[:,[0,2]],(1,1,1),np.tile(nn,(4,1)))
        B(*((c-a,.12,.03) if al else (.03,.12,c-a)),((a+c)/2,y-d*sl-.03,at+q*(d-.01)) if al else (at+q*(d-.01),y-d*sl-.03,(a+c)/2),TK)
    yb=lambda al,o:(2.72-.24*o if al else 2.62-.24*o)-.14
    PV_=[(x,-1.80) for x in(-4.80,-2.45,0,2.45)];PB_=[(3.14,z) for z in(-1.62,.40,2.5,4.62)]
    for x,z in PV_:cy(x,z,V-.05,yb(1,1.86)-.10,.075)
    for x,z in PB_:cy(x,z,V-.05,yb(0,1.76)-.10,.075)
    B(7.5,.14,.10,(-1.15,yb(1,1.86)-.08,-1.80),TK);B(.10,.14,6.5,(3.14,yb(0,1.76)-.08,1.5),TK);cy(4.80,4.62,V-.05,2.10,.075)
    # ---- the sitting pavilion: round posts, beams, open gables with a fan of laths
    for x in(-8.44,-4.70):
        for z in(.46,2.5,4.62):cy(x,z,V-.05,2.20,.085)
        B(.11,.16,4.5,(x,2.24,2.55),TK)
    for z in(.46,2.5,4.62):B(3.9,.16,.11,(-6.57,2.25,z),TK);B(.09,2.3,.09,(-6.57,3.45,z),TK);[S_((-6.57+q*1.0,2.30,z),(-6.57+q*.05,3.9,z),.06,.07) for q in(-1,1)]
    for z in(.40,ZE-.04):
        P=prof(2.02,2.30)[:3]
        for i in range(1,12):
            u=-2.02+4.04*i/12;h=np.interp(abs(u),[p[0] for p in P],[p[1] for p in P])-2.45
            if h>.1:B(.045,h,.03,(-6.57+u,2.34+h/2,z),TK)
    for q in(-1,1):   # boards on the slopes, seen from below
        P=prof(2.02,2.30);m=g(EXT,TP)
        for (d0,y0),(d1,y1) in zip(P,P[1:]):
            Q=np.array([(-6.57+q*d0,y0-.035,.14),(-6.57+q*d0,y0-.035,ZE+.38),(-6.57+q*d1,y1-.035,ZE+.38),(-6.57+q*d1,y1-.035,.14)]);nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);nn/=np.linalg.norm(nn);F=np.array([(0,1,2),(0,2,3)]);F=F if nn[1]<0 else F[:,::-1];nn=nn if nn[1]<0 else -nn;m.add(TP,Q,F,Q[:,[2,1]],(1,1,1),np.tile(nn,(4,1)))
    for al,c,a_,b_,hw,ev,cut in ROOFS[:4]:   # the undersides of the other roofs, boarded
        P=prof(hw,ev);m=g(EXT,TP)
        for q in(-1,1):
            for (d0,y0),(d1,y1) in zip(P,P[1:]):
                if d0>=dict(cut).get(q,9)-1e-6:continue
                f=(lambda u,d,y:(u,y-.035,c+q*d)) if al else (lambda u,d,y:(c+q*d,y-.035,u));Q=np.array([f(a_+.02,d0,y0),f(b_-.02,d0,y0),f(b_-.02,d1,y1),f(a_+.02,d1,y1)]);nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);nn/=np.linalg.norm(nn);F=np.array([(0,1,2),(0,2,3)]);F=F if nn[1]<0 else F[:,::-1];nn=nn if nn[1]<0 else -nn;m.add(TP,Q,F,Q[:,[0,1]] if al else Q[:,[2,1]],(1,1,1),np.tile(nn,(4,1)))
    # ---- floors: edges, joists, boards seen from below, and the round posts that carry it all
    def deck(x0,x1,z0,z1,y):
        B(x1-x0,.05,z1-z0,((x0+x1)/2,y-.030,(z0+z1)/2),TD);n=max(2,round((x1-x0)/.55))
        for i in range(n):B(.055,.13,z1-z0-.04,(x0+(x1-x0)*(i+.5)/n,y-.12,(z0+z1)/2),TD)
        for w,a,b,at in((0,x0,x1,z0),(2,x0,x1,z1),(1,z0,z1,x0),(3,z0,z1,x1)):B(*((b-a+.04,.22,.045) if w in(0,2) else (.045,.22,b-a+.04)),((a+b)/2,y-.10,at) if w in(0,2) else (at,y-.10,(a+b)/2),TK)
    deck(-4.60,3.06,-1.62,4.72,T);deck(3.02,4.94,-1.62,4.72,V);deck(-8.62,-4.58,.33,4.72,V);deck(-8.62,-4.58,-1.58,.30,T);deck(-4.92,4.92,-3.72,-1.63,V)
    for x0,x1,z0,z1 in((-XI,XI,ZB,ZF),(-XO,-CX0+.16,ZB,ZC),(CX0-.16,XO,ZB,ZC),(CX0-.16,XO,ZD,ZE)):
        B(x1-x0-.03,.03,z1-z0-.03,((x0+x1)/2,-.30,(z0+z1)/2),TD);n=max(2,round((x1-x0)/.6));[B(.06,.15,z1-z0-.06,(x0+(x1-x0)*(i+.5)/n,-.385,(z0+z1)/2),TD) for i in range(n)]
    for z in(-7.36,-5.6,-3.78,-1.72,.20,2.4,4.58):
        for x in(-8.46,-4.86,-2.45,0,2.45,4.86,8.46):
            if x==-8.46 and z in(-5.6,):pass
            if -8.4<x<-5.0 and z<-3.9:continue
            if x==-2.45 and z==4.58 or x==0 and z==4.58:pass
            cy(x,z,GY,-.48,.125,TK,.112);cy(x,z,GY-.02,GY+.16,.21,'concr')
    for z in(-7.36,-5.6,-3.78,-1.72,.20,2.4,4.58):B(17.0,.16,.10,(0,-.56,z),TK)
    # ---- rails: a grid of small panels and slats between short posts
    def rail(al,a,b,at,y):
        n=max(1,round((b-a)/1.25));pt=lambda u,h:(u,y+h,at) if al else (at,y+h,u);D=lambda w,h,d:(w,h,d) if al else (d,h,w)
        for i in range(n+1):u=a+(b-a)*i/n;B(.085,1.10,.085,pt(u,.52),TK);B(.12,.05,.12,pt(u,1.09),TK)
        for h,hh,d in((1.0,.06,.09),(.80,.045,.04),(.34,.045,.04),(.07,.06,.05)):B(*D(b-a,hh,d),pt((a+b)/2,h),TK)
        for i in range(n):
            u0=a+(b-a)*i/n+.045;u1=a+(b-a)*(i+1)/n-.045;W=u1-u0;B(*D(W,.23,.018),pt((u0+u1)/2,.205),TP);k=round(W/.105)
            for j in range(1,k):B(.026,.42,.026,pt(u0+W*j/k,.57),TK)
            for j in range(1,4):B(*D(.03,.16,.026),pt(u0+W*j/4,.90),TK);B(*D(.03,.24,.030),pt(u0+W*j/4,.205),TK)
    for q in((1,-4.64,-1.62,4.68,T),(1,-.18,3.06,4.68,T),(1,3.10,4.90,4.68,V),(1,-8.56,-4.70,4.68,V),(0,.36,4.68,-8.58,V),(0,-1.52,.30,-8.58,T),(1,-8.56,-4.66,.345,V) if 0 else (0,-1.52,.02,4.92,V)):rail(*q)
    # ---- the gate at the head of the stairs, with a small roof of its own, and the stairs
    for x in(-1.66,-.14):cy(x,4.68,T-.05,2.06,.075);B(.10,.10,1.0,(x,2.06,4.68),TK)
    gx=-.90;hw=.62
    for q in(-1,1):
        S_((gx,2.86,4.68+q*.0),(gx,2.12,4.68+q*hw),2.10,.05,RTL,(0,1.,.3*q)) if 0 else None
        m=g(EXT,RTL);Q=np.array([(gx-1.08,2.90,4.68),(gx+1.08,2.90,4.68),(gx+1.08,2.10,4.68+q*hw),(gx-1.08,2.10,4.68+q*hw)])
        for o,sgn in((0,1),(-.04,-1)):
            P_=Q+(0,o,0);nn=np.cross(P_[1]-P_[0],P_[2]-P_[0]);nn/=np.linalg.norm(nn);F=np.array([(0,1,2),(0,2,3)]);ok=nn[1]*sgn>0;F=F if ok else F[:,::-1];nn=nn if ok else -nn;m.add(RTL,P_,F,P_[:,[0,1]]*1.,(1,1,1),np.tile(nn,(4,1)))
        for x in(gx-1.09,gx+1.09):S_((x,2.90,4.68),(x,2.08,4.68+q*(hw+.02)),.13,.04,TK,(1.,0,0));S_((x,2.10,4.68+q*hw),(x,2.14,4.68+q*(hw+.16)),.07,.04,TK,(1.,0,0))
    B(2.2,.05,.14,(gx,2.92,4.68),RTL);B(1.7,.10,.10,(gx,2.02,4.68),TK);[B(.05,.20,.05,(x,3.0,4.68),TK) for x in(gx-1.09,gx+1.09)]
    n=13;ri=(T-GY)/n;run=.27;z=4.76;l=run*(n-1)+.05;h=ri*(n-1);d=hypot(l,h);an=np.arctan2(h,l)
    for i in range(n-1):B(1.34,.05,.29,(gx,T-ri*(i+1)-.025,z+.13+run*i),TK)
    for x in(gx-.70,gx+.70):
        B(.06,.28,d+.05,(x,T-h/2-.11,z+l/2),TK,rx=an)
        for yy,w_,h_ in((1.00,.10,.055),(.16,.05,.05)):B(w_,h_,d,(x,T-h/2+yy-.03,z+l/2),TK,rx=an)
        k=round(l/.105);[B(.026,.82,.026,(x,T-h*(i+.5)/k+.56,z+(i+.5)/k*l),TK) for i in range(k)]
        B(.11,1.36,.11,(x,T-h+.50,z+l+.03),TK);B(.15,.05,.15,(x,T-h+1.20,z+l+.03),TK)
    B(1.9,.10,.60,(gx,GY+.03,z+l+.26),'concr')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y=Y0[r];n=q[0]
        if n=='mech':
            m=g((r,4),TD);[vic.bx(m,TD,.06,.12,z1-z0-.01,(x0+(x1-x0)*(i+.5)/5,y+HH[r]-.06,(z0+z1)/2)) for i in range(5)];continue
        Vp=PLAN['vault'][r]['p'];al_=Vp[0][0]==0;c=(ZM if al_ else (XM if x0>0 else -XM));hw=(z1-z0)/2 if al_ else (x1-x0)/2;top=HA if al_ else HC;pk=PA if al_ else PC;wet=n in('bath','bathb')
        op=[(w,p,k,lo,hi) for i,w,p,k,lo,hi,_ in WIN if i==r for _ in(0,)]
        for a,b,p,k,h_ in DOORS:
            if r in(a,b):
                o=ROOMS[b if r==a else a];s=ROOMS[r];w=next((w for w,(u,v) in enumerate(((s[4],o[5]),(s[2],o[3]),(s[5],o[4]),(s[3],o[2]))) if abs(u-v)<.21 and 1),None)
                if w is not None:op.append((w,p,k,0,h_))
        for w in range(4):   # boards in frames on the inside too
            if wet:continue
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);m=g((r,w),TK)
            pc=lambda u,yy,wd,h_,d_:vic.bx(m,TK,*((wd,h_,d_) if al else (d_,h_,wd)),((u,y+yy,b+s*d_/2) if al else (b+s*d_/2,y+yy,u)))
            def free(p,k,y0,y1):
                L=[(p,k)]
                for ww,c0,c1,l0,l1 in op:
                    if ww==w and l0-.10<y1 and l1+.10>y0:L=[(u,v) for s0,s1 in L for u,v in((s0,min(s1,c0-.11)),(max(s0,c1+.11),s1)) if v-u>.05]
                return L
            tp=top-.10
            for yy,h_,d_ in((.62,.06,.022),(1.42,.045,.018),(2.24,.06,.022),(tp,.12,.035)):
                for u,v in free(lo,hi,yy-h_/2,yy+h_/2):pc((u+v)/2,yy,v-u,h_,d_)
            k=max(2,round((hi-lo)/.44))
            for i in range(1,k):
                u=lo+(hi-lo)*i/k
                for a0,a1,st in((.13,.59,2),(.65,1.40,1),(1.44,2.21,1),(2.27,tp-.06,2)):
                    if i%st==0 and free(u-.02,u+.02,a0,a1)==[(u-.02,u+.02)]:pc(u,(a0+a1)/2,.040,a1-a0,.016)
        # under the tiles: laths and rafters, purlins, a ridge, and a tie beam with a king post
        m=g((r,4),TK);Lo,Hi=(x0,x1) if al_ else (z0,z1);k=max(2,round((Hi-Lo)/.60));U=(0,1.,0);f=lambda d_:pk-SL*d_
        P3=lambda u,e,yy:(u,y+yy,c+e) if al_ else (c+e,y+yy,u)
        for i in range(k):
            u=Lo+(Hi-Lo)*(i+.5)/k
            for s in(-1,1):strut(m,TK,np.array(P3(u,s*.05,f(.05)-.06)),np.array(P3(u,s*(hw-.01),f(hw)-.05)),(0,1,0),.06,.09)
        for s in(-1,1):
            for d_ in(.62,1.22):vic.bx(m,TK,*((Hi-Lo-.01,.08,.07) if al_ else (.07,.08,Hi-Lo-.01)),P3((Lo+Hi)/2,s*d_,f(d_)-.14))
        vic.bx(m,TK,*((Hi-Lo-.01,.16,.09) if al_ else (.09,.16,Hi-Lo-.01)),P3((Lo+Hi)/2,0,pk-.16))
        for u in([Lo+(Hi-Lo)*i/3 for i in(1,2)] if Hi-Lo>3.5 else [(Lo+Hi)/2] if Hi-Lo>2.5 else []):
            vic.bx(m,TK,*((.12,.15,2*hw-.01) if al_ else (2*hw-.01,.15,.12)),P3(u,0,top+.02));vic.bx(m,TK,.10,pk-.24-top-.09,.10,P3(u,0,(pk-.24+top+.09)/2))
REG=dict(n='Thai teak house',model='Thai teak house',style='Thai teak',look=9,after='hanoi',heat='AC',tp="[('bt_wood',None)]",ent=['chan',-.9,4.0,0],
 note='A house of teak from the river plain of central Thailand: small houses on tall posts round an open terrace, each with its own steep roof.',
 hs=dict(sky='sky2',yr=2005,sz='Large',d='Five small teak houses on posts share one open terrace by the water jars. Every step down has a meaning for the feet: bedroom, veranda, terrace. Steep tiled roofs with curved boards, walls of wood panels, a cool shady floor underneath, and a long wooden boat in case the river comes to visit.'),
 lot="""n='Thai teak house',D=20.6,gy=2.75,dx=6.77,px=-.9,front=(-.9,12.0),drive=(5.2,1.6),ground='lawn',yard='thai',lab=10.0,letter='mblack',
  body=[],flat=[(-4.66,3.10,-1.66,4.74),(3.0,4.96,-1.66,4.74),(-8.62,-4.56,-1.6,.32),(-8.62,-4.56,.32,4.74),(-4.94,4.94,-3.74,-1.6)],step=[(-1.56,-.24,4.72,8.10,-.36,-2.75)],
  low=[(-5.0,5.0,-7.56,-3.64,-.4,3.4),(-8.66,-4.88,-7.56,-1.54,-.4,3.1),(4.88,8.66,-7.56,-1.54,-.4,3.1),(4.88,8.66,.04,4.76,-.4,3.1),(-8.46,-4.94,-7.36,-3.84,-2.75,-.4)],
  path=[(-.9,12.6),(-.9,8.3)],back=[],wstep=[(-1.66,-.14,4.7,8.5)],edge=[(-8.5,8.5,-7.4,4.6)],
  lamps=[(-1.9,4.0,1.9,.6),(-6.57,2.5,1.7,.6),(0,0,-.7,.6)],park=[('car_pickup',6.77,1.2,'#5d7f8f',pi*0,.0)]""",
 yard="('binga',9.6,-7.4,0)")
PV={'ext.0':(.50,.30,.18),'ext.1':(.72,.70,.64),'ext.2':(.66,.30,.18),'ext.3':(.6,.6,.58)}
