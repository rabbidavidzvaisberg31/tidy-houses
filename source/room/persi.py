"""A Persian courtyard house, late 1800s: plain clay walls to the lane, a small entry room and a turned passage, and everything else round a court dug below the level of the street. A tall open hall for summer at the back, winter rooms behind lattices of colored glass, a cool cellar room with a pool, and a windcatcher over it all. Our own design in the manner of the time; no writing in the ornament."""
import numpy as np,make as K,vic,spiral
from math import pi,sin,cos
from ext import *
from arches import fill,sheet
from dome import strut
from tashk import pbox
from jer import vaulth,smooth
G,U,YC,YK=0,3.7,-2.85,-1.5;H1,H2,HC=3.3,2.8,2.40;GY=-.45;WOOD='oak#a5835c';DK='oak#74563a';PL_='limest#efe0c4';BF='limest#d9b586';BD='limest#c39a69';TQ,CB_,CRM='gloss#2a8f8d','gloss#2a4f8f','gloss#efe6cf';BLOCKS=True
CLY,BRK,WHT,STO=(.66,.54,.39),(.64,.50,.36),(.82,.78,.70),(.58,.50,.40)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-12.0,9.0;CX=3.76;WX=3.9;CB,CF,PF,FB=-4.9,3.16,4.76,4.9;TB=-9.76;WM=-.44;TY=4.75;FX0,FX1,FR=2.48,3.60,2.24   # the court, the porch, the front of the house; back wall of the summer hall; where the upper floor ends; the crown of the summer hall; the four flights
SCX,SCZ,SR=5.28,7.28,1.52
ROOMS=[R('entry','Entry room',-1.5,1.5,6.3,ZF_,BRK,pi),R('dalan','Turned passage',1.64,2.9,FB,ZF_,BRK,0),R('bathg','Guest bathroom',-1.5,1.5,FB,6.16,WHT,pi/2),R('kitchen','Kitchen',A,-1.64,FB,ZF_,BRK,.5),R('stair','Stair hall',3.04,B_,FB,ZF_,BRK,-.4),
 R('dining','Dining room',A,-WX,-.30,PF,CLY,.4),R('winter','Winter room',A,-WX,CB,WM,CLY,.4),R('mirror','Mirror room for guests',WX,B_,-.30,PF,CLY,-.4),R('study','Study',WX,B_,CB,WM,CLY,-.4),
 R('main','Main bedroom',A,-WX,TB,-5.04,CLY,.4),R('dress','Dressing room',A,-5.54,ZB_,-9.9,CLY,0),R('bathm','Main bathroom',-5.4,-1.1,ZB_,-9.9,WHT,-pi/2),R('music','Music room',WX,B_,TB,-5.04,CLY,-.4),R('hallb','Back hall',1.1,B_,ZB_,-9.9,BRK,-pi/2),
 R('hallu','Upstairs hall',3.04,B_,FB,ZF_,CLY,pi/2,U,H2),R('passu','Upstairs passage',-2.3,2.9,FB,5.96,CLY,pi/2,U,H2),R('bala','Upstairs sitting room',A,-2.44,FB,ZF_,CLY,.5,U,H2),R('bathu','Upstairs bathroom',-2.3,0.,6.1,ZF_,WHT,0,U,H2),R('sew','Linen and sewing room',.14,2.9,6.1,ZF_,CLY,0,U,H2),
 R('three','West bedroom',A,-WX,-.30,PF,CLY,.4,U,H2),R('four','East bedroom',WX,B_,-.30,PF,CLY,-.4,U,H2),
 R('celh','Cellar hall',1.1,B_,ZB_,-9.9,STO,-pi/2,YC,HC),R('sard','Cool cellar room',-CX,CX,TB,-5.04,BRK,0,YC,HC),R('mech','Laundry and utility room',A,-WX,TB,-5.04,STO,.4,YC,HC),R('store','Cold store',WX,B_,TB,-5.04,STO,-.4,YC,HC),
 R('front','Step at the door',-1.6,1.6,9.14,10.2,BRK,.1,G,3.0),R('court','Sunken court',-CX,CX,CB,CF,BRK,0,YK,4.4),R('talar','Summer hall',-CX,CX,TB,CB,BRK,pi,G,4.7),R('porch','Porch on the court',-CX,CX,CF,PF,BRK,0,G,3.1),R('galu','Upper gallery',-CX,CX,CF,PF,BRK,0,U,2.7),
 R('terl','West roof terrace',A,-CX,CB,WM,BRK,.4,U,2.6),R('terr','East roof terrace',CX,B_,CB,WM,BRK,-.4,U,2.6),R('back','Back step',.9,2.6,-13.2,-12.14,BRK,pi,G,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('entry','front',-.80,.80,2.45),D_('entry','dalan',7.35,8.25,2.2),D_('dalan','bathg',5.15,5.95,2.05),D_('dalan','stair',5.1,6.0,2.15),D_('dalan','porch',1.78,2.76,2.35),D_('kitchen','porch',-3.25,-2.3,2.25),D_('kitchen','dining',-6.0,-4.9,2.2),D_('stair','mirror',4.9,5.9,2.2),
 D_('dining','winter',-6.1,-4.8,2.35),D_('dining','porch',3.42,4.32,2.25),D_('mirror','porch',3.42,4.32,2.25),D_('winter','main',-6.65,-5.75,2.1),D_('mirror','study',5.0,5.9,2.15),D_('study','music',5.75,6.65,2.1),
 D_('main','talar',-6.75,-5.85,2.2),D_('music','talar',-6.75,-5.85,2.2),D_('talar','hallb',2.05,2.95,2.2),D_('main','dress',-6.80,-5.95,2.1),D_('main','bathm',-5.2,-4.35,2.1),D_('music','hallb',5.95,6.8,2.1),D_('hallb','back',1.18,2.0,2.15),
 D_('hallu','passu',5.0,5.86,2.1),D_('hallu','four',5.75,6.65,2.1),D_('passu','bala',5.0,5.86,2.1),D_('passu','bathu',-1.6,-.8,2.1),D_('passu','sew',1.1,1.95,2.1),D_('passu','galu',-.62,.62,2.3),D_('bala','three',-6.2,-5.3,2.1),D_('three','terl',-6.2,-5.3,2.15),D_('four','terr',5.3,6.2,2.15),
 D_('celh','sard',2.05,2.95,2.0),D_('sard','mech',-7.7,-6.85,2.0),D_('celh','store',5.95,6.8,2.0)]
ORW=1.16;ORB=(-4.12,-2.67,-1.22);ORF=(.52,1.90)   # the windows of colored glass: how wide, where they stand
WIN=[*[W_('winter',3,c,ORW,.30,2.75) for c in ORB],*[W_('study',1,c,ORW,.30,2.75) for c in ORB],*[W_('dining',3,c,ORW,.30,2.75) for c in ORF],*[W_('mirror',1,c,ORW,.30,2.75) for c in ORF],*[W_('three',3,c,ORW,.30,2.45) for c in ORF],*[W_('four',1,c,ORW,.30,2.45) for c in ORF],
 W_('main',3,-8.45,1.0,.45,2.45),W_('music',1,-8.45,1.0,.45,2.45),*[W_('kitchen',2,c,.72,1.55,2.45) for c in(-6.0,-4.35,-2.70)],W_('bathg',0,-.45,.70,1.60,2.35),W_('stair',2,5.28,.80,1.60,2.5),W_('dress',0,-6.27,.62,1.60,2.35),W_('bathm',0,-3.25,.80,1.60,2.35),W_('hallb',0,4.3,.90,1.50,2.4),
 W_('bala',2,-6.0,.80,.95,2.3),W_('bala',2,-3.55,.80,.95,2.3),W_('bathu',2,-1.15,.62,1.40,2.3),W_('sew',2,1.52,.90,.95,2.3),W_('hallu',2,5.28,.90,.95,2.3),W_('sard',2,-1.15,1.2,1.55,2.2),W_('sard',2,1.15,1.2,1.55,2.2)]
fl_=lambda s,b,z0,z1,d:dict(a=IX['court'],b=IX[b],x0=min(s*FX0,s*FX1),x1=max(s*FX0,s*FX1),z0=z0,z1=z1,ax=1,s=d,n=8,ys=[YK,G],mt=BF,frame=BF,rail=1)
STAIRS=[spiral.plan(IX['stair'],IX['hallu'],SCX,SCZ,SR,-150,s=1,sw=305.,n=20,r0=.30,frame='limest#e3cda4',mt='limest#efdcb8',hr='limest#e3cda4',bal=1),dict(a=IX['celh'],b=IX['hallb'],x0=2.05,x1=6.05,z0=ZB_,z1=-10.95,ax=0,s=-1,n=16,well=[2.05,5.7,ZB_,-10.95],mt=BF,rail=1,frame=BF),
 *[fl_(s,'talar',CB,CB+FR,-1) for s in(-1,1)],*[fl_(s,'porch',CF-FR,CF,1) for s in(-1,1)]]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='persi',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,14],path=[0,0,11],foot=[0,-1.5,7.2,10.7],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},way=[],bare=[],sky=[],stairs=STAIRS,under={IX[n]:'plain' for n in('celh','mech','store')})
X=7.14;ZB,ZF=-12.14,9.14;RL=U;PT=U+1.10;RB=U+.30;RU=U+H2+.62;TR=5.75;TF=6.35;BX,BZ0,BZ1,BT=.98,-12.0,-9.95,11.2   # low roof, parapet of the terraces, the roof at the back, high roof, roof and front of the summer hall; the windcatcher
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(2,3,-X,X,GY,.32,ZF);W(2,0,-X,X,.32,RU,ZF);W(0,3,-X,X,GY,.32,ZB);W(0,0,-X,X,.32,RB,ZB)
    for w,x in((1,-X),(3,X)):W(w,0,ZB,CB,GY,RB,x);W(w,0,CB,WM,GY,PT,x);W(w,0,WM,ZF,GY,RU,x)
    y0=-.02
    for w,x in((3,-CX),(1,CX)):W(w,1,CB,WM,YK-.02,PT,x);W(w,1,WM,CF,YK-.02,RU,x);W(w,1,CF,PF,y0,RU,x);W(w,1,TB,CB,y0,TY,x)
    W(2,1,-CX,CX,YK-.02,y0,CB);W(0,1,-CX,CX,YK-.02,y0,CF);W(0,1,-CX,CX,y0,RU,PF);W(2,1,-CX,CX,y0,TY,TB)
    W(0,0,-X,-CX,U-.02,RU,WM);W(0,0,CX,X,U-.02,RU,WM)   # the back of the upper rooms, over the terraces
    W(1,0,TB-.14,CB,RL,TR,-CX-.14);W(3,0,TB-.14,CB,RL,TR,CX+.14);W(0,0,-CX-.14,CX+.14,RL,TR,TB-.14)
    top=lambda x0,x1,z0,z1,y:s.PL.append((EXT,20,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    top(-X,X,CF-.10,ZF,RU);top(-X,-CX,WM,CF,RU);top(CX,X,WM,CF,RU);top(-X,-CX-.14,ZB,CB,RL+.02);top(CX+.14,X,ZB,CB,RL+.02);top(-CX-.14,CX+.14,ZB,TB-.14,RL+.02);top(-CX-.14,CX+.14,TB-.14,CB-.3,TR)
def ogee(a,b,y1,rise,m=.03):   # the line of a pointed arch that starts steep and ends in a soft point
    c=(a+b)/2;r=(b-a)/2-m
    def f(u):t=min(1,abs(u-c)/r);return y1-m-rise+rise*max(0,1-t**2.15)**.58*(1+.10*(1-t)**3)/1.10
    return f
GLS=((.92,.22,.16),(.20,.36,.86),(.22,.66,.38),(1.,.76,.22),(.97,.95,.88))   # red, blue, green, amber and nearly clear
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gs=g(EXT,'stain')
    pt=lambda w,u,y,at,o:np.array(t.pt(w,u,y,at,o),float);NN=lambda w:np.array(((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w],float)
    def orosi(w,a,b,lo,hi,at,o=-.055,p=.225):   # laths both ways, a pane of colored glass in every diamond, a clear middle to look out of
        W=b-a;ya=lo+.06;H=hi-.06-ya;n=max(2,round((W-.12)/p));a0=a+.06;q=(W-.12)/n;k=max(2,round(H/q));r=H/k;M=g(EXT,WOOD);N=NN(w);al=w in(0,2);z=at+(o if w>1 else -o)
        P=lambda u,y:pt(w,u,y,at,o)
        for i in range(-k+1,n):
            j0,j1=max(0,-i),min(k,n-i)
            if j1>j0:strut(M,WOOD,P(a0+q*(i+j0),ya+r*j0),P(a0+q*(i+j1),ya+r*j1),N,.017,.026);strut(M,WOOD,P(b-.06-q*(i+j0),ya+r*j0),P(b-.06-q*(i+j1),ya+r*j1),N,.017,.026)
        for i in range(n):
            for j in range(k):
                x0,x1,y0,y1=a0+q*i,a0+q*(i+1),ya+r*j,ya+r*(j+1);c=((x0+x1)/2,(y0+y1)/2)
                for e,p_,q_,kk in((0,(x0,y0),(x1,y0),j*2+i),(1,(x1,y0),(x1,y1),(i+1)*2+j+1),(2,(x1,y1),(x0,y1),(j+1)*2+i),(3,(x0,y1),(x0,y0),i*2+j+1)):sheet(gs,al,z,[p_,q_,c],GLS[4 if .36<(c[1]-lo)/(hi-lo)<.60 else kk%5])
        for y in(ya-.03,lo+(hi-lo)*.36,lo+(hi-lo)*.60,hi-.03):bar(w,(a+b)/2,y,at,o,W,.055,.055,WOOD)
        for u in(a+.03,b-.03):bar(w,u,(lo+hi)/2,at,o,.055,hi-lo,.055,WOOD)
    def lattice(w,a,b,y0,y1,at,o,p=.12,mat=WOOD,b_=.016):
        W=b-a;H=y1-y0;n=max(2,round(W/p));q=W/n;k=max(1,round(H/q));r=H/k;M=g(EXT,mat);N=NN(w);P=lambda u,y:pt(w,u,y,at,o)
        for i in range(-k+1,n):
            j0,j1=max(0,-i),min(k,n-i)
            if j1>j0:strut(M,mat,P(a+q*(i+j0),y0+r*j0),P(a+q*(i+j1),y0+r*j1),N,b_,.022);strut(M,mat,P(b-q*(i+j0),y0+r*j0),P(b-q*(i+j1),y0+r*j1),N,b_,.022)
        for y in(y0,y1):bar(w,(a+b)/2,y,at,o,W+.02,.035,.040,mat)
        for u in(a,b):bar(w,u,(y0+y1)/2,at,o,.035,H,.040,mat)
    def tiles(w,a,b,y,at,o=.0,h=.20,cs=(TQ,CB_)):   # a band of glazed tiles set on their points between two courses of brick
        c=(a+b)/2;L=b-a;bar(w,c,y,at,o+.012,L,h,.024,CRM);n=max(1,round(L/(h*1.02)))
        for e in(-1,1):bar(w,c,y+e*(h/2+.022),at,o+.026,L,.044,.052,BD)
        for i in range(n):u=a+L*(i+.5)/n;bar(w,u,y,at,o+.027,h*.62,h*.62,.008,cs[i%2],rz=pi/4);bar(w,u,y,at,o+.033,h*.22,h*.22,.006,CRM,rz=pi/4)
    def crest(w,a,b,y,at,dp=.10):   # the top of a wall: bricks on edge standing out in turn, a flat course on them
        c=(a+b)/2;L=b-a;n=max(1,round(L/.20));bar(w,c,y-.018,at,dp/2-.10,L,.084,dp+.24,BF);bar(w,c,y-.17,at,.022,L,.05,.045,BF)
        for i in range(n):bar(w,a+L*(i+.5)/n,y-.10,at,.030,.09,.09,.062,(BF,BD)[i%2])
    def niche(w,a,b,y0,y1,at,rise=.40,star=True):   # a flat arched panel in the brickwork: white plaster, a brick frame, a cut star
        c=(a+b)/2;m=PL_;f=ogee(a,b,y1,rise);q0=pt(w,0,0,at,.030);z=q0[2] if w in(0,2) else q0[0];z1=at
        bar(w,c,(y0+y1)/2,at,.006,b-a,y1-y0,.012,m);fill(g(EXT,BF),BF,w in(0,2),z,z1,a,b,y1,f,9)
        for u in(a-.04,b+.04):bar(w,u,(y0+y1)/2,at,.022,.08,y1-y0+.08,.044,BD)
        bar(w,c,y1+.04,at,.022,b-a+.16,.08,.044,BD);bar(w,c,y0-.03,at,.03,b-a+.16,.06,.06,BD)
        if star:
            y=(y0+y1)/2-.02;s=min(b-a,y1-y0)*.34
            for rz,mt,oo in((0,BD,.016),(pi/4,BF,.018),(0,TQ,.024)):bar(w,c,y,at,oo,s*(1 if mt!=TQ else .42),s*(1 if mt!=TQ else .42),.010,mt,rz=rz)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at,1);col=W>1.1 and lo>-.2
        if col:orosi(w,a,b,lo,hi,at)
        else:lattice(w,a+.03,b-.03,lo+.03,hi-.03,at,-.05,.12)
        for e in(-1,1):bar(w,c+e*(W/2+.045),(lo+hi)/2,at,.014,.09,hi-lo+.02,.055,WOOD if col else BF)
        bar(w,c,hi+.05,at,.016,W+.18,.10,.06,WOOD if col else BF);bar(w,c,lo-.035,at,.03,W+.20,.06,.11,BD)
        if col:
            y0=lo+(U-lo if 0 else 0);nx=hi+.16;top=(3.42 if lo<U else RU-.52)
            if top-nx>.34:niche(w,a+.06,b-.06,nx,top,at,.22,False);[bar(w,c+s*(b-a)*.0,(nx+top)/2-.04,at,.020,.17,.17,.012,TQ,rz=pi/4) for s in(0,)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;inn=abs(at)<ZF-.1 and at>ZB+.1
        bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,BD)
        for e in(-1,1):bar(w,c+e*(W/2+.055),(lo+hi)/2,at,.016,.11,hi-lo,.055,WOOD)
        bar(w,c,hi+.06,at,.018,W+.26,.12,.06,WOOD)
        if inn and lo<U-.2:lattice(w,a,b,hi+.14,hi+.44,at,.022,.13);bar(w,c,hi+.49,at,.022,W+.20,.07,.06,WOOD)
    # ---- to the lane: a plain clay wall, and all the work at the door: a pointed arch of brick with a tiled edge, a bench on either side
    z=ZF;f=ogee(-1.12,1.12,3.62,.95);fill(g(EXT,BF),BF,True,z+.30,z,-1.12,1.12,3.80,f,17)
    for e in(-1,1):
        bar(2,e*1.32,1.90,z,.15,.40,3.80,.30,BF);bar(2,e*1.32,1.95,z,.306,.24,3.3,.012,PL_)
        for i in range(12):bar(2,e*1.32,.44+.26*i,z,.316,.135,.135,.010,(TQ,CB_)[i%2],rz=pi/4)
        B(.62,.44,.46,(e*1.32,.20,z+.53),BF);B(.70,.07,.54,(e*1.32,.45,z+.53),BD)
    bar(2,0,3.96,z,.16,3.10,.32,.34,BF);tiles(2,-1.50,1.50,3.96,z,.332,.19);bar(2,0,4.16,z,.19,3.26,.08,.42,BD);bar(2,0,2.98,z,.045,1.86,.70,.03,PL_)
    for i,x in enumerate((-.62,-.31,0,.31,.62)):
        for rz,mt,oo,s in((0,TQ,.064,.20),(pi/4,CRM,.066,.20),(0,CB_,.072,.085)):bar(2,x,2.90+.10*(2-abs(i-2)),z,oo,s,s,.006,mt,rz=rz)
    for x in(-1.86,1.86):B(.03,.03,.24,(x,2.44,z+.12),'black');B(.16,.03,.16,(x,2.35,z+.22),'black');B(.12,.25,.12,(x,2.21,z+.22),'brass');B(.16,.03,.16,(x,2.07,z+.22),'black')
    bar(2,0,U-.06,z,.014,2*X,.10,.03,BF);crest(2,-X,X,RU,z)
    bar(0,0,RB-.03,ZB,-.06,2*X,.07,.30,BF)
    # ---- the court: brick arcades, tiles, crests
    for w,at in((3,-CX),(1,CX)):
        s=1 if w==3 else -1
        tiles(w,CB,CF,3.58 if 0 else 3.64,at,0,.17);crest(w,CB,WM,PT,at);crest(w,WM,PF-.2,RU,at)
        for c0,c1 in((-4.90,-4.76),(-3.48,-3.31),(-2.03,-1.86),(-.58,-.12),(1.16,1.26),(2.54,3.16)):bar(w,(c0+c1)/2,1.70,at,.022,max(.10,c1-c0-.02),3.42,.044,BF)
        bar(w,(CB+CF)/2,-.06,at,.04,CF-CB,.12,.08,BD);bar(w,(CB+CF)/2,YK+.10,at,.014,CF-CB,.22,.028,'brick')
        for i in range(5):u=CB+(CF-CB)*(i+.5)/5;abs(u+.87)<2.6 and niche(w,u-.42,u+.42,YK+.34,-.24,at,.30)
        for y in(U+.10,):bar(w,(WM+CF)/2,y,at,.02,CF-WM,.07,.04,BD)
        B(.20,.06,WM-CB,(s*-(CX+.02) if 0 else -s*(CX+.05),PT+.0,(CB+WM)/2),BD)
        L=WM-CB;zm=(CB+WM)/2;B(.17,1.10,L,(-s*(X-.10),U+.55,zm),'skin');B(.26,.06,L,(-s*(X-.10),PT+.02,zm),BD);B(.13,1.08,L,(-s*(CX+.08),U+.54,zm),'skin')   # the inner faces of the parapets
        # parapet of the terrace toward the back
        B(X-CX-.14,1.10,.16,(-s*(CX+.14+X)/2,U+.55,CB+.02),'skin');B(X-CX-.14,.06,.24,(-s*(CX+.14+X)/2,PT+.02,CB+.02),BD)
        B(X-CX,.06,.26,(-s*(CX+X)/2,RU+.0,WM+.02),BD)
    for w,at in((2,CB),(0,CF)):
        bar(w,0,-.06,at,.04,2*FX0-.02,.12,.08,BD);bar(w,0,YK+.10,at,.014,2*FX0-.02,.22,.028,'brick')
    for c in(-1.62,-.54,.54,1.62):niche(0,c-.40,c+.40,YK+.34,-.24,CF,.30)
    # ---- the porch and the gallery over it
    XP=(-3.66,-2.37,-.86,.86,2.37,3.66);zc=CF+.12
    for x in XP:
        w_=.18 if abs(x)>3 else .22;x_=x if abs(x)<3 else np.sign(x)*3.67;B(w_,3.06,.24,(x_,1.53,zc),BF);B(w_+.06,.16,.30,(x_,.08,zc),BD);B(w_+.05,.07,.29,(x_,2.0,zc),BD)
        t.lathe([(0,0),(.095,0),(.095,.05),(.066,.08),(.074,.20),(.062,.30),(.052,1.90),(.062,1.94),(.062,1.97),(.052,2.0),(.085,2.10),(.085,2.14),(0,2.14)],(x_,U+.02,zc),12,WOOD)
        for L,h in((.34,.07),(.58,.07)):B(L if abs(x)<3 else .18,h,.13,(x_,U+(2.20 if L<.5 else 2.27),zc),DK)
    for a,b in zip(XP,XP[1:]):
        a_,b_=a+(.11 if abs(a)<3 else .08),b-(.11 if abs(b)<3 else .08);fill(g(EXT,BF),BF,True,zc+.10,zc-.10,a_,b_,3.06,ogee(a_,b_,3.06,.52),15);fill(g(EXT,WOOD),WOOD,True,zc+.022,zc-.022,a_+.0,b_-.0,U+2.31,ogee(a_,b_,U+2.31,.30),13)
        if abs(a+b)/2<2:
            c=(a_+b_)/2;L=b_-a_;B(L,.07,.16,(c,.93,zc),BD);B(L,.10,.14,(c,.05,zc),BF);m=max(3,round(L/.22))   # a pierced parapet of brick
            for i in range(m):
                for j in range(4):(i+j)%2==0 and B(L/m,.20,.10,(a_+L/m*(i+.5),.20+.20*j,zc),(BF,BD)[j%2])
        c=(a+b)/2;L=b-a-.10;lattice(0,a+.06,b-.06,U+.12,U+.90,zc,0,.155,WOOD,.022);B(b-a,.06,.09,(c,U+.96,zc),DK)
    B(2*CX,.56,.30,(0,3.34,zc),BF);tiles(0,-CX,CX,3.36,zc-.15,0,.20);B(2*CX,.05,.36,(0,U-.055,zc),BD)
    B(2*CX,.24,.20,(0,U+2.43,zc),WOOD);bar(0,0,U+2.64,zc-.10,0,2*CX,.18,.16,DK);bar(0,0,RU-.34,CF-.10,.0,2*CX,.66,.06,'skin');crest(0,-CX,CX,RU,CF-.10)
    B(2*CX,.05,PF-CF,(0,3.10,(PF+CF)/2),PL_);B(2*CX,.05,PF-CF,(0,U+2.72,(PF+CF)/2),PL_)
    for i in range(12):
        x=-CX+2*CX*(i+.5)/12;B(.09,.10,PF-CF-.2,(x,U+2.64,(PF+CF)/2+.08),WOOD);B(.09,.09,PF-CF-.2,(x,3.03,(PF+CF)/2+.08),WOOD)
    tiles(0,-CX,CX,2.93,PF,0,.16)
    # ---- the summer hall: one high arch between two low ones, a pointed vault of white plaster ribs behind it
    P0,P1=1.86,2.36;zf=CB-.02;zb=zf-.46;M=g(EXT,BF)
    for s in(-1,1):
        B(P1-P0,TF,.46,(s*(P0+P1)/2,TF/2,(zf+zb)/2),BF);B(CX-3.62,3.0,.46,(s*(3.62+CX)/2,1.5,(zf+zb)/2),BF)
        a,b=sorted((s*P1,s*3.62));fill(M,BF,True,zf,zb,a,b,3.02,ogee(a,b,2.96,.55),13);B(CX-P1,TR+.12-3.0,.46,(s*(P1+CX)/2,(TR+.12+3.0)/2,(zf+zb)/2),BF)
        niche(2,min(s*2.52,s*3.60),max(s*2.52,s*3.60),3.42,4.95,zf,.50);tiles(2,min(s*P1,s*CX),max(s*P1,s*CX),5.34,zf,0,.22);bar(2,s*(P1+CX)/2,3.16,zf,.03,CX-P1,.10,.06,BD)
        bar(2,s*2.11,2.6,zf,.012,.30,4.6,.024,PL_)
        for i in range(17):bar(2,s*2.11,.50+.27*i,zf,.030,.15,.15,.010,(TQ,CB_)[i%2],rz=pi/4)
        crest(2,min(s*P1,s*(CX+.14)),max(s*P1,s*(CX+.14)),TR+.14,zf)
    fh=ogee(-P0,P0,4.62,1.75);fill(M,BF,True,zf,zb,-P0,P0,TF,fh,33);tiles(2,-P0,P0,5.62,zf,0,.30);crest(2,-P1-.04,P1+.04,TF+.06,zf,.14)
    fr=ogee(-P0+.02,P0-.02,4.60,1.73);W2=np.linspace(-P0+.02,P0-.02,41)
    for u,v in zip(W2,W2[1:]):   # a raised edge of turquoise along the high arch
        a,b=np.array((u,fr(u)+.10,zf)),np.array((v,fr(v)+.10,zf));strut(g(EXT,TQ),TQ,a+(0,0,.02),b+(0,0,.02),np.array((0,0,1.)),.07,.03)
    for s in(-1,1):   # spandrels: a star of tiles in each corner
        for rz,mt,oo,q in((0,TQ,.012,.34),(pi/4,TQ,.012,.34),(0,CRM,.020,.20),(pi/4,CRM,.020,.20),(pi/8,CB_,.028,.11)):bar(2,s*1.42,4.86,zf,oo,q,q,.014,mt,rz=rz)
    V=[];F=[];N=[];zs=np.linspace(TB,zb,9);xs=P0*np.sin(np.linspace(-pi/2,pi/2,33));fv=ogee(-P0,P0,4.70,1.75,.0);yv=[fv(x) for x in xs]
    for i in range(len(xs)-1):
        n=np.array((yv[i+1]-yv[i],-(xs[i+1]-xs[i]),0));n/=np.linalg.norm(n)
        for j in range(len(zs)-1):
            k=len(V);V+=[(xs[i],yv[i],zs[j]),(xs[i+1],yv[i+1],zs[j]),(xs[i+1],yv[i+1],zs[j+1]),(xs[i],yv[i],zs[j+1])];N+=[n]*4;c=np.cross(np.subtract(V[k+1],V[k]),np.subtract(V[k+2],V[k]));F+=[[k,k+1,k+2],[k,k+2,k+3]] if c@n>0 else [[k,k+2,k+1],[k,k+3,k+2]]
    g(EXT,PL_).add(PL_,np.array(V),np.array(F),np.zeros((len(V),2)),(1,1,1),np.array(N,float))
    zc4=(TB,-8.42,-6.90,zb+.05);zm=(TB+zb)/2;LZ=zb-TB
    for q in(0,1,2,3):   # flat ribs across the vault, and crossing ribs that make diamonds between them
        for i in range(0,32,2):a,b=np.array((xs[i],yv[i]-.02,zc4[q])),np.array((xs[i+2],yv[i+2]-.02,zc4[q]));d=b-a;strut(M,BF,a,b,np.array((d[1],-d[0],0))/np.hypot(d[0],d[1]),.16,.03)
    Y=lambda x:float(np.interp(x,xs,yv))
    for z0,z1 in zip(zc4,zc4[1:]):
        for s in(-1,1):
            for h_ in(0,1):
                T_=np.linspace(0,1,13);X_=s*(1.60-1.60*T_) if 0 else s*1.62*(1-T_);Z_=(z0+z1)/2+(z1-z0)/2*(1-T_)*(1 if h_ else -1)*0+(z1-z0)/2*T_*(1 if h_ else -1)
                for i in range(12):
                    a,b=np.array((X_[i],Y(X_[i])-.012,Z_[i])),np.array((X_[i+1],Y(X_[i+1])-.012,Z_[i+1]));strut(g(EXT,BD),BD,a,b,np.array((0,-1.,0)) if abs(X_[i])<1.2 else np.array((-s,-.3,0))/1.044,.05,.02)
    for s in(-1,1):   # two slender columns on either side carry arches along the vault; low flat ceilings beyond
        for z_ in(-8.42,-6.90):
            t.lathe([(0,0),(.19,0),(.19,.08),(.13,.12),(.13,.30),(.105,.34),(.095,2.05),(.115,2.10),(.115,2.14),(.10,2.18),(.19,2.36),(.19,2.44),(0,2.44)],(s*2.02,0,z_),14,PL_)
        for a,b in((TB,-8.42-.10),(-8.42+.10,-6.90-.10),(-6.90+.10,zb)):fill(g(EXT,PL_),PL_,False,s*2.02+.13,s*2.02-.13,a,b,3.30,ogee(a,b,2.98,.55),13)
        for z_ in(-8.42,-6.90):B(.26,.90,.24,(s*2.02,2.86,z_),PL_)
        B(.26,.10,LZ,(s*2.02,3.30,zm),BD);B(CX-2.12,.06,LZ,(s*(2.12+CX)/2,3.22,zm),PL_);w=3 if s<0 else 1
        for i in range(5):z_=TB+LZ*(i+.5)/5;B(CX-2.2,.09,.10,(s*(2.15+CX)/2,3.15,z_),WOOD)
        tiles(w,TB,zb,2.98,s*CX,0,.17);bar(w,zm,.09,s*CX,.012,LZ,.18,.024,'brick') if 0 else None
    bar(2,0,4.0 if 0 else 3.42,TB,.012,2*2.0,.10,.03,BD)
    niche(2,-.95,.95,.02,2.75,TB,.80,False);niche(2,-1.75,-1.15,.95,2.40,TB,.32);niche(2,1.15,1.75,.95,2.40,TB,.32);niche(2,-3.45,-2.45,.95,2.40,TB,.42)
    bar(2,0,1.02,TB,.034,1.10,1.50,.012,'black#2c241c');lattice(2,-.55,.55,.27,1.77,TB,.062,.13,WOOD,.020);[bar(2,x,3.62+.0,TB,.02,.22,.22,.014,TQ,rz=pi/4) for x in(-.9,-.45,0,.45,.9)]   # where the air of the windcatcher comes in
    a,b=-1.86,1.86;c=0;L=b-a;zp=CB-.14   # a pierced parapet between the high piers
    B(L,.07,.18,(0,.93,zp),BD);B(L,.10,.16,(0,.05,zp),BF)
    for i in range(16):
        for j in range(4):(i+j)%2==0 and B(L/16,.20,.12,(a+L/16*(i+.5),.20+.20*j,zp),(BF,BD)[j%2])
    B(FX0-P1,.96,.40,(FX0/2+P1/2,.48,CB-.24),BF);B(FX0-P1,.96,.40,(-FX0/2-P1/2,.48,CB-.24),BF)
    B(2*CX+.28,.05,.24,(0,TR+.03,TB-.04),BD);[B(.24,.05,CB-TB,(s*(CX+.05),TR+.03,(TB+CB)/2),BD) for s in(-1,1)]
    # ---- the windcatcher: a tower with tall openings on all four sides
    zw,dz=(BZ0+BZ1)/2,BZ1-BZ0;ys=BT-2.7;B(2*BX,ys-U,dz,(0,(U+ys)/2,zw),'skin');B(2*BX+.10,.09,dz+.10,(0,ys-.30,zw),BD);B(2*BX+.10,.09,dz+.10,(0,ys,zw),BF)
    B(1.30,2.6,1.36,(0,ys+1.3,zw),'black#2c241c');B(.10,2.5,dz-.06,(0,ys+1.25,zw),'skin');B(2*BX-.06,2.5,.10,(0,ys+1.25,zw),'skin')
    for sx in(-1,1):
        for sz in(-1,1):B(.22,2.5,.22,(sx*(BX-.11),ys+1.25,zw+sz*(dz/2-.11)),'skin')
    for i in range(1,5):
        q=-BX+.11+(2*BX-.22)*i/5;[B(.075,2.5,.20,(q,ys+1.25,zw+s*(dz/2-.10)),BF) for s in(-1,1)];q=-dz/2+.11+(dz-.22)*i/5;[B(.20,2.5,.075,(s*(BX-.10),ys+1.25,zw+q),BF) for s in(-1,1)]
    for w,at,h_ in((2,BZ1,BX),(0,BZ0,BX),(3,BX,dz/2),(1,-BX,dz/2)):
        c=0 if w in(0,2) else zw;e=np.linspace(c-h_+.11,c+h_-.11,6)
        for a_,b_ in zip(e,e[1:]):q0=pt(w,0,0,at,-.02);k=q0[2] if w in(0,2) else q0[0];q1=pt(w,0,0,at,-.14);k1=q1[2] if w in(0,2) else q1[0];fill(g(EXT,BF),BF,w in(0,2),k,k1,a_+.02,b_-.02,ys+2.5,ogee(a_+.02,b_-.02,ys+2.42,.24),7)
    B(2*BX+.04,.24,dz+.04,(0,ys+2.62,zw),BF);B(2*BX+.22,.08,dz+.22,(0,ys+2.78,zw),BD);B(2*BX+.02,.10,dz+.02,(0,ys+2.87,zw),'skin')
    for y in(ys+.9,ys+1.7):[B(.60,.055,.055,(s*(BX+.14),y,zw+d),DK) for s in(-1,1) for d in(-.5,.5)]
    for y,q,h_ in((U+1.71,.46,3.42),):B(q,h_,.62,(6.72,y,-2.62),'skin');B(q+.12,.08,.74,(6.72,U+3.42,-2.62),BD);[B(.10,.30,.10,(6.72+sx*.15,U+3.60,-2.62+sz*.22),BF) for sx in(-1,1) for sz in(-1,1)];B(q+.10,.07,.72,(6.72,U+3.78,-2.62),BD);B(.20,.02,.34,(6.72,U+3.47,-2.62),'black')   # the chimney of the study
    # ---- low domes over the two rooms at the back
    for s in(-1,1):t.lathe([(1.36*cos(a),.80*sin(a)) for a in np.linspace(0,pi/2,9)],(s*5.45,RL+.0,-7.4),28,'skin');t.lathe([(1.44,0),(1.44,.10),(1.34,.12),(1.34,0)],(s*5.45,RL,-7.4),28,BF);t.lathe([(0,0),(.09,0),(.05,.10),(.08,.17),(0,.26)],(s*5.45,RL+.78,-7.4),10,TQ)
    # ---- steps
    B(3.2,.40,1.06,(0,-.02-.20,9.14+.53),'brick');t.steps(-1.2,1.2,10.2,1,2,'brick');B(1.7,.40,1.16,(1.75,-.02-.20,-12.14-.58),'brick');t.steps(1.0,2.5,-13.3,-1,2,'brick')
    for w,u,at,y in((0,-5.6,ZB,RB),(0,4.6,ZB,RB),(2,-6.4,ZF,RU),(2,6.4,ZF,RU)):bar(w,u,y-.22,at,.24,.13,.05,.56,'terra');[bar(w,u+e*.055,y-.18,at,.24,.022,.07,.56,'terra') for e in(-1,1)]
def groin(m,mat,x0,x1,z0,z1,y,sp,cr,n=12):   # two round vaults through each other
    f=vaulth(x0,x1,z0,z1,sp,cr);t=np.sin(np.linspace(-pi/2,pi/2,n+1))*.5+.5;xs,zs=x0+(x1-x0)*t,z0+(z1-z0)*t;V=[];F=[]
    for u in range(n):
        for v in range(n):
            P=[(xs[p],y+f(xs[p],zs[o]),zs[o]) for p,o in((u,v),(u+1,v),(u+1,v+1),(u,v+1))];k=len(V);V+=P;F+=[[k,k+1,k+2],[k,k+2,k+3]] if (u<n/2)==(v<n/2) else [[k,k+1,k+3],[k+1,k+2,k+3]]
    V=np.array(V);F=np.array(F);T=V[F].reshape(-1,3);N=np.cross(T[1::3]-T[0::3],T[2::3]-T[0::3]);up=N[:,1]>0;I=np.arange(len(T)).reshape(-1,3);I[up]=I[up][:,::-1];N[up]*=-1;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    m.add(mat,T,I,np.zeros((len(T),2)),(1,1,1),smooth(T,np.repeat(N,3,0)))
def star8(m,mat,x,y,z,r,w=.045,h=.03):   # an eight-pointed star of flat laths under a ceiling
    p=[(x+(r if i%2==0 else r*.70)*cos(i*pi/8),z+(r if i%2==0 else r*.70)*sin(i*pi/8)) for i in range(17)]
    for a,b in zip(p,p[1:]):L=np.hypot(b[0]-a[0],b[1]-a[1]);vic.bx(m,mat,L+.02,h,w,((a[0]+b[0])/2,y-h/2,(a[1]+b[1])/2),ry=-np.arctan2(b[1]-a[1],b[0]-a[0]),r=.004,seg=.5)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];cx,cz=(x0+x1)/2,(z0+z1)/2;P4=g((r,4),'plast')
        bays=dict(entry=(1,1),dalan=(1,3),main=(1,1),music=(1,1),kitchen=(2,1),hallb=(3,1)).get(n)
        if n=='sard':
            ed=(x0,-2.3,0.,2.3,x1)
            for a,b in zip(ed,ed[1:]):   # low barrel vaults from front to back
                t=np.linspace(-1,1,13);xs=(a+b)/2+(b-a)/2*np.sin(t*pi/2);ys=y+1.96+.42*np.sqrt(np.clip(1-np.sin(t*pi/2)**2,0,1));V=[];F=[];N=[]
                for i in range(12):
                    nn=np.array((ys[i+1]-ys[i],-(xs[i+1]-xs[i]),0));nn/=np.linalg.norm(nn)
                    for j in range(5):
                        za,zb=z0+(z1-z0)*j/5,z0+(z1-z0)*(j+1)/5;k=len(V);V+=[(xs[i],ys[i],za),(xs[i+1],ys[i+1],za),(xs[i+1],ys[i+1],zb),(xs[i],ys[i],zb)];N+=[nn]*4;c=np.cross(np.subtract(V[k+1],V[k]),np.subtract(V[k+2],V[k]));F+=[[k,k+1,k+2],[k,k+2,k+3]] if c@nn>0 else [[k,k+2,k+1],[k,k+3,k+2]]
                P4.add('plast',np.array(V),np.array(F),np.zeros((len(V),2)),(1,1,1),np.array(N))
            m=g((r,4),BF)
            for e in ed[1:-1]:vic.bx(m,BF,.18,.10,z1-z0,(e,y+1.95,cz),r=.004,seg=.6);[vic.bx(g((r,w),BF),BF,.18,1.92,.10,(e,y+.96,b),r=.004,seg=.6) for w,b in((0,z0+.05),(2,z1-.05))]
            continue
        if n in('celh','mech','store'):continue
        if bays:
            nx,nz=bays;sp,cr=(2.35,h-.03) if n not in('dalan','hallb') else (2.45,h-.03)
            for i in range(nx):
                for j in range(nz):a,b=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx;c,d=z0+(z1-z0)*j/nz,z0+(z1-z0)*(j+1)/nz;groin(P4,'plast',a,b,c,d,y,sp,cr)
            for w in range(4):
                al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);k_=g((r,w),BF);x=lo   # a course of brick along the foot of the wall
                for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                    if p-x>.02:vic.bx(k_,BF,p-x,.16,.018,((x+p)/2,y+.08,b+s*.009) if al else (b+s*.009,y+.08,(x+p)/2),ry=0 if al else pi/2)
                    x=k
            if n in('entry','main','music'):m=g((r,4),'white');star8(m,'white',cx,y+h-.02,cz,.52);star8(g((r,4),TQ),TQ,cx,y+h-.03,cz,.24,.03,.02)
            continue
        wet=n.startswith('bath');fine=n in('winter','dining','mirror','study','bala','three','four')
        for w in range(4):
            al=w in(0,2);L=(x1-x0) if al else (z1-z0);c=cx if al else cz;put(r,w,L,.07,.045,c,h-.035,.022,mt=PL_)
            if not fine:continue
            put(r,w,L,.045,.055,c,h-.24,.027,mt=PL_);put(r,w,L,.17,.018,c,h-.135,.009,mt=PL_);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;k=max(3,round(L/.24));m=g((r,w),'white');m2=g((r,w),TQ if n!='mirror' else 'mirror');mt2=TQ if n!='mirror' else 'mirror'
            for i in range(k):
                u=c-L/2+L*(i+.5)/k;pp=lambda o:(u,y+h-.135,b+s*o) if al else (b+s*o,y+h-.135,u)
                for z in(0,pi/4):vic.bx(m,'white',*((.095,.095,.010) if al else (.010,.095,.095)),pp(.022),**(dict(rz=z) if al else dict(rx=z)))
                vic.bx(m2,mt2,*((.040,.040,.006) if al else (.006,.040,.040)),pp(.030),**(dict(rz=pi/4) if al else dict(rx=pi/4)))
        if fine:   # plaster laths on the ceiling: a field of stars; in the mirror room small mirrors between them
            m=g((r,4),'white');nx=max(2,round((x1-x0-.3)/1.15));nz=max(2,round((z1-z0-.3)/1.15));dx,dz=(x1-x0-.3)/nx,(z1-z0-.3)/nz;ry=min(dx,dz)*.47
            for i in range(nx):
                for j in range(nz):
                    xx,zz=x0+.15+dx*(i+.5),z0+.15+dz*(j+.5);star8(m,'white',xx,y+h,zz,ry)
                    if n=='mirror':
                        mm=g((r,4),'mirror')
                        for a in range(8):t=a*pi/4;vic.bx(mm,'mirror',.13,.008,.13,(xx+ry*.44*cos(t),y+h-.012-.004*(a%2),zz+ry*.44*sin(t)),ry=pi/4-t,rx=.05*(-1)**a,r=.001,seg=.5)
                        star8(mm,'mirror',xx,y+h-.004,zz,ry*.24,.05,.014)
                    else:star8(g((r,4),TQ),TQ,xx,y+h-.004,zz,ry*.30,.022,.016)
            for i in range(nx+1):vic.bx(m,'white',.05,.025,z1-z0,(x0+.15+dx*i,y+h-.0125,cz),r=.003,seg=.6)
            for j in range(nz+1):vic.bx(m,'white',x1-x0,.025,.05,(cx,y+h-.0125,z0+.15+dz*j),r=.003,seg=.6)
        if n=='mirror':   # a belt of small mirrors round the walls, set in plaster
            for w in range(4):
                al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);k_=g((r,w),'mirror');kp=g((r,w),'white');no=[(a1,b1) for rr,ww,a1,b1,l1,h1,*_ in WIN if rr==r and ww==w];x=lo;L=hi-lo;k=round(L/.21)
                for i in range(k):
                    u=lo+L*(i+.5)/k
                    if any(p-.10<u<q_+.10 for p,q_ in no):continue
                    for yy,e in((2.86,0),(2.72,1)):
                        uu=u+(L/k/2 if e else 0)
                        if uu>hi-.06:continue
                        pp=(uu,y+yy,b+s*.012) if al else (b+s*.012,y+yy,uu);vic.bx(k_,'mirror',*((.135,.135,.012) if al else (.012,.135,.135)),pp,**(dict(rz=pi/4,ry=.06*(-1)**i) if al else dict(rx=pi/4,ry=.06*(-1)**i)),r=.001,seg=.5)
REG=dict(n='Persian courtyard house',model='Persian courtyard house',style='Persian',look=10,after='tashk',heat='AC',tp="[('bt_wood',None)]",ent=['entry',0,8.2,0],
 note='Nobody at the door can look in: you step into a small entry room, turn, and only then come out on the court. The court lies below the street, where the air is cooler. The tall open hall at the back is for summer, the rooms behind colored glass are for winter, and the tower on the roof catches the wind and sends it down to a cellar room with a pool.',
 hs=dict(sky='sky2',yr=1885,sz='Large',d='A family house in the manner of central Iran: plain walls to the lane, and inside a sunken court with a long pool, fig and pomegranate. A high arched hall stands open for summer, winter rooms glow behind wooden lattices of colored glass, a cool vaulted room waits in the cellar, and a windcatcher rises over the roof.'),
 lot="""n='Persian courtyard house',D=20.6,gy=.45,dx=9.9,px=0,front=(0,11.2),drive=(-1.5,1.4),ground='sand',yard='persi',lab=11.4,letter='mterra',
  body=[(-7.14,7.14,-12.5,9.5)],flat=[(-1.6,1.6,9.48,10.56),(.9,2.6,-13.6,-12.48)],step=[(-1.2,1.2,10.54,11.14,-.02,-.45),(1.0,2.5,-14.2,-13.58,-.45,-.02)],low=[],
  path=[(0,12.0),(0,10.9)],back=[],wstep=[(-1.3,1.3,10.5,11.2)],edge=[(-7.16,7.16,-12.52,9.52),(-1.65,1.65,9.48,10.6),(.85,2.65,-13.62,-12.48)],
  lamps=[(-1.86,9.8,2.2,.6),(1.86,9.8,2.2,.6)],park=[]""",
 yard="('binga',7.6,-7.6,P/2),('binre',7.6,-6.8,P/2),('binco',7.6,-6.0,P/2),('gmetr',7.3,-2.0,P/2),('acout',5.6,-13.2,P)")
PV={'ext.0':(.78,.62,.44),'ext.1':(.84,.70,.50),'ext.2':(.76,.62,.45),'ext.3':(.66,.52,.38)}
