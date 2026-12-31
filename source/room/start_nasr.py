"""Furnishes the palace round a long pool -> site/start_nasr.json"""
from startlib import *
H=House('nasr');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.U;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,x=0,z=0,y=.62):on(k,x,y,z,'ri_tbl');lit()
RD,BL,GN,GO='#7a2f2a','#2f5a86','#3f6f5a','#b8863a';BK='#4a4038'
IV=['paint','#fbf4e6'];SA=['paint','#f5e6cb'];TE=['terra','#dba98a'];MA=['marbt','#ece2cc'];LI=['limest','#efe6d2'];WO=['w_walnut',None]
H.paint(' '.join(q[0] for q in H.R[:23]),IV);H.paint('kit laun mech sew bend',SA);H.paint('lib',['paint','#ead9b6']);H.paint('mus',['paint','#e2dcc0']);H.paint('dress',['paint','#ecd2b8']);H.paint('gues',['paint','#dfe4d4']);H.paint('four',['paint','#dfe3e2']);H.paint('two',['paint','#f0dcc2']);H.paint('three',['paint','#e3e6d2'])
FL={k:LI for k in 'zag bend hall sal mir bathm bathg stair bathu court ps pn front gar'.split()};FL.update({k:TE for k in 'din kit laun gal azw sew'.split()});FL.update({k:['w_oak',None] for k in 'gues four two three hallu mus'.split()});FL.update({k:MA for k in 'hall sal court ps pn'.split()});FL.update(main=WO,dress=WO,lib=WO,mech=['concr',None],bathm=LI)
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:23]),['paint','#fbf6ea'])
for k in 'ps pn gal'.split():H.S[k+'.4']=['paint','#5a3922']
H.S.update({'ext.0':['plast','#d29a70'],'ext.1':['paint','#ece1ca'],'ext.2':['rtile','#b9694a'],'ext.3':['limest','#b98a66'],'ext.4':['paint','#5a3922'],'ext.6':['concr',None]})
# ---- the way in: a room, then a passage that turns
r=I['zag'];a('dmat',4.3,12.5);c(r,5.1,11.5,'na_ln2');a('na_div',6.80,11.93,yaw=E,t=RD);w(r,1,11.5,1.75,'ri_mir');a('umbst',3.15,12.75);k=a('ri_sid',3.18,10.42);on(k,0,.60,0,'na_jr2')
r=I['bend'];[c(r,x,9.2,'na_ln2') for x in(.0,4.6)];k=a('ri_stl',-1.12,8.68);on(k,0,.46,0,'na_jr2');a('ri_bn2',4.1,9.55,yaw=D,t=GN) ;w(r,0,3.4,1.75,'na_dsh')
r=I['bathg'];a('ri_shw',-.86,12.42,yaw=D);a('ri_wsh',2.40,11.6,yaw=E);a('ri_toi',-1.12,10.75,yaw=W);a('bmat',.4,12.1);w(r,3,12.55,1.35,'towbar');c(r,.7,11.5,'ri_ln2')
r=I['din'];k=a('ri_din',-3.72,11.15,yaw=90);on(k,.02,.765,-.45,'an_ora');on(k,.05,.765,.30,'an_gaz',90);[a('an_cha',-3.72+s*.80,11.15+z,yaw=W if s<0 else E,t='#6b4a34') for s in(-1,1) for z in(-.48,.48)];[a('na_hip',-3.72,11.15+s*1.38,yaw=0 if s<0 else D) for s in(-1,)];a('ri_buf',-1.82,11.2,yaw=E);on(top(),.4,.89,0,'an_bot');w(r,3,11.2,1.75,'na_dsh');c(r,-3.72,11.15,'an_lan');a('ps_ort',-5.35,12.4) ;a('na_jar',-2.0,8.85)
# ---- kitchen
r=I['kit'];a('ri_rng',-12.70,9.60,yaw=W);lit();w(r,1,9.60,2.15,'ri_hod');a('lo_bas',-12.77,10.68,yaw=W,t=GN);on(top(),0,.90,0,'gr_bas',90);a('ri_fri',-11.35,8.80);a('ri_snk',-8.2,12.68,yaw=D);[a('lo_bas',x,12.67,yaw=D,t=GN) for x in(-9.18,-7.22,-11.75,-10.83)];k=top();on(k,0,.90,0,'ri_spc');on(k-1,0,.90,0,'ri_tst');a('an_cup',-7.35,8.72,t=GN);k=a('ri_isl',-9.45,10.75);on(k,-.35,.90,0,'an_tor');on(k,.40,.90,0,'ri_taj');[a('ri_stl',-9.45+x,11.50,yaw=D) for x in(-.35,.35)];c(r,-9.45,10.75,'an_lan');w(r,3,12.1,1.65,'ri_pan')
r=I['laun'];a('washer',-12.70,5.06);on(top(),0,.85,0,'deterg');a('dryer',-12.02,5.06);a('usink',-11.1,5.05);a('steelsh',-8.0,5.02);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'je_olw'),(.27,.64,0,'pcrate2'),(0,1.15,0,'pcrate'),(0,1.65,0,'pcrate2')]);a('dryrk',-11.4,7.75);a('wbasket',-12.72,7.7,yaw=W);a('broom',-10.05,5.0);a('ri_che',-7.05,7.95,yaw=D);c(r,-9.4,6.5,'an_lan')
r=I['mech'];a('boilr',-12.35,2.60);a('ptank',-11.1,2.50);a('wheat2',-10.2,2.45);w(r,2,-9.0,1.45,'epanl');a('laddr',-6.3,2.45);a('toolb',-7.4,2.45);c(r,-9.4,3.4,'an_lan')
# ---- the bath under the glass stars
r=I['bathm'];a('na_bth',-9.37,-.72);a('ri_wsh',-10.4,1.70,yaw=D);a('ri_wsh',-9.1,1.70,yaw=D);a('ri_shw',-6.18,1.42,yaw=D);a('ri_toi',-12.75,1.45,yaw=W);a('bmat',-9.37,.92);w(r,3,-.4,1.35,'towbar');a('ri_bn2',-6.1,-1.2,yaw=E,t=GN);a('ri_pf2',-12.55,-2.7);k=a('ri_stl',-12.72,-1.4);on(k,0,.46,0,'ri_cnd');lit();a('na_jar',-10.6,-2.92) ;a('ri_flo',-12.6,.35);lit();a('ri_flo',-6.0,-2.55);lit();[w(r,wl,p,2.0,'ri_sco') or lit() for wl,p in((1,-1.9),(3,.35),(0,-8.2),(2,-11.4))];c(r,-9.37,-.72,'an_lan')
r=I['dress'];[a('ri_arc',x,-3.70,yaw=D) for x in(-12.2,-10.8)];a('na_cup',-9.35,-3.70,yaw=D);a('ri_drs',-11.4,-5.92);a('ri_puf',-11.4,-5.15,t=RD);w(r,0,-7.4,1.6,'ri_mir');k=a('na_che',-7.35,-5.88);on(k,.2,.585,0,'gr_bas');a('je_run',-9.0,-4.85,yaw=90);c(r,-9.4,-4.8,'an_lan')
# ---- library and music room
r=I['lib'];a('og_lad',11.7,-5.70);a('lb_str',7.05,-5.93);a('og_lad',11.7,-.02,yaw=D);a('lb_str',7.2,.21,yaw=D);a('lb_str',5.93,-3.62,yaw=W);k=a('ri_des',9.3,-2.85);on(k,-.35,.77,-.05,'globew');a('na_hip',9.3,-2.05,yaw=D);a('ri_arm',11.6,-3.55,yaw=-60,t=GN);a('ri_arm',11.6,-2.15,yaw=-120,t=GN);k=a('ri_sid',12.3,-2.85,yaw=E);lamp(k,y=.60);a('rugmg2',9.4,-2.7,yaw=90);a('og_tel',12.35,-4.35,yaw=E);[c(r,x,-2.86,'na_ln2') for x in(7.8,10.9)]
r=I['mus'];a('piano',11.55,4.52,yaw=D);k=a('ri_puf',11.55,3.72,t=RD);a('cs_hrp',12.55,1.05,yaw=E);a('ri_lut',6.05,4.45,yaw=135);a('uz_lut',6.9,4.52,yaw=D);a('no_gui',7.65,4.50,yaw=D);a('ri_ban',7.2,1.08,t=RD);k=a('ri_tra',7.2,2.12);on(k,0,.50,0,'ri_tst');a('na_hip',9.3,3.6,yaw=150);a('ri_arm',8.35,3.35,yaw=180,t=RD);a('rugmg2',8.2,2.6);c(r,9.3,2.75,'na_ln2');w(r,0,7.2,1.85,'an_fan')
# ---- stair hall and the garden bedroom
r=I['stair'];c(r,9.0,7.2,'na_ln2');a('na_jar',12.6,6.65);k=a('ri_sid',10.4,8.02,yaw=D);on(k,0,.60,0,'na_jr2');a('ri_bn2',11.6,7.82,yaw=D,t=BL)
r=I['gues'];a('an_bed',11.95,10.7,yaw=E);[lamp(a('ri_nst',12.80,10.7+s*1.14,yaw=E)) for s in(-1,1)];a('ri_arc',7.84,11.2,yaw=W);a('ri_des',10.3,12.62,yaw=D);a('ri_puf',9.6,11.9,t=GN);a('je_rug',9.7,10.6);w(r,0,10.6,1.65,'ri_wov');c(r,10.0,10.6,'an_lan');a('ri_scr',12.2,8.62)
# ---- the great rooms on the garden side
r=I['main'];a('na_bed',-8.6,-12.02,t=RD);[lamp(a('ri_nst',-8.6+s*1.32,-12.90)) for s in(-1,1)];a('na_che',-8.6,-10.35);a('na_cup',-4.34,-11.9,yaw=E);a('na_hip',-11.9,-9.78,yaw=E);a('ri_des',-12.76,-9.78,yaw=W);a('na_div',-11.9,-6.92,yaw=D,t=GN);k=a('ri_tra',-11.9,-8.0);on(k,0,.50,0,'an_ora');a('rugmg',-8.3,-8.7);a('ri_drs',-6.9,-6.63,yaw=D);a('ri_puf',-6.9,-7.35,t=RD);w(r,0,-5.15,1.8,'na_dsh') ;a('na_jar',-4.45,-12.9);c(r,-8.6,-9.2,'na_lan');[a('ri_flo',x,z) or lit() for x,z in((-12.6,-12.7),(-4.45,-10.7))]
r=I['hall'];a('na_bwl',0,-9.77);[a('na_div',s*3.32,-12.05,yaw=W if s<0 else E,t=RD) for s in(-1,1)];a('na_div',3.32,-7.62,yaw=E,t=RD);[c(r,x,z,'na_lan') for x,z in((0,-9.77),(-2.2,-7.9),(2.2,-7.9),(-2.2,-11.7),(2.2,-11.7))];[a('na_jar',s*1.95,-6.68,yaw=D) for s in(-1,1)];k=a('ri_tra',-2.1,-12.05);on(k,0,.50,0,'ri_tst');k=a('ri_tra',2.1,-12.05);on(k,0,.50,0,'an_ora');[a('ri_flo',s*1.55,-12.92) or lit() for s in(-1,1)];[w(r,wl,z,2.1,'ri_sco') or lit() for wl,z in((1,-10.2),(3,-8.7))];a('ps_ort',-3.4,-6.85)
r=I['mir'];[a('na_div',s*1.32,-15.0,yaw=W if s<0 else E,t=BL) for s in(-1,1)];k=a('ri_stl',0,-15.75);on(k,0,.46,0,'na_jr2');c(r,0,-14.86,'na_ln2');a('ri_flo',-1.6,-13.6);lit()
r=I['sal'];a('ri_fir',8.6,-12.85);lit();a('ri_ban',6.75,-11.2,yaw=W,t=RD);a('ri_ban',10.45,-11.2,yaw=E,t=RD);k=a('ri_tea',8.6,-11.2);on(k,.15,.40,0,'ri_tst');a('rugmg',8.6,-11.15,yaw=0);[a('ri_arm',8.6+s*.62,-9.35,yaw=D+s*-10,t=BL) for s in(-1,1)];k=a('ri_bks',6.7,-6.56,yaw=D);[on(k,x,y,.02,i) for y,q in((.082,'bookr bookr2 books2 bookr'),(.462,'bookr2 bookr - bookr'),(.842,'bookr bookr2 books -'),(1.222,'- books bookr bookr2'),(1.602,'bookr - bookr2 books2')) for x,i in zip((-.45,-.18,.18,.45),q.split()) if i!='-'];a('ri_buf',11.9,-6.63,yaw=D);on(top(),.35,.89,0,'na_jr2');w(r,2,11.9,1.8,'na_dsh');k=a('ri_tra',11.75,-8.15);on(k,0,.50,0,'tu_chs');[a('na_hip',11.75+s*.95,-8.15,yaw=W if s<0 else E) for s in(-1,1)];a('na_jar',4.45,-12.8);a('na_cup',4.34,-7.6,yaw=W);[c(r,x,-9.77,'na_lan') for x in(6.6,10.6)];k=a('ri_sid',12.75,-12.85);lamp(k,y=.60);a('ps_ort',10.75,-12.75)
# ---- the court
a('na_pol',0,1.08);[a('na_hdg',s*1.95,z,yaw=90) for s in(-1,1) for z in(-1.30,1.08,3.46)];[a('ri_org',s*4.8,z) for s in(-1,1) for z in(-2.9,)];a('ri_org',-4.8,4.9);a('an_ger',4.65,5.15,yaw=180+45)
r=I['ps'];[c(r,x,7.05,'na_ln2') for x in(-3.4,0,3.4)];[a('na_jar',s*1.45,7.92,yaw=D) for s in(-1,1)];a('ri_ban',3.6,7.78,yaw=D,t=GN)
r=I['pn'];[c(r,x,-4.95,'na_ln2') for x in(-3.4,0,3.4)];[a('na_jar',s*2.1,-5.85) for s in(-1,1)];a('ri_bn2',3.25,-5.72,t=GN);a('ri_bn2',-3.25,-5.72,t=GN)
# ---- upstairs
H.y=U;r=I['hallu'];a('je_run',9.7,7.2,yaw=90);k=a('ri_sid',11.0,8.0,yaw=D);on(k,0,.60,0,'na_jr2');c(r,8.4,7.2,'an_lan');w(r,2,7.4,1.55,'ri_pn2')
r=I['gal'];[c(r,x,7.05,'ri_ln2') for x in(-2.6,2.6)];a('ri_bn2',1.35,7.80,yaw=D,t=BL);k=a('ri_stl',-2.2,7.92);on(k,0,.46,0,'an_bot');a('je_ger',-5.05,7.95,yaw=D)
r=I['four'];a('na_bed',11.92,10.7,yaw=E,t=BL);[lamp(a('ri_nst',12.80,10.7+s*1.34,yaw=E)) for s in(-1,1)];a('na_cup',6.34,11.4,yaw=W);a('ri_des',9.3,12.62,yaw=D);a('na_hip',9.3,11.85);a('ri_drs',11.0,8.70);a('rugmg2',8.9,10.6,yaw=90);a('ri_arm',6.6,9.1,yaw=45,t=BL);c(r,9.2,10.7,'na_ln2');w(r,0,7.4,1.55,'ri_stm')
r=I['two'];a('an_be1',2.12,12.3,yaw=W);a('an_be1',4.76,10.1,yaw=E);lamp(a('ri_nst',1.25,11.3,yaw=W));lamp(a('ri_nst',5.62,11.05,yaw=E));a('ri_arc',1.66,8.72);k=a('ri_che',5.30,12.45,yaw=E);on(k,.1,.69,0,'bear');a('je_rg2',3.1,11.2,yaw=90);c(r,3.4,10.7,'an_lan');w(r,1,10.0,1.6,'ri_pan')
r=I['bathu'];a('ri_tub',-1.44,11.6,yaw=90);a('ri_toi',.56,11.9,yaw=E);a('ri_wsh',.60,10.3,yaw=E);a('bmat',-.5,11.6,yaw=90);w(r,1,9.9,1.30,'towbar');c(r,-.5,10.6,'ri_ln2')
r=I['three'];a('an_bed',-3.16,11.3,yaw=E);[lamp(a('ri_nst',-2.32,11.3+s*1.14,yaw=E)) for s in(-1,1)];a('ri_arc',-6.25,8.72);a('ri_des',-6.62,12.1,yaw=W);a('ri_puf',-5.85,12.1,t=GN);a('ri_bks',-2.95,8.66);a('je_rug',-5.0,10.8);c(r,-4.6,10.6,'an_lan')
r=I['sew'];a('treadl',-8.8,12.62,yaw=D);a('an_cha',-8.8,12.0,t=BK);a('hl_lom',-11.9,11.6,yaw=W);a('st_ozb',-7.9,9.2,yaw=-135);a('an_cup',-12.2,8.72,t=GO);a('ri_bks',-8.6,8.66);k=a('ri_din',-9.85,10.6);on(k,-.5,.765,0,'gr_bas');on(k,.45,.765,.05,'na_jr2');[a('ri_stl',-9.85+x,11.35) for x in(-.4,.4)];c(r,-9.85,10.6,'an_lan');c(r,-8.0,11.4,'ri_ln2')
a('ri_org',-12.4,7.5);a('ri_olv',-6.3,2.8);k=a('bistro',-9.4,4.6);on(k,0,.74,0,'an_tor');[a('na_hip',-9.4+s*.82,4.6,yaw=W if s<0 else E) for s in(-1,1)];a('lounger',-12.4,5.2,yaw=90);a('an_ger',-7.6,7.8,yaw=180);a('je_ger',-10.9,2.6);a('dryrk',-12.3,2.75+.0)
H.y=0
k=a('bistro',14.75,-8.35);on(k,0,.74,0,'an_ora');[a('an_cha',14.75+s*.0,-8.35+.0,t=GN) for s in()];a('na_hip',14.05,-8.35,yaw=W);a('an_ger',14.9,-11.8);a('ps_ort',13.85,-11.9)
H.doors(('drwsix','#5a3922'),('drwdia','#6a4528'),('drwdia','#7a5232'),extra={})
H.save()
