"""The homes between the lobby and the penthouse of the 1928 tower (pent.py): seven floors, nine apartments and one floor that all residents share, a landing with the elevator and a service stair on each.
The tower is cut into parts of two floors; each part is baked, furnished and loaded on its own and stands in the same place as the whole. part('a') and so on give what a house module needs."""
import numpy as np,make as K,vic,pent as T
from math import pi,sin,cos
from ext import *
OAK,TIL,STO,PAV=T.OAK,T.TIL,T.STO,T.PAV;LX,LZ=T.LX,T.LZ;xi,zi=T.xi,T.zi;F1,FH=T.F1,T.FH;HC=2.80;BZ0,BZ1=zi+.16,T.Z_+1.02
Y=lambda n:F1+(n-2)*FH   # the floor of level n: the lobby is level 1, the homes are 2 to 8, the penthouse is 9
A0,A1,B0,B1=-xi,-3.27,-3.15,xi
def core(n):
    y=Y(n);return [(f'lh{n}',f'Level {n} landing',-3.15,1.45,-4.0,-2.30,STO,.05,y,HC),(f'lc{n}','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,y,HC),(f'tr{n}',f'Trash chute, level {n}',-.66,1.45,-5.22,-4.12,TIL,pi,y,HC),stair(n)],\
     [(f'lh{n}',f'lc{n}',LX-.46,LX+.46,2.12),(f'lh{n}',f'tr{n}',.25,1.10,2.10),(f'tr{n}',f'sw{n}',.40,1.25,2.10)],win(f'sw{n}',(0,4.90),(3,-6.20))
stair=lambda n:(f'sw{n}',f'Service stair, level {n}',-.66,xi,-zi,-5.34,TIL,1.2,Y(n),HC)
def win(r,*l):return [(r,w,c-.72,c+.72,.75,2.47,2) for w,c in l]
def two(n,W,E):   # two apartments side by side: the west one and the east one, each with a balcony over the street
    y=Y(n);R=lambda i,nm,x0,x1,z0,z1,fc,yaw:(f'{i}{n}',nm,x0,x1,z0,z1,fc,yaw,y,HC);w=lambda s:f'{s}, {n} West';e=lambda s:f'{s}, {n} East';d=lambda a,b,p,q,h=2.10:(f'{a}{n}',f'{b}{n}',p,q,h);W={**dict(we='Entry',wt='Bathroom',wb='Bedroom',wc='Closet',wk='Kitchen',wd='Den',wl='Living room'),**W};E={**dict(ee='Entry',et='Bathroom',eb='Bedroom',ek='Kitchen',ed='Den',el='Living room'),**E}
    ro=[R('wl',w(W['wl']),A0,-.06,1.60,zi,OAK,.4),R('we',w(W['we']),-4.48,A1,-4.59,-2.30,OAK,1.5),R('wt',w(W['wt']),A0,-4.60,-4.59,-2.30,TIL,.8),R('wb',w(W['wb']),A0,-2.84,-zi,-4.71,OAK,2.4),R('wc',w(W['wc']),LX-.97,LX+.97,-zi,-6.18,OAK,-1.5),R('wk',w(W['wk']),A0,A1,-2.18,1.48,TIL,.6),R('wd',w(W['wd']),B0,-.06,-2.18,1.48,OAK,.4),
        R('el',e(E['el']),.06,xi,1.60,zi,OAK,-.4),R('ee',e(E['ee']),1.57,3.45,-3.70,-2.30,OAK,-1.4),R('et',e(E['et']),1.57,3.45,-5.22,-3.82,TIL,-.4),R('eb',e(E['eb']),3.57,xi,-5.22,-2.30,OAK,-.7),R('ek',e(E['ek']),3.27,xi,-2.18,1.48,TIL,-.6),R('ed',e(E['ed']),.06,3.15,-2.18,1.48,OAK,-.4)]
    do=[d('lh','we',-3.55,-2.65),d('we','wt',-3.35,-2.55),d('we','wb',-4.35,-3.50),d('wb','wc',-7.35,-6.55),d('we','wk',-4.35,-3.45),d('wk','wl',-5.85,-4.45,2.30),d('wd','wl',-2.75,-1.85),
        d('lh','ee',-3.55,-2.70),d('ee','et',2.55,3.35),d('ee','eb',-3.50,-2.70),d('ee','ed',1.90,2.80),d('ed','ek',-.95,-.05),d('ed','el',1.0,2.40,2.30),d('ek','el',4.30,5.70,2.30),(f'wl{n}',f'bw{n}',-2.37,-.93,2.35),(f'el{n}',f'be{n}',.93,2.37,2.35)]
    wi=[*win(f'wl{n}',(1,3.10),(1,6.20),(2,-4.90)),*win(f'wt{n}',(1,-3.10)),*win(f'wb{n}',(0,-4.90),(1,-6.20)),*win(f'wc{n}',(0,-1.65)),*win(f'wk{n}',(1,0.)),*win(f'el{n}',(3,3.10),(3,6.20),(2,4.90)),*win(f'eb{n}',(3,-3.10)),*win(f'ek{n}',(3,0.))]
    ba=[(f'bw{n}',f'Balcony, {n} West',-2.65+.04,-.65-.04,BZ0,BZ1,PAV,.1,y,2.7),(f'be{n}',f'Balcony, {n} East',.65+.04,2.65-.04,BZ0,BZ1,PAV,-.1,y,2.7)]
    return ro,do,wi,ba
def commons(n):
    y=Y(n);R=lambda i,nm,x0,x1,z0,z1,fc,yaw:(i,nm,x0,x1,z0,z1,fc,yaw,y,HC);L=f'lh{n}'
    ro=[R('big','Long-table room',B0,3.15,1.60,zi,OAK,.2),R('gal','Residents’ gallery',B0,1.45,-2.18,1.48,STO,.1),R('pkit','Party kitchen',A0,A1,-2.18,4.05,TIL,.6),R('lot','Library of things',A0,A1,4.17,zi,OAK,.7),R('play','Playroom',3.27,xi,-2.18,4.59,OAK,-.5),R('game','Game room',3.27,xi,4.71,zi,OAK,-.7),R('cwc','Commons bathroom',1.57,3.15,-2.18,1.48,TIL,-.2),
        R('fix','Repair workshop',1.57,xi,-5.22,-2.30,T.TIL,-.8),R('gsl','Guest sitting room',A0,A1,-4.74,-2.30,OAK,.9),R('gsb','Guest bedroom',A0,-2.84,-zi,-4.86,OAK,2.4),R('gst','Guest bathroom',LX-.97,LX+.97,-zi,-6.18,TIL,-1.5)]
    do=[(L,'gal',-1.60,-.10,2.25),(L,'gsl',-3.55,-2.65,2.10),(L,'fix',-3.55,-2.65,2.10),('gsl','gsb',-5.40,-4.55,2.10),('gsb','gst',-7.35,-6.55,2.10),('gal','pkit',-1.25,-.15,2.20),('gal','big',-1.95,.25,2.35),('gal','cwc',-.95,-.10,2.10),('pkit','lot',-5.40,-4.50,2.10),('pkit','big',2.05,3.45,2.30),('big','lot',5.25,6.15,2.10),('big','play',2.10,3.50,2.30),('big','game',5.25,6.15,2.10),('play','game',4.45,5.35,2.10)]
    wi=[*win('gsl',(1,-3.10)),*win('gsb',(0,-4.90),(1,-6.20)),*win('gst',(0,-1.65)),*win('pkit',(1,0.),(1,3.10)),*win('lot',(1,6.20),(2,-4.90)),*win('big',(2,-1.65),(2,1.65)),*win('fix',(3,-3.10)),*win('play',(3,0.),(3,3.10)),*win('game',(3,6.20),(2,4.90))]
    return ro,do,wi,[]
def toys(n):   # one home over the whole floor: a toymaker, twins
    y=Y(n);R=lambda i,nm,x0,x1,z0,z1,fc,yaw:(f't{i}',nm,x0,x1,z0,z1,fc,yaw,y,HC);d=lambda a,b,p,q,h=2.10:(f't{a}',f't{b}',p,q,h);L=f'lh{n}'
    ro=[R('liv','Living room of the toymaker',B0,3.15,1.60,zi,OAK,.2),R('foy','Foyer of the toymaker',B0,1.45,-2.18,1.48,OAK,.1),R('din','Dining room',3.27,xi,1.60,zi,OAK,-.6),R('kit','Kitchen, level 4',3.27,xi,-2.18,1.48,TIL,-.6),R('wrk','Toy workshop',1.57,xi,-5.22,-2.30,OAK,-.8),R('lau','Laundry and pantry',1.57,3.15,-2.18,1.48,TIL,-.2),
        R('pas','Corridor',-4.18,A1,-4.59,1.48,OAK,.1),R('twn','Twins’ room',A0,A1,1.60,zi,OAK,.5),R('stu','Puppet guest room',A0,-4.30,-2.18,1.48,OAK,.6),R('fb','Family bathroom',A0,-4.30,-4.59,-2.30,TIL,.8),R('mb','Main bedroom, level 4',A0,-2.84,-zi,-4.71,OAK,2.4),R('mt','Small bathroom, level 4',LX-.97,LX+.97,-zi,-6.18,TIL,-1.5)]
    do=[(L,'tfoy',-1.60,-.60,2.15),(L,'twrk',-3.55,-2.70,2.10),d('foy','pas',-.95,-.05),d('foy','liv',-1.75,.05,2.35),d('foy','lau',-.95,-.15),d('lau','kit',-.95,-.15),d('liv','din',3.80,5.40,2.35),d('din','kit',4.20,5.60,2.30),d('kit','wrk',4.35,5.20),d('pas','mb',-4.14,-3.31),d('mb','mt',-7.35,-6.55),d('pas','fb',-3.95,-3.15),d('pas','stu',-.42,.42),d('pas','twn',-4.14,-3.31)]
    wi=[*win('tliv',(2,-1.65),(2,1.65)),*win('tdin',(2,4.90),(3,3.10),(3,6.20)),*win('tkit',(3,0.)),*win('twrk',(3,-3.10)),*win('ttwn',(1,3.10),(1,6.20),(2,-4.90)),*win('tstu',(1,0.)),*win('tfb',(1,-3.10)),*win('tmb',(0,-4.90),(1,-6.20)),*win('tmt',(0,-1.65))]
    return ro,do,wi,[]
def baker(n):   # one home over the whole floor: three generations round a very big kitchen
    y=Y(n);R=lambda i,nm,x0,x1,z0,z1,fc,yaw:(f'b{i}',nm,x0,x1,z0,z1,fc,yaw,y,HC);d=lambda a,b,p,q,h=2.10:(f'b{a}',f'b{b}',p,q,h);L=f'lh{n}'
    ro=[R('kit','The big kitchen',B0,3.15,1.60,zi,TIL,.2),R('foy','Foyer of the bakers',B0,1.45,-2.18,1.48,OAK,.1),R('liv','Living room, level 6',3.27,xi,1.60,zi,OAK,-.6),R('hrb','Herb room',A0,A1,4.71,zi,TIL,.7),R('tee','Teenager’s room',A0,A1,1.60,4.59,OAK,.6),R('pan','Pantry',1.57,3.15,-.96,1.48,TIL,-.2),R('vst','Small hall',1.57,3.15,-2.18,-1.08,OAK,-1.4),
        R('mbd','Main bedroom, level 6',1.57,xi,-5.22,-2.30,OAK,-.8),R('clo','Walk-in closet, level 6',3.27,xi,-2.18,-1.08,OAK,-1.5),R('mbt','Main bathroom, level 6',3.27,xi,-.96,1.48,TIL,-.6),R('pas','Corridor, level 6',-4.18,A1,-4.59,1.48,OAK,.1),R('cab','Ship’s cabin bedroom',A0,-4.30,-2.18,1.48,OAK,.6),R('fb','Family bathroom, level 6',A0,-4.30,-4.59,-2.30,TIL,.8),R('gpb','Grandparents’ room',A0,-2.84,-zi,-4.71,OAK,2.4),R('gpt','Grandparents’ bathroom',LX-.97,LX+.97,-zi,-6.18,TIL,-1.5)]
    do=[(L,'bfoy',-1.60,-.60,2.15),(L,'bpas',-3.55,-2.70,2.10),d('foy','pas',-.95,-.05),d('foy','kit',-1.75,.05,2.35),d('foy','pan',-.20,.65),d('foy','vst',-2.06,-1.20),d('pan','kit',1.95,2.75),d('kit','liv',3.80,5.40,2.35),d('kit','hrb',5.40,6.30),d('vst','mbd',1.95,2.80),d('vst','clo',-2.06,-1.22),d('clo','mbt',5.35,6.15),d('pas','gpb',-4.14,-3.31),d('gpb','gpt',-7.35,-6.55),d('pas','fb',-3.95,-3.15),d('pas','cab',-.42,.42),d('pas','tee',-4.14,-3.31)]
    wi=[*win('bkit',(2,-1.65),(2,1.65)),*win('bliv',(2,4.90),(3,3.10),(3,6.20)),*win('bmbt',(3,0.)),*win('bmbd',(3,-3.10)),*win('btee',(1,3.10)),*win('bhrb',(1,6.20),(2,-4.90)),*win('bcab',(1,0.)),*win('bfb',(1,-3.10)),*win('bgpb',(0,-4.90),(1,-6.20)),*win('bgpt',(0,-1.65))]
    return ro,do,wi,[]
def books(n):   # one home over the whole floor, and most of it is a library
    y=Y(n);R=lambda i,nm,x0,x1,z0,z1,fc,yaw:(f'k{i}',nm,x0,x1,z0,z1,fc,yaw,y,HC);d=lambda a,b,p,q,h=2.10:(f'k{a}',f'k{b}',p,q,h);L=f'lh{n}'
    ro=[R('lib','The great library',A0,xi,1.60,zi,OAK,.2),R('foy','Card catalog hall',B0,1.45,-2.18,1.48,STO,.1),R('map','Map and globe room',3.27,xi,-2.18,1.48,OAK,-.6),R('nok','Secret reading nook',1.57,3.15,-2.18,1.48,OAK,-.2),R('wri','Writing room',1.57,xi,-5.22,-2.30,OAK,-.8),
        R('kit','Kitchen, level 8',A0,A1,-2.18,1.48,TIL,.6),R('drs','Dressing room, level 8',A0,A1,-4.74,-2.30,OAK,.9),R('bed','Bedroom, level 8',A0,-2.84,-zi,-4.86,OAK,2.4),R('bat','Bathroom, level 8',LX-.97,LX+.97,-zi,-6.18,TIL,-1.5)]
    do=[(L,'kfoy',-1.60,-.60,2.15),(L,'kdrs',-3.55,-2.70,2.10),(L,'kwri',-3.55,-2.70,2.10),d('foy','lib',-2.05,.35,2.35),d('foy','nok',-.95,-.05,2.10),d('map','lib',4.20,5.60,2.30),d('map','wri',4.35,5.20),d('kit','lib',-5.65,-4.25,2.30),d('kit','drs',-4.95,-4.10),d('drs','bed',-5.40,-4.55),d('bed','bat',-7.35,-6.55),('klib','bk8',-2.37,-.93,2.35),('klib','bk8',.93,2.37,2.35)]
    wi=[*win('klib',(2,-4.90),(2,4.90),(1,3.10),(1,6.20),(3,3.10),(3,6.20)),*win('kmap',(3,0.)),*win('kwri',(3,-3.10)),*win('kkit',(1,0.)),*win('kdrs',(1,-3.10)),*win('kbed',(0,-4.90),(1,-6.20)),*win('kbat',(0,-1.65))]
    return ro,do,wi,[('bk8','Reading balcony',-2.61,2.61,BZ0,BZ1,PAV,.1,y,2.7)]
FLOORS={2:lambda:commons(2),
 3:lambda:two(3,dict(wd='Practice room',wl='Music room'),dict(ed='Fabric room',el='Costume studio')),
 4:lambda:toys(4),
 5:lambda:two(5,dict(wd='Seedling room',wl='Jungle room',wt='Fern bathroom'),dict(ed='Star room',el='Observatory')),
 6:lambda:baker(6),
 7:lambda:two(7,dict(wd='Trunk room',wl='Room of maps',wc='Hammock nook'),dict(ed='Paint room',el='Painter’s studio')),
 8:lambda:books(8)}
WHAT={2:'Residents’ floor',3:'Musicians · Costume maker',4:'Toymaker and twins',5:'Plant collector · Stargazer',6:'Three generations of bakers',7:'Traveler · Painter',8:'Book collector'}
PARTS=dict(a=(2,3),b=(4,5),c=(6,7),d=(8,))
def flight_(a,b):return dict(a=a,b=b,x0=.35,x1=4.35,z0=-zi,z1=-zi+T.SW,ax=0,s=-1,n=16,well=[.35,3.40,-zi,-zi+T.SW],main=1,stack=1)
class Part:pass
def part(p):
    M=Part();L=PARTS[p];RO=[];DO=[];WI=[];BA=[]
    for n in L:
        a,b,c=core(n);r,d,w,o=FLOORS[n]();RO+=a+r;DO+=b+d;WI+=c+w;BA+=o
    lo,hi=L[0],L[-1]
    if p=='a':RO.append(('sw1','Service hall',-.66,xi,-zi,-4.12,TIL,1.2,0.,3.0));low='sw1'
    else:RO.append(stair(lo-1));low=f'sw{lo-1}';WI+=win(low,(0,4.90),(3,-6.20))
    if p=='d':
        RO.append(('sst','Top of the service stair',.82,T.E,-zi,-6.50,TIL,1.2,T.V,T.HP));top='sst';WI+=[('sst',0,1.30,2.0,1.35,2.35,1),('sst',0,3.0,4.40,.75,2.45,2)]
    else:RO.append(stair(hi+1));top=f'sw{hi+1}';WI+=win(top,(0,4.90),(3,-6.20))
    under=[low,top] if p!='d' else [low]
    EXT=len(RO);RO+=BA;I={q[0]:i for i,q in enumerate(RO)};assert len(I)==len(RO)<=48,(p,len(RO))
    ST=[dict(flight_(I[low],I[f'sw{lo}']),**(dict(x1=5.63,n=21,well=[.35,4.15,-zi,-zi+T.SW]) if p=='a' else {}))]+[flight_(I[f'sw{n}'],I[f'sw{n+1}']) for n in L[:-1]]
    ST.append(flight_(I[f'sw{hi}'],I[top]) if p!='d' else dict(a=I['sw8'],b=I['sst'],x0=1.70,x1=5.62,z0=-zi,z1=-zi+T.SW,ax=0,s=-1,n=16,well=[1.70,4.60,-zi,-zi+T.SW],main=1))
    CR=[dict(to={'a':'','b':'penta','c':'pentb','d':'pentc'}[p],room=I[low],r='back' if p=='a' else low)]+([dict(to={'a':'pentb','b':'pentc','c':'pentd'}[p],room=I[top],r=top)] if p!='d' else [dict(to='',r='pass',box=[.82,1.24,-7.50,-6.65,T.V],at=[.26,-7.07,pi/2,T.V])])
    M.PLAN=dict(H=HC,tx=.11,u0=.73,hdri='je_gray_park',style='pent'+p,rail='black',midrail=False,ground=1,gy=T.GY,lot=T.PLAN['lot'],path=T.PLAN['path'],foot=T.PLAN['foot'],rooms=RO,win=[(I[r],*q) for r,*q in WI],doors=[(I[a],I[b],*q) for a,b,*q in DO],
     out={i:(5,) for i in range(EXT,len(RO))},bare=[],sky=[],stairs=ST,cross=CR,under={I[r]:'plain' for r in dict.fromkeys(under+[f'sw{n}' for n in L]+[f'tr{n}' for n in L])},
     lift=dict(cx=LX,cz=LZ,r=T.LR,a=pi/2,solid=1,rooms=[I[f'lh{n}'] for n in L[::-1]],cells=[I[f'lc{n}'] for n in L[::-1]],names=[f'Level {n}: {WHAT[n]}' for n in L[::-1]],tags=[str(n) for n in L[::-1]],span=T.SPAN))
    M.EXT=EXT;M.I=I;M.WOOD='white';M.L=L;M.stairs_=[low,top]+[f'sw{n}' for n in L];ks=[n-2 for n in range(max(2,lo-1),min(8,hi+1)+1)]
    ops=[q for q in T.homes('wb',ks)];drs=[q for q in T.homes('d',[n-2 for n in L])]
    ops=[q for q in ops]+[(0,*q[1:5],-T.Z_,'w',7) for q in (T.SST if p=='d' else ())]
    def planes(PL,wins,doors):
        s=Shell(PL,[q[:6] for q in ops if q[6]=='w'],[q[:6] for q in drs],EXT);W=s.wall
        for k in ks:
            for w,a,b,at in((0,-T.X_,T.X_,-T.Z_),(1,-T.Z_,T.Z_,-T.X_),(2,-T.X_,T.X_,T.Z_),(3,-T.Z_,T.Z_,T.X_)):W(w,0,a,b,F1+k*FH,F1+(k+1)*FH,at)
        if p=='d':W(0,0,-T.X_,T.XE,T.V-.03,T.U-.03,-T.Z_)
    def outside(g,wins,doors,glass):
        t=Trim(g,EXT,T.GY);bar=t.bar;f=T.casement(t,glass)
        for w,a,b,lo,hi,at,q,k in ops+drs:
            if q=='b':continue
            f(w,a,b,lo,hi,at,True,head=q=='d' or k==7,sill=q=='w')
            for u in(a+.006,b-.006):bar(w,u,(lo+hi)/2,at,-.07,.012,hi-lo,.14)
            for y in(lo+.006,hi-.006):bar(w,(a+b)/2,y,at,-.07,b-a,.012,.14)
        for n in L:
            for x0,x1 in T.BALC.get(n-2,()):T.balcony(t,x0,x1,Y(n))
    def inside(put,g,RMS,OUT,Y0,HH,cuts):
        for n in L:
            i=I[f'lc{n}'];y=Y0[i];z0,z1=LZ+.80,LZ+.97;m=g(i,'brass')
            for e in(-1,1):vic.bx(m,'brass',.05,2.12,z1-z0,(LX+e*.485,y+1.06,(z0+z1)/2))
            vic.bx(m,'brass',1.02,.10,z1-z0,(LX,y+2.17,(z0+z1)/2));vic.bx(m,'brass',1.02,.012,.30,(LX,y+.004,LZ+.98))
        for r in RO:
            if r[0][:2]=='sw' and r[0]!='sw1':n=int(r[0][2:]);i=I[r[0]];number(g(i,'white'),n,(2.9,r[8]+1.42,-5.34-.003),2,1.25,TONE[n]);number(g(i,'white'),n,(xi-.003,r[8]+1.55,-5.62),3,.34,TONE[n]);T.stairbars(g,i,0,4.18,5.62,r[8]);T.stairbars(g,i,3,-6.92,-5.48,r[8])
        if p=='d':T.firedoor(g,I['sst'],.82,-7.50,-6.65,T.V,1)
    M.planes=planes;M.outside=outside;M.inside=inside
    M.REG=dict(n='Apartment tower',model='Apartment tower',style='Apartment tower',look=0,after='factory',heat='rad()',ent=[f'lh{lo}',-.85,-3.1,0])
    return M
TONE={2:(.70,.36,.10),3:(.12,.38,.40),4:(.68,.20,.16),5:(.16,.40,.20),6:(.78,.55,.12),7:(.18,.28,.52),8:(.42,.20,.36)}
def number(m,n,c,w,h,C):   # a big numeral painted on a wall (w: 2 the wall that faces -z, 3 the one that faces -x)
    from shapely.geometry import LineString;from shapely.ops import unary_union,triangulate;import mapbox_earcut as ec
    arc=lambda x,y,rx,ry,a,b,k=18:[(x+rx*cos(t),y+ry*sin(t)) for t in np.linspace(a*pi/180,b*pi/180,k)]
    D={2:[arc(0,.72,.24,.24,170,-35)+[(-.24,.04),(.26,.04)]],3:[arc(0,.74,.21,.21,150,-90)+[(-.03,.53)],arc(0,.28,.25,.25,90,-150)],4:[[(.10,.02),(.10,.96),(-.26,.32),(.26,.32)]],5:[[(.22,.95),(-.17,.95),(-.20,.55)]+arc(0,.32,.25,.29,115,-140)],6:[[(.14,.96)]+arc(.02,.42,.27,.36,110,180)+arc(0,.29,.25,.27,180,540)],7:[[(-.25,.95),(.25,.95),(-.06,.02)]],8:[arc(0,.73,.20,.21,-90,270),arc(0,.28,.25,.25,90,450)]}[n]
    G=unary_union([LineString(l).buffer(.065,quad_segs=6,cap_style='round',join_style='round') for l in D]);s=h
    for q in getattr(G,'geoms',[G]):
        rings=[np.array(q.exterior.coords[:-1])]+[np.array(r.coords[:-1]) for r in q.interiors];V=np.concatenate(rings).astype(np.float32);F=ec.triangulate_float32(V,np.cumsum([len(r) for r in rings]).astype(np.uint32)).reshape(-1,3);x,y=V[:,0]*s,(V[:,1]-.48)*s
        P=np.stack([c[0]-x,c[1]+y,np.full(len(x),c[2])],1) if w==2 else np.stack([np.full(len(x),c[0]),c[1]+y,c[2]+x],1);N=np.array((0,0,-1.) if w==2 else (-1.,0,0));nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])@N;F=F.copy();F[nn<0]=F[nn<0][:,::-1];m.add('white',P,F,V*s,C,np.tile(N,(len(P),1)))
