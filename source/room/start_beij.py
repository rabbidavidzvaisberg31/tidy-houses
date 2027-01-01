"""Furnishes the Beijing courtyard house -> site/start_beij.json"""
from startlib import *
H=House('beij');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);rr=lambda k:(setattr(H,'y',H.R[I[k]][8]),I[k])[1]
RO,GN,BU,GO,CR,DK='#a33a2c','#4f6f5c','#33527a','#d8b46a','#ece2cd','#5a4a44'
IN_=[q[0] for q in H.R[:14]]
for k,v in dict(gate='#dcd6c8',hall='#efe9da',main='#e9dfcb',study='#e6e4d4',books='#dfe0d2',two='#ecdfca',play='#dfe4de',dining='#efe3cc',kitchen='#eae6d8',guest='#e4e2e0',music='#ece2d0').items():H.paint(k,['paint',v])
for k,v in dict(bathm='#dfe5e2',bathg='#e9e4d8').items():H.paint(k,['square',v])
H.paint('laun',['paint','#e4e6de'])
WF=['w_oak','#7d6858'];FL=dict(hall=['limest','#9aa0a6'],dining=['limest','#9aa0a6'],kitchen=['limest','#9aa0a6'],two=['limest','#9aa0a6'],bathm=['hexa','#d6dad6'],bathg=['hexa','#dcd8cc'],laun=['limest','#9aa0a6'],gate=['brickw','#96958d'],stoop=['bluest','#a8a7a1'],ver=['brickw','#96958d'],court=['brickw','#9d9b93'],outer=['brickw','#9d9b93'])
for q in H.R:H.S[q[0]+'.5']=FL.get(q[0],WF)
H.ceil(' '.join(IN_),['paint','#f1ecdf'])
H.S.update({'ext.0':['brickw','#90928f'],'ext.1':['brickw','#90928f'],'ext.2':['slate','#666b70'],'ext.3':['ashlar','#b3aca0'],'ext.4':['paint','#ece5d6']})
pen=lambda r,x,z,t=None:(c(r,x,z,'si_pen',t=t),lit())
# ---- the gate
r=rr('gate');c(r,5.81,8.8,'si_pen');w(r,3,8.0,1.55,'hooks');a('umbst',4.66,10.6);a('broom',6.98,10.5,yaw=E);w(r,1,7.5,1.5,'emetr');w(r,1,9.2,1.6,'si_sco');lit()
# ---- the main hall: everything in pairs
r=rr('hall');k=a('si_sdt',0,-11.77);on(k,-.62,.90,0,'si_vas');on(k,.62,.90,0,'si_gin');on(k,0,.90,0,'pbons');k=a('si_tab',0,-10.98);on(k,0,.78,0,'si_tea');[a('si_hat',s*.95,-11.10) for s in(-1,1)]
[w(r,0,x,1.92,i) for x,i in((0,'si_scl'),)]
k=a('si_cof',0,-8.95);on(k,-.25,.44,0,'bookr');on(k,.28,.44,0,'si_bur');[a('si_rnd',s*1.02,-8.95,yaw=W if s<0 else E) for s in(-1,1)];a('rugj',0,-9.15,yaw=0,t='#b9a98c');a('si_htr',-1.78,-7.38,yaw=D);a('ferns',1.72,-7.75);pen(r,0,-9.6)
# ---- the big bedroom and its bathroom
r=rr('main');a('si_bed',-3.90,-10.90,t=RO);[(on(a('si_nst',x,-11.78),0,.56,0,'si_lmp'),lit()) for x in(-5.07,-2.70)];a('si_war',-2.72,-7.96,yaw=E);k=a('si_chs',-4.15,-7.50,yaw=D);on(k,0,.56,0,'throw');a('si_squ',-5.05,-7.60);w(r,0,-3.9,1.72,'a_lilies');a('rugj2',-3.95,-9.05);c(r,-3.9,-9.4,'si_cei');lit()
r=rr('bathm');a('tub',-6.33,-11.50);a('toilet',-6.85,-10.25,yaw=W);w(r,1,-9.78,.75,'bt_hold');a('bs_wst',-6.88,-8.92,yaw=W);w(r,1,-8.92,1.66,'bs_mdc');a('ct_shwr',-6.78,-7.63,yaw=W);w(r,3,-10.1,1.3,'towbar');a('bmat',-6.1,-10.72);c(r,-6.2,-9.6,'si_cei');lit()
# ---- the study, and a corner for reading behind it
r=rr('study');a('si_cou',3.92,-11.48,t=GN);k=a('si_dsk',3.88,-7.66,yaw=D);on(k,-.45,.79,0,'si_brs',180);on(k,.50,.79,.05,'si_lmp');lit();on(k,.08,.79,.03,'lap',180);a('si_rnd',3.88,-8.42);k=a('si_cur',2.62,-7.98,yaw=W);[on(k,*q) for q in((-.35,.57,0,'books'),(.02,.57,0,'si_bur'),(.38,.81,0,'hn_vas'),(.05,.81,0,'jarp'),(-.36,1.03,0,'bookr'),(.37,1.34,0,'si_vas'),(.0,1.39,0,'si_gin'),(-.36,1.53,0,'photof'),(.0,1.03,0,'si_jia'))]
a('si_flo',5.08,-7.5);lit();a('si_drm',2.55,-10.45);w(r,0,3.92,1.70,'a_orchrd');a('rugj2',3.85,-9.75,t='#8d9a8c');c(r,3.9,-9.6,'si_cei');lit()
r=rr('books');a('booktall',6.33,-11.82,t='#4a2f25');[a('booktall',7.02,z,yaw=E,t='#4a2f25') for z in(-11.0,-10.08,-9.16)];a('si_rnd',6.25,-8.05,yaw=160);a('si_flo',6.98,-7.45);lit();a('si_squ',5.75,-11.0);k=top();on(k,0,.48,0,'bookr2');c(r,6.2,-9.6,'si_cei');lit()
# ---- the west wing: the warm platform; the playroom
r=rr('two');a('si_kan',-5.55,-4.58);a('si_war',-6.90,-2.32,yaw=W);k=a('si_chs',-5.72,-1.50,yaw=D);on(k,-.15,.56,0,'si_lmp');lit();w(r,2,-5.72,1.62,'th_mir');a('si_sid',-4.35,-3.05,yaw=180,t=BU);w(r,1,-4.5,1.62,'a_pinkfl');a('rugj2',-5.3,-2.55,t='#a9917a');c(r,-5.5,-2.6,'si_cei');lit()
r=rr('play');a('si_sgl',-6.63,.0,t=BU);k=a('si_nst',-5.80,-.85);on(k,0,.56,0,'si_lmp');lit();k=a('si_dsk',-4.27,1.66,yaw=E);on(k,-.15,.79,0,'si_tan');on(k,.48,.79,0,'globew');a('si_sid',-4.98,1.66,yaw=W,t=GO);a('toych',-6.62,2.70,yaw=D);k=a('booklow',-5.35,2.76,yaw=D);on(k,-.42,.76,0,'si_bur');on(k,.1,.76,0,'blocks')
w(r,1,1.75,1.65,'si_swa');a('si_dia',-5.75,1.75,yaw=25);a('bear',-6.35,-.45,y=.56) if 0 else a('bear',-6.95,1.55,yaw=60);a('rugrm' if 0 else 'rugj2',-5.55,1.30,t='#9fb0a2');c(r,-5.5,.35,'si_cei');lit()
# ---- the east wing: eating and cooking
r=rr('dining');k=a('si_lon',5.40,-3.86,yaw=90);on(k,.45,.76,.05,'si_bao');on(k,-.40,.76,.22,'si_noo');on(k,-.40,.76,-.22,'si_noo',180);[a('si_sid',5.40+s*.64,z,yaw=W if s<0 else E,t=GN) for s in(-1,1) for z in(-4.38,-3.36)];a('si_sid',5.40,-5.10,t=GN);a('si_sid',5.40,-2.62,yaw=D,t=GN)
k=a('si_sde',6.92,-3.86,yaw=E);on(k,-.45,.87,0,'si_vas');on(k,.40,.87,0,'caniset');w(r,3,-3.86,1.62,'a_irises') if 0 else w(r,3,-3.86,1.62,'a_haysta') if 0 else None;c(r,5.40,-3.86,'si_pen');lit();c(r,5.4,-1.75,'si_cei');lit();a('mherb',6.92,-1.55)
r=rr('kitchen');KT='#35584a';k=a('si_kit',4.20,.58,yaw=W,t=KT);on(k,.10,.90,0,'board');a('si_snk',4.20,1.50,yaw=W,t=KT);k=a('si_kit',4.20,2.42,yaw=W,t=KT);on(k,0,.90,0,'bread');a('tb_stv',6.88,1.24,yaw=E);on(top(),.14,1.0,.12,'kettle') if 0 else None;w(r,3,1.24,1.98,'hd_vis');k=a('si_kit',6.89,.47,yaw=E,t=KT);on(k,0,.90,0,'caniset');k=a('si_kit',6.89,2.01,yaw=E,t=KT);on(k,-.1,.90,0,'si_haw');on(k,.22,.90,0,'gr_app');w(r,3,.38,1.76,'si_hng',t=KT);w(r,3,2.10,1.76,'si_hng',t=KT);a('fridge',6.78,-.58,yaw=E)
a('bistro' if 0 else 'si_squ',5.55,2.62);c(r,5.55,.45,'si_cei');lit()
# ---- the south range: guests, laundry, music
r=rr('bathg');a('ct_shwr',-6.78,10.58,yaw=W);a('toilet',-6.86,9.40,yaw=W);w(r,1,8.92,.75,'bt_hold');a('psink',-6.94,8.05,yaw=W);w(r,1,8.05,1.62,'bs_mdc');w(r,3,8.9,1.3,'towbar');a('bmat',-6.05,10.2,yaw=90);c(r,-6.2,8.6,'si_cei');lit()
r=rr('laun');a('washer',-4.85,10.66,yaw=W);on(top(),0,.85,0,'deterg');a('dryer',-4.85,10.02,yaw=W);a('usink',-3.85,10.70,yaw=D);w(r,2,-3.48,1.5,'tankl') if 0 else w(r,1,9.05,1.45,'tankl');w(r,1,8.0,1.5,'epanl');k=a('steelsh',-3.47,9.1,yaw=E);[on(k,x,y,0,i) for x,y,i in((-.27,.13,'basket'),(.26,.13,'bin'),(-.25,.64,'toolb'),(.27,.64,'bin'),(0,1.15,'basket'))];w(r,3,7.6,1.5,'hooks');c(r,-4.2,8.7,'si_cei');lit()
r=rr('guest');a('si_bed',-1.62,9.90,yaw=D,t=GO);[(on(a('si_nst',x,10.78,yaw=D),0,.56,0,'si_lmp'),lit()) for x in(-2.78,-.42)];a('si_war',-.40,7.72,yaw=E);a('si_squ',-2.80,8.0);a('rugj2',-1.65,8.15,t='#b7a58a');w(r,1,8.9,1.62,'a_wheatf') if 0 else None;c(r,-2.3,8.3,'si_cei');lit()
r=rr('music');k=a('si_sde',.28,9.55,yaw=W);on(k,0,.87,0,'tv');a('si_cou',3.79,9.95,yaw=E,t=RO);a('si_qin',1.80,10.78,yaw=D);a('si_squ',1.80,10.12);a('si_erh',.95,10.72,yaw=D);k=a('si_tab',2.96,7.95);on(k,0,.78,0,'hi_bad');[a('si_rnd',2.96+s*.72,7.95,yaw=W if s<0 else E) for s in(-1,1)];a('si_low',2.55,9.60,yaw=90);on(top(),0,.29,0,'si_tea');a('rugj',2.3,9.5,yaw=90,t='#8f5a4a') if 0 else a('rugj2',2.55,9.55,yaw=90,t='#b7a58a');c(r,1.35,8.6,'si_cei');lit()
# ---- outside
def owl(x,z,y,wl):a('si_owl',x,z,y,YAW[wl],wl=wl,ab=True);lit()
r=rr('stoop');[owl(5.81+s*1.34,11.19,1.95,0) for s in(-1,1)]
r=rr('ver');[c(r,x,-6.42,'si_cei') or lit() for x in(-4.4,0,4.4)];[a('si_pom',s*3.3,-6.70) for s in(-1,1)] if 0 else None;a('si_drm',-4.9,-6.72);a('si_squ',-3.0,-6.78);a('si_drm',3.0,-6.72);a('si_pom',6.72,-6.45);a('si_jia',-3.0,-6.78,y=.48) if 0 else None
r=rr('court');a('si_fis',-2.25,1.35);a('si_stb',2.25,1.30);[a('si_sst',2.25+.86*x,1.30+.86*z) for x,z in((.72,.72),(-.72,.72),(.72,-.72),(-.72,-.72))];[a('si_pom',s*3.12,-5.05) for s in(-1,1)];owl(-3.70,-1.13,1.55,1);owl(3.70,-1.13,1.55,3);a('si_jia',1.15,-3.2)
r=rr('outer');a('si_rck',-6.45,4.75,yaw=90);a('bikea',-3.1,3.72,yaw=90) if 0 else a('bikea',3.0,3.62,yaw=90);a('mherb',-4.6,3.55);a('mherb',-2.2,3.50);owl(-3.45,6.40,1.62,2);owl(4.58,6.40,1.75,2);owl(7.0,6.40,1.75,2)
J=lambda p,q:tuple(sorted((I[p],I[q])));IND='#7a5640';GR='#35584a';RD='#7c2f28'
H.doors(('drwbrd','#9c4a3a'),('drgeh',RD),('drpan',IND),extra={J('hall','ver'):('drgeh',RD),J('gate','outer'):('drgeh',GR),J('hall','main'):('drgeh',IND),J('study','books'):('drgeh',IND),J('bathg','outer'):('drpan',GR),J('laun','outer'):('drpan',GR)},skip=(J('gate','outer'),J('hall','study'),J('dining','kitchen')),only=(J('hall','main'),J('study','books')))
H.save()
