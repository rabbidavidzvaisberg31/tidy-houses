"""Furnishes the panel apartment house: a one-room home of the 1960s below, two neighbors of the 1970s above it, a bigger family home of the 1980s on top -> site/start_sovi.json"""
from startlib import *
H=House('sovi');a,on,w,c=H.a,H.on,H.w,H.c;U,V=H.M.U,H.M.V
# ---- the stairwell everybody shares
c(0,-.55,3.6,'vn_bul');a('dmat',-.55,4.15);w(0,1,2.6,1.45,'sb_rad');a('prubber',-.98,3.0);a('bikek',-.92,1.45)
# ---- first floor: one room to live, eat and sleep in, 1960s
a('sb_sof',-5.05,3.42,yaw=W,t='#8ab09a');a('sb_run',-3.35,2.55,t='#ffffff');t=a('sb_tbl',-3.05,1.02);on(t,-.40,.76,0,'sb_tea',20)
[a('sv_chr',x,z,yaw=y,t='#d9b48c') for x,z,y in((-3.55,1.72,D),(-2.55,1.72,D),(-3.05,.32,N))];a('sb_arm',-1.95,3.35,yaw=E,t='#e0a070');a('sb_flr',-1.75,4.22);a('sv_drs',-1.66,1.75,yaw=E);k=len(H.L);on(k,-.25,.79,0,'turnt');on(k,.45,.79,0,'sv_tel');a('sv_crt',-1.68,.68,yaw=E)
w(1,0,-4.45,1.40,'sb_crp');n=a('sv_nst',-5.18,.40,yaw=W);on(n,0,.55,0,'vn_tb2');c(1,-3.3,2.5,'sb_lmp');w(1,3,2.95,1.6,'sv_stg')
a('sb_frg',-5.16,-1.42,yaw=W);a('sb_stv',-5.20,-2.12,yaw=W);b=a('ct_drw',-5.17,-2.66,yaw=W,t='#e8e4d8');on(b,0,.91,0,'board');s=a('ct_sink',-5.16,-3.34,yaw=W,t='#e8e4d8')
t=a('no_ktb',-3.60,-3.95);on(t,-.30,.77,.05,'sb_jar');on(t,.35,.77,0,'sb_tea',-30);[a('wstool',x,z) for x,z in((-3.90,-3.22),(-3.20,-3.22))];w(2,3,-3.50,1.55,'sb_rad');a('sv_bas',-1.76,-4.15,yaw=E,t='#d8c8a8');on(len(H.L),0,.99,0,'sb_jar');c(2,-3.6,-2.7,'vn_bul');w(2,2,-4.6,1.7,'sv_clk')
a('tub',.32,-4.10);a('toilet',-.95,-4.22);a('psink',.90,-2.02,yaw=D);w(3,2,.90,1.55,'sv_mir');a('bmat',.25,-3.10);c(3,0,-3.1,'vn_bul');a('washer',-.05,-2.08,yaw=D)
# ---- strollers, bicycles, sleds; every home has a plank bin for potatoes
a('bikea',4.95,1.9);a('bikea',4.25,2.1,t='#b05a4a');a('trike',4.6,.35,yaw=30);a('ch_sld',2.05,3.85,yaw=8);w(4,1,2.75,1.35,'lo_ski');[a('sv_crt',1.70,z,yaw=W) for z in(1.35,.80)];a('ladder',5.10,-1.05);a('sv_bik',3.0,3.7,yaw=20);c(4,3.4,1.5,'vn_bul');c(4,3.4,-.7,'vn_bul')
a('boilr',3.62,-4.18);a('wheat1',4.72,-4.22);w(5,3,-2.6,1.45,'epanl');a('broom',5.2,-1.95,yaw=D);c(5,4.2,-3.0,'vn_bul')
a('rackd',2.12,-4.28);a('shoer',1.62,-2.95,yaw=W);c(6,2.1,-3.2,'vn_bul')
# ---- second floor, left: 1970s
H.y=U
c(7,-.55,3.6,'vn_bul');a('prubber',-.98,4.22);a('pstool',-.98,2.6);on(len(H.L),0,.53,0,'pcact')
a('sb_wal',-1.62,2.62,yaw=E);a('sb_sof',-5.05,-.02+.55+.55,yaw=W,t='#c87a70');w(8,0,-5.02+.02,1.45,'sv_owl');a('sb_run',-3.55,2.15);t=a('sv_cof',-4.05,1.10,yaw=W);on(t,0,.37,0,'sb_tea',40);a('sb_arm',-3.20,3.62,yaw=150,t='#a8b0d0');a('sb_flr',-5.18,2.72);a('sv_ter',-5.15,3.45);c(8,-3.5,2.0,'sb_lmp')
a('sb_frg',-3.34,-4.22,t='#f0e4c0');a('sb_stv',-5.20,-2.35,yaw=W);s=a('ct_sink',-5.16,-3.05,yaw=W,t='#c8d4c4');b=a('ct_drw',-5.17,-3.72,yaw=W,t='#c8d4c4');on(b,0,.91,0,'sv_can',0)
t=None;w(9,3,-2.6,1.55,'sb_rad');w(9,1,-1.45,1.6,'sv_clk');a('sb_jar',-4.25,-4.38);c(9,-4.2,-2.8,'vn_bul')
a('rackd',-2.12,-4.28);a('hamper',-2.62,-3.15);c(10,-2.1,-2.8,'vn_bul')
a('toilet',-.66,-4.22);a('bt_bskt',-1.02,-3.45);a('psink',-.30-.02,-3.05,yaw=E);w(11,3,-3.05,1.55,'th_mir');c(11,-.66,-3.1,'vn_bul')
# ---- second floor, right: a neighbor who reads, plays chess and sews
a('sb_sof',5.03,.0,yaw=E,t='#9aa6c8');w(12,3,-.35,1.55,'sv_stp');a('sb_run',3.55,1.35);t=a('sb_tbl',2.55,3.15,yaw=W);on(t,-.10,.76,0,'tu_chs');[a('sv_chr',x,3.15,yaw=y,t='#9ab0b8') for x,y in((1.80,W),(3.30,E))];a('pl_acc',4.55,2.55,yaw=-30);a('sb_arm',5.00,1.95,yaw=E,t='#ffffff');a('sb_flr',5.15,3.95);b=a('sv_wal',1.60,1.15,yaw=W);c(12,3.4,1.6,'sb_lmp')
a('sb_frg',5.15,-2.10,yaw=E);a('sb_stv',5.20,-2.72,yaw=E);s=a('ct_sink',5.16,-3.40,yaw=E,t='#d8c0a0');b=a('ct_drw',5.17,-4.05,yaw=E,t='#d8c0a0');on(b,0,.91,0,'sb_jar');t=a('sv_cub',3.32,-3.05,yaw=W);w(13,1,-3.0,1.55,'sb_rad');c(13,4.2,-3.1,'vn_bul')
a('rackd',2.12,-4.28);a('hamper',2.60,-3.15);c(14,2.1,-2.8,'vn_bul')
a('toilet',.66,-4.22);a('psink',.32,-3.10,yaw=W);w(15,1,-3.10,1.55,'th_mir');c(15,.66,-3.1,'vn_bul')
# ---- third floor: two apartments joined into one for a big family, 1980s
H.y=V
c(16,-.55,3.6,'vn_bul');a('prubber',-.98,3.5);a('shoer',-1.08,2.2,yaw=W)
a('sb_wal',-1.62,2.62,yaw=E,t=None);a('sb_sof',-5.05,.52+.50,yaw=W);a('sb_run',-3.55,2.1);t=a('sv_cof',-4.05,1.02,yaw=W);on(t,0,.37,0,'sb_tea',70);[a('sb_arm',-3.55,3.85,yaw=D,t='#c87a70')];a('no_acc',-4.95,2.55,yaw=60);w(17,0,-4.45,1.45,'sb_crp');c(17,-3.5,2.0,'sb_lmp')
a('sb_frg',-5.16,-1.42,yaw=W);a('sb_stv',-5.20,-2.12,yaw=W);b=a('ct_drw',-5.17,-2.66,yaw=W,t='#b8ccd8');on(b,0,.91,0,'sv_can');s=a('ct_sink',-5.16,-3.34,yaw=W,t='#b8ccd8');t=a('sb_tbl',-3.35,-3.75);on(t,-.45,.76,0,'sb_jar');on(t,.30,.76,0,'sb_tea',10);[a('sv_chr',x,z,yaw=y,t='#e0c8a0') for x,z,y in((-3.85,-3.02,D),(-2.85,-3.02,D))];w(18,3,-3.45,1.55,'sb_rad');c(18,-3.4,-2.7,'vn_bul')
a('tub',.32,-4.10);a('toilet',-.95,-4.22);a('psink',.90,-2.02,yaw=D);w(19,2,.90,1.55,'sv_mir');a('washer',-.05,-2.08,yaw=D);a('bmat',.25,-3.10);c(19,0,-3.1,'vn_bul')
a('sb_run',3.6,1.9);a('platf',3.55,3.40,yaw=D);a('sv_war',1.70,.55,yaw=W);a('sv_war',1.70,1.70,yaw=W);n=a('sv_nst',4.84,4.34,yaw=D);on(n,0,.55,0,'vn_tb2');w(20,3,-.55,1.5,'sv_btf');a('sv_drs',5.24,-.55,yaw=E);on(len(H.L),.3,.79,0,'globew');c(20,3.4,1.6,'sb_lmp')
a('bunk',4.86,-3.45,yaw=N);a('schd',3.45,-4.20);a('blocks',3.7,-2.9);a('duck',3.95,-2.55,yaw=40);w(21,1,-3.2,1.5,'sv_stg');c(21,4.0,-3.1,'vn_bul')
a('rackd',2.12,-4.28);a('hamper',2.55,-2.2);c(22,2.1,-3.2,'vn_bul')
# ---- balconies: jars, skis, a folding chair
for y,k in((U,0),(V,1)):
    H.y=y;a('sv_lwn',-2.55,5.15,yaw=200);a('sb_jar',-3.15,5.45);a('ch_sld' if k else 'pcact',-3.35 if k else -2.05-.12,5.05 if k else 5.62,yaw=W)
H.y=0
H.doors(('drwtwo','#7a5236'),('drwtwo','#7a5236'),('drwone','#f2ede0'),extra={(8,24):('drvnd','#f2ede0'),(17,25):('drvnd','#f2ede0')})
P=H.paint;TI=None
for r in('stair','land','top'):P(r,'#dfe4d2')
P('living','#e8dcb8');P('livb','#dcc8a4');P('livc','#c9d2c4');P('livd','#e6cfc0');P('bed','#d2d6e4');P('kids','#e6dca8')
P('kitchen','#d6e2dc');P('kitb','#efe0b0');P('kitc','#e4d8c8');P('kitd','#d4e0ea');P('bath bathb bathc bathd','#d8e6ea');P('store mech','#e2ded2');P('closet nook nookc cld','#ece4d4')
H.floor(**{r:'vnpar' for r in('living','livb','livc','livd','bed','kids')},**{r:['linol','#b89a72'] for r in('kitchen','kitb','kitc','kitd','nook','nookc','closet','cld')},**{r:['concr','#cfcac0'] for r in('stair','land','top','store','mech','stoop','balb','bald')},**{r:'square' for r in('bath','bathb','bathc','bathd')})
H.S['ext.0']=['stucco','#e0d2b8'];H.S['ext.1']=['paint','#5f8f9a'];H.S['ext.2']=['concr','#8a8a86'];H.S['ext.3']=['concr','#a9a59c'];H.S['ext.4']=['paint','#f2f0ea']
H.save()
