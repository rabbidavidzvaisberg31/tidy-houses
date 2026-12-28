"""Furnishes the farmhouse -> site/start_farmh.json"""
from startlib import *
H=House('farmh');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
BL,BR,GN,RD,CR,YE='#5f7f95','#8f3b30','#7f9a86','#a5392f','#efe6d0','#d9b45a'
last=lambda:len(H.L)
# hall
a('dmat',0,3.35);a('rugrr',-.55,.2,yaw=90);a('halltr',-1.27,1.45,yaw=W);w(0,1,-.3,1.62,'gr_sam');a('pnben',-1.21,-1.1,yaw=W);a('umbst',1.28,3.58);c(0,0,2.75,'no_bul');c(0,-.55,-3.1,'no_bul')
# parlor
a('ct_rugl',-3.7,2.0);a('lh_sof',-3.35,3.32,yaw=D);a('lh_arm',-5.0,2.72,yaw=110);a('rocker',-2.3,1.72,yaw=-55);a('wstov',-5.05,1.02,yaw=N);a('ct_wood',-5.33,1.75,yaw=W);t=a('no_cof',-3.6,2.2);on(t,0,.45,0,'ct_jarf');a('piano',-2.24,.86) if 0 else a('vgram',-2.2,.85);w(1,3,1.32,1.70,'a_merien');c(1,-3.6,2.15,'no_chd');a('smtab',-5.2,3.62,yaw=D) if 0 else None
# sewing room
a('treadl',-5.33,-.85,yaw=W);a('pnch2',-4.75,-.85,yaw=E);a('spinw',-5.05,-3.2,yaw=60);t=a('gw_kta',-3.5,-1.75);on(t,-.3,.75,0,'st_qlt');on(t,.35,.75,.05,'ct_quil');a('pnch2',-3.5,-1.0,yaw=D);a('ps_maq',-5.2,.02,yaw=120);a('oldbk',-1.86,-1.2,yaw=E);on(last(),0,1.0,0,'ct_quil') if 0 else None;a('rugrb',-3.5,-1.75);a('ps_irn',-3.3,-3.2,yaw=90) if 0 else a('gr_blk',-3.2,-3.52,t=RD);w(2,0,-3.2,1.7,'gr_sam');c(2,-3.6,-1.75,'ct_enam')
# dining
t=a('farmt',3.55,2.05,yaw=W) if 0 else a('farmt',3.6,1.95);[a('pnch2',3.6+q,1.95+s*.78,yaw=N if s<0 else D) for s in(-1,1) for q in(-.7,0,.7)];on(t,0,.76,0,'gr_app');on(t,-.7,.76,0,'gr_jug');on(t,.55,.76,0,'tu_pie');a('gw_dre',2.5,.07);w(3,0,5.05,1.65,'a_wheat');a('sideb',5.29,.25,yaw=E) if 0 else a('pncab',5.3,.45,yaw=E) if 0 else None;c(3,3.6,1.95,'wheel');a('rugrr',3.6,1.95) if 0 else None
# office
d=a('bs_dsk',3.25,-3.38);a('pr_dch',3.25,-2.62,yaw=D);on(d,.45,.80,.12,'cg_mug') if 0 else None;a('oldbk',1.86,-1.6,yaw=E+180);a('filing',5.32,-3.4,yaw=E) if 0 else None;a('lh_arm',4.95,-.95,yaw=-140);a('ct_rug',3.5,-1.9);w(4,2,2.6,1.6,'ct_pegr');a('crate',5.28,-3.3);c(4,3.6,-2.05,'no_bul')
# kitchen
a('lh_rge',.51,-6.12,yaw=E);w(5,3,-6.12,2.04,'hoodk');a('firwd',.62,-8.15,yaw=E) if 0 else a('ct_wood',.60,-5.05,yaw=E);a('lh_snk',-1.40,-8.25);[a(i,x,-8.26,t=GN) for i,x in(('lh_bas',-2.17),('lh_bs2',-2.78),('lh_bas',-.63),('lh_bs2',-.02))];on(last(),0,.92,0,'ct_crok');on(last()-3,0,.92,0,'ct_bred')
a('hoosr',-3.04,-6.4,yaw=W,t=CR);a('lh_frg',-2.7,-4.32,yaw=D,t=CR);t=a('lh_tab',-1.35,-6.05) if 0 else a('gw_kta',-1.25,-6.05,yaw=90);[a('lh_din',-1.25+s*.72,-6.05+q,yaw=W if s<0 else E,t=BL) for s in(-1,1) for q in(-.36,.36)];on(t,.1,.75,.0,'bread');on(t,-.4,.75,.05,'ct_jarf');c(5,-1.25,-6.05,'ct_enam');c(5,-1.4,-7.75,'no_bul');a('rugrr',-1.4,-7.45) if 0 else None
# mudroom, pantry, washroom
q=a('washer',1.40,-4.27,yaw=D);a('dryer',2.03,-4.27,yaw=D);on(q,0,.85,0,'deterg');a('usink',2.75,-4.24,yaw=D);a('boots',1.62,-5.68);w(6,0,1.75,1.55,'ct_pegr');a('hamper',3.55,-4.0) if 0 else None;a('dmat',3.35,-4.65,yaw=E);c(6,2.45,-4.9,'flush')
[a('gm_jars',2.23,z,yaw=E) for z in(-6.62,-7.75)];a('gr_chn',1.25,-6.35);a('basket',1.3,-8.3);c(7,1.6,-7.3,'flush')
a('lh_toi',3.45,-8.25);a('psink',2.80,-7.35,yaw=W);w(8,1,-7.35,1.55,'gr_mir') if 0 else w(8,1,-7.35,1.58,'ky_mir');w(8,3,-6.6,1.3,'towbar');c(8,3.2,-7.2,'flush')
# ---- upstairs
H.y=U
a('rugrr',-.55,.2,yaw=90);a('no_nst',-1.24,.8,yaw=W);on(last(),0,.86,0,'gr_lam');w(9,1,-1.2,1.55,'gr_sam');c(9,0,2.6,'no_bul');c(9,-.55,-3.0,'no_bul')
a('lh_bed',-3.6,2.68,yaw=D,t=BL);[(a('pnnig',x,3.55,yaw=D),on(last(),0,.62,0,'gr_lam')) for x in(-4.85,-2.35)];a('no_drs',-2.4,.38);a('rocker',-5.05,.75,yaw=50);a('rugrb',-3.7,1.0);a('gr_blk',-5.30,1.95,yaw=W,t=BL) if 0 else None;c(10,-3.6,1.9,'no_bul')
a('rackd',-4.7,-1.2);a('rackd',-2.6,-1.2) if 0 else a('ps_war',-2.5,-1.25);a('shoer',-3.6,-1.38);c(11,-3.6,-.8,'flush')
a('lh_tub',-5.19,-2.72,yaw=W);a('lh_van',-3.35,-1.98,yaw=D);w(12,2,-3.35,1.60,'gr_mir') if 0 else w(12,2,-3.35,1.62,'ky_mir');a('lh_toi',-3.05,-3.46);a('bmat',-4.3,-2.7,yaw=90);a('ct_ladd',-1.95,-2.05,yaw=D);w(12,0,-2.35,1.3,'towbar');c(12,-3.6,-2.75,'flush')
[a('ps_irn',4.53,z,yaw=E,t=t_) for z,t_ in((.92,RD),(3.16,BL))];n=a('pnnig',5.30,2.02,yaw=E);on(n,0,.62,0,'gr_lam');a('pncab',1.95,1.4,yaw=W,t=BL) if 0 else a('gr_blk',1.92,1.45,yaw=W,t=GN);a('rugrb',2.95,2.05);c(13,3.4,2.0,'no_bul')
a('rackd',2.45,-.60);c(14,2.45,-.3,'flush');a('gr_blk',5.2,-.4,yaw=E,t=CR) if 0 else a('ct_shlf',5.40,-.35,yaw=E);a('hamper',3.75,-.6);c(15,4.5,-.4,'flush')
a('ch_bd2',3.15,-2.70);n=a('pnnig',4.05,-3.5);on(n,0,.62,0,'gr_lam');a('cdesk',5.15,-3.3,yaw=E) if 0 else a('tu_dsk',5.2,-1.45,yaw=E);a('pnch2',4.55,-1.45,yaw=W);a('pnshe',1.86,-1.5,yaw=W) if 0 else None;a('ct_rug',4.3,-2.5,yaw=90);c(16,3.6,-2.4,'no_bul')
# ---- the cellar
H.y=-2.7
[a('gm_jars',x,-3.42) for x in(2.4,3.6,4.8)];a('steelsh',5.32,-1.4,yaw=E);[a('crate',x,2.2,yaw=D) for x in(2.4,3.7)];a('barrl' if 0 else 'gr_chn',4.9,2.2);a('ladder',-1.2,2.35,yaw=D) if 0 else None;a('ct_crat',-1.3,1.6,yaw=W);c(19,3.3,-1.0,'flush');c(19,-.5,-2.6,'flush');c(19,.0,1.9,'flush')
a('boilr',-5.1,-3.1);a('wheat1',-4.1,-3.25);a('wsoft',-3.2,-3.25);w(20,1,-1.6,1.45,'epanl');a('ws_ben',-4.2,.12,yaw=D);w(20,2,-4.2,1.55,'ws_pbn');c(20,-3.6,-1.6,'flush')
H.y=0
# ---- porch
[a('no_rok',x,4.6,yaw=y_,t=GN) for x,y_ in((-4.8,12),(-3.0,-12))];a('smtab',-3.9,4.45);c(17,3.4,4.95,'cswin') if 0 else H.L.append([last()+1,'cswin',None,[3.4,2.6,4.95],0,[0,0,0,1],0,-1]);a('gr_jug',-3.9,4.45,y=.56);a('dmat',0,4.35);a('ps_wat',1.0,4.15)
H.doors(('drhlf' if 0 else 'drgla','#8f3b30'),('drgla','#f2efe6'),('drfou' if 0 else 'drpan','#f2efe6'))
H.floor(hall='widep',parlor='widep',sew='widep',dining='widep',office='widep',kitchen='check',mud='slate',pantry='widep',wash='hexa',landing='widep',main='widep',closet1='widep',bathu='hexa',two='widep',closet2='widep',closet3='widep',three='widep',porch=['widep','#9fb0ae'],stoop=['widep','#9fb0ae'],base='stonef',mech='concr')
P=lambda r,t:H.paint(r,['paint',t])
P('hall landing','#ece4cc');H.paint('parlor',['wstar','#a9b99a']);H.paint('sew',['wstripe','#c3d0d8']);P('dining','#d8b978');P('office','#9aa88f');P('kitchen','#f2ecda');P('mud pantry wash','#e3e8e2');H.paint('main',['wstar','#a9bccb']);P('closet1 closet2 closet3','#efe9dc');P('bathu','#dce6e4');P('two','#e8cfa0');H.paint('three',['wstripe','#d8c0b8'])
H.ceil('hall parlor sew dining office kitchen mud pantry wash landing main closet1 bathu two closet2 closet3 three',['paint','#faf8f2'])
H.S['porch.4']=['beadb','#c3d8dc'];H.S['ext.0']=['clap','#f7f6f1'];H.S['ext.1']=['shakes','#f4f2ea'];H.S['ext.2']=['tinrf','#c2c8cb'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['paint','#fbfaf5']
H.save()
