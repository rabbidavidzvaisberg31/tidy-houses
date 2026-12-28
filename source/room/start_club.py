"""Furnishes the club house -> site/start_club.json"""
from startlib import *
H=House('club');a,on,w,c=H.a,H.on,H.w,H.c
CX_=36.84;WH,NV,CR='#f4f1ea','#2f4a66','#efe7d6'
# lobby: the desk along the right wall, the trophy case, a bench to wait on
d=a('tc_dsk',2.15,2.35,yaw=E,t=WH);on(d,-.75,1.06,.05,'lap',yaw=180);on(d,.85,1.06,0,'hydra') if 0 else on(d,.85,1.06,0,'plav');a('bstool',2.95,2.35)
a('tc_trc',-2.45,.95);a('bench',-3.30,3.93,yaw=W);a('moliv',-3.15,1.75) if 0 else a('moliv',3.12,1.16);a('moliv',-3.1,4.98);a('rugs',0,3.0,yaw=90);w(0,1,1.45,1.75,'sc_clk') if 0 else w(0,2,-1.32,2.0,'clock');w(0,1,4.2,1.75,'th_knt');a('umbst',1.30,5.12) if 0 else None
c(0,0,3.0,'gr_hal')
# club room: a coffee corner by the kitchen, tables by the glass doors, sofas and bookshelves on the other side
K=[a(i,x,.24,yaw=D,t=WH) for i,x in(('kbase2',-5.52),('kdraw2',-4.60),('kbase2',-3.68))];on(K[0],0,.90,0,'kc_esp');on(K[1],-.22,.90,0,'mugs') if 0 else on(K[1],0,.90,0,'cooki');on(K[2],.12,.90,0,'cg_lem');on(K[2],-.25,.90,0,'bdayc') if 0 else on(K[1],-.30,.90,0,'cupck');w(1,2,-4.60,1.75,'lf_scn') if 0 else None
for x,z in((-4.55,-3.75),(-4.55,-1.55),(-2.35,-1.75)):
    t=a('rtable',x,z) if 0 else a('bistro',x,z);[a('foch',x+q*.62,z,yaw=-90*q,t=NV) for q in(-1,1)];on(t,0,.74,0,'vtul') if 0 else on(t,.05,.74,.05,'pdais')
a('sofa',3.35,-.05,yaw=D,t=CR);a('coffw' if 0 else 'cofw',3.35,-1.55,yaw=90);[a('gw_sof' if 0 else 'armch' if 0 else 'medss' if 0 else 'teddy' if 0 else 'wrock',x,-3.10,yaw=y) for x,y in((2.75,15),(4.15,-15))];a('rugj',3.35,-1.55);a('bookw',5.80,-3.75,yaw=E,t=WH);a('booklow',5.80,-.35,yaw=E,t=WH);a('ppalm',5.25,-4.85) if 0 else a('polive',5.45,-4.85);a('lampf',5.45,.10) if 0 else None
[on(len(H.L)-2,x,y,0,'tc_cup' if i%2 else 'tc_cu2') for i,(x,y) in enumerate(())];w(1,2,3.35,1.75,'sv_stg') if 0 else None;w(1,1,-4.3,1.7,'tc_rck')
[c(1,x,-2.4,'fan5' ,on=0) for x in(-3.0,3.2)];[c(1,x,z,'pend') for x,z in((-4.55,-3.75),(-4.55,-1.55))];c(1,0,-1.0,'bellp');c(1,3.35,-4.2,'flush')
# kitchen: sink under the side window, stove and hood on the inner wall, a rolling butcher block
a('ksink',-12.51,-3.65,yaw=W,t=WH);a('kdish',-12.51,-2.88,yaw=W);b=a('kbase2',-12.51,-2.12,yaw=W,t=WH);b2=a('kbase2',-12.51,-1.20,yaw=W,t=WH);on(b,0,.90,.05,'dishr');on(b2,.1,.90,0,'toast')
a('fridge',-12.36,.16,yaw=D);k=a('kdraw2',-11.42,.24,yaw=D,t=WH);a('krange',-10.55,.22,yaw=D);k2=a('kdraw2',-9.68,.24,yaw=D,t=WH);w(2,2,-10.55,2.04,'hoodc');w(2,2,-11.42,1.95,'kup2',t=WH);w(2,2,-9.68,1.95,'kup2',t=WH);on(k,.1,.90,0,'ct_crok');on(k2,0,.90,0,'blend')
a('pantry',-8.55,.26,yaw=D,t=WH);a('gm_frz',-7.25,.20,yaw=D);i=a('lf_isl',-9.70,-2.35);on(i,-.35,.92,0,'lettu');on(i,.10,.92,.05,'tomat');on(i,.50,.92,0,'lemon') if 0 else on(i,.50,.92,0,'cucum');a('trashp',-6.45,-1.45,yaw=E);[c(2,x,-2.35,'ct_enam') for x in(-10.4,-9.0)];w(2,3,-1.1,1.4,'fireb') if 0 else None
# racket shop
a('tc_str',-7.55,1.35,yaw=35);w(3,0,-5.95,1.75,'tc_rck');s=a('booklow',-5.95,.92,t=WH);[on(s,x,.76,0,'tc_can') for x in(-.45,-.22,.42)];on(s,.10,.76,0,'boxshoe') if 0 else None;r=a('rackn',-6.0,4.72,yaw=D);a('dr_isl' if 0 else 'conso' if 0 else 'smtab' if 0 else 'cl_none' if 0 else 'ubench',-5.75,2.95,yaw=90);a('tc_bag',-4.10,1.25,yaw=-30);a('tc_bag',-4.10,4.80,yaw=-140,t='#b8443a') if 0 else a('tc_bag',-4.10,4.85,yaw=-140);a('shoer',-7.95,4.35,yaw=W);w(3,1,1.30,1.55,'mirw') if 0 else w(3,3,1.45,1.5,'mirg') if 0 else None;c(3,-6.0,2.9,'track')
[on(r,x,1.02,0,i) for x,i in()]
# office
t=a('metald',-11.55,2.15,t=CR) if 0 else a('ddesk',-11.0,1.95,yaw=180);a('officec',-11.0,1.20);on(t,.15,.75,-.02,'lap');on(t,-.42,.75,.05,'lampt') if 0 else on(t,-.42,.75,.05,'plamp');a('filing',-12.36,4.55,yaw=W) if 0 else a('sfile',-12.4,4.75,yaw=W) if 0 else a('filing',-10.6,4.95,yaw=D);a('bookw',-8.55,4.35,yaw=E,t=WH);a('dbuck' if 0 else 'cordc',-9.55,1.35,yaw=-120) if 0 else None;a('rugj2',-11.0,2.6);w(4,0,-11.0,1.65,'sc_brd') if 0 else None;a('moliv',-12.35,4.95);c(4,-10.6,3.0,'fan3')
# changing room and showers
[a('tc_lok',x,1.0,t='#e3d3b4') for x in(4.72,6.30)];a('tc_lbn',5.55,2.45,t=None);a('tc_lbn',6.30,5.02,yaw=D);w(5,3,4.30,1.62,'mirw');a('conso' if 0 else 'hcons',8.0,4.30,yaw=E,t=WH);on(len(H.L),-.30,.82,0,'hairdr');on(len(H.L)-1,.25,.82,0,'brush') if 0 else None;a('lbask',4.45,3.3) if 0 else a('tc_tow',7.55,1.15,yaw=D) if 0 else None;[c(5,x,3.0,'flush') for x in(5.0,7.0)]
[a('shower',x,1.25) for x in(9.25,10.45,11.65)];a('tc_lbn',10.60,4.98,yaw=D);w(6,1,4.35,1.45,'hooks') if 0 else None;a('hamper',12.40,1.98,yaw=E) if 0 else a('hamper',8.75,3.45,yaw=W);a('gw_tow',9.35 if 0 else 8.62,4.40,yaw=W);a('vanity',12.55,4.50,yaw=E);w(6,3,4.62,1.55,'mirr') if 0 else None;[c(6,x,3.2,'flush') for x in(9.4,11.6)]
# washroom
a('toilet',8.55,.23,yaw=D);w(7,3,-.35,.75,'bt_hold') if 0 else None;a('psink',8.95,-1.55,yaw=E);a('psink',8.95,-2.65,yaw=E);[w(7,3,z,1.62,'mirr') for z in(-1.55,-2.65)];w(7,3,-3.45,1.35,'bt_ptow');a('trashp',9.0,-3.95,yaw=E);a('chgt' if 0 else 'plntb2' if 0 else 'moliv',6.55,-4.85);[c(7,7.6,z,'flush') for z in(-.8,-3.4)]
# pump room: the pool plant along the front wall, hot water, furnace and the switchboard
a('tc_pmp',11.25,-.05,yaw=D);a('furn',9.80,-1.80,yaw=W);a('wheat2',9.68,-3.05,yaw=W);a('stsh2',9.60,-4.35,yaw=W);w(8,3,-1.75,1.5,'epanl');a('tc_kck',12.50,-4.55,yaw=E);[c(8,11.1,z,'flush') for z in(-1.4,-3.9)]
# porch and veranda
[a('no_rok' if 0 else 'wrock',x,6.45,yaw=y,t=None) for x,y in((-2.65,15),(2.65,-15))];[a('boxball',x,7.35) for x in(-2.60,2.60)];a('dmat',0,6.05)
for x in(-8.8,-5.6,.0,5.4):
    t=a('bistro',x,-7.35);[a('foch',x+q*.64,-7.35,yaw=-90*q,t=WH) for q in(-1,1)]
[a('wrock',x,-6.35,yaw=D) for x in(-12.0,9.45,12.25)];[a('potcl',x,-9.0+3.1) for x in(-10.55,4.35)];a('tc_wat',-4.35,-5.92,yaw=D);a('tc_tow',6.20,-6.0,yaw=D)
# ---------- the spa
from math import pi
TK,PL='#8a5a38','#e9dcc6'
# glass walk: orchids and palms along the panes
[a(i,x,3.27) for i,x in(('polive',13.50),('moliv',16.05))];[c(11,x,2.7,'flush') for x in(14.8,)]
# reception: the desk, a sofa, tea and water, robes to borrow
d=a('tc_dsk',19.55,.92,t='#e3d3b4');on(d,-.75,1.06,.02,'lap',yaw=180);on(d,.80,1.06,0,'pdais');a('bstool',20.15,-.18) if 0 else None
a('sofa',17.25,4.05,yaw=W,t=CR) if 0 else a('wrock',17.35,4.75,yaw=125);a('wrock',17.35,3.75,yaw=60);a('smtab',17.0,4.25) if 0 else None;a('tc_wat',17.05,.55,yaw=W);a('tc_tow',21.25,1.55,yaw=E);a('polive',21.20,4.95);a('moliv',17.10,-.25);a('rugj',19.2,3.2,yaw=90);w(12,1,1.45,1.75,'th_knt') if 0 else None;a('booklow',21.38,3.45,yaw=E,t=WH);c(12,19.2,3.0,'gr_hal')
# massage room
a('wl_mas',23.7,3.05,yaw=0,t=PL);a('wl_crt',25.35,2.10,yaw=E);a('slstl' if 0 else 'bstool',23.7,1.65) if 0 else None;a('booklow',22.05,4.55,yaw=W,t=TK) if 0 else a('hcons',22.0,4.55,yaw=W,t=WH);w(13,3,4.55,1.55,'mirw');a('moliv',25.30,4.95);c(13,23.7,3.6,'flush')
# treatment room: face and hands
a('wl_mas',27.75,3.10,yaw=0,t='#cfe0dc');a('wl_crt',29.35,2.55,yaw=E);a('hcons',26.10,3.20,yaw=W,t=WH);w(14,1,3.20,1.60,'mirw');a('ppalm',29.20,4.90);a('officec',26.95,1.55,yaw=20);c(14,27.75,3.6,'flush')
# foot baths
a('wl_fot',30.70,5.02 if 0 else 1.55,yaw=90) if 0 else a('wl_fot',30.42,3.15,yaw=W);a('wl_fot',30.42,4.62,yaw=W);a('tc_wat',33.70,1.30,yaw=E);a('wrock',33.35,3.05,yaw=-90);a('polive',33.65,4.95);c(15,31.9,3.0,'flush')
# hall
a('moliv',22.05,-.32) if 0 else None;[c(16,x,-.02,'flush') for x in(23.3,27.8,32.0)];w(16,0,23.4,1.6,'th_knt') if 0 else None
# changing room
[a('tc_lok',x,-1.02,yaw=D,t='#e3d3b4') for x in(18.05,)];a('tc_lbn',17.55,-2.25,yaw=W,t=None);a('hcons',19.50,-2.98,yaw=0,t=WH);w(17,0,19.50,1.60,'mirw');a('tc_tow',21.28,-2.88,yaw=E) if 0 else None;a('hamper',17.0,-2.98) if 0 else None;c(17,19.2,-2.0,'flush')
# washroom
a('toilet',18.62,-4.95,yaw=E);a('psink',17.05,-3.60,yaw=D) if 0 else a('psink',18.63,-4.02,yaw=E);w(18,3,-4.02,1.62,'mirr');w(18,0,17.6,1.35,'bt_ptow');a('trashp',17.0,-5.12);c(18,17.9,-4.3,'flush')
# steam and heat room
a('wl_mch',19.62,-3.62,yaw=D);a('wheat2',21.25,-3.70,yaw=E);w(19,1,-4.55,1.5,'epanl');c(19,20.4,-4.4,'flush')
# water hall
a('wl_tub',25.45,-3.42,yaw=0);a('wl_cld',28.35,-1.82,yaw=180) if 0 else a('wl_cld',22.50,-3.90,yaw=0);a('wl_ice',23.35,-1.13,yaw=D) if 0 else a('wl_ice',28.72,-4.92,yaw=E) if 0 else a('wl_ice',29.0,-5.02,yaw=180) if 0 else a('wl_ice',22.10,-1.10,yaw=D);a('ppalm',28.45,-1.12);a('tc_tow',26.40,-5.02,yaw=0) if 0 else None;[c(20,x,-3.1,'pend') for x in(23.6,27.3)];w(20,0,24.55 if 0 else 24.6,1.35,'hooks') if 0 else None
# sauna, steam, showers
b=a('wl_ben',31.36,-1.85,yaw=E);a('wl_sto',29.72,-1.10,yaw=D) if 0 else a('wl_sto',29.75,-2.52,yaw=0) if 0 else a('wl_sto',29.75,-1.14,yaw=0);w(21,2,30.60,1.55,'wl_tim');a('wl_buc',30.35,-2.62);c(21,30.5,-1.9,'flush')
a('wl_stm',30.65,-3.45,yaw=D) if 0 else a('wl_stm',30.66,-5.00,yaw=0);a('wl_stm',30.45,-3.43,yaw=D) if 0 else None;c(22,30.6,-4.0,'flush')
a('wl_rai',33.55,-2.05,yaw=E);a('wl_rai',33.55,-3.25,yaw=E);a('wl_pul',32.95,-4.88,yaw=0) if 0 else a('wl_pul',33.60,-4.85,yaw=E);a('wl_ice',0,0) if 0 else None;c(23,33.0,-2.8,'flush')
# the round quiet room: warm stone couches looking out, a small stove in the middle
import numpy as np
for q in(-60,0,60):t=q*pi/180;a('wl_lng',CX_+1.40*np.cos(t),1.40*np.sin(t),yaw=90-q+180,t='=#d8c9a8')
a('rugj2',CX_-.25,0);a('ppalm',CX_-1.72,1.78);a('polive',CX_-1.72,-1.78);c(24,CX_-.3,0,'gr_hal')
# porch and terrace
[a('boxball',x,7.2) for x in(17.75,20.65)];a('dmat',19.2,6.05)
[a('slounge',x,-10.4,yaw=180,t=WH) for x in(21.0,22.1,24.6,25.7)];a('bistro',23.35,-10.9) if 0 else a('smtabo' if 0 else 'bistro',23.35,-10.4);a('wl_brl',30.2,-10.2,yaw=0);a('wl_bar',32.6,-9.0,yaw=-90) if 0 else a('wl_bar',32.7,-9.6,yaw=E) if 0 else a('wl_bar',32.75,-8.35,yaw=0);a('gfirb',27.9,-10.3);[a('wrock',x,z,yaw=y) for x,z,y in((27.0,-9.2,150),(28.8,-9.2,-150))];a('bistro',25.5,-7.0) if 0 else None;[a('potcl',x,-11.8) for x in(19.4,33.7)];a('wl_pul',19.35,-7.6,yaw=W) if 0 else None
H.doors(('drgla',WH),('drgla',WH),('drpan',WH),extra={(6,11):('drgla',WH),(11,12):('drgla',WH),(12,25):('drgla',WH),(12,16):('drpan',WH),(12,17):('drlou',WH),(17,18):('drlou',WH),(17,20):('drlou',WH),(16,13):('drlou',WH),(16,14):('drlou',WH),(16,15):('drlou',WH),(16,20):('drgla',WH),(20,21):('drgla','#c99a63'),(20,22):('drgla',WH),(22,23):('drgla',WH),(16,23):('drlou',WH),(16,24):('drgla',WH),(20,26):('drgla',WH),(19,26):('drpan',WH),(8,10):('drpan',WH),(2,10):('drpan',WH),(0,1):('drgla',WH)},only=((0,1),))
H.floor(chang='hexa',show='hexa',bath='hexa',kitchen='pebble' if 0 else 'hexa',mech='concr')
H.floor(foyer='w_floor2',lounge='w_floor2',office='w_floor2',shop='w_floor2',porch='silverd',deck='silverd')
H.paint('foyer lounge',['beadb','#f3efe4']);H.paint('shop office',['beadb','#dfe6e6']);H.paint('kitchen',['smooth','#eef0ea']);H.paint('chang show bath',['smooth','#d6e4e4']);H.paint('mech','#dad7ca');H.ceil('foyer lounge',['beadb','#fbf9f3']);H.ceil('kitchen shop office chang show bath mech',['smooth','#f6f4ee'])
H.floor(link='slate',srec='w_floor2',smas='w_floor2',sfac='w_floor2',sfoot='pebble',shal='w_floor2',schang='hexa',swc='hexa',smech='concr',water='slate',sauna='w_floor0',steam='penny',srain='pebble',relax='w_floor2',sporch='silverd',sterr='silverd')
H.paint('link srec shal relax',['beadb','#f3efe4']);H.paint('smas sfac',['smooth','#dfe3d6']);H.paint('sfoot schang swc water',['zellige','#dfeae6']);H.paint('sauna',['shiplap','#e8c79a']);H.paint('steam srain',['mosaic','#bcd6d2']);H.paint('smech','#dad7ca')
H.ceil('link srec shal smas sfac relax',['beadb','#fbf9f3']);H.ceil('sfoot schang swc smech water steam srain',['smooth','#f6f4ee']);H.ceil('sauna',['shiplap','#e8c79a'])
H.S['ext.0']=['shakes','#b3aca0'];H.S['ext.1']=['shakes','#b3aca0'];H.S['ext.2']=['rslate','#77756f'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['floorb',None] if 0 else None;H.S['ext.4'] or H.S.pop('ext.4')
H.save()
