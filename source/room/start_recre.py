"""Furnishes the recreation center -> site/start_recre.json"""
from startlib import *
H=House('recre');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U;I=H.M.IX;YB=H.M.YB
WO,GY,BLK,TE,BLU_,OCH='#ffffff','#6f7376','#2b2d30','#1f7680','#2c5b85','#c98a2e'
def row(id,P,yaw=0,t=None):[a(id,x,z,yaw=yaw,t=t) for x,z in P]
def lights(r,P,id='rc_lgt'):[c(I[r],x,z,id) for x,z in P]
def bath(r,x0,stalls,shw=0,up=0):   # stalls along the far wall, basins on the left, lockers and a bench where there are showers
    for i in range(shw):a('rc_shw',x0+.50+i*.95,3.79,yaw=D)
    s0=x0+shw*.95+.56+(.16 if not shw else .02)
    for i in range(stalls):
        x=s0+i*1.0;a('rc_stl',x,3.48,yaw=D);a('rc_toi',x,3.97,yaw=D);
    a('rc_snk',x0+.28,1.36,yaw=W);w(I[r],1,1.36,1.55,'mirw');w(I[r],1,2.62,1.25,'bt_ptow')
    w(I[r],0,x0+.72,1.25,'bt_dry');lights(r,[(x0+1.2,1.2),(x0+2.9,1.2),(x0+2.0,2.4)])
# ---- the entrance and the lobby
H.y=0
a('dmat',5.3,11.45,t='#4a4038');a('dmat',5.3,9.45,t='#4a4038');a('ubench',8.75,11.55,yaw=D,t=TE);a('pmonst',2.45,11.25);a('pfiddle',10.45,11.45);lights('vest',[(3.4,10.4),(7.6,10.4)]);w(0,0,2.9,1.6,'cork')
a('rc_dsk',9.42,1.85,yaw=E);a('officec',10.40,.55,yaw=E);a('officec',10.40,1.33,yaw=E);a('ap_slm',10.72,-3.2,yaw=E);a('pfiddle',10.5,8.15)
a('rugar',4.6,-1.7,t=None);a('sofa',4.6,-3.05,t=TE);a('coffee',4.6,-1.65);on(len(H.L),0,.42,0,'fltuy');a('lounge',2.65,-1.55,yaw=W);a('lounge',6.6,-1.55,yaw=E);a('ptree',2.25,-3.35)
a('rc_tro',1.90,5.9,yaw=W);a('pmonst',2.45,8.0);w(6,1,-1.2,3.35,'rc_pen');a('ubench',2.0,.6,yaw=90,t=OCH);a('stroll',0,0) if 0 else None
a('rc_tro',1.90,7.55,yaw=W) if 0 else None
[c(6,x,z,'rc_hib') for x in(2.75,7.65) for z in(-1.4,2.4,6.2)];lights('desk',[(9.95,-2.4),(9.95,1.2),(9.95,4.4),(9.95,7.4)])
w(7,1,3.85,2.6,'dclock') if 0 else None
# ---- the big gym
a('rc_crt',-15,0);a('rc_vcr',-15,0)
for wl in(1,3):w(1,wl,0,3.42,'rc_hop');w(1,wl,0,.98,'rc_pad')
for x in(-23.25,-17.75,-12.25,-6.75):
    for wl in(0,2):w(1,wl,x,.98,'rc_pad')
w(1,0,-15,8.45,'rc_scb');w(1,2,-15,8.5,'rc_pen');w(1,2,-20.5,8.4,'rc_pen');w(1,2,-9.5,8.4,'rc_pen')
[c(1,x,z,'rc_hib') for x in(-24.6,-18.6,-11.4,-5.4) for z in(-5.6,5.6)];[c(1,x,0,'rc_fan') for x in(-21.6,-8.4)]
for x in(-26.9,-3.1):
    for z in(-6.02,0,6.02):c(1,x,z,'rc_dct',t='#6f7376');H.L[-1][4]=math.pi/2;H.L[-1][5]=[0,math.sin(math.pi/4),0,math.cos(math.pi/4)]
row('rc_lbn',[(x,11.55) for x in(-26.0,-20.5,-15.0,-9.5,-4.0)],D);lights('sf',[(x,10.8) for x in(-26,-20.5,-15,-9.5,-4)])
row('rc_blc',[(-26.3,-10.80),(-15.0,-10.80),(-4.2,-10.80)],0,BLU_);lights('sb',[(x,-10.8) for x in(-26,-20.5,-15,-9.5,-4)])
a('rc_bal',-30.75,-6.9,yaw=90);a('rc_bal',-30.75,-5.3,yaw=90);a('gm_mat',-30.35,7.8) if 0 else None
a('rc_crm',-30.75,7.6,yaw=90) if 0 else None
a('badmn',0,0) if 0 else None
a('lf_rck',-31.12,-3.3,yaw=W);a('steelsh',-31.18,-1.4,yaw=W);on(len(H.L),0,1.18,0,'pcrate');a('steelsh',-31.18,-.2,yaw=W);on(len(H.L),0,1.18,0,'pcrate2');a('hocgl',-30.45,2.6,yaw=W);a('hocgl',-30.45,4.8,yaw=W);a('rc_ttr',0,0) if 0 else None;a('tc_kck',-31.15,6.6,yaw=W);a('conet',-30.9,7.8);a('conet',-30.5,8.0);a('gym_med',-31.1,8.7,yaw=W);lights('sl',[(-30.3,z) for z in(-6.5,0,6.5)])
w(5,3,-1.6,.93,'rc_bot');a('rc_lbn',1.25,-4.4,yaw=E);a('rc_lbn',1.25,-7.2,yaw=E);a('rc_lbn',1.25,6.6,yaw=E);w(5,3,5.0,1.35,'rc_aed');w(5,3,-5.8,1.9,'a_sculls');lights('sr',[(.3,z) for z in(-6.5,0,6.5)]);a('ap_slm',1.30,.7,yaw=E)
# ---- climbing
w(8,1,-10.15,4.74,'rc_cw1');w(8,1,-6.45,4.74,'rc_cw2');w(8,0,6.6,4.74,'rc_cw1');w(8,3,-6.35,1.74,'rc_cw3');a('rc_crm',9.12,-6.35,yaw=90,t=TE);[c(8,x,z,'rc_hib') for x in(4.4,8.6) for z in(-9.8,-6.0)]
c(8,6.3,-8.0,'rc_dct',t='#c2412f')
w(9,3,-9.9,1.5,'rc_hrn');a('rc_shr',12.8,-7.72,yaw=D);a('rc_lbn',12.55,-9.9,yaw=90);a('cubby',12.8,-11.80);on(len(H.L),0,.86,0,'towelr');lights('gear',[(12.6,-9.8)])
# ---- squash
for r,x in((11,17.78),(12,24.30)):
    w(r,0,x,2.31,'rc_sqw');w(r,3,-7.145,2.31,'rc_sqs');w(r,1,-7.145,2.31,'rc_sqt');a('rc_sqf',x,-7.145);[c(r,x,z,'rc_hib') for z in(-9.6,-6.2)]
# ---- gymnastics
a('rc_pit',29.0,-10.95,t=BLU_);a('rc_ttr',28.65,-6.75,t=TE);a('rc_bem',31.90,-6.35,yaw=90,t=BLU_);a('rc_pom',32.40,-10.75,yaw=0,t=TE);[c(13,x,z,'rc_hib') for x in(29.4,32.2) for z in(-9.6,-5.0)]
# ---- the long hall
w(14,0,20.5,1.45,'rc_sqr');w(14,0,27.0,.93,'rc_bot');a('rc_lbn',15.9,-1.92);a('rc_lbn',22.1,-1.92);w(14,2,19.35,1.70,'a_boating');w(14,2,23.4,1.70,'a_dance');w(14,2,28.25,1.35,'rc_aed');a('psnake',33.35,-.35);a('ap_slm',28.6,-1.95);lights('cor',[(x,-1.07) for x in(12.8,17.0,21.2,25.4,29.6,32.6)])
a('desk',12.55,.62) if 0 else None
a('sdesk',12.10,.55);a('officec',12.10,1.25,yaw=D);w(15,2,11.75,1.55,'ws_fak');a('gym_mas',12.65,3.15,t=TE);a('filing',11.62,3.95,yaw=D) if 0 else None;w(15,3,1.3,1.6,'wboard');lights('off',[(12.1,1.2),(12.1,3.2)])
bath('cha',15.24,1,2);a('rc_lkr',19.05,.80,yaw=E);a('rc_lkr',19.05,2.02,yaw=E);a('rc_lbn',17.55,1.55,yaw=90)
bath('chb',19.42,1,2);a('rc_lkr',23.23,.80,yaw=E);a('rc_lkr',23.23,2.02,yaw=E);a('rc_lbn',21.73,1.55,yaw=90)
a('rc_shw',24.12,3.79,yaw=D);a('rc_toi',25.35,3.97,yaw=D);a('rc_snk',27.22,1.36,yaw=E);w(19,3,1.36,1.55,'mirw');w(19,1,1.75,.95,'rc_chg');a('rc_lkr',26.70,4.05,yaw=D);w(19,1,2.95,1.6,'hooks');w(19,3,2.70,1.25,'bt_ptow');lights('fam',[(25.2,1.4),(25.2,2.9)])
# ---- juice bar, games, children
a('rc_jui',14.4,6.05);a('fridge',12.0,4.86);a('kbase2',13.05,4.80);a('kbase2',13.95,4.80);a('kbase',14.70,4.80);a('kbase2',15.45,4.80);on(len(H.L)-1,0,.90,0,'blend');w(20,0,14.0,1.85,'lf_wsh');w(20,0,15.3,1.85,'lf_wsh');row('bstool',[(13.6,6.85),(14.4,6.85),(15.2,6.85)],D)
for x,z in((12.8,9.0),(15.2,10.4),(18.6,7.9) if 0 else (18.7,10.4)):a('lf_tb4',x,z);[a('ddinc',x+.80*math.sin(math.radians(q)),z+.80*math.cos(math.radians(q)),yaw=q+180) for q in(45,165,285)]
a('polive',11.75,11.35);lights('cafe',[(13.0,7.6),(16.0,7.6),(14.6,9.8),(18.4,9.8)]);[c(20,x,6.05,'dpend') for x in(13.7,14.4,15.1)]
a('gm_pool',23.9,6.35);w(21,0,26.3,1.35,'gm_cues');a('gm_foos',21.9,10.45);a('rc_air',25.1,10.35);a('pm_gam',20.75,4.92);a('pm_gam',21.60,4.92,t='#2c5b85');a('beanb',20.95,9.2,t=TE);lights('game',[(23.9,6.4),(21.9,10.2),(25.1,10.2)])
a('rc_sof',34.0,9.75);a('ktable',31.0,6.4);[a('kchair',31.0+.62*x,6.4+.62*z,yaw=y) for x,z,y in((-1,0,W),(1,0,E),(0,1,D),(0,-1,N))];a('ktable',33.5,5.2);[a('kchair',33.5+.62*x,5.2+.62*z,yaw=y) for x,z,y in((-1,0,W),(1,0,E),(0,1,D))]
a('rc_cub',33.0,.36);a('lr_lcs',34.9,.36);a('chalk',28.35,7.6,yaw=60);a('tw_pup',28.05,4.2,yaw=W);a('dollh',36.05,4.6,yaw=E);a('toych',28.1,2.1,yaw=W);a('rugsun4',31.2,9.9);a('beanb',30.3,10.9,yaw=140,t=OCH);a('beanb',31.6,11.2,yaw=200,t=TE);a('blocks',31.2,9.6,y=.01);lights('kids',[(30.2,3.0),(34.0,3.0),(30.2,7.2),(34.0,7.2),(30.2,10.6),(34.0,10.6)])
[c(10,12.8,z,'rc_lgt') for z in(-3.2,-4.8)];[c(23,35.2,z,'rc_lgt') for z in(-3.2,-4.8)];lights('pl',[(35.2,-1.07)])
for r,x in((25,12.8),(26,12.8),(27,35.2),(28,35.2)):w(r,0,x,2.3,'sconu')
# ---- upstairs: the track, studios, weights
H.y=U
for s,y in((1,0),(-1,180)):
    [a('rc_tr1',x,s*10.71,yaw=y) for x in(-22.06,-7.94)]
[a('rc_tr2',.31,z,yaw=90) for z in(-4.73,4.73)];[a('rc_tr2',-30.31,z,yaw=-90) for z in(-4.73,4.73)]
a('rc_tr3',.31,10.71);a('rc_tr3',.37,-10.65,yaw=90);a('rc_tr3',-30.37,10.65,yaw=-90);a('rc_tr3',-30.31,-10.71,yaw=180)
for r,z in(('trf',10.8),('trb',-10.8)):lights(r,[(x,z) for x in(-26,-20.5,-15,-9.5,-4)])
for r,x in(('trl',-30.3),('trr',.3)):lights(r,[(x,z) for z in(-6.5,0,6.5)])
w(I['trr'],3,-6.8,2.0,'dclock')
a('ubench',4.0,9.15,t=OCH) if 0 else None
a('ubench',4.05,11.60,yaw=D,t=TE);a('ubench',8.5,11.60,yaw=D,t=OCH);a('pfiddle',6.32,11.6);lights('brid',[(4.0,10.4),(8.4,10.4)])
a('lounge',10.35,1.0,yaw=E);a('lounge',10.35,2.9,yaw=E);a('sidet',10.45,1.95);on(len(H.L),0,.5,0,'psucc');a('pmonst',10.3,4.35);lights('ugal',[(9.95,z) for z in(-2.6,1.2,4.6,7.6)])
a('rc_lbn',12.6,-1.92) if 0 else None
w(I['uh'],2,20.4,1.65,'a_venice');w(I['uh'],2,25.6,1.65,'a_whaler');a('rc_lbn',19.0,-.24,yaw=D);a('rc_lbn',26.6,-.24,yaw=D);lights('uh',[(x,-1.07) for x in(12.8,17.0,21.2,25.4,29.6,32.6)]);a('psnake',33.35,-.35)
w(I['pasu'],1,2.2,.93,'rc_bot');q_=a('cubby',12.82,3.25,yaw=E);on(q_,-.25,.86,0,'towelr');on(q_,.3,.86,0,'towel');lights('pasu',[(12.1,2.2)])
bath('bathu',15.24,3)
for x in(20.10,21.22,22.34,23.46,24.58):
    for z in(2.05,3.45):a('gm_bike',x,z,yaw=W)
a('gm_bike',26.45,2.6,yaw=E);w(I['spin'],3,2.2,1.5,'gym_mir');a('speak',27.15,4.05,yaw=E);w(I['spin'],2,21.6,1.9,'neonw');w(I['spin'],2,24.6,1.9,'neonw');lights('spin',[(x,z) for x in(20.8,23.4,26.0) for z in(1.3,3.2)])
row('gm_tmil',[(x,10.75) for x in(13.3,14.4,15.5,16.6)],0);row('gym_ell',[(17.8,10.8),(18.8,10.8)],0);row('gym_row',[(20.2,10.6),(21.2,10.6)],0)
a('gym_rck',24.6,10.95,yaw=D);a('gym_cbl',27.10,8.3,yaw=E);a('gm_dumb',15.0,4.75);a('gym_kbr',16.5,4.75);a('gym_med',17.55,4.75);[w(I['fit'],0,x,1.12,'gym_mir') for x in(19.4,21.23,23.06)];a('gm_bnch',21.2,7.0,yaw=0);a('gm_mat',17.2,7.4,yaw=90,t=BLU_);a('gym_bal',14.2,6.0,t=TE);a('plybx',24.6,5.2);a('ptree',11.7,11.4);a('gym_wat',11.42,8.25,yaw=W);a('gym_hlf',18.6,5.4,t=OCH)
lights('fit',[(x,z) for x in(14,18,22,26) for z in(6.4,10.0)])
[w(I['dance'],1,z,1.12,'gym_mir') for z in(7.25,9.08,10.91)];[w(I['dance'],0,x,1.02,'gym_brr') for x in(29.2,31.3)];a('gym_brf',33.0,7.4,yaw=90);a('speak',27.95,4.72);w(I['dance'],0,33.4,1.75,'a_dance') if 0 else None;a('upiano',36.05,6.6,yaw=E) if 0 else None;a('rc_cub',28.7,4.63) if 0 else None;lights('dance',[(x,z) for x in(30.2,33.9) for z in(6.4,10.2)])
row('gm_mat',[(29.9,3.35)],0,TE);row('gm_mat',[(32.6,3.35)],0,BLU_);[a('yogam',35.95,.55+.16*i,yaw=0,t=t) for i,t in enumerate(('#2f5d56','#7d3f4a','#b38a45'))];a('cubby',33.0,.32);on(len(H.L),0,.86,0,'towelr');a('gym_bal',35.9,2.2,t='#7d4f7f');a('pmonst',28.3,3.6);[a('gym_blb',31.6+.5*i,.45) for i in range(2)];lights('yoga',[(30.2,2.2),(33.9,2.2)]);lights('pl2',[(35.2,-1.07)])
# ---- the basement
H.y=YB;b=I['bcor'];zl=lambda r,P:[c(I[r],x,z,'rc_lgt') for x,z in P]
a('rc_bsh',12.95,-.24,yaw=D) if 0 else None
a('rc_lbn',11.0,-1.92) if 0 else None
a('rc_lbn',21.1,-1.92);w(b,0,20.9,1.6,'a_horses');w(b,2,20.6,1.6,'a_marsei');a('rc_lbn',28.2,-1.92);w(b,0,28.3,1.6,'a_lgeorg');a('ap_slm',32.9,-.30,yaw=D);zl('bcor',[(x,-1.07) for x in(3,7.5,12.8,17,21.2,25.4,29.6,32.6)])
for s in(-1,1):
    [a('rc_lan',-18.66,s*(1.90+q*.855),yaw=90) for q in(-1,1)];a('rc_msk',-27.70,s*1.90,yaw=90,t='#ffffff');a('rc_ret',-7.6,s*1.90,yaw=90,t=BLU_ if s>0 else '#8e2a2e');a('rc_bst',-2.75,s*1.95,yaw=E,t=TE if s>0 else OCH)
a('rc_bls',-5.6,-3.86);a('rc_bls',-5.6,3.86,yaw=D);a('rc_bsh',-1.35,-3.89) ;w(48,0,-14.0,2.35,'neonw');w(48,2,-14.0,2.35,'neonm');w(48,0,-20.0,2.35,'neonh');w(48,2,-20.0,2.35,'neonw')
zl('bowl',[(x,z) for x in(-24,-15.6) for z in(-1.9,1.9)]+[(-9.5,0),(-3.4,-1.9),(-3.4,1.9)])
a('dincp',4.3,5.0,yaw=0);a('dincp',7.7,5.0,yaw=0);[a('schch',x+q,5.0+s*.92,yaw=N if s<0 else D) for x in(4.3,7.7) for q in(-.45,.45) for s in(-1,1)];a('credenza',9.6,7.18,yaw=D);w(49,2,5.6,2.05,'rc_pen');w(49,2,9.6,1.75,'pscreen') if 0 else None;a('sl_scn',10.45,2.2,yaw=E) if 0 else None;zl('party',[(3.4,3.6),(7.6,3.6),(3.4,6.2),(7.6,6.2)]);w(49,2,2.6,2.0,'neonh') if 0 else None
[c(49,x,5.0,'paperl') for x in(4.3,7.7)]
# plant: sprinkler pump and water main, hot water, fresh-air machines, batteries of the solar roof
a('ap_fir',1.6,-11.35);w(50,0,4.3,1.15,'ap_wat');a('ptank',6.15,-11.65);a('wheat2',7.0,-11.65);a('wheat2',7.75,-11.65);a('wheat2',8.5,-11.65);a('boilr',.85,-8.6,yaw=W);a('boilr',.85,-7.3,yaw=W);a('ar_hrv',.70,-5.6,yaw=W);a('ar_hrv',.70,-4.7,yaw=W);a('ap_pmp',4.6,-7.6,yaw=0) if 0 else None;[w(50,3,z,1.55,'epanl') for z in(-11.2,-10.7,-10.2)];w(50,3,-8.9,1.0,'bk_bat') if 0 else a('bk_bat',10.86,-8.8,yaw=E);a('bk_bat',10.86,-7.4,yaw=E);a('usink',10.65,-5.6,yaw=E);a('ws_ext',10.75,-4.8,yaw=E);zl('mech',[(3.4,-9.6),(7.6,-9.6),(3.4,-5.0),(7.6,-5.0)])
a('canoe',15.35,-9.2);a('kayak',26.05,-9.4,yaw=0);a('supbd',17.15,-10.3);a('supbd',18.05,-10.3);a('ws_lum',20.6,-11.80) if 0 else None;q_=[a('steelsh',x,-11.72) for x in(20.0,21.2,22.4)];on(q_[0],0,1.18,0,'cooler');on(q_[1],0,1.18,0,'pcrate');on(q_[2],0,1.18,0,'pcrate2');a('hocgl',23.6,-6.4,yaw=20);a('gchss',20.6,-8.2);a('horsh',0,0) if 0 else None;a('croqt',20.6,-4.4);a('laddt',15.4,-5.2);a('lo_sld',23.6,-10.6);a('ar_snm',0,0) if 0 else None;a('conet',26.8,-3.2);a('conet',26.4,-3.5);zl('seas',[(17.8,-9.6),(24.2,-9.6),(17.8,-4.8),(24.2,-4.8)])
bath('bathb',15.24,3)
w(I['work'],1,3.6,1.62,'rc_skb');a('rc_bks',22.0,4.3);a('bikea',23.2,4.1,yaw=0);a('bikek',24.3,4.2,yaw=15);a('ws_ben',26.85,3.2,yaw=E);w(I['work'],3,3.2,1.62,'ws_pbw');a('ws_chr',27.15,5.3,yaw=E);w(I['work'],2,21.2,1.4,'cg_bik');a('ws_com',26.9,1.3,yaw=E);w(I['work'],2,25.6,1.6,'ws_pbb');zl('work',[(21.4,2.0),(25.2,2.0),(23.4,4.6)]);zl('pb',[(35.2,-1.07)])
# ---- outside
H.y=0
a('rc_lbn',11.3,14.75,yaw=D) if 0 else None
row('plntb2',[(3.35,12.62),(7.25,12.62)],0) if 0 else None
[a('pboxx',0,0) for i in range(0)]
a('obench',9.6,12.72);a('obench',12.6,12.72);a('bistro',15.2,13.6);a('foch',14.6,13.6,yaw=W);a('foch',15.8,13.6,yaw=E);a('pk_bin',19.3,12.75);[a('polive',x,12.75) for x in(2.2,8.1)]
row('picnic',[(-28.0,-13.9),(-15.2,-13.9),(-2.6,-13.9)],0);a('osofa',8.0,-12.95,yaw=D) if 0 else None;a('obench',7.4,-12.72,yaw=D);a('mlemt',10.4,-12.8)
# ---- floors, walls, ceilings
PC=['polconc','#b9b7b1'];GYF='w_floor0';RB=['rubber','#c2c6ca'];TR=['rubber','#e08a66'];TL=['square','#9fb0b2']
H.floor(court=GYF,sf=GYF,sb=GYF,sl=GYF,sr=GYF,vest=PC,lob=PC,desk=PC,climb=RB,gear=RB,st=PC,sl0=PC,sl1=PC,sq1=GYF,sq2=GYF,gymn=['loop','#33577a'],cor=PC,off=['loop','#5f7b86'],c1='rubber',c2='rubber',c0='rubber',cha=TL,chb=TL,fam=TL,bathu=TL,bathb=TL,cafe=PC,game=['loop','#5f6b70'],kids=['loop','#a9cdbd'],es=PC,pl=PC,hl0=PC,hl1=PC,
 trf=TR,trb=TR,trl=TR,trr=TR,brid=PC,ugal=PC,uh=PC,pasu=PC,spin=RB,fit=RB,dance=GYF,yoga='w_bamboo',pl2=PC,porch='concr',estep='concr',terr='concr',bcor=PC,bowl=['gridc','#6f86bd'],party='w_floor0',mech='concr',seas='concr',work=PC,pb=PC)
P=lambda r,t:H.paint(r,['paint',t])
P('vest court sf sb sl sr lob desk climb cor off kids trf trb trl trr brid ugal uh pasu dance fit cafe game st sl0 sl1 es pl hl0 hl1 pl2 gear','#f3f0ea');P('sq1 sq2','#fbfaf7');P('gymn','#d9e4ea');P('spin','#557089');P('yoga','#dfe3d6');P('bowl','#4d6fae');P('party','#f0d9b4');P('bcor pb','#ece8df');P('mech seas','#e6e4df');P('work','#d8dfd9')
for k in('cha','chb','fam','bathu','bathb'):H.paint(k,['stack','#eef1ef'])
for k,t in(('off.1','#2f6f78'),('cafe.1','#d98f3b'),('cafe.0','#f3f0ea'),('game.1','#2f6f78'),('kids.3','#e9c46a'),('kids.0','#a9cfc4'),('fit.0','#2f6f78'),('dance.3','#e6b8a2'),('pasu.1','#2f6f78'),('gear.0','#d98f3b')):H.S[k]=['paint',t]
H.S['desk.3']=['slats',None];H.S['vest.1']=['plyb',None];H.S['cor.2']=['plyb',None];H.S['uh.2']=['plyb',None];H.S['party.2']=['plyb',None]
for k in('court','lob','climb','vest','desk','ugal','brid'):H.S[k+'.4']=['plyb',None]
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if q[0] not in('court','lob','climb','vest','desk','ugal','brid','spin','bowl') and i not in H.P['out']),['paint','#f7f5f1']);H.ceil('spin','#22303f') if 0 else None;H.S['spin.4']=['paint','#9db0bf'];H.S['ext.0']=['cedar','#e2b98a'];H.S['ext.1']=['corrug','#3b444b'];H.S['ext.2']=['tinrf','#8d9498'];H.S['ext.3']=['concr','#b9b8b3'];H.S['ext.4']=['paint','#2f3539'];H.S['bowl.4']=['paint','#dfe4ec']
# ---- signs over the ways out, sprinklers everywhere, doors
X_=[(0,2,5.3,2.95),(6,2,5.3,2.95),(5,3,3.05,2.95),(3,0,-9.5,2.95),(3,0,-20.5,2.95),(8,0,3.5,2.95),(14,3,-1.07,2.75),(14,0,12.8,3.35),(20,2,17.2,3.0) if 0 else (20,2,16.13,2.95),(I['pl'],3,-1.07,2.55),(I['uh'],3,-1.07,2.75),(I['pl2'],0,35.2,2.95),(I['trr'],3,10.6,2.7) if 0 else (I['brid'],3,8.99+.3,2.9),(I['fit'],0,12.1,2.95),(I['dance'],0,34.9,2.6),(I['bcor'],3,-1.07,2.75),(b,0,12.8,3.18),(I['bowl'],3,-1.05,2.9),(I['kids'],0,29.9,2.75),(I['gymn'],2,30.7,2.75)]
for r,wl,u,y in X_:w(r,wl,u,y,'ap_exi')
SKIP={'c1','c2','c0','sl0','sl1','hl0','hl1'}
def hot(r,x,z):   # keep a head off a lamp, a fan or a skylight
    return any(q[1] in('rc_hib','rc_lgt','rc_fan','rc_dct','sconu','dpend','paperl') and abs(q[3][1]-ytop(r,x,z))<.02 and abs(q[3][0]-x)<(3.1 if q[1]=='rc_dct' and abs(q[4])<.1 else .85 if q[1]!='rc_fan' else .8) and abs(q[3][2]-z)<(3.1 if q[1]=='rc_dct' and abs(q[4])>.1 else .30 if q[1]!='rc_fan' else .8) for q in H.L)
def ytop(r,x,z):
    q=H.R[r];v=H.P.get('vault',{}).get(r);return float(__import__('vault').top(v['p'],x,z)) if v else (q[8] if len(q)>8 else 0)+(q[9] if len(q)>9 else H.P['H'])
n=0
for r,q in enumerate(H.R):
    if q[0] in SKIP or r in H.P['out']:continue
    W_,D_=q[3]-q[2],q[5]-q[4];nx,nz=math.ceil(W_/4.57),math.ceil(D_/4.57)
    for i in range(nx):
        for j in range(nz):
            x,z=q[2]+W_*(i+.5)/nx,q[4]+D_*(j+.5)/nz
            for dx,dz in((0,0),(.0,.45),(.0,-.45),(.95,.0),(-.95,.0),(.95,.45),(-.95,-.45)):
                sk=q[0]=='lob' and H.M.SKY[0]-.2<x+dx<H.M.SKY[1]+.2 and H.M.SKY[2]-.2<z+dz<H.M.SKY[3]+.2;gl=q[0]=='court' and abs(x+dx+15)<1.5
                if not(hot(r,x+dx,z+dz) or sk or gl):c(r,x+dx,z+dz,'sp_hed',on=0);n+=1;break
print(n,'sprinkler heads')
FD='#7f8a86';d2=lambda p,q,t:{(I[p],I[q]):t,(I[q],I[p]):t}
ex={}
for p,q in(('vest','porch'),('vest','lob'),('sr','lob'),('sb','terr'),('climb','terr'),('pl','estep'),('cafe','porch')):ex.update(d2(p,q,('drpsh',BLK)))
for p,q in(('cor','pl'),('uh','pl2'),('bcor','pb'),('bcor','mech'),('climb','gear'),('cor','gymn')):ex.update(d2(p,q,('drfir',FD)))
for p,q in(('bcor','bathb'),('bcor','c0')):ex.update(d2(p,q,('drysw','#ecd9b8')))
for p,q in(('bcor','seas'),):ex.update(d2(p,q,('drfir',FD)))
for p,q in(('ugal','fit'),('uh','spin'),('uh','yoga'),('yoga','dance'),('fit','dance'),('cor','sq1'),('cor','sq2'),('game','kids'),('cor','kids'),('desk','off')):ex.update(d2(p,q,('drysg',BLK)))
H.doors(('drpsh',BLK),('drpsh',BLK),('drysw','#ecd9b8'),only=set(k for k in ex)|{(b,I['seas']),(I['seas'],b),(b,I['work']),(I['work'],b)},extra=ex)
H.save()
