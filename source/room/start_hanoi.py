"""Furnishes the tube house in Hanoi -> site/start_hanoi.json"""
from startlib import *
H=House('hanoi');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,V,Q=H.M.U,H.M.V,H.M.Q;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
J=lambda x,y:(I[x],I[y])
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
RW,BR,DK='#b5714a','#7a4530','#4a2a1c';RD,BL,GR,YE='#c8322c','#2f6fb0','#3f8a56','#e0b23a'
IV=['paint','#f6eed8'];MI=['paint','#dbe8d8'];SK=['paint','#d6e3ea'];PE=['paint','#f3dcc6'];YL=['paint','#f2dfa6'];WT=['bt_','#ffffff'];TL=['square','#e9efec'];CE=['cement',None];WO=['w_walnut',None];TE=['terra',None];CO=['concr',None]
H.paint(' '.join(q[0] for q in H.R[:18]),IV);H.paint('stair hallu hallv hallw',['paint','#f7f0dc']);H.paint('hall kitchen',YL);H.paint('main dress',MI);H.paint('gran',PE);H.paint('kids closet',SK);H.paint('study',['paint','#e6ddc6']);H.paint('bathg bathm bathv laun',TL);H.paint('mech tools',['paint','#e8e6de'])
for k in 'hall kitchen stair bathg'.split():H.S[k+'.5']=CE
for k in 'hallu hallv hallw'.split():H.S[k+'.5']=['terraz','#d9cfbd']
for k in 'main dress gran kids closet study'.split():H.S[k+'.5']=WO
for k in 'bathm bathv laun'.split():H.S[k+'.5']=['hexa','#dfe6e4']
for k in 'mech tools'.split():H.S[k+'.5']=CO
for k in 'balm balk garden dry'.split():H.S[k+'.5']=['sqtil','#b8674a']
for k in 'porch yard'.split():H.S[k+'.5']=['stonef' if 0 else 'limest','#cfc8ba']
H.ceil(' '.join(q[0] for q in H.R[:18]),['paint','#fbf8ee'])
H.S.update({'ext.0':['stucco','#e8c873'],'ext.1':['stucco','#cfc9ba'],'ext.2':['concr','#b5afa3'],'ext.3':['concr','#9a958a'],'ext.4':['paint','#ffffff'],'ext.6':['concr',None]})
# ---- front room: guests, bicycles and motorbikes
r=I['hall'];a('hn_sof',-1.76,5.25,yaw=W,t=BR);k=a('hn_tab',-.92,5.25,yaw=W,t=BR);on(k,.10,.43,.02,'hn_phi');on(k,-.34,.43,-.06,'books2');a('hn_arm',-1.74,7.0,yaw=W,t=BR);k=a('ko_tvc',1.94,4.72,yaw=E,t='#8a5a3c');on(k,-.10,.42,0,'ei_tv');on(k,.72,.42,0,'hn_vas');a('mot_scoot',1.76,7.02,yaw=D,t='#3f7a86');a('hn_rck',-1.98,7.86,yaw=W,t=RW) if 0 else a('hn_rck',-1.70,3.38,t=RW);w(r,1,5.25,1.75,'hn_lac');a('dmat',0,7.82);c(r,0,5.6,'ky_bul');w(r,3,4.7,2.25,'hn_wfn');w(r,1,7.0,1.72,'hn_hat')
# ---- the stairwell: plants in the pebble bed, daylight from above
r=I['stair'];a('pmonst',.63,-1.15);a('pfern',.62,-.30);a('ppalm',.63,.42) if 0 else a('pfiddle',.63,.32);a('psnake',.62,.78);w(r,2,-.68 if 0 else 1.62,1.6,'a_seasid') if 0 else None;c(r,-.34,2.5,'ko_cei') if 0 else c(r,-.34,-2.5,'ko_cei');a('hn_shu',1.9,2.85);a('umbst',1.98,-2.92) if 0 else None
r=I['bathg'];a('ct_shwr',-1.74,1.38);a('ct_basn',-1.16,1.17);w(r,0,-1.16,1.62,'mirr');a('toilet',-1.84,2.76,yaw=D);w(r,1,2.05,1.35,'towbar');c(r,-1.53,2.0,'ko_cei')
r=I['mech'];a('hn_pmp',-1.90,-1.95,yaw=W);a('wheat2',-1.85,-2.80);w(r,1,-1.25,1.5,'epanl');a('steelsh',-1.90,.24,yaw=W);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'toolb'),(.27,.64,0,'basket'),(0,1.15,0,'pcrate2'),(0,1.65,0,'pcrate')]);a('broom',-1.05,.76,yaw=D);a('laddr',-1.15,-2.62,yaw=E);c(r,-1.53,-.9,'ko_cei')
# ---- kitchen
r=I['kitchen'];a('kbase',.0,-7.93,t='#e6e9e4');on(top(),0,.90,.02,'kc_ric');a('ksink',.75,-7.93,t='#e6e9e4');a('kbase',1.50,-7.93,t='#e6e9e4');on(top(),.0,.90,0,'jarr');k=a('kbase2',1.83,-7.15,yaw=E,t='#e6e9e4');on(k,0,.90,.03,'hn_hob');w(r,3,-7.15,1.95,'hd_vis');k=a('kbase',1.83,-6.40,yaw=E,t='#e6e9e4');on(k,.12,.90,0,'kc_wok',90) if 0 else on(k,0,.90,0,'hn_nem');a('tk_frg',1.82,-5.77,yaw=E);k=a('hn_cab',1.94,-4.85,yaw=E);k=a('hn_din',-1.22,-5.05);on(k,0,.75,0,'hn_tra');[a('hn_stl',-1.22+x,-5.05+z,t=t) for x,z,t in((.72,0,RD),(-.70,0,BL),(0,.72,GR),(0,-.72,RD))];a('hn_stk',-1.93,-3.52,t=BL);w(r,1,-6.55,2.2,'hn_wfn');a('trashp',-.52,-8.02);c(r,-1.22,-5.05,'ky_bul');c(r,.9,-6.8,'ko_cei');w(r,1,-5.05,1.65,'cork') if 0 else w(r,1,-5.05,1.65,'je_til') if 0 else None
# ---- Level 2
H.y=U;r=I['hallu'];c(r,-.34,2.52,'ko_cei');c(r,-.34,-2.52,'ko_cei');a('psnake',1.86,2.80);w(r,1,-1.4,1.55,'ky_scr') if 0 else None
r=I['main'];a('hn_bed',1.12,5.60,yaw=E,t=BR);k=a('on_sid',1.86,4.48,t=BR);on(k,0,.51,0,'ec_lam');lit();k=a('on_sid',1.86,6.75,t=BR);on(k,0,.51,0,'books2');a('hn_war',-1.84,5.35,yaw=W,t=BR);a('hn_arm',-1.70,7.25,yaw=W,t=BR);a('hn_fan',1.72,7.65,yaw=200);c(r,0,5.7,'ky_bul');a('hv_kcu' if 0 else 'rugj1',-.75,6.35,yaw=90)
r=I['dress'];a('steelsh',-1.53,1.24);fill([(-.28,.13,0,'basket'),(.27,.13,0,'bin'),(-.28,.64,0,'bin'),(.27,.64,0,'basket'),(-.2,1.15,0,'towelr'),(.25,1.15,0,'towelr'),(0,1.65,0,'gbox')]);a('hamper',-1.12,2.72,yaw=E) if 0 else a('hamper',-1.16,2.35,yaw=E);c(r,-1.53,2.0,'ko_cei')
r=I['bathm'];a('ct_shwr',-1.74,-2.68);a('ct_basn',-1.95,-1.55,yaw=W);w(r,1,-1.55,1.62,'mirr');a('toilet',-1.81,-.62,yaw=W);a('bmat',-1.25,-2.0,yaw=90);w(r,2,-1.5,1.35,'towbar');a('wbasket',-1.16,-2.92);c(r,-1.53,-1.1,'ko_cei')
r=I['gran'];a('hn_bed',1.12,-6.55,yaw=E,t=DK);k=a('on_sid',1.86,-5.40,t=DK);on(k,0,.51,0,'sl_tlm');lit();a('hn_war',1.84,-4.25,yaw=E,t=DK);a('treadl',-1.88,-6.95,yaw=W);a('hn_stl',-1.25,-6.95,t=RD);k=a('hn_arm',-1.72,-5.55,yaw=W,t=DK);k=a('ei_nst' if 0 else 'on_sid',-1.86,-4.72,t=DK);on(k,0,.51,0,'jo_tea') if 0 else on(k,0,.51,0,'books');k=a('hn_tab',-1.80,-3.86,yaw=W,t=DK) if 0 else None;w(r,1,-4.6,1.65,'ch_clk');c(r,-.2,-5.8,'ky_bul');a('rugj1',-.65,-5.8,yaw=90)
k=a('hn_tab',-.35,-6.6,yaw=90,t=DK) if 0 else None
# ---- Level 3
H.y=V;r=I['hallv'];c(r,-.34,2.52,'ko_cei');c(r,-.34,-2.52,'ko_cei');a('pfern',1.80,2.72)
r=I['kids'];a('bunk',1.55,4.36,t='#c98d5a');a('desk',-1.83,4.95,yaw=W,t='#c98d5a');k=top();on(k,-.35,.75,0,'globew');on(k,.2,.75,.05,'bookr');a('hn_stl',-1.28,4.95,t=YE);a('desk',-1.83,6.40,yaw=W,t='#c98d5a');k=top();on(k,.36,.75,0,'pens');on(k,-.25,.75,.05,'bookr2');a('hn_stl',-1.28,6.40,t=GR);w(r,3,7.05,1.55,'hn_rkt');w(r,1,5.68,1.65,'th_kit') if 0 else w(r,3,6.30,1.6,'th_kit');a('rugj2',.55,6.75);a('wr_oan',.45,6.75);a('hn_shu',1.35,7.25);a('hn_fan',-1.80,7.80,yaw=155);c(r,0,5.7,'ky_bul');k=a('steelsh' if 0 else 'ladsh',-1.80,3.50) if 0 else None;a('pbin',1.8,5.9,yaw=E,t=RD)
r=I['closet'];a('steelsh',-1.53,1.24);fill([(-.28,.13,0,'pbin'),(.27,.13,0,'pbin'),(-.28,.64,0,'bin'),(.27,.64,0,'cardb') if 0 else (.27,.64,0,'basket'),(-.2,1.15,0,'towelr'),(.25,1.15,0,'gbox'),(0,1.65,0,'pcrate2')]);a('backpk',-1.12,2.55,yaw=E);c(r,-1.53,2.0,'ko_cei')
r=I['bathv'];a('ct_shwr',-1.74,-2.68);a('ct_basn',-1.95,-1.55,yaw=W);w(r,1,-1.55,1.62,'mirr');a('toilet',-1.81,-.62,yaw=W);a('bmat',-1.25,-2.0,yaw=90);w(r,2,-1.5,1.35,'towbar');a('wbasket',-1.14,-2.90);c(r,-1.53,-1.1,'ko_cei')
r=I['study'];[a('booktall',1.98,z,yaw=E,t=BR) for z in(-4.75,-5.75,-6.75,-7.75)];a('ei_dsk',-1.84,-4.55,yaw=W);a('hn_stl',-1.15,-4.55,t=BL);a('hn_zit',-1.85,-6.65,yaw=W);a('hn_stl',-1.25,-6.55,t=RD);a('hn_arm',.10,-7.62 if 0 else -7.55,yaw=0,t=BR);a('hn_arm',1.02 if 0 else -.95,-7.72,yaw=20,t=BR) if 0 else None;k=a('on_sid',-.72,-7.90,t=BR);on(k,0,.51,0,'hn_phi');w(r,1,-5.75,1.65,'hn_lac') if 0 else w(r,1,-6.65,1.7,'ky_sc2') if 0 else None;c(r,-.2,-5.8,'ky_bul');a('rugj1',-.1,-5.8,yaw=90);k=a('laddr',1.70,-3.75,yaw=E)
# ---- the top: laundry, garden tools, two terraces
H.y=Q;r=I['hallw'];c(r,-.34,2.52,'ko_cei');c(r,-.34,-2.52,'ko_cei');a('psnake',1.86,2.80);a('pfiddle',1.72,-2.72)
r=I['laun'];a('washer',-1.83,-2.77);on(top(),0,.85,0,'deterg');a('usink',-1.14 if 0 else -1.86,-1.55,yaw=W);a('hamper',-1.18,-2.84);a('ironb',-1.90,.12 if 0 else -.35,yaw=90);c(r,-1.53,-1.1,'ko_cei')
r=I['tools'];a('steelsh',-1.53,1.24);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'potcl'),(-.28,.64,0,'potcl'),(.27,.64,0,'toolb'),(-.2,1.15,0,'potcl'),(.25,1.15,0,'basket'),(0,1.65,0,'pcrate2')]);a('shovl',-1.98,2.55,yaw=W);a('wcan',-1.10,2.2,yaw=90);a('brooo',-1.06,2.75,yaw=E);c(r,-1.53,2.0,'ko_cei')
a('hn_drg',1.45,7.55);a('hn_kum',-1.60,7.55);a('wr_lot',1.48,4.35);a('hn_hrb',1.72,5.95,yaw=E);k=a('hn_din',-1.15,5.55);on(k,0,.75,0,'hn_pho');on(k,.26,.75,.20,'hn_ban',30);[a('hn_stl',-1.15+x,5.55+z,t=t) for x,z,t in((.72,0,RD),(0,.74,BL),(0,-.74,YE))];a('pbons',-1.78,3.95) if 0 else a('hn_hrb',.05,7.80);w(I['garden'],0,1.95 if 0 else -.92,2.12,'lantw');lit()
a('dryrk',1.40,-5.2,yaw=90);a('je_lin',-1.0,-6.6,yaw=0) if 0 else a('dryrk',-1.45,-5.4,yaw=90);a('wbasket',.65,-6.0);a('potcl',-1.85,-7.95);a('potcl',1.85,-7.95);a('hn_hrb',0,-7.95);w(I['dry'],2,-.92,2.12,'lantw');lit()
# ---- balconies, step and court
H.y=U;a('pfern',-1.75,9.02);a('psnake',1.80,9.05);a('potcl',1.35,9.15);a('hn_stl',-.95,9.0,t=BL)
H.y=V;a('psnake',-1.82,9.02);a('pbons',1.75,9.10);a('hn_stl',1.05,9.0,t=RD);k=a('hn_stl',.55,9.0,t=GR) if 0 else None
H.y=3.5;w(I['balm'],0,0,2.46,'dbull');lit();H.y=6.7;w(I['balk'],0,0,2.46,'dbull');lit();H.y=0;a('psnake',1.86,8.80) if 0 else a('hn_kum',1.80,9.10);[w(I['porch'],0,x,2.15,'lantw') or lit() for x in(-1.88,)];w(I['yard'],2,-.72,2.12,'lantw');lit();a('acout',1.45,-9.42,yaw=0);a('hn_hrb',-1.95 if 0 else -.35,-9.62);a('broom2',.55,-8.72);a('psnake',-1.88,-9.6)
GL='#3f7a62'
H.doors(('drfla' if 0 else 'drgla',GL),('drgla',GL),('drpan','#8a5a3c'),skip=(J('tools','garden'),),extra={J('stair','mech'):('drlou','#8a5a3c'),J('kitchen','yard'):('drpan',GL)})
H.y=Q;a('drlou',-1.52,3.10,yaw=D,t=GL,wl=2)
H.save()
