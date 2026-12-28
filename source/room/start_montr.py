"""Furnishes the Montreal duplex -> site/start_montr.json"""
from startlib import *
H=House('montr');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
RD,GN,NA,GO,CR='#7a2f3a','#2f4a3f','#2f3d5a','#a9803e','#efe6d2'
def flat(up):
    pass
# ---- lower flat: a family, Victorian furniture handed down
a('bs_tre',-1.50,4.95,yaw=E) if 0 else a('bs_tre',-1.50,1.95,yaw=E);a('dmat',-2.38,5.55);a('boots-0',-3.0,4.7) if 0 else None;a('rugbs5',-2.2,3.2,yaw=90) if 0 else None;c(0,-2.3,4.6,'bs_hlg');c(0,-1.85,-1.2,'bs_cei')
m=a('no_fir',3.0,4.10,yaw=E,t='#5b3a26');[on(m,q*.42,1.18,0,'bs_vas') for q in(-1,1)];on(m,0,1.18,0,'bs_clm');w(1,3,4.10,1.85,'bs_ovm');a('rugbs',.95,4.05);s=a('bs_sof',1.0,2.72,t=GN);a('bs_arm',-.55,5.35,yaw=140,t=RD);a('bs_chr',1.05,5.45,yaw=D,t=GO);t=a('bs_ctr',1.0,4.10);on(t,0,.74,0,'bs_tea');c(1,1.0,4.1,'bs_gas');a('bs_flo',3.0,5.65);a('bs_ete',-.85,2.58) if 0 else None
t=a('bs_dtb',1.05,.60);a('rugwr',1.05,.60);[a('bs_din',1.05+x,.60+q*.82,yaw=N if q<0 else D) for x in(-.55,.55) for q in(-1,1)];[a('bs_din',1.05+q*1.28,.60,yaw=W if q<0 else E) for q in(-1,1)];on(t,0,.76,0,'gr_app');[on(t,q*.55,.76,0,'candle') for q in(-1,1)];b=a('bs_buf',2.98,.62,yaw=E);on(b,.45,.91,.05,'bs_tea');c(2,1.05,.60,'bs_gs3');w(2,0,1.6,1.55,'bs_brg')
a('bs_tub',.38,-2.38);a('bs_toi',-.87,-2.46) ;a('bs_wst',.45,-1.30,yaw=D);w(3,2,.45,1.55,'bs_mdc');w(3,3,-1.9,1.3,'towbar');a('bmat',.1,-1.75);c(3,0,-1.9,'globe');a('tp',-1.05,-1.95)
a('rackd',2.55,-1.32,yaw=D);a('shoer',2.2,-2.6) if 0 else None;c(4,2.3,-1.9,'bs_cei')
a('bs_rng',-2.88,-4.55,yaw=W);a('bs_sin',-.62,-6.18);b=a('bs_bs1',-.15 if 0 else -2.88,-3.52,yaw=W);on(b,0,.88,.05,'bread');w(5,1,-3.52,1.95,'bs_upr');b=a('bs_bs2',-2.88,-5.62,yaw=W);on(b,0,.88,0,'bs_grd');w(5,1,-5.62,1.95,'bs_upr');a('bs_ice',-.22,-3.55,yaw=E);t=a('bs_isl',-1.35,-4.50,yaw=90);on(t,.1,.80,0,'tu_pie');[a('ky_chr' if 0 else 'dchair',-.62,-4.5+z,yaw=E) for z in(-.35,.35)];c(5,-1.6,-4.6,'schl') if 0 else c(5,-1.5,-4.6,'ct_enam')
b=a('bs_bed',2.18,-4.70,yaw=E,t=NA);[on(a('bs_nst',3.04,-4.70+q*1.15,yaw=E),0,.74,0,'bs_tbl') for q in(-1,1)];a('rugro',1.35,-4.7,yaw=90);a('bs_drs',.95,-3.24,yaw=D) if 0 else a('bs_drs',.55,-5.75,yaw=W) if 0 else a('bs_drs',1.05,-3.23,yaw=D);c(6,1.7,-4.6,'bs_cei')
# basement
H.y=-2.70
s=a('sofac',1.05,1.05,yaw=0,t='#5f7a6c') if 0 else a('sofa',1.0,-.35,t='#5f7a6c');a('rugb',1.0,1.2,t='#a85a48');t=a('cofw',1.0,1.05,yaw=90);on(t,0,.39,0,'books');v=a('tvst',1.0,2.62,yaw=D);on(v,0,.55,0,'tv');a('booklow',2.95,1.1,yaw=E);a('foosb',1.2,4.6) if 0 else None;c(17,1.0,.8,'flush');c(17,1.0,4.4,'flush')
a('pptab' if 0 else 'desk',2.94,4.2,yaw=E);a('dchair',2.35,4.2,yaw=W);a('piano',.0,3.05 if 0 else 5.62,yaw=D);a('pstool',.0,5.0);a('teddy' if 0 else 'bear',2.9,2.6)
c(18,-2.0,3.0,'flush');c(18,-1.9,-1.6,'flush');a('ski_' if 0 else 'hcons',-1.52,3.2,yaw=E) if 0 else None
a('boilr',-2.62,-5.95);a('wheat1',-1.5,-6.05);w(19,1,-4.6,1.45,'epanl');q=a('washer',.95,-6.12);a('dryer',1.62,-6.12);on(q,0,.85,0,'deterg');a('hamper',2.5,-6.15);a('ironb',1.6,-4.6,yaw=20);a('steelsh',3.0,-4.4,yaw=E);c(19,-1.8,-4.7,'flush');c(19,1.5,-4.7,'flush')
a('steelsh',2.95,-1.9,yaw=E);a('cardb',.4,-2.45);a('cardb',1.05,-2.45);a('bikek',-.75,-1.95) if 0 else None;c(20,1.0,-1.9,'flush')
# ---- upper flat: a reader lives here, books from floor to ceiling
H.y=U
a('dmat',-2.42,5.55);a('umbst',-3.10,5.0) if 0 else None;w(7,1,3.4,1.65,'hooks');c(7,-2.6,4.4,'bs_hlg');c(7,-2.6,0,'bs_cei');a('hcons',-3.12,1.2,yaw=W);on(len(H.L),0,.8,0,'pfern') if 0 else None
for x in(-.62,.95,2.50):a('lb_str',x,.99)
a('lb_lad',.20,1.62);a('lb_str',3.01,2.12,yaw=E);a('lb_st2',3.01,3.44,yaw=E) if 0 else None
d=a('bs_lib',.95,3.02,t=GN);on(d,-.45,.775,.05,'bs_stu');on(d,.35,.775,0,'books2');on(d,.0,.775,.1,'tu_bok');a('bs_din',.95,3.72,yaw=D);a('rugtu',.9,3.4);a('wingc',2.65,5.05,yaw=-130,t=RD);a('wingc',-.35,5.15,yaw=150,t=NA) if 0 else a('wingc',-.95,5.35,yaw=140,t=RD);q=a('bs_stb',-1.42,4.65) ;on(q,0,.70,0,'bs_tbl');a('ottoman' if 0 else 'globew',2.95,4.1) if 0 else a('bs_flo',3.0,5.72);c(8,.8,3.2,'bs_gas')
a('bs_tub',-.35,-2.36);a('bs_toi',.52,-.90,yaw=E);a('bs_wst',-.55,.28,yaw=D);w(9,2,-.55,1.55,'bs_mdc');a('bmat',-.4,-1.7);c(9,-.4,-1.0,'globe');w(9,3,-1.75,1.3,'towbar') if 0 else None;a('tp',.70,-1.35)
a('crang',-2.92,-4.55,yaw=W,t=CR);w(10,1,-4.55,2.04,'hoodc');a('ct_sink',-.62,-6.17);b=a('ct_base',-2.98,-3.62,yaw=W);b2=a('ct_drw',-2.98,-5.42,yaw=W);on(b,0,.90,0,'toast');on(b2,0,.90,0,'ct_crok');w(10,1,-3.62,1.95,'kup');w(10,1,-5.42,1.95,'kup') if 0 else None;a('ps_frg' if 0 else 'fridge',-.30,-3.45,yaw=E) if 0 else a('ps_frg',-.32,-3.52,yaw=E);t=a('bistro',-1.35,-4.62);[a('foch',-1.35+q*.62,-4.62,yaw=-90*q) for q in(-1,1)];on(t,0,.74,0,'pdais');c(10,-1.6,-4.6,'ct_enam')
b=a('brassb' if 0 else 'bs_bd2',2.18,-4.60,yaw=E,t=RD);on(a('bs_nst',3.04,-3.62,yaw=E),0,.74,0,'bs_tbl');a('rugbf5',1.05,-4.6,yaw=0) if 0 else a('rugwr',1.55,-4.7,yaw=90);a('bs_dsk',1.75,-6.05) if 0 else a('bs_ete',.45,-3.22,yaw=D) if 0 else a('bs_drs',1.10,-3.23,yaw=D);c(11,1.7,-4.6,'bs_cei');d=a('bs_rok',.75,-5.95,yaw=30,t=GN)
a('bs_wdr',2.2,.18,yaw=D);a('hatbx',1.35,-2.5);a('rackd',2.96,-1.6,yaw=E);c(16,2.0,-1.2,'bs_cei')
a('foch',-1.22,6.44);a('pgera' if 0 else 'boxball',-.5,6.42) if 0 else None
a('bs_lin' if 0 else 'foch',-2.6,-7.4,yaw=W);a('bs_urn' if 0 else 'pfern',-.75,-7.6)
H.y=0
a('foch',-2.9 if 0 else -3.0,6.75,yaw=W) if 0 else None;a('potcl',-1.62,6.45);a('foch',-.9,-7.3,yaw=E);a('trcan',-3.0,-7.5) if 0 else None
H.doors(('drwtwo','#4a2c22'),('drgla','#f4f2ec'),('drwfou',None),only=((0,1),(1,2),(7,8)),extra={(0,1):('drwnin','#8a5a3c'),(1,2):('drwnin','#8a5a3c'),(7,8):('drwnin','#8a5a3c'),(0,12):('drwtwo','#7a2f33'),(7,13):('drwtwo','#26443a')})
OK=['w_floor1',None]
H.floor(**{k:OK for k in('hall','parlor','dining','closet','main','hallu','lib','mainu','closetu')},bath=['hexa','#ffffff'],bathu=['hexa','#ffffff'],kitchen='check',kitchu='check',porch='cedar',balc='cedar',deck='cedar',decku='cedar',base='w_floor0',stair='w_floor0',mech='concr',stor='concr')
H.paint('hall','#c9b9a3');H.paint('parlor','#5c6f60');H.paint('dining','#a4523f');H.paint('bath bathu',['subway','#ffffff']);H.paint('kitchen','#e6dfd2');H.paint('main','#8fb8c4');H.paint('closet closetu mech stor','#efece6');H.paint('hallu','#d9d3c6');H.paint('lib','#3e4c5b');H.paint('kitchu','#e6c36a');H.paint('mainu','#d8bfb2');H.paint('base','#c3c9bd');H.paint('stair','#efece6')
H.ceil('hall parlor dining bath closet kitchen main hallu lib bathu kitchu mainu closetu base stair mech stor',['paint','#f7f6f3']);H.ceil('porch balc deck decku',['beadb','#cfd8d4'])
H.S['ext.0']=['fstone','#d9d6cf'];H.S['ext.1']=['brick','#c98b72'];H.S['ext.2']=['rslate','#8b9096'];H.S['ext.3']=['fstone','#a8a49c'];H.S['ext.4']=['paint','#4b6a5c']
H.save()
