"""Furnishes the dacha -> site/start_dacha.json"""
from startlib import *
import json as _j,numpy as np
H=House('dacha');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U=M.U
SZ={e['id']:e['s'] for e in _j.load(open('site/catalog.json'))}
GR,YL,BL,RD,WH='#8fb0a4','#d9b45a','#7f97b5','#c8644e','#ffffff';d2=lambda i:SZ[i][2]/2
top=lambda:len(H.L)
# --- the big room: the tiled stove, the carved buffet, a settee for the evenings
r=I['living'];a('da_stv',-2.18,-1.3+d2('da_stv')+.01);H.L[-1].append(1);a('da_buf',-1.42-d2('da_buf')-.01,.45,yaw=E);a('da_sof',-4.30,-1.3+d2('da_sof')+.03);w(r,0,-4.30,1.78,'a_orchrd');a('rugrb',-3.85,.75,t=None);t=a('vn_cof',-4.25,.45);on(t,0,.545,0,'gr_tea');a('vn_arm',-5.05,1.15,yaw=118);a('vn_arm',-2.95,1.75,yaw=-140);v=a('tu_nst',-5.22,2.62,yaw=W);on(v,0,.66,0,'vgram');t=a('vn_cof',-2.02,2.58);on(t,0,.545,0,'flrose');c(r,-3.6,.95,'da_lam');w(r,1,-.55,1.60,'a_boating')
# --- the stair hall
r=I['hall'];a('dmat',-.55,2.55);a('da_vlk',-1.3+d2('da_vlk')+.01,-.35,yaw=W);w(r,1,-.55,1.62,'tu_hal');a('vn_caf',-1.02,.62,yaw=W);a('umbst',-1.12,-1.45);w(r,1,-1.85,1.55,'a_lgeorg');c(r,-.40,1.8,'bs_cei');c(r,-.40,-1.6,'bs_cei');a('ct_rug',-.45,.25,yaw=90,t=None)
# --- the summer kitchen
r=I['kitchen'];x=5.6;a('lh_rge',2.72,-1.0+d2('lh_rge')+.01,t='#efe6d0');w(r,0,2.72,2.085,'tu_hod');a('tu_bas',x-.33,-.55,yaw=E,t=GR);on(top(),0,.90,0,'bread');a('tu_snk',x-.31,.50,yaw=E);a('ct_drw',x-.31,1.36,yaw=E,t=GR);a('tu_bs2',x-.33,2.00,yaw=E,t=GR);on(top(),0,.90,0,'da_bas');a('tu_frg',1.42+.36,.55,yaw=W)
t=a('tu_gat',3.45,1.55);[a('vn_caf',3.45+q,1.55+s*.66,yaw=N if s<0 else D) for s,q in((-1,-.3),(-1,.3),(1,0))];on(t,0,.74,0,'da_msh');c(r,3.45,1.45,'ct_enam');w(r,0,1.72,1.55,'da_dry') if 0 else None;c(r,2.6,.2,'bs_cei') if 0 else None;w(r,1,-.35,1.55,'a_teapot')
# --- study
r=I['lib'];a('tu_bks',-2.35,-4.2+d2('tu_bks')+.01);a('tu_bks',-4.95,-1.42-d2('tu_bks')-.01,yaw=D);a('tu_bks',-3.72,-1.42-d2('tu_bks')-.01,yaw=D);t=a('tu_dsk',-3.62,-3.78);a('vn_caf',-3.62,-3.14,yaw=D);a('da_rok',-5.0,-3.55,yaw=60,t=GR);a('ct_rugl',-3.6,-2.75,t=None);c(r,-3.6,-2.75,'bs_cei');w(r,3,-2.02,1.60,'a_vethe')
# --- guest bathroom, pantry
r=I['wc'];a('lh_toi',2.48,-4.2+d2('lh_toi')+.01);a('da_wsh',3.0-d2('da_wsh')-.01,-2.15,yaw=E);c(r,2.2,-2.6,'bs_cei');w(r,1,-1.90,1.35,'hooks')
r=I['pantry'];a('da_prs',4.35,-4.2+d2('da_prs')+.01);a('pshelf',3.12+d2('pshelf')+.01,-2.75,yaw=W);a('da_csk',5.22,-3.85);a('ct_crat',5.30,-1.55,yaw=E) if SZ['ct_crat'][0]<.8 else None;w(r,3,-1.65,1.80,'da_dry') if SZ['da_dry'][0]<.9 else None;c(r,4.3,-2.4,'bs_cei')
# --- the glazed veranda: lunch that lasts all afternoon
r=I['ver'];t=a('da_tab',-1.72,4.52);on(t,-.20,.75,-.15,'da_sam');on(t,.27,.75,.27,'da_bas',150);on(t,-.34,.75,.30,'gr_tea') if 0 else None;[a('vn_caf',-1.72+.93*np.sin(q),4.52+.93*np.cos(q),yaw=float(np.degrees(q))+180) for q in np.radians((30,90,150,215,325))];c(r,-1.72,4.52,'da_lam');a('da_rok',2.30,3.72,yaw=-62,t=RD);a('da_rok',2.28,5.25,yaw=-118);n=a('vn_cof',1.58,4.50);on(n,0,.545,0,'flrose');c(r,1.60,4.52,'bs_cei');a('dmat',0,5.48)
# --- upstairs
H.y=U
r=I['landu'];a('ct_bnch',-.05,-4.2+d2('ct_bnch')+.01);w(r,1,-1.45,1.50,'gr_sam');a('ct_rug',-.50,1.75,yaw=90,t=None);c(r,-.45,1.7,'bs_cei');c(r,-.45,-2.2,'bs_cei');a('treadl',-1.3+d2('treadl')+.01,-1.40,yaw=W) if 0 else None
r=I['main'];a('da_bed',-3.40,3.0-d2('da_bed')-.03,yaw=D,t='#ffffff');n1=a('tu_nst',-4.44,2.74,yaw=D);n2=a('tu_nst',-2.36,2.74,yaw=D);on(n1,0,.66,0,'gr_lam');on(n2,0,.66,0,'books2');a('rugrg',-3.4,.35,t=None);a('tu_drs',-2.32,-1.3+d2('tu_drs')+.01);w(r,0,-2.32,1.52,'ky_mir');a('da_rok',-5.0,1.55,yaw=100,t=GR);c(r,-3.4,.2,'bs_cei');w(r,0,-3.50,1.55,'a_roses')
r=I['dress'];a('tu_war',-3.12-d2('tu_war')-.01,-2.10,yaw=E);a('tu_drs',-4.62,-4.2+d2('tu_drs')+.01);a('shoer',-5.6+SZ['shoer'][2]/2+.01,-3.25,yaw=W);c(r,-4.5,-2.0,'bs_cei')
r=I['ubath'];a('lh_tub',-3.0+d2('lh_tub')+.02,-3.33,yaw=W);a('lh_van',-2.50,-1.42-d2('lh_van')-.01,yaw=D);w(r,2,-2.50,1.62,'du_mir');a('lh_toi',-1.42-d2('lh_toi')-.02,-1.80,yaw=E);a('bmat',-1.95,-3.3,yaw=90) if 0 else None;c(r,-2.2,-2.1,'bs_cei');w(r,3,-3.78,1.15,'towbar') if 0 else None
r=I['two'];[a('da_be2',x_,3.0-d2('da_be2')-.03,yaw=D,t=k) for x_,k in((3.05,'#c95f4f'),(4.75,'#6f8fb0'))];n=a('lh_nst',3.90,2.76,yaw=D);on(n,0,.60,0,'gr_lam');a('rugrb',3.9,.35,t=None) if 0 else a('ct_rugl',3.75,.35);a('dollh',2.35,-1.0+d2('dollh')+.01);a('rhorse',4.95,-.25,yaw=-150);a('tu_che',3.75,-1.0+d2('tu_che')+.01);c(r,3.6,.9,'bs_cei');w(r,0,3.75,1.45,'a_sunfl');w(r,1,.35,1.50,'a_basket')
r=I['three'];a('ps_irn',3.35,-4.2+1.04,t=GR);n=a('lh_nst',4.20,-3.96);on(n,0,.60,0,'gr_lam');a('cdesk',4.55,-1.12-SZ['cdesk'][2]/2-.01,yaw=D);a('vn_caf',4.55,-2.32,yaw=0);a('ct_rug',2.15,-2.35);a('tu_war',2.80,-1.12-d2('tu_war')-.01,yaw=D);c(r,3.3,-2.1,'bs_cei')
# --- the balcony
r=I['balc'];a('da_rok',-1.85,4.75,yaw=25,t=YL);a('da_rok',1.85,4.75,yaw=-25,t=GR);t=a('vn_cof',.95,5.25)
# --- the cellar
H.y=-2.70
r=I['cst'];c(r,-.5,1.8,'flush');c(r,-.5,-2.6,'flush');a('ct_crat',-1.05,-.9,yaw=W)
r=I['pod'];a('da_prs',-4.2,-4.0+d2('da_prs')+.01);a('da_prs',-2.75,-4.0+d2('da_prs')+.01);a('da_csk',-5.0,-1.6);a('da_csk',-5.0,-.95);a('gm_cask',-4.95,.25,yaw=20);t=a('farmt',-3.2,1.55);on(t,-.5,.757,0,'da_msh');on(t,.35,.757,0,'da_bas');w(r,0,-1.95,1.40,'da_dry') if 0 else None;c(r,-3.4,-1.6,'flush');c(r,-3.4,1.4,'flush')
r=I['mech'];a('boilr',2.2,-4.0+d2('boilr')+.01);a('wheat1',3.25,-4.0+d2('wheat1')+.03);a('wsoft',4.15,-4.0+SZ['wsoft'][2]/2+.03);w(r,3,-2.4,1.45,'epanl');a('firwd',4.6,-1.5) if 'firwd' in SZ and SZ['firwd'][0]<1.3 else None;a('steelsh',1.72,-1.65,yaw=W);c(r,3.5,-2.4,'flush')
r=I['laun'];q=a('washer',5.04,2.30,yaw=E);a('dryer',5.04,1.58,yaw=E);on(q,0,.85,0,'deterg');a('usink',5.04,.75,yaw=E);a('dryrk',2.75,2.05);a('hamper',4.0,2.45,yaw=D);c(r,3.5,1.0,'flush')
H.y=0
# --- the bathhouse
r=I['pre'];a('ct_bnch',-2.4+d2('ct_bnch')+.01,-9.95,yaw=W,t='#d8c39c');w(r,1,-9.95,1.45,'ct_pegr');w(r,0,-1.55,1.70,'da_whk');t=a('tu_gat',-1.45,-11.10,yaw=90);on(t,0,.74,.1,'da_sam');a('vn_caf',-1.45,-12.05);a('vn_caf',-1.45,-10.15,yaw=D) if 0 else a('vn_caf',-.55,-11.1,yaw=E);a('ct_rug',-.75,-9.75,t=None);c(r,-1.1,-11.0,'bs_cei')
r=I['wash'];a('da_tub',2.38,-12.42,yaw=E) if 0 else a('da_tub',1.45,-13.0+SZ['da_tub'][2]/2+.02);a('wl_buc',2.62,-11.98);w(r,2,1.10,1.35,'hooks');c(r,1.6,-12.3,'bs_cei')
r=I['steam'];a('da_kam',.32+d2('da_kam')+.01,-11.58+SZ['da_kam'][0]/2+.01,yaw=W);H.L[-1].append(1);a('da_pol',1.61,-9.14-d2('da_pol')-.01,yaw=D);c(r,1.95,-10.9,'bs_cei')
# --- outside
a('dmat',0,6.55);a('dmat',-.67,-4.72);c(I['bporch'],0,0,'cswin') if 0 else None
H.doors(('drpan',GR),('drhlf' if 0 else 'drfla','#8fb0a4'),('drwfou' if 'drwfou' in SZ else 'drwbrd','#f4efe2'),extra={(18,13):('drwbrd','#d8b98a'),(13,14):('drwbrd','#d8b98a'),(14,15):('drwbrd','#d8b98a')})
H.floor(living='hpine',hall='widep',kitchen='widep',lib='hpine',wc='hexa',pantry='widep',ver='widep',landu='widep',main='widep',dress='widep',ubath='hexa',two='widep',three='widep',cst='brick',pod='flagt',mech='concr',laun='check',pre='widep',wash='widep',steam='widep',porch='widep',bporch='widep',walk='widep',balc='widep')
P=lambda r,t:H.paint(r,['paint',t])
H.paint('living',['wrose' if 0 else 'shiplap','#dfe3cf']);P('hall landu','#f1e8d2');H.paint('kitchen',['shiplap','#e6ecec']);H.paint('lib',['shiplap','#8fa58f']);H.paint('wc',['beadb','#e9efe9']);P('pantry','#f3ead6');H.paint('ver',['shiplap','#fbf8ef']);H.paint('main',['paint','#d9cfe0']);P('dress','#efe4d2');H.paint('ubath',['beadb','#dbe6e6']);H.paint('two',['paint','#e9c9c4']);H.paint('three',['shiplap','#ead9ae'])
H.paint('pre wash steam',['shiplap','#efdcb6']);P('cst pod mech laun','#ece6d6')
H.ceil('living hall kitchen lib wc pantry ver landu main dress ubath two three',['beadb','#fbf8ef']);H.ceil('pre wash steam',['shiplap','#f0e0be'])
H.S['ext.0']=['clap','#e3ab4e'];H.S['ext.1']=['shiplap','#e3ab4e'];H.S['ext.2']=['tinrf','#4f7d66'];H.S['ext.3']=['fstone','#cfc8ba'];H.S['ext.4']=['paint','#fbf9f2'];H.S['ext.1']=['shiplap','#e8b65c']
H.save()
