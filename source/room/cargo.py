"""A home made of four shipping containers, 2012: two side by side at the bottom with the wall between them cut away, a third laid across the top that sticks out over both doors, and a small one at the end, with a deck between them. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.60,.47,.33);CON=(.50,.49,.47);WOO=(.50,.38,.27);G=0;EXT=11;BLOCKS=True;WOOD='black';U=2.9;H1,H2=2.55,2.5;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=H1,tx=.07,u0=.73,hdri='je_gray_park',style='cargo',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,12,11.5],path=[-.3,0,10.4],foot=[-.3,-.6,6.0,8.0],rooms=[
 R('hall','Stair hall',-.94,1.26,-2.30,2.30,CON,0),R('living','Living room',-5.96,-1.06,.06,2.30,FLO,pi/2),R('kitchen','Kitchen and table',-5.96,-1.06,-2.30,-.06,CON,pi/2),R('work','Workshop',1.38,5.96,-.80,2.30,CON,-pi/2),
 R('wash','Shower and laundry',3.02,5.96,-2.30,-.92,CON,-pi/2),R('mech','Mechanical room',1.38,2.90,-2.30,-.92,CON,.2),
 R('over','Upstairs hall',-.94,1.26,-2.98,1.90,FLO,0,U,H2),R('main','Bedroom over the front door',-.94,1.26,2.02,5.96,FLO,pi,U,H2),R('dress','Closet',-.94,1.26,-4.10,-3.10,FLO,0,U,H2),R('bath','Bath with a big window',-.94,1.26,-5.96,-4.22,CON,0,U,H2),
 R('two','Bedroom across the deck',-5.96,-3.76,-2.91,2.91,FLO,0,U,H2),
 R('porch','Front porch',-1.08,1.40,2.44,6.0,WOO,0,G,2.7),R('deck','Front deck',-6.1,-1.20,2.44,5.2,WOO,pi/2,G,2.7),R('patio','Back patio',-1.08,1.40,-6.0,-2.44,CON,pi,G,2.7),R('roof','Roof deck',-3.62,-1.08,-2.30,2.30,WOO,.4,U,2.4)],
 win=[(1,1,.55,1.85,.50,2.20,1),(1,2,-2.1,-1.35,1.15,2.2,1),(2,0,-4.9,-2.3,1.12,2.0,3),(2,1,-1.9,-.5,1.12,2.1,1),(3,2,2.2,5.2,.45,2.25,3),(3,3,-.2,1.7,.95,2.2,2),(4,0,4.7,5.4,1.5,2.1,1),(5,0,1.8,2.4,1.6,2.1,1),
  (6,1,-.5,1.4,.60,2.1,2),(6,3,.1,1.2,1.25,2.1,1),(7,2,-.80,1.12,.25,2.28,2),(7,3,3.3,4.7,1.1,2.0,2),(7,1,3.3,4.7,1.1,2.0,2),(9,0,-.60,.90,.95,2.2,1),
  (10,2,-5.72,-4.0,.30,2.2,2),(10,0,-5.72,-4.0,.95,2.1,2),(10,1,-.8,.8,1.2,2.0,2),(10,3,.5,1.9,.9,2.1,2)],
 doors=[(0,1,.45,2.05,2.2),(0,2,-1.6,-.65,2.12),(1,2,-5.5,-1.5,2.25),(0,3,1.52,2.28,2.05),(3,4,3.5,4.25,2.05),(3,5,1.7,2.45,2.05),(0,11,-.80,.12,2.15),(0,13,-.80,.12,2.15),(1,12,-4.9,-2.5,2.25),
  (6,7,-.80,.05,2.05),(6,8,-.80,.0,2.05),(8,9,-.80,.0,2.05),(6,14,-1.9,-1.0,2.1),(10,14,-1.2,-.3,2.1)],
 out={11:(5,),12:(5,),13:(5,),14:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=.34,x1=1.26,z0=-2.06,z1=1.50,ax=1,s=-1,n=14,well=[.34,1.26,-2.06,1.20],mt='oak',flip=1,rail=1,frame='black')])
XX,ZZ=6.1,2.44;TG=2.80;CX0,CX1,CZ=-1.08,1.40,6.1;DX,DZ=-3.62,3.05;YU=2.72;TC=U+H2+.18;YB=-.16
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-XX,XX,-ZZ),(1,-ZZ,ZZ,-XX),(2,-XX,XX,ZZ),(3,-ZZ,ZZ,XX)):W(w,0,a,b,YB,TG,at)
    for w,a,b,at in((0,CX0,CX1,-CZ),(1,-CZ,CZ,CX0),(2,CX0,CX1,CZ),(3,-CZ,CZ,CX1)):W(w,1,a,b,YU,TC,at)
    for w,a,b,at in((0,-XX,DX,-DZ),(1,-DZ,DZ,-XX),(2,-XX,DX,DZ),(3,-DZ,DZ,DX)):W(w,3,a,b,YU,TC,at)
    top=lambda x0,x1,z0,z1,y,n=1:s.PL.append((EXT,22,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,float(n),0),ROOF,[]))
    top(DX,CX0,-ZZ,ZZ,TG);top(CX1,XX,-ZZ,ZZ,TG);top(CX0,CX1,-CZ,CZ,TC);top(-XX,DX,-DZ,DZ,TC)
    for a,b in((ZZ,CZ),(-CZ,-ZZ)):top(CX0,CX1,a,b,YU,-1)
    for a,b in((ZZ,DZ),(-DZ,-ZZ)):top(-XX,DX,a,b,YU,-1)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def cube(x0,x1,y0,y1,z0,z1,ends=(1,1)):   # the steel frame of one container: posts, rails and the eight corner blocks
        p=.15;o=.022
        for x in(x0,x1):
            for z in(z0,z1):
                sx=1 if x==x0 else -1;sz=1 if z==z0 else -1;B(p,y1-y0-.30,p,(x+sx*(p/2-o),(y0+y1)/2,z+sz*(p/2-o)))
                for y in(y0+.075,y1-.075):
                    B(.19,.15,.19,(x+sx*(.095-o-.01),y,z+sz*(.095-o-.01)),'black')
        for y,h in((y0+.07,.13),(y1-.055,.10)):
            for z in(z0,z1):
                sz=1 if z==z0 else -1
                for a,b in(((x0+.16,.32),(1.28,x1-.16)) if z==0 and y>1 and y1<3 else((x0+.16,x1-.16),)):B(b-a,h,.10,((a+b)/2,y,z+sz*(.05-o)))   # open where the stairs go up
            for x in(x0,x1):sx=1 if x==x0 else -1;B(.10,h,z1-z0-.32,(x+sx*(.05-o),y,(z0+z1)/2))
    # where the two at the bottom touch there is a seam
    cube(-XX,XX,YB,TG,0,ZZ);cube(-XX,XX,YB,TG,-ZZ,0) if 0 else None
    for x in(-XX,XX):s=1 if x<0 else -1;B(.15,TG-YB-.30,.30,(x+s*.053,(YB+TG)/2,0));[B(.19,.15,.19,(x+s*.063,y,z),'black') for y in(YB+.075,TG-.075) for z in(-ZZ+.063,-.105)];B(.15,TG-YB-.30,.15,(x+s*.053,(YB+TG)/2,-ZZ+.053))
    for y,h in((YB+.07,.13),(TG-.055,.10)):
        B(2*XX-.32,h,.10,(0,y,-ZZ+.028))
        for x in(-XX,XX):s=1 if x<0 else -1;B(.10,h,ZZ-.46,(x+s*.028,y,-ZZ/2-.02))
    cube(CX0,CX1,YU,TC,-CZ,CZ);cube(-XX,DX,YU,TC,-DZ,DZ)
    t.lathe([(0,0),(.095,0),(.095,1.30),(.14,1.36),(.14,1.42),(.02,1.54),(0,1.54)],(5.75,2.72,1.72),14,'black');t.lathe([(0,0),(.20,0),(.105,.10),(0,.10)],(5.75,2.79,1.72),14,'black')   # the flue of the wood stove
    # the closed cargo doors of the back one, with their rods and handles
    x=XX
    for z0,z1 in((-ZZ+.14,-ZZ/2-.03),(-ZZ/2-.01,-.17)):
        c=(z0+z1)/2
        for z in(z0+.03,z1-.03):B(.05,2.52,.06,(x+.012,1.31,z))
        for y in(.08,1.31,2.54):B(.05,.07,z1-z0-.08,(x+.012,y,c))
        for z in(c-.24,c+.24):
            t.lathe([(0,.02),(.019,.02),(.019,2.60),(0,2.60)],(x+.075,0,z),8,'black');[B(.07,.07,.09,(x+.045,y,z),'black') for y in(.10,.95,1.75,2.52)];B(.03,.035,.40,(x+.10,1.12,z+.14*(1 if z>c else -1)),'black');B(.05,.10,.05,(x+.06,1.12,z+.33*(1 if z>c else -1)),'black')
        e=z0 if z0<-2 else z1;[B(.10,.13,.05,(x+.03,y,e),'black') for y in(.25,.95,1.75,2.40)]
    # windows and doors in deep black steel frames
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.02,b-.02):bar(w,q,m,at,-.07,.045,hi-lo,.035,'black')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,'black')
        n=max(1,round(W/.95))
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.07,.045,hi-lo,.035,'black')
        for q in(a-.025,b+.025):bar(w,q,m,at,.045,.05,hi-lo+.10,.13,'black')
        for y in(lo-.025,hi+.025):bar(w,c,y,at,.045,W+.0,.05,.13,'black')
        if W>2 and at>0 or (w==2 and lo>U and at>5):bar(w,c,hi+.10,at,.28,W+.30,.05,.56,'black')   # a steel brow against the sun
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.18,'black')
        for q in(a-.025,b+.025):bar(w,q,(lo+hi)/2,at,.03,.05,hi-lo,.10,'black')
        bar(w,c,hi+.025,at,.03,b-a+.10,.05,.10,'black')
    # strip foundations of concrete
    B(2*XX-.30,.32,2*ZZ-.30,(0,-.32,0),'stonef')
    for x in(-XX+.35,-2.0,2.0,XX-.35):[B(.55,.32,.40,(x,-.32,q*(ZZ-.12)),'stonef') for q in(-1,1)]
    # slanted steel legs under the two ends that stick out
    for q in(-1,1):
        for s_ in(-1,1):
            xc=.16;h=YU-GY;a_=np.arctan2(.34,h);B(.09,np.hypot(h,.34),.09,(xc+s_*(1.05-.17),GY+h/2,q*5.78),'black',rz=s_*a_ if 0 else -s_*a_);B(.24,.03,.24,(xc+s_*(1.05-.34),GY+.46 if 0 else .013,q*5.78),'black')
        B(2.3,.12,.09,(.16,YU-.06,q*5.78),'black')
    # wooden decks: a fascia board, a shadow under it, steps all along the front
    for x0,x1,z0,z1 in((-6.1,-1.08,2.46,5.2),(-1.08,1.40,2.46,6.0)):
        cx,cz=(x0+x1)/2,(z0+z1)/2;B(x1-x0-.20,-GY-.16,z1-z0-.15,(cx,(GY-.16)/2,cz-.05),'black');B(x1-x0,.16,.035,(cx,-.095,z1+.012),'pine')
    B(.035,.16,2.74,(-6.112,-.095,3.83),'pine');B(.035,.16,3.54,(1.412,-.095,4.23),'pine');B(.035,.16,.80,(-1.092,-.095,5.6),'pine')
    B(.12,.04,2.74,(-1.14,-.021,3.82),'pine')
    B(2.5,.45,3.56,(.16,-.228,-4.22),'stonef')
    for x0,x1,z in((-.95,1.27,6.0),(-4.9,-2.3,5.2)):
        for i,y in enumerate((-.16,-.31)):B(x1-x0,.05,.36,((x0+x1)/2,y,z+.21+.32*i),'pine');[B(.05,y-.025-GY,.30,(u,(y-.025+GY)/2,z+.21+.32*i),'black') for u in(x0+.08,(x0+x1)/2,x1-.08)]
    for i,y in enumerate((-.15,-.30)):B(2.2,.15 if i else .30,.32,(.16,y-(.075 if i else .15),-6.0-.16-.32*i),'stonef')
    # the roof deck: cables between steel posts, a wooden rail on top
    for q in(-1,1):
        z=q*2.37;L=CX0-DX
        for x in np.linspace(DX+.06,CX0-.06,4):B(.045,1.08,.045,(x,U+.54-.05,z),'black')
        B(L-.02,.045,.10,((DX+CX0)/2,U+1.045,z),'oak');[B(L-.06,.010,.010,((DX+CX0)/2,U+.085+.097*i,z),'black') for i in range(10)];B(L-.0,.11,.05,((DX+CX0)/2,U-.045,q*2.33),'black')
    # lamps: steel tubes beside the doors that shine up and down
    for x,z,q in((.40,ZZ,1),(-5.4,ZZ,1),(.40,-ZZ,-1)):B(.10,.05,.06,(x,1.82,z+q*.03),'black');t.lathe([(0,1.66),(.052,1.66),(.052,1.98),(0,1.98)],(x,0,z+q*.10),14,'black');[t.lathe([(0,y),(.044,y),(.044,y+.03),(0,y+.03)],(x,0,z+q*.10),14,'lampg') for y in(1.632,1.978)]
    B(.06,.10,.05,(DX+.025,U+1.95,.16),'black');t.lathe([(0,U+1.80),(.05,U+1.80),(.05,U+2.10),(0,U+2.10)],(DX+.10,0,.16),14,'black');[t.lathe([(0,U+y),(.042,U+y),(.042,U+y+.03),(0,U+y+.03)],(DX+.10,0,.16),14,'lampg') for y in(1.772,2.098)]
    # a ladder on the end wall up to the roofs
    for z in(-1.35,-.95):B(.04,3.4,.04,(-XX-.14,4.05,z),'black');[B(.14,.03,.03,(-XX-.07,y,z),'black') for y in(2.95,4.2,5.4)]
    for y in np.arange(2.55,5.7,.30):B(.03,.03,.40,(-XX-.14,y,-1.15),'black')
    # rails of the solar panels
    for z in np.linspace(-5.2,-.6,5):B(2.0,.04,.05,(.16,TC+.03,z),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'black');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'black',p-x,.06,.010,pt((x+p)/2,.030,.005),ry=ry)
                x=k
            if n not in('mech','wash'):vic.bx(m,'black',hi-lo,.09,.022,pt((lo+hi)/2,h-.045,.011),ry=ry)   # the steel rail along the top of each side
        if n not in('mech','wash','bath'):   # a steel post in each corner
            for x,sx in((x0,1),(x1,-1)):
                for z,sz in((z0,1),(z1,-1)):vic.bx(g((r,1 if sx>0 else 3),'black'),'black',.05,h-.09,.05,(x+sx*.025,y+(h-.09)/2,z+sz*.025))
    ra=1;m=g((ra,0),'black')   # the beam where the two containers were cut open
    vic.bx(m,'black',4.0,.16,.20,(-3.5,2.25+.0,0)) if 0 else None
    for x in(-5.5,-1.5):vic.bx(m,'black',.09,2.25,.16,(x+(.045 if x<-3 else -.045),1.125,0))
    vic.bx(m,'black',3.82,.10,.16,(-3.5,2.20,0))
