"""Furnishes the Andalusian patio house -> site/start_andal.json"""
from startlib import *
H=House('andal');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.U;T=H.M.T;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,x=0,z=0,y=.62):on(k,x,y,z,'ri_tbl');lit()
GR,RD,BL,YE,BK='#8fb8a8','#c0533c','#3f6f9c','#d9a13b','#4a4038'
WH=['plast','#faf4e6'];TE=['terra','#e0b596'];TB=['terra','#d9a98a']
for k in 'zag kit stair laun bathg mech salon din hall sew mir win three'.split():H.paint(k,WH)
H.paint('study',['plast','#f0d9a8']);H.paint('main',['plast','#dfe6e2']);H.paint('two',['plast','#f3dcc0']);H.paint('three',['plast','#e4e8d6']);H.paint('win',['plast','#f1dfb4']);H.paint('din',['plast','#fbf1dc'])
FL=dict(zag=['limest','#e6dcc6'],kit=TE,study=['w_oak',None],stair=TB,laun=TE,bathg=['encau',None],mech=['concr',None],salon=TB,din=TE,hall=TB,main=['w_oak',None],two=['w_oak',None],bathu=['encau',None],sew=TE,win=['w_oak',None],three=['w_oak',None],mir=TB,front=['limest','#d8cbb0'],court=['limest','#d9ccb2'],back=['limest','#d8cbb0'],balc=['limest','#e6dcc6'])
for k in 'gf gb gl gr'.split():FL[k]=TB;FL[k+'u']=TB
for k in 'azb azg azl azr azf'.split():FL[k]=['terra','#cf9a78']
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:17]),['plast','#fbf6ea'])
for k in 'gf gb gl gr'.split():H.S[k+'.4']=WH;H.S[k+'u.4']=WH
H.S.update({'ext.0':['plast','#fbf6ea'],'ext.1':['plast','#fdf9f0'],'ext.2':['rtile','#c98a62'],'ext.3':['plast','#c98f3c'],'ext.4':['paint','#5e3d26'],'ext.6':['concr',None]})
# ---- the tiled passage
r=I['zag'];a('dmat',0,7.95);c(r,0,6.2,'an_lan');k=a('an_arm',.76,4.55,yaw=E,t=GR);w(r,1,7.2,1.75,'ri_mir');a('umbst',-.85,7.9);k=a('ri_stl',.84,7.6,yaw=E);on(k,0,.46,0,'an_bot')
# ---- kitchen
r=I['kit'];a('ri_rng',-6.60,6.55,yaw=W);lit();w(r,1,6.55,2.15,'ri_hod');a('ri_snk',-4.2,8.08,yaw=D);a('ri_fri',-6.60,4.62,yaw=W);[a('lo_bas',-6.67,z,yaw=W,t=GR) for z in(7.53,5.60)];k=top();on(k,0,.90,0,'ri_spc',90);on(k-1,0,.90,0,'gr_bas',90);a('an_cup',-3.95,4.32,t=GR)
k=a('ri_din',-3.85,6.30);on(k,-.45,.765,.05,'an_ora');on(k,.35,.765,.02,'an_gaz');[a('an_cha',-3.85+x,6.30+s*.76,yaw=0 if s<0 else D,t=GR) for s in(-1,1) for x in(-.48,.48)];c(r,-3.85,6.30,'an_lan');w(r,3,7.15,1.55,'ri_pan');w(r,0,-5.35,1.62,'ri_shl');k=a('ri_sid',-1.62,7.95,yaw=E);on(k,0,.60,0,'an_bot',30)
# ---- music and reading
r=I['study'];[a('ri_bks',6.76,z,yaw=E) for z in(4.85,6.20,7.55)];a('ri_des',3.0,7.98,yaw=D) ;a('an_cha',3.0,7.25,t=BK);a('no_gui',1.62,7.95,yaw=120);k=a('ri_sid',1.62,4.45,yaw=W);on(k,0,.60,0,'an_cas');a('an_arm',4.55,6.75,yaw=-60,t=BK);a('an_arm',4.55,5.35,yaw=-120,t=BK);k=a('ri_nst',4.10,6.05);lamp(k);a('piano',4.6,4.42) ;a('rugmg2',4.2,6.4,yaw=90);w(r,1,7.05,1.70,'an_fan');c(r,3.9,6.2,'an_lan')
# ---- stair hall, laundry, bathroom, plant
r=I['stair'];a('ri_ja2',-4.35,-.45);w(r,2,-5.0,1.7,'ri_pla');c(r,-5.0,.3,'an_lan');w(r,0,-5.3,1.65,'ri_mir');k=a('ri_stl',-5.30,-3.80);on(k,0,.46,0,'an_bot')
r=I['laun'];a('washer',6.66,-3.72,yaw=E);on(top(),0,.85,0,'deterg');a('dryer',6.66,-3.07,yaw=E);a('steelsh',6.70,-2.0,yaw=E);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'je_olw'),(.27,.64,0,'pcrate2'),(0,1.15,0,'pcrate'),(0,1.65,0,'pcrate2')]);a('usink',5.3,-1.75,yaw=D);a('dryrk',5.35,-3.75);a('wbasket',4.45,-1.85,yaw=W);a('broom',5.95,-3.95);c(r,5.6,-2.8,'an_lan')
r=I['bathg'];a('ri_shw',6.44,.60,yaw=E);a('ri_wsh',5.0,-1.0);a('ri_toi',6.62,-.70,yaw=E);a('bmat',5.0,-.42);w(r,2,4.85,1.35,'towbar');c(r,5.5,.1,'an_lan')
r=I['mech'];a('boilr',6.42,3.55,yaw=D) ;a('ptank',6.60,1.72,yaw=E);w(r,3,2.45,1.45,'epanl');a('wheat2',5.35,3.60,yaw=D);a('laddr',4.30,3.45,yaw=W);a('toolb',5.55,1.60);c(r,5.4,2.6,'an_lan')
# ---- the cool room on the garden side, and the dining room
r=I['salon'];a('an_set',-6.62,-6.3,yaw=W,t=BL);a('an_arm',-4.35,-5.55,yaw=-105,t=BL);a('an_arm',-4.35,-7.05,yaw=-75,t=BL);k=a('ri_tea',-5.55,-6.3,yaw=90);on(k,.12,.40,0,'an_ora');a('rugmg',-4.9,-6.3,yaw=90);k=a('ri_sid',-6.70,-4.95,yaw=W);lamp(k,y=.60);a('ri_arc',-3.35,-4.56,yaw=D);w(r,1,-6.3,1.75,'an_fan')
a('ri_day',2.05,-6.6,yaw=E);k=a('ri_nst',2.28,-7.92,yaw=E);lamp(k);k=a('ri_che',-.5,-7.98);on(k,0,.69,0,'an_cas');a('ps_ort',1.90,-4.75);a('ri_pil',.75,-6.9,t=RD);a('ri_pil',.75,-6.15,t=BL);a('rugmg2',.7,-6.5,yaw=90);[c(r,x,-6.3,'an_lan') for x in(-4.9,.6)]
r=I['din'];k=a('ri_din',4.95,-6.25);on(k,-.4,.765,0,'an_tor');on(k,.45,.765,0,'an_ora');[a('an_cha',4.95+x,-6.25+s*.78,yaw=0 if s<0 else D,t=YE) for s in(-1,1) for x in(-.48,.48)];[a('an_arm',4.95+s*1.42,-6.25,yaw=W if s<0 else E,t=YE) for s in(-1,1)];a('an_cup',6.68,-7.62,yaw=E,t=YE);a('ri_buf',5.55,-4.56,yaw=D);on(top(),-.4,.89,0,'an_bot');a('ps_ort',3.25,-7.75);c(r,4.95,-6.25,'an_lan')
# ---- the patio and its lower galleries
a('an_wel',1.62,1.62);a('an_ger',-1.55,1.85,yaw=135);a('an_ger',1.62,-1.95,yaw=-45);a('ri_org',-1.70,-1.90)
r=I['gf'];a('je_ger',-1.35,3.62,yaw=D);a('je_ger',1.35,3.62,yaw=D);[c(I[k],x,z,'an_lan') for k,x,z in(('gf',0,3.24),('gb',0,-3.44),('gl',-3.24,0),('gr',3.24,0))]
r=I['gr'];a('an_wfo',3.50,-1.25,yaw=E);a('an_cha',3.62,1.02,yaw=E,t=BL)
r=I['gl'];a('an_bnc',-3.62,-.28,yaw=W);a('ri_ja2',-3.62,1.72)
r=I['gb'];w(r,0,1.40,2.15,'an_pot');w(I['gl'],1,-.28,2.2,'an_pot');k=a('ri_stl',.65,-3.85);on(k,0,.46,0,'an_bot');a('an_arm',1.45,-3.80,t=BL);a('ps_ort',-2.40,-3.72)
# ---- upstairs
H.y=U;r=I['hall'];a('je_run',-4.62,.3);w(r,2,-5.0,1.6,'ri_pn2');c(r,-5.0,.3,'an_lan');k=a('ri_stl',-5.30,-3.80);on(k,0,.46,0,'ct_jarf')
r=I['main'];a('an_bed',-5.86,6.30,yaw=W);[(lamp(a('ri_nst',-6.70,6.30+s*1.12,yaw=W))) for s in(-1,1)];w(r,1,6.30,2.05,'ri_wov');a('ri_arc',.24,6.55,yaw=E);a('ri_drs',-3.35,4.36);a('ri_puf',-.75,7.55,t=RD);a('ri_scr',-.35,8.12,yaw=D);a('rugmg2',-3.55,6.3,yaw=90);k=a('ri_che',.35,5.05,yaw=E);on(k,0,.69,0,'gr_bas');c(r,-3.0,6.3,'an_lan');a('an_cha',-4.35,8.0,yaw=D,t=GR)
H.y=U;k=None;a('je_ger',-3.28,8.98,yaw=0);a('je_ger',-1.62,8.98)
r=I['two'];a('an_be1',6.42,5.35);a('an_be1',4.05,5.35);k=a('ri_nst',5.24,4.32);lamp(k);a('ri_des',3.95,8.0,yaw=D);a('an_cha',3.95,7.30,t=RD);a('an_cup',6.68,7.65,yaw=E,t=RD);k=a('ri_che',1.05,6.1,yaw=W);on(k,.2,.69,0,'bear');a('je_rg2',2.35,6.3,yaw=90);w(r,1,7.4,1.6,'ri_stm');c(r,3.9,6.3,'an_lan')
r=I['bathu'];a('ri_tub',6.50,-2.55,yaw=90);a('ri_toi',6.62,-1.10,yaw=E);a('ri_wsh',4.95,-1.02,yaw=D);a('ri_stn',5.75,-3.90);a('bmat',5.72,-2.55,yaw=90);w(r,2,5.95,1.30,'towbar');c(r,5.4,-2.4,'an_lan')
r=I['sew'];a('treadl',4.42,1.08,yaw=W);a('an_cha',5.05,1.08,yaw=E,t=GR);a('an_cup',6.68,.35,yaw=E,t=GR);a('ri_day',6.42,2.62,yaw=E);k=a('ri_nst',5.45,-.32);lamp(k);k=a('ri_stl',4.35,-.30);on(k,0,.46,0,'gr_bas');a('je_rg2',5.5,1.8,yaw=90) ;c(r,5.4,1.7,'an_lan')
r=I['win'];k=a('an_cam',-4.35,-6.30,t='#a8413a');on(k,-.12,.763,.05,'ri_tst');[a('an_arm',-4.35+x,-6.30+z,yaw=y,t=RD) for x,z,y in((-1.02,0,W),(1.02,0,E),(0,-1.0,N),(0,1.0,D))];a('ri_fir',-6.60,-6.3,yaw=W);lit();a('an_set',-.95,-8.0,t=RD);a('ri_bks',.76,-6.3,yaw=E);a('ri_buf',-4.4,-4.56,yaw=D);on(top(),0,.89,0,'an_bot');a('rugmg2',-1.1,-6.4,yaw=90);w(r,2,-6.2,1.65,'an_fan');c(r,-4.35,-6.3,'an_lan');c(r,-.9,-6.3,'an_lan')
r=I['three'];a('an_bed',5.86,-6.55,yaw=E);[lamp(a('ri_nst',6.70,-6.55+s*1.10,yaw=E)) for s in(-1,1)];a('ri_arc',4.95,-4.56,yaw=D);a('ri_des',1.48,-6.2,yaw=W);a('an_cha',2.2,-6.2,yaw=E,t=YE);a('je_rug',3.7,-6.5);k=a('ri_stl',1.45,-7.95);on(k,0,.46,0,'ct_jarf');c(r,3.9,-6.4,'an_lan')
[c(I[k],x,z,'an_lan') for k,x,z in(('gfu',0,3.24),('gbu',0,-3.44),('glu',-3.24,0),('gru',3.24,0))];a('an_cha',3.62,-1.35,yaw=E,t=GR);a('je_ger',0,3.62,yaw=D);a('an_set',.6,-3.80,t=GR)
# ---- the lookout room and the roof terrace
H.y=T;r=I['mir'];a('ri_puf',-4.55,1.7,t=BL);a('ri_puf',-5.15,2.9,t=RD);k=a('ri_sid',-4.45,2.85);on(k,0,.60,0,'globew');a('ri_bks',-6.0,3.72,yaw=D);c(r,-5.0,.3,'an_lan') ;a('an_cha',-4.45,-2.6,yaw=E,t=BL)
k=a('bistro',4.7,-6.2);on(k,0,.74,0,'an_tor');[a('an_cha',4.7+s*.72,-6.2,yaw=W if s<0 else E,t=BL) for s in(-1,1)];a('an_ger',6.35,-7.7,yaw=-45);a('ri_org',6.3,-4.6);a('dryrk',-1.0,-7.6);a('an_bnc',5.0,3.35,yaw=D);a('je_ger',3.2,3.40,yaw=D);a('ri_olv',6.4,3.2);a('lounger',5.9,.1,yaw=90);a('lounger',4.6,.1,yaw=90);a('an_ger',-5.9,-7.75,yaw=0);a('ri_ja2',-3.3,-7.8)
H.doors(('drwsix','#5e3d26'),('drwdia','#7a5232'),('drwdia','#8a6040'),extra={})
H.save()
