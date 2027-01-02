"""An apartment building of today for Seoul: a long white slab with rippling floor bands and one giant round opening, with a garden in it. A garage lies underneath. Our own design.
Levels: 0 garage and plant, 1 lobby, 2 rooms for everybody, 3 to 6 homes left of the ring and a slim tower of small shared rooms right of it, 7 a home and a sauna above the ring, 8 the roof.
The house is cut into parts by level (hoop: 0-2, hoopa: 3-4, hoopb: 5-6, hoopc: 7-8); each is baked, furnished and loaded on its own and stands in the same place as the whole."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
OAK=(.58,.47,.34);TIL=(.62,.62,.60);STO=(.66,.64,.60);CON=(.46,.46,.45);PAV=(.56,.55,.52);G=0;GY=-.45;D_=.30
XL,XR,ZB,ZF=-17.3,18.7,-6.2,6.2;X0_,X1_,Z_=XL-D_,XR+D_,ZF+D_                 # inner and outer faces
FH=2.9;HC=2.6;Y=lambda n:-2.95 if n==0 else (n-1)*FH                          # the floor of each level
CX,CY,R_=8.60,11.20,5.90;BX0,BX1,BY0,BY1=CX-R_,CX+R_,CY-R_,CY+R_              # the ring
VW,VE=2.10,14.80                                                            # where the rooms end left and right of it
CA,CB=-11.20,-2.84;LX,LZ,LR=-3.81,-4.87,.95;SX=16.40                          # the core: from, to; the elevator; the second stair
TOP=Y(8);NL=8;GX=8.57;GH=2.35;GW=2.50                                         # the garage door: middle, height, half its width
def R(i,n,x0,x1,z0,z1,fc,yaw,y,h=HC):return (i,n,x0,x1,z0,z1,fc,yaw,y,h)
def core(n):
    y=Y(n);o=[R(f'lh{n}',f'Level {n} landing' if n else 'Garage lobby',CA,CB,-3.78,-2.10,STO,.1,y),R(f'lc{n}','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,y),stair(n)]
    return o,[(f'lh{n}',f'lc{n}',LX-.46,LX+.46,2.12),(f'lh{n}',f'st{n}',-7.10,-6.15,2.10)],[(f'st{n}',0,-10.75,-9.95,1.00,2.20)] if n else []
stair=lambda n:R(f'st{n}',f'Stairs, level {n}',CA,-4.90,ZB,-3.90,TIL,1.2,Y(n))
stair2=lambda n:R(f's{n}',f'East stairs, level {n}',SX,XR,ZB,-.10,TIL,pi,Y(n))
def slim(n,fr,nar):   # right of the ring: a stair and two small rooms for everybody
    y=Y(n);o=[R(f'sl{n}',f'East landing, level {n}',VE,XR,.02,1.60,STO,-.5,y),stair2(n),R(f'fr{n}',fr,VE,XR,1.72,ZF,OAK,-.6,y),R(f'nar{n}',nar,VE,SX-.12,ZB,-.10,OAK,pi,y)]
    return o,[(f'sl{n}',f's{n}',16.52,17.42,2.10),(f'sl{n}',f'fr{n}',16.0,16.95,2.10),(f'sl{n}',f'nar{n}',15.05,15.95,2.10)],[(f's{n}',3,-5.85,-5.20,.95,2.20),(f'fr{n}',2,15.35,18.15,.50,2.30),(f'fr{n}',3,2.6,5.4,.50,2.30),(f'nar{n}',0,15.10,16.0,.95,2.20)]
def west(n,**k):   # ninety square meters between the back and the front
    y=Y(n);N={**dict(we='Entry',wp='Hall',wk='Kitchen',wl='Living room',wb='Bathroom',ws='Small bedroom',wm='Main bedroom',wt='Main bathroom',wd='Study'),**k};r=lambda i,*a:R(f'{i}{n}',f'{N[i]}, {n} West',*a,y)
    o=[r('wl',-11.00,-7.10,-.18,ZF,OAK,.3),r('we',-9.10,-7.10,-1.98,-.30,STO,1.4),r('wp',-14.90,-9.22,-1.98,-.30,OAK,1.5),r('wk',-14.90,-11.32,ZB,-2.10,OAK,2.8),r('wb',XL,-15.02,-2.30,-.30,TIL,.9),r('ws',XL,-15.02,ZB,-2.42,OAK,2.6),r('wm',XL,-13.90,1.60,ZF,OAK,.6),r('wt',XL,-15.02,-.18,1.48,TIL,1.2),r('wd',-13.78,-11.12,-.18,ZF,OAK,.4)]
    d=lambda a,b,p,q,h=2.10:(f'{a}{n}',f'{b}{n}',p,q,h)
    return o,[d('lh','we',-8.55,-7.60),d('we','wp',-1.60,-.70),d('wp','wl',-10.90,-9.35,2.30),d('wp','wk',-14.4,-12.0,2.30),d('wp','wb',-1.75,-.95),d('wk','ws',-3.40,-2.60),d('wp','wd',-13.0,-12.15),d('wd','wm',2.0,2.85),d('wm','wt',-16.0,-15.2)],\
     [(f'wl{n}',2,-10.70,-7.40,.50,2.30),(f'wd{n}',2,-13.45,-11.45,.50,2.30),(f'wm{n}',2,-16.95,-14.25,.50,2.30),(f'wm{n}',1,3.0,4.8,.50,2.30),(f'wb{n}',1,-1.75,-.95,1.35,2.20),(f'ws{n}',1,-5.2,-3.4,.80,2.25),(f'ws{n}',0,-16.8,-15.5,.80,2.25),(f'wk{n}',0,-14.3,-12.1,1.10,2.25),(f'wt{n}',1,.30,1.0,1.35,2.20)]
def east(n,**k):   # and the smaller home beside it
    y=Y(n);N={**dict(ee='Entry',ep='Hall',ek='Kitchen',el='Living room',eb='Bathroom',es='Second bedroom',em='Main bedroom',et='Main bathroom'),**k};r=lambda i,*a:R(f'{i}{n}',f'{N[i]}, {n} East',*a,y)
    o=[r('el',-6.98,-3.30,-.18,ZF,OAK,-.3),r('ee',-6.98,-4.90,-1.98,-.30,STO,-1.4),r('ep',-4.78,-.60,-1.98,-.30,OAK,-1.5),r('ek',-2.72,VW,ZB,-2.10,OAK,-2.8),r('eb',-.48,VW,-1.98,-.30,TIL,-.9),r('es',-3.18,-.70,-.18,ZF,OAK,-.4),r('em',-.58,VW,1.60,ZF,OAK,-.6),r('et',-.58,VW,-.18,1.48,TIL,-1.2)]
    d=lambda a,b,p,q,h=2.10:(f'{a}{n}',f'{b}{n}',p,q,h)
    return o,[d('lh','ee',-6.55,-5.60),d('ee','ep',-1.60,-.70),d('ep','el',-4.75,-3.35,2.30),d('ep','ek',-2.60,-.95,2.30),d('ep','eb',-1.55,-.75),d('ep','es',-2.60,-1.75),d('es','em',2.0,2.85),d('em','et',.90,1.70)],\
     [(f'el{n}',2,-6.70,-3.60,.50,2.30),(f'es{n}',2,-2.90,-.98,.50,2.30),(f'em{n}',2,-.30,1.80,.50,2.30),(f'ek{n}',0,-2.2,1.6,1.10,2.25)]
def garden(n):   # level 3: the way out into the ring
    y=Y(n);o=[R('ghal','Garden hall',-6.98,VW,-1.98,-.30,STO,-1.5,y),R('gros','Greenhouse',-2.72,VW,ZB,-2.10,TIL,-2.8,y),R('club','Long table room',-6.98,VW,-.18,ZF,OAK,-.3,y),R('pasw','West garden gate',2.22,5.70,-1.90,-.40,STO,-1.5,y,2.30),R('pase','East garden gate',11.50,14.68,.05,1.55,STO,1.5,y,2.30)]
    return o,[('lh3','ghal',-6.3,-5.2,2.10),('ghal','gros',-1.6,.2,2.30),('ghal','club',-5.4,-2.6,2.30),('ghal','pasw',-1.65,-.65,2.10),('sl3','pase',.35,1.25,2.10)],[('gros',0,-2.3,1.7,.50,2.40),('club',2,-6.70,-3.60,.50,2.30),('club',2,-2.90,1.80,.50,2.30)]
def l0():
    y=Y(0);o,d,w=core(0);o+=[R('garage','Garage',-2.72,XR,ZB,ZF,CON,.2,y,2.65),R('mech','Pump and heating room',XL,-11.32,ZB,ZF,CON,.8,y),R('stor','Storage cages',CA,-2.84,-1.98,ZF,CON,.3,y)]
    return o,d+[('lh0','garage',-3.55,-2.45,2.10),('lh0','mech',-3.45,-2.50,2.10),('lh0','stor',-9.6,-8.5,2.10)],w
def l1():
    o,d,w=core(1);a,b,c=slim(1,'Bicycle room','Stroller and scooter room');H=2.6
    o+=[R('lob','Lobby',CA,VW,-1.98,ZF,STO,.2,G,5.45),R('off','Building office',XL,-11.32,2.60,ZF,OAK,.6,G),R('mail','Parcel room',XL,-11.32,-1.98,2.48,TIL,.9,G),R('sen','Seniors’ lounge',XL,-11.32,ZB,-2.10,OAK,2.4,G),R('gwc','Lobby bathroom',-2.72,-.40,ZB,-2.10,TIL,pi,G),R('rec','Recycling room',-.28,VW,ZB,-2.10,CON,pi,G),
        R('cafe','Residents’ café',2.22,14.68,.80,ZF,OAK,-.2,G),R('play','Indoor playground',2.22,14.68,ZB,.68,OAK,pi,G)]
    d+=[('lh1','lob',-10.6,-7.6,2.40),('lob','off',3.2,4.15,2.10),('lob','mail',.2,1.9,2.20),('lh1','sen',-3.45,-2.50,2.10),('lob','gwc',-2.05,-1.15,2.10),('lob','rec',.45,1.40,2.10),('lob','cafe',1.6,3.9,2.40),('cafe','play',4.0,6.2,2.40),('cafe','sl1',.86,1.56,2.10),('off','mail',-14.7,-13.8,2.10)]
    w+=[('lob',2,-10.9,-6.3,.12,2.55),('lob',2,-2.9,1.8,.12,2.55),('lob',2,-10.9,-6.3,3.20,5.20),('lob',2,-6.0,-3.2,3.20,5.20),('lob',2,-2.9,1.8,3.20,5.20),('off',2,-16.9,-11.7,.50,2.30),('off',1,3.2,5.6,.50,2.30),('mail',1,-.9,1.4,1.10,2.30),('sen',1,-5.6,-2.8,.50,2.30),('sen',0,-16.8,-12.0,.50,2.30),('gwc',0,-2.2,-1.0,1.35,2.20),
        ('cafe',2,2.6,7.0,.50,2.35),('cafe',2,7.5,10.6,.50,2.35),('cafe',2,11.1,14.3,.50,2.35),('play',0,2.7,6.2,.50,2.35),('play',0,6.8,10.2,.50,2.35),('play',0,10.8,14.2,.50,2.35)]
    return o+a,d+b,w+c
def l2():
    y=Y(2);o,d,w=core(2);a,b,c=slim(2,'Singing room','Comic book corridor')
    o+=[R('gym','Gym',XL,-11.32,ZB,ZF,OAK,.6,y),R('cor','Gallery corridor',-2.72,14.68,-3.78,-2.10,STO,-1.5,y),R('wc2','Bathroom, level 2',-2.72,VW,ZB,-3.90,TIL,pi,y),R('trn','Model railroad room',2.22,6.20,ZB,-3.90,OAK,pi,y),R('sew','Sewing and craft room',6.32,10.40,ZB,-3.90,OAK,pi,y),R('fix','Repair corner',10.52,14.68,ZB,-3.90,TIL,pi,y),R('stu','Study room',2.22,8.40,-1.98,ZF,OAK,-.3,y),R('cook','Cooking class kitchen',8.52,14.68,-1.98,ZF,TIL,-.5,y)]
    d+=[('lh2','gym',-3.45,-2.50,2.10),('lh2','cor',-3.55,-2.35,2.20),('cor','wc2',.6,1.45,2.10),('cor','trn',3.8,4.7,2.10),('cor','sew',7.9,8.8,2.10),('cor','fix',12.1,13.0,2.10),('cor','stu',4.6,6.4,2.30),('cor','cook',10.8,12.6,2.30)]
    w+=[('gym',2,-16.9,-14.5,.50,2.30),('gym',2,-14.1,-11.7,.50,2.30),('gym',1,2.0,5.0,.50,2.30),('gym',1,-4.8,-1.8,.50,2.30),('gym',0,-16.6,-12.0,.50,2.30),('wc2',0,-1.2,.2,1.35,2.20),('trn',0,2.7,5.8,.80,2.30),('sew',0,6.8,10.0,.80,2.30),('fix',0,11.0,14.2,.80,2.30),
        ('stu',2,2.6,5.1,.50,2.30),('stu',2,5.5,8.0,.50,2.30),('cook',2,8.9,11.4,.50,2.30),('cook',2,11.8,14.3,.50,2.30)]
    return o+a,d+b+[('cor','nar2',-3.5,-2.6,2.10)],w+c
def l3():
    o,d,w=core(3)
    for a,b,c in(west(3,wd='Animation studio',wl='Living room of the animator',ws='Cat room'),garden(3),slim(3,'Pottery corner','Seedling corridor')):o=o+a;d=d+b;w=w+c
    return o,d,w
def homes(n,W,E,fr,nar):
    o,d,w=core(n)
    for a,b,c in(west(n,**W),east(n,**E),slim(n,fr,nar)):o=o+a;d=d+b;w=w+c
    return o,d,w
def l7():
    y=Y(7);o,d,w=core(7);o_,d_,w_=west(7,wd='Tea room',ws='Pillow room');a,b,c=slim(7,'Snack corner','Towel corridor')
    o+=o_+[R('sky','Sky hall',-2.72,VW,-3.78,-2.10,STO,-1.5,y),R('wash','Changing room',-2.72,VW,ZB,-3.90,TIL,pi,y),R('hob','Hobby room',-6.98,VW,-1.98,ZF,OAK,-.3,y),R('sau','Sauna lounge',2.22,14.68,-1.98,ZF,OAK,-.2,y),R('salt','Salt room',2.22,6.20,ZB,-2.10,(.72,.48,.38),pi,y),R('ice','Ice room',6.32,9.40,ZB,-2.10,TIL,pi,y),R('bat7','Baths',9.52,14.68,ZB,-2.10,TIL,pi,y)]
    d+=d_+[('lh7','sky',-3.50,-2.40,2.10),('sky','wash',-1.5,-.6,2.10),('sky','hob',-.6,1.2,2.30),('hob','sau',1.0,3.2,2.30),('sau','salt',3.8,4.6,2.0),('sau','ice',7.4,8.2,2.0),('sau','bat7',11.6,12.5,2.10),('sau','sl7',.40,1.35,2.10)]
    w+=w_+[('wash',0,-1.6,.6,1.35,2.20),('hob',2,-6.70,-3.60,.50,2.30),('hob',2,-2.90,1.80,.50,2.30),('sau',2,2.6,6.2,.50,2.30),('sau',2,6.8,10.4,.50,2.30),('sau',2,11.0,14.3,.50,2.30),('ice',0,7.0,8.7,1.10,2.20),('bat7',0,10.2,14.0,1.35,2.25)]
    return o+a,d+b,w+c
def l8():
    y=TOP;o,d,w=core(8);o+=[stair2(8)];return o,d,w+[('s8',3,-5.85,-5.20,.95,2.20),('lh8',2,-10.8,-9.3,.50,2.30)]
WHAT={0:'Garage',1:'Lobby, café and playground',2:'Gym, study room and hobby rooms',3:'Garden in the ring · Animator and cats',4:'Family with twins · Pastry baker',5:'Robot builder and cellist · Gamer',6:'Three generations · Lamp collector',7:'Sauna in the sky · Tea lover',8:'Roof garden'}
LV={0:l0,1:l1,2:l2,3:l3,4:lambda:homes(4,dict(wd='Twins’ playroom',ws='Twins’ bedroom'),dict(ek='Kitchen of the pastry baker',es='Cake studio'),'Photo darkroom','Longest bookshelf'),
 5:lambda:homes(5,dict(wd='Robot workshop',wl='Music room'),dict(es='Gaming room',el='Living room with a big screen'),'Drum booth','Umbrella and lending corridor'),
 6:lambda:homes(6,dict(wd='Grandparents’ room',ws='Teenager’s room'),dict(el='Room of lamps',es='Lamp workshop'),'Stargazing room','Train window corridor'),7:l7,8:l8}
PARTS={'':(0,1,2),'a':(3,4),'b':(5,6),'c':(7,8)};NAMES=('','a','b','c')
def outs(p):   # what lies outdoors: id, name, x0, x1, z0, z1, color, yaw, floor, height
    y=Y(3);t=TOP
    return {'':[R('porch','Front terrace',-6.6,-2.6,ZF+.16,8.70,STO,0,G,2.6),R('apron','Garage ramp',GX-GW,GX+GW,ZF+.16,8.60,CON,0,Y(0),2.6),R('estep','East step',XR+.16,X1_+1.10,.2,1.5,STO,-pi/2,G,2.5),R('bstep','Recycling yard',-.10,1.95,-7.32,ZB-.16,STO,pi,G,2.5)],
     'a':[R('ring','Garden in the ring',5.86,11.34,-Z_+.10,Z_-.10,PAV,0,y,2.8)],'b':[],
     'c':[R('roofw','West roof garden',XL+.10,CA-.16,ZB+.10,ZF-.10,PAV,.5,t,2.6),R('rooff','Front roof garden',CA,XR-.10,-1.94,ZF-.10,PAV,0,t,2.6),R('roofb','Back roof garden',CB+.16,SX-.16,ZB+.10,-2.10,PAV,pi,t,2.6)]}[p]
ODOORS={'':[('lob','porch',-5.70,-3.50,2.45),('garage','apron',GX-GW,GX+GW,GH),('sl1','estep',.35,1.30,2.10),('rec','bstep',.35,1.45,2.10)],'a':[('pasw','ring',-1.60,-.70,2.05),('pase','ring',.35,1.25,2.05)],'b':[],'c':[('lh8','rooff',-8.6,-6.6,2.30),('lh8','roofw',-3.5,-2.5,2.10),('lh8','roofb',-3.4,-2.5,2.10),('s8','roofb',-4.0,-3.1,2.10)]}
SW=1.20
fl1=lambda a,b:dict(a=a,b=b,x0=-10.05,x1=-5.89,z0=ZB,z1=ZB+SW,ax=0,s=-1,n=16,well=[-10.05,-6.85,ZB,ZB+SW],main=1,stack=1)
fl2=lambda a,b:dict(a=a,b=b,x0=XR-SW,x1=XR,z0=-5.15,z1=-.99,ax=1,s=-1,n=16,well=[XR-SW,XR,-5.15,-1.95],main=1,stack=1,flip=1)
SPAN=[Y(n) for n in range(8,-1,-1)]
class Part:pass
ALL={}
def level(n):
    if n not in ALL:ALL[n]=LV[n]()
    return ALL[n]
FACE=(-Z_,X0_,Z_,X1_)
def holes(ls):   # the windows of these levels on the outer faces: side, from, to, bottom, top, face, level
    o=[]
    for n in ls:
        r_,_,w_=level(n);I={q[0]:q for q in r_}
        for r,w,a,b,lo,hi in w_:y=I[r][8];at=FACE[w] if n<8 else {0:-Z_,2:I[r][5]+D_,3:X1_}[w];o.append((w,a,b,y+lo,y+hi,at,n))
    return o
def odoors(p):   # doors to the open: side, from, to, bottom, top, outer face, id
    o=[];r_=[q for n in PARTS[p] for q in level(n)[0]];I={q[0]:q for q in r_};J={q[0]:q for q in outs(p)}
    for a,b,p_,q_,h in ODOORS[p]:
        z,x=I[a],J[b];w=2 if abs(x[4]-z[5])<.5 else 0 if abs(z[4]-x[5])<.5 else 3 if abs(x[2]-z[3])<.5 else 1;o.append((w,p_,q_,z[8],z[8]+h,(z[4]-D_,z[2]-D_,z[5]+D_,z[3]+D_)[w],a))
    return o
def part(p):
    M=Part();L=PARTS[p];RO=[];DO=[];WI=[]
    for n in L:a,b,c=level(n);RO+=a;DO+=b;WI+=c
    lo,hi=L[0],L[-1];lows=[];tops=[]
    if lo:lows=[stair(lo-1),stair2(lo-1)]
    if hi<8:tops=[stair(hi+1),stair2(hi+1)]
    RO+=lows+tops;EXT=len(RO);RO+=outs(p);I={q[0]:i for i,q in enumerate(RO)};assert len(I)==len(RO)<=56,(p,len(RO))
    DO=[(I[a],I[b],*q) for a,b,*q in DO+ODOORS[p]]
    for q in lows+tops:
        n=int(q[0].lstrip('st'));WI+=[(q[0],0,-10.75,-9.95,1.00,2.20)] if q[0][:2]=='st' and n else [(q[0],3,-5.85,-5.20,.95,2.20)] if q[0][:2]!='st' else []
    ST=[f(I[f'{k}{n}'],I[f'{k}{n+1}']) for f,k in((fl1,'st'),(fl2,'s')) for n in range(max(lo-1,0),min(hi+1,8)) if f'{k}{n}' in I and f'{k}{n+1}' in I]
    nm={q:'hoop'+q for q in NAMES};k=NAMES.index(p);CR=[]
    if lows:CR+=[dict(to=nm[NAMES[k-1]] if k>1 else '',room=I[q[0]],r=q[0]) for q in lows]
    if tops:CR+=[dict(to=nm[NAMES[k+1]],room=I[q[0]],r=q[0]) for q in tops]
    U={i:'plain' for i,q in enumerate(RO) if q[0][:2]=='st' and q[0][2:].isdigit() or q[0][0]=='s' and q[0][1:].isdigit() or q[0] in('rec','lh0','fix')};U.update({I[r]:'conc' for r in('garage','mech','stor') if r in I})
    lv=[n for n in L[::-1]]
    M.PLAN=dict(H=HC,tx=.10,u0=.73,hdri='je_gray_park',style='hoop'+p,rail='black',midrail=False,ground=1,gy=GY,lot=[0,-1,30,22],path=[-4.6,0,13],foot=[.7,0,36.6,13.0],rooms=RO,win=[(I[r],*q,max(1,round((q[2]-q[1])/1.3))) for r,*q in WI],doors=DO,
     out={i:(5,) for i in range(EXT,len(RO))},bare=[],sky=[],stairs=ST,cross=CR,under=U,clip=99.,cliptop=.02,
     lift=dict(cx=LX,cz=LZ,r=LR,a=pi/2,solid=1,look='steel',rooms=[I[f'lh{n}'] for n in lv],cells=[I[f'lc{n}'] for n in lv],names=[f'Level {n}: {WHAT[n]}' if n else WHAT[0] for n in lv],tags=[('B',*'1234567','R')[n] for n in lv],span=SPAN))
    if p=='':M.PLAN['over']=[(I['lh2'],I['lob'],a,b,Y(2),Y(2)+2.3) for a,b in((-10.9,-8.4),(-8.2,-5.7),(-5.5,-3.1))];M.PLAN['gallery']=dict(lob='hoop')
    if p=='c':M.PLAN['way']=[(I['roofw'],I['rooff'],-1.6,6.0,2.4),(I['rooff'],I['roofb'],-2.3,15.8,2.4)]
    M.EXT=EXT;M.I=I;M.WOOD='white';M.L=L;M.p=p
    lvs=range(1,9) if p in('','a') else [n for n in range(lo-1,hi+2) if 1<=n<=8]
    ops=holes(lvs);drs=[q for k_ in (NAMES if p=='' else ('','a') if p=='a' else (p,)) for q in odoors(k_)]
    M.ops=ops;M.drs=drs
    def planes(PL,wins,doors):walls(Shell(PL,[q[:6] for q in ops],[q[:6] for q in drs],EXT),PL,EXT,p,lvs)
    def outside(g,wins,doors,glass):dress(Trim(g,EXT,GY),g,EXT,p,lvs,ops,drs,glass)
    def inside(put,g,RMS,OUT,Y0,HH,cuts):fit(g,RO,I,L,p)
    M.planes,M.outside,M.inside=planes,outside,inside
    if p:M.REG=dict(n='Ring apartment building',model='Ring apartment building',style='Seoul modern',look=0,after='himal',heat='AC',ent=[f'lh{lo}',-7.0,-2.95,0])
    return M
# ------------------------------------------------------------------ the outside
def walls(s,PL,EXT,p,lvs):
    W=s.wall;y0=GY if p=='' else Y(min(lvs));y1=TOP if 8 in lvs else Y(max(lvs))+FH
    def band(a,b,w,at,lo,hi,m=0):
        lo=max(lo,y0);hi=min(hi,y1)
        if hi>lo+.02:W(w,m,a,b,lo,hi,at)
    for w,at in((0,-Z_),(2,Z_)):
        for a,b in((X0_,BX0),(BX1,X1_)):
            band(a,b,w,at,GY,-.02,3)
            for n in range(1,8):band(a,b,w,at,Y(n)-.02 if n==1 else Y(n),Y(n)+FH)
        band(BX0,BX1,w,at,GY,-.02,3);band(BX0,BX1,w,at,-.02,BY0);band(BX0,BX1,w,at,BY1,TOP)
    if p=='':   # the front wall goes down to the garage door between the walls of the ramp
        W(2,3,GX-GW-.35,GX+GW+.35,Y(0)-.02,GY,Z_)
    for w,at in((1,X0_),(3,X1_)):
        band(-Z_,Z_,w,at,GY,-.02,3)
        for n in range(1,8):band(-Z_,Z_,w,at,Y(n)-.02 if n==1 else Y(n),Y(n)+FH)
    if p=='c' or p=='':   # the roof: a solid foot of the parapet, two heads with the stairs and the elevator
        t=TOP;e=.02;pt=.22
        for w,a,b,at in((0,X0_,X1_,-Z_),(1,-Z_,Z_,X0_),(2,X0_,X1_,Z_),(3,-Z_,Z_,X1_)):W(w,0,a,b,t,t+.55,at);W({0:2,1:3,2:0,3:1}[w],0,a+.02,b-.02,t-.05,t+.55,at-pt if w>1 else at+pt)
        fl=lambda x0,x1,z0,z1,y:PL.append((EXT,22,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
        fl(X0_+e,X1_-e,-Z_+e,Z_-e,t-.03)
        for x0,x1,z0,z1 in((CA-D_,CB+D_,-Z_+.01,-2.10+D_),(SX-D_,X1_-.01,-Z_+.01,-.10+D_)):
            for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):W(w,1,a,b,t-.03,t+3.0,at)
            fl(x0+e,x1-e,z0+e,z1-e,t+2.95)
def rip(x,n):return .42+.26*np.sin(2*pi*x/8.4+n*.85)   # how far the band at level n stands out in front of the wall
def sweep(m,mat,P,N,prof,C=(1,1,1),close=False):   # a shape drawn along a line: P points, N which way is out; prof (out, up) round the shape
    P=np.asarray(P,float);N=np.asarray(N,float);k=len(prof);V=[];U=[];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for a,(o,u) in enumerate(prof):
        b=prof[(a+1)%k];d=np.array([b[0]-o,b[1]-u]);L=hypot(*d);n2=np.array([d[1],-d[0]])/L   # each face its own corners, so that edges stay sharp
        A=np.array([p+q[:3]*o+np.array([0,1,0])*u if len(q)==3 else p for p,q in zip(P,N)]);B=np.array([p+q[:3]*b[0]+np.array([0,1,0])*b[1] for p,q in zip(P,N)]);n=len(P);F=[]
        for i in range(n-1):F+=[[i,i+1,n+i+1],[i,n+i+1,n+i]]
        nn=np.array([q*n2[0]+np.array([0,1,0])*n2[1] for q in N]);T=np.r_[A,B];F=np.array(F);c=np.cross(T[F[:,1]]-T[F[:,0]],T[F[:,2]]-T[F[:,0]])
        if (c*nn[F[:,0]%n]).sum()<0:F=F[:,::-1]
        m.add(mat,T,F,np.c_[np.r_[l,l],np.r_[np.zeros(n),np.full(n,L)]],C,np.r_[nn,nn])
def dress(t,g,EXT,p,lvs,ops,drs,glass):
    bar,B=t.bar,t.B;E=t.m
    for w,a,b,lo,hi,at,n in ops:   # dark thin frames, set back; a clear rail outside where the glass begins low
        W_=b-a;c=(a+b)/2;m=(lo+hi)/2;q=-.16;s_=1 if w>1 else -1;glass.append((w,a,b,lo,hi,at-.18*s_))
        for u in(a+.02,b-.02):bar(w,u,m,at,q,.04,hi-lo,.05,'black')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,q,W_,.04,.05,'black')
        k=max(1,round(W_/1.3))
        for i in range(1,k):bar(w,a+W_*i/k,m,at,q,.035,hi-lo-.04,.045,'black')
        for u in(a+.005,b-.005):bar(w,u,m,at,-.08,.010,hi-lo,.16)
        for y in(lo+.005,hi-.005):bar(w,c,y,at,-.08,W_,.010,.16)
        f=Y(n)
        if n>1 and lo-f<.7 and n<8:   # up to 1.2 m above the floor
            bar(w,c,f+1.22,at,-.03,W_,.035,.035,'black');bar(w,c,(lo+f+1.20)/2,at,-.03,W_-.02,f+1.20-lo-.02,.012,'clear')
    for w,a,b,lo,hi,at,i in drs:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.10,b-a+.02,.045,.22,'concr')
        for u in(a-.03,b+.03):bar(w,u,(lo+hi)/2,at,.0,.06,hi-lo+.06,.05,'black')
        bar(w,c,hi+.03,at,.0,b-a+.12,.06,.05,'black')
        for u in(a+.005,b-.005):bar(w,u,(lo+hi)/2,at,-.10,.010,hi-lo,.20)
        bar(w,c,hi-.005,at,-.10,b-a,.010,.20)
    # floor bands that ripple along both long sides and turn the corners in a round sweep; at the ring they end behind its rim
    rr=1.0
    for n in [n for n in lvs if n>1]+([9] if 8 in lvs else []):
        lo,hi=(Y(n)-.36,Y(n)+.44) if n<8 else (TOP-.36,TOP+.62)
        if n==9:continue
        pr=[(-.12,lo-Y(n)),(0,lo-Y(n)),(0,hi-Y(n)),(-.12,hi-Y(n)),];y=Y(n)
        dy=y+.04-CY;hw=sqrt(max(0,(R_+.24)**2-dy*dy)) if abs(dy)<R_+.24 else 0
        def pt(x,z):return (x,y,z)
        def side(q,x0,x1):   # along the front (q 1) or the back (-1): x from, to
            X=np.linspace(x0,x1,max(3,int(abs(x1-x0)/.42)));fade=np.clip(np.minimum(X-X0_,X1_-X)/2.2,0,1);O=rip(X,n)*fade+.30*(1-fade);return [(x,q*(Z_+o)) for x,o in zip(X,O)]
        arc=lambda cx,cz,a,b:[(cx+rr*cos(u),cz+rr*sin(u)) for u in np.linspace(a,b,9)]
        o=.30;xr,xl,zf=X1_+o,X0_-o,Z_+o
        right=[*side(1,CX+hw,xr-rr)][:-1]+arc(xr-rr,zf-rr,pi/2,0)+arc(xr-rr,-zf+rr,0,-pi/2)+side(-1,CX+hw,xr-rr)[::-1][1:]
        left=side(1,X0_-o+rr,CX-hw)[::-1][:-1]+arc(xl+rr,zf-rr,pi/2,pi)+arc(xl+rr,-zf+rr,pi,3*pi/2)+side(-1,xl+rr,CX-hw)[1:]
        for run in(right,left) if hw>.1 else ([*right,*left[::-1]],):
            Q=np.array(run,float);Q=Q[np.r_[True,np.linalg.norm(np.diff(Q,axis=0),axis=1)>1e-4]];T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.stack([T[:,1],np.zeros(len(T)),-T[:,0]],1);mid=np.array([.7,0]);
            if ((Q-mid)*N[:,[0,2]]).sum()<0:N=-N
            sweep(E,'ext',[pt(*q) for q in Q],N,pr)
            # the slab behind it, from the wall to the band: seen from above and from below
            Wx=np.clip(Q[:,0],X0_+.02,X1_-.02);Wz=np.clip(Q[:,1],-Z_+.02,Z_-.02);k=len(Q)
            for h,sg in((lo+.02,-1),(hi-.02,1)):
                V=np.r_[np.c_[Q[:,0]-N[:,0]*.06,np.full(k,h),Q[:,1]-N[:,2]*.06],np.c_[Wx,np.full(k,h),Wz]];F=np.array([f for i in range(k-1) for f in((i,i+1,k+i+1),(i,k+i+1,k+i))]);c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1]
                F=np.where((c*sg<0)[:,None],F[:,::-1],F);E.add('ext',V,F,V[:,[0,2]],(1,1,1),np.tile((0,sg*1.,0),(2*k,1)))
    if p in('','a','b','c'):ring(t,g,EXT,p,lvs)
    if p in('','c'):   # a rail of glass on the parapet, 1.2 m above the roof
        y=TOP
        for w,a,b,at in((0,X0_+.2,X1_-.2,-Z_+.12),(1,-Z_+.2,Z_-.2,X0_+.12),(2,X0_+.2,X1_-.2,Z_-.12),(3,-Z_+.2,Z_-.2,X1_-.12)):
            n=max(2,round((b-a)/2.2));l=(b-a)/n;bar(w,(a+b)/2,y+1.22,at,0,b-a+.05,.045,.055,'black')
            for i in range(n+1):bar(w,a+l*i,y+.88,at,0,.035,.68,.035,'black')
            for i in range(n):bar(w,a+l*(i+.5),y+.88,at,0,l-.10,.60,.014,'clear')
    if p=='':
        # the front door under a round-ended canopy; warm strips of light under it
        X=[(-4.6+3.0*cos(u)*(1 if abs(cos(u))>.0 else 1),0) for u in(0,)]
        P=[(-7.6+.8-.8*sin(u),3.02,8.6-.8+.8*cos(u)) for u in np.linspace(0,pi/2,7)][::-1]+[(-1.6-.8+.8*sin(u),3.02,8.6-.8+.8*cos(u)) for u in np.linspace(0,pi/2,7)]
        P=[(-7.6,3.02,Z_)]+P+[(-1.6,3.02,Z_)];Q=np.array(P);k=len(Q);c0=np.array([-4.6,0,7.4])
        for h,sg in((2.90,-1),(3.14,1)):
            V=np.r_[np.c_[Q[:,0],np.full(k,h),Q[:,2]],[[-4.6,h,Z_]]];F=np.array([(i,i+1,k) for i in range(k-1)]);c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1];F=np.where((c*sg<0)[:,None],F[:,::-1],F);E.add('ext',V,F,V[:,[0,2]],(1,1,1),np.tile((0,sg*1.,0),(k+1,1)))
        T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.stack([T[:,2],np.zeros(k),-T[:,0]],1);N=N if ((Q-c0)*N).sum()>0 else -N;sweep(E,'ext',Q,N,[(-.05,-.12),(0,-.12),(0,.12),(-.05,.12)])
        for z in(7.0,8.1):B(4.8,.02,.06,(-4.6,2.892,z),'lampg')
        for x in(-7.2,-2.0):t.lathe([(0,-.02),(.07,-.02),(.07,2.9),(0,2.9)],(x,0,8.05),12,'steel')
        for w,a,b,at in((2,-6.6,-2.6,8.74),(1,Z_,8.74,-6.6),(3,Z_,8.74,-2.6)):bar(w,(a+b)/2,(GY-.03)/2-.01,at,-.05,b-a,-GY-.02,.10,'concr')
        for a,b,c,d in((X1_,X1_+1.14,.16,1.54),(-.14,1.99,-7.36,-Z_)):B(b-a,-GY-.03,d-c,((a+b)/2,(GY-.03)/2,(c+d)/2),'concr')
        t.steps(-6.2,-3.0,8.74,1,2,'concr');t.steps(X1_+.04,X1_+1.12,1.54,1,2,'concr');t.steps(-.10,1.95,-7.36,-1,2,'concr')
def ring(t,g,EXT,p,lvs):   # the round opening: a rim on both faces, a warm lining right through the building, plants in its lowest part
    E=t.m;q0,q1=GY,TOP+1;n_=72;A=np.linspace(0,2*pi,n_+1);DK=Y(3)
    y0,y1=(-9,99) if p=='' else (Y(min(lvs)),Y(max(lvs))+FH)
    ang=[a for a in A];c=np.cos(A);s=np.sin(A)
    keep=lambda i:y0-.8<CY+R_*(s[i]+s[i+1])/2<y1+.8
    for q in(-1,1):   # the four corners between the round and the square, and the rim
        V=[];F=[];z=q*Z_
        for i in range(n_):
            if not keep(i):continue
            a,b=(A[i],A[i+1]);k=len(V)
            def sq(u):m=max(abs(cos(u)),abs(sin(u)));return (CX+R_*cos(u)/m,CY+R_*sin(u)/m)
            V+=[(CX+R_*cos(a),CY+R_*sin(a),z),(CX+R_*cos(b),CY+R_*sin(b),z),(*sq(b),z),(*sq(a),z)];f=[(k,k+1,k+2),(k,k+2,k+3)];F+=f if q>0 else [x[::-1] for x in f]
        V=np.array(V,float);F=np.array(F);cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2]*q;F=F[abs(cr)>1e-7];cr=cr[abs(cr)>1e-7];F=np.where((cr<0)[:,None],F[:,::-1],F);sk=g(EXT,'skin');sk.add('skin',V,F,V[:,:2],(1,1,1),np.tile((0,0,q*1.),(len(V),1)))
        for i in range(n_):   # rim: a white band that stands well out, rounded a little
            if not keep(i):continue
            a,b=A[i],A[i+1];pr=[(R_,-.02),(R_,.86),(R_+.10,.92),(R_+.34,.92),(R_+.42,.84),(R_+.42,-.02)]
            for (r0,o0),(r1,o1) in zip(pr,pr[1:]):
                V=np.array([(CX+r*cos(u),CY+r*sin(u),z+q*o) for r,o in((r0,o0),(r1,o1)) for u in(a,b)]);nr=(o1-o0,-(r1-r0));l=hypot(*nr);nr=(-nr[0]/l,-nr[1]/l);N=np.array([(nr[0]*cos(u),nr[0]*sin(u),q*nr[1]) for _ in(0,1) for u in(a,b)])
                f=np.array([(0,1,3),(0,3,2)]);f=f if np.cross(V[1]-V[0],V[3]-V[0])@N[0]>0 else f[:,::-1];E.add('ext',V,f,V[:,:2],(1,1,1),N)
    if p in('','a','b'):
        W=g(EXT,'oak#c08a58');zs=np.array(sorted([*np.linspace(-Z_,Z_,7),-1.90-D_,-.40+D_,.05-D_,1.55+D_]));nz=len(zs)
        for i in range(n_):
            if not keep(i) or CY+R_*(s[i]+s[i+1])/2<DK-.05:continue
            a,b=A[i],A[i+1];V=np.array([(CX+R_*cos(u),CY+R_*sin(u),z) for z in zs for u in(a,b)]);N=np.array([(-cos(u),-sin(u),0) for z in zs for u in(a,b)]);f=[]
            gate=(-1.90-D_,-.40+D_) if c[i]<0 else (.05-D_,1.55+D_)
            for j in range(nz-1):
                if CY+R_*min(s[i],s[i+1])<DK+2.34 and s[i]<0 and gate[0]<(zs[j]+zs[j+1])/2<gate[1]:continue   # nothing stands in front of the two gates
                k=2*j;f+=[(k,k+1,k+3),(k,k+3,k+2)]
            f=np.array(f);f=f if np.cross(V[1]-V[0],V[3]-V[0])@N[0]>0 else f[:,::-1];W.add('oak#c08a58',V,f,np.c_[V[:,2],np.repeat(0,len(V))+np.tile((a*R_,b*R_),nz)],(1,1,1),N)
        for i in range(0,n_,3):   # fine dark joints across the lining
            if CY+R_*s[i]>DK+.1 and keep(min(i,n_-1)):
                gate=(-1.90-D_,-.40+D_) if c[i]<0 else (.05-D_,1.55+D_);low=CY+R_*s[i]<DK+2.34 and s[i]<0
                for a_,b_ in([(-Z_+.01,gate[0]),(gate[1],Z_-.01)] if low else [(-Z_+.01,Z_-.01)]):t.B(.02,.012,b_-a_,(CX+(R_-.006)*c[i],CY+(R_-.006)*s[i],(a_+b_)/2),'black',rz=A[i]-pi/2)
        for z in(-4.2,0,4.2):   # rings of light
            for i in range(n_):
                if CY+R_*(s[i]+s[i+1])/2<DK+.6 or not keep(i):continue
                u=(A[i]+A[i+1])/2;t.B(.05,.02,.05,(CX+(R_-.012)*cos(u),CY+(R_-.012)*sin(u),z),'lampg',rz=u-pi/2) if i%2 else None
        if p!='b':
            hw=sqrt(R_*R_-(CY-DK)**2)
            sk=g(EXT,'stonef');x0,x1=CX-3.6,CX+3.6;t.B(x1-x0,.05,2*Z_-.04,(CX,DK-.055,0),'stonef')
            for q in(-1,1):   # troughs with plants close the opening at the bottom of the rim, with a rail 1.2 m high behind them
                z=q*(Z_-.05);t.B(2*hw+.9,.55,.50,(CX,DK+.22,z+q*.22),'ext');n=9
                for k in range(n):x=CX-hw+.1+2*(hw-.1)*k/(n-1);t.B(.035,1.16,.035,(x,DK+.60,q*(Z_-.16)),'black')
                t.B(2*hw+.7,.045,.055,(CX,DK+1.20,q*(Z_-.16)),'black')
                for k in range(n-1):x=CX-hw+.1+2*(hw-.1)*(k+.5)/(n-1);t.B(2*(hw-.1)/(n-1)-.08,.86,.014,(x,DK+.66,q*(Z_-.16)),'clear')
                for k in range(26):
                    x=CX-hw-.2+(2*hw+.4)*k/25;h=.30+.22*((k*7)%5)/5;K.tube(g(EXT,'leafB' if 0 else 'leaf'),'leaf',np.array([(x,DK+.45,z+q*.22),(x+.05*sin(k),DK+.45+h*.6,z+q*(.24+.03*cos(k*2))),(x+.14*sin(k*1.7),DK+.45+h,z+q*(.30+.10*cos(k)))]),.035,5) if 0 else None
            for x,s_ in((6.0,1),(11.1+.10,-1)):   # the two gates: white boxes that come out of the round lining
                a,b=(3.2,6.0) if s_>0 else (11.2,14.0);z0,z1=(-1.90-D_,-.40+D_) if s_>0 else (.05-D_,1.55+D_);y=DK;h=2.30
                t.B(b-a,.22,z1-z0,((a+b)/2,y+h+.11,(z0+z1)/2),'ext')
                for z in(z0+D_/2,z1-D_/2):t.B(b-a,h+.06,D_-.01,((a+b)/2,y+h/2,z),'ext')
                w=3 if s_>0 else 1;at=6.0 if s_>0 else 11.2;d0,d1=(-1.60,-.70) if s_>0 else (.35,1.25)
                for u0,u1,v0,v1 in((z0+D_-.01,d0,0,h),(d1,z1-D_+.01,0,h),(d0,d1,2.05,h)):t.bar(w,(u0+u1)/2,y+(v0+v1)/2,at,-.15,u1-u0,v1-v0,.29,'ext')
# ------------------------------------------------------------------ what belongs to the building inside
TONE={0:(.95,.62,.12),1:(.20,.42,.50),2:(.86,.42,.20),3:(.24,.50,.28),4:(.84,.34,.38),5:(.24,.36,.62),6:(.90,.66,.16),7:(.52,.34,.60),8:(.24,.56,.62)}
def fit(g,RO,I,L,p):
    import tower as TW
    for n in L:
        i=I[f'lc{n}'];y=Y(n);z0,z1=LZ+.80,LZ+.97;m=g(i,'steel')
        for e in(-1,1):vic.bx(m,'steel',.05,2.12,z1-z0,(LX+e*.485,y+1.06,(z0+z1)/2))
        vic.bx(m,'steel',1.02,.10,z1-z0,(LX,y+2.17,(z0+z1)/2));vic.bx(m,'steel',1.02,.012,.30,(LX,y+.004,LZ+.98))
    TW_={2:2,3:3,4:4,5:5,6:6,7:7,8:8}
    for q in RO:
        k=q[0]
        if k[:2]=='st' and k[2:].isdigit() and int(k[2:])>1:n=int(k[2:]);TW.number(g(I[k],'white'),n,(-5.9,q[8]+1.30,q[5]-.003),2,1.1,TONE[n])
    if p=='':
        i=I['garage'];y=Y(0)+.004;m=g(i,'white')   # white lines: eight stalls of 2.5 by 5 meters, one lane of six; pillars between them
        for k in range(9):vic.bx(m,'white',.10,.004,5.0,(-2.30+2.5*k,y,ZB+2.5)) if k<9 and -2.30+2.5*k<XR-.05 else None
        vic.bx(m,'white',20.0,.004,.10,(-2.30+10.0,y,ZB+.06));c=g(i,'concr');w=g(i,'white#e8b230')
        for x in(2.70,10.20):vic.bx(c,'concr',.44,2.65,.60,(x,Y(0)+1.325,ZB+4.55),r=.02);vic.bx(w,'white#e8b230',.452,.30,.612,(x,Y(0)+.75,ZB+4.55),r=.02);vic.bx(w,'white#e8b230',.452,.10,.612,(x,Y(0)+1.15,ZB+4.55),r=.02)
        for x in(2.70,14.8):vic.bx(c,'concr',.44,2.65,.44,(x,Y(0)+1.325,ZF-.30),r=.02)
_M=part('');PLAN,EXT,WOOD,planes,outside,inside,I=_M.PLAN,_M.EXT,_M.WOOD,_M.planes,_M.outside,_M.inside,_M.I
REG=dict(n='Ring apartment building',model='Ring apartment building',style='Seoul modern',look=0,after='himal',heat='AC',tp="[('bt_porc','#e9e6df'),('bt_porc','#2f3336'),('bt_porc',None)]",ent=['lob',-4.6,4.4,0],
 note='Two families of balconies, one round hole through the middle, and a garden in the hole. The wavy bands are only skin deep: behind them the floors are straight.',hs=dict(sky='sky2',yr=2020,sz='Extra large',r0=9,d='Seoul, South Korea · about 2020 · nine levels: a garage below the garden, eight homes, a café, a workshop floor, a garden in the round opening and a sauna in the sky'),
 lot="""n='Ring apartment building',D=34.9,gy=.45,dx=8.57,px=-4.6,front=(-4.6,9.0),drive=(25.0,2.5),ground='lawn',yard='hoop',deep=42.9,pit=dict(x=(6.07,11.07),z=[(6.45,-2.5),(8.9,-2.5),(22.1,-.256),(25.1,.0)],rail=24.4,room=(-2.72,18.7,-6.2,6.45),post=[(2.70,-1.65,.44,.60),(10.20,-1.65,.44,.60),(2.70,5.9,.44,.44),(14.8,5.9,.44,.44)]),lab=26.0,letter='mblack',
  body=[(-17.6,19.0,-6.5,6.5)],flat=[(-6.6,-2.6,6.5,8.74),(19.0,20.14,.16,1.54),(-.14,1.99,-7.36,-6.5)],step=[(-6.2,-3.0,8.74,9.34,-.02,-.45),(19.04,20.12,1.54,2.14,-.02,-.45),(-.10,1.95,-7.96,-7.36,-.45,-.02)],
  low=[],path=[(-4.6,14.0),(-4.6,11.0),(-4.6,9.6)],back=[],wstep=[(-6.3,-2.9,8.7,9.6)],edge=[(-17.6,19.0,-6.5,6.5),(-6.6,-2.6,6.4,8.74)],
  lamps=[(-6.4,8.2,2.7,.8),(-2.8,8.2,2.7,.8)],park=[('car_hatch',3.95,-3.6,'#d8dadc',0,-2.5),('car_suv',6.45,-3.6,'#3c4a55',0,-2.5),('car_sedan',11.45,-3.6,'#8a1f22',0,-2.5),('car_minivan',13.95,-3.6,'#dfe3e0',0,-2.5),('car_classic',16.45,-3.6,'#7fa8a0',0,-2.5)]""",yard="")
