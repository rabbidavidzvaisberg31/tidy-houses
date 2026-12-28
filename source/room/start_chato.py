"""Furnishes the French château -> site/start_chato.json"""
from startlib import *
from math import pi
import numpy as np
H=House('chato');a,on,w,c=H.a,H.on,H.w,H.c;U,U2=H.M.U,H.M.U2;CX,CT=H.M.CX,H.M.CT
BL,GR,RD,GO,CR='#2f4f86','#4a6a4c','#7d2f3a','#c9a24a','#efe6d2'
top=lambda:len(H.L)
R0=[r[0] for r in H.M.PLAN['rooms']];r=R0.index
# ---- the great stair hall
a('dmat',0,4.55);[a('ca_arm',s*1.75,4.45,yaw=D,t=RD) for s in(-1,1)] if 0 else None;a('tu_che',-3.78,1.30,yaw=W);w(0,1,1.30,1.95,'tu_tp2');a('ps_con',3.88,1.30,yaw=E);on(top(),0,.86,0,'ps_clk');w(0,3,1.30,1.95,'ps_mir');[a('ca_arm',s*2.8,4.40,yaw=D,t=BL) for s in(-1,1)];[w(0,1 if s<0 else 3,4.1,1.95,'cs_sco') for s in(-1,1)];[c(0,s*2.85,z,'gr_hal') for s in(-1,1) for z in(-.3,3.3)];a('cs_amr',-1.45,-1.05);a('cs_amr',1.45,-1.05)
# ---- the library, two rows of shelves
Y2=2.91
for y in(0,Y2):a('lb_str',-4.50,-3.34,y=y,yaw=E);a('lb_st2',-4.50,-2.04,y=y,yaw=E);a('lb_str',-8.32,-2.70,y=y,yaw=W)
a('lb_str',-4.50,-4.92,y=Y2,yaw=E);a('ne_lad',-5.38,-3.34,yaw=E);a('lb_lad',-7.52,-2.70,yaw=W)
a('rugwr4',-6.45,-2.75,yaw=90);t=a('ne_drm',-6.45,-1.75);on(t,-.2,.755,0,'gr_ast');on(t,.25,.755,.1,'books');[a('tu_wng',-6.45+q,-1.75+.05,yaw=y,t=GR) for q,y in((-1.02,100),(1.05,-100))] if 0 else a('tu_wng',-7.52,-1.05,yaw=125,t=GR);a('tu_wng',-6.45,-2.95,yaw=0,t=GR)
t=a('gr_lib',-6.40,-4.75);on(t,-.4,.75,0,'gr_ast');on(t,.35,.75,.05,'gr_ink');a('ca_arm',-6.40,-5.40,t=RD);a('ck_glb',-7.95,-5.40);a('ne_atl',-8.15,.12,yaw=125);[c(1,-6.4,z,'ne_chd') for z in(-4.2,-1.4)]
# ---- the drawing room on the garden
a('ca_fir',0,-2.16,yaw=D);a('rugwr4',0,-3.95,yaw=90);a('ps_sof',-1.85,-3.70,yaw=W,t=BL);[a('ca_arm',1.75,z,yaw=E,t=GO) for z in(-4.15,-3.25)];t=a('ps_cof',0,-3.75,yaw=90);on(t,.0,.445,0,'gr_tea');[a('ca_sto',x,-5.0,yaw=q,t=BL) for x,q in((-.75,0),(.75,0))] if 0 else a('ca_sto',.0,-4.75,t=BL);a('ca_cab',-3.76,-2.90,yaw=W);a('ca_cab',3.76,-2.90,yaw=E);[a('ps_ort',s*3.65,-5.60) for s in(-1,1)];c(2,0,-4.6,'ne_chd');[w(2,2,s*1.55,1.9,'cs_sco') for s in(-1,1)]
# ---- the round study, the round dining room
t=a('gr_ped',-CX-.35,CT+.35,yaw=55) if 0 else a('gr_lib',-CX-.35,CT+.40,yaw=-45);on(t,-.4,.75,0,'gr_ast');on(t,.35,.75,.05,'gr_ink');a('ca_arm',-CX-.88,CT+.93,yaw=135,t=RD);a('ck_sky',-CX-1.15,CT-1.20);a('ps_gue',-CX+1.10,CT+1.35);on(top(),0,.70,0,'ck_orr');a('rugrm',-CX,CT);a('ca_sto',-CX+.55,CT-.62,yaw=-45,t=RD);c(3,-CX,CT,'gr_hal')
t=a('cs_rnd',CX,CT);on(t,0,.76,0,'gr_app');[on(t,.62*np.cos(v),.76,.62*np.sin(v),'tu_can') for v in(.6,.6+pi)];[a('tu_cha',CX+1.30*np.sin(v),CT+1.30*np.cos(v),yaw=float(np.degrees(v))+180,t=BL) for v in np.arange(6)*pi/3];c(4,CX,CT,'ne_chd')
# ---- kitchen, washroom, pantry
K='#d9dfd2'
a('ps_rng',4.64,-2.98,yaw=W);w(5,1,-2.98,2.08,'tu_hod');[a('ps_bas',4.57,z,yaw=W,t=K) for z in(-3.88,-2.08)];w(5,1,-3.90,1.9,'tu_upr',t=K) if 0 else None;a('ps_snk',6.40,-5.65,t=K);[a('ps_bas',x,-5.65,t=K) for x in(5.62,7.18)];a('ps_bs2',7.80,-5.65,t=K);w(5,0,7.65,1.9,'tu_upr',t=K);a('ps_bas',8.25,-4.75,yaw=E,t=K);a('ps_bs2',8.25,-4.13,yaw=E,t=K);on(top(),0,.92,0,'gr_app');a('ps_frg',8.18,-2.55,yaw=E);w(5,1,-5.62,1.7,'ps_cop') if 0 else w(5,2,5.55,1.75,'ps_cop');t=a('gr_rnd',6.35,-3.75);on(t,0,.745,0,'bread');[a('gr_win',6.35+x,-3.75+z,yaw=y) for x,z,y in((0,-.80,0),(.80,0,E),(0,.80,D))];c(5,6.4,-3.8,'gr_hal')
a('ps_toi',4.90,.28,yaw=D);a('psink',5.43,-1.15,yaw=E);w(6,3,-1.15,1.6,'gr_mir');w(6,2,5.45,1.2,'towbar') if 0 else None;c(6,4.95,-.6,'ps_cei')
q=a('washer',8.22,-1.38,yaw=E);a('dryer',8.22,-.68,yaw=E);on(q,0,.85,0,'deterg');a('steelsh',6.10,-1.08,yaw=W);a('hamper',8.25,.22);c(7,7.2,-.6,'flush')
# ---- upstairs
H.y=U
a('cs_bnc',-3.80,1.40,yaw=W);w(8,1,1.40,1.8,'cs_tap');a('gr_pis',3.84,1.35,yaw=E);on(top(),0,1.44,0,'gr_shc') if 0 else None;w(8,3,1.35,2.05,'tu_plt');[a('ca_sto',s*2.8,4.45,yaw=0,t=RD) for s in(-1,1)];a('tu_sid',0,-1.15);on(top(),0,.65,0,'tu_tbl');[c(8,s*2.85,z,'gr_hal') for s in(-1,1) for z in(-.3,3.4)]
a('ca_bed',.25,-2.83,yaw=D,t=BL);[a('ps_nst',x,-1.86,yaw=D) for x in(-1.10,1.60)];[on(k,0,.70,0,'ps_tbl') for k in(top(),top()-1)];a('ps_com',-3.78,-3.30,yaw=W);w(9,1,-3.30,1.6,'ps_mir');a('rugwr4',-1.1,-4.55);a('ca_arm',-3.35,-5.30,yaw=40,t=GO);a('ca_sto',-2.55,-4.95,yaw=40,t=GO);a('ps_dsk',1.15,-5.62) if 0 else a('ps_vnt',1.18,-5.70);a('ps_ott',1.15,-5.10,t=BL);c(9,-1.1,-4.2,'ne_chd')
a('ps_war',3.72,-3.25,yaw=E);a('shoer',2.25,-3.55,yaw=W);a('hamper',2.35,-5.70) if 0 else None;c(10,3.05,-3.6,'ps_cei')
a('ps_tub',6.40,-5.52);a('ps_toi',8.28,-4.60,yaw=E);a('ps_van',7.0,-3.92,yaw=D);w(11,2,7.0,1.65,'gr_mir');a('bmat',6.4,-4.80);w(11,3,-5.45,1.3,'towbar');c(11,6.4,-4.8,'ps_cei')
a('gr_fou',6.45,-2.34,t=GR);[a('gr_cdl',6.45+q,-3.18) for q in(-1.25,1.25)];on(top(),0,.70,0,'gr_lam');a('gr_war',5.45,.22,yaw=D);a('ps_dsk',7.65,.24,yaw=D);a('ps_din',7.65,-.45,t=GR);a('rugpg2',6.4,-.62);c(12,6.4,-.8,'gr_hal')
a('tu_bed',-CX-.42,CT,yaw=W,t=RD);a('ps_gue',-CX-.75,CT+1.35);on(top(),0,.70,0,'tu_tbl');a('ca_arm',-CX+.75,CT+1.40,yaw=-150,t=GO);a('tu_nst',-CX-.75,CT-1.35) ;a('ca_sto',-CX+.55,CT-1.35,yaw=30,t=GO);c(13,-CX+.3,CT,'gr_hal')
a('ps_tub',CX+.45,CT+.80,yaw=-45) if 0 else a('ps_tub',CX+.35,CT+.95,yaw=25);a('ps_toi',CX,1.12);a('psink',CX+1.22,CT-1.38,yaw=-41);a('bmat',CX-.1,CT+.05,yaw=25);c(14,CX,CT,'ps_cei')
# ---- under the roof
H.y=U2
a('grandp',2.95,3.75,yaw=-145,t='#2a211d');a('ca_sto',2.15,2.95,yaw=35,t=RD) if 0 else None;a('cs_hrp',-3.35,4.25,yaw=140);a('ca_sto',-2.75,3.75,yaw=140,t=RD);a('gr_rec',-3.72,1.20,yaw=W,t=BL);a('cs_lut',-3.55,-.55,yaw=W);[a('ps_gil',3.75,z,yaw=E,t=BL) for z in(.35,1.15)];a('tu_sid',0,-1.15);on(top(),0,.65,0,'tu_tbl');[c(15,s*2.85,z,'gr_hal') for s in(-1,1) for z in(-.3,3.4)]
a('gr_sle',-.35,-2.95,yaw=D,t=GO);[a('gr_cdl',-.35+q,-1.92,yaw=D) for q in(-1.15,1.15)];on(top(),0,.70,0,'gr_lam');a('gr_war',-3.75,-4.55,yaw=W);a('tu_wng',-1.45,-5.40,yaw=20,t=RD);a('gr_chs',.75,-5.68) if 0 else a('tu_drs',1.10,-5.05,yaw=E) if 0 else None;c(16,-1.4,-4.6,'ps_cei')
a('ps_tub',2.80,-5.52);a('ps_toi',3.78,-4.45,yaw=E);a('psink',3.83,-3.30,yaw=E);w(17,3,-3.30,1.6,'gr_mir');a('bmat',2.8,-4.80);c(17,2.8,-3.9,'ps_cei')
# ---- below
H.y=-2.7;bs,wn,mc=r('base'),r('wine'),r('mech')
a('steelsh',-3.80,.60,yaw=W);a('steelsh',-3.80,1.80,yaw=W);a('cardb',-3.5,2.9);a('laddr',3.6,3.0);a('tu_che',3.75,1.1,yaw=E);[c(bs,s*2.8,1.0,'flush') for s in(-1,1)]
[a('mwine',x,-5.40) for x in(-3.4,-2.6,-1.8,1.8,2.6,3.4)];a('by_keg',-.6,-5.2);a('by_keg',.6,-5.2);t=a('refec',.2,-3.35);on(t,-.4,.76,0,'tu_pew');on(t,.5,.76,0,'gr_app');[a('tu_bnc',.2,z) for z in(-4.05,-2.65)];[c(wn,x,-3.6,'ironl') for x in(-1.6,1.8)]
a('boilr',5.2,-4.80);a('wheat1',6.3,-4.86);a('wsoft',7.15,-4.95);w(mc,3,-2.4,1.45,'epanl');a('ws_ben',7.0,-.02,yaw=D);w(mc,2,7.0,1.5,'ws_pbn');[c(mc,6.4,z,'flush') for z in(-3.4,-1.0)]
H.y=0
SD='#5a3a24';WH='#efe9da'
H.doors(('drtud',SD),('drgla',WH),('drwfou','#a98a66'),extra={(0,18):('drtud',SD),(2,19):('drgla',WH),(8,20):('drgla',WH),(21,22):('drwbrd',SD),(21,23):('drwbrd',SD)})
H.floor(hall='check',lib=['versail','#d3b48c'],salon=['versail','#d3b48c'],cab=['versail','#d3b48c'],dining=['versail','#d3b48c'],kitchen='kitkat' if 0 else 'terra',powder='check',pantry='terra',land=['versail','#d3b48c'],main=['versail','#d3b48c'],dress=['versail','#d3b48c'],mbath='marbt',three='qoak',two='qoak',rbath='marbt',top='qoak',guest='qoak',gbath='marbt',porch='limest',terr='limest',balc='limest',base='flagt',wine='cobble',mech='concr')
H.paint('hall',['ashlar','#f4ead6']);H.paint('lib','#5f7466');H.paint('salon',['wdamask','#a9bccb']);H.paint('cab','#7d4a44');H.paint('dining','#c9b27a');H.paint('kitchen pantry','#f1ece0');H.paint('land','#efe6d2');H.paint('main',['wdamask','#8fa9c4']);H.paint('dress','#ded6c4');H.paint('three','#b9c7ae');H.paint('two','#d9b79a');H.paint('top','#e6dcc4');H.paint('guest','#c4b7a0');H.paint('powder mbath rbath gbath',['stonef',None]);H.paint('base wine',['fstone','#e6dcc8']);H.paint('mech','#e9e4d8')
H.ceil('hall lib salon land main three top guest kitchen',['shiplap','#efe3c8']);H.ceil('cab dining powder pantry dress mbath two rbath gbath',['paint','#faf7f0'])
H.S['ext.0']=['ashlar','#ffeac4'];H.S['ext.1']=['ashlar','#ffeac4'];H.S['ext.2']=['rslate','#6f7884'];H.S['ext.3']=['ashlar','#d8c9a6'];H.S['ext.4']=['stonef','#f6eedd']
H.save()
