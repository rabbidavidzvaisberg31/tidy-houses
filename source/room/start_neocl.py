"""Furnishes the neoclassical mansion -> site/start_neocl.json"""
from startlib import *
H=House('neocl');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
GR,NV,GO,RD,BL,CR='#2f5d4a','#26344a','#c9a24a','#7d2f3a','#8fa9c4','#e9dfc8'
# ---- ground floor
a('dmat',0,5.2);a('rugrm',0,3.0) if 0 else a('rugrm',0,2.9);t=a('ne_drm',0,2.9);on(t,0,.75,0,'ne_urn');a('gr_pie',2.33,1.9,yaw=E);w(0,3,1.9,1.80,'gr_mir') if 0 else None;a('gr_tcl',-2.44,1.9,yaw=W);a('gr_cha',2.2,4.9,yaw=E,t=GO);a('gr_cha',-2.2,4.9,yaw=W,t=GO);w(0,1,4.9,1.85,'ne_rou');w(0,3,4.9,1.85,'ne_rou');[w(0,s,z,1.85,'gr_sco') for s,z in((1,2.6),(3,2.6),(1,1.25),(3,1.25))];c(0,0,3.1,'gr_hal')
a('ne_ped',2.32,-.35);on(len(H.L),0,1.05,0,'gr_lam') if 0 else a('ne_urn',2.32,-.35,y=1.06);a('gr_wis',2.32,-3.6,yaw=E,t='#3a3a36');w(1,3,-3.6,1.75,'gr_pgl');c(1,.6,-2.86,'gr_hal');a('rugro5',.4,-3.0,yaw=90);a('ps_ort',2.2,-5.55)
# the two-story library: shelves below, a ledge, shelves above; ladders on both walls
Y2=2.91
[a('lb_str',2.98,z,yaw=W) for z in(.02,1.62)];[a('lb_str',2.98,z,y=Y2,yaw=W) for z in(-1.70,-.05,1.60)]
m=a('gr_man',8.47,-.05,yaw=E);on(m,-.5,1.28,-.09,'gr_cst');on(m,.5,1.28,-.09,'gr_cst');a('gr_fen',8.13,-.05,yaw=E);w(2,3,-.05,2.12,'gr_mir');[a('lb_st2',8.44,z,y=Y2,yaw=E) for z in(-.57,.47)]
a('ne_lad',3.85,.80,yaw=W);a('rugrm4',5.9,-.05) if 0 else a('rugwr4',5.85,-.05,yaw=90);a('gr_sof',5.6,-1.75,t=GR);a('gr_arm',6.95,1.1,yaw=145,t=RD);a('gr_arm',6.95,-1.15,yaw=35,t=RD) if 0 else None;a('gr_arm',5.0,1.45,yaw=-160,t=RD);t=a('gr_cen',5.75,-.15);on(t,0,.74,0,'gr_ast');on(t,.22,.74,.18,'books');a('ne_atl',4.85,-.55,yaw=0) if 0 else None;c(2,5.71,-.05,'ne_chd')
# reading room
[a('lb_st2',x,-5.74) for x in(3.92,4.94-.02,6.72,7.74)] if 0 else [a('lb_st2',x,-5.74) for x in(3.75,4.64,6.76,7.65)] if 0 else [a('lb_str',x,-5.74) for x in(4.35,7.05)];a('lb_str',2.98,-4.70,yaw=W);a('lb_st2',2.98,-3.40,yaw=W);a('lb_str',8.44,-4.70,yaw=E);a('lb_st2',8.44,-3.40,yaw=E);a('lb_lad',7.62,-4.4,yaw=E)
t=a('gr_lib',5.7,-4.35);on(t,-.35,.75,0,'gr_ast');on(t,.35,.75,.05,'gr_ink');a('gr_arm',5.7,-5.15,yaw=N,t=GR);a('ne_stp',3.75,-4.55,yaw=W);a('globew',4.4,-3.35);a('rugpr',5.7,-4.3) if 0 else a('rugtu',5.7,-4.3) if 0 else None;c(3,5.7,-4.35,'gr_hal')
# study
a('ne_mch',6.05,5.28,yaw=D);on(len(H.L),-.25,.94,0,'gr_box');w(4,2,6.05,1.85,'mplat') if 0 else None;a('ne_atl',3.55,5.30,yaw=D) if 0 else a('ne_atl',3.45,5.15,yaw=125);d=a('gr_lib',5.0,3.85,yaw=W) if 0 else a('gr_sec',3.02,2.0,yaw=W) if 0 else a('gr_lib',5.05,4.05);on(d,.0,.75,0,'gr_ink');a('gr_arm',5.05,4.75,yaw=D,t=NV);a('lb_st2',8.44,3.25,yaw=E);c(4,5.2,4.2,'gr_hal')
# dining
t=a('gr_ped',-5.7,3.3);[a('gr_cha',-5.7+q,3.3+s*.86,yaw=N if s<0 else D,t=GO) for s in(-1,1) for q in(-.62,0,.62)];a('gr_arm',-4.30,3.3,yaw=E,t=GO);on(t,0,.745,0,'gr_app');on(t,-.6,.745,0,'gr_cst');on(t,.6,.745,0,'gr_cst');a('rugwr4',-5.7,3.3);a('gr_sid',-3.9,1.21);on(len(H.L),0,.99,.02,'gr_tea') ;w(5,0,-3.9,2.05,'gr_mir');m=a('gr_man',-8.47,3.45,yaw=W) if 0 else a('gr_man',-5.72,5.57,yaw=D);on(m,-.5,1.28,-.09,'gr_cst');on(m,.4,1.28,-.09,'gr_urn');a('gr_fen',-5.72,5.23,yaw=D);w(5,2,-5.72,2.15,'gr_mir') if 0 else None;c(5,-5.7,3.3,'ne_chd')
# kitchen
K='#dfe6e2'
a('mrang',-5.0,-2.80) ;w(6,0,-5.0,2.04,'hoodc');[a('ps_bas',x,-2.86,t=K) for x in(-6.05,-6.66)] if 0 else [a('ps_bs2',x,-2.87,t=K) for x in(-6.05,-6.97)];w(6,0,-6.08,1.98,'ps_upr',t=K);a('ps_snk',-8.36,-1.55,yaw=W,t=K);a('ps_bs2',-8.37,-.55,yaw=W,t=K);a('ps_frg',-8.34,.33,yaw=W);a('gr_dre',-3.90,.50,yaw=D);t=a('gr_rnd',-5.6,-.75);[a('gr_win',-5.6+.80*math.sin(r),-.75+.80*math.cos(r),yaw=math.degrees(r)+180,t='#3a3a36') for r in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)];on(t,0,.745,0,'bread');c(6,-5.6,-.75,'gr_hal')
w(7,3,-4.3,1.65,'ct_pegr');a('bs_wst' if 0 else 'umbst',-2.95,-3.62);c(7,-3.55,-4.6,'flush');w(7,1,-3.95,1.6,'gr_sam')
a('ps_toi',-5.36,-3.70,yaw=D);a('ct_sink' if 0 else 'psink',-5.95,-5.05,yaw=W);w(8,1,-5.05,1.55,'gr_mir');w(8,3,-4.0,1.3,'towbar');c(8,-5.36,-4.6,'flush')
q=a('washer',-6.75,-4.0,yaw=E) ;a('dryer',-6.75,-4.75,yaw=E);on(q,0,.85,0,'deterg');a('ct_sink',-7.5,-5.68) if 0 else a('ct_sink',-7.5,-5.66);a('steelsh',-8.45,-3.85,yaw=W) ;a('hamper',-6.62,-5.6);c(9,-7.5,-4.6,'flush')
# ---- upstairs
H.y=U
a('rugro5',.3,-3.0,yaw=90);a('gr_rec',1.1,-5.55,t=BL) if 0 else a('gr_chs',2.31,-1.6,yaw=E);w(10,3,-1.6,1.85,'gr_mir');a('gr_cha',2.2,-2.7,yaw=E,t=GR);w(10,0,1.6,1.6,'a_constable') if 0 else None;c(10,.6,-2.86,'gr_hal');a('ps_ort',2.15,-5.55)
a('gr_fou',-1.27,2.9,yaw=W,t=BL) ;a('gr_cdl',-2.25,1.55);on(len(H.L),0,.70,0,'gr_lam');a('gr_drs',2.30,1.4,yaw=E);a('gr_war',-1.0,.75) if 0 else a('gr_war',-1.55,.75);a('gr_arm',1.75,4.95,yaw=-145,t=BL);a('rugrb',1.2,3.1);c(11,0,3.1,'gr_hal')
[a('lb_str',x,-5.74) for x in(4.35,7.05)];a('lb_str',8.44,-4.65,yaw=E);a('lb_lad',7.62,-4.4,yaw=E);a('gr_arm',5.7,-5.35,t=RD);c(12,5.7,-4.4,'gr_hal')
a('lb_st2',2.98,5.2,yaw=W);a('lb_str',6.05,5.54,yaw=D) if 0 else a('lb_str',6.05,5.53,yaw=D);a('gr_arm',4.7,5.1,yaw=D,t=RD);a('gr_cdl',4.05,5.25);on(len(H.L),0,.70,0,'gr_lam');a('gr_chs' if 0 else 'ne_ped',3.05,2.98+.1) if 0 else None;c(13,5.0,4.2,'gr_hal')
a('gr_sle',-5.7,2.72,t=CR) if 0 else a('gr_sle',-7.35,3.45,yaw=W,t=GR);a('gr_cdl',-8.35,2.20 if 0 else 2.28,yaw=0);on(len(H.L),0,.70,0,'gr_lam');a('gr_drs',-5.65,1.62);a('gr_rec',-4.3,5.35,yaw=D,t=GO);a('rugpg2',-4.9,3.6,yaw=90);m=a('gr_man',-2.93,3.4,yaw=E);on(m,0,1.28,-.09,'gr_shc');on(m,-.55,1.28,-.09,'gr_cst');a('gr_fen',-3.27,3.4,yaw=E);a('gr_arm',-3.95,2.3,yaw=125,t=GO) if 0 else None;c(14,-5.7,3.4,'gr_hal')
a('rackd',-4.35,-.80) if 0 else a('gr_war',-4.55,-.77);a('shoer',-5.12,.35,yaw=W);a('gr_sto',-3.65,.55,t=GO);c(15,-4.05,.05,'ps_cei')
a('ps_tub',-7.35,-.62) if 0 else a('ps_tub',-6.75,-.68);a('ps_van',-7.75,-.80) if 0 else None;a('ps_toi',-8.28,.80,yaw=W) if 0 else a('ps_toi',-6.05,.82,yaw=D);a('psink',-8.42,-.77,yaw=W);w(16,0,-8.35,1.6,'gr_mir') if 0 else None;a('bmat',-7.0,.15);c(16,-7.1,.05,'ps_cei');w(16,3,.3,1.3,'towbar')
a('gr_fou',-6.8,-2.34,yaw=D,t=GR);a('gr_chs',-5.20,-3.6,yaw=E);a('gr_cdl',-8.35,-1.55);on(len(H.L),0,.70,0,'gr_lam');a('gr_war',-6.6 if 0 else -5.5,-5.65) if 0 else a('gr_blk',-8.35,-3.4,yaw=W);a('rugpg2',-6.8,-4.5);a('gr_arm',-8.0,-5.4,yaw=45,t=GR);c(17,-6.8,-3.6,'gr_hal')
a('gr_war',-3.1,-4.55,yaw=E) if 0 else None;a('gr_cha',-4.35,-4.25,yaw=W,t=GR);c(18,-3.75,-4.95,'ps_cei')
a('ps_tub',-3.75,-1.62,yaw=0);a('ps_toi',-4.36,-3.0,yaw=W) ;a('psink',-2.98,-3.0,yaw=E);w(19,3,-3.0,1.6,'gr_mir');a('bmat',-3.7,-2.35);c(19,-3.75,-2.5,'ps_cei');w(19,1,-2.35,1.3,'towbar') if 0 else None
# ---- below
H.y=-2.7
a('steelsh',2.30,-1.9,yaw=E) ;a('steelsh',2.30,1.4,yaw=E);a('cardb',1.9,2.1);a('laddr',-2.2,2.1);a('trunk' if 0 else 'gr_blk',0,2.25,yaw=D);c(22,.6,-2.8,'flush');c(22,.4,1.0,'flush')
a('boilr',-8.2,-3.9);a('wheat1',-7.2,-4.05);a('wsoft',-6.3,-4.05);w(23,1,-1.8,1.45,'epanl');a('ws_ben',-4.4,.30,yaw=D);w(23,2,-4.4,1.55,'ws_pbn');c(23,-5.7,-1.8,'flush')
for z in(-5.25,):[a('ps_wne' if 0 else 'mwine',x,z) for x in(3.7,5.0,6.3,7.6)]
t=a('refec',5.7,-3.0);on(t,-.4,.76,0,'gr_mug');a('gr_wis',5.7,-2.05,yaw=D,t='#3a3a36');c(24,4.2,-3.2,'ironl');c(24,7.2,-3.2,'ironl')
H.y=0
H.doors(('drwtwo','#26362f'),('drgla','#efe9da'),('drwsix','#efe9da'),extra={(0,20):('drwtwo','#26362f')})
H.floor(hall='check',stair='check',lib='qoak',alc='qoak',study='qoak',dining='versail',kitchen='check',backh='check',powder='marbt',laund='hexa',land='qoak',blue='qoak',galb='qoak',galf='qoak',main='qoak',dress='qoak',mbath='marbt',two='qoak',lobby='qoak',bathu='marbt',porch='limest',terr='limest',base='flagt',mech='concr',wine='cobble')
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair land','#e9e2cf');P('lib alc study galb galf','#3f5a50');P('dining','#b9c9b4');P('kitchen','#f1ece0');P('backh laund lobby','#efe9da');P('blue','#a9bfd4');P('main','#e6d3a8');P('dress','#d9d2c5');P('two','#c9b0a4');H.paint('powder mbath bathu',['stonef',None])
H.ceil('hall stair lib alc study dining kitchen backh powder laund land blue galb galf main dress mbath two lobby bathu',['paint','#faf7f0'])
H.S['ext.0']=['ashlar','#fff3dc'];H.S['ext.1']=['ashlar','#fdf0d8'];H.S['ext.2']=['rslate','#6f757c'];H.S['ext.3']=['ashlar','#e6dac2'];H.S['ext.4']=['stonef','#f8f4ea']
H.save()
