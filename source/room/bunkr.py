"""A luxury shelter under a lawn: a glass garden room on the street level, and below it a whole home with screens for windows, its own air, water, power and vegetables. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
CON=(.52,.51,.49);OAK=(.46,.33,.21);TIL=(.60,.60,.58);G=0;HF=3.4;V=-HF;HH_=2.95;H0=2.8;GY=-.45;EXT=30;WOOD='black'
# a round shaft with an elevator in the middle and stairs winding around it; on every floor a round room to the west, an eight-sided one to the east, sometimes a small one to the south
CX,CZ,HC=1.25,-6.05,2.85;HW,HE,HS_=3.9,3.7,1.75;GP=.19;WX,EX=CX-HC-GP-HW,CX+HC+GP+HE;SZ=CZ+HC+GP+HS_;NZ=CZ-HC-GP-HS_;RI=float(np.hypot(HC,.75));RO=RI+.14;NL=8
W=lambda i,n,k,fc,yaw=-1.2:(i,n,WX-HW,WX+HW,CZ-HW,CZ+HW,fc,yaw,-HF*k,HH_)
E=lambda i,n,k,fc,yaw=1.2:(i,n,EX-HE,EX+HE,CZ-HE,CZ+HE,fc,yaw,-HF*k,HH_)
S_=lambda i,n,k,fc,z=None:(i,n,CX-HS_,CX+HS_,(z or SZ)-HS_,(z or SZ)+HS_,fc,.2,-HF*k,HH_)
C_=lambda i,n,k:(i,n,CX-HC,CX+HC,CZ-HC,CZ+HC,CON,.3,-HF*k,HH_)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
ROOMS=[R('garden','Garden room',-3.6,3.6,-3.01,4.4,CON,.3),R('gate','Entry vault',-.45,3.6,-3.01,3.75,CON,-.6,-HF,HH_),   # the glass room on the lawn; the vault under it, where the heavy door is
 C_('c1','Landing 1',1),W('great','Great room',1,OAK),E('kitchen','Kitchen',1,TIL),S_('powder','Guest bathroom',1,TIL,NZ),
 C_('c2','Landing 2',2),W('libup','Library gallery',2,OAK),E('cinema','Movie room',2,CON),
 C_('c3','Landing 3',3),W('library','Library',3,OAK),E('studio','Art and music studio',3,OAK),
 C_('c4','Landing 4',4),W('main','Main bedroom',4,OAK),E('bath','Main bathroom',4,TIL),S_('closet','Dressing room',4,OAK),
 C_('c5','Landing 5',5),W('kids','Sleeping pods',5,OAK),E('guest','Guest room',5,OAK),S_('bath2','Second bathroom',5,TIL),
 C_('c6','Landing 6',6),W('spa','Water room',6,TIL),E('gym','Gym',6,CON),
 C_('c7','Landing 7',7),W('grow','Vegetable farm',7,TIL),E('store','Food store',7,CON),
 C_('c8','Landing 8',8),W('mech','Air, water and power room',8,CON),E('shop','Workshop',8,CON),
 R('stoop','Front step',-2.8,-.4,4.54,6.2,CON,.1,G,2.6),R('patio','Back terrace',-3.6,-2.0,-5.6,-3.14,CON,pi,G,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};CORE=[IX[f'c{k}'] for k in range(1,NL+1)];TX0,TX1,TZ0,TZ1=2.55,3.6,-1.35,3.25   # the stair down into the vault
WD=[IX[n] for n in('great','libup','library','main','kids','spa','grow','mech')];ED=[IX[n] for n in('kitchen','cinema','studio','bath','guest','gym','store','shop')];SD={1:IX['powder'],4:IX['closet'],5:IX['bath2']}
RV=2.25   # the opening in the library floor
PLAN=dict(H=H0,tx=.095,u0=.73,hdri='je_gray_park',style='bunkr',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,9,8],path=[-1.6,0,8.6],foot=[.3,-1.5,6.4,8],rooms=ROOMS,
 win=[(0,2,-.35,3.3,.25,2.45,1),(0,2,-3.4,-2.6,.25,2.45,1),(0,1,-.6,3.9,.25,2.45,1),(0,3,-2.4,3.6,.95,2.45,1)],
 doors=[(0,29,-2.15,-1.05,2.35),(0,30,-3.45,-2.35,2.35),(1,CORE[0],CX-.55,CX+.55,2.2)]+[(CORE[k-1],WD[k-1],CZ-.6,CZ+.6,2.2) for k in range(1,NL+1)]+[(CORE[k-1],ED[k-1],CZ-.6,CZ+.6,2.2) for k in range(1,NL+1)]+[(CORE[k-1],r,CX-.42,CX+.42,2.1) for k,r in SD.items()],
 out={29:(5,),30:(5,)},bare=[],sky=[],
 stairs=[spiral.plan(CORE[k+1],CORE[k],CX,CZ,1.90,120,n=17,r0=.98,frame='black',mt='concr',lift=1) for k in range(NL-1)]+[dict(a=1,b=0,x0=TX0,x1=TX1,z0=TZ0,z1=TZ1,ax=1,s=1,n=18,well=[TX0,TX1,TZ0+.26,TZ1],rail=1)]+[spiral.void(IX['library'],IX['libup'],WX,CZ,RV,frame='brass')],
 round={**{r:dict(flat=.75) for r in CORE+WD},**{r:dict(flat=.75,kind='oct') for r in ED+list(SD.values())}},
 lift=dict(cx=CX,cz=CZ,r=.95,a=pi/2,rooms=CORE,names=['Great room and kitchen','Library gallery and movies','Library and studio','Main bedroom','Sleeping pods and guest room','Water room and gym','Vegetable farm and food store','Machines and workshop']))
ZF,ZB,X=4.54,-3.14,3.74;RT=3.42;SP=5.6   # SP: how far the grassy banks spread to each side
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.02,at);W(w,0,a,b,-.02,RT-.42,at)
    # a deep roof slab that hangs out all round and carries a meadow
    a,b,c,d=-X-1.1,X+1.1,ZB-1.0,ZF+1.5
    for w,p,q,at in((2,a,b,d),(0,a,b,c),(1,c,d,a),(3,c,d,b)):W(w,1,p,q,RT-.42,RT,at)
    s.PL.append((EXT,21,(a,RT-.42,c),(1,0,0),(0,0,1),b-a,d-c,(0,-1,0),COL[1],[]))
    s.PL.append((EXT,22,(a+.22,RT-.10,c+.22),(1,0,0),(0,0,1),b-a-.44,d-c-.44,(0,1,0),(.20,.32,.10),[]))
    for w,p,q,at in((2,a+.22,b-.22,c+.22),(0,a+.22,b-.22,d-.22),(3,c+.22,d-.22,a+.22),(1,c+.22,d-.22,b-.22)):W(w,1,p,q,RT-.10,RT,at)
    for w,p,q,at in((2,-2.8,-.4,6.2),(1,ZF,6.2,-2.8),(3,ZF,6.2,-.4),(0,-3.6,-2.0,-5.6),(1,-5.6,ZB,-3.6),(3,-5.6,ZB,-2.0)):W(w,3,p,q,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;a,b,c,d=-X-1.1,X+1.1,ZB-1.0,ZF+1.5
    for w,u0,u1,lo,hi,at in wins:
        W_=u1-u0;H_=hi-lo;q=(u0+u1)/2;m=(lo+hi)/2;glass.append((w,u0,u1,lo,hi,at-(.09 if w>1 else -.09)));n=max(1,round(W_/1.15))
        for u in np.linspace(u0+.02,u1-.02,n+1):bar(w,u,m,at,-.075,.036,H_,.06,'black')
        for y in(lo+.02,hi-.02):bar(w,q,y,at,-.075,W_,.04,.06,'black')
        bar(w,q,lo-.025,at,.02,W_+.08,.03,.10,'steel')
    for w,u0,u1,lo,hi,at in doors:
        q=(u0+u1)/2;bar(w,q,lo-.02,at,-.07,u1-u0+.02,.045,.17,'conc')
        for u in(u0-.018,u1+.018):bar(w,u,(lo+hi)/2,at,-.02,.036,hi-lo,.08,'black')
        bar(w,q,hi+.018,at,-.02,u1-u0+.07,.036,.08,'black')
    for x in(a+.35,b-.35):
        for z in(c+.35,d-.35):t.lathe([(0,0),(.075,0),(.075,RT-.42-GY),(0,RT-.42-GY)],(x,GY,z),14,'steel')
    for x,y in((a,0),(b,0)):B(.05,.05,d-c+.06,(x,RT+.02,(c+d)/2),'steel')
    for z in(c,d):B(b-a+.06,.05,.05,((a+b)/2,RT+.02,z),'steel')
    rnd=np.random.RandomState(8)
    for i in range(420):   # long grass and meadow flowers on the roof
        x,z=rnd.uniform(a+.35,b-.35),rnd.uniform(c+.35,d-.35);h=rnd.uniform(.10,.30);k=i%9;B(.012,h,.012,(x,RT-.10+h/2,z),'mgreen',ry=rnd.uniform(0,3));k in(0,4,7) and B(.05,.03,.05,(x,RT-.10+h,z),('mred','white','brass')[(k>0)+(k>4)],ry=rnd.uniform(0,1.5))
    t.steps(-2.3,-.9,6.2,1,2,'conc');t.steps(-3.45,-2.15,-5.6,-1,2,'conc')
    def arc(r0,r1,y0,y1,mat='ext',a0=0.,a1=2*pi,n=64):
        m=t.m if mat=='ext' else t.g(EXT,mat);k=max(1,round(n*(a1-a0)/(2*pi)))
        for i in range(k):spiral.wedge(m,mat,CX,CZ,r0,r1,a0+(a1-a0)*i/k,a0+(a1-a0)*(i+1)/k,y0,y1,1)
    # the lid of the shaft: a thick ring of concrete just above the lawn, a mound of meadow inside it, and two quiet air pipes
    zc=CZ-.35;RC=2.35
    t.lathe([(RC+.34,GY+.01),(RC+.34,GY+.30),(RC,GY+.30),(RC,GY+.01)],(CX,0,zc),48,'ext')   # open below: its underside would lie in the very ceiling of the first landing
    for i in range(48):spiral.wedge(t.g(EXT,'steel'),'steel',CX,zc,RC+.05,RC+.09,2*pi*i/48,2*pi*(i+1)/48,GY+.30,GY+.315,1)
    dome=lambda r:GY+.20+.52*(1-(r/RC)**2)
    t.lathe([(RC+.01,GY+.01),(RC+.01,GY+.20)]+[(RC*k/7,dome(RC*k/7)) for k in range(6,-1,-1)],(CX,0,zc),40,'mgrass')
    for i in range(300):
        q=RC*.95*rnd.uniform(0,1)**.5;v=rnd.uniform(0,2*pi);h=rnd.uniform(.10,.34);k=i%9;x,z=CX+q*np.cos(v),zc+q*np.sin(v);y=dome(q)-.03;B(.012,h,.012,(x,y+h/2,z),'mgreen',ry=rnd.uniform(0,3));k in(0,4,7) and B(.05,.03,.05,(x,y+h,z),('mred','white','brass')[(k>0)+(k>4)],ry=rnd.uniform(0,1.5))
    for v,h in((2.5,.95),(3.3,.70)):
        x,z=CX+1.55*np.cos(v),zc+1.55*np.sin(v);t.lathe([(0,0),(.11,0),(.11,h),(0,h)],(x,GY+.35,z),16,'steel');t.lathe([(0,h+.05),(.24,h+.05),(.24,h+.08),(.06,h+.17),(0,h+.17)],(x,GY+.35,z),16,'steel')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.08,.016,(x+p)/2,.04,.008)
                x=k
REG=dict(n='Underground house',model='Underground luxury bunker',style='Underground',look=2,after='sovi',heat='rad()',tp="[('bt_hold',None)]",ent=['garden',-1.6,3.7,0],
 note='A few meters down, the earth keeps almost the same temperature all year, cool in summer and mild in winter. People have used that for thousands of years, in cave homes from Cappadocia to southern Tunisia.',
 hs=dict(sky='sky2',yr=2024,sz='Extra large',d='Only a glass garden room shows on the lawn. A stair leads down to a vault with a heavy steel door, and behind it is a whole hidden home: a great room with glowing screens for windows, a vegetable room under pink light, a food store, a movie room, sleeping pods, a gym, a water room with a hot tub, and a room of machines that make air, water and power.'),
 lot="""n='Underground house',D=18.2,gy=.45,dx=9.2,px=-1.6,front=(-1.6,7.0),drive=(-.5,1.5),ground='lawn',yard='bunkr',lab=6.4,letter='mblue',
  body=[(-3.74,3.74,-3.14,4.54)],flat=[(-2.8,-.4,4.5,6.2),(-3.0,1.6,-5.6,-3.1)],step=[(-2.3,-.9,6.16,6.86,-.02,-.45),(-1.6,.2,-6.26,-5.56,-.45,-.02)],low=[],
  path=[(-1.6,7.1),(-1.6,5.4)],back=[(-.7,-7.0),(-.7,-5.6),(-.9,-4.2)],wstep=[(-2.45,-.75,6.1,7.0),(-1.75,.35,-6.4,-5.5)],edge=[(-3.74,3.74,-3.14,4.54),(-2.9,-.3,4.5,6.3),(-3.1,1.7,-5.7,-3.1)],
  lamps=[(-2.55,4.62,2.05,.6)],park=[('car_classic',9.2,-.1,'#4a5a50',pi*0,.0)]""",
 yard="('binga',4.6,-1.8,P/2),('binre',4.6,-1.0,P/2),('acout',4.7,.8,P/2)")
