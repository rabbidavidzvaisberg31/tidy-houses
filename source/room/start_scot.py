"""Furnishes the Scottish tower house -> site/start_scot.json"""
from startlib import *
from math import pi
import numpy as np
H=House('scot');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);M=H.M;C={e['id'] for e in json.load(open('site/catalog.json'))};U1,U2,U3,U4=M.U1,M.U2,M.U3,M.U4
GR,BL,RD,OC,HE,CR='#7d9a84','#6f83a6','#a8594f','#c7a55e','#8d78a0','#d8d0bc'
WALL=['plast','#efe8d8'];UP=('hall','draw','lib','main','dress','land','two','pass','three','gal','stud')
for q in UP:H.paint(q,WALL);H.S[q+'.5']=['widep','#7f7468']
H.paint('hall',['plast','#ece2cc']);H.paint('lib',['plast','#5f7566']);H.paint('draw',['plast','#8fa39a']);H.paint('main',['plast','#c9bfa6']);H.paint('two',['plast','#b9a7b5']);H.paint('three',['plast','#a9b8bd'])
H.ceil(' '.join(q for q in UP),['shiplap','#8d6a4b'])
for q in('lobby','cloak','boot','kitchen','larder','laun','mech'):H.paint(q,['plast','#e9e3d5']);H.S[q+'.5']=['bluest','#b9b3a8'];H.ceil(q,['plast','#efeade'])
for q in('mbath','bathb'):H.paint(q,['plast','#dfe3dc']);H.S[q+'.5']=['bluest','#a9aba6'];H.ceil(q,['plast','#efeade'])
for q in('stg','st1','st2','st3','cap'):H.paint(q,['rubst','#d9d2c4']);H.S[q+'.5']=['bluest','#b3ada2'];H.ceil(q,['plast','#e9e3d5'])
for q in('t1','t2','t3','t4','t5'):H.paint(q,['plast',dict(t1='#7f9a86',t2='#3f5272',t3='#b98d62',t4='#a88fb0',t5='#a8655a')[q]]);H.S[q+'.5']=['widep','#7f7468'];H.ceil(q,['plast','#efeade'])
for q in('porch','back','roof'):H.S[q+'.5']=['bluest','#a8a296']
H.S.update({'ext.0':['harl','#ffe9c9'],'ext.1':['rubst','#b5aa98'],'ext.2':['slate','#7d848c'],'ext.3':['rubst','#b5aa98'],'ext.4':['stonef' if 0 else 'limest','#c9bda8'],'ext.6':['rubst',None]})
def side(x,z,yaw=N):k=a('ab_sid',x,z,yaw=yaw);on(k,0,.62,-.02,'ab_lmp');lit();return k
def sc(r,wl,u,y=1.95):w(r,wl,u,y,'ab_sco');lit()
# ---- entrance
r=I['lobby'];a('ab_set',.95,5.00,yaw=W,t=GR);a('ab_kst',3.60,3.90,yaw=E);on(top(),.30,.56,0,'ab_thr');w(r,3,3.90,2.02,'ab_hng');a('cumbs',.90,8.55);a('ab_rg2',2.25,4.5,yaw=90);[c(r,2.25,z,'ab_lan') for z in(1.6,4.6,7.5)]
r=I['cloak'];a('toilet',4.55,.50);a('psink',5.50,.42);w(r,0,5.50,1.62,'th_mir');a('ct_shwr',6.55,.58);w(r,2,5.3,1.30,'towbar');a('bmat',5.5,1.15);a('basket',6.72,3.12);c(r,5.2,1.9,'ab_cei')
r=I['boot'];a('ab_crk',5.55,3.76);a('ab_boo',6.76,6.20,yaw=E);a('ab_cst',4.75,8.35);a('gy_sld',6.55,8.10,yaw=0) if 0 else a('ar_sld',6.60,8.05) if 0 else None;w(r,1,8.0,1.72,'no_hok');w(r,3,4.55,1.72,'no_hok');a('wbas2',6.70,7.30);a('ab_kst',5.95,8.70,yaw=D) ;[c(r,5.5,z,'ab_cei') for z in(4.9,7.5)]
# ---- vaulted kitchen
r=I['kitchen'];a('ab_khe',3.17,-4.60,yaw=E);a('ab_kit',-.82,-6.66);k=top();on(k,-.20,.90,0,'ab_oat');on(k,.30,.90,-.08,'jarp');a('ab_snk',.15,-6.65);a('ab_kit',1.12,-6.66);k=top();on(k,-.25,.90,-.05,'bread') if 'bread' in C else on(k,-.25,.90,-.05,'gr_app');a('ab_rng',2.24,-6.61);on(top(),.29,.97,0,'ab_ket')
a('fridge',-2.58,-4.22,yaw=W);a('ab_cup',-2.69,-3.05,yaw=W);k=a('ab_tab',.15,-3.40);on(k,0,.755,0,'ab_bro');on(k,.75,.755,.05,'gr_app');[a('ab_chr',.15+x,-3.40+s*.72,yaw=N if s<0 else D) for x in(-.75,0,.75) for s in(-1,1)];a('ab_arm',-1.52,-3.40,yaw=W) if 0 else None;w(r,2,.25,1.75,'kc_rck') if 'kc_rck' in C else None
[c(r,x,z,'ab_lan') for x in(-1.3,1.5) for z in(-5.83,-3.5,-1.17)]
r=I['larder'];[a('steelsh',x,-6.72) for x in(-7.38,-6.22)];a('gm_wine',-4.55,-3.80,yaw=D) ;a('rtab2',-7.3,-4.35);on(top(),0,.75,0,'chees');a('by_keg',-5.2,-6.55);a('wm_sac',-4.0,-6.55);a('sb_jar',-6.2,-3.85,yaw=D) if 0 else None;[c(r,x,-5.3,'ab_cei') for x in(-6.6,-4.4)]
k=top();F=[q for q in H.L if q[1]=='steelsh'];i0=[i+1 for i,q in enumerate(H.L) if q[1]=='steelsh'];[on(i0[0],x,y,0,n) for x,y,n in((-.3,.13,'pcrate2'),(.2,.13,'pcrate2'),(-.35,.64,'jarp'),(-.1,.64,'jarc'),(.1,.64,'jarr'),(.35,.64,'jarp'),(-.2,1.15,'basket'),(.3,1.15,'jarl'),(0,1.65,'gr_bas'))];[on(i0[1],x,y,0,n) for x,y,n in((-.25,.13,'basket'),(.25,.13,'pcrate2'),(-.3,.64,'cansv'),(.05,.64,'cansv'),(.38,.64,'jarc'),(-.35,1.15,'jarl'),(-.1,1.15,'jarp'),(.2,1.15,'jarl'),(-.1,1.65,'wbasket'))]
r=I['laun'];a('washer',-7.65,-3.12);on(top(),0,.85,0,'deterg');a('dryer',-7.00,-3.12);a('usink',-6.30,-3.14);a('ironb',-4.5,-2.95) if 0 else None;a('dryrk',-6.2,-.55);a('bin',-7.72,-.35);a('ab_kst',-4.10,-3.15);on(top(),-.25,.56,0,'ab_th2');[c(r,x,-1.73,'ab_cei') for x in(-6.7,-4.5)]
r=I['mech'];a('boilr',5.00,-6.55);a('ptank',6.60,-6.60);a('hwtank',6.55,-5.4) if 'hwtank' in C else None;a('toolb',6.72,-.4);w(r,3,-3.4,1.5,'epanl');[c(r,5.5,z,'flush') for z in(-5.0,-1.8)]
# ---- great hall
H.y=U1;r=I['hall'];a('ab_fir',-7.34,-3.43,yaw=W);a('ab_sof',-4.95,-5.45,t=GR);a('ab_sof',-4.95,-1.42,yaw=D,t=GR);a('ab_rug',-4.85,-3.43);k=a('ab_low',-4.85,-3.43,yaw=90);on(k,-.25,.44,0,'chess');on(k,.32,.44,0,'ab_crn');a('ab_arm',-3.05,-3.43,yaw=E,t=None) if 0 else None
k=a('ab_tab',.55,-4.15);on(k,-.70,.755,0,'ab_bro');on(k,.05,.755,0,'candst');on(k,.72,.755,0,'gr_app');[a('ab_chr',.55+x,-4.15+s*.74,yaw=N if s<0 else D) for x in(-.78,0,.78) for s in(-1,1)];[a('ab_arm',.55+s*1.62,-4.15,yaw=W if s<0 else E) for s in(-1,1)]
a('ab_cup',3.08,-4.60,yaw=E) ;a('ab_pip',2.95,-6.50,yaw=-40);a('ab_hrp',-3.55,-.55,yaw=150);a('no_fid',-2.95,-6.60) ;w(r,0,-.50,2.35,'ab_hng');[c(r,x,z,'ab_chd') for x,z in((-4.85,-3.43),(.55,-4.15))]
[sc(r,0,x,2.2) for x in(-7.15,-4.65,-3.55,2.55)];[sc(r,2,x,2.2) for x in(-5.2,-3.6,.4)];a('ab_kst',-.15,-.35,yaw=D)
r=I['draw'];a('ab_fi2',6.57,-3.43,yaw=E);a('ab_eas',5.05,-4.45,yaw=72,t=RD);a('ab_eas',5.05,-2.45,yaw=108,t=RD);a('ab_rg2',5.55,-3.43,yaw=90);a('spinw',4.10,-5.45,yaw=40);k=a('ab_dsk',5.55,-6.58,yaw=N);on(k,-.45,.76,-.05,'ab_lmp');lit();on(k,.15,.76,0,'gr_ink');a('ab_chr',5.55,-5.95,yaw=D);w(r,1,-3.45,2.0,'a_vethe') ;a('ab_flo',6.60,-1.75);lit();[c(r,5.3,z,'ab_lan') for z in(-4.9,-2.0)];[sc(r,1,z,2.1) for z in(-4.75,-2.35)]
# ---- library: shelves below and above a ledge, a ladder that rolls
r=I['lib'];Y2=2.52
[a('booktall',.60+.19,z,yaw=W,t='#7a5238') for z in(3.85,4.78,5.71,6.64,7.57,8.50)];[a('booktall',.60+.19,z,y=Y2,yaw=W,t='#7a5238') for z in(3.85,4.78,5.71,6.64,7.57,8.50)]
[a('booktall',6.81,z,yaw=E,t='#7a5238') for z in(.72,1.65,2.58)];[a('booktall',x,8.81,yaw=D,t='#7a5238') for x in(1.55,2.42,5.20,6.13)]
a('ne_lad',1.62,5.25,yaw=W);a('ab_fi2',6.57,7.30,yaw=E);a('ab_rug',4.35,5.35,yaw=90);a('ab_sof',4.35,3.98,t=OC);a('ab_eas',3.35,6.90,yaw=140,t=OC);k=a('ab_low',4.35,5.25);on(k,-.30,.44,0,'books2');on(k,.28,.44,.05,'gm_chk') if 'gm_chk' in C else on(k,.28,.44,.05,'ab_ket') if 0 else None
k=a('ab_dsk',3.75,2.30,yaw=D) if 0 else a('ab_tb2',4.05,2.15);on(k,-.35,.755,0,'ab_lmp');lit();on(k,.20,.755,.05,'books');a('ab_chr',4.05,1.50);a('ab_flo',5.75,3.35);lit();a('globew',5.55,8.0) if 0 else a('globew',6.45,5.55);[c(r,3.8,z,'ab_chd') for z in(2.6,6.3)]
# ---- main bedroom and its rooms
H.y=U2;r=I['main'];a('ab_bed',-4.85,-1.18,yaw=D,t=GR);side(-6.05,-.28,D);side(-3.66,-.28,D);a('ab_kst',-4.85,-2.68,yaw=D);a('ab_fi2',-7.57,-3.43,yaw=W);a('ab_war',-7.28,-6.62) ;k=a('ab_dsk',-5.40,-6.60);on(k,.42,.76,0,'ab_lmp');lit();a('ab_chr',-5.40,-5.98,yaw=D);a('ab_eas',-6.35,-4.90,yaw=150,t=GR) ;a('ab_rug',-4.90,-3.75);w(r,1,-1.45,1.55,'a_shore');[sc(r,0,x) for x in(-6.35,-3.45)] ;[c(r,x,z,'ab_cei') for x,z in((-5.45,-5.2),(-5.45,-2.0))]
r=I['mbath'];a('tub',-.80,-6.48);a('ct_shwr',.77,-6.57);a('toilet',.85,-5.05,yaw=E);a('psink',-.15,-4.77,yaw=D);w(r,2,-.15,1.60,'th_mir');a('psink',-1.05,-4.77,yaw=D);w(r,2,-1.05,1.60,'th_mir');a('bmat',-.6,-5.65);w(r,0,-2.1,1.35,'towbar');[c(r,x,-5.6,'ab_cei') for x in(-1.7,.3)]
r=I['dress'];a('ab_war',.84,-3.35,yaw=E);a('rackd',-.85,-2.68,yaw=D) ;a('ab_boo',-.55,-4.15);a('mirr' if 0 else 'mirf' if 'mirf' in C else 'mirr',-1.75,-4.20) if 0 else w(r,0,-1.75,1.45,'mirr');a('ab_rg2',-.7,-3.45) if 0 else None;c(r,-.9,-3.35,'ab_cei')
r=I['land'];a('ab_kst',-.75,-1.90);on(top(),0,.56,0,'ab_lmp');lit();w(r,0,-.75,1.95,'a_whaler') if 'a_whaler' in C else None;[c(r,x,-1.0,'ab_cei') for x in(-1.9,.3)]
r=I['two'];a('ab_box',2.05,-4.70,yaw=W,t=HE);a('ab_fi2',6.57,-4.75,yaw=E);k=a('ab_dsk',4.20,-6.60);on(k,-.42,.76,0,'ab_lmp');lit();a('ab_chr',4.20,-5.98,yaw=D);a('ab_eas',5.35,-3.30,yaw=145,t=HE) ;a('ab_war',5.95,-.38,yaw=D);w(r,2,3.60,1.62,'ab_hng');a('ab_kst',3.60,-.40,yaw=D);a('ab_rug',4.40,-3.5) ;sc(r,1,-3.15);sc(r,1,-6.25);[c(r,4.2,z,'ab_cei') for z in(-5.1,-1.9)]
r=I['pass'];c(r,1.4,1.7,'ab_cei');w(r,0,1.4,1.6,'a_lion') if 'a_lion' in C else None
r=I['bathb'];a('tub',6.42,1.75,yaw=90);a('toilet',5.35,.50);a('psink',4.35,.42);w(r,0,4.35,1.60,'th_mir');a('ct_shwr',2.78,2.86);a('bmat',5.55,1.75);a('ab_kst',4.4,2.96,yaw=D);on(top(),.2,.56,0,'towelr');w(r,2,5.55,1.35,'towbar');[c(r,x,1.7,'ab_cei') for x in(3.4,5.6)]
r=I['three'];a('tu_bd2',1.62,8.35-.4,yaw=90) if 0 else a('ab_bed',1.80,6.90,yaw=W,t=RD);side(.88,5.55,W);a('ab_fi2',6.57,7.90,yaw=E);a('ab_war',6.28,3.82) ;k=a('ab_dsk',3.80,8.62,yaw=D);on(k,.42,.76,0,'ab_lmp');lit();on(k,-.25,.76,0,'booken');a('ab_chr',3.80,8.00);a('booklow',4.55,3.66,t='#8a6a50');on(top(),-.35,.76,0,'toypi') ;on(top(),.35,.76,0,'globew') if 0 else None;a('toych',3.05,3.76) ;a('ab_rug',4.30,6.1);a('ab_eas',5.35,5.60,yaw=-150,t=BL) ;[c(r,3.8,z,'ab_cei') for z in(4.9,7.4)]
# ---- long gallery: for walking, games and music on wet days
H.y=U3;r=I['gal'];a('ab_fi2',-7.57,-3.43,yaw=W);a('ab_sof',-5.55,-3.43,yaw=E,t=BL);a('ab_rug',-5.9,-3.43,yaw=90) if 0 else None;a('ab_arm',-6.75,-5.25,yaw=160) if 0 else None;a('gm_pool',1.55,-3.55);a('cd_shf',-2.60,-3.75,yaw=90);a('ab_tb2',5.60,-3.55);k=top();on(k,0,.755,0,'chess');a('ab_chr',5.60,-4.20);a('ab_chr',5.60,-2.90,yaw=D)
a('ab_set',.15,-.34,yaw=D,t=OC);a('ab_cup',-4.10,-.33,yaw=D);[w(r,0,x,1.45,i) for x,i in((-4.70,'a_wave'),(-1.70,'a_calmse'),(1.30,'af_map' if 0 else 'cs_map'),(4.20,'sc_wmp' if 0 else 'a_ships' if 'a_ships' in C else 'a_shore'))] if 0 else None
[c(r,x,-3.5,'ab_cei') for x in(-6.4,-3.6,-1.0,1.55,4.0,6.2)]
r=I['stud'];a('piano',6.64,4.3,yaw=E);a('pstool',5.85,4.3) ;a('or_cel',6.35,7.85,yaw=-130);a('easel',2.1,7.9,yaw=150);a('st_drf',3.8,8.35,yaw=D);a('ab_chr',3.8,7.55) ;a('st_lom',5.9,1.15) ;a('booktall',.80,4.6,yaw=W,t='#7a5238');a('booktall',.80,5.53,yaw=W,t='#7a5238');a('ab_tb2',3.55,4.6,yaw=90);on(top(),.2,.755,0,'pencup') if 'pencup' in C else None;a('ab_chr',2.85,4.6,yaw=90);a('no_drm',1.3,1.0) if 0 else None;[c(r,3.8,z,'ab_cei') for z in(1.8,4.6,7.4)]
# ---- the corner turrets
def tur(q):x0,x1,z0,z1=H.R[I[q]][2:6];return I[q],(x0+x1)/2,(z0+z1)/2
r,x,z=tur('t1');a('ab_arm',x-.45,z+.05,yaw=90);a('ab_sid',x+.10,z+.72,yaw=D);on(top(),0,.62,0,'books2');c(r,x,z,'ab_cei')
r,x,z=tur('t2');a('og_tel',x-.25,z-.05,yaw=-120);c(r,x,z,'ab_cei')
r,x,z=tur('t3');k=a('ab_sid',x-.10,z+.62,yaw=D);on(k,0,.62,0,'gr_ink');a('stool',x-.05,z+.05) if 0 else a('wst1',x-.05,z+.08);c(r,x,z,'ab_cei')
r,x,z=tur('t4');a('treadl',x+.05,z+.52,yaw=D) ;a('wst1',x+.05,z-.05);c(r,x,z,'ab_cei')
r,x,z=tur('t5');a('ck_glb' if 0 else 'globew',x+.45,z+.05);w(r,2,x,1.35,'cs_map') if 0 else None;a('ab_chr',x-.05,z-.45) ;c(r,x,z,'ab_cei')
# ---- winding stair
for q,y,s in(('stg',0,2),('st1',U1,0),('st2',U2,0),('st3',U3,0)):
    H.y=y;r=I[q];x0,x1,z0,z1=H.R[r][2:6];cx,cz=(x0+x1)/2,(z0+z1)/2
    (w(r,2,cx,1.95,'ab_sco'),lit()) if q=='stg' else (w(r,2,cx+.62,1.95,'ab_sco'),lit())
H.y=U4;r=I['cap'];c(r,(H.R[r][2]+H.R[r][3])/2,(H.R[r][4]+H.R[r][5])/2,'ab_cei')
# ---- outdoors
r=I['roof'];k=a('sy_bnc',2.2,1.62) if 0 else a('tu_gbn',5.0,1.62);k=a('ab_tb2',4.4,5.2) if 0 else a('bistro',4.3,5.0);a('sy_chr',4.3,4.35);a('sy_chr',4.3,5.65,yaw=D);a('og_tel',5.9,7.4,yaw=60) if 0 else None;[a('potcl',x,z) for x,z in((1.15,7.9),(6.5,4.6))];[(a('bolla',x,z),lit()) for x,z in((6.65,1.75),(1.05,7.2),(6.6,8.0))]
H.y=0;r=I['porch'];a('ab_owl',-.10,6.45,2.15,YAW[3],wl=3,ab=True);lit();a('potcl',-2.75,6.35);a('tu_gbn',-1.55,6.35) ;a('ab_cst',-.1,8.2) if 0 else None
r=I['back'];a('ab_owl',-1.02,-7.70,2.15,YAW[2],wl=2,ab=True);lit();a('mherb',1.35,-8.05);a('ab_skp',1.9,-9.9,yaw=-30);a('ab_skp',1.1,-9.95,yaw=10);a('tu_gbn',-3.55,-9.0,yaw=90);a('potcl',-3.95,-8.0);a('barro',.2,-8.2) if 0 else None
H.doors(('drwbrd','#8f7a66'),('drwbrd','#8f7a66'),('drwbrd','#a08b76'))
H.save()
