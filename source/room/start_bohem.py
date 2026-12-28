"""Furnishes the Bohemian castle -> site/start_bohem.json"""
from startlib import *
H=House('bohem');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
GR,NV,GO,RD,BL,CR='#2f5d4a','#26344a','#c9a24a','#7d2f3a','#8fa9c4','#e9dfc8'
top=lambda:len(H.L)
# ---- ground floor: entrance and stair hall
a('dmat',0,4.4);a('rugrm',0,2.55);a('cs_bnc',1.93,1.75,yaw=E);w(0,3,1.75,1.75,'tu_plt');a('tu_tcl' if 0 else 'tu_clk',-1.98,.70,yaw=W);a('cs_amr',-1.86,3.0,yaw=W);a('cs_amr',1.86,4.55,yaw=E);[w(0,s,z,1.9,'cs_sco') for s,z in((1,2.98),(3,2.75))];c(0,0,2.7,'cs_chd')
a('tu_che',1.88,-4.4,yaw=E);w(1,3,-4.4,1.85,'tu_tp2');a('rugro5',.45,-3.0,yaw=90);a('ck_stv',1.80,-.30,yaw=E);c(1,.6,-2.86,'tu_chd')
# the vaulted library: shelves below and above on both long walls, ladders, the two globes
Y2=2.91
[a('lb_str',2.60,z,yaw=W) for z in(.42,)];a('lb_st2',2.60,-2.83,yaw=W);a('lb_st2',2.60,1.55,yaw=W) if 0 else None
a('lb_str',8.42,-.60,yaw=E);a('lb_st2',2.60,-2.70,y=Y2,yaw=W) if 0 else None;[a('lb_str',2.60,z,y=Y2,yaw=W) for z in(-2.42,-.72,.98)];[a('lb_st2',8.42,z,y=Y2,yaw=E) for z in()]
a('lb_str',8.42,-.60,y=Y2,yaw=E) if 0 else None;a('ne_lad',3.48,.42,yaw=W);a('lb_lad',7.62,-.60,yaw=E)
a('ck_glb',4.45,1.15);a('ck_sky',7.35,1.15);a('rugwr4',5.6,-.75,yaw=0);a('gr_sof',5.5,-2.35,t=GR);a('tu_wng',4.35,-.85,yaw=100,t=RD);a('tu_wng',6.75,-.75,yaw=-100,t=RD);t=a('ne_drm',5.55,-.85);on(t,-.2,.755,0,'gr_ast');on(t,.2,.755,.1,'books');[w(2,3,z,1.65,'cs_sco') for z in(-2.75,1.75)];w(2,2,5.5,4.45,'cs_tap');c(2,4.3,-.64,'ne_chd');c(2,6.95,-.64,'ne_chd')
# reading room under the gallery
[a('lb_st2',x,-5.72) for x in(3.18,5.55,7.85)] if 0 else a('lb_str',5.55,-5.72);a('lb_st2',2.60,-3.95,yaw=W) if 0 else a('lb_str',2.60,-4.75,yaw=W);t=a('gr_lib',5.55,-4.35);on(t,-.4,.75,0,'gr_ast');on(t,.35,.75,.05,'gr_ink');a('tu_arm',5.55,-5.05,yaw=N,t=GR);a('ne_atl',7.85,-5.35,yaw=-45);a('ne_mch',8.17,-3.95+.02,yaw=E) if 0 else None;c(3,5.55,-4.6,'gr_hal')
# dining
t=a('tu_ref',5.5,3.45);[a('tu_cha',5.5+q,3.45+s*.80,yaw=N if s<0 else D,t=RD) for s in(-1,1) for q in(-.68,0,.68)];a('tu_arm',3.85,3.45,yaw=W,t=RD);a('tu_arm',7.15,3.45,yaw=E,t=RD);on(t,0,.775,0,'gr_app');on(t,-.6,.775,0,'tu_can');on(t,.6,.775,0,'tu_can');a('tu_crt',8.38,2.75-.2,yaw=E) if 0 else a('tu_wel',7.55,2.42);a('ck_stv',2.70,4.45,yaw=W,t='#e6d9b8');w(4,2,5.5,1.75,'tu_tp2');c(4,5.5,3.5,'ne_chd')
# drawing room
m=a('ps_fir',-8.32,.40,yaw=W);a('gr_fen',-7.95,.40,yaw=W) if 0 else None;a('rugwr4',-5.7,.45,yaw=90);a('ve_sof',-5.6,-.95,t=BL);a('ve_sof',-5.6,1.85,yaw=D,t=BL);[a('ve_arm',x,z,yaw=y,t=GO) for x,z,y in((-3.95,.45,E),)];t=a('gr_cen',-5.6,.45);on(t,0,.74,0,'gr_tea');a('ps_cab',-3.35,-1.62);on(top(),0,1.05,0,'ck_orr');a('ps_con',-2.55,.60 if 0 else .55,yaw=E);w(5,3,.55,1.65,'ps_mir');a('ps_ort',-8.2,-1.35);a('ps_ort',-8.2,2.35);w(5,2,-3.5,1.7,'ps_prf');c(5,-5.6,.45,'ne_chd')
# cabinet of curiosities, foot of the tower stair
a('ck_cur',-8.42,3.40+.35 if 0 else 3.80,yaw=W);a('ck_cur',-5.36,3.95,yaw=E);t=a('gr_pie' if 0 else 'cs_rnd',-6.95,4.15) if 0 else a('ne_drm',-6.95,4.25);on(t,0,.755,0,'ck_gem');a('ck_sky',-5.68,6.12 if 0 else 6.05) if 0 else a('lh_shi' if 0 else 'cs_scr',-5.45,6.25);w(6,3,4.95,1.55,'ck_clk') if 0 else w(6,0,-7.75,1.85,'lh_wha' if 0 else 'cs_map');c(6,-6.9,4.4,'gr_hal')
# washroom, kitchen, laundry
a('tu_toi',-2.72,4.55,yaw=E) if 0 else a('tu_toi',-4.62,4.35,yaw=W);a('tu_van',-3.65,3.33);w(7,0,-3.65,1.75,'tu_mir');w(7,1,3.45,1.3,'towbar');c(7,-3.7,3.9,'ps_cei')
K='#dfe0d0'
a('tu_eng',-6.55,-5.68);w(8,0,-6.55,2.08,'tu_hod');[a('tu_bs2',x,-5.68,t=K) for x in(-7.52,-5.58)];w(8,0,-5.40,1.85,'tu_upr',t=K);a('tu_snk',-8.36,-4.55,yaw=W) if 0 else a('tu_snk',-8.40,-4.10,yaw=W);a('tu_bas',-8.38,-5.18,yaw=W,t=K);a('tu_frg',-8.34,-2.55,yaw=W);a('gr_dre',-4.87,-4.6,yaw=E);t=a('tu_gat',-6.35,-3.55);[a('gr_win',-6.35+x,-3.55+z,yaw=y) for x,z,y in((-.95,0,W),(.95,0,E),(0,-.78,N),(0,.78,D))];on(t,0,.745,0,'bread');c(8,-6.5,-3.7,'gr_hal')
q=a('washer',-4.10,-3.9,yaw=W);a('dryer',-4.10,-4.65,yaw=W);on(q,0,.85,0,'deterg');a('ct_sink',-3.4,-5.66) if 0 else a('ct_sink',-2.75,-4.55,yaw=E);a('steelsh',-2.60,-3.45,yaw=E);a('hamper',-4.15,-5.6);c(9,-3.4,-4.2,'flush')
# ---- upstairs
H.y=U
a('rugro5',.45,-3.0,yaw=90);a('tu_sid',1.90,-3.15);on(top(),0,.65,0,'tu_tbl');a('tu_wng',1.72,-2.2,yaw=E,t=GR);w(10,3,-2.2,1.75,'tu_plt');a('cs_amr',1.70,-5.45,yaw=-45);c(10,.6,-2.86,'tu_chd')
a('grandp',-.95,3.55,yaw=90,t='#2a211d');a('cs_hrp',1.72,4.5,yaw=-120);[a('ps_gil',x,z,yaw=y,t=BL) for x,z,y in((1.35,2.1,E),(1.35,1.15,E))];a('cs_lut',1.95,2.65,yaw=E);a('rugrm',.2,2.4,yaw=90) if 0 else None;c(11,0,2.7,'ne_chd')
a('lb_str',5.55,-5.72);a('lb_st2',2.60,-5.20,yaw=W);a('tu_wng',7.75,-5.2,yaw=-40,t=RD);a('tu_sid',7.0,-5.55);on(top(),0,.65,0,'tu_tbl');c(12,5.55,-4.75,'gr_hal')
a('tu_bed',7.55,3.30,yaw=E) if 0 else a('tu_bed',5.45,3.30,yaw=N if 0 else 0,t=GR);[a('tu_nst',5.45+q,2.45) for q in(-1.25,1.25)];on(top(),0,.66,0,'tu_tbl');a('tu_war',2.72,3.05 if 0 else 4.15,yaw=W);a('tu_drs',8.38,4.55 if 0 else 2.52,yaw=E) if 0 else None;a('tu_wng',7.95,4.45,yaw=-135,t=GO);a('ck_stv',8.32,2.55+.05,yaw=E,t='#7aa0c0') if 0 else None;c(13,5.5,3.5,'gr_hal')
a('tu_bks',-2.60,-1.25,yaw=E);w(14,0,-3.55,1.6,'lh_map') if 0 else None;c(14,-3.2,-.8,'ps_cei')
a('gr_fou',-5.95,-.75,yaw=0,t=BL);[a('gr_cdl',-5.95+q,-1.55) for q in(-1.2,1.2)];on(top(),0,.70,0,'gr_lam');a('ve_drs' if 0 else 'ps_com',-5.02,2.58,yaw=D);w(15,2,-5.02,1.65,'ps_mir');a('ck_stv',-8.32,.40,yaw=W,t='#ffffff') if 0 else a('ck_stv',-8.32,.42,yaw=W,t='#e6d9b8');a('ps_ott',-5.75,.95,t=GO);a('ps_arm',-7.95,2.25,yaw=145,t=GO);a('rugpg2',-5.8,1.45);c(15,-6.3,.5,'ne_chd')
a('ps_war',-3.2,.79);a('ps_vnt',-3.0 if 0 else -3.85,2.1,yaw=W) if 0 else a('ps_vnt',-3.78,.95,yaw=W) if 0 else a('shoer',-2.50,2.25,yaw=E);None;c(16,-3.2,1.6,'ps_cei')
a('ps_tub',-4.52,3.95,yaw=90);a('ps_van',-2.64,4.40 if 0 else 4.35,yaw=E);w(17,3,4.35,1.75,'gr_mir') if 0 else None;a('ps_toi',-2.72,3.40,yaw=E);a('bmat',-3.6,4.1,yaw=90);w(17,0,-4.3,1.3,'towbar');c(17,-3.65,3.95,'ps_cei')
a('tu_bed',-7.0,-4.80+.02 if 0 else -4.86,yaw=0,t=RD) if 0 else a('gr_sle',-7.15,-3.55,yaw=W,t=RD);a('gr_cdl',-8.35,-2.40);on(top(),0,.70,0,'gr_lam');a('tu_war',-4.98 if 0 else -4.97,-3.6,yaw=E);a('tu_drs',-7.15 if 0 else -8.35,-5.45,yaw=W);a('rugpg2',-6.4,-5.0 if 0 else -4.95);c(18,-6.6,-4.0,'gr_hal')
c(19,-3.4,-5.2,'ps_cei')
a('ps_tub',-3.95 if 0 else -4.02,-3.05,yaw=90);a('ps_toi',-2.72,-3.75 if 0 else -2.45,yaw=E);a('psink',-2.65,-3.35,yaw=E);w(20,3,-3.35,1.6,'gr_mir');a('bmat',-3.4,-3.0,yaw=90);c(20,-3.4,-3.15,'ps_cei')
# tower study
d=a('tu_dsk',-5.50,3.95,yaw=E);a('tu_arm',-6.25,3.95,yaw=W,t=GR);a('tu_bks',-7.55 if 0 else -7.45,3.28);a('ne_stp',-5.35,6.2,yaw=E) if 0 else a('tu_sid',-5.4,5.05);on(top(),0,.65,0,'tu_tbl');c(21,-6.4,4.5,'gr_hal')
# the room for looking at the stars
H.y=2*U
a('ck_sky',-7.95,3.75);a('lh_tel',-6.55,5.55,yaw=20) if 0 else a('th_tel',-6.35,5.55,yaw=180);a('ne_atl',-5.45,3.65,yaw=E);a('tu_wng',-5.55,4.75,yaw=E,t=NV);w(22,0,-6.9,1.62,'ck_clk');c(22,-6.4,4.4,'gr_hal')
# ---- below
H.y=-2.7
a('steelsh',1.88,-1.9,yaw=E);a('steelsh',1.88,1.4,yaw=E);a('cardb',1.4,2.1);a('laddr',-1.8,2.1);a('gr_blk',0,2.25,yaw=D);c(27,.6,-2.8,'flush') if 0 else None
R0=[r[0] for r in H.M.PLAN['rooms']];bs,mc,wn=(R0.index(k) for k in('base','mech','wine'))
c(bs,.6,-2.8,'flush');c(bs,.4,1.0,'flush')
a('boilr',-8.2,-3.9);a('wheat1',-7.2,-4.05);a('wsoft',-6.3,-4.05);w(mc,1,-1.8,1.45,'epanl');a('ws_ben',-4.4,.30,yaw=D);w(mc,2,-4.4,1.55,'ws_pbn');c(mc,-5.7,-1.8,'flush')
[a('mwine',x,-5.25) for x in(3.5,4.8,6.1,7.4)];t=a('refec',5.6,-3.0);on(t,-.4,.76,0,'tu_pew');a('tu_bnc',5.6,-2.05);c(wn,4.0,-3.2,'ironl');c(wn,7.2,-3.2,'ironl')
H.y=0
SD='#4a2f22'
H.doors(('drtud',SD),('drgla','#efe9da'),('drpan','#e9e2d0'),extra={(0,23):('drtud',SD),(5,6):('drtud',SD),(15,21):('drtud',SD),(11,25):('drgla','#efe9da'),(26,27):('drwbrd',SD),(26,28):('drwbrd',SD),(0,1):('drwtwo','#e9e2d0'),(2,4):('drwtwo','#e9e2d0')})
H.floor(hall='check',stair='check',lib='qoak',alc='qoak',dining='versail',salon='versail',curio='flagt',powder='marbt',kitchen='flagt',laund='hexa',land='qoak',music='versail',gal='qoak',guest='qoak',vest='qoak',main='versail',dress='qoak',mbath='marbt',two='qoak',lobby='qoak',bathu='marbt',tstudy='widep',top='widep',porch='limest',terr='limest',balc='limest',base='flagt',mech='concr',wine='cobble')
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair land vest lobby','#f0e6cc');P('lib alc gal','#e9e0c6');P('dining','#b8c4a8');P('kitchen laund','#f1ece0');P('salon','#a9bccb');P('music','#e3c98a');P('main','#c3cfae');P('dress','#ded6c4');P('guest','#d9b79a');P('two','#b9c3cf');P('tstudy','#e2d8c0');H.paint('curio top',['fstone','#efe6d2']);H.paint('powder mbath bathu',['stonef',None])
H.ceil('hall stair lib alc dining salon curio powder kitchen laund land music gal guest vest main dress mbath two lobby bathu tstudy top',['paint','#faf7f0'])
H.S['ext.0']=['stucco','#f2d9a0'];H.S['ext.1']=['ashlar','#b3a48c'];H.S['ext.2']=['rtile','#c96f4c'];H.S['ext.3']=['ashlar','#cbbfa8'];H.S['ext.4']=['stonef','#faf6ea']
H.save()
