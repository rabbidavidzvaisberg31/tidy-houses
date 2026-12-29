"""Furnishes the New England coastal house -> site/start_neco.json"""
from startlib import *
H=House('neco');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
NV,SG,CR,WH,RD='#33566b','#8fa79b','#efe6d0','#f4f2ea','#a4523f'
last=lambda:len(H.L)
# hall
a('dmat',0,4.2);a('rugrr',-.55,.6,yaw=90);a('lh_set',-1.2,-1.6,yaw=W);w(0,1,1.4,1.6,'lh_peg');w(0,1,-.1,1.62,'lh_bar');a('umbst',1.28,4.35);a('no_nst',-1.24,.7,yaw=W) if 0 else None;c(0,-.3,3.1,'no_bul');c(0,-.55,-3.4,'no_bul')
# living room: a stone hearth on the side wall, sofa facing it
a('firepl',-5.33,3.28,yaw=W);w(1,1,3.28,1.75,'lh_sea');a('rugj',-3.4,3.1,yaw=90) if 0 else a('ruglc',-3.5,3.0);s=a('lh_sof',-3.35,1.62) if 0 else a('lh_sof',-3.6,1.15,yaw=N);a('lh_arm',-3.3,4.05,yaw=D-20) if 0 else a('lh_arm',-2.35,3.35,yaw=-100);t=a('no_cof',-3.75,2.5);on(t,.25,.45,0,'lh_shl');on(t,-.3,.45,0,'lh_spy');w(1,0,-3.4,1.7,'a_whaler');a('lh_flr',-2.1,.2);a('lh_sid',-5.05,1.75);on(last(),0,.56,0,'lh_tbl');c(1,-3.6,2.6,'no_bul');a('lh_grs',-5.05,4.3) if 0 else None
# library: shelves to the ceiling on three walls, a rolling ladder
a('lb_str',-1.88,-2.08,yaw=E);a('lb_st2',-1.88,-.84,yaw=E);a('lb_str',-3.25,-.58,yaw=D);a('lb_st2',-5.34,-3.6,yaw=W);a('lb_st2',-5.34,-.96,yaw=W);a('lb_lad',-2.62,-1.75,yaw=E)
d=a('lh_cht',-3.7,-3.9);on(d,-.25,.94,0,'lh_log');on(d,.40,.94,0,'lh_sex');a('lh_cap',-3.7,-3.1,yaw=D);a('ruglc',-3.6,-2.2) if 0 else a('ct_rugl',-3.7,-2.15);a('lh_arm',-4.15,-1.75,yaw=60);a('lh_tel',-4.95,-4.05,yaw=30) if 0 else None;a('globew',-2.1,-4.2);c(2,-3.6,-2.2,'no_bul')
# kitchen: sink under the side window, range beside it, a scrubbed table
a('lh_rge',5.18,1.85,yaw=E);w(3,3,1.85,2.04,'hoodk');a('lh_snk',5.25,3.05,yaw=E);a('lh_bas',5.26,3.83,yaw=E);a('lh_bs2',5.26,2.42 if 0 else 4.27,yaw=E) if 0 else None;a('lh_frg',3.62,4.17,yaw=D);[a(i,x,-.56) for i,x in(('lh_bas',4.55),('lh_bs2',5.18))];on(last(),0,.92,0,'lh_chw');w(3,0,4.86,1.75,'lh_upr')
t=a('lh_tab',3.2,1.75,yaw=90);[a('lh_din',3.2+q*.72,1.75+z,yaw=W if q<0 else E) for q in(-1,1) for z in(-.42,.42)];on(t,0,.76,0,'gr_app');on(t,.55,.76,.05,'lh_pie');a('lh_dre',1.90,.45,yaw=W);c(3,3.2,1.75,'ct_enam')
# dining
t=a('farmt',3.55,-2.7) ;[a('lh_win',3.55+x,-2.7+q*.80,yaw=N if q<0 else D) for q in(-1,1) for x in(-.68,.12 if 0 else 0,.68)];on(t,0,.76,0,'lh_shl');a('gr_sbd' if 0 else 'sideb',5.29,-2.4,yaw=E);w(4,3,-2.4,1.65,'lh_wha');a('rugj',3.55,-2.7);w(4,1,-2.2,1.6,'lh_wpr');c(4,3.55,-2.7,'wheel')
# sunroom
[a(i,x,z,yaw=y) for i,x,z,y in(('sofar',-8.42,-.8,90),('wingr',-6.6,-2.5,-50))] if 0 else None
a('no_rok',-8.25,-2.3,yaw=70,t=WH);a('no_rok',-8.25,.55,yaw=110,t=WH);a('lh_sid',-8.35,-.85);on(last(),0,.56,0,'lh_bot');a('ppalm',-6.35,-2.75) if 0 else a('lh_hyd',-6.15,-2.8);a('lh_tel',-7.35,-.95,yaw=90);a('lh_grs',-8.5,1.2) if 0 else None;a('ruglc',-7.4,-.8,yaw=90) if 0 else a('rugj',-7.4,-.9,yaw=90);c(5,-7.4,-.8,'fanrat')
# mudroom and washroom
q=a('washer',7.64,-1.04,yaw=E);a('dryer',7.64,-.38,yaw=E);on(q,0,.85,0,'deterg');a('usink',6.04,-1.1);a('boots',7.7,1.05,yaw=E);w(6,3,.95,1.55,'ct_pegr');a('dmat',6.8,.95);c(6,6.9,.2,'flush')
a('lh_toi',7.45,-4.05) if 0 else a('lh_toi',7.62,-4.05);a('lh_van',6.0,-3.3,yaw=W);w(7,1,-3.3,1.62,'ky_mir');w(7,3,-2.1,1.35,'towbar');c(7,6.9,-3.0,'flush')
# ---- upstairs
H.y=U
a('rugrr',-.55,.6,yaw=90);a('lh_drw',-1.22,-1.3,yaw=W);on(last(),0,.92,0,'lh_bot');w(8,1,.8,1.55,'lh_buo');a('lh_cht' if 0 else 'smtab',0,4.2) if 0 else None;c(8,0,3.2,'no_bul');c(8,-.55,-3.2,'no_bul')
a('lh_bed',-3.72,2.75,yaw=W,t=NV);[(a('lh_nst',-4.6,z,yaw=W),on(last(),0,.60,0,'lh_tbl')) for z in(1.72,3.78)];a('lh_drw',-2.35,1.08);w(9,0,-2.35,1.5,'ky_mir');a('lh_arm',-2.3,4.0,yaw=-150);a('rugrb',-2.95,2.75);c(9,-3.2,2.7,'no_bul')
a('rackd',-3.1 if 0 else -2.6,-.2);a('shoer',-4.45,.4 if 0 else -.25);c(10,-3.2,.1,'flush')
a('lh_tub',-3.35,-4.18);a('lh_van',-4.56,-1.7,yaw=W);w(11,1,-1.7,1.62,'ky_mir');a('lh_toi',-1.98,-1.65,yaw=E);a('ct_ladd',-1.8,-2.6,yaw=E);a('bmat',-3.3,-3.3);w(11,2,-3.2,1.35,'towbar');c(11,-3.2,-2.5,'flush')
a('bunk',2.76,3.97,yaw=W);a('bunk',4.22,2.26,yaw=D);a('lh_drw',1.92,1.80,yaw=W);on(last(),0,.92,0,'lh_gul');a('rugrb',2.9,1.65);w(12,0,3.35 if 0 else 4.0,1.55,'lh_wpr') if 0 else w(12,1,1.80,1.6,'lh_wha');c(12,3.2,2.2,'no_bul')
a('rackd',2.4,-.2);c(13,2.4,.2,'flush');a('hamper',4.5,.35 if 0 else -.15);a('ct_shlf',4.62,.38 if 0 else .25,yaw=E) if 0 else a('shoer',3.75,-.25) if 0 else None;c(14,4.05,.2,'flush')
a('lh_bed',3.55 if 0 else 3.72,-2.6 if 0 else -2.0,yaw=E,t=SG) if 0 else a('lh_bed',3.70,-2.55,yaw=E,t=SG);[(a('lh_nst',4.6,z,yaw=E),on(last(),0,.60,0,'lh_tbl')) for z in(-3.62,-1.48)];a('lh_arm',2.2,-1.3 if 0 else -1.25,yaw=140) if 0 else a('lh_win',2.05,-1.15,yaw=130);a('lh_drw',2.35,-4.32);w(15,1,-1.9 if 0 else -2.3,1.5,'a_boating' if 0 else 'lh_sea');a('rugrb',2.7,-2.9);c(15,3.2,-2.6,'no_bul')
# ---- cellar
H.y=-2.7
[a('gm_jars',x,-4.22) for x in(2.2,3.4)];a('steelsh',5.32,-1.4,yaw=E);a('crate',2.4,2.2,yaw=D);a('lh_crt',3.6,2.15,yaw=D);a('ct_crat',-1.3,1.6,yaw=W);c(20,3.3,-1.6,'flush');c(20,-.5,-3.4,'flush');c(20,0,1.9,'flush')
a('boilr',-5.1,-3.9);a('wheat1',-4.1,-4.05);a('wsoft',-3.2,-4.05);w(21,1,-1.9,1.45,'epanl');a('ws_ben',-4.2,.12,yaw=D);w(21,2,-4.2,1.55,'ws_pbn');c(21,-3.6,-1.9,'flush')
# ---- porches
H.y=0
a('dmat',0,5.05);a('lh_hyd',-1.0 if 0 else -1.1,5.95) if 0 else None
[a('no_rok',x,-6.0,yaw=D+q,t=WH) for x,q in((-4.7,10),(-3.0,-10))];a('lh_sid',-3.85,-6.0);on(last(),0,.56,0,'lh_shl');H.L.append([last()+1,'cswin',None,[4.35 if 0 else 0,0,0],0,[0,0,0,1],0,-1]) if 0 else None;a('lh_rnd',2.6 if 0 else 4.2,-6.25);[a('lh_ych',4.2+q,-6.2,yaw=90 if q<0 else -90) for q in(-1.0,)] if 0 else [a('lh_win',4.2+q,-6.2,yaw=90 if q<0 else -90) for q in(-.78,.78)]
H.y=U
[a('lh_ych',x,-6.1,yaw=D+q,t=WH) for x,q in((-2.4,8),(-1.2 if 0 else 1.6,-8))];a('lh_sid',2.65,-6.2);on(last(),0,.56,0,'lh_spy');H.y=0
H.doors(('drgla','#33566b'),('drgla','#f2efe6'),('drpan','#f4f2ea'))
OK='w_oak'
H.floor(hall='widep',living='widep',den='widep',kitchen='widep',dining='widep',sun='slate',mud='slate',wash='hexa',landing='widep',main='widep',closet1='widep',bathu='hexa',bunk=['widep','#dfe6e8'],closet2='widep',closet3='widep',guest='widep',bporch=['widep','#a9b4b6'],porch=['widep','#a9b4b6'],balc=['widep','#a9b4b6'],stoop=['widep','#a9b4b6'],base='stonef',mech='concr')
P=lambda r,t:H.paint(r,['paint',t])
P('hall landing','#e9ebe4');P('living','#cfdcdd');P('den','#2f4657');P('kitchen','#f1efe6');P('dining','#b9c9c2');P('sun','#f2f3ee');P('mud wash','#d5dfdf');H.paint('main',['wstripe','#c5d3da']);P('closet1 closet2 closet3','#f0eee6');P('bathu','#cfdfe0');P('bunk','#3f6277');H.paint('guest',['wstar','#c6d1c2'])
H.ceil('hall living den kitchen dining mud wash landing main closet1 bathu bunk closet2 closet3 guest',['paint','#faf9f4']);H.ceil('sun',['beadb','#f6f7f2'])
for r in('porch','bporch'):H.S[r+'.4']=['beadb','#c3d8dc']
H.S['ext.0']=['shakes','#b9b6ac'];H.S['ext.1']=['shakes','#c4c1b7'];H.S['ext.2']=['shakes','#77756f'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['paint','#fbfaf5']
H.save()
