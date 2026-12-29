"""Furnishes the turf farmhouse -> site/start_torf.json"""
from startlib import *
import json as _j,numpy as np
H=House('torf');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U=M.U
SZ={e['id']:e['s'] for e in _j.load(open('site/catalog.json'))}
BG,RD,YL,BL,CR='#8ba3a6','#a8483a','#d8b465','#6f8fa8','#efe6d0';d2=lambda i:SZ[i][2]/2;top=lambda:len(H.L)
# --- the entrance: boots, a rain jacket, pullovers
r=I['hall'];a('dmat',-.4,2.55);a('ec_wel',-1.6+d2('ec_wel')+.01,.30,yaw=W);w(r,3,.32,1.42,'lh_peg');a('umbst',.55,.12) if 0 else None;a('ct_chr' if 'ct_chr' in SZ else 'vn_caf',.50,2.55,yaw=E);c(r,-.4,1.35,'tf_lmp')
# --- the front parlor
r=I['parl'];a('tf_set',-4.3,-2.38+d2('tf_set')+.01,t=BG);w(r,0,-4.30,1.62,'a_shore');t=a('vn_cof',-4.3,-.85);on(t,0,.545,0,'tf_ask');a('rugrb',-4.3,-.75,t=None);a('piano',-2.6-d2('piano')-.02,-.95,yaw=E);a('pstool',-3.62,-.95);w(r,1,-1.45,1.45,'tf_sgs');a('tu_arm' if 'tu_arm' in SZ else 'lh_arm',-5.42,.22,yaw=62);a('spinw',-3.15,2.30,yaw=-150);a('st_yrn',-3.75,2.72);t=a('tu_nst',-5.72,2.62,yaw=W);on(t,0,.66,0,'gr_lam');c(r,-4.3,.6,'tf_lmp')
# --- the guest room and its bathroom
r=I['guest'];a('tf_bed',-10.3+d2('tf_bed')+.02,.55,yaw=W,t=BG);n=a('lh_nst',-10.06,-.48,yaw=W);on(n,0,.60,0,'gr_lam');a('tu_war',-10.3+d2('tu_war')+.01,2.30,yaw=W,t=None);a('ct_rugl',-7.9 if 0 else -8.45,2.15,t=None) if 0 else None;a('tf_chs',-8.65,3.0-d2('tf_chs')-.03,yaw=D,t=RD);w(r,3,-.40,1.50,'a_winter') if SZ['a_winter'][0]<.7 else None;c(r,-8.65,.9,'bs_cei')
r=I['gbath'];a('shower',-10.3+SZ['shower'][0]/2+.02,-3.6+d2('shower')+.02);a('lh_toi',-8.55,-3.6+d2('lh_toi')+.01);a('lh_van',-7.0-d2('lh_van')-.01,-2.62,yaw=E);w(r,3,-2.62,1.62,'du_mir');w(r,1,-2.02,1.35,'hooks');c(r,-8.6,-2.4,'flush')
# --- the dining room, the larder behind it
r=I['dining'];t=a('lh_tab',3.62,1.02,yaw=90);on(t,.35,.76,0,'tf_brd');on(t,-.35,.76,.05,'tf_ask',30);[a('lh_din',3.62+s*.66,1.02+q,yaw=E if s>0 else W) for s in(-1,1) for q in(-.45,.45)];a('lh_din',3.62,2.18,yaw=D);a('tf_cup',5.2-d2('tf_cup')-.01,-.90,yaw=E,t=BG);w(r,1,-.55,1.50,'hu_shl');w(r,0,2.42,1.55,'a_calmse');c(r,3.62,1.02,'tf_lmp')
r=I['larder'];a('da_prs',5.2-d2('da_prs')-.01,-4.70,yaw=E);a('da_prs',5.2-d2('da_prs')-.01,-3.30,yaw=E);a('tf_sky',2.20,-5.02);a('gr_chn',2.08,-4.42);a('hu_chn',2.06,-3.98);a('pshelf',1.8+d2('pshelf')+.01,-2.98,yaw=W);a('ct_crat',4.70 if 0 else 2.30,-1.72-SZ['ct_crat'][2]/2-.01,yaw=D);c(r,3.5,-3.6,'flush')
# --- the passage through the turf, the small bathroom
r=I['corr'];c(r,-.4,-1.6,'bs_cei');c(r,-.4,-4.4,'bs_cei');w(r,3,-.98,1.55,'lh_sco');w(r,1,-3.35,1.55,'lh_sco')
r=I['wc'];a('lh_toi',1.24,-3.5+d2('lh_toi')+.01);a('psink' if 'psink' in SZ else 'lh_van',1.30,-1.6-SZ['psink'][2]/2-.01,yaw=D);w(r,2,1.30,1.60,'ky_mir') if 0 else None;c(r,1.07,-2.5,'flush')
# --- the living hall: where everything happened
r=I['living'];a('pbell',-4.38+.46,-7.75,yaw=W);H.L[-1].append(1);a('firwd' if 0 else 'ct_wood',-4.10,-7.10,yaw=W);a('lh_sof',-2.62,-5.6-d2('lh_sof')-.03,yaw=D);a('lh_arm',-1.60,-7.72,yaw=-70,t='#8a9a8e');t=a('vn_cof',-2.72,-7.45);on(t,0,.545,0,'chess') if SZ['chess'][0]<.6 else None;a('rugrb',-2.75,-7.45,t=None);a('tu_bks',-4.38+d2('tu_bks')+.01,-6.22,yaw=W);n=a('lh_nst',-1.38,-5.6-d2('lh_nst')-.02,yaw=D);on(n,0,.60,0,'gr_lam');a('ct_bnch',-2.45,-10.2+d2('ct_bnch')+.01,t=BG)
a('tf_lom',1.80-d2('tf_lom')-.12,-7.62,yaw=E);a('spinw' if 0 else 'st_yrn',1.42,-6.42);a('pstool',.92,-7.62) ;a('wd_dsk' if 0 else 'tf_chs',1.02,-10.2+d2('tf_chs')+.01,t=YL);w(r,2,.72,1.45,'tf_sgs');w(r,0,-3.98,1.52,'a_ferry');w(r,2,-4.0 if 0 else -2.62,1.62,'a_marsei');c(r,-2.7,-7.4,'bs_cei');c(r,.5,-7.4,'bs_cei');c(r,.3,-9.6,'bs_cei')
# --- the kitchen
r=I['kitchen'];x=9.5;a('lh_rge',2.8+d2('lh_rge')+.01,-7.9,yaw=W,t=CR);w(r,1,-7.9,1.985,'tu_hod');a('lh_frg',x-d2('lh_frg')-.01,-9.74,yaw=E);a('tu_bas',x-.33,-8.88,yaw=E,t=BG);on(top(),0,.90,0,'bread');a('tu_snk',x-.31,-7.845,yaw=E);a('tu_bs2',x-.33,-6.81,yaw=E,t=BG);a('tu_bas',x-.33,-6.00,yaw=E,t=BG);on(top(),0,.90,0,'tf_ask',-20)
a('lh_dre',5.05,-10.2+d2('lh_dre')+.01,t=None);a('tf_cup',6.55,-10.2+d2('tf_cup')+.01,t=RD);w(r,0,7.75,1.50,'hu_shl') if 0 else None;t=a('af_tab',6.05,-7.72);on(t,-.45,.76,0,'tf_brd');on(t,.40,.76,.05,'flrose' if 0 else 'ct_jarf');[a('af_bnc',6.05,-7.72+s*.70) for s in(-1,1)];a('gr_box',5.6 if 0 else 3.02,-6.3) if 0 else None;w(r,2,6.05,1.55,'a_oyster');c(r,6.05,-7.72,'tf_lmp');c(r,8.3,-8.0,'bs_cei');c(r,3.9,-9.5,'bs_cei')
# --- the main bedroom, its dressing room and bathroom
r=I['main'];a('tf_bed',-7.35,-10.2+d2('tf_bed')+.03,t=BG);n1=a('lh_nst',-8.42,-9.96);n2=a('lh_nst',-6.28,-9.96);on(n1,0,.60,0,'gr_lam');on(n2,0,.60,0,'books2');a('rugrg',-7.35,-7.10,t=None);a('tf_chs',-7.35,-7.78,t=RD);a('lh_arm',-9.62,-6.55,yaw=48,t='#c9b48c');a('lh_drw',-7.10,-5.6-d2('lh_drw')-.02,yaw=D);w(r,2,-7.10,1.50,'ky_mir');w(r,3,-7.25,1.50,'a_moon') if 0 else w(r,3,-6.90,1.45,'a_moon');c(r,-7.35,-7.6,'bs_cei');c(r,-5.2,-7.0,'bs_cei')
r=I['dress'];a('tu_war',-10.3+d2('tu_war')+.01,-4.60,yaw=W);a('tu_war',-8.35,-3.72-d2('tu_war')-.01,yaw=D);a('shoer',-7.0-SZ['shoer'][2]/2-.01,-4.6,yaw=E);c(r,-8.6,-4.8,'flush')
r=I['mbath'];a('lh_tub',-5.0,-2.5-d2('lh_tub')-.02,yaw=D);a('lh_toi',-2.6-d2('lh_toi')-.01,-4.95,yaw=E);a('lh_van',-2.6-d2('lh_van')-.01,-3.90,yaw=E);w(r,3,-3.90,1.62,'du_mir');a('bmat',-4.75,-3.72);w(r,1,-4.45,1.35,'hooks');a('hamper',-3.25,-2.78,yaw=D);c(r,-4.3,-4.2,'flush')
# --- the forge and craft room
r=I['craft'];a('tf_frg',6.2+SZ['tf_frg'][0]/2+.03,-1.2+d2('tf_frg')+.02);H.L[-1].append(1);a('tf_anv',7.35,.75,yaw=25);a('ws_ben',9.5-d2('ws_ben')-.02,1.55,yaw=E);w(r,1,.72,1.16,'tf_tls');a('wl_buc',6.52,1.80);a('ws_ext',9.33,-.42,yaw=E);a('barro' if 0 else 'st_lom' if 0 else 'ct_crat',6.62,2.72,yaw=D) if 0 else None;c(r,7.85,1.3,'tf_lmp');w(r,3,.10,1.45,'lh_sco')
# --- warm water from the ground, the laundry
r=I['mech'];a('tf_hex',6.2+d2('tf_hex')+.01,-2.42,yaw=W);w(r,2,7.32,1.40,'epanl');a('steelsh',9.5-SZ['steelsh'][2]/2-.01 if 0 else 7.45,-3.48+SZ['steelsh'][2]/2+.01) if SZ['steelsh'][0]<1.3 else None;c(r,7.9,-2.4,'flush')
r=I['laun'];q=a('washer',6.2+d2('washer')+.03,-5.12,yaw=W);a('dryer',6.2+d2('dryer')+.03,-4.46,yaw=W);on(q,0,.85,0,'deterg');a('usink',7.55,-3.6-d2('usink')-.01,yaw=D);a('hamper',7.15,-5.22);a('ironb',9.22,-4.55,yaw=90);c(r,7.9,-4.5,'flush')
# --- under the grass roof: the loft
H.y=U
r=I['land'];a('tf_chm',3.34,-7.9);a('tf_chs',.95,-5.6-d2('tf_chs')-.03,yaw=D,t=BG);a('booktall' if 0 else 'gr_box',2.9,-5.9) if 0 else None;a('ct_rug',.55,-7.4,t=None);a('da_rok',-.02 if 0 else .15,-6.75,yaw=130,t=BG);c(r,1.0,-7.9,'bs_cei');c(r,2.6,-7.9,'bs_cei') if 0 else None
r=I['read'];a('ct_bnch',-1.5,-10.2+d2('ct_bnch')+.01,t=BG);w(r,1,-9.62,1.35,'tf_sgs') if 0 else None;n=a('lh_nst',-.64,-9.94);on(n,0,.60,0,'gr_lam');c(r,-1.5,-8.6,'bs_cei');a('ct_rug',-1.5,-9.0,t=None)
r=I['two'];z0,z1=-10.2+SZ['tf_lo1'][0]/2+.03,-5.6-SZ['tf_lo1'][0]/2-.03;K=[BG,'#c98f7a','#d9c28a','#9fb39b','#8f9cb5','#c9b1a0']
for k,x_ in enumerate((-9.18,-6.72,-4.62)):a('tf_lo1',x_,z0,yaw=W,t=K[k]);a('tf_lo1',x_,z1,yaw=W,t=K[k+3])
for x_ in(-7.95,):
    for z_,y_ in((-9.96,N),(-5.84,D)):n=a('lh_nst',x_,z_,yaw=y_);on(n,0,.60,0,'gr_lam')
a('wd_dsk',-10.3+d2('wd_dsk')+.02,-7.9,yaw=W);a('lh_din',-9.42,-7.9,yaw=E);a('ruglr',-7.2,-7.9,t=None);a('tf_chm',-4.75,-7.9);a('globew',-3.05,-7.35) if 0 else None;c(r,-8.6,-7.9,'bs_cei');c(r,-6.0,-7.9,'bs_cei');c(r,-3.6,-7.9,'bs_cei')
r=I['three'];a('tf_lo1',6.1,z1,yaw=W,t='#c98f7a');a('tf_lo1',6.1,z0,yaw=W,t='#c98f7a');n=a('lh_nst',4.72,-5.84,yaw=D);on(n,0,.60,0,'gr_lam');n=a('lh_nst',4.72,-9.96);on(n,0,.60,0,'books2');a('lh_drw',8.35,-5.6-d2('lh_drw')-.04,yaw=D);a('dollh',8.40,-10.2+d2('dollh')+.10) if 'dollh' in SZ else None;a('tu_dsk' if 0 else 'cdesk',9.5-d2('cdesk')-.02,-7.9,yaw=E);a('lh_din',8.42,-7.9,yaw=W);a('rugrb',6.4,-7.9,t=None);c(r,5.6,-7.9,'bs_cei');c(r,8.0,-7.9,'bs_cei')
r=I['ubath'];a('lh_tub',-1.62,-5.6-d2('lh_tub')-.05,yaw=D);a('lh_toi',-2.6+d2('lh_toi')+.01,-6.84,yaw=W);a('psink',-.4-SZ['psink'][2]/2-.01,-6.72,yaw=E);w(r,3,-6.72,1.45,'ky_mir') if SZ['ky_mir'][1]<.9 else None;c(r,-1.5,-6.9,'flush')
H.y=0
# --- outside
a('dmat',-.4,3.50);a('dmat',-.1,-10.72)
H.doors(('drwlit',RD),('drwlit',BG),('drwbrd','=#b7c0b3'),extra={(13,24):('drwbrd',RD),(0,6):('drwbrd',BG),(13,14):('drwbrd','#c2a078'),(14,15):('drwbrd','#c2a078')})
H.floor(hall='flagt',parl='widep',guest='widep',gbath='hexa',dining='widep',larder='flagt',corr='flagt',wc='hexa',living='widep',kitchen='widep',main='widep',dress='widep',mbath='hexa',craft='cobble',mech='concr',laun='flagt',land='widep',read='widep',two='widep',three='widep',ubath='hexa',pa='flagt',pb='flagt',pc='flagt',porch='flagt',terr='flagt')
P=lambda q,f,t:H.paint(q,[f,t])
P('hall','shiplap','#e7dcc4');P('parl','shiplap','#a9bdba');P('guest','shiplap','#e9dfc8');P('gbath','beadb','#dfe7e6');P('dining','shiplap','#c98f6a');P('larder','fstone','#ddd8cc');P('corr','sodhb','#a79f90');P('wc','beadb','#e6ebe2');P('living','shiplap','#e0cfb2');P('kitchen','shiplap','#f0e8d6');P('main','shiplap','#c3cdca');P('dress','beadb','#eee4d0');P('mbath','beadb','#d9e3e4');P('craft','shiplap','#b8a084');P('mech laun','shiplap','#e4dccb')
P('land read two','shiplap','#e6d5b6');P('three','shiplap','#e4c3b0');P('ubath','beadb','#eae6da');P('pa pb pc','sodst','#b0a898')
H.ceil('hall parl guest dining larder living kitchen main dress land read two three pa pb pc corr craft mech laun',['shiplap','#ead6b2']);H.ceil('gbath wc mbath ubath',['beadb','#f6f2e8'])
H.S['ext.0']=['shiplap','#f1ebdd'];H.S['ext.1']=['shiplap','#8f3f2e'];H.S['ext.3']=['sodhb','#ffffff'];H.S['ext.4']=['paint','#fbf9f2']
H.save()
