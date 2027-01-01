"""Furnishes the Seoul courtyard hanok -> site/start_hanok.json"""
from startlib import *
H=House('hanok');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};M=H.M;L0=M.L0;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);rr=lambda k:(setattr(H,'y',H.R[I[k]][8]),I[k])[1]
IG,RO,SG,OC,CR,PL,GY='#3f5a78','#b9473c','#6d8a5c','#d9a441','#e9e3d4','#8a5f7d','#4a4f55';WT,DK='#ffffff','#7a5b45'
IN_=[q[0] for q in H.R[:15]];PAPR=['paint','#f0e9d9'];OIL=['smooth','#d9bd84'];MAR=['w_oak','#8f8274']
for k in IN_:H.paint(k,PAPR)
for k,v in dict(hall='#f1ebdd',main='#eee4cd',two='#e6e6d6',three='#efe2c6',study='#ece5d3',gate='#e6e0d2',shed='#dcd6c8',shedr='#dcd6c8',boil='#dedad0').items():H.paint(k,['paint',v])
for k,v in dict(bath='#dfe6e0',bathb='#e9e4d6').items():H.paint(k,['square',v])
H.paint('laun',['paint','#e6e8de'])
FL=dict(hall=MAR,verl=MAR,verr=MAR,kitchen=MAR,bath=['hexa','#d8ddd6'],bathb=['hexa','#e3ddcc'],laun=['sqtil','#cfc6b4'],boil=['concr','#aaa59b'],gate=['bluest','#a6a49d'],shed=['concr','#a9a398'],shedr=['concr','#a9a398'],stoop=['bluest','#a6a49d'],court=['gsand','#cdb895'] if 0 else ['concr','#bdb09a'],back=['bluest','#a6a49d'])
for q in H.R:H.S[q[0]+'.5']=FL.get(q[0],OIL)
H.ceil(' '.join(IN_),['paint','#f3ecdc'])
H.S.update({'ext.0':['smooth','#efe9da'],'ext.1':['brick','#8f8a84'],'ext.2':['slate','#6b7178'],'ext.3':['ashlar','#b9b1a3'],'ext.4':['paint','#efe9da']})
pen=lambda x,z:(a('hi_pen',x,z,3.27,ab=True),lit())
# ---- the gate: the way in between two small stores
r=rr('gate');c(r,0,5.45,'hi_cei');w(r,0,0,1.6,'hooks') if 0 else None
r=rr('shed');a('bikea',-2.43,5.45);a('umbst',-1.42,4.50);w(r,2,-1.75,1.55,'hooks');c(r,-2.0,5.45,'hi_cei')
r=rr('shedr');k=a('steelsh',2.53,5.45,yaw=E);[on(k,x,y,0,i) for x,y,i in((-.27,.13,'toolb'),(.26,.13,'bin'),(-.25,.64,'wcan'),(.20,.64,'pcrate2'),(-.2,1.15,'cardb'),(.28,1.15,'basket'))];a('laddr',1.66,4.42);c(r,2.0,5.45,'hi_cei')
# ---- the wooden hall
r=rr('hall');a('hi_sof',-2.45,-7.58,t=CR);k=a('hi_tea',-2.45,-6.62);on(k,-.28,.36,0,'hi_tea2');on(k,.42,.36,.02,'gr_app') if 0 else on(k,.42,.36,.02,'hi_cel');a('hi_arm',-3.52,-6.55,yaw=W,t=IG) if 0 else None;[a('hi_cus',-2.45+x,-5.98,yaw=D,t=t) for x,t in((-.36,IG),(.36,RO))]
k=a('hi_tab',2.38,-6.62);[a('hi_din',2.38+x,-6.62+s*.66,yaw=N if s<0 else D,t=SG) for x in(-.48,.48) for s in(-1,1)];on(k,-.40,.755,0,'hi_dsh');on(k,.40,.755,.05,'hi_bib')
a('hi_bad',-2.10,-4.72,yaw=90);[a('hi_cus',-2.10+s*.66,-4.72,yaw=W if s<0 else E,t=t) for s,t in((-1,OC),(1,SG))] if 0 else [a('hi_cus',-2.10,-4.72+s*.56,yaw=0,t=t) for s,t in((-1,OC),(1,SG))]
k=a('hi_sob',2.10,-4.70);on(k,0,.30,0,'hi_mon') if 0 else on(k,0,.30,0,'kettle');[a('hi_cus',2.10+s*.58,-4.70,yaw=0,t=t) for s,t in((-1,RO),(1,IG))]
pen(-2.45,-5.89);pen(2.38,-5.89);pen(0,-5.89)
w(r,1,-7.0,1.62,'hi_pat');w(r,3,-7.1,1.65,'a_orchrd')
# ---- the big bedroom: bedding on the warm floor
r=rr('main');a('hi_yo',-5.85,-5.55,t=IG);a('hi_lmp',-4.82,-6.32);lit();a('hi_lmp',-6.90,-6.32);lit();a('hi_war',-6.38,-4.12,yaw=D);k=a('hi_mun',-5.62,-7.82);on(k,-.45,.44,0,'hi_mon');on(k,.50,.44,0,'books',5);a('hi_ban',-6.94,-7.22,yaw=W);a('hi_non',-4.38,-7.28,yaw=E);a('hi_cus',-5.55,-7.15,t=RO);w(r,3,-6.28,1.62,'a_pinkfl') if 0 else None;c(r,-5.6,-5.9,'hi_cei')
# ---- the kitchen
r=rr('kitchen');KT='#8fa39a';a('tb_stv',-6.87,-3.34,yaw=W);w(r,1,-3.34,1.98,'hd_vis');k=a('hi_kit',-6.87,-2.58,yaw=W,t=KT);on(k,0,.90,0,'caniset');a('hi_snk',-6.87,-1.68,yaw=W,t=KT);k=a('hi_kit',-6.87,-.78,yaw=W,t=KT);on(k,.05,.90,0,'hi_dsh') if 0 else on(k,.05,.90,0,'bread');a('fridge',-5.98,-3.24);a('ko_kim',-4.90,-3.27);k=a('hi_kit',-5.55,.17,yaw=D,t=KT);on(k,0,.90,0,'bs_toi') if 0 else on(k,-.2,.90,0,'gr_app');w(r,2,-5.55,1.76,'hi_hng',t=KT);a('hi_jar',-6.80,.14);a('hi_cus',-5.2,-1.3) if 0 else None;c(r,-5.5,-1.65,'hi_cei')
# ---- the small bathroom
r=rr('bathb');a('ct_shwr',-6.78,1.04);a('toilet',-5.70,1.96,yaw=D);w(r,2,-5.20,.75,'bt_hold');a('psink',-4.66,.87);w(r,0,-4.66,1.62,'bs_mdc');a('bmat',-5.75,1.25,yaw=90) if 0 else None;w(r,2,-4.55,1.3,'towbar');c(r,-5.6,1.45,'hi_cei')
# ---- the study: books, a low desk, music
r=rr('study');[a('booktall',x,2.60,t='#5a4030') for x in(-6.72,-5.80,-4.88)];a('booktall',-7.02,3.56,yaw=W,t='#5a4030')
k=a('hi_dsk',-5.09,7.18,yaw=D);on(k,-.28,.356,0,'hi_lmp');lit();on(k,.12,.346,0,'lap',180) if 0 else on(k,.14,.346,-.02,'bookr',170);a('hi_flc',-5.09,6.42,t=GY);a('keybd',-6.95,4.9,yaw=W);a('hi_din',-6.35,4.9,yaw=E,t=IG)
a('hi_scr',-3.10,5.85,yaw=E);a('hi_gay',-3.62,5.85,yaw=90);a('hi_cus',-4.10,5.85,yaw=90,t=RO);a('hi_jng',-3.55,4.42,yaw=90);a('hi_cus',-4.12,4.42,yaw=90,t=OC)
a('hi_arm',-6.62,6.55,yaw=130,t=SG);a('hi_flo',-7.00,7.20);lit();a('rugj2',-5.35,4.55);c(r,-5.1,4.9,'hi_cei');c(r,-5.1,3.35,'hi_cei') if 0 else None
# ---- the second bedroom
r=rr('two');a('hi_bed',6.10,-5.90,yaw=E,t=SG);[(on(a('hi_nst',6.95,z,yaw=E),0,.455,0,'hi_lmp'),lit()) for z in(-7.05,-4.76)];a('hi_war',5.55,-4.11,yaw=D) if 0 else a('hi_war',4.43,-7.05,yaw=W);k=a('hi_dsk',5.75,-7.78);on(k,-.2,.346,0,'books');on(k,.25,.346,0,'hi_cel') if 0 else None;a('hi_cus',5.75,-7.27,t=OC);a('hi_shv',5.05,-3.98,yaw=D);k=top();on(k,-.15,.81,0,'hi_mon') if 0 else None;on(k,.10,1.14,0,'globew');on(k,-.22,.81,0,'hi_gon');w(r,2,6.1,1.62,'a_lilies');c(r,5.2,-6.1,'hi_cei')
# ---- the bathroom and the laundry
r=rr('bath');a('tub',6.28,-3.18);a('toilet',6.72,-1.54,yaw=D);w(r,2,6.25,.75,'bt_hold');a('bs_wst',5.25,-1.50,yaw=D);w(r,2,5.25,1.68,'bs_mdc');a('bmat',6.1,-2.38);w(r,0,4.8,1.3,'towbar');c(r,5.6,-2.45,'hi_cei')
r=rr('laun');a('washer',6.87,-.74,yaw=E);on(top(),0,.85,0,'deterg');a('dryer',6.87,-.10,yaw=E);a('usink',6.85,.68,yaw=D);k=a('steelsh',5.75,.72,yaw=D);[on(k,x,y,0,i) for x,y,i in((-.27,.13,'basket'),(.26,.13,'bin'),(-.25,.64,'pcrate2'),(.27,.64,'bin'),(0,1.15,'basket'))];a('dryrk',5.55,-.75);c(r,5.6,-.1,'hi_cei')
# ---- the closet with the boiler that warms the floors
r=rr('boil');a('boilr',6.82,1.71,yaw=E);a('ptank',5.85,1.42);w(r,2,5.5,1.5,'epanl');c(r,5.5,1.71,'hi_cei')
# ---- the third bedroom: two small beds and games on the floor
r=rr('three');a('hi_sgl',6.58,3.58,t=OC);k=a('hi_nst',5.72,2.64);on(k,0,.455,0,'hi_lmp');lit();a('hi_yos',4.78,3.55,t=RO)
k=a('hi_dsk',4.75,7.18,yaw=D);on(k,.15,.346,0,'blocks') if 0 else on(k,.15,.346,0,'bookr2',190);a('hi_flc',4.75,6.42,t=IG);a('hi_war',6.90,6.25,yaw=E);k=a('hi_chs',3.18,5.45,yaw=W);on(k,-.25,1.02,0,'hi_jeg');on(k,.10,1.02,0,'hi_gon');a('toych',3.25,4.35,yaw=W);a('bear',3.45,6.95,yaw=35)
a('hi_yut',4.85,5.35);[a('hi_cus',4.75+x,5.35+z,t=t) for x,z,t in((1.05,-.1,SG),)];w(r,1,5.45,1.75,'hi_kte');c(r,5.1,4.9,'hi_cei')
# ---- the two galleries along the court
for k in('verl','verr'):
    r=rr(k);x=-3.48 if k=='verl' else 3.48;[c(r,x,z,'hi_cei') for z in(-2.5,1.1)]
# ---- outside: the step at the gate, the court, the terrace behind
def owl(x,z,y,wl):a('hi_owl',x,z,y,YAW[wl],wl=wl,ab=True);lit()
r=rr('stoop');[owl(s*1.30,6.80,1.38,0) for s in(-1,1)];a('mherb',-2.20,7.2)
r=rr('court');owl(-1.36,-3.58,1.72,0) if 0 else None;[owl(s*1.36,-3.55,1.75,0) for s in(-1,1)];[owl(s*2.75,.19,1.75,1 if s<0 else 3) for s in(-1,1)];a('hi_pyg',1.95,2.75,yaw=90);k=top();on(k,0,.40,-.1,'hi_sob') if 0 else on(k,.35,.40,0,'hi_cus',t=IG);on(k,-.35,.40,.1,'gr_app');a('hi_jrs',-2.18,2.75,yaw=90);a('hi_jar',2.42,-3.16);a('shoer',-1.95,-3.42)
r=rr('back');[owl(s*1.02,-8.20,1.72,2) for s in(-1,1)];a('mherb',1.85,-8.55);a('hi_jar',-1.85,-8.60)
J=lambda p,q:tuple(sorted((I[p],I[q])));WD='#94765a';DKD='#6a4b38'
H.doors(('drmun',WD),('drmun',WD),('drmun',WD),extra={J('gate','stoop'):('drwbrd','#8d6a4c'),J('gate','shed'):('drwbrd','#a98a68'),J('gate','shedr'):('drwbrd','#a98a68'),J('bath','verr'):('drmun',DKD) if 0 else ('drmun',WD)},skip=(J('gate','court'),J('hall','verl'),J('hall','verr')),only=(J('hall','main'),J('hall','two'),J('kitchen','verl')))
H.save()
