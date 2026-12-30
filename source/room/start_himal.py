"""Furnishes the Himalayan farmhouse -> site/start_himal.json"""
from startlib import *
H=House('himal');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,U2=H.M.U,H.M.U2;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
SZ={e['id']:e['s'] for e in __import__('json').load(open('site/catalog.json'))}
IV,RU,IN_,GN,OC='#efe6d3','#7a2f2b','#33506b','#4d6a4f','#b98a3c'
def fill(k,H_,W_,*rows):   # things side by side on the boards of a shelf, from the bottom up
    for y,q in zip(H_,rows):
        g=(W_-sum(SZ[i][0] for i in q))/len(q);x=-W_/2
        for n,i in enumerate(q):x+=g/2+SZ[i][0]/2;on(k,round(x,3),y,.02*(-1)**n,i,yaw=(4,-6,3)[n%3]);x+=SZ[i][0]/2+g/2
STEEL=(.13,.64,1.15,1.65)
# ---- entry hall: the way up, a chest for hats, sticks for the hill paths
r=I['hall'];a('dmat',-.32,3.05);a('hl_sto',-.68,1.55);a('umbst',-.76,.95);w(r,1,.10,1.52,'ct_pegr');a('hl_che',-.655,-.95,yaw=W);on(top(),0,.58,.0,'gr_bas');w(r,1,-.95,1.45,'ky_mir');c(r,-.30,2.4,'hl_cei');c(r,-.30,-1.6,'hl_cei')
# ---- the weaving room: the loom by the west windows, yarn on the shelves, a wheel to spin on
r=I['weave'];a('hl_lom',-3.70,1.72,yaw=W);a('hl_sto',-2.58,1.72);a('spinw',-1.62,-.18,yaw=-35);a('pl_wol',-2.35,-.42);k=a('pshelf',-1.30,1.12,yaw=E);a('hu_bsk',-1.42,3.25);w(r,0,-2.45,1.50,'hl_sha');a('hl_che',-2.55,3.26,yaw=D);on(top(),-.20,.58,0,'hl_fol');on(top()-1,.32,.58,0,'st_yrn');a('rugw2',-2.2,1.35,yaw=90,t=OC);c(r,-2.6,1.4,'hl_cei');c(r,-1.9,2.9,'hl_cei')
# ---- wool and grain
r=I['stor'];a('wm_bin',-3.82,-3.30);k=a('steelsh',-3.29,-1.95,yaw=E);fill(k,STEEL,1.02,('hu_bsk','gr_bas'),('basket','basket'),('wbas2','wbas2'),('jarp','jarr','jarc'));a('hl_bas',-4.28,-1.45);a('je_spk',-4.24,-2.45,yaw=W);c(r,-3.8,-2.3,'hl_cei')
# ---- downstairs bathroom
r=I['bath'];a('lh_toi',-2.55,-3.24);a('lh_van',-1.57,-1.29,yaw=D);w(r,2,-1.57,1.60,'ky_mir');a('wl_rai',-2.44,-1.50,yaw=W) if 0 else a('ct_shwr',-2.49,-1.44,yaw=W);a('bmat',-1.80,-1.90);w(r,3,-1.80,1.25,'towbar');c(r,-1.95,-2.4,'hl_cei')
# ---- boots and coats
r=I['boots'];a('hl_cup',2.05,1.25);a('lo_bnc',4.38,1.95,yaw=E);w(r,3,1.30,1.50,'hooks');w(r,2,1.90,1.55,'wd_peg');a('shoer',1.95,3.42,yaw=D);a('hl_bas',4.22,3.22);a('dmat',2.0,2.55,yaw=90);a('hl_app',3.05,3.36,yaw=D);c(r,2.8,2.3,'hl_cei')
# ---- laundry and heating room
r=I['mech'];a('wheat2',4.27,-3.28,yaw=E);a('boilr',4.20,-.72,yaw=E);k=a('washer',2.05,-3.24);a('dryer',2.68,-3.24);on(k,0,.85,0,'deterg');a('usink',3.42,-3.30);w(r,1,-1.75,1.45,'epanl');k=a('steelsh',1.92,.59,yaw=D);fill(k,STEEL,1.02,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('wbasket','gbox'),('wire',));a('dryrk',2.35,-1.15,yaw=90);c(r,2.4,-2.2,'hl_cei');c(r,3.6,-.2,'hl_cei')
# ---- middle landing: shawls on the rail, a chest under the window
H.y=U
r=I['landu'];w(r,1,.55,1.42,'hl_sha');a('hl_che',.15,3.30,yaw=D);on(top(),-.18,.58,0,'hl_fol');on(top()-1,.34,.58,0,'ct_jarf');a('hl_sto',-.70,-.50);c(r,-.35,1.6,'hl_cei');c(r,-.35,-2.3,'hl_cei')
# ---- main bedroom
r=I['main'];a('hl_bed',-2.86,.78,t=IV);[(a('hl_nst',x,-.08),on(top(),0,.56,0,'ct_lamp'),lit()) for x in(-4.06,-1.66)];a('hl_chd',-4.33,2.86,yaw=W);on(top(),.22,.86,0,'ct_jarf');on(top()-1,-.25,.86,0,'gr_bas');w(r,1,2.86,1.52,'ky_mir');a('rugw2',-2.86,2.62,t=IN_);a('hl_sto',-2.83,3.28);c(r,-2.8,2.3,'hl_cei')
# ---- family bathroom
r=I['bathu'];a('lh_tub',-4.17,-1.32,yaw=90);a('lh_toi',-3.35,-1.82);a('lh_van',-2.35,-.75,yaw=D);w(r,2,-2.35,1.60,'ky_mir');a('bmat',-3.45,-1.10,yaw=90);w(r,0,-2.35,1.25,'towbar');c(r,-2.7,-1.3,'hl_cei')
# ---- quilts and trunks
r=I['dress'];a('hl_cup',-4.31,-2.94,yaw=W);a('hl_che',-2.87,-3.30);on(top(),0,.58,0,'hl_fol');a('hl_chd',-3.05,-2.54,yaw=D) if 0 else a('ct_ladd',-3.05,-2.45,yaw=D);w(r,2,-1.95,1.55,'hooks');a('trunk' if 'trunk' in SZ else 'hl_bas',-1.75,-3.30);c(r,-2.6,-2.95,'hl_cei')
# ---- second bedroom, with the closet behind it
r=I['two'];a('hl_be2',3.42,2.98,yaw=E,t=GN);a('hl_nst',4.30,2.10,yaw=E);on(top(),0,.56,0,'ct_lamp');lit();a('lh_dsk',3.82,1.30);on(top(),-.18,.76,.08,'books');a('hl_chr',3.72,1.86,yaw=D,t=GN);a('hl_sto',1.62,3.34);w(r,1,1.55,1.40,'wd_peg');a('rugw1',2.75,2.10,t=OC);c(r,2.7,2.1,'hl_cei')
r=I['linen'];k=a('steelsh',4.02,.27);fill(k,STEEL,1.02,('gr_bas','gr_bas'),('throw','throw'),('throw','throw'),('wbasket','wbasket'));a('hl_bas',1.72,.42);c(r,2.7,.43,'hl_cei')
# ---- third bedroom: two beds
r=I['three'];a('hl_be2',3.42,-.76,yaw=E,t=RU);a('hl_be2',3.42,-2.96,yaw=E,t=IN_);a('hl_nst',4.30,-1.86,yaw=E);on(top(),0,.56,0,'ct_lamp');lit();a('hl_chd',1.64,-1.30,yaw=W);on(top(),-.15,.86,0,'bear');on(top()-1,.28,.86,0,'books');w(r,1,-1.30,1.45,'ky_mir');a('toych',2.55,-1.86,yaw=0);c(r,2.6,-1.9,'hl_cei')
# ---- top floor: the winter room, everything round the stove
H.y=U2;P=H.M.PIPE
r=I['great'];a('hl_stv',P[0]-.17,P[1]+.12);lit();a('th_log',-3.30,-3.22);a('rugw',-2.5,-1.35,t='#e9dcc4');a('hl_sof',-2.45,-.40,yaw=D,t=IV);t=a('hl_low',-2.45,-1.52);on(t,.28,.38,.02,'hl_nut');on(t,-.25,.38,0,'books');a('hl_arm',-4.02,-1.05,yaw=W+12,t=RU);a('hl_arm',-.92,-1.40,yaw=E-10,t=GN)
a('hl_cup',-4.32,-.12+.02,yaw=W) if 0 else None
t=a('hl_tab',-3.38,1.90,yaw=90);[a('hl_chr',-3.38+q*.70,1.90+z,yaw=W if q<0 else E,t=IV) for q in(-1,1) for z in(-.57,0,.57)];on(t,0,.76,0,'ct_jarf');on(t,-.45,.76,.05,'gr_app')
a('hl_che',-.08,3.28,yaw=D);on(top(),.15,.58,0,'hl_fol');a('da_rok',-.75,2.05,yaw=-150);a('pl_wol',.40,2.52);a('hl_fol',.92,3.25,yaw=D);w(r,0,.72,1.55,'hl_sha') if 0 else w(r,3,1.05,1.50,'a_orchrd');w(r,1,-.35,1.55,'a_wheat');c(r,-2.45,-1.45,'hl_lan');c(r,-3.38,1.90,'hl_lan');c(r,-.6,2.6,'hl_lan')
# ---- the kitchen: an iron cookstove, an open rack of shining pots, a low table to eat at
r=I['kitchen'];a('og_rng',3.72,-.60);lit();a('lo_snk',4.27,.875,yaw=E);a('lo_bas',4.28,.12,yaw=E);a('lo_bas',4.28,1.63,yaw=E);a('lo_drw',4.28,2.19,yaw=E);k=a('hl_dre',1.57,-.29,yaw=W);a('lh_frg',1.77,.92,yaw=W);t=a('hl_low',2.92,2.28);[a('hl_sto',2.92+x,2.28+z) for x,z in((-.30,-.56),(.30,-.56),(-.30,.56),(.30,.56))];on(t,0,.38,0,'teapo');on(t,.32,.38,.05,'bread');on(t,-.30,.38,0,'hl_nut') if 0 else None
on(5 if 0 else [i for i,x in enumerate(H.L) if x[1]=='lo_bas'][-1]+1,0,.90,.05,'kc_mor');w(r,3,2.45,1.62,'da_dry');a('mherb',2.32,3.42,yaw=D,y=0) if 0 else None;c(r,2.92,2.28,'hl_lan');c(r,3.2,.15,'hl_lan')
r=I['pantry'];k=a('steelsh',4.02,-1.83);fill(k,STEEL,1.02,('wm_pot' if 'wm_pot' in SZ else 'crate','jarl'),('jarr','jarp','jarc','honey'),('jam','sb_jar'),('basket','basket'));a('hl_app',2.95,-1.93);a('je_spk',1.80,-1.60,yaw=W);c(r,2.7,-1.6,'hl_cei')
r=I['wc'];a('lh_toi',4.26,-2.80,yaw=E);a('lo_wst',2.14,-3.27);w(r,0,2.14,1.62,'ky_mir');w(r,2,3.0,1.25,'towbar');a('bmat',2.2,-2.72);c(r,2.8,-2.9,'hl_cei')
# ---- the gallery: stools against the wall, apples, baskets, washing
r=I['gal'];a('hl_chr',-4.0,4.06,yaw=N,t=OC);a('hl_chr',-3.0,4.06,yaw=N,t=OC);a('hl_nst',-3.5,4.02);on(top(),0,.56,0,'teapo');a('hl_sto',2.0,4.0);a('hl_sto',2.6,4.0);a('hl_app',.9,3.95);a('mherb',-.6,3.92)
r=I['gall'];a('hl_bas',-5.05,1.2);a('hl_sto',-5.0,.4);w(r,3,-.75,1.5,'da_dry') if 0 else None
r=I['galr'];a('hl_sto',5.02,2.2);a('hl_bas',5.05,-1.2)
r=I['galb'];a('hl_app',1.4,-3.98);a('hl_sto',-3.0,-4.02)
# ---- front step and courtyard
H.y=0
a('dmat',-.32,4.12);a('hl_bas',.52,4.05) if 0 else None
a('farmt',-1.75,-5.55);[a('hl_chr',-1.75+x,-5.55+q*.70,yaw=N if q<0 else D,t=OC) for q in(-1,1) for x in(-.55,.55)];a('af_wod',1.75,-4.08);a('dryrk',1.55,-6.15,yaw=20);a('mherb',-2.7,-4.05);a('mherb',-1.9,-4.05)
FT,WP='flagt','widep'
H.floor(hall=FT,weave=WP,stor=FT,bath='slate',boots=FT,mech='concr',landu=WP,main=WP,bathu='slate',dress=WP,two=WP,three=WP,linen=WP,great=WP,kitchen=WP,pantry=WP,wc='slate',porch='bluest',terr='bluest',gal='cedar',gall='cedar',galr='cedar',galb='cedar')
CB=['shiplap','#cf9b68'];P_=lambda r,t:H.paint(r,['paint',t])
P_('hall landu','#efe3cd');P_('weave','#e8d3ae');P_('stor pantry linen','#e9dcc3');P_('boots mech','#e7dcc6');P_('bath','#d5ddd2');P_('bathu','#cfdad8');P_('wc','#dcdcc9');P_('main','#c9d1c0');P_('two','#e6cfa3');P_('three','#c5d2d6');H.paint('dress great',CB);P_('kitchen','#efe2c8')
H.ceil('hall weave stor boots landu main dress two three linen great kitchen pantry bath bathu wc',['widep','#dcb78e']);H.ceil('mech',['paint','#efe9da'])
for q in('gal','gall','galr','galb'):H.S[q+'.4']=['cedar','#b98a60']
H.S['ext.0']=['cedar','#b98256'];H.S['ext.1']=['cedar','#b98256'];H.S['ext.2']=['rslate','#a9adaf'];H.S['ext.3']=['dryst',None];H.S['ext.4']=['cedar','#8a5a3a']
H.doors(('drwdia','#a5794f'),('drwbrd','#a5794f'),('drwbrd','#b58a5e'))
H.save()
