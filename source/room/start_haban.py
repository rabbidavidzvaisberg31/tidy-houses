"""Furnishes the Havana town house -> site/start_haban.json"""
from startlib import *
H=House('haban');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};T=H.M.T;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,y,x=0,z=0,t='#2f63a8'):on(k,x,y,z,'cu_lmp',0,t);lit()
TL,CO,YE,GN,DK='#4f8489','#c56a4e','#d8a748','#7d9a6a','#6f4c34'
P=lambda t:['smooth',t]
for k,t in dict(zag='#f6eeda',sala='#f1dcae',study='#cfdccb',sal2='#f7eed8',main='#c9dde0',two='#f3d9bf',bath='#f4f0e4',bathg='#f4f0e4',din='#f3dfb4',kit='#f4ecd6',laun='#f2ecdc',stair='#f6eeda',mir='#f3ead4').items():H.paint(k,P(t))
TE=['terra','#dcb296'];CT=['ciment',None];MC=['check',None]
FL=dict(zag=['limest','#ded4c0'],sala=MC,study=['w_oak','#a98a70'],sal2=TE,main=CT,two=TE,bath=['encau',None],bathg=['encau',None],din=CT,kit=TE,laun=['limest','#b9b2a4'],stair=TE,mir=TE,front=['limest','#e2d9c6'],court=['limest','#d2c8b2'],tras=['limest','#c6bda8'])
for k in 'gf gr gb'.split():FL[k]=TE
for k in 'azf azr azb azk'.split():FL[k]=['terra','#d09c7c']
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:13]),P('#f8f3e6'))
for k in 'gf gr gb'.split():H.S[k+'.4']=P('#f8f3e6')
H.S.update({'ext.0':P('#93c3cb'),'ext.1':P('#f4e2b4'),'ext.2':['terra','#d09c7c'],'ext.3':P('#f4e2b4'),'ext.4':['paint','#5e3d26'],'ext.6':['concr',None]})
# ---- the entry passage
r=I['zag'];w(r,1,4.75,2.0,'cu_sco');lit();w(r,3,7.75,2.0,'cu_sco');lit();a('dmat',-5.8,7.95);c(r,-5.8,6.3,'cu_lan');lit();k=a('cu_con',-6.79,6.1,yaw=W);on(k,-.25,.84,.05,'cu_hat',20);on(k,.28,.84,0,'hn_vas');a('umbst',-4.82,7.9);a('ferns',-5.35 if 0 else -6.3,4.35);w(r,3,6.9,1.75,'cu_til')
# ---- the salon: rockers face to face by the windows
r=I['sala'];a('cu_set',-1.10,8.02,yaw=D);k=a('cu_cen',-1.10,6.35);on(k,.02,.74,0,'cu_caf');c(r,-.99,6.35,'cu_chd');lit()
for s in(-1,1):a('cu_rok',-1.10+s*1.62,6.55,yaw=(W if s<0 else E)+s*12);a('cu_arm',-1.10+s*.78,5.05,yaw=s*-14)
a('piano',1.55,3.94);w(r,0,1.55,2.15,'mirr') if 0 else None;k=a('lg_sid',-3.20,3.90);lamp(k,.96,-.55);on(k,.50,.96,0,'hn_vas');on(k,.02,.96,0,'globew') if 0 else None;a('ppalm',1.72,7.55);a('ferns',-3.86,7.62);a('de_gra',2.28,5.05 if 0 else 4.55,yaw=E) if 0 else None;k=a('lg_nst',2.24,7.0 if 0 else 6.72,yaw=E);lamp(k,.66,t='#a83228');a('cu_scr',-3.6,5.0) if 0 else None
# ---- books and music
r=I['study'];[a('gr_bkc',6.79,z,yaw=E,t=DK) for z in(4.40,5.66,6.92)];k=a('lg_dsk',3.34,8.00,yaw=D);lamp(k,.94,-.45,.17) if 0 else on(k,.42,.76,.05,'globew');a('cu_arm',3.34,7.28);a('cu_tre',2.98,4.05,yaw=35);a('cu_cng',3.66,3.95);k=a('lg_nst',5.70,3.92);on(k,0,.66,0,'cu_bon');k=a('cu_cen',4.75,5.85);on(k,0,.74,0,'cu_prc');a('cu_rok',5.75,6.55,yaw=-120);a('cu_arm',3.62,5.72,yaw=W);c(r,4.75,6.0,'lg_pen');lit();a('no_gui',3.0,6.72,yaw=90) if 0 else None;k=a('lg_nst',6.72,8.05,yaw=E);lamp(k,.66,t='#2f8a5a')
# ---- the garden room: colored light, dominoes, a place to lie down
r=I['sal2'];k=a('cu_dom',2.85,2.38);[a('cu_cha',2.85+x,2.38+z,yaw=y) for x,z,y in((0,-.66,0),(0,.66,D),(-.66,0,W),(.66,0,E))];k=a('lg_set',-3.50,3.10,yaw=D,t='#e8dcc0');k=a('lg_nst',-2.42,3.22,yaw=D);lamp(k,.66,t='#d3973c');a('cu_rok',-3.75,1.35,yaw=15);k=a('cu_jar',-6.55,1.35);on(k,0,.54,0,'mherb') if 0 else None;a('ppalm',-.66 if 0 else 6.25,2.75);a('ferns',.42,2.95);a('cu_scr',5.25 if 0 else 5.9,3.30,yaw=D) if 0 else None;[c(r,x,2.1,'cu_lan') for x in(-3.5,2.85)];w(r,3,1.9,1.75,'lg_sco') if 0 else None
# ---- bedrooms
r=I['main'];a('cu_bed',4.05,-.44,yaw=D);[lamp(a('cu_nst',4.05+s*1.11,.44,yaw=D),.70) for s in(-1,1)];a('cu_war',6.66,-1.22,yaw=E);k=a('cu_con',4.45,-2.79);on(k,.25,.84,0,'hn_vas');a('rugj2',4.05,-1.9) if 0 else None;c(r,4.4,-1.2,'cu_lan');lit();a('cu_cha',5.45,-2.62)
r=I['two'];a('cu_sgl',6.38,-5.02,t='#8fae9a');lamp(a('cu_nst',5.55,-5.88),.70,t='#d3973c');k=a('lg_dsk',4.66,-5.74) ;a('cu_cha',4.66,-5.05,yaw=D);a('cu_war',4.55,-3.46,yaw=D);a('cu_bas',5.35,-4.35,yaw=40);k=a('toych',3.14 if 0 else 2.98,-3.42,yaw=W) if 0 else None;c(r,5.21,-4.6,'cu_cei');lit();w(r,3,-4.0,1.7,'kite') if 0 else None
# ---- bathrooms
r=I['bath'];a('ps_tub',6.58,-7.10,yaw=90);a('toilet',5.38,-7.65);a('ps_van',4.38,-7.71);w(r,0,4.38,1.66,'th_mir');a('bmat',5.60,-6.95,yaw=90);w(r,2,4.95,1.30,'towbar');c(r,4.7,-7.0,'cu_cei');lit();w(r,0,3.80,1.95,'cu_sco');lit();w(r,0,4.96,1.95,'cu_sco');lit();w(r,0,5.95,.75,'bt_hold') if 0 else None
r=I['bathg'];a('ct_shwr',6.56,-8.56,yaw=E);a('toilet',5.20,-9.43);a('psink',4.05,-9.52);w(r,0,4.05,1.60,'th_mir');a('bmat',5.75,-8.62,yaw=90);w(r,2,4.55,1.30,'towbar');c(r,4.7,-8.95,'cu_cei');lit();w(r,0,3.50,1.95,'cu_sco');lit();w(r,0,4.60,1.95,'cu_sco');lit()
# ---- the dining room
r=I['din'];k=a('lg_tab',-2.55,-9.85);on(k,-.52,.75,0,'cu_foo');on(k,.50,.75,0,'cu_jug');on(k,.02,.75,.02,'lg_fru');[a('cu_cha',-2.55+x,-9.85+s*.80,yaw=0 if s<0 else D) for s in(-1,1) for x in(-.58,0,.58)];[a('cu_arm',-2.55+s*1.28,-9.85,yaw=W if s<0 else E) for s in(-1,1)];c(r,-2.55,-9.85,'cu_chd');lit();k=a('lg_sid',-5.46,-9.9,yaw=W);lamp(k,.96,-.5);on(k,.45,.96,0,'cu_jug') if 0 else on(k,.45,.96,0,'hn_vas');a('cu_scr',-4.55,-11.15);a('ppalm',-5.02 if 0 else 1.62,-8.95 if 0 else -10.62) if 0 else None;k=a('cu_cen',1.35,-9.75) if 0 else None;a('de_gra',2.33,-10.0 if 0 else -9.90,yaw=E);a('cu_rok',1.25,-10.45 if 0 else -10.60,yaw=60);a('mlemt',-5.25,-8.60)
# ---- kitchen
r=I['kit'];TK='#4f8489';[a('cu_kit',x,-14.09,t=TK) for x in(3.16,4.07,5.91)];B=top();a('cu_snk',4.99,-14.09,t=TK);k=B-2;on(k,0,.90,-.02,'caniset');on(k+1,-.05,.90,0,'cu_caf') if 0 else None;on(k+2,.05,.90,-.03,'gr_bas')
a('fridge',6.58,-13.00,yaw=E) ;a('cu_kit',6.69,-12.08,yaw=E,t=TK);k=top();on(k,0,.90,0,'lg_fru',90);a('tb_stv',6.67,-11.30,yaw=E,t='#ece4d0');lit() if 0 else None;w(r,3,-11.30,2.10,'hd_can');a('cu_kit',6.69,-10.52,yaw=E,t=TK)
k=a('cu_cen',4.55,-11.85);on(k,.08,.74,.05,'cu_jug');[a('cu_cha',4.55+x,-11.85+z,yaw=y) for x,z,y in((-.66,0,W),(.66,0,E))];c(r,4.6,-12.0,'lg_pen');lit();w(r,2,4.3,1.75,'lg_hng',t='#7fa3b5');w(r,0,3.45,1.72,'ri_pan') if 0 else None
# ---- laundry, water and power
r=I['laun'];a('cu_wsh',-4.42,-14.06);w(r,1,-12.45,1.45,'epanl');w(r,1,-13.25,1.55,'tankl');a('washer',-5.42,-12.02,yaw=W);on(top(),0,.85,0,'deterg');a('ptank',-5.42,-12.85 if 0 else -12.95,yaw=W) if 0 else None;a('steelsh',-4.25,-11.89,yaw=D);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'cansv'),(.27,.64,0,'toolb'),(0,1.15,0,'pcrate'),(0,1.65,0,'pcrate2')]);a('broom',-3.32,-12.15,yaw=E);a('hn_pmp',-5.45,-12.72,yaw=W);c(r,-4.4,-13.0,'cu_cei');lit();w(r,0,-3.55,2.0,'cu_sco');lit();a('wbasket',-3.42,-14.12)
c(I['stair'],-6.4,-7.0,'cu_cei');lit();w(I['stair'],1,-7.9,2.0,'cu_sco');lit()
# ---- the patio and its galleries
k=a('cu_jar',-6.35,-5.55);a('cu_jar',-6.35,-1.75);a('an_ger',-6.45,-3.65,yaw=W);a('mboug',-6.72,-4.60,yaw=W);a('mboug',-6.72,-2.70,yaw=W);a('ps_ort',-.15,-5.55);a('ps_ort',-.15,-1.75);a('ppalm',-1.55 if 0 else -.35,-3.65)
r=I['gf'];a('cu_rok',-4.28,.12,yaw=D);a('cu_rok',-3.22,.12,yaw=D);k=a('lg_nst',-3.75,.42,yaw=D);on(k,0,.66,0,'cu_jug') if 0 else None;[c(r,x,-.16,'cu_lan') for x in(-5.3,-2.2,.9)];[lit() for _ in(0,)];a('ferns',-.65,.10);a('cu_jar',2.15,.25);w(r,1,-.16,2.0,'lg_owl') if 0 else None
r=I['gr'];a('cu_arm',2.18,-3.10,yaw=E);a('cu_arm',2.18,-3.86,yaw=E);[c(r,1.70,z,'cu_lan') for z in(-2.35,-5.0)]
r=I['gb'];[c(r,x,-7.25,'cu_lan') for x in(-4.2,-1.55,1.1)];a('ferns',-2.88,-7.44);a('cu_cha',-.38,-7.72);a('an_ger',-.1 if 0 else 2.1,-6.90 if 0 else -6.78,yaw=180) if 0 else None
# ---- the service yard
a('dryrk',-1.95,-12.25,yaw=90);a('tlemo',.35,-13.6) if 0 else a('mlemt',2.05,-13.9);a('cu_jar',-2.52,-13.95);a('bikea',1.55,-12.2,yaw=90) if 0 else None;a('potcl',-1.55,-14.15);a('mherb',-.95,-14.15)
# ---- the room on the roof and the terraces
H.y=T;r=I['mir'];a('lg_dsk',-3.75,-12.70,yaw=E);a('cu_arm',-4.50,-12.70,yaw=W);a('easel',-4.15,-10.55,yaw=-60);k=a('booklow',-4.95,-14.15,t=DK);on(k,-.45,.76,0,'cu_hat');a('lg_eas',-5.05,-7.10,yaw=D,t='#e8dcc0');k=a('lg_nst',-4.20 if 0 else -5.72,-6.72,yaw=D) if 0 else None;c(r,-4.7,-12.59,'cu_cei');lit();c(r,-4.7,-8.2,'cu_cei');lit();a('cu_tre',-3.78,-6.88 if 0 else -11.55,yaw=E) if 0 else None;w(r,2,-5.95 if 0 else -4.1,1.5,'cu_til') if 0 else None
k=a('bistro',-3.9,3.2);on(k,0,.74,0,'cu_jug');[a('cu_cha',-3.9+s*.74,3.2,yaw=W if s<0 else E) for s in(-1,1)];a('hammk',.3,5.9);a('lounger',4.6,3.3,yaw=90);a('lounger',5.6,3.3,yaw=90);a('ppalm',-6.0,7.3);a('ppalm',6.0,7.3);a('an_ger',-6.3,.2,yaw=W);a('ps_ort',6.3,-.3);a('vn_lan',-2.3,1.2);a('vn_lan',2.6,1.2);a('vn_lan',5.7,-4.3);a('vn_lan',5.9,-11.0);a('vn_lan',-.1,-7.3);a('ps_ort',6.25,-7.2);a('mlemt',6.35,-2.4);a('gd_hrb',5.2,-9.4);a('mboug',-2.9,-7.9,yaw=W);k=a('an_ger',-.1,-10.95);a('jo_tnk',6.2,-13.55);a('dryrk',4.3,-13.6)
H.doors(('drwsix','#8a6a4c'),('drlou','#6f9a9c'),('drlou','#6f9a9c'),extra={})
H.save()
