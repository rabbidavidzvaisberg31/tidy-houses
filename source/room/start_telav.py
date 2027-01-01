"""Furnishes the Tel Aviv apartment house -> site/start_telav.json"""
from startlib import *
from math import pi
import numpy as np
H=House('telav');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);M=H.M;C={e['id'] for e in json.load(open('site/catalog.json'))};G,U,V,W4,Q=M.G,M.U,M.V,M.W_,M.Q
AQ,CR,YE,BL,CO,WH,RU='#a9c6bd','#efe6d0','#d9b25e','#7fa3b5','#c98a6a','#ffffff','#a8553a'
TZ=['terraz','#d9d2c4'];TC=['checkf','#d8d2c4'] if 0 else ['terraz','#c9c6ba'];CE=['paint','#f6f2e8']
for q in H.R:
    if q[0] in('step','under','roof','rool','roob') or q[0][:3]=='bal':H.S[q[0]+'.5']=['terraz','#d3ccbd'];continue
    H.paint(q[0],['smooth','#efe9dc']);H.S[q[0]+'.5']=TZ;H.ceil(q[0],CE)
for q,t in dict(lobby='#dfe3d6',st1='#dfe3d6',st2='#dfe3d6',st3='#dfe3d6',top='#dfe3d6',liv1='#efe6d3',liv2='#dfe6e6',liv3='#ece2cb',main1='#d5dfe0',kids1='#f0dfb4',sew1='#e8d5cb',bed2='#c9d8dc',stud='#e6d9c0',main3='#d9dfcf',kids3='#d3d9cc',sew3='#8c5a50').items():H.paint(q,['smooth',t])
for q in('kit1','kit2','kit3','kitc','bath1','bath2','bath3','bthc','laun'):H.paint(q,['subway',dict(kit1='#e8efe9',kit2='#f3eee0',kit3='#e6ecee',kitc='#f2ead8',bath1='#dfe9ea',bath2='#eef0ea',bath3='#e3ebdf',bthc='#eceae2',laun='#f0eee6')[q]]);H.S[q+'.5']=['hexa','#dedace']
for q in('bikes','stor','mech'):H.S[q+'.5']=['concr' if 0 else 'cement','#b9b4a8'];H.ceil(q,['paint','#e9e5da'])
H.S.update({'ext.0':['stucco','#f6f0e2'],'ext.1':['stucco','#e9e1d0'],'ext.2':['cement','#c9c3b6'],'ext.3':['stucco','#e9e1d0'],'ext.4':['limest','#d3ccbd']})
def sw(r,wl,u,y=1.95):w(r,wl,u,y,'tb_sco');lit()
def ac(r,wl,u,y=2.52):w(r,wl,u,y,'minis')
def owl(x,z,y,wl):a('tb_owl',x,z,y,YAW[wl],wl=wl,ab=True);lit()
def tbl(x,z,yaw=0,t=None,ch=6,ct=None):   # a table with its chairs; returns the table
    k=a('tb_tab',x,z,yaw=yaw,t=t);P=[(-.38,-.62,N),(.38,-.62,N),(-.38,.62,D),(.38,.62,D),(-.93,0,W),(.93,0,E)][:ch] if ch!=2 else [(-.93,0,W),(.93,0,E)]
    for dx,dz,y in P:
        if yaw:dx,dz=dz,-dx;y={N:W,W:D,D:E,E:N}[y]
        a('tb_din',x+dx,z+dz,yaw=y,t=ct)
    return k
def rr(q):H.y=H.R[I[q]][8];return I[q]   # from here on things stand on the floor of this room
# ---- entrance, and the shared rooms on the ground floor
r=rr('lobby');a('cumbs',-.72,4.95,yaw=E);w(r,3,3.3,1.55,'cork');w(r,3,2.45,1.5,'tk_mbx');a('dmat',-1.35,4.95,yaw=0);[c(r,-1.06,z,'tb_cei') for z in(.5,3.6)]
r=rr('bikes');[a('bikea',-3.42,z) for z in(.75,2.60)];a('bikea',-3.42,4.0) if 0 else None;a('bikek',-4.30,3.9);a('ws_brl',-6.68,1.60,yaw=W);on(top(),.5,.95,0,'toolb');w(r,0,-6.02,1.55,'ws_pbt') if 0 else None;a('ki_str',-3.45,4.28);a('sy_bod',-6.60,4.55,yaw=D);a('steelsh',-6.42,-1.13) if 0 else None
a('tb_stl',-5.95,1.6);a('laddr',-6.70,-.55,yaw=W);[c(r,x,1.8,'tb_cei') for x in(-5.9,-4.1)]
r=rr('stor');[a('ap_cag',x,-5.46) for x in(-6.22,-4.68)];a('ap_cag',-3.76,-3.55,yaw=E)
for x,z,n,t in((-6.55,-5.75,'cardb',None),(-6.10,-5.80,'cardb',None),(-4.95,-5.75,'basket',None),(-4.45,-5.78,'cardb',None),(-3.50,-3.9,'cardb',None),(-3.45,-3.35,'basket',None)):a(n,x,z)
a('scoot',-6.6,-2.2) if 0 else None;c(r,-5.3,-3.4,'tb_cei');c(r,-3.9,-4.6,'tb_cei') if 0 else None
r=rr('mech');a('boilr',-2.53,-4.55,yaw=W);a('ptank',-.88,-5.88);a('ptank',-.88,-5.1) if 0 else None;w(r,3,-3.2,1.5,'epanl');a('toolb',-2.62,-2.1,yaw=W);c(r,-1.7,-3.9,'tb_cei')
# ---- the garden hall under the house
r=rr('under');a('pingp',1.75,-3.85);[a('tb_bch',x,z,yaw=y,t=t) for x,z,y,t in((.75,3.45,90,BL),(.75,2.45,90,CO))];a('mlemt',3.05,4.35);a('moliv',.25,4.50);a('mherb',.05,-1.15,yaw=W);[owl(-.24,z,2.15,1) for z in(-4.9,-.3,2.6)];[c(r,1.7,z,'tb_cei') for z in(-3.8,2.6)]
r=rr('step');c(r,-1.6,6.35,'tb_cei');a('je_ger',-2.55,6.10) if 0 else a('pgera' if 'pgera' in C else 'mherb',-2.68,6.02)
# ---- the same bones on each floor
def landing(n):r=rr('st%d'%n);[c(r,-1.06,z,'tb_cei') for z in(.3,3.4)];w(r,3,4.9,1.6,('a_wave','a_shore','a_olive')[n-1]) if 0 else None
def kitchen(n,t):
    r=rr('kit%d'%n);k=a('tb_kit',4.10,-5.88,t=t);on(k,-.15,.90,-.02,'kettle' if n==1 else 'mmoka' if n==2 else 'tb_wck');a('tb_snk',5.01,-5.88,t=t);k=a('tb_kit',5.92,-5.88,t=t);on(k,.05,.90,-.02,('tb_sal','lemon','gr_app')[n-1]);a('tb_stv',6.70,-5.91);w(r,0,6.70,2.05,'hd_vis');a('broom',3.52,-5.95)
    a('fridge',3.71,-4.55,yaw=W);k=a('tb_kit',6.68,-4.05,yaw=E,t=t);on(k,.1,.90,0,('oj','de_sip','jarp')[n-1]);on(k,-.22,.90,.02,('orang','jarc','oj')[n-1]);k=a('rtab2',5.25,-3.35);[a('tb_stl',5.25+dx,-3.35+dz) for dx,dz in((-.62,.15),(.1,.66))];on(k,0,.75,0,('tb_mel','orang','tb_sal')[n-1])
    c(r,5.25,-3.35,'tb_cei');c(r,5.2,-5.1,'tb_cei');a('basket',6.72,-2.0)
def bath(n,x0=.30):
    r=rr('bath%d'%n);a('tub',.78,-5.30,yaw=W);a('toilet',2.70,-5.86);w(r,3,-5.55,.75,'bt_hold');a('psink',2.92,-4.30,yaw=E);w(r,3,-4.30,1.62,'mirr' if 0 else 'th_mir');[sw(r,3,z,1.72) for z in(-3.72,-4.88)];a('washer',.64,-3.25,yaw=W);on(top(),0,.85,0,'towelr');a('bmat',1.65,-5.2,yaw=90);w(r,1,-4.10,1.25,'towbar');c(r,1.75,-4.4,'tb_cei')
def corr(n):
    r=rr('cor%d'%n);w(r,0,.45,1.72,'no_hok');a('shoer',.45,-2.51);c(r,1.0,-2.1,'tb_cei');c(r,-2.6 if n!=2 else -1.4,-2.1,'tb_cei')
for n in(1,2,3):landing(n);corr(n);bath(n)
kitchen(1,AQ);kitchen(2,YE);kitchen(3,BL)
def balcony(n,t1,t2):
    r=rr('bal%d'%n);a('tb_bch',4.4,6.10,yaw=0,t=t1);a('tb_bch',5.5,6.10,yaw=0,t=t2);a('tb_pla',7.95,6.15);a('mlemt' if n!=2 else 'moliv',.35,6.45);k=a('bistro',3.2,6.15);on(k,0,.742,0,('tb_jug','oj','tb_mel')[n-1]);y=(0,U,V,W4)[n];[owl(x,5.26,y+2.15,0) for x in(.45,3.1)]
    r=rr('bals%d'%n);a('mherb',8.38,3.5,yaw=E);a('mherb',8.38,2.4,yaw=E);owl(7.26,2.95,y+2.15,1)
balcony(1,CO,BL);balcony(2,BL,YE);balcony(3,'#6b7d5c',CO)
for n in(1,2,3):rr('ball%d'%n);a('tb_stl',-3.75,6.0);a('mherb',-6.1,6.05);owl(-4.85,5.26,(0,U,V,W4)[n]+2.15,0)
# ---- level 2: a family with two children
r=rr('liv1');s=a('tb_sid',-.14,-.20,yaw=W);on(s,-.40,.84,0,'de_rad');on(s,.35,.84,0,'v1');w(r,1,-.20,1.62,'tb_art');a('rugw',1.45,2.45,yaw=90,t='#c9b48a');a('tb_sof',.06,2.45,yaw=W,t='#4f6f78');k=a('tb_low',1.25,2.45);on(k,.05,.42,.05,'tb_til') if 0 else on(k,0,.42,0,'tb_mel');[a('tb_arm',2.45,z,yaw=E,t='#c9a557') for z in(1.75,3.15)];a('tb_flo',-.10,3.85,t=CO)
w(r,1,2.45,1.75,'a_shore');a('tb_gls',3.30,-1.20);k=tbl(5.15,.95,ch=6);on(k,0,.75,0,'tb_til');c(r,5.15,.95,'tb_pen',t=AQ);c(r,1.3,1.6,'tb_cei');ac(r,0,1.4);a('pramd' if 0 else 'fidleaf' if 'fidleaf' in C else 'moliv',6.60,4.55);a('ctrai',2.9,4.2) if 0 else None
r=rr('main1');b=a('tb_bed',-.90,-4.70,yaw=E,t='#7fa3b5');[a('tb_nst',-.02,z,yaw=E) for z in(-5.84,-3.56)];[on(top()-i,.0,.54,0,'tb_lmp',t=AQ) for i in(0,)];lit();a('tb_war',-3.15,-3.11,yaw=D);a('tb_arm',-3.75,-5.55,yaw=40,t='#c9a557');w(r,2,-2.0,1.62,'th_mir');a('rugc',-1.9,-4.7,yaw=90);c(r,-2.3,-4.5,'tb_cei');ac(r,3,-4.7)
r=rr('sew1');a('treadl',-6.72,-4.5,yaw=W);a('tb_din',-6.05,-4.5,yaw=E);a('steelsh',-5.25,-5.94);a('dr_frm',-6.62,-5.80);k=a('tb_tab',-5.65,-3.32,yaw=0);on(k,-.35,.75,0,'iron');on(k,.3,.75,0,'st_mac' if 0 else 'towelr');c(r,-5.75,-4.4,'tb_pen',t=RU)
r=rr('clo1');w(r,0,-5.75,1.85,'rodsh');a('shoer',-6.55,-2.50);a('basket',-4.80,-2.40);c(r,-5.75,-1.95,'tb_cei')
r=rr('kids1');[a('tb_day',-3.46,z,yaw=E,t=t) for z,t in((1.05,'#a8553a'),(3.85,'#6b7d5c'))];a('tb_nst',-3.25,2.46,yaw=E);on(top(),0,.54,0,'tb_lmp',t=YE);lit();k=a('tb_dsk',-6.68,2.55,yaw=W);on(k,-.10,.755,0,'tb_prs');on(k,.42,.755,-.08,'globew');a('tb_din',-6.10,2.45,yaw=E);a('booklow',-4.86,-1.21);on(top(),-.35,.76,0,'bear') if 'bear' in C else None;on(top() if 0 else len(H.L)-1,.3,.76,0,'shell') if 0 else None
w(r,3,2.46,1.85,'th_kit');a('rugr',-5.1,1.3);a('ctrai',-5.2,1.6);a('blocks',-4.7,1.0);a('tb_pad',-5.6,.7) ;c(r,-5.0,1.8,'tb_cei');ac(r,1,4.35);a('no_mus',-6.6,4.5) if 0 else a('toyb' if 'toyb' in C else 'basket',-6.72,.75)
# ---- level 3: a painter who swims every morning, and a musician in one room
r=rr('liv2');a('tb_day',.05,2.35,yaw=W,t='#33475a');k=a('tb_low',1.30,2.35);on(k,0,.42,0,'tb_jug');a('tb_arm',2.45,2.35,yaw=E,t='#a8553a');a('rugj',1.35,2.35,yaw=90);w(r,1,2.35,1.75,'a_wave');a('tb_gls',-.19,-.55,yaw=W);a('tb_flo',-.10,3.85,t=BL)
k=tbl(4.95,.30,ch=4);on(k,0,.75,0,'tb_sal');c(r,4.95,.30,'tb_pen',t=YE);a('st_ozl',5.35,3.45,yaw=200);a('tb_stl',5.05,2.55);a('easel',6.45,4.25,yaw=215);a('tb_sid',3.20,-1.17) if 0 else a('booklow',3.28,-1.21);a('sy_bod',2.55,-1.05) if 0 else None;c(r,1.3,1.6,'tb_cei');c(r,5.3,3.4,'tb_cei');ac(r,0,1.4)
r=rr('bed2');a('tb_bed',-.90,-4.70,yaw=E,t='#c98a6a');[a('tb_nst',-.02,z,yaw=E) for z in(-5.84,-3.56)];on(top(),0,.54,0,'tb_lmp',t=WH);lit();a('tb_war',-2.58,-4.55,yaw=W);c(r,-1.5,-4.4,'tb_cei');ac(r,3,-4.7);w(r,2,-2.2,1.6,'th_mir')
r=rr('stud');a('piano',-3.36,1.75,yaw=E);a('tb_stl',-4.05,1.75);w(r,3,1.75,1.85,'a_lion') if 0 else None;a('or_vio',-3.35,2.95,yaw=E);a('no_mus',-4.05,3.00,yaw=E);a('tb_day',-4.30,4.53,yaw=D,t='#c9a557');k=tbl(-6.25,1.20,yaw=90,ch=2);on(k,0,.75,.1,'tb_mel');c(r,-6.25,1.20,'tb_pen',t=CO);k=a('tb_sid',-6.75,3.10,yaw=W);on(k,0,.84,0,'turnt');on(k,.45,.84,0,'recds');a('rugg',-4.9,2.6,yaw=90);a('tb_flo',-6.72,4.35,t=RU);a('booklow',-5.15,-1.21) if 0 else None;c(r,-4.5,1.0,'tb_cei');ac(r,1,4.35) if 0 else ac(r,3,.55)
r=rr('kitc');k=a('tb_kit',-4.52,-5.88,t=CO);on(k,0,.90,0,'mmoka');a('tb_snk',-3.61,-5.88,t=CO);a('tb_stv',-3.33,-4.75,yaw=E);w(r,3,-4.75,2.05,'hd_vis');a('fridge',-4.60,-3.25,yaw=W);c(r,-4.0,-3.9,'tb_cei')
r=rr('bthc');a('ct_shwr',-6.57,-5.77);a('toilet',-5.60,-5.86);w(r,3,-5.45,.75,'bt_hold');a('psink',-5.38,-3.95,yaw=E);w(r,3,-3.95,1.62,'th_mir');sw(r,3,-3.35,1.72);a('washer',-6.66,-2.55,yaw=W);w(r,1,-5.05,1.3,'towbar') if 0 else None;a('bmat',-6.0,-4.8);c(r,-6.0,-3.6,'tb_cei')
# ---- level 4: two people with too many books
r=rr('liv3');a('tb_sof',.06,1.30,yaw=W,t='#6b7d5c');k=a('tb_low',1.25,1.30);on(k,0,.42,0,'chess');[a('tb_arm',2.45,z,yaw=E,t='#a8553a') for z in(.60,2.00)];a('rugc',1.40,1.30,yaw=90,t=None);w(r,1,1.30,1.75,'a_olive');a('tb_flo',-.08,2.75,t=YE);a('booktall',-.21,3.45,yaw=W);a('booktall',-.21,4.40,yaw=W);k=a('tb_sid',3.30,-1.16) if 0 else a('tb_gls',3.30,-1.20)
k=tbl(5.15,.95,ch=6);on(k,0,.75,0,'tb_sal');c(r,5.15,.95,'tb_pen',t=CO);c(r,1.3,1.6,'tb_cei');ac(r,0,1.4);k=a('tb_stl',6.5,4.45);on(k,0,.45,0,'mherb') if 0 else None;a('mlemt',5.0,4.45) if 0 else None
r=rr('main3');a('tb_bed',-.90,-4.70,yaw=E,t='#d9b25e');[a('tb_nst',-.02,z,yaw=E) for z in(-5.84,-3.56)];on(top(),0,.54,0,'tb_lmp',t=RU);lit();a('tb_war',-3.15,-3.11,yaw=D);a('booktall',-3.75,-6.02);w(r,2,-2.0,1.62,'th_mir');a('rugj',-2.0,-4.7,yaw=90);c(r,-2.3,-4.5,'tb_cei');ac(r,3,-4.7)
r=rr('sew3');k=a('tb_tab',-5.55,-5.74);on(k,-.40,.75,0,'tb_enl');k=a('tb_tab',-6.56,-4.30,yaw=90);on(k,0,.75,0,'tb_try');a('usink',-6.65,-3.15,yaw=W);w(r,2,-5.35,1.75,'tb_lin');a('tb_stl',-5.6,-4.95);a('steelsh',-5.10,-3.08,yaw=D);c(r,-5.75,-4.4,'tb_pen',t='#a83a2a')
r=rr('clo3');w(r,0,-5.75,1.85,'rodsh');a('shoer',-6.55,-2.50);a('basket',-4.80,-2.40);c(r,-5.75,-1.95,'tb_cei')
r=rr('kids3');[a('booktall',-3.20,z,yaw=E) for z in(.35,1.28,2.21,3.14,4.07)];[a('booktall',-4.86+dx,-1.22) for dx in(-.02,)];k=a('tb_dsk',-6.68,2.55,yaw=W);on(k,-.10,.755,0,'de_typ');on(k,.42,.755,-.08,'tb_lmp',t=AQ);lit();a('tb_din',-6.05,2.45,yaw=E);a('tb_arm',-5.0,.55,yaw=130,t='#33475a');a('tb_flo',-5.55,-.10,t=BL);a('globew',-6.5,.55) if 0 else None;a('booklow',-6.80,.45,yaw=W);a('rugj',-5.1,2.3,yaw=90);a('laddr' if 0 else 'tb_stl',-4.0,4.45);on(top(),0,.45,0,'globew');c(r,-5.0,1.0,'tb_cei');c(r,-5.0,3.4,'tb_cei');ac(r,1,4.35)
# ---- the roof, for everyone
r=rr('top');[c(r,-1.06,z,'tb_cei') for z in(.3,3.4)]
r=rr('laun');[a('washer',-.83,z,yaw=E) for z in(-4.62,-3.95)];a('dryer',-.83,-3.28,yaw=E);a('usink',-2.45,-4.70);a('basket',-2.60,-2.9);a('tb_stl',-2.55,-2.1);c(r,-1.7,-3.3,'tb_cei')
r=rr('roof');[tbl(2.45,z,yaw=90,ch=6) for z in()];k=a('tb_tab',2.45,1.60,yaw=90);on(k,0,.75,-.32,'tb_sal');on(k,0,.75,.32,'tb_jug');[a('tb_din',2.45+s*.64,1.60+z,yaw=W if s<0 else E) for s in(-1,1) for z in(-.38,.38)];[a('tb_bch',5.4,z,yaw=-90,t=t) for z,t in((.2,CO),(1.3,BL),(2.4,YE))];a('mboug',1.55,4.62,yaw=D);a('mboug',5.30,4.62,yaw=D);a('gy_scp',5.9,-2.6,yaw=120);a('gd_tom',5.85,-5.55);a('mlemt',3.9,-5.6);a('moliv',2.7,-5.6);a('hammk',2.9,-3.2,yaw=20) ;a('tb_pla',6.55,-4.2);a('tb_pad',4.5,-1.9);a('mherb',.1,2.4,yaw=W)
O=M.S1+M.O;[owl(O,z,Q+2.15,1) for z in(.55,-2.2)];owl(M.S0-M.O,-2.9,Q+2.1,3);owl(-1.7,-5.26,Q+2.1,2);owl(M.S0-M.O,1.2,Q+2.1,3)
r=rr('rool');a('tb_ldy',-5.05,2.55);a('tb_ldy',-5.05,.70);a('basket',-3.75,1.6);a('acout',-6.4,-5.5);a('acout',-5.3,-5.5);a('solr1',-5.6,-3.2) if 0 else None;a('mherb',-3.2,3.9,yaw=E);a('tb_bch',-5.2,-2.6,yaw=180,t='#6b7d5c')
J=lambda p,q:(I[p],I[q]);GL,DW='#e9e4d6','#8a5f3e'
H.doors(('drgla',GL),('drgla',GL),('drfla','#d9d3c4'),extra={J('lobby','step'):('drgla','#3f5a4e'),J('lobby','under'):('drgla','#3f5a4e'),J('st1','cor1'):('drfla','#a8957a'),J('st2','cor2'):('drfla','#a8957a'),J('st2','stud'):('drfla','#a8957a'),J('st3','cor3'):('drfla','#a8957a'),J('lobby','bikes'):('drfla','#b4c9bd'),J('lobby','mech'):('drfla','#b4c9bd'),J('bikes','stor'):('drfla','#b4c9bd'),J('laun','rool'):('drfla','#b4c9bd'),J('top','laun'):('drfla','#b4c9bd')})
H.save()
