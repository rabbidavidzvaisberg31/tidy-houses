"""Furnishes the thatched cottage -> site/start_cotta.json"""
from startlib import *
import json as _j
H=House('cotta');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U=M.U
SZ={e['id']:e['s'] for e in _j.load(open('site/catalog.json'))}
GR,BL,RS,CR,YE='#7f9a86','#6f8aa3','#b5626a','#efe6d0','#d9b45a'
top=lambda:len(H.L)
# --- the sitting room
r=I['living'];hz=0.;HB=-6.3+SZ['ec_ing'][2]/2
a('ec_ing',HB,0,yaw=W);H.L[-1].append(1);a('rugrb',-3.95,.02,t=None);a('ec_tea',-4.15,.02);a('ec_sof',-2.80,-.18,yaw=E);t=a('tu_sid',-2.78,1.12);on(t,0,.645,0,'ec_lam');a('ec_arm',-4.55,2.15,yaw=195);a('tu_wng',-4.45,-1.92,yaw=22)
a('tu_bks',-5.05,-3.06);a('grcl',-1.80,-3.05);w(r,3,-1.45,1.55,'a_stoke');w(r,0,-3.72,1.55,'a_basket');[c(r,-3.616,z,'tu_cei') for z in(-1.5,1.5)];a('ct_wood',-6.05,2.95,yaw=W);a('firwd',-6.0,-1.72,yaw=W) if 0 else None
# --- hall
r=I['hall'];a('dmat',0,2.85);a('ct_rug',-.45,.55,yaw=90);a('pnben',-1.05,-.55,yaw=W);w(r,1,-.55,1.60,'tu_hal');a('umbst',1.14,3.05);w(r,1,-1.75,1.55,'a_woodrd');c(r,-.40,1.95,'bs_cei');c(r,-.40,-1.6,'bs_cei')
# --- kitchen
r=I['kitchen'];x=6.3
a('lh_rge',x-.40,-.45,yaw=E,t=CR);w(r,3,-.45,2.085,'tu_hod');a('tu_bas',x-.33,.52,yaw=E,t=GR);a('ct_drw',x-.31,1.155,yaw=E,t=GR);a('tu_snk',x-.31,2.05,yaw=E);a('tu_bs2',x-.33,-1.40,yaw=E,t=GR);on(top(),0,.90,0,'bread');a('ct_base',x-.32,-2.12,yaw=E,t=GR);on(top(),0,.90,.02,'ct_crok');a('tu_frg',x-.36,-2.85,yaw=E)
t=a('farmt',3.45,1.05);[a('mladd',3.45+q,1.05+s*.72,yaw=N if s<0 else D) for s in(-1,1) for q in(-.72,0,.72)];on(t,-.55,.76,0,'gr_app');on(t,.10,.76,.05,'ec_tru')
a('tu_wel',1.47+.28,-.62,yaw=W);w(r,0,2.60,1.62,'ec_mol');a('gr_blk',2.60,-3.02,t=GR) if 0 else a('tu_stl',2.62,-2.92);c(r,3.45,1.05,'ec_air');[c(r,3.62,z,'tu_cei') for z in(-1.5,2.55)];w(r,1,1.05,1.85,'ec_bun') if 0 else None
# --- the low rooms behind
r=I['lib'];a('tu_bks',-5.52,-5.66);a('tu_bks',-2.56,-5.66);a('tu_bks',-5.62,-3.66,yaw=D);a('tu_bks',-4.40,-3.66,yaw=D);a('tu_bks',-1.71,-4.42,yaw=E);t=a('tu_dsk',-4.0,-5.48);a('gr_win',-4.0,-4.86,yaw=170);a('rugrg',-3.85,-4.62,t=None) if 0 else a('ct_rugl',-3.3,-4.55);a('gr_wis',-5.98,-4.68,yaw=W);c(r,-3.55,-4.60,'bs_cei')
r=I['mud'];a('ec_wel',-1.16,-4.35,yaw=W);w(r,1,-4.35,1.55,'ct_pegr');a('ct_bnch',1.14,-3.98,yaw=E);a('dmat',0,-5.55);c(r,.25,-4.6,'bs_cei');w(r,3,-3.98,1.50,'a_shoes')
r=I['wc'];a('lh_toi',2.33,-5.56);a('psink',2.45,-3.64,yaw=D);w(r,2,2.45,1.52,'gr_mir');w(r,3,-4.6,1.25,'towbar');c(r,2.35,-4.7,'bs_cei')
r=I['pantry'];a('ec_jam',3.32+.23,-4.85,yaw=W,t=BL);[a('gm_jars',6.3-SZ['gm_jars'][2]/2-.02,z,yaw=E) for z in(-4.05,-5.25)] if SZ['gm_jars'][1]<2.15 else [a('pshelf',6.10,z,yaw=E) for z in(-4.05,-5.25)];t=a('gr_chn',4.85,-5.45);c(r,4.75,-4.6,'bs_cei')
# --- upstairs
H.y=U
r=I['landu'];a('ct_bnch',0,3.08,yaw=D);w(r,1,-.35,1.50,'gr_sam');a('ct_rug',-.55,.3,yaw=90,t=None);c(r,-.35,.0,'bs_cei') if 0 else c(r,0,1.6,'bs_cei');w(r,3,-.60,1.50,'a_applbl')
r=I['main'];a('ec_bed',-3.20,.19);a('rugrg',-3.2,.95);[a('tu_nst',x,-.67) for x in(-4.36,-2.04)];on(top(),0,.66,0,'ec_lam');on(top()-2,0,.66,0,'books2');a('tu_drs',-6.0,.42,yaw=W);w(r,1,.42,1.52,'gr_mir') if 0 else w(r,1,.42,1.55,'ky_mir');a('tu_che',-3.2,1.72,yaw=D) if 0 else None;a('ec_arm',-5.45,2.45,yaw=145);a('gw_win' if 0 else 'ct_ladd',-1.66,.35,yaw=E);w(r,0,-3.2,1.75,'a_roses') if 0 else None;c(r,-4.7,1.35,'bs_cei');w(r,3,-.05,1.50,'a_rosbwl')
r=I['dress'];a('tu_war',-4.24,-1.78,yaw=E);a('no_drs' if 0 else 'tu_drs',-5.5,-3.00);a('shoer',-6.1,-1.75,yaw=W);c(r,-5.2,-1.85,'bs_cei')
r=I['bath'];a('lh_tub',-2.62,-2.89);a('lh_van',-3.51,-1.62,yaw=W);w(r,1,-1.62,1.62,'ky_mir') if 0 else w(r,1,-1.62,1.62,'du_mir');a('lh_toi',-2.05,-1.36,yaw=D);a('bmat',-2.62,-2.22);c(r,-2.6,-1.85,'bs_cei')
r=I['two'];[a('ec_be2',x,.56) for x in(2.40,4.10)];n=a('lh_nst',3.25,-.29);on(n,0,.60,0,'gr_lam');a('rugrb',3.3,2.05,t=None) if 0 else a('ct_rug',3.25,2.25);a('gr_blk',2.55,2.99,yaw=D,t=BL);a('dollh',4.0,3.0,yaw=D) if 0 else a('dollh',5.92,.55,yaw=E);a('rhorse',5.55,2.45,yaw=-120);c(r,2.7,1.75,'bs_cei');w(r,0,3.25,1.55,'a_strawb')
r=I['three'];a('ps_irn',4.28,-1.68,yaw=D,t=GR);n=a('lh_nst',3.45,-.86,yaw=D);on(n,0,.60,0,'gr_lam');a('cdesk',2.05,-1.12,yaw=D);a('gr_win',2.05,-1.80,yaw=8);a('ct_shlf',2.95,-.80,yaw=D);a('ct_rug',3.0,-2.15);c(r,3.0,-2.0,'bs_cei');w(r,3,-2.0,1.5,'a_seasid')
r=I['clos'];a('tu_war',5.36,-1.95,yaw=W);a('hamper',6.05,-2.95);c(r,5.75,-1.3,'bs_cei')
# --- the cellar
H.y=-2.70
r=I['cst'];c(r,-.5,2.2,'flush');c(r,-.5,-1.8,'flush');a('ct_crat',-1.15,-.8,yaw=W)
r=I['game'];a('gm_foos',-3.9,.35);a('pr_hal' if 0 else 'tu_stl',-3.9,-2.74);a('ec_jam',-5.9,-1.6,yaw=W,t=YE) if 0 else a('gm_cask',-5.6,-2.55,yaw=30);t=a('du_gat',-4.6,2.35);[a('gr_win',x,2.35,yaw=y_) for x,y_ in((-5.35,90),(-3.85,-90))];on(t,0,.745,0,'chess');[c(r,-3.9,z,'flush') for z in(-1.4,1.7)];w(r,0,-3.9,1.75,'ec_bun')
r=I['mech'];a('boilr',2.2,-2.72);a('wheat1',3.25,-2.76);a('wsoft',4.2,-2.78);w(r,3,-1.7,1.45,'epanl');a('steelsh',1.72,-1.35,yaw=W);c(r,3.6,-1.5,'flush')
r=I['laun'];q=a('washer',5.95,2.45,yaw=E);a('dryer',5.95,1.75,yaw=E);on(q,0,.85,0,'deterg');a('usink',5.95,.95,yaw=E);a('dryrk',3.0,2.3);a('hamper',4.9,2.80,yaw=D);c(r,3.8,1.4,'flush')
H.y=0
# --- outside
a('bs_boo',.88,3.75);a('dmat',0,3.85);c(I['porch'],0,4.35,'cswin') if 0 else None;a('dmat',0,-6.32)
H.doors(('drtug','#8d7a62'),('drhlf' if 0 else 'drwsta','#7f9a86'),('drwbrd','#d8c39c'))
H.floor(living='flagt',hall='flagt',kitchen='flagt',lib='widep',mud='flagt',wc='hexa',pantry='flagt',landu='widep',main='widep',dress='widep',bath='widep',two='widep',three='widep',clos='widep',porch='flagt',stoop='flagt')
P=lambda r,t:H.paint(r,['paint',t])
P('living','#f3ead6');P('hall mud landu','#efe7d4');P('kitchen pantry','#f4eedf');P('lib','#7f8d78');P('wc','#dfe5dd');P('dress clos','#f0e6da');P('main','#f3e4dc') if 0 else H.paint('main',['wstripe','#ecd6d0']);H.paint('bath',['beadb','#dfe7e2']);P('two','#c9d6e3');P('three','#dfe6cf')
H.ceil('living hall kitchen lib mud wc pantry landu main dress bath two three clos',['paint','#fbf7ec'])
H.S['ext.0']=['plast','#fffaf0'];H.S['ext.1']=['thatch',None];H.S['ext.2']=['rtile','#c98d6e'];H.S['ext.3']=['fstone','#cfc5b2'];H.S['ext.4']=['paint','#eef0e6']
H.save()
