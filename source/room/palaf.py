"""A house on stilts from the island of Chiloe in the south of Chile, about 1910: wooden shingles cut in many shapes and painted, a glazed bay to watch the weather, a terrace over the tide with a boat tied below. Our own design in the manner of the island."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.58,.42,.27);TIL=(.62,.60,.56);G=0;EXT=16;WOOD='pine';U=2.80;H1,H2=2.45,2.45;GY=-1.35
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-4.7,4.7,-5.2,4.2;HL,HR=1.35,3.55
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='palaf',rail='pine',ground=1,gy=GY,lot=[0,0,8.2,9.4],path=[2.2,0,8.2],foot=[0,-1.2,5.6,7.6],rooms=[
 R('hall','Hall',1.30,B_,1.90,D,PIN,0),R('living','Sitting room',A,1.18,.1,D,PIN,.6),R('kitchen','Kitchen',A,1.18,C,-.02,PIN,.6),R('stairs','Stair hall',1.30,B_,-2.0,1.78,PIN,0),R('bath','Bathroom',1.30,B_,-3.5,-2.12,TIL,.4),R('mech','Furnace and laundry room',1.30,B_,C,-3.62,TIL,-.5),
 R('landing','Upstairs hall',1.30,B_,-2.0,1.6,PIN,0,U,H2),R('main','Main bedroom',A,1.18,.1,D,PIN,.6,U,H2),R('bay','Lookout',1.30,B_,1.72,D,PIN,0,U,H2),R('two','Second bedroom',A,1.18,C,-1.9,PIN,.6,U,H2),R('closet','Closet',A,-1.7,-1.78,-.02,PIN,.5,U,H2),R('bathu','Upstairs bathroom',-1.58,1.18,-1.78,-.02,TIL,.4,U,H2),R('net','Weaving room',1.30,B_,C,-2.12,PIN,-.5,U,H2),
 R('stoop','Front landing',1.4,3.9,D+.14,D+1.7,PIN,.1,G,2.5),R('deck','Terrace over the water',A-.14,B_+.14,-8.4,C-.14,PIN,pi-.2,G,2.5),R('side','Side walk',A-1.35,A-.14,-8.4,-1.2,PIN,1.2,G,2.5),R('perch','Little balcony',-3.2,-.2,-6.5,C-.14,PIN,pi,U,2.4)],
 win=[(1,2,-3.9,-2.9,.80,2.05,2),(1,2,-1.7,-.7,.80,2.05,2),(1,1,1.6,2.6,.80,2.05,2),(2,1,-2.6,-1.6,1.08,2.05,2),(2,0,-.8,.4,1.08,2.05,2),(3,3,-1.95,-1.25,.95,2.05,2),(4,3,-3.1,-2.5,1.3,2.05,1),(5,3,-4.7,-4.1,1.3,2.05,1),(5,0,3.4,4.1,1.3,2.05,1),(0,3,2.2,3.0,.95,2.05,2),
  (7,2,-3.9,-2.9,.72,2.05,2),(7,2,-1.7,-.7,.72,2.05,2),(7,1,1.6,2.6,.72,2.05,2),(8,2,1.55,2.40,.62,2.12,2),(8,2,2.575,3.425,.62,2.12,2),(8,2,3.60,4.45,.62,2.12,2),(8,3,2.0,2.9,.62,2.12,2),(8,3,3.05,3.95,.62,2.12,2),(6,3,-1.0,-.1,.72,2.05,2),(9,1,-4.1,-3.1,.72,2.05,2),(9,0,-4.2,-3.5,.72,2.05,1),(12,3,-4.2,-3.2,.72,2.05,2),(12,0,2.3,3.5,.72,2.05,2),(10,1,-1.2,-.6,1.2,2.05,1)],
 doors=[(0,1,2.3,3.3,2.1),(0,3,1.5,2.4,2.1),(1,2,-1.4,-.2,2.1),(3,2,-1.6,-.75,2.1),(3,4,1.55,2.35,2.05),(2,5,-4.75,-3.95,2.05),(0,13,2.2,3.15,2.1),(2,14,-3.4,-2.2,2.1),(2,15,-4.6,-3.7,2.1),
  (6,7,.45,1.25,2.05),(6,8,1.5,2.4,2.05),(6,11,-1.6,-.8,2.05),(6,12,1.45,2.25,2.05),(7,10,-3.6,-2.8,2.05),(9,12,-3.4,-2.6,2.05),(9,16,-2.2,-1.2,2.08)],
 out={13:(5,),14:(5,),15:(5,),16:(5,)},bare=[(14,15,3)],sky=[],stairs=[dict(a=3,b=6,x0=3.72,x1=B_,z0=-1.10,z1=1.66,ax=1,s=-1,n=13,lo=2,well=[3.72,B_,-1.10,1.44],rail=1)])
X=4.84;ZB,ZF=C-.14,D+.14;EV=U+H2+.10;SL=.92;OV=.42;OF=.40;RY=EV+X*SL;TY=U-.17
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZF,-X),(2,-X,X,ZF),(3,ZB,ZF,X)):W(w,0,a,b,-.30,TY,at);W(w,1,a,b,TY,EV,at)
    s.gable_z(-X,X,ZB,ZF,EV,SL,OV,OF)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;S_=g(EXT,'trenc')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,m,at,-.066,.04,H,.036);bar(w,c,lo+H*.68,at,-.066,W,.030,.032)
        for q in(a-.05,b+.05):bar(w,q,m,at,.022,.10,H+.02,.05,'white')
        bar(w,c,hi+.075,at,.032,W+.24,.15,.07,'white');bar(w,c,hi+.165,at,.055,W+.32,.035,.12,'white');bar(w,c,lo-.045,at,.05,W+.24,.06,.12,'white')
        for q in(-1,0,1):bar(w,c+q*W*.32,hi+.075,at,.070,.075,.075,.014,'trenc',**(dict(rz=pi/4) if w in(0,2) else {}))
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.065,b+.065):bar(w,q,(lo+hi)/2,at,.025,.13,hi-lo,.06,'white')
        bar(w,c,hi+.085,at,.035,b-a+.36,.17,.08,'white');bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
    # bands of cut shingles: scales, points and lozenges in turn, round the house between the floors and over the front
    def tile(w,u,y,at,kind,mat,W_=.165,h=.21,out=.018):
        bar(w,u,y,at,out,W_-.012,h*.62,.016,mat)
        if kind==0:   # rounded
            for k,(ww,dy) in enumerate(((.86,.36),(.62,.44),(.32,.50))):bar(w,u,y-h*dy,at,out,(W_-.012)*ww,h*.10,.016,mat)
        else:bar(w,u,y-h*.31,at,out,(W_-.02)*.707,(W_-.02)*.707,.0155,mat,**(dict(rz=pi/4) if w in(0,2) else dict(rx=0)))
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):
        bar(w,(a+b)/2,TY-.02,at,.03,b-a+.10,.10,.07,'white');bar(w,(a+b)/2,-.20,at,.03,b-a+.10,.22,.07,'pine')
        if w==2:
            n=round((b-a)/.165)
            for j in range(2):
                for i in range(n-(j%2)):u=a+(b-a)*(i+.5+.5*(j%2))/n;tile(w,u,TY+.17+.16*(1-j) if 0 else TY-.18-.16*j,at,0,('trenc','white')[j%2],out=.030-.010*j)
    for e,z in((1,ZF),(-1,ZB)):   # the gable: rows that change from scales to points to scales
        rows=int((X*SL-.2)/.17)
        for j in range(rows):
            y=EV+.02+.17*j;hw=(RY-y)/SL-.16;n=int(2*hw/.165)
            if n<1 or (e<0 and j%3):continue
            for i in range(n):u=(i-(n-1)/2)*.165;tile(2 if e>0 else 0,u,y+.10,z,(0,0,1,1)[j%4],('ext','trenc','white','trenc')[j%4],out=.016+.012*(j%2))
        B(.86,.86,.05,(0,EV+1.75,z+e*.03),'white');B(.70,.70,.03,(0,EV+1.75,z+e*.05),'glassd' if 0 else 'black');B(.05,.70,.04,(0,EV+1.75,z+e*.06),'white');B(.70,.05,.04,(0,EV+1.75,z+e*.06),'white')
        t.rake(0,X+OV,RY,SL,z+e*OF-e*.03,.20,.05)
        a=np.arctan(SL);l=X+OV;n=round(l*np.hypot(1,SL)/.17)
        for q in(1,-1):
            for i in range(n):u=(i+.5)/n*l;B(.11,.11,.022,(q*u,RY-u*SL-.25,z+e*OF-e*.03),'white',rz=-q*a+pi/4)
        for y_ in(0,):B(.06,.75,.06,(0,RY+.12,z+e*OF-e*.03),'white');t.lathe([(0,0),(.05,0),(.065,.06),(.03,.12),(0,.19)],(0,RY+.48,z+e*OF-e*.03),12,'white')
    for x in(-1,1):
        B(.05,.15,ZF-ZB+2*OF,(x*(X+OV-.02),EV-OV*SL-.04,(ZF+ZB)/2),'white')
        for z in(ZB,ZF):B(.17,EV+.28,.17,(x*(X-.02),(EV-.28)/2,z+(.02 if z>0 else -.02)),'white')
    # the lookout stands out on brackets, with a band of points beneath its windows
    for x0,x1 in((1.36,4.70),):
        B(x1-x0,.12,.20,((x0+x1)/2,U+.50,ZF+.09),'white');[tile(2,x0+.09+.165*i,U+.36,ZF,1,('trenc','ext')[i%2],out=.04) for i in range(int((x1-x0)/.165))]
        B(x1-x0+.2,.10,.42,((x0+x1)/2,U+H2-.06,ZF+.16),'white');[B(.07,.34,.24,(x,U+H2-.26,ZF+.10),'white') for x in(x0+.04,2.49,3.51,x1-.04)]
    # stilts: whole trunks with crossed braces, down into the water
    def post(x,z,y=-.36):t.lathe([(0,0),(.115,0),(.105,y-GY+.35),(0,y-GY+.35)],(x,GY-.35,z),10,'bark')
    gx=[-X+.25,-1.6,1.6,X-.25]
    for x in gx:
        for z in(ZF-.3,1.2,-2.0,ZB+.1,-8.15):post(x,z)
    for z in(ZF-.3,1.2,-2.0,ZB+.1,-8.15):B(2*X-.1,.16,.14,(0,-.42,z),'pine')
    for z in(-8.15,ZB+.1,-2.0):
        for a_,b_ in zip(gx,gx[1:]):
            l=b_-a_;h=.80;d=np.hypot(l,h);an=np.arctan2(h,l);B(d,.075,.05,((a_+b_)/2,-.87,z+.10),'pine',rz=an);B(d,.075,.05,((a_+b_)/2,-.87,z-.10),'pine',rz=-an)
    for x in np.arange(-X+.3,X,.62):B(.07,.16,ZF-(-8.4)-.1,(x,-.26,(ZF-8.4)/2),'pine')
    B(2*X-.02,.05,ZF-ZB-.02,(0,-.325,(ZF+ZB)/2),'pine')
    # the walk along the side, the terrace and the landing: joists, edge boards, posts and a rail
    for x in(-5.95,):[post(x,z) for z in(-1.4,-3.8,-6.0,-8.15)]
    for z in(-1.4,-3.8,-6.0,-8.15):B(1.35,.14,.12,(-5.45,-.40,z),'pine')
    B(1.25,.12,7.2,(-5.45,-.12,-4.8),'pine');B(2*X,.12,3.05,(0,-.12,-6.88),'pine');B(2.52,.12,1.56,(2.65,-.12,5.12),'pine');[post(x,5.75) for x in(1.55,3.75)];B(2.5,.14,.12,(2.65,-.38,5.75),'pine')
    def rail(p,q,y=0,box=False):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(L+.04,.05,.13,(c[0],y+1.03,c[1]),'white',ry=ry);B(L,.05,.05,(c[0],y+.88,c[1]),'white',ry=ry);B(L,.05,.05,(c[0],y+.12,c[1]),'white',ry=ry);n=max(1,round(L/1.5));k=max(2,round(L/.115))
        for i in range(n+1):u=p+(q-p)*i/n;B(.095,1.02,.095,(u[0],y+.51,u[1]),'white')
        for i in range(k):u=p+(q-p)*(i+.5)/k;B(.035,.74,.035,(u[0],y+.50,u[1]),'trenc',ry=ry)
    e=.07;rail((-6.05+e,-8.4+e),(X-e,-8.4+e));rail((X-e,-8.4+e),(X-e,ZB-.03));rail((-6.05+e,-8.4+e),(-6.05+e,-1.2-e));rail((-6.05+e,-1.2-e),(-X-.03,-1.2-e))
    rail((1.4+e,ZF+.04),(1.4+e,5.9-e));rail((3.9-e,ZF+.04),(3.9-e,5.9-e));rail((1.4+e,5.9-e),(1.95,5.9-e)) if 0 else None
    # the little balcony over the terrace
    B(3.0,.12,1.18,(-1.7,U-.09,-5.92),'pine');[B(.10,.10,1.1,(x,U-.20,-5.90),'pine') for x in(-3.05,-1.7,-.35)];[B(.08,.08,1.15,(x,U-.55,-5.72),'pine',rx=.72) for x in(-3.05,-.35)];rail((-3.2+e,-6.5+e),(-.2-e,-6.5+e),U);rail((-3.2+e,-6.5+e),(-3.2+e,ZB-.03),U);rail((-.2-e,-6.5+e),(-.2-e,ZB-.03),U)
    t.steps(1.5,3.8,5.9,1,7,'pine')
    for x in(1.47,3.83):   # rails beside the front steps
        for i,z in enumerate((5.95,6.95,7.95)):h=1.02;y=-(z-5.9)*(1.35/2.1);B(.09,h+.1,.09,(x,y+h/2-.05,z),'white')
        l=np.hypot(2.1,1.35);a=np.arctan2(1.35,2.1);[B(*s_,(x,1.0-.675-d_,6.95),'white',rx=a) for s_,d_ in(((.12,.05,l),0),((.045,.045,l),.45),((.045,.045,l),.80))]
    # the stove's pipe, the lamps
    t.lathe([(0,0),(.09,0),(.09,2.0),(.14,2.02),(.14,2.10),(.02,2.22),(0,2.22)],(-2.6,EV+1.55,-3.0),14,'black')
    for w,c,at,y in((2,1.95,ZF,1.75),(2,3.42,ZF,1.75),(0,-1.85,ZB,1.75),(1,-3.45,-X,1.75)):p=t.pt(w,c,y,at,.12);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],y+.12,p[2]),'black');B(.03 if w in(0,2) else .12,.03,.12 if w in(0,2) else .03,t.pt(w,c,y+.16,at,.06),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wood=n not in('bath','bathu','mech')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);x=lo;pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);m=g((r,w),'pine')
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.13,.02,(x+p)/2,.065,.01)
                x=k
            wood and vic.bx(m,'pine',hi-lo,.06,.04,pt((lo+hi)/2,h-.04,.02),ry=0 if al else pi/2)
        if n in('living','kitchen','main','two','net','stairs' if 0 else 'net'):
            m=g((r,4),'pine');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(2,round(L/1.0))
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;vic.bx(m,'pine',*((.11,.12,Zr) if al else (Xr,.12,.11)),((u,y+h-.06,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.06,u)))
REG=dict(n='Stilt house',model='Stilt house from Chile',style='Island stilt house',look=9,after='finca',heat='rad()',tp="[('bt_wood',None)]",ent=['hall',1.85,3.6,-.55],
 note='On the island of Chiloe, in the south of Chile, fishing families built over the water. The front door opened on the street and the back door on the sea, so a boat could be tied to the house like a car.',
 hs=dict(sky='sky2',yr=1910,sz='Standard',d='A house on stilts from the island of Chiloé in southern Chile. It is covered in wooden shingles cut like scales and points, with the street in front and the tide behind. Inside: a wood stove that is never out, bright wool, and a lookout for watching the weather come in.'),
 lot="""n='Stilt house',D=19.2,gy=1.35,dx=8.6,px=2.65,front=(2.65,8.05),drive=(-1.6,1.4),ground='lawn',yard='palaf',lab=9.6,letter='mblue',bb=[-6.1,4.9,-8.5,8.2],
  body=[(-4.84,4.84,-5.34,4.34)],flat=[(-6.05,4.84,-8.4,-5.3),(-6.05,-4.8,-8.4,-1.2),(1.4,3.9,4.3,5.9)],step=[(1.5,3.8,5.85,8.0,-.02,-1.35)],
  low=[(-6.05,4.84,-8.4,-8.25,0,1.),(4.70,4.84,-8.4,-5.3,0,1.),(-6.05,-5.9,-8.4,-1.2,0,1.),(-6.05,-4.8,-1.35,-1.2,0,1.),(1.4,1.54,4.3,5.9,0,1.),(3.76,3.9,4.3,5.9,0,1.)],
  path=[(2.65,8.2),(2.65,5.2)],back=[],wstep=[(1.4,3.9,5.85,8.15)],edge=[],
  lamps=[(1.95,4.6,1.75,.6),(3.42,4.6,1.75,.6),(-1.85,-5.6,1.75,.5)],park=[('car_classic',9.0,.6,'#4f7d9c',pi*0,.0)]""",
 yard="('binga',6.6,1.4,P/2),('binre',6.6,.6,P/2),('binco',6.6,-.2,P/2),('gmetr',5.25,2.6,P/2),('acout',5.6,-2.4,P/2),('firwd',-5.4,1.2,-P/2),('firwd',-5.4,2.6,-P/2),('pl_boa',5.6,-9.6,.35)")
