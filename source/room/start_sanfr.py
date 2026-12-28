"""Furnishes the painted row house in San Francisco -> site/start_sanfr.json"""
from startlib import *
H=House('sanfr');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U,V=M.U,M.V
GR,RD,BL,OC,SA='#2f4a3f','#7a2f3a','#2f3d5a','#a9803e','#8fae9b'
top=lambda:len(H.L)
r=I['hall']
a('dmat',2.43,6.75);a('bs_hal',3.22,5.35,yaw=E);a('sf_umb',3.36,6.45,yaw=E);w(r,1,3.35,1.95,'a_ferry');a('ferns',1.80,3.0) if 0 else None;c(r,1.95,5.2,'bs_hlg');c(r,1.9,-1.0,'bs_hlg');w(r,1,-1.0,2.0,'sf_fog');t=a('bs_stb',1.62,1.55,yaw=W);on(t,0,.70,0,'bs_crd');w(r,1,1.55,2.05,'bs_ovm')
# two parlors
r=I['parlor'];a('sf_man',-3.33,4.80,yaw=W);a('rugbf4',-1.35,4.85,yaw=90);a('bs_sof',-.62,3.05,yaw=0,t=RD) if 0 else None
a('sf_bay',M.BC,7.88,yaw=D,t=GR);t=a('bs_ctr',-1.35,4.85);on(t,0,.73,0,'bs_alb');on(t,.24,.73,.10,'bs_ste');a('bs_sof',-1.50,6.05,yaw=D,t=RD) if 0 else None
a('bs_arm',-2.25,6.15,yaw=150,t=GR);a('bs_rok',-2.35,3.50,yaw=30,t=RD);a('bs_sof',.68,3.35 if 0 else 3.42,yaw=E,t=RD);a('sf_fan',-.35,6.05,yaw=-160,t=OC);a('bs_flo',.80,6.75);t=a('bs_mus',.92,6.12,yaw=E) if 0 else None
c(r,-1.19,4.8,'bs_gas');w(r,3,3.42,1.95,'a_pines') if 0 else None;w(r,2,-3.24,1.85,'a_rosfru') if 0 else None
r=I['lib'];a('parlor',.78,-.70,yaw=E);a('pstool',.10,-.70);[a('bs_bks',-3.26,z,yaw=W) for z in(-.80,.62 if 0 else .60)];a('rugbs',-1.3,.40,yaw=0);t=a('bs_lib',-1.45,.25,yaw=90);on(t,-.35,.77,0,'bs_stu');on(t,.30,.77,.05,'books2');a('bs_chr',-.72,.25,yaw=E,t=GR);a('bs_rok',.62,1.55,yaw=-140,t=GR) if 0 else a('bs_arm',.62,1.72,yaw=-150,t=OC);a('globew',-2.6,1.85) if 0 else None;c(r,-1.19,.34,'bs_gs3');w(r,3,-.70,2.05,'a_stoke')
# dining and kitchen
r=I['dining'];a('rugbs4',-1.81,-4.60,yaw=90);t=a('bs_dtb',-1.81,-4.60,yaw=90);[a('bs_din',-1.81+s*.84,-4.60+z,yaw=E if s>0 else W,t=RD) for s in(-1,1) for z in(-.63,0,.63)];on(t,0,.76,0,'bs_tea')
a('bs_buf',-3.24,-4.60,yaw=W);c(r,-1.81,-4.60,'tiffp' if 0 else 'bs_gs3');w(r,3,-6.0 if 0 else -5.95,1.95,'a_oyster');a('ferns',-.75,-6.6);w(r,3,-3.0,1.9,'a_basket')
r=I['kitchen'];a('bs_rng',3.16,-5.10,yaw=E);a('sf_dre',.36,-6.05,yaw=W,t=SA);a('bs_sin',1.80,-6.88);a('bs_bs2',2.86,-6.86);on(top(),0,.88,0,'bread');a('fridge',3.16,-3.85 if 0 else -3.95,yaw=E) if 0 else a('bs_ice',3.22,-3.85,yaw=E);t=a('bs_isl',1.72,-5.05,yaw=90);on(t,.3,.80,0,'bs_chs');on(t,-.35,.80,0,'bs_grd');on(I['kitchen'] if 0 else t,0,.80,.1,'grue3');c(r,1.75,-5.05,'bs_cei')
r=I['wc'];a('bs_toi',.38,-2.42,yaw=W);a('bs_sin',.8,-2) if 0 else None;c(r,.62,-2.46,'bs_cei');w(r,2,.80,1.25,'toilp') if 0 else None
# upstairs
H.y=U
r=I['landu'];c(r,1.95,1.8,'bs_hlg');c(r,1.9,-2.4,'bs_cei');w(r,1,1.85,1.85,'bs_brg');t=a('bs_ste',0,0) if 0 else None;w(r,1,1.80,2.0,'a_shore') if 0 else None
r=I['main'];a('sf_bed',-2.42,4.75,yaw=W,t=BL) if 0 else a('sf_bed',-2.44,4.75,yaw=W,t=OC);[(a('bs_nst',-3.30,4.75+s*1.15,yaw=W),on(top(),0,.80,.05,'bs_tbl')) for s in(-1,1)];a('sf_bay',M.BC,7.88,yaw=D,t=BL);a('bs_drs',-.40,2.72);a('rugbf',-.55,4.8,yaw=90);a('bs_rok',.55,6.55,yaw=-150,t=BL);c(r,-1.19,4.8,'bs_gs3');w(r,0,-2.35,1.85,'a_bridge') if 0 else None
r=I['dress'];a('bs_wdr',2.05,4.40) if 0 else None;[a('bs_wdr',3.18,z,yaw=E) for z in(4.86,6.42)];a('bs_pie',1.48,6.55,yaw=W);a('hatbx',1.62,4.36);a('pstool',2.25,5.7) if 0 else None;c(r,2.2,5.6,'bs_cei')
r=I['mbath'];a('bs_tub',-3.10,1.25,yaw=90);a('bs_wst',-1.62,1.45,yaw=E);w(r,3,1.45,1.75,'bs_mdc');a('bs_toi',-3.22,-.70,yaw=W);a('bmat',-2.40,1.25,yaw=90);c(r,-2.43,.34,'bs_gs3');w(r,1,.22,1.35,'towbar')
r=I['bath'];a('tub' if 0 else 'bs_tub',0,1.82);a('bs_toi',-.86,.45,yaw=W);a('bs_wst',.86,-.75,yaw=E);w(r,3,-.75,1.75,'bs_mdc');a('bmat',0,1.05);c(r,0,.34,'bs_gs3')
r=I['pass'];c(r,.62,-2.46,'bs_cei')
r=I['two'];a('bs_bed',-2.42,-4.95,yaw=W);[(a('bs_nst',-3.30,-4.95+s*1.18,yaw=W),on(top(),0,.80,.05,'bs_tbl')) for s in(-1,1)];a('bs_wdr',-.42,-5.45,yaw=E);a('rugbs',-1.6,-4.6,yaw=90);a('sf_sea',-1.75,-2.05,yaw=D,t='#6f8ea6');c(r,-1.81,-4.4,'bs_gs3');w(r,1,-2.65,1.75,'a_pines')
r=I['three'];[a('bs_bd2',2.42,z,yaw=E) for z in(-6.45,-4.58)];a('bs_nst',3.30,-5.52,yaw=E);on(top(),0,.80,.05,'bs_tbl');a('bs_dol',.50,-6.55,yaw=W);t=a('bs_stb',.34,-3.75,yaw=W);on(t,0,.70,0,'sf_trm');a('rugbf1',.78,-5.35,yaw=90);c(r,1.81,-5.2,'bs_gs3');w(r,1,-5.4,1.7,'bs_sam')
# under the roof
H.y=V
r=I['landv'];a('radc',1.42,-2.15,yaw=W);c(r,1.95,1.5,'bs_cei');c(r,1.95,-2.5,'bs_cei');a('bs_ete',1.55,.55 if 0 else -.95+1.3,yaw=W)
r=I['studio'];a('easel',-.95,5.55,yaw=150);a('pstool',-.55,4.85) if 0 else a('tu_stu',-.55,4.75);a('bs_dsk',1.95,6.75,yaw=D) if 0 else None;t=a('st_tbl' if 0 else 'bs_lib',1.45,5.3,yaw=90);on(t,0,.77,0,'st_brs');on(t,-.45,.77,0,'sf_mod');a('bs_rok',-2.0,4.25,yaw=40,t=RD);a('sf_scr',-2.15,6.85,yaw=165) if 0 else a('sf_scr',-1.9,6.55,yaw=150,t=OC);a('rugbs2',0,5.5,yaw=0);c(r,0,5.2,'bs_gs3');a('bs_ctr' if 0 else 'bs_blk',0,0) if 0 else None;w(r,2,1.07,2.20,'sf_pop') if 0 else None;a('st_ozl' if 0 else 'ferns',2.05,6.70);a('st_dry',2.35,4.0,yaw=E)
r=I['attb'];a('bs_tub',-1.55,1.20,yaw=90) if 0 else a('bs_tub',-1.80,1.70,yaw=90);a('bs_toi',-.35,2.88,yaw=D);a('bs_wst',.40,2.90,yaw=D);w(r,2,.40,1.70,'bs_mdc');a('bmat',-1.05,1.7,yaw=90);c(r,-.4,1.8,'flush')
r=I['play'];t=a('tvst' if 0 else 'bs_lib',-1.2,-2.86) if 0 else None;a('rugbs2',-1.1,-1.55,yaw=0);w(r,0,-1.1,1.50,'pscreen');[a('bk_rec',x,-.62,yaw=D) for x in(-2.0,-.18)];a('gm_popc',.80,-2.75,yaw=E);c(r,-1.1,-1.0,'projc');c(r,.5,-1.5,'bs_cei')
r=I['guest'];a('sf_bed',-.55,-4.42,yaw=D,t=SA);[(a('bs_nst',-.55+q*1.13,-3.60,yaw=D),on(top(),0,.80,.05,'bs_tbl')) for q in(-1,1)];a('sf_sea',0,-6.88,t='#a9616a');a('sf_fan',2.0,-6.45,yaw=-30,t=OC);c(r,0,-5.2,'bs_gs3');a('rugbf2',-.55,-5.6)
# below the street
r=I['game'];H.y=-2.70
a('sf_bay',M.BC,7.88,yaw=D,t=OC);a('bs_sof',-3.18,4.95,yaw=W,t=GR);a('rugbs4' if 0 else 'rugrr2' if 0 else 'rugbs2',-1.9,5.0,yaw=90);t=a('bs_dtb' if 0 else 'bs_ctr',-2.05,4.95,yaw=90);on(t,0,.73,0,'chess');a('sf_fan',-1.05,4.95,yaw=E,t=RD);[c(r,x,4.8,'bs_cei') for x in(-2.4,.0)];a('bs_bks',-2.6,2.68);a('bs_ete',-1.35,2.62);a('bs_trn',0,0) if 0 else None;w(r,3,5.6,1.5,'a_strawb') if 0 else None
r=I['cst'];c(r,1.95,.8,'bs_cei');c(r,1.95,-2.7,'bs_cei')
r=I['laun'];q=a('washer',3.20,-6.35,yaw=E);on(q,0,.85,0,'deterg');a('dryer',3.20,-5.62,yaw=E);a('usink',.42,-6.75,yaw=W);a('dryrk',1.95,-6.72);a('hamper',3.24,-4.75,yaw=E);c(r,1.8,-5.2,'flush')
r=I['mech'];a('boilr',-3.0,-6.72);a('wheat1',-2.05 if 0 else -1.10,-6.82);a('wsoft',-.48,-6.86);w(r,1,-4.0,1.45,'epanl');[c(r,-1.8,z,'flush') for z in(-5.9,-3.0)];a('steelsh',-.35,-3.2 if 0 else -2.6,yaw=E)
r=I['wine'];[a('mwine',-3.22,z,yaw=W) for z in(-1.05,-.25,.55)];a('steelsh',-1.75,2.0,yaw=D);a('steelsh',-.50,2.0,yaw=D);a('bs_stb',-1.2,.2) if 0 else None;a('pcrate',-3.2,1.75);[c(r,x,.34,'flush') for x in(-1.2,)]
r=I['stor'];a('steelsh',3.28,5.0,yaw=E);a('steelsh',3.28,6.2,yaw=E);a('hatbx',1.65,6.8);c(r,2.4,5.6,'flush');a('bs_cra',1.75,5.7,yaw=90)
H.y=0
E_=M.EXT;dd=lambda n,m:(I[n],I[m]);fd={dd('hall','porch'):('drtug',None),dd('dining','terr'):('drgla','#c89a6a')}
cd=[I[n] for n in('game','cst','laun','mech','wine','stor')];fd.update({(p,q):('drpan',None) for p in cd for q in cd})
H.doors(('drtug',None),('drgla','#c89a6a'),('drpan',None),extra=fd)
H.floor(hall='w_oak',parlor='w_oak',bay='w_oak',lib='w_oak',dining='w_walnut',kitchen='hexa',wc='penny',mbath='hexa',bath='penny',attb='hexa',laun='check',mech='concr',cst='check',wine='brick',stor='concr')
H.floor(**{k:'w_oak' for k in 'landu main bayu dress pass two three landv studio play guest game bayb'.split()})
P=lambda r,t:H.paint(r,['paint',t])
P('hall landu landv','#d9c79a');P('parlor bay','#55705f');P('lib','#7a3f3a');P('dining','#c28b4c');P('kitchen','#e9e2cc');P('wc','#8fa9a4');P('main bayu','#7389a3');P('dress','#d8c8bf');P('mbath bath attb','#dfe8e4');P('pass','#d9c79a');P('two','#a9616a');P('three','#e3c169');P('studio','#efeadd');P('play','#4a4f6b');P('guest','#9bb08d');P('game bayb','#c9a24f');P('cst laun','#ece6d6')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_)+' game bayb cst laun wine',['paint','#f7f3ea'])
H.S.update({'ext.0':['clap','#7fa3ae'],'ext.1':['shakes','#c98a5a'],'ext.2':['rslate','#5b5f66'],'ext.3':['clap','#5f7f8a']})
H.save()
