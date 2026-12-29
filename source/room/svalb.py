"""A row of pointed houses as on Svalbard, far north in the Arctic: three narrow gables side by side, each in a color of its own taken from the land around it, raised on wooden piles because the ground below is frozen all year. No cellar: a warm cellar would thaw the ground it stands on. Our own design."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
OAK=(.72,.60,.44);PIN=(.74,.62,.45);TIL=(.62,.64,.64);G=0;H1=2.50;U=2.80;KN=2.15;V=5.45;GY=-1.55;EXT=16;W_=.14
CS=(-5.4,0.,5.4);HW=2.70;SL=1.5;ZB,ZF=-4.2,4.2;Z0_,Z1_=ZB-W_,ZF+W_;XW=7.96+W_;E=U+KN+.28;YM=E+HW*SL;OV=.34;OZ=.42;BASE=-.40   # eaves, ridge, how far the roof stands out at the sides and at the ends, the underside of the floor
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
def gz(a,b,k,cap):h=(b-a)/2;c=(a+b)/2;t=k+SL*h;return [(-SL,0.,t+SL*c),(SL,0.,t-SL*c),(0.,0.,t-cap)]
A0,A1,B0,B1,C0,C1=-7.96,-2.76,-2.64,2.64,2.76,7.96;HV=3.60   # the three houses inside; the height of the bedrooms under their roofs
VA,VC=(gz(a,b,U+KN,KN+SL*2.6-HV) for a,b in((A0,A1),(C0,C1)));VS=gz(A0,A1,U+KN,KN+SL*2.6-2.45);VL=gz(B0,B1,U+KN,.50);HL=U+KN+SL*2.64-.50-V
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='svalb',midrail=False,rail='white',ground=1,gy=GY,lot=[0,-1,12,11],path=[0,0,10],foot=[0,-.6,9,6.6],clip=99.,cliptop=.02,rooms=[
 R('living','Living room',A0,A1,-.90,ZF,OAK,.5),R('lib','Study',A0,A1,ZB,-1.02,OAK,2.6),R('vest','Boot room',-1.0,B1,2.60,ZF,TIL,.05),R('hall','Stair hall',B0,B1,ZB,2.48,OAK,.05),R('wc','Guest bathroom',B0,-1.12,2.60,ZF,TIL,.0),
 R('kitchen','Kitchen and dining room',C0,C1,-.90,ZF,OAK,-.5),R('mech','Mechanical room',C0,5.20,ZB,-1.02,TIL,-2.6),R('laun','Laundry and drying room',5.32,C1,ZB,-1.02,TIL,-2.4),
 R('main','Main bedroom',A0,A1,-.90,ZF,PIN,.5,U,HV),R('dress','Dressing room',A0,-5.42,ZB,-1.02,PIN,2.6,U,2.45),R('mbath','Main bathroom',-5.30,A1,ZB,-1.02,TIL,2.6,U,2.45),R('land','Upstairs hall',B0,B1,ZB,2.30,PIN,.05,U,2.45),R('ubath','Bathroom',B0,B1,2.42,ZF,TIL,.0,U,2.40),
 R('two','Front bedroom',C0,C1,.06,ZF,PIN,-.5,U,HV),R('three','Back bedroom',C0,C1,ZB,-.06,PIN,-2.6,U,HV),R('loft','Northern lights lookout',-1.95,1.95,ZB,ZF,PIN,.0,V,HL),
 R('porch','Front steps',-1.35,1.35,Z1_+.02,5.80,PIN,.05,G,2.4),R('terr','Back deck',4.70,7.60,-6.5,Z0_-.02,PIN,pi,G,2.4)],
 win=[(0,2,-6.55,-4.25,.70,2.15,3),(0,1,1.90,3.40,.70,2.15,2),(1,1,-3.35,-2.15,.80,2.15,2),(1,0,-6.0,-4.8,.80,2.15,2),(2,2,1.25,2.05,.95,2.05,1),(4,2,-2.05,-1.45,1.15,2.05,1),(3,0,-2.48,-1.88,.95,2.05,1),
  (5,2,4.25,6.55,.70,2.15,3),(5,3,.55,2.15,1.05,2.15,2),(6,0,3.55,4.25,1.35,2.10,1),(7,0,6.85,7.55,1.10,2.10,1),(7,3,-3.0,-2.2,1.10,2.10,1),
  (8,2,-6.55,-4.25,.70,1.98,3),(8,2,-5.80,-5.0,2.55,3.35,1),(8,1,2.65,3.85,.75,1.90,2),(9,1,-3.0,-2.2,.85,1.90,1),(10,0,-4.40,-3.60,1.05,1.95,1),(11,0,-.80,.80,.80,1.98,2),(12,2,-1.0,1.0,1.00,1.98,2),
  (13,2,4.25,6.55,.70,1.98,3),(13,2,5.0,5.80,2.55,3.35,1),(13,3,1.30,2.80,.75,1.90,2),(14,0,4.45,6.35,.70,1.98,3),(14,0,5.0,5.80,2.55,3.35,1),(14,3,-2.85,-1.65,.75,1.90,2),
  (15,2,-.80,.80,.42,2.05,2),(15,0,-.80,.80,.42,2.05,2)],
 doors=[(0,3,1.35,2.30,2.10),(1,0,-6.55,-5.65,2.10),(2,3,-.50,.50,2.10),(2,16,-.50,.50,2.15),(7,17,5.55,6.50,2.10),(4,3,-2.30,-1.50,2.05),(5,3,.90,1.90,2.10),(6,3,-1.98,-1.13,2.05),(7,5,6.0,6.90,2.05),
  (8,11,.95,1.83,2.0),(9,8,-6.75,-5.90,2.0),(10,8,-4.45,-3.60,2.0),(11,12,.95,1.75,2.0),(11,13,1.25,2.13,2.0),(11,14,-1.45,-.57,2.0)],
 out={16:(5,),17:(5,)},bare=[],sky=[],stairs=[dict(a=3,b=11,x0=-1.70,x1=1.80,z0=ZB,z1=-3.22,ax=0,s=-1,n=15,well=[-1.70,1.60,ZB,-3.22],main=1),dict(a=11,b=15,x0=-.43,x1=.43,z0=-2.20,z1=1.0,ax=1,s=1,n=14,well=[-.43,.43,-1.95,1.0],rail=1)],
 vault={9:dict(p=VS,open=[]),10:dict(p=VS,open=[]),8:dict(p=VA,open=[]),13:dict(p=VC,open=[]),14:dict(p=VC,open=[]),15:dict(p=VL,open=[])})
rc=lambda x:YM-SL*min(abs(x-c) for c in CS)      # the top of the roof
MT=(0,1,3)   # which paint each house wears
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for k,c in enumerate(CS):
        a,b=c-HW,c+HW;m=MT[k];r=.92;T=lambda x:E+SL*(HW-abs(x-c))-.10;M=8.02
        for w,z in((0,Z0_),(2,Z1_)):
            W(w,m,a,b,BASE,E-.10,z);t=T(c-r);W(w,m,c-r,c+r,E-.10,M,z)   # below, then the middle of the gable, square, so that windows can be cut in it
            W(w,m,a,c-r+.004,E-.10,t,z,[(0,t-E+.10),(c-r+.004-a,0),(c-r+.004-a,t-E+.10)]);W(w,m,c+r-.004,b,E-.10,t,z,[(0,t-E+.10),(0,0),(b-c-r+.004,t-E+.10)]);t=T(c);W(w,m,c-r,c+r,M-.004,t,z,[(0,t-M+.004),(0,t-T(c-r)),(r,0),(2*r,t-T(c+r)),(2*r,t-M+.004)])
        for q in(-1,1):
            g=HW+(OV if k==(0 if q<0 else 2) else 0);s.slope((c,YM,Z0_-OZ),(0,0,1),Z1_-Z0_+2*OZ,(q*g,-g*SL,0),hypot(g,g*SL),(q*SL,1,0))
    for w,x,m in((1,-XW,MT[0]),(3,XW,MT[2])):W(w,m,Z0_,Z1_,BASE,E-.10,x)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gm=lambda mt:t.g(EXT,mt) if mt!='ext' else t.m
    def light(w,a,b,lo,hi,at,n):   # plain white frames, one light beside the other, a narrow one that opens
        c=(a+b)/2;m=(lo+hi)/2;h=hi-lo;t.sash(glass,w,a,b,lo,hi,at);l=(b-a)/n
        for i in range(n):
            x0=a+l*i;x1=x0+l;xc=(x0+x1)/2
            for q in(x0+.034,x1-.034):bar(w,q,m,at,-.060,.058,h-.02,.055)
            for q in(lo+.040,hi-.036):bar(w,xc,q,at,-.060,l-.06,.062,.055)
        for q in(a-.055,b+.055):bar(w,q,m,at,.016,.11,h+.22,.034)
        bar(w,c,hi+.055,at,.018,b-a+.02,.11,.036);bar(w,c,lo-.055,at,.018,b-a+.02,.11,.036);bar(w,c,hi+.125,at,.04,b-a+.30,.028,.085);bar(w,c,lo-.012,at,.035,b-a+.10,.026,.09)
    for w,a,b,lo,hi,at in wins:light(w,a,b,lo,hi,at,3 if b-a>1.7 and b-a>2.0 else 2 if b-a>.95 else 1)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.055,b+.055):bar(w,q,(lo+hi)/2,at,.018,.11,hi-lo,.040)
        bar(w,c,hi+.055,at,.020,b-a+.22,.11,.042);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
    # corner boards, a board where two houses meet, a drip board below, boards along the edges of the gables
    for z,s in((Z0_,-1),(Z1_,1)):
        for x in(-XW,XW):B(.15,E-BASE-.10,.036,(x-np.sign(x)*.062,(E+BASE-.10)/2,z+s*.014))
        for x in(-HW,HW):B(.13,E-BASE-.02,.034,(x,(E+BASE-.02)/2,z+s*.016))
        B(2*XW+.06,.05,.09,(0,BASE-.015,z+s*.03));B(2*XW,.24,.05,(0,BASE-.15,z-s*.05),'pine')
        for k,c in enumerate(CS):
            for q in(-1,1):
                gg=HW+(OV if k==(0 if q<0 else 2) else -.02);l=hypot(gg,gg*SL);n=np.array((q*SL,1.))/hypot(SL,1);o=n*-.13;B(l+.06,.25,.036,(c+q*gg/2+o[0]*0,YM-gg*SL/2-.13*hypot(SL,1)*.55,z+s*(OZ+.004)),rz=-q*np.arctan(SL))
            B(.10,.34,.05,(c,YM-.28,z+s*(OZ+.012)))
    for x in(-XW,XW):
        sx=np.sign(x)
        for z in(Z0_,Z1_):B(.036,E-BASE-.10,.15,(x+sx*.014,(E+BASE-.10)/2,z-np.sign(z)*.062))
        B(.09,.05,Z1_-Z0_+.06,(x+sx*.03,BASE-.015,0));B(.05,.24,Z1_-Z0_,(x-sx*.05,BASE-.15,0),'pine')
        ye=E-OV*SL;B(.030,.16,Z1_-Z0_+2*OZ,(sx*(XW+OV),ye-.07,0))
    # boarded undersides of what stands out of the roofs, ridge caps, valleys, stove pipes
    def under(P,mt='ext'):
        P=np.array(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);F=np.array([(0,i,i+1) for i in range(1,len(P)-1)]);F,n=(F,n) if n[1]<0 else (F[:,::-1],-n);gm(mt).add(mt,P,F,np.zeros((len(P),2)),N=np.tile(n,(len(P),1)))
    d=.11
    for k,c in enumerate(CS):
        for q in(-1,1):
            o=k==(0 if q<0 else 2);gg=HW+(OV if o else 0)
            for a,b in((Z1_,Z1_+OZ),(Z0_-OZ,Z0_)):under([(c,YM-d,a),(c+q*gg,YM-gg*SL-d,a),(c+q*gg,YM-gg*SL-d,b),(c,YM-d,b)])
            if o:under([(q*XW,E-d,Z0_),(q*(XW+OV),E-OV*SL-d,Z0_),(q*(XW+OV),E-OV*SL-d,Z1_),(q*XW,E-d,Z1_)])
            B(.20,.022,Z1_-Z0_+2*OZ+.03,(c+q*.085*.8,YM-.075,0),'black',rz=-q*np.arctan(SL))
    for x in(-HW,HW):
        for q in(-1,1):B(.24,.016,Z1_-Z0_+2*OZ,(x+q*.062,E+.125,0),'steel',rz=q*np.arctan(SL))
    cy=lambda x,y0,y1,z,r,mt,n=12:t.lathe([(r,0),(r,y1-y0)],(x,y0,z),n,mt)
    for x,z in((-7.40,-.36),):   # the flue of the wood stove; a thin vent for the pipes; the kitchen's vent in the side wall
        cy(5.26,rc(5.26)-.2,rc(5.26)+.42,-1.08,.045,'black',8);B(.10,.24,.26,(XW+.05,2.30,2.86),'white');B(.03,.16,.20,(XW+.105,2.28,2.86),'black');y=rc(x);cy(x,y-.25,YM+.55,z,.095,'steel');t.lathe([(0,.0),(.17,.0),(.155,.05),(.03,.13),(0,.13)],(x,YM+.63,z),14,'steel');cy(x,YM+.52,YM+.66,z,.06,'black',8);t.lathe([(.15,0),(.11,.10),(.095,.12)],(x,y-.02,z),14,'black')
    # the piles, and beams across them
    B(2*XW-.12,.05,Z1_-Z0_-.12,(0,BASE+.045,0),'pine')
    for z in(-4.05,0.,4.05):
        B(2*XW-.3,.22,.20,(0,BASE-.13,z),'pine')
        for x in(-7.85,-5.4,-2.7,0.,2.7,5.4,7.85):t.lathe([(.155,0),(.145,-GY+BASE-.24),(0,-GY+BASE-.24)],(x,GY,z),10,'pine')
    for x in(-7.85,-5.4,5.4,7.85):
        for z0,z1 in((-4.05,0.),(0.,4.05)):l=z1-z0;B(.05,.12,hypot(l,.75),(x,(GY+BASE)/2-.10,(z0+z1)/2),'pine',rx=np.arctan(.75/l)*(1 if z0<0 else -1))
    # open boards in front of the piles at the street and at both sides; the air must pass below the floor
    y0,y1=GY+.16,BASE-.27;hh=y1-y0
    def fence(p,q,al):
        n=int(round(abs(q-p)/.235))
        for i in range(n):v=p+(q-p)*(i+.5)/n;B(*((.115,hh,.024) if al else (.024,hh,.115)),((v,(y0+y1)/2,Z1_-.03) if al else (al_,(y0+y1)/2,v)),'trenc') if 0 else B(*((.115,hh,.024) if al else (.024,hh,.115)),((v,(y0+y1)/2,Z1_-.03) if al else (fx,(y0+y1)/2,v)))
    for a,b in((-XW+.05,-1.50),(1.50,XW-.05)):
        fence(a,b,1);[B(b-a,.07,.03,((a+b)/2,y,Z1_-.057),'pine') for y in(y0+.16,y1-.14)]
    for fx in(-XW+.03,XW-.03):fence(Z0_+.05,Z1_-.05,0);[B(.03,.07,Z1_-Z0_-.1,(fx-np.sign(fx)*.027,y,0),'pine') for y in(y0+.16,y1-.14)]
    # front steps of open grating with white rails, a small roof over the door
    def deck(x0,x1,z0,z1):
        B(x1-x0,.05,z1-z0,((x0+x1)/2,-.045,(z0+z1)/2),'pine');[B(x1-x0,.16,.05,((x0+x1)/2,-.15,z),'pine') for z in(z0+.025,z1-.025)];[B(.05,.16,z1-z0,(x,-.15,(z0+z1)/2),'pine') for x in(x0+.025,x1-.025)]
        for x in(x0+.08,x1-.08):
            for z in(z0+.10,z1-.08):B(.11,-GY-.07,.11,(x,(GY-.07)/2,z),'pine')
    def rail(p,q,y0=-.02,y1=-.02,h=1.0):   # from p to q, along x or z; its feet may fall from y0 to y1
        p,q=np.array(p,float),np.array(q,float);l=hypot(*(q-p));al=abs(q[0]-p[0])>abs(q[1]-p[1]);c=(p+q)/2;dy=y1-y0;L=hypot(l,dy);an=np.arctan2(dy,l)*np.sign((q-p)[0 if al else 1]);n=max(2,round(l/.135));ro=dict(rz=an) if al else dict(rx=-an)
        for y,hh_,w in((h,.05,.09),(.10,.05,.045)):B(*((L,hh_,w) if al else (w,hh_,L)),(c[0],(y0+y1)/2+y,c[1]),**ro)
        for i in range(n):f=(i+.5)/n;u=p+(q-p)*f;B(.030,h-.12,.030,(u[0],y0+dy*f+h/2+.03,u[1]))
    post=lambda x,z,y0,h=1.06:(B(.09,h,.09,(x,y0+h/2,z)),B(.115,.03,.115,(x,y0+h+.012,z)))
    deck(-1.35,1.35,Z1_+.01,5.80);n=8;run=.28;ri=(-GY-.02)/9
    for i in range(n):y=-.02-(i+1)*ri;B(2.0,.035,run-.02,(0,y-.018,5.80+run*(i+.5)),'steel');B(2.0,.05,.03,(0,y-.03,5.80+run*(i+1)-.02),'black')
    for sx in(-1,1):
        B(.05,.24,hypot(run*n,ri*n)+.10,(sx*1.03,(-.02-ri*n)/2-.24,5.80+run*n/2),'pine',rx=np.arctan(ri/run));rail((sx*1.30,Z1_+.05),(sx*1.30,5.70));post(sx*1.30,5.75,-.02);rail((sx*1.26,5.77),(sx*1.08,5.77));post(sx*1.06,5.77,-.02)
        rail((sx*1.06,5.85),(sx*1.06,5.80+run*n),-.02,-.02-ri*n);post(sx*1.06,5.80+run*n+.04,GY,1.08)
    ty=2.86
    for q in(-1,1):
        P=np.array([(0,ty+.05,Z1_),(0,ty+.05,5.60),(q*1.20,ty-.67,5.60),(q*1.20,ty-.67,Z1_)],float);nn=np.array((q*.6,1,0))/hypot(.6,1);F=np.array([(0,1,2),(0,2,3)]);F=F if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),nn)>0 else F[:,::-1];gm('black').add('black',P,F,P[:,[0,2]],N=np.tile(nn,(4,1)));under([(0,ty,Z1_),(0,ty,5.60),(q*1.20,ty-.72,5.60),(q*1.20,ty-.72,Z1_)])
        B(1.42,.15,.032,(q*.60,ty-.40,5.61),rz=-q*np.arctan(.6));B(.07,.09,1.20,(q*.98,ty-.64,Z1_+.62));B(.06,.06,1.10,(q*.98,ty-1.05,Z1_+.44),rx=-pi/4)
    # the back deck and its steps, off the drying room
    x0,x1=4.70,7.60;deck(x0,x1,-6.5,Z0_-.01);a,b=5.55,6.65
    for i in range(n):y=-.02-(i+1)*ri;B(b-a,.035,run-.02,((a+b)/2,y-.018,-6.5-run*(i+.5)),'steel');B(b-a,.05,.03,((a+b)/2,y-.03,-6.5-run*(i+1)+.02),'black')
    for x in(x0+.05,x1-.05):rail((x,Z0_-.05),(x,-6.40));post(x,-6.45,-.02)
    for p,q in((x0+.10,a-.02),(b+.02,x1-.10)):rail((p,-6.45),(q,-6.45))
    for x in(a+.02,b-.02):B(.05,.24,hypot(run*n,ri*n)+.10,(x,(-.02-ri*n)/2-.24,-6.5-run*n/2),'pine',rx=-np.arctan(ri/run));post(x,-6.45,-.02);rail((x,-6.55),(x,-6.5-run*n),-.02,-.02-ri*n);post(x,-6.5-run*n-.04,GY,1.08)
    # heat, water and waste come above the ground, in thick wrapped pipes that hang below the floor
    for i,(r,mt) in enumerate(((.15,'alu'),(.12,'alu'),(.17,'alu'))):
        x=3.35+.42*i;y=-.98;k=gm(mt);L=[(x,y,-7.6),(x,y,-3.98),(x,BASE,-3.98)]
        for p,q in zip(L,L[1:]):
            p,q=np.array(p),np.array(q);l=np.linalg.norm(q-p);t.lathe([(r,0),(r,l)],tuple(p),12,mt) if abs(q[1]-p[1])>.1 else B(r*1.72,r*1.72,l,tuple((p+q)/2),mt)
    for x,z,s in((.86,Z1_,1),(6.70,Z0_,-1)):B(.10,.20,.10,(x,2.02,z+s*.06),'black');t.lathe([(.055,0),(.055,.13),(.02,.15),(0,.15)],(x,1.85,z+s*.07),10,'lampg')
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # beams across the bedrooms and the lookout
    for r,(a,b),y in((8,(A0,A1),U),(13,(C0,C1),U),(14,(C0,C1),U)):
        z0,z1=PLAN['rooms'][r][4:6];m=g((r,4),'pine');n=max(2,round((z1-z0)/1.5));[vic.bx(m,'pine',b-a-.02,.14,.11,((a+b)/2,y+KN+.10,z0+(z1-z0)*(i+.5)/n)) for i in range(n)]
REG=dict(n='Arctic row houses',model='Arctic row houses on stilts',style='Arctic',look=0,after='dacha',heat='rad()',tp="[('bt_porc','#eef1f2')]",ent=['porch',0,5.4,0],
 note='Look under it: the houses stand on wooden piles in ground that is frozen all year. The open space lets the cold air pass, so the warm rooms never thaw the ground they stand on.',
 hs=dict(sky='sky2',yr=1976,sz='Large',r0=0,d='Three narrow, pointed houses joined into one home, in colors taken from the Arctic land around them. They stand on stilts over frozen ground. A boot room to leave your shoes, a wood stove, deep warm bedrooms under the roofs, and a lookout at the very top for the northern lights.'),
 lot="""n='Arctic row houses',D=17.6,gy=1.55,dx=11.6,px=0,front=(0,8.05),drive=(1.0,1.4),ground='lawn',yard='svalb',edger=0,lab=17.6,letter='mblack',
  body=[(-8.1,8.1,-4.34,4.34)],flat=[(-1.35,1.35,4.34,5.80),(4.70,7.60,-6.5,-4.34)],
  step=[(-1.0,1.0,5.80,8.04,-.02,-1.55),(5.55,6.65,-8.74,-6.5,-1.55,-.02)],
  low=[(-1.35,-1.25,4.4,5.80,0,1.0),(1.25,1.35,4.4,5.80,0,1.0),(4.70,4.80,-6.5,-4.4,0,1.0),(7.50,7.60,-6.5,-4.4,0,1.0),(4.70,5.55,-6.5,-6.40,0,1.0),(6.65,7.60,-6.5,-6.40,0,1.0),(-1.11,-1.01,5.80,8.04,-1.4,.9),(1.01,1.11,5.80,8.04,-1.4,.9),(5.52,5.62,-8.74,-6.5,-1.4,.9),(6.58,6.68,-8.74,-6.5,-1.4,.9)],path=[(0,10.0),(0,9.0),(0,8.1)],back=[],wstep=[(-1.0,1.0,5.8,8.6)],edge=[(-8.1,8.1,-4.34,4.34)],
  lamps=[(.86,1.92,4.42,.5)],park=[('car_wagon',11.6,1.2,'#7d8f99',0,.0)]""",
 yard="")
if __name__=='__main__':print(len(PLAN['rooms']),'eaves',E,'ridge',YM,'above ground',YM-GY,'lookout',round(HL,2),V+HL)
