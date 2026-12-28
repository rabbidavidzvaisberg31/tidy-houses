"""Furnishes the Venetian canal house -> site/start_venez.json"""
from startlib import *
H=House('venez');a,on,w,c=H.a,H.on,H.w,H.c;U,V=H.M.U,H.M.V
RD,GN,BL,GO,CR='#8f2f3b','#2f5a54','#33507a','#b98a3a','#e9dfc8'
# ---- by the water: the hall for boats and goods, the workshops, the machines
a('dmat',0,5.95);a('rugrr5',0,2.6,yaw=90);a('banco',-1.22,2.2,yaw=W);a('mamph',1.25,3.2);a('oljar',-1.15,-.3);a('oljar',1.15,-.4);m=a('mcons',1.28,-2.6,yaw=E);on(m,.32,.84,0,'ve_for');on(m,-.30,.84,0,'mlemb');w(0,3,-2.6,1.75,'march');w(0,1,2.2,1.75,'a_venice');a('moliv',-1.05,-5.7);a('mlemt',1.05,-5.7);w(0,3,.1,1.6,'lo_oar')
for z in(4.4,.6,-3.6):c(0,0,z,'ironl')
a('canoe',-4.02,2.6);a('ws_ben',-2.35,.60);w(1,0,-2.3,1.65,'ws_pbn');a('toolb',-1.98,1.75,yaw=E);a('steelsh',-4.25,5.6,yaw=W) ;c(1,-3.1,2.2,'cage');c(1,-3.1,4.9,'cage')
a('ps_toi',-4.18,-1.9,yaw=W);a('mbasn',-3.0,-2.16);w(2,0,-3.0,1.55,'mtmir');w(2,2,-2.6,1.3,'towbar');a('bmat',-3.0,-1.3);c(2,-3.0,-1.2,'globe')
a('boilr',-4.15,-5.95);a('wheat1',-2.2,-6.0);w(3,1,-4.2,1.45,'epanl');a('steelsh',-1.93,-3.12,yaw=E);a('gd_wheel' if 0 else 'cardb',-4.2,-3.1);c(3,-3.1,-4.6,'flush')
t=a('gr_lib',3.15,5.35,t='#7a4e30');on(t,-.35,.75,0,'ve_prs');on(t,.38,.75,.02,'ve_pap');a('frcha',3.15,4.65);a('medbk',2.45,3.66);a('medbk',3.75,3.66);w(4,3,5.0,1.65,'a_marco') if 0 else w(4,3,5.0,1.65,'mplat') if 0 else None;c(4,3.1,5.0,'ironc');w(4,3,5.2,1.6,'cork')
a('mamph',1.95,-1.9);c(5,2.6,2.75,'ironl');c(5,2.5,-1.4,'ironl');w(5,1,-.4,1.6,'mmurl')
q=a('washer',4.25,-5.9,yaw=E);a('dryer',4.25,-5.2,yaw=E);on(q,0,.85,0,'deterg');a('ct_sink',3.15,-6.17);a('steelsh',1.95,-5.0,yaw=W);a('hamper',2.35,-6.15);a('mwine',4.40,-3.9,yaw=E);c(6,3.1,-4.8,'globe')
# ---- the main floor
H.y=U
for z,i in((4.1,'ve_chd'),(.1,'ve_chd'),(-3.9,'ve_chd')):c(7,0,z,i)
a('ve_sof',-1.14,1.35,yaw=W,t=RD);w(7,1,1.35,2.0,'ve_mir');a('ve_sof',1.14,-.95,yaw=E,t=RD);w(7,3,-.95,2.0,'ve_mir');k=a('ve_com',-1.20,-2.4,yaw=W);on(k,0,.88,0,'ve_vas');w(7,1,-2.4,2.05,'a_venice');k=a('ve_com',1.20,-3.3,yaw=E);on(k,.0,.88,0,'ve_msk');w(7,3,-3.3,2.05,'a_marco');t=a('ve_tab',0,-5.25);on(t,0,.75,0,'ve_bwl');a('ve_arm',0,-4.25,yaw=D,t=RD);a('ve_arm',-1.05,-6.0,yaw=35,t=RD);a('ve_arm',1.05,-6.0,yaw=-35,t=RD);[w(7,s,z,2.05,'ve_sco') for s,z in((1,2.62),(1,.08),(3,2.75),(3,-2.15),(1,-1.42),(3,-4.35))];a('rugpg',0,.2,yaw=90,t='#c98a7a') if 0 else a('rugpg5',0,.35,yaw=90);a('gcom' if 0 else 'marmi',1.2,3.4) if 0 else None;a('ps_ort',-1.0,5.75);a('ps_ort',1.0,6.0) if 0 else a('ps_ort',1.0,5.98) if 0 else None
a('ps_fir',-4.24,3.55,yaw=W);a('ve_sof',-3.05,6.06,yaw=D,t=GN);a('ve_arm',-4.10,5.0,yaw=110,t=GN);a('ve_arm',-4.05,1.95,yaw=60,t=GN);t=a('ps_cof',-3.05,4.95);on(t,0,.44,0,'ve_bwl');a('rugpg2',-2.95,4.6,yaw=90);a('ps_tor',-1.95,5.4,yaw=E) if 0 else a('ironf',-1.92,5.15,yaw=E);c(8,-3.05,4.4,'ve_ch2');w(8,3,2.05,1.75,'a_toledo') if 0 else w(8,3,2.05,1.75,'ps_mir')
a('lb_str',-3.80,-2.24);a('lb_str',-2.22,-2.24) if 0 else a('lb_st2',-2.50,-2.24);a('lb_lad',-3.3,-1.62);a('lb_st2',-4.34,.42,yaw=W);a('lb_st2',-1.88,.44,yaw=E);d=a('ps_dsk',-3.1,-.35,yaw=D) if 0 else a('gr_lib',-3.2,-.30,yaw=0,t='#7a4e30');on(d,-.4,.75,0,'ve_pap');on(d,.42,.75,0,'gr_ast');a('frcar',-3.2,-.92 if 0 else .33,yaw=D);a('rugpr2',-3.1,-.4);c(9,-3.1,-.3,'gr_hal')
a('bc_snk',-3.10,-6.17);a('ps_bas',-3.87,-6.17,t='#ffffff');a('ps_bas',-2.33,-6.17);a('mrang',-4.22,-4.45,yaw=W);w(10,1,-4.45,2.04,'hoodc');b=a('ps_bs2',-4.27,-5.36,yaw=W);on(b,0,.91,0,'mmoka');b=a('ps_bs2',-4.27,-3.53,yaw=W);on(b,0,.91,0,'mlemb');w(10,1,-5.45,1.98,'ps_upr');a('ps_frg',-3.35,-3.03,yaw=D);t=a('ps_cft',-2.75,-4.60);[a('ps_caf',-2.75,-4.60+s*.62,yaw=0 if s<0 else 180) for s in(-1,1)];on(t,0,.73,0,'ps_cfe');w(10,3,-5.5,1.75,'ps_cop');c(10,-3.0,-4.6,'ps_lan')
t=a('ve_tab',3.25,5.0);on(t,0,.75,0,'ps_bqt') if 0 else on(t,0,.75,0,'mlemb');[a('ve_chr',3.25+.86*math.sin(r),5.0+.86*math.cos(r),yaw=math.degrees(r)+180,t=GO) for r in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)];k=a('ve_com',3.4,3.72,t='#f6e3b8');on(k,0,.88,0,'gr_tea');w(11,0,3.4,2.05,'ve_mir');c(11,3.25,5.0,'ve_ch2');[w(11,3,z,1.95,'ve_sco') for z in(4.2,5.8)]
a('ps_ort',2.0,-2.55);c(12,2.6,2.75,'ps_lan');c(12,2.55,-1.4,'ps_lan');w(12,1,-.4,1.8,'a_pitcher')
a('ps_tub',4.17,-4.65,yaw=E);a('ps_van',2.25,-6.18);w(13,0,2.0 if 0 else 2.2,1.85,'ps_mir') if 0 else None;a('ps_toi',1.93,-4.75,yaw=W);a('bmat',3.4,-4.65,yaw=90);w(13,3,-5.9,1.3,'towbar');c(13,3.1,-4.8,'ps_cei')
# ---- the top floor
H.y=V
a('gr_rec',0,6.05,yaw=D,t=GN);a('bs_bks',-1.22,-.95,yaw=W);a('bs_bks',-1.22,.45,yaw=W);a('medch',1.2,-1.4,yaw=E);w(14,3,-1.4,1.55,'a_wheat');a('rugpr5',0,.6,yaw=90);a('ve_arm',0,-5.85,t=BL);a('ps_gue',.75,-6.0);[c(14,0,z,'ps_cei') for z in(4.2,.2,-3.9)]
a('ve_bed',-3.50,4.40,yaw=W,t=CR);[on(a('ps_nst',-4.35,4.40+s*1.22,yaw=W),0,.70,0,'ps_tbl') for s in(-1,1)];a('ve_com',-1.93,1.90,yaw=E,t='#bcd4ea');w(15,3,1.90,1.60,'ps_mir');a('ve_arm',-2.05,5.95,yaw=-145,t=BL);a('rugpg2',-2.7,4.4,yaw=90);c(15,-3.1,3.6,'ps_cei')
a('ps_war',-1.98,.28,yaw=E);a('rackd',-3.75,-.60) ;a('shoer',-4.42,.68,yaw=W);a('ps_ott',-3.2,.25);c(16,-3.1,.1,'ps_cei')
a('ps_tub',-3.68,-2.68);a('ps_van',-3.98,-1.34,yaw=D);w(17,2,-3.98,1.75,'ps_mir') if 0 else None;a('ps_toi',-3.08,-1.36,yaw=D);a('bmat',-3.0,-2.05);w(17,3,-1.45,1.3,'towbar') if 0 else None;c(17,-3.1,-2.0,'ps_cei')
a('medbd',-3.48,-4.85,yaw=W);on(a('mednt',-4.34,-6.12,yaw=W),0,.68,0,'ps_tbl');a('gr_chs',-1.92,-5.6,yaw=E);a('rugpg2',-2.7,-4.85,yaw=90);a('ps_dsk' if 0 else 'ps_hat',-1.95,-6.2) if 0 else None;c(18,-3.1,-4.8,'ps_cei');w(18,3,-5.6,1.65,'gr_mir')
a('ps_irn',4.03,4.55) if 0 else a('medbd',3.48,5.05,yaw=E,t=None);on(a('mednt',4.34,3.75,yaw=E),0,.68,0,'ps_tbl');a('ps_dsk',2.45,3.76);a('ps_gil',2.45,4.45,yaw=D) if 0 else None;c(19,3.1,5.0,'ps_cei')
c(20,2.6,2.75,'ps_cei');c(20,2.5,-1.4,'ps_cei');a('mamph',1.95,-2.6);w(20,1,-.4,1.6,'mtaps')
a('shower',4.05,-3.80);a('psink',2.3,-6.2);w(21,0,2.3,1.6,'mtmir');a('ps_toi',1.93,-4.75,yaw=W);a('bmat',3.2,-4.6);c(21,3.1,-4.9,'ps_cei');w(21,3,-5.4,1.3,'towbar')
H.y=U;a('potcl',-1.35,7.2,y=0) if 0 else None
H.y=0
H.doors(('drwtwo','#26443a'),('drgla','#5b3620'),('drpar',None),extra={(7,23):('drgla','#5b3620'),(0,3):('drwfou','#6b4a30'),(0,1):('drwfou','#6b4a30'),(0,2):('drwfou','#6b4a30'),(0,4):('drwfou','#6b4a30'),(5,6):('drwfou','#6b4a30')})
WD=['w_floor2',None]
H.floor(hall='brstn' if 0 else 'limest',boat='limest',stair='limest',gbath=['marbt',None],mech='concr',studio='terra',laund='check',port='terraz',salon='terrazd',lib='herrw' if 0 else 'versail',kit='check',dining='terraz',stairn='terraz',nbath='verde' if 0 else 'marbt',hallt='versail',main='versail',dress='versail',mbath='marbt',two='w_floor2',three='w_floor2',stairt='versail',tbath='marbt',quay='limest',court='limest',balc='stonef')
P=lambda r,t:H.paint(r,['plast',t])
P('hall stair','#e6dfd2');P('boat laund mech','#efece6');P('studio','#c9b9a3');P('port','#e3cfa4');H.paint('salon',['wdamask',None]);P('lib','#5c6f60');P('kit','#cfe0e6');P('dining','#a4523f');P('stairn stairt','#e6dfd2');P('hallt','#c3c9bd');P('main','#b7c4cb');P('dress','#d8bfb2');P('two','#c3c9bd');P('three','#e8b9a8');H.paint('gbath nbath mbath tbath',['stonef',None])
H.ceil('hall boat gbath mech studio stair laund port salon lib kit dining stairn nbath hallt main dress mbath two three stairt tbath',['plast','#f7f6f3'])
H.S['ext.0']=['plast','#d98f72'];H.S['ext.1']=['plast','#dba184'];H.S['ext.2']=['rtile','#c47a52'];H.S['ext.3']=['limest','#e6e0d4'];H.S['ext.4']=['stonef','#f4f0e6']
H.save()
