"""A farmhouse in the western Himalaya, about 1920: walls of dry stone and cedar beams laid in turn without mortar, more stone below, more wood above, a roof of heavy slate, and round the whole top floor a carved wooden gallery that hangs in the air on the ends of the floor beams. Our own design in the manner of the hills of Himachal Pradesh."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot
from ext import *
from dome import strut
CED=(.50,.36,.24);STO=(.48,.47,.44);MUD=(.62,.52,.40);G=0;EXT=17;WOOD='oak#9a7450';H1,H2=2.28,2.28;U=2.60;U2=5.20;GY=-.50
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-4.6,4.6,-3.6,3.6;HL,HR=-.95,1.25
X0,Z0,TH=4.74,3.74,.32;X,Z=X0+TH,Z0+TH      # a thin wall would end at X0, Z0; the outside is drawn where the thick one does (thick.py OWN)
SL=.46;OV,OVX=1.50,1.50;EV=U2+2.84;RY=EV+Z*SL
GW=1.15;GX,GZ=X+GW-.05,Z+GW-.05             # the gallery, and the line of its posts
RC=RY-.26;H3=round(RC-U2+.01,3)             # the boards of the ceiling under the ridge, and how high the top rooms are there
CEI=dict(p=[(0.,-SL,RC),(0.,SL,RC)],open=[])
LX=X+GW
PLAN=dict(H=H1,tx=.08,u0=.73,hdri='je_gray_park',style='himal',rail=WOOD,ground=1,gy=GY,lot=[0,-.3,8.6,8.6],path=[-.3,0,8.4],foot=[0,-.3,6.6,6.4],rooms=[
 R('hall','Entry hall',HL,HR,C,D,STO,.05),R('weave','Weaving room',A,-1.07,-.9,D,MUD,.6),R('stor','Wool and grain store',A,-3.02,C,-1.02,STO,2.6),R('bath','Downstairs bathroom',-2.90,-1.07,C,-1.02,STO,2.6),R('boots','Boot room',1.37,B_,.98,D,STO,-.6),R('mech','Laundry and heating room',1.37,B_,C,.86,STO,-2.6),
 R('landu','Middle landing',HL,HR,C,D,CED,.05,U,H2),R('main','Main bedroom',A,-1.07,-.36,D,CED,.6,U,H2),R('bathu','Family bathroom',A,-1.07,-2.16,-.48,STO,1.9,U,H2),R('dress','Quilt and trunk room',A,-1.07,C,-2.28,CED,2.6,U,H2),R('two','Second bedroom',1.37,B_,.98,D,CED,-.6,U,H2),R('three','Third bedroom',1.37,B_,C,-.12,CED,-2.6,U,H2),R('linen','Closet',1.37,B_,0.,.86,CED,-1.6,U,H2),
 R('great','Winter room by the stove',A,HR,C,D,CED,.6,U2,H3),R('kitchen','Top-floor kitchen',1.37,B_,-.98,D,CED,-.6,U2,H3),R('pantry','Pantry',1.37,B_,-2.12,-1.10,CED,-1.6,U2,H3),R('wc','Top-floor bathroom',1.37,B_,C,-2.24,STO,-2.6,U2,H3),
 R('porch','Front step',-1.45,.85,Z0,Z0+1.36,STO,.1,G,2.3),R('terr','Stone courtyard',-3.2,2.6,-7.0,-Z0,STO,pi-.2,G,2.3),
 R('gal','Front gallery',-LX,LX,Z0,Z0+GW,CED,.1,U2,2.5),R('gall','West gallery',-X0-GW,-X0,-Z,Z,CED,pi/2,U2,2.5),R('galr','East gallery',X0,X0+GW,-Z,Z,CED,-pi/2,U2,2.5),R('galb','Back gallery',-LX,LX,-Z0-GW,-Z0,CED,pi,U2,2.5)],
 win=[(1,2,-3.35,-2.45,.92,1.92,2),(1,1,.55,1.40,.92,1.92,2),(1,1,2.05,2.90,.92,1.92,2),(2,1,-2.70,-2.05,1.10,1.85,1),(3,0,-2.35,-1.70,1.25,1.90,1),(4,2,2.55,3.45,.92,1.92,2),(4,3,1.85,2.70,.92,1.92,2),(5,0,2.50,3.40,1.05,1.92,2),(5,3,-2.35,-1.50,1.05,1.92,2),
  (6,2,-.30,.60,.72,1.92,2),(6,0,-.72,.08,.72,1.92,2),(7,2,-4.05,-3.20,.72,1.92,2),(7,2,-2.45,-1.60,.72,1.92,2),(7,1,1.15,2.0,.72,1.92,2),(8,1,-1.62,-.97,1.15,1.90,1),(9,0,-3.30,-2.45,.85,1.92,2),(10,2,2.55,3.45,.72,1.92,2),(10,3,1.85,2.70,.72,1.92,2),(11,3,-2.35,-1.50,.72,1.92,2),(11,0,2.50,3.40,.72,1.92,2),
  (13,2,-3.95,-3.0,.72,2.05,2),(13,2,-.55,.40,.72,2.05,2),(13,1,.35,1.30,.72,2.05,2),(13,1,1.95,2.90,.72,2.05,2),(13,0,-3.75,-2.80,.72,2.05,2),(13,0,-.72,.08,.72,2.05,2),(14,2,1.85,2.80,.72,2.05,2),(14,3,.30,1.45,1.12,2.05,2),(15,3,-1.92,-1.30,1.20,2.0,1),(16,0,2.75,3.45,1.20,2.0,1)],
 doors=[(0,1,2.15,3.0,1.98),(1,2,-4.30,-3.45,1.95),(0,3,-3.45,-2.70,1.95),(0,4,2.15,3.0,1.98),(0,5,-3.45,-2.70,1.95),(4,5,3.35,4.15,1.95),
  (6,7,2.15,3.0,1.98),(6,8,-1.75,-1.0,1.95),(6,9,-3.40,-2.65,1.95),(6,10,2.15,3.0,1.98),(6,11,-3.45,-2.70,1.98),(10,12,2.2,3.0,1.95),
  (13,14,1.55,3.05,2.10),(14,15,2.2,3.0,1.98),(13,16,-3.45,-2.75,1.98),
  (0,17,-.80,.15,2.02),(0,18,-.80,.05,2.0),(13,19,-2.35,-1.45,2.05),(13,20,-2.65,-1.80,2.05),(13,22,-1.95,-1.10,2.05),(14,19,3.35,4.20,2.05)],
 way=[(a_,b_,s_*5.475-.395,s_*5.475+.395,2.2) for a_ in(19,22) for b_,s_ in((20,-1),(21,1))],out={i:(5,) for i in range(17,23)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=.30,x1=HR,z0=-2.60,z1=.90,ax=1,s=-1,n=13,well=[.30,HR,-2.60,.55],rail=1),dict(a=6,b=13,x0=.30,x1=HR,z0=-2.60,z1=.90,ax=1,s=-1,n=13,well=[.30,HR,-2.60,.55],rail=1)],
 vault={i:CEI for i in(13,14,15,16)})
YC=[(.42,1),(.98,1),(1.50,1),(2.02,1),(2.44,1)]+[(y,1) for y in(2.86,3.24,3.62,4.00,4.38,4.76)]   # where a pair of beams lies in the wall: on the long walls at y, on the short ones a beam's height above
BH=.115
sh=lambda L:[(w,a,b,lo,hi,at+(TH if w>1 else -TH)) for w,a,b,lo,hi,at in L]   # openings, on the face of the thick wall
def planes(PL,wins,doors):
    wins,doors=sh(wins),sh(doors)
    s=Shell(PL,wins,doors,EXT);W=s.wall;YT=U2-.10
    for w,a,b,at in((0,-X,X,-Z),(1,-Z,Z,-X),(2,-X,X,Z),(3,-Z,Z,X)):W(w,3,a,b,GY,YT,at);W(w,0,a,b,YT,EV,at)
    s.gable_x(-X,X,-Z,Z,EV,SL,OV,OVX)
    for w,a,b,at in((0,-X-.07,X+.07,-Z-.07),(1,-Z-.07,Z+.07,-X-.07),(2,-X-.07,X+.07,Z+.07),(3,-Z-.07,Z+.07,X+.07)):   # the plinth: bigger, a hand wider than the wall
        for p,q in gaps(a,b,[d for d in doors if d[0]==w and d[3]<.5]):W(w,3,p,q,GY,-.03,at)
    W(2,3,-1.45,.85,GY,-.03,ZS);W(1,3,Z,ZS,GY,-.03,-1.45);W(3,3,Z,ZS,GY,-.03,.85)
    W(0,3,-3.2,2.6,GY,-.03,ZT);W(1,3,ZT,-Z,GY,-.03,-3.2);W(3,3,ZT,-Z,GY,-.03,2.6)
ZS,ZT=Z+1.36,-7.0-TH   # front edge of the step, back edge of the courtyard
def gaps(a,b,H,e=0.):   # what is left of a..b between the openings H
    o=[];x=a
    for h in sorted(H,key=lambda h:h[1]):
        if h[1]-e-x>.03:o.append((x,h[1]-e))
        x=max(x,h[2]+e)
    if b-x>.03:o.append((x,b))
    return o
def cusp(a,b,y,r,n=5):   # an arch of small hollows cut into a board: its lower edge over a..b, r deep at the sides
    W=b-a
    def f(u):
        t=(u-a)/W;k=min(int(t*n),n-1);c=(k+.5)/n;h=.16*r*(1-((t-c)*2*n)**2) if abs(t-c)*2*n<1 else 0
        return y-r*(1-np.sqrt(max(0,1-(2*abs(t-.5))**2.4)))*.86-.14*r+h
    return f
def outside(g,wins,doors,glass):
    wins,doors=sh(wins),sh(doors);G0=glass;glass=[]
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;W_='cedar';m=g(EXT,W_);op=lambda w,y0,y1,e=0.:[o for o in [*wins,*doors] if o[0]==w and o[3]<y1+e and o[4]>y0-e]
    WL=((0,-X,X,-Z),(1,-Z,Z,-X),(2,-X,X,Z),(3,-Z,Z,X))
    # beams in the stone, crossing at the corners; between them the ends of the cross pieces that tie the outer beam to the inner
    for k,(y,_) in enumerate(YC):
        for w,a,b,at in WL:
            yy=y+(BH if w in(1,3) else 0);ends=.17
            for p,q in gaps(a-ends,b+ends,op(w,yy-.02,yy+BH+.02),.13):bar(w,(p+q)/2,yy+BH/2,at,.012,q-p,BH,.055,W_)
            for u in np.arange(a+.62+(k%2)*.55,b-.3,1.10):
                if all(not(o[1]-.22<u<o[2]+.22) for o in op(w,yy-.05,yy+BH+.05)):bar(w,u,yy+BH/2,at,.030,.085,.085,.055,W_)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;L=b-a;H=hi-lo;M=(lo+hi)/2;up=lo>U2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,M,at,-.066,.045,H,.036)
        for q in np.arange(lo+.30,hi-.12,.34):bar(w,c,q,at,-.066,L,.026,.030)
        for q in(a-.065,b+.065):bar(w,q,M,at,.022,.13,H+.02,.06,W_);bar(w,q,M,at,.050,.05,H-.06,.03,W_)
        bar(w,c,hi+.075,at,.030,L+.42,.15,.075,W_);bar(w,c,hi+.165,at,.050,L+.52,.035,.12,W_);bar(w,c,lo-.05,at,.050,L+.36,.075,.12,W_)
        for u in np.linspace(a+.04,b-.04,max(3,round(L/.16))):bar(w,u,hi+.075,at,.070,.055,.055,.02,W_,**({'rz':pi/4} if w in(0,2) else {}))   # a row of small carved squares over it
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;L=b-a;low=lo<.5
        for j,(o,d,wd) in enumerate(((.02,.06,.17),(.055,.03,.09))):
            for q in(a-.085,b+.085):bar(w,q,(lo+hi)/2,at,o,wd,hi-lo,d,W_)
            bar(w,c,hi+.085,at,o,L+(.34 if j==0 else .26),wd,d,W_)
        bar(w,c,hi+.195,at,.05,L+.50,.045,.13,W_);bar(w,c,lo-.021,at,-.07,L+.02,.05,.17,'stonef' if low else W_)
        for u in np.linspace(a+.05,b-.05,6):bar(w,u,hi+.085,at,.080,.06,.06,.02,W_,**({'rz':pi/4} if w in(0,2) else {}))
    # the top floor: posts and rails between the boards
    for w,a,b,at in WL:
        for y,h in((U2-.10,.20),(EV-.13,.20)):
            for p,q in gaps(a-.04,b+.04,op(w,y-h/2,y+h/2)):bar(w,(p+q)/2,y,at,.022,q-p,h,.07,W_)
        for u in np.linspace(a+.05,b-.05,9 if w in(0,2) else 7):
            if all(not(o[1]-.25<u<o[2]+.25) for o in op(w,U2+.1,EV-.3)):bar(w,u,(U2+EV)/2,at,.018,.12,EV-U2-.3,.06,W_)
    # the gallery hangs on the ends of the floor beams, a shorter beam under each; its floor boards come with the room
    y0=U2;PX=[-GX,-4.80,-3.2,-1.6,0,1.6,3.2,4.80,GX];PZ=[-GZ,-3.80,-1.90,0,1.90,3.80,GZ]
    for al,at,T_,o in((0,Z,PX[1:-1],1),(0,-Z,PX[1:-1],-1),(1,X,PZ[1:-1],1),(1,-X,PZ[1:-1],-1)):
        for u in T_:
            for l,h,yy in((GW+.06,.15,y0-.145),(.72,.14,y0-.29),(.36,.13,y0-.425)):
                c=(u,yy,at+o*l/2) if not al else (at+o*l/2,yy,u);B(*((.13,h,l) if not al else (l,h,.13)),c,W_)
    for sx in(-1,1):   # and one from each corner, slantwise
        for sz in(-1,1):strut(m,W_,(sx*(X-.05),y0-.145,sz*(Z-.05)),(sx*(GX+.02),y0-.145,sz*(GZ+.02)),(0,1,0),.13,.15)
    YP=EV-.845   # YP: the under side of the beam the rafters rest on
    for sz in(-1,1):B(2*GX+.13,.17,.10,(0,y0-.085,sz*(GZ+.02)),W_);B(2*GX+.13,.16,.13,(0,YP+.08,sz*GZ),W_)
    for sx in(-1,1):B(.10,.17,2*GZ+.10,(sx*(GX+.02),y0-.085,0),W_);B(.13,.16,2*GZ-.10,(sx*GX,YP+.08,0),W_)
    def post(x,z):
        B(.12,YP-y0+.06,.12,(x,(y0+YP)/2-.03,z),W_)
        for y,s_,h in((y0+1.10,.165,.05),(y0+1.17,.145,.05),(YP-.10,.165,.06),(YP-.035,.20,.07)):B(s_,h,s_,(x,y,z),W_)
    for i,x in enumerate(PX):[post(x,sz*GZ) for sz in(-1,1)]
    for z in PZ[1:-1]:[post(sx*GX,z) for sx in(-1,1)]
    def bay(al,at,o,a,b):   # between two posts: a boarded parapet with raised squares, and a scalloped arch above
        c=(a+b)/2;L=b-a;P=(lambda u,y,d:(u,y,at+o*d)) if al else (lambda u,y,d:(at+o*d,y,u));S_=(lambda w,h,d:(w,h,d)) if al else (lambda w,h,d:(d,h,w));k=(lambda **q:q) if al else (lambda **q:{'rx':q['rz']} if 'rz' in q else {})
        B(*S_(L,.95,.030),P(c,y0+.52,0),W_);B(*S_(L,.055,.13),P(c,y0+1.05,0),W_);B(*S_(L,.07,.07),P(c,y0+.96,0),W_);B(*S_(L,.09,.07),P(c,y0+.09,0),W_);B(*S_(L,.05,.055),P(c,y0+.66,0),W_)
        n=max(3,round(L/.36));e=L/n
        for i in range(n+1):B(*S_(.05,.80,.055),P(a+i*e+(.02 if i==0 else -.02 if i==n else 0),y0+.52,0),W_)
        for i in range(n):
            u=a+(i+.5)*e
            for d in(-1,1):B(*S_(.17,.17,.016),P(u,y0+.38,d*.024),W_,**k(rz=pi/4));B(*S_(.075,.075,.016),P(u,y0+.38,d*.036),W_,**k(rz=pi/4));B(*S_(e-.13,.16,.016),P(u,y0+.81,d*.022),W_)
        import arches;arches.fill(m,W_,bool(al),at+.018,at-.018,a+.06,b-.06,YP,cusp(a+.06,b-.06,YP-.07,.42),12)
        for u in np.arange(a+.09,b-.02,.115):t.lathe([(0,-.17),(.012,-.155),(.020,-.13),(.012,-.105),(.018,-.075),(.010,-.05),(.010,0)],P(u,y0-.165,.02),6,W_) if al or 1 else None   # turned drops under the edge
    for i in range(8):[bay(1,sz*GZ,sz,PX[i]+.06,PX[i+1]-.06) for sz in(-1,1)]
    for i in range(6):[bay(0,sx*GX,sx,PZ[i]+.06,PZ[i+1]-.06) for sx in(-1,1)]
    # the roof: rafters that show under the eaves, purlins that carry its ends, boards along the edges, a slate ridge
    yr=lambda z,d=0.:RY-abs(z)*SL-d
    for x in np.r_[np.arange(-6.42,6.5,.642)]:
        for sz in(-1,1):strut(m,W_,(x,yr(Z-.25,.115),sz*(Z-.25)),(x,yr(Z+OV-.04,.115),sz*(Z+OV-.04)),(0,1,SL*sz),.075,.10)
    for z in(0,1.25,2.45,3.45):
        for sz in((1,) if z==0 else (-1,1)):
            for sx in(-1,1):B(OVX+.10,.13,.13,(sx*(X+(OVX-.12)/2),yr(z,.20 if z else .26),sz*z),W_)
    t.rakex(0,Z+OV,RY,SL,X+OVX+.01,.21,.045);t.rakex(0,Z+OV,RY,SL,-X-OVX-.01,.21,.045)
    for sz in(-1,1):B(2*(X+OVX),.13,.035,(0,yr(Z+OV,.075),sz*(Z+OV+.005)),W_)
    for sx in(-1,1):   # scallops along the gable boards; king post and struts on the outer beam
        n=40
        for i in range(n):z=-(Z+OV)+(i+.5)/n*2*(Z+OV);B(.022,.10,.16,(sx*(X+OVX-.015),yr(z,.235),z),W_,rx=(1 if z>0 else -1)*np.arctan(SL))
        y1=YP+.16;B(.11,yr(0,.32)-y1,.12,(sx*GX,(y1+yr(0,.32))/2,0),W_)
        for sz in(-1,1):
            for zb,zt in((1.55,.12),(2.9,1.35)):strut(m,W_,(sx*GX,y1,sz*zb),(sx*GX,yr(zt,.30),sz*zt),(1,0,0),.08,.08)
    for sz in(-1,1):B(2*(X+OVX)+.04,.045,.34,(0,RY-.035,sz*.145),'slate',rx=sz*np.arctan(SL))
    n=9
    for i in range(n+1):B(.10,.07,.42,(-(X+OVX)+.2+i*(2*(X+OVX)-.4)/n,RY+.035,0),'stonef')   # flat stones hold the ridge down
    # the stove's pipe, under a slab on four small stones
    for x,z in(PIPE,PIPE2):y=yr(z);t.lathe([(0,y-.5),(.085,y-.5),(.085,y+1.30),(0,y+1.30)],(x,0,z),12,'black');t.lathe([(.085,y-.14),(.21,y-.16),(.10,y+.12),(.085,y+.12)],(x,0,z),12,'black');t.lathe([(0,y+1.52),(.19,y+1.40),(.17,y+1.38),(0,y+1.38)],(x,0,z),12,'black')
    G0+=[(w,a,b,lo,hi,at-(TH if w>1 else -TH)) for w,a,b,lo,hi,at in glass]   # house.py brings the panes forward itself
    # flagged ledge on the plinth, steps, lanterns
    for w,a,b,at in WL:
        for p,q in gaps(a-.10,b+.10,[d for d in doors if d[0]==w and d[3]<.5],.02):bar(w,(p+q)/2,-.005,at,.045,q-p,.05,.11,'stonef')
    t.steps(-1.0,.35,ZS,1,2,'stonef');t.steps(-1.1,.5,ZT,-1,2,'stonef')
    for w,c,at,y in((2,.42,Z,1.72),(0,.32,-Z,1.72),(2,-1.12,Z,U2+1.78),(1,-1.52,-X,U2+1.78),(0,-.86,-Z,U2+1.78),(2,3.08,Z,U2+1.78)):p=t.pt(w,c,y,at,.12);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],y+.12,p[2]),'black');B(.03,.03,.13,t.pt(w,c,y+.16,at,.05),'black')
PIPE=(-2.38,-2.95);PIPE2=(4.04,-.80)   # the stove in the winter room, the cookstove in the kitchen
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];top=r in PLAN['vault'];fine=n in('hall','weave','landu','main','two','three','great','kitchen')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),WOOD);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.02,(x+p)/2,.06,.01)
                x=k
            if fine and not top:vic.bx(m,WOOD,hi-lo,.09,.05,pt((lo+hi)/2,h-.045,.025),ry=ry)
        if fine and not top or n in('boots','mech'):   # squared beams and boards carry the floor above; they stop at the well of the stair
            m=g((r,4),WOOD);al=x1-x0>=z1-z0 if n!='hall' and n!='landu' else False;a,b=(x0,x1) if al else (z0,z1);N=max(2,round((b-a)/.85));W=[s['well'] for s in PLAN['stairs'] if s['a']==r]
            for i in range(N):
                u=a+(b-a)*(i+.5)/N;c0,c1=(z0,z1) if al else (x0,x1)
                if W and W[0][2]-.08<u<W[0][3]+.08:c1=W[0][0]-.02
                vic.bx(m,WOOD,*((.13,.14,c1-c0) if al else (c1-c0,.14,.13)),((u,y+h-.07,(c0+c1)/2) if al else ((c0+c1)/2,y+h-.07,u)))
    import vault
    g4=g((13,4),WOOD);T=lambda z:RC-SL*abs(z)
    for r,(a,b) in((13,(A,HR)),(14,(1.37,B_))):   # rafters under the boards, a ridge beam, and ties from wall to wall
        m=g((r,4),WOOD);z0,z1=RMS[r][4:6];n=round((b-a)/.92)
        vic.bx(m,WOOD,b-a,.20,.15,((a+b)/2,Y0[r]+T(0)-U2-.10,0))
        for i in range(n):
            x=a+(b-a)*(i+.5)/n
            for sz,zz in((1,z1),(-1,-z0)):
                if zz>.3:strut(m,WOOD,(x,T(.08)-.055,sz*.08),(x,T(zz)-.055,sz*zz),(0,1,sz*SL),.085,.11)
    m=g((13,4),WOOD)
    for x in(-3.05,-1.03):vic.bx(m,WOOD,.16,.19,D-C,(x,T(D)-.10,0));vic.bx(m,WOOD,.13,T(0)-.2-T(D),.13,(x,(T(0)-.2+T(D))/2,0));[strut(m,WOOD,(x,T(D),sz*1.5),(x,T(.1)-.42,sz*.08),(1,0,0),.09,.09) for sz in(-1,1)]
REG=dict(n='Himalayan farmhouse',model='Himalayan farmhouse',style='Himalayan stone and cedar',look=0,after='chalet',heat='rad()',tp="[('bt_porc','#efe6d6')]",ent=['porch',-.3,4.9,0],
 note='The dark lines in the walls are cedar beams: a course of beams, a course of dry stone, a course of beams, with no mortar and no nails, locked together at the corners. The carved gallery round the top floor has no posts to the ground; it hangs on the ends of the floor beams.',
 hs=dict(sky='sky2',yr=1920,sz='Large',r0=0,d='Walls of cedar beams and dry stone laid in turn, a heavy slate roof, and a carved wooden gallery all the way round the top floor. The kitchen and the big winter room are up there, under the rafters, where it is warmest. Below are three bedrooms, and on the ground floor a weaving room with a big loom.'),
 lot="""n='Himalayan farmhouse',D=17.6,gy=.50,dx=9.9,px=-.32,front=(-.32,6.45),drive=(1.0,1.4),ground='lawn',yard='himal',edger=0,lab=13.4,letter='mblack',
  body=[(-5.13,5.13,-4.13,4.13)],flat=[(-1.45,.85,4.06,5.42),(-3.2,2.6,-7.32,-4.06)],
  step=[(-1.0,.35,5.42,6.04,-.02,-.50),(-1.1,.5,-7.94,-7.32,-.50,-.02)],
  low=[],path=[(-.32,8.8),(-.32,7.4),(-.32,6.0)],back=[(-.3,-9.8),(-.3,-8.8),(-.3,-7.9)],wstep=[(-1.05,.40,5.35,6.15),(-1.15,.55,-8.05,-7.25)],edge=[(-5.14,5.14,-4.14,4.14),(-1.5,.9,4.1,5.46),(-3.25,2.65,-7.36,-4.1)],
  lamps=[(.42,4.22,1.72,.4),(.32,-4.22,1.72,.4),(-1.12,4.22,6.98,.35),(-5.22,-1.52,6.98,.35),(-.86,-4.22,6.98,.35),(3.08,4.22,6.98,.35)],park=[('car_hatch',9.9,1.6,'#a8483c',0,.0)]""",
 yard="")
