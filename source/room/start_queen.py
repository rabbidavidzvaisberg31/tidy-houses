"""Furnishes the Queenslander -> site/start_queen.json"""
from startlib import *
H=House('queen');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);LO=H.M.L
OK,WN,IV,SG,GR='#b98f62','#7d5b3e','#f1e7d2','#7f8a63','#3f5a48'
STEEL=(.13,.64,1.15,1.65)
def shelf(x,z,yaw,*rows):
    k=a('steelsh',x,z,yaw=yaw)
    for y,q in zip(STEEL,rows):[on(k,-.51+1.02*(n+.5)/len(q),y,0,e) for n,e in enumerate(q)]
def cei(r,x,z,i='sc_flu'):c(I[r],x,z,i)
def nst(x,z,yaw):a('no_nst',x,z,yaw=yaw,t=OK);on(top(),0,.58,0,'gr_lam');lit()
# ---- hall
r=I['hall'];a('bs_tre',.65,.75,yaw=E,t=OK);a('rugj5',0,1.9,yaw=90);w(r,1,2.5,1.60,'a_calmse');w(r,1,-.4,1.60,'a_shore');a('ferns',-.62,-2.90) if 0 else None;cei('hall',0,3.2);cei('hall',0,-.6)
# ---- sitting room
r=I['sitting'];a('rugj',3.25,2.95);a('sc_sof',3.25,1.20,yaw=N,t=SG);k=a('qu_tea',3.25,2.75);on(k,0,.62,0,'qu_pav');a('cn_wch',1.62,1.75,yaw=60,t=IV) if 0 else a('sc_arm',1.60,4.35,yaw=125,t=IV);a('sc_arm',4.95,4.35,yaw=235,t=IV);a('qu_bkc',1.75,.90,yaw=N) if 0 else None
k=a('piano',5.22,.98+.35,yaw=E) if 0 else None;a('cn_rad',4.98,.98,yaw=N);w(r,3,4.15,1.65,'a_vethe') if 0 else None;w(r,0,3.25 if 0 else 1.45,1.60,'qu_lea');cei('sitting',3.25,2.85,'sc_pen')
# ---- dining room
r=I['dining'];k=a('qu_tab',3.30,-1.20);[a('qu_chr',3.30+x,-1.20+s*.78,yaw=N if s<0 else D) for s in(-1,1) for x in(-.52,.52)];[a('qu_chr',3.30+s*1.22,-1.20,yaw=W if s<0 else E) for s in(-1,1)];on(k,0,.76,0,'qu_man');on(k,-.55,.76,.05,'qu_lam')
k=a('qu_sid',1.30,-.30,yaw=W);[a('hv_low',5.2,-2.85) for _ in() ];a('qu_bkc',4.55,-2.96,yaw=N);w(r,0,1.55,1.62,'a_lilies');cei('dining',3.30,-1.20,'sc_pen')
# ---- kitchen
r=I['kitchen'];a('vstove',4.85,-7.18,yaw=N);lit();a('lh_snk',3.60,-7.26,yaw=N);k=a('lo_bas',2.80,-7.27,yaw=N,t=IV);on(k,0,.90,0,'jarp');k=a('lo_bas',2.15,-7.27,yaw=N,t=IV);on(k,0,.90,0,'bread');a('lh_frg',5.18,-4.35,yaw=E) if 0 else a('lh_frg',1.98,-5.25,yaw=W)
a('gr_dre',4.30,-3.60,yaw=D,t=OK);k=a('sc_tb2',3.75,-5.25,t=OK);[a('gr_lad',3.75+q*.62,-5.25+s*.66,yaw=N if s<0 else D,t=OK) for q in(-.5,.5) for s in(-1,1)];on(k,.2,.76,0,'gr_bas');a('hv_cup',2.1,-3.62,yaw=D) if 0 else None;w(r,3,-4.35,1.70,'telcl' if 0 else 'clock');cei('kitchen',3.6,-6.1);cei('kitchen',3.6,-4.4)
# ---- main bedroom
r=I['main'];a('no_bed',-3.40,3.90,yaw=N);nst(-4.72,2.88,N);nst(-2.08,2.88,N);a('qu_war',-1.32,6.0 if 0 else 4.95,yaw=E) if 0 else a('qu_war',-1.62,4.98 if 0 else 2.95,yaw=N) if 0 else None;k=a('no_drs',-5.30,3.45,yaw=W,t=OK) if 0 else a('qu_war',-5.28,6.10,yaw=W);a('rugj1',-3.3,5.85);a('cn_wch',-1.55,5.0,yaw=235,t=IV) if 0 else a('wrock',-1.60,4.95 if 0 else 4.95,yaw=230);w(r,3,3.0,1.6,'a_seasid') if 0 else w(r,1,3.3,1.65,'a_seasid');cei('main',-3.3,5.3,'sc_pen');c(r,-3.4,3.3,'smokd') if 0 else None
# ---- second bedroom
r=I['two'];[a('ec_be2',x,.20 if 0 else .20,yaw=N) for x in(-4.75,-2.95)];nst(-3.85,-.65,N);k=a('vdres' if 0 else 'no_drs',-2.2,2.18,yaw=D,t=OK);a('trunkx',0,0) if 0 else a('no_trk',-4.0,2.12,yaw=D);on(top(),0,.57,0,'ct_quil');a('rugj1',-3.8,1.35) if 0 else None;w(r,0,-1.60,1.55,'a_sunfl');cei('two',-3.3,.8)
# ---- bathroom
r=I['bath'];a('lh_tub',-4.70,-2.75,yaw=N);a('lh_toi',-5.22,-1.45 if 0 else -1.42,yaw=W);a('lh_van',-3.35,-1.31,yaw=D,t=IV);w(r,2,-3.35,1.72,'hv_mir',t=OK);a('ct_shwr',-2.55,-2.76,yaw=N);a('bmat',-3.35,-2.10);w(r,2,-2.35,1.25,'towbar');cei('bath',-3.3,-2.1,'bs_cei')
# ---- sewing and guest room
r=I['three'];a('ec_be2',-5.02,-4.42,yaw=D) if 0 else a('ec_be2',-4.98,-4.45,yaw=D);nst(-4.05,-3.60,D);a('treadl',-5.30,-6.90 if 0 else -6.95,yaw=W);a('qu_chr',-4.62,-6.95,yaw=E,t=OK);a('hv_cup',-3.34,-4.55 if 0 else -4.75,yaw=E,t=OK) if 0 else a('ironb',-3.30,-5.2,yaw=90);on(top(),.2,.91,0,'iron') if 0 else None;w(r,3,-4.2,1.55,'a_basket');cei('three',-4.3,-5.5)
# ---- back hall
r=I['back'];a('ferns',1.18,-3.62);w(r,3,-5.0,1.55,'qu_lea') if 0 else w(r,3,-5.05,1.55,'a_boating');a('rugj5',.0,-5.6,yaw=90);a('shoer',1.30,-7.30,yaw=E) if 0 else a('ps_hat',1.18,-7.28,t=OK);cei('back',-.2,-4.6);cei('back',-.2,-6.7)
# ---- sleep-out
r=I['sleep'];a('ec_be2',7.40,-6.45,yaw=N);a('no_nst',6.55,-7.30,t=OK);on(top(),0,.58,0,'books');a('surfr',5.90,-4.1,yaw=W) if 0 else a('surfb',7.62,-3.55,yaw=D);w(r,1,-6.7,1.55,'cg_bik') if 0 else w(r,1,-6.9,1.55,'dartb');cei('sleep',6.9,-5.2,'bs_cei')
# ---- verandahs
a('qu_squ',3.25 if 0 else 4.65,6.15,yaw=N,t=OK);a('qu_squ',6.55,6.15,yaw=N,t=OK);k=a('qu_tea',5.62,6.05);on(k,0,.62,0,'qu_lam');a('cn_wsf',2.05,5.62,yaw=N,t=IV);a('dmat',0,5.45);r=I['ver'];w(r,0,5.30,1.75,'qu_elk');c(r,3.4,6.4,'no_gas');c(r,.1,6.4,'no_gas');c(r,6.9,5.9,'fanrat')
r=I['vers'];a('wrock',7.35,2.55,yaw=E,t=IV);a('wrock',7.35,.75,yaw=E,t=IV);a('no_nst',7.45,1.65,t=OK);on(top(),0,.58,0,'pfern') if 0 else on(top(),0,.58,0,'books2');c(r,6.9,4.0,'no_frn');c(r,6.9,-.2,'no_gas');w(r,1,.75,1.75,'qu_elk')
# ---- below
H.y=LO
r=I['rump'];a('pingp',.0,-4.35 if 0 else -4.55);a('cg_crs',1.70,-6.6,yaw=E) if 0 else None;w(r,3,-6.3,1.45,'dartb');a('sc_sof',-.2,-7.12,yaw=N,t=GR) if 0 else a('sc_sf2',1.38,-6.9 if 0 else -6.95,yaw=E,t=GR);cei('rump',.0,-6.4,'bs_cei') ;cei('rump',.0,-3.4,'bs_cei');k=a('de_gra',1.62,-2.05 if 0 else -2.4,yaw=E)
r=I['laun'];a('qu_tub',-4.33,-4.75,yaw=D);k=a('washer',-5.24,-5.20 if 0 else -5.35,yaw=W);on(k,0,.85,0,'deterg');a('dryer',-5.24,-6.02 if 0 else -6.05,yaw=W);a('hamper',-5.32,-7.28 if 0 else -7.28);a('qu_saf',-3.40,-5.25 if 0 else -5.60,yaw=E);cei('laun',-4.3,-6.2,'bs_cei')
r=I['mech'];a('wheat2',-5.26,-3.95,yaw=W);w(r,2,-4.1,1.45,'epanl') if 0 else w(r,0,-4.3,1.45,'epanl');shelf(-3.32,-3.65,E,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('wbasket','gbox'),('wire',));cei('mech',-4.3,-2.7,'bs_cei')
r=I['shop'];a('ws_ben',3.8,-7.15,yaw=N);cei('shop',3.8,-6.0,'bs_cei');cei('shop',3.8,-3.2,'bs_cei');w(r,3,-6.55,1.55,'ws_pbt');a('bikea',2.55,-6.6);shelf(5.28,-2.75,E,('cbinl','cbinl'),('ws_pnt','ws_pnt','ws_pnt'),('toolb','gbox'),('wire',))
# under the house and behind it
a('cf_ham',-3.55,1.0,yaw=0,t=None) if 0 else a('cf_ham',-3.45,2.6);a('wrock',-5.0,.2,yaw=40);a('cn_wsf',-3.7 if 0 else -2.2,-.95,yaw=N,t=IV);a('bikek',1.8,-.55,yaw=70);r=I['under'];c(r,-3.3,2.3,'bs_cei') if 0 else None
H.y=0
FL=['plank','#c99a66']
for q in 'hall sitting dining kitchen main two three back'.split():H.S[q+'.5']=['widep','#c29a6c']
H.S['bath.5']=['hexa',None]
VJ='beadb'
for q in H.R[:10]:
    for k in range(4):H.S[f'{q[0]}.{k}']=[VJ,None]
    H.S[q[0]+'.4']=['paint','#f6f2e8']
T_=dict(sitting='#dfe5d8',dining='#e9dfc6',main='#d8e2e2',two='#e8e3d2',three='#ecdcd4',kitchen='#e6e8d6',bath='#d6e4e0',sleep='#dbe6e6')
for q,t in T_.items():
    for k in range(4):H.S[f'{q}.{k}']=[VJ,t]
for q in 'rump laun mech shop'.split():
    H.S[q+'.5']=['polconc','#c9c6bd'];H.S[q+'.4']=['paint','#efe9dc']
    for k in range(4):H.S[f'{q}.{k}']=['beadb','#eee8da']
for q in 'under byard'.split():H.S[q+'.5']=['concr','#b9b2a4']
for q in 'ver vers sleep deck'.split():H.S[q+'.5']=['silverd','#cfc0a8']
H.S['ext.0']=['clap','#dfe3d2'];H.S['ext.1']=['clap','#e6dfcd'];H.S['ext.2']=['corrug','#94513f'];H.S['ext.4']=['paint','#f5f1e6'];H.S['ext.6']=['concr',None]
J=lambda a,b:(I[a],I[b])
H.doors(('drgla','#f4f0e4'),('drgla','#f4f0e4'),('drpan','#f4f0e4'),extra={J('hall','ver'):('drpan',GR),J('back','deck'):('drpan',GR),J('shop','under'):('drwbrd',GR),J('laun','byard'):('drwbrd',GR)})
H.save()
