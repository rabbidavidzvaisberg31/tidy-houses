"""Furnishes the pointed row houses of the far north -> site/start_svalb.json"""
from startlib import *
import json as _j,numpy as np
H=House('svalb');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U,V=M.U,M.V
SZ={e['id']:e['s'] for e in _j.load(open('site/catalog.json'))}
BL,GR,OC,RD,SL='#34506b','#4f6b5c','#c08a3a','#7a2f2c','#8f9a9c';d2=lambda i:SZ[i][2]/2;top=lambda:len(H.L);A0,A1,B0,B1,C0,C1=M.A0,M.A1,M.B0,M.B1,M.C0,M.C1
# --- the boot room: shoes come off here
r=I['vest'];a('dmat',0,3.82);a('ar_bot',B1-d2('ar_bot')-.02,3.36,yaw=E);w(r,0,1.62,1.74,'ar_prk');w(r,1,3.42,1.62,'ar_mit');c(r,.80,3.4,'bs_cei')
# --- the guest bathroom beside it
r=I['wc'];a('toilet',-1.44,4.2-d2('toilet')-.01,yaw=D);a('psink',B0+d2('psink')+.01,3.80,yaw=W);w(r,1,3.80,1.55,'ky_mir') if 0 else None;c(r,-1.9,3.4,'bs_cei')
# --- the stair hall
r=I['hall'];a('af_skr',B0+d2('af_skr')+.02,-1.75,yaw=W);a('ruglr',.35,.15,yaw=90,t=None) if 0 else a('rugrg',.05,-.75,t=None);t=a('vn_cof',2.02,.02) if 0 else None;a('af_bnc',B1-d2('af_bnc')-.02,-.10,yaw=E);w(r,3,-.10,1.55,'a_moon');w(r,1,.45,1.42,'ar_hlm');a('ct_wood' if 0 else 'lo_ski',-2.0,-4.2+d2('lo_ski')+.05) if 0 else None;c(r,-.2,1.2,'ar_lmp') if 0 else c(r,-.2,1.2,'bh_cei');c(r,-.2,-1.6,'bh_cei')
# --- the living room: a stove that never goes out, wool, a big rug
r=I['living'];a('ar_stv',-7.40,-.36,yaw=30);H.L[-1].append(1);a('firwd',-4.72,-.9+d2('firwd')+.02);a('ar_sof',A1-d2('ar_sof')-.05,-.0+.22,yaw=E,t=SL) if 0 else a('ar_sof',-5.40,3.62,yaw=D,t=SL);a('ar_arm',-7.10,2.55,yaw=112,t=GR);a('ar_arm',-3.50,2.95,yaw=-108,t=OC) if 0 else None;t=a('cofw',-5.45,2.35,yaw=90);on(t,.05,.39,0,'af_coc');a('ar_rug',-5.45,2.20);a('bh_flr',-3.98,3.88) ;a('ar_bks',A1-d2('ar_bks')-.01,-.38,yaw=E);a('ar_bk2',A1-d2('ar_bk2')-.01,.62,yaw=E);a('ar_arm',-4.40,.98,yaw=-60,t=BL);w(r,1,.78,1.60,'a_hayst') ;c(r,-5.4,1.6,'ar_lmp',t='#2f4f68')
# --- the study: books for the dark months
r=I['lib']
for z,k in((-3.68,'ar_bk2'),(-2.69,'ar_bks'),(-1.70,'ar_bk2')):a(k,A1-d2(k)-.01,z,yaw=E)
a('booktall',-3.62,-4.2+d2('booktall')+.01) if 0 else None
[a(k,x,-1.02-d2(k)-.01,yaw=D) for x,k in((-4.90,'ar_bks'),)];t=a('af_tab',-5.40,-3.40) if 0 else a('cdesk',-6.90,-4.2+SZ['cdesk'][2]/2+.01);a('ar_chr',-6.90,-3.02,yaw=D,t=GR);a('ar_arm',-4.62,-3.05,yaw=-20,t=SL);a('ruglr',-5.05,-2.75,yaw=0,t=None) if 0 else a('ct_rug',-5.55,-2.35,yaw=90,t=None);a('bh_flr',-3.78,-3.80) if 0 else None;c(r,-5.3,-2.6,'ar_lmp',t='#3a3d42')
# --- kitchen and dining room
r=I['kitchen'];x=C1;a('fridge',x-d2('fridge')-.01,-.41,yaw=E);a('kdish',x-.33,.36,yaw=E);a('ksink',x-.325,1.12,yaw=E);a('kdraw2',x-.325,2.03,yaw=E);a('krange',x-.35,2.87,yaw=E);a('kbase',x-.325,3.56,yaw=E);on(top(),0,.90,0,'bread');w(r,3,2.87,2.085,'khood') ;w(r,3,3.60,1.80,'kup')
t=a('ar_tab',4.72,2.55,yaw=90);on(t,.35,.748,0,'tf_brd');on(t,-.42,.748,.02,'fruitb') if 'fruitb' in SZ else None;[a('ar_chr',4.72+s*.70,2.55+q,yaw=E if s>0 else W,t=k) for s,k in((-1,BL),(1,SL)) for q in(-.45,.45)];a('ar_grw',4.15,-.9+d2('ar_grw')+.01);c(r,4.72,2.55,'ar_lmp',t='#c23a2e');c(r,6.2,.6,'bs_cei');a('ct_rug',6.65,1.55,yaw=90,t=None) if 0 else None
# --- where the town's heat, water and power come in
r=I['mech'];a('ar_hex',C0+d2('ar_hex')+.01,-3.20,yaw=W);a('ar_hrv',5.20-d2('ar_hrv')-.04,-3.45,yaw=E);w(r,3,-2.35,1.45,'epanl');a('steelsh',4.25,-1.02-d2('steelsh')-.01,yaw=D);c(r,4.0,-2.5,'flush')
# --- laundry, and a place to dry what the snow has soaked
r=I['laun'];q=a('washer',C1-.33,-1.42,yaw=E);a('dryer',C1-.33,-2.06,yaw=E);on(q,0,.85,0,'deterg');a('usink',C1-d2('usink')-.01,-3.62,yaw=E);a('af_dry',5.32+d2('af_dry')+.02,-2.55,yaw=W);a('dmat',6.0,-3.90);c(r,6.6,-2.6,'flush')
H.y=U
# --- the main bedroom
r=I['main'];a('ar_flu',-7.40,-.36);a('ar_bed',A0+d2('ar_bed')+.02,1.22,yaw=W,t='#a9bccb');n1=a('vn_nst',A0+.24,.08,yaw=W);n2=a('vn_nst',A0+.24,2.36,yaw=W);on(n1,0,.678,0,'sv_cnd') if 0 else None;on(n1,0,.678,0,'vn_tb2');on(n2,0,.678,0,'books2');a('rugw',-5.35,1.35,yaw=90,t=None);a('ar_arm',-3.52,3.20,yaw=-140,t=GR);a('lh_drw',A1-d2('lh_drw')-.02,.05,yaw=E);c(r,-5.36,1.65,'ar_lmp');w(r,3,.05,1.50,'du_mir') if SZ['du_mir'][1]<1 else None
r=I['dress'];a('closet',-5.42-d2('closet')-.01,-2.55,yaw=E);a('closet',-6.70,-4.2+d2('closet')+.01) if 0 else a('lh_drw',-6.85,-4.2+d2('lh_drw')+.01);a('shoer',A0+SZ['shoer'][2]/2+.01,-1.62,yaw=W);c(r,-6.6,-2.6,'flush')
r=I['mbath'];a('shower',-5.30+SZ['shower'][0]/2+.02,-4.2+d2('shower')+.02);a('vn_tu2',A1-d2('vn_tu2')-.02,-3.27,yaw=E);a('toilet',A1-d2('toilet')-.01,-1.75,yaw=E);a('vanity',-5.30+d2('vanity')+.01,-2.35,yaw=W);w(r,1,-2.35,1.60,'ky_mir');a('bmat',-4.05,-3.05,yaw=90);c(r,-4.0,-2.4,'flush')
# --- upstairs hall
r=I['land'];[a(k,B0+d2(k)+.01,z,yaw=W) for z,k in((-1.95,'ar_bks'),(-.95,'ar_bk2'),(.05,'ar_bks'))];a('ar_arm',1.95,-.05,yaw=-60,t=RD);a('bh_flr',2.38,.95);w(r,3,.40,1.55,'a_stars');a('ct_rug',-1.45,.9,yaw=90,t=None);c(r,-1.45,.2,'bs_cei');c(r,1.6,.2,'bs_cei');c(r,0,-2.75,'bs_cei')
r=I['ubath'];a('vn_tu2',B1-d2('vn_tu2')-.02,3.28,yaw=E) if 0 else a('shower',B1-SZ['shower'][0]/2-.02,4.2-d2('shower')-.02,yaw=D);a('vn_tu2',B0+d2('vn_tu2')+.02,3.28,yaw=W);a('toilet',-1.35 if 0 else -.95,2.42+d2('toilet')+.01);a('vanity',-.02,2.42+d2('vanity')+.01);w(r,0,-.02,1.62,'ky_mir');a('bmat',-1.10,3.62);c(r,.2,3.4,'flush')
# --- the front bedroom, for two children
r=I['two'];[a('ar_be1',x,.06+d2('ar_be1')+.03,t=k) for x,k in((4.55,'#c9d3c4'),(6.75,'#d8b9a8'))];n=a('vn_nst',5.65,.30);on(n,0,.678,0,'vn_tb2');a('ar_rug',5.35,3.15) if 0 else a('ruglr',5.45,3.02,t=None);a('cdesk',C0+SZ['cdesk'][2]/2+.01,3.45,yaw=W);a('ar_chr',4.05,3.45,yaw=W+180,t=BL);a('dollh',C1-d2('dollh')-.02,3.45,yaw=E) if SZ['dollh'][1]<1.3 else None;c(r,5.36,2.4,'ar_lmp',t='#d9a62e')
# --- the back bedroom
r=I['three'];a('ar_bed',5.55,-.06-d2('ar_bed')-.03,yaw=D,t='#d8b9a8');n=a('vn_nst',4.42,-.30,yaw=D);on(n,0,.678,0,'vn_tb2');a('wardr',C0+d2('wardr')+.01,-3.45,yaw=W);w(r,1,-2.25,1.50,'a_winter');a('ar_arm',7.05,-3.30,yaw=-35 if 0 else -45,t=OC);a('rugr',5.55,-2.95,t='#c9b48c');c(r,5.36,-2.1,'ar_lmp',t='#2f4f68')
# --- the lookout at the top
H.y=V
r=I['loft'];a('ar_dab',0,3.15,yaw=0);a('ar_rug',0,2.25) if SZ['ar_rug'][0]<3 else None;t=a('og_tel',0,-3.30,yaw=180) ;a('ct_rug',0,-3.1,yaw=90,t=None);c(r,0,2.3,'dm_pap') if 0 else c(r,0,2.3,'bs_cei');c(r,0,-3.0,'bs_cei')
H.y=0
# --- outside
a('dmat',0,4.72);a('ar_bot',-1.0,5.0,yaw=W) if 0 else None;a('dmat',6.02,-4.78);a('af_bnc',7.18,-5.42,yaw=E)
H.doors(('drwfou','=#8f2f28'),('drfla','#eef1f2'),('drwfou','=#eceee9'),extra={(7,17):('drwfou','=#8f2f28')})
H.floor(living='widep',lib='widep',vest='slate',hall='widep',wc='hexa',kitchen='widep',mech='concr',laun='slate',main='widep',dress='widep',mbath='hexa',land='widep',ubath='hexa',two='widep',three='widep',loft='widep',porch='silverd',terr='silverd')
P=lambda r,t:H.paint(r,['paint',t]);SH=lambda r,t:H.paint(r,['shiplap',t])
SH('living','#eceae2');SH('lib','#4d6472');SH('vest','#c9d2d0');P('hall land','#efece3');H.paint('wc',['beadb','#dfe6e4']);SH('kitchen','#f2f1ec');P('mech laun','#eceeec');SH('main','#cfd8dc');SH('dress','#eceae2');H.paint('mbath ubath',['beadb','#eef1f0']);SH('two','#dfe5d6');SH('three','#ead9cc');SH('loft','#e8d6b8')
H.ceil('living lib vest hall wc kitchen mech laun dress mbath land ubath',['shiplap','#f6f5f1']);H.ceil('main two three loft',['shiplap','#ecdcc0'])
H.S['ext.0']=['shiplap','#b9764a'];H.S['ext.1']=['shiplap','#d3a24c'];H.S['ext.3']=['shiplap','#5f7f86'];H.S['ext.2']=['tinrf','#3d4043'];H.S['ext.4']=['paint','#f3f1ea']
H.save()
