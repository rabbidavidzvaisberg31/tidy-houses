"""Furnishes the eight-sided house -> site/start_octa.json"""
from startlib import *
H=House('octa');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U,T_=M.U,M.T
GR,RD,BL,OC,PL='#33513f','#7a2f35','#2f3d5a','#a9803e','#6a4a5e'
top=lambda:len(H.L)
def nb(*l):[(a(i,x,z,yaw=y),on(top(),0,h,.04,t)) for i,x,z,y,h,t in l]
def bra(y=2.0):   # gas brackets on the four slanting walls of the stair hall
    for sx,sz,q in((-1,-1,45),(1,-1,-45),(1,1,-135),(-1,1,135)):a('bs_sco',sx*1.232,sz*1.232,y,q,wl=0)
r=I['hall'];a('dmat',0,5.45);a('bs_hal',1.44,5.12,yaw=E);a('sf_umb',-1.50,5.55,yaw=W);a('bs_chr',-1.36,2.45,yaw=W,t=GR);w(r,1,2.45,1.90,'og_clo');t=a('gr_pie',1.50,2.48,yaw=E);on(t,-.25,.90,0,'bs_crd');on(t,.22,.90,0,'bs_dom');w(r,3,2.48,1.85,'a_woodrd') if 0 else None;c(r,0,4.0,'gr_hal')
bra()
r=I['parlor'];a('og_man',-4.0,-.28);on(top(),-.45,1.10,0,'bs_vas');on(top()-1,.05,1.10,0,'bs_clm');w(r,0,-4.1,2.10,'a_andes');a('rugbf',-3.75,1.9,yaw=90,t=None);t=a('bs_ctr',-3.7,1.95);on(t,0,.73,0,'bs_ste');on(t,-.26,.73,.12,'bs_alb')
a('og_set',-3.78,3.78,yaw=135,t=RD);a('gchr',-5.15,1.30,yaw=100,t=GR);a('gchr',-4.75,.42 if 0 else 2.72 if 0 else .75,yaw=60,t=GR) if 0 else None;a('balch',-2.95,.95,yaw=-60);a('parlor',-2.19,1.80,yaw=E);a('pstool',-2.72,1.80);w(r,3,1.80,1.95,'a_lgeorg');t=a('og_sta',-2.25,5.05);on(t,0,.80,0,'fern' if 0 else 'domef');c(r,-3.6,2.0,'bs_gas')
r=I['lib'];a('no_fir',-4.05,-.94,yaw=D);on(top(),0,1.18,0,'gr_shc');a('og_lad',-2.31,-2.80,yaw=E);a('bs_bks',-2.14,-4.62,yaw=E);a('ruglf',-3.85,-3.0,yaw=45);t=a('bs_lib',-3.80,-3.05,yaw=45);on(t,-.40,.77,0,'bs_stu');on(t,.42,.77,0,'globew');on(t,0,.77,.08,'gr_ink');a('gr_arm',-4.25,-3.50,yaw=45,t=BL);a('gr_roc',-5.25,-1.35,yaw=75);c(r,-3.3,-2.6,'bs_gs3')
r=I['kitchen'];a('og_rng',3.95,.13,yaw=D);a('gr_dry',3.93,-3.93,yaw=-45);a('bs_bs1',4.70,-3.16,yaw=-45);t=top();on(t,0,.88,-.05,'og_fil');a('bs_bs2',3.16,-4.70,yaw=-45);on(top(),0,.88,0,'bread');a('bs_ice',2.19,-4.06,yaw=W);a('og_dum',2.03,-1.52,yaw=W);t=a('bs_isl',3.95,-1.95,yaw=0);on(t,.35,.80,0,'bs_grd');on(t,-.35,.80,0,'gr_app');w(r,3,-.28 if 0 else -2.1 if 0 else -.28,1.55,'gr_bel') if 0 else None;a('gr_chn',5.55,-.25);c(r,3.9,-2.0,'og_lam')
r=I['dining'];t=a('gr_man',4.18,.84);on(t,0,1.29,0,'gr_shc') if 0 else on(t,0,1.29,0,'bs_clm') if 0 else on(t,-.5,1.29,0,'gr_cst');w(r,0,4.18,2.15,'a_harvest');a('rugbs2' if 0 else 'og_rug',3.85,3.15,t='#3c4c6c');t=a('og_tab',3.85,3.15);on(t,0,.75,0,'bs_tea');[a('bs_din',3.85+.80*math.cos(q),3.15+.80*math.sin(q),yaw=-90-math.degrees(q),t=GR) for q in(math.pi/3*k for k in range(6))];a('bs_buf',2.18,1.86,yaw=W);c(r,3.6,2.6,'gasol')
r=I['bhall'];a('dmat',.59,-5.45,yaw=0);a('bs_tre',1.55,-4.55,yaw=E);a('gr_lan',1.45,-5.45) if 0 else None;c(r,.55,-3.9,'bs_cei')
r=I['wc'];a('bs_toi',-1.44,-5.45,yaw=W);a('gr_wst',-1.27,-4.18,yaw=D);w(r,2,-1.27,1.60,'gr_mir') if 0 else None;c(r,-1.25,-4.9,'bs_cei')
r=I['closet'];a('wardr' if 0 else 'closet',-1.49,-2.86,yaw=W);c(r,-1.05,-2.9,'bs_cei')
# upstairs
H.y=U
bra()
r=I['main'];a('vbedd',-3.09,2.55,yaw=E,t=GR);nb(('vnigh',-2.12,1.28,E,.75,'gwtwl'),('vnigh',-2.12,3.82,E,.75,'gwtwl'));a('bs_man',-3.88,-.30);a('vdres',-2.17,4.95,yaw=E);a('gchr',-5.15,1.45,yaw=100,t=GR);a('rugsw2',-4.6,1.75,yaw=90);a('ferns',-5.25,.12) if 0 else None;c(r,-3.6,2.0,'bs_gs3')
r=I['dress'];a('varmo',-4.46,-1.72,yaw=E);a('vdtab',-4.36,-3.18,yaw=E);a('pstool',-4.85,-3.10);a('hatbx',-5.62,-2.35);c(r,-5.0,-2.2,'bs_cei')
r=I['mbath'];a('bs_tub',-3.55,-2.45,yaw=90);a('bs_wst',-2.17,-3.05,yaw=E);w(r,3,-3.05,1.75,'bs_mdc');a('bs_toi',-2.18,-4.72,yaw=E);a('bmat',-2.86,-2.45,yaw=90);w(r,1,-3.85 if 0 else -1.15,1.30,'towbar');c(r,-2.9,-2.6,'bs_gs3')
r=I['two'];a('bs_bed',4.0,-.62,yaw=D);nb(('bs_nst',2.84,.26,D,.80,'bs_tbl'),('bs_nst',5.16,.26,D,.80,'bs_tbl'));a('bs_drs',2.16,-4.45,yaw=W);t=a('gr_lib',3.88,-3.88,yaw=135);on(t,-.35,.75,0,'bs_stu');on(t,.2,.75,0,'books2');a('gr_cha',3.45,-3.45,yaw=135,t=BL);a('rugbf',4.0,-1.9);c(r,3.9,-2.0,'bs_gs3')
r=I['three'];[a('bs_bd2',x,1.74,yaw=0) for x in(3.15,5.05)];nb(('bs_nst',4.10,.86,0,.80,'bs_tbl'));a('dollh',2.16,4.75,yaw=W);a('rhorse',3.75,4.15,yaw=135);a('gr_blk',2.14,1.75,yaw=W);a('og_rug',4.0,3.55 if 0 else 3.45,t='#7d3a35');on(a('bs_stb',3.0,5.0) ,0,.70,0,'bs_blk');c(r,3.6,2.6,'bs_gs3')
r=I['nook'];a('treadl',-.90,5.60,yaw=D);a('bs_din',-.90,5.05);a('faint',-1.30,3.15,yaw=W,t=PL);a('bs_bks',1.49,4.55,yaw=E);a('gr_roc',.95,5.45,yaw=-155);a('og_rug',0,3.9,t='#b08a4a');w(r,1,3.15,1.65,'gr_sam');t=a('gr_sew',1.52,2.30,yaw=E);on(t,0,.74,0,'gr_ast') if 0 else on(t,0,.74,0,'gr_lam');c(r,0,3.9,'og_lam')
r=I['bath'];a('bs_tub',-1.32,-3.95,yaw=90);a('hitlt',.18,-5.58);a('psink',.36,-4.05,yaw=E);w(r,3,-4.05,1.60,'gr_mir');a('bmat',-.60,-3.95,yaw=90);c(r,-.5,-3.9,'bs_cei')
r=I['clos'];a('closet',1.25,-5.62) if 0 else a('closet',1.0,-4.60,yaw=W) if 0 else a('wardr',1.10,-4.55,yaw=W) if 0 else None;a('steelsh',1.245,-5.62) if 0 else None;a('gr_box',1.05,-2.12);c(r,1.25,-3.9,'bs_cei')
H.y=T_
r=I['cup'];a('og_tel',1.17,-1.17,yaw=135)
# below
H.y=-2.70
r=I['cst'];[a('bs_sco',sx*1.232,sz*1.232,1.75,q,wl=0) for sx,sz,q in((-1,-1,45),(1,1,-135))]
r=I['game'];a('bs_sof',-3.75,3.75,yaw=135,t=GR);a('rugrr2' if 0 else 'rugbs2',-4.4,2.2,yaw=90) if 0 else None;t=a('gr_rnd',-3.0,2.75) if 0 else a('bs_stb',-2.85,4.70);on(t,0,.70,0,'vgram' if 0 else 'bs_tbl');a('gm_foos',-4.95,.95,yaw=90);t=a('gr_rnd',-3.25,1.35);on(t,0,.745,0,'chess');[a('gr_lad',-3.25+q*.72,1.35,yaw=E if q>0 else W) for q in(-1,1)];a('vgram',0,0) if 0 else None;t=a('bs_mus',-2.10,2.15,yaw=E);on(t,0,1.115,0,'vgram') if 0 else None;a('no_mus',-2.3,5.4,yaw=150) if 0 else None;[c(r,x,z,'bs_cei') for x,z in((-3.4,1.2),(-3.4,3.4))]
r=I['mech'];a('boilr',3.95,.13,yaw=D);a('wheat1',5.15,.18,yaw=D);a('wsoft',2.95,.27,yaw=D);w(r,3,-1.35,1.45,'epanl');t=a('ws_ben',3.75,-3.72,yaw=-45);on(t,-.45,.99,0,'ws_chs') if 0 else None;a('ws_chr',2.14,-3.2,yaw=W);w(r,1,-1.75,1.45,'ws_pbt');a('ws_ext',2.1,-4.6);[c(r,x,z,'flush') for x,z in((3.9,-1.2),(3.6,-3.2))]
r=I['laun'];q=a('washer',-1.42,5.20,yaw=W);on(q,0,.85,0,'deterg');a('dryer',-1.42,4.55,yaw=W);a('usink',1.46,5.10,yaw=E);a('hamper',-1.48,2.25,yaw=W);a('dryrk',.05,5.55,yaw=D);c(r,0,4.0,'flush')
r=I['root'];[a('pshelf',x,.84) for x in(3.95,5.2)];a('gm_jars',2.05,1.75,yaw=W);a('pcrate',4.85,2.75);a('pcrate',4.85,2.75,y=.255) if 0 else None;a('pcrate',5.45,2.45,yaw=20);a('gr_jug',2.35,4.95,yaw=90);a('gr_bas',3.2,4.55);c(r,3.6,2.4,'flush')
r=I['wine'];[a('gm_wine',-2.07,z,yaw=E) for z in(-2.0,-3.95)];a('gm_jars',-4.0,-.80,yaw=D);a('gm_cask',-4.2,-3.6,yaw=45);t=a('gr_rnd',-3.9,-2.25) if 0 else None;c(r,-3.6,-2.6,'flush')
H.y=0
# the porch
a('wrock',-1.95,6.75,yaw=D+180) if 0 else [a('wrock',x,6.72,yaw=0) for x in(-3.15,-2.15)];a('cswin',2.75,6.55,yaw=0) if 0 else None;t=a('bs_stb',-2.65,6.42);on(t,0,.70,0,'cg_lem');a('ferns',1.95,6.75);a('no_rok',-6.75,-1.0,yaw=-90,t='#5f7f8a');a('no_rok',-6.75,.6,yaw=-90,t='#5f7f8a');a('gr_wis',6.55,0,yaw=90)
E_=M.EXT;dd=lambda n,m:(I[n],I[m]);fd={dd('hall','porch'):('drtug',None),dd('bhall','porch'):('drgla','#c89a6a')}
cd=[i for i in range(M.KI,len(H.R))];fd.update({(p,q):('drpan',None) for p in cd for q in cd})
H.doors(('drtug',None),('drgla','#c89a6a'),('drpan',None),extra=fd)
H.floor(kitchen='w_floor1',bhall='bwpenny',wc='penny',mbath='hexa',bath='penny',laun='check',mech='concr',cst='flagt',root='brick',wine='brick',porch='w_bamboo' if 0 else 'cedar')
H.floor(**{k:'w_oak' for k in 'hall stair parlor lib dining closet landu main dress two three nook clos cup game'.split()})
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair landu cup','#e3d3a8');P('parlor','#8a4a45');P('lib','#3f5548');P('dining','#5d7487');P('kitchen','#efe4c4');P('bhall closet','#d9cfae');P('wc','#9db3a6');P('main','#9fae8c');P('dress','#dccbb6');P('mbath bath','#e4ece8');P('two','#8ea6bd');P('three','#d99f86');P('nook','#e6cf8f');P('clos','#e9e2cc');P('game','#cdb287');P('cst laun','#ece6d6')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_)+' game cst laun',['paint','#f8f4ea'])
H.S.update({'ext.0':['stucco','#e0a48c'],'ext.1':['shiplap','#3d5a4c'],'ext.2':['tinrf','#8f5f52'],'ext.3':['ashlar','#b9ada0'],'ext.4':['paint','#f6efdc']})
H.save()
