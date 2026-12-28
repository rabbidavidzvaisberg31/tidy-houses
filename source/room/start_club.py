"""Furnishes the club house -> site/start_club.json"""
from startlib import *
H=House('club');a,on,w,c=H.a,H.on,H.w,H.c
WH,NV,CR='#f4f1ea','#2f4a66','#efe7d6'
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
[a('shower',x,1.25) for x in(9.25,10.45,11.65)];a('tc_lbn',10.60,4.98,yaw=D);w(6,1,4.35,1.45,'hooks') if 0 else None;a('hamper',12.40,4.92,yaw=E);a('gw_tow',9.35 if 0 else 8.62,4.40,yaw=W);a('vanity',12.55,3.20,yaw=E);w(6,3,4.62,1.55,'mirr') if 0 else None;[c(6,x,3.2,'flush') for x in(9.4,11.6)]
# washroom
a('toilet',8.55,.23,yaw=D);w(7,3,-.35,.75,'bt_hold') if 0 else None;a('psink',8.95,-1.55,yaw=E);a('psink',8.95,-2.65,yaw=E);[w(7,3,z,1.62,'mirr') for z in(-1.55,-2.65)];w(7,3,-3.45,1.35,'bt_ptow');a('trashp',9.0,-3.95,yaw=E);a('chgt' if 0 else 'plntb2' if 0 else 'moliv',6.55,-4.85);[c(7,7.6,z,'flush') for z in(-.8,-3.4)]
# pump room: the pool plant along the front wall, hot water, furnace and the switchboard
a('tc_pmp',11.25,-.05,yaw=D);a('furn',9.80,-1.80,yaw=W);a('wheat2',9.68,-3.05,yaw=W);a('stsh2',9.60,-4.35,yaw=W);w(8,3,-1.75,1.5,'epanl');a('tc_kck',12.50,-4.55,yaw=E);[c(8,11.1,z,'flush') for z in(-1.4,-3.9)]
# porch and veranda
[a('no_rok' if 0 else 'wrock',x,6.45,yaw=y,t=None) for x,y in((-2.65,15),(2.65,-15))];[a('boxball',x,7.35) for x in(-2.60,2.60)];a('dmat',0,6.05)
for x in(-8.8,-5.6,.0,5.4):
    t=a('bistro',x,-7.35);[a('foch',x+q*.64,-7.35,yaw=-90*q,t=WH) for q in(-1,1)]
[a('wrock',x,-6.35,yaw=D) for x in(-12.0,9.45,12.25)];[a('potcl',x,-9.0+3.1) for x in(-10.55,4.35)];a('tc_wat',-4.35,-5.92,yaw=D);a('tc_tow',6.20,-6.0,yaw=D)
H.doors(('drgla',WH),('drgla',WH),('drpan',WH),extra={(8,10):('drpan',WH),(2,10):('drpan',WH),(0,1):('drgla',WH)},only=((0,1),))
H.floor(chang='hexa',show='hexa',bath='hexa',kitchen='pebble' if 0 else 'hexa',mech='concr')
H.floor(foyer='w_floor2',lounge='w_floor2',office='w_floor2',shop='w_floor2',porch='silverd',deck='silverd')
H.paint('foyer lounge',['beadb','#f3efe4']);H.paint('shop office',['beadb','#dfe6e6']);H.paint('kitchen',['smooth','#eef0ea']);H.paint('chang show bath',['smooth','#d6e4e4']);H.paint('mech','#dad7ca');H.ceil('foyer lounge',['beadb','#fbf9f3']);H.ceil('kitchen shop office chang show bath mech',['smooth','#f6f4ee'])
H.S['ext.0']=['shakes','#b3aca0'];H.S['ext.1']=['shakes','#b3aca0'];H.S['ext.2']=['rslate','#77756f'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['floorb',None] if 0 else None;H.S['ext.4'] or H.S.pop('ext.4')
H.save()
