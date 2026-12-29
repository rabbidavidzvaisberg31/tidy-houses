"""Furnishes the apartment tower and its penthouse of 1928 -> site/start_pent.json"""
from startlib import *
from math import pi
H=House('pent');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};V,U,T_=M.V,M.U,M.T
EM,WI,GO,IV,NV,TE,PL,BK='#2f6650','#7c2f3a','#c99a44','#efe6d2','#2c3b57','#3f7f80','#5f4560','#26221f'
top=lambda:len(H.L)
def sco(r,*l):[w(I[r],q,u,1.85,'de_scn') for q,u in l]
def bed(x,z,yaw,t,nt,s=(-1,1)):
    r=math.radians(yaw);a('de_bed',x+1.08*math.sin(r),z+1.08*math.cos(r),yaw=yaw,t=t)
    for k in s:n=a('de_nig',x+k*1.24*math.cos(r)+.24*math.sin(r),z-k*1.24*math.sin(r)+.24*math.cos(r),yaw=yaw,t=nt);on(n,0,.58,-.03,'de_tlp')
def shelf(h,rows):
    for y,l in zip((.125,.490,.855,1.22),rows):
        for i,o in enumerate(l):
            if o:on(h,(-.16,.12)[i],y,.0,o)
# the lobby
r=I['lobby'];a('ph_des',2.20,.70,yaw=E);a('de_stl',2.84,.70,t=EM);w(r,1,-.58,1.45,'ph_box');a('ph_ban',-2.28,6.77,yaw=135,t=EM);a('ph_ban',2.28,6.77,yaw=-135,t=EM);a('de_cof',-1.30,5.85) if 0 else None
t=a('de_con',-.38,-3.80);on(t,0,.83,0,'de_vas',0,TE);w(r,0,-.38,1.72,'de_mir');a('de_urn',-2.82,-3.68);a('de_urn',2.80,-2.42) if 0 else None;c(r,0,2.0,'ph_cha');c(r,0,-2.7,'de_chd');c(r,0,6.2,'de_flu');sco('lobby',(1,2.6),(1,6.0),(3,5.9),(3,-.55));a('dmat',0,7.25);a('rugar2',0,4.6,yaw=90,t=EM);a('umbst',1.30,7.42)
r=I['back'];w(r,2,3.6,1.65,'hooks');a('cg_lk1',6.25,-4.38,yaw=D);a('exting',-.45,-4.5) ;c(r,2.6,-5.3,'flush');c(r,.2,-6.3,'flush')
r=I['bike'];[a('bikea',-5.55,z,yaw=90,t=t) for z,t in((-7.15,EM),(-6.45,WI),(-5.75,NV))];a('bikek',-5.75,-4.95,yaw=90);w(r,2,-4.9,1.35,'cg_bik');a('steelsh',-3.60,-5.6,yaw=E);c(r,-4.9,-5.6,'flush');c(r,-4.9,-2.6,'flush')
r=I['mail'];[a('pshelf',x,-.76) for x in(-5.85,-4.55)];a('cardb',-6.15,2.66);a('cardb',-6.17,2.68,y=.345,yaw=8);a('cardb',-5.60,2.64,yaw=4);t=a('de_tb',-4.35,2.58,yaw=D);on(t,.2,.76,0,'cardb');a('cardb',-3.60,2.68);c(r,-4.9,1.0,'flush')
r=I['office'];t=a('de_dsk',-5.05,5.25,yaw=D);on(t,-.05,.76,.02,'de_typ',0,BK);on(t,.45,.76,-.1,'de_pho');a('de_tc',-5.05,5.95,yaw=D,t=WI);a('de_cha',-4.0,4.05,yaw=150,t=BK) if 0 else a('de_tc',-4.95,4.30,t=WI);s=a('de_shl',-5.75,3.33);shelf(s,(('books','books2'),('books2','books'),('booken','books2'),('de_clk',None)));a('prubber',-3.62,7.28);a('de_tal',-3.62,6.35,yaw=E);w(r,0,-4.05,1.75,'a_ferry');a('rugdr2',-5.05,5.0,t=NV);c(r,-4.9,5.3,'de_pen')
r=I['lounge'];a('de_sof',5.02,.34,t=WI);t=a('de_cof',5.02,1.62);on(t,.1,.42,.05,'booken');a('de_arm',3.95,2.55 if 0 else 2.62,yaw=150,t=GO) if 0 else None;a('de_arm',6.0,1.75,yaw=-70,t=GO);a('piano',6.20,4.66,yaw=E);a('pstool',5.50,4.66);t=a('de_tb4',4.55,5.95);on(t,0,.76,0,'chess');[a('de_din',4.55+.80*math.sin(q),5.95+.80*math.cos(q),yaw=180+math.degrees(q),t=EM) for q in(0,pi/2,pi,-pi/2)];a('prubber',6.22,7.30);s=a('de_shl',3.45,6.72,yaw=W);shelf(s,(('books','books2'),('books2','books'),('books','booken'),('de_gaz',None)));a('de_gra',3.62,.10);a('rugar',4.85,1.75,yaw=90,t=WI);w(r,0,4.85,1.85,'a_moon');c(r,4.85,1.9,'de_chd');c(r,4.6,5.9,'de_chd')
r=I['gwc'];a('de_ped',4.45,-.57,yaw=D,t=EM);w(r,2,4.45,1.62,'de_med');a('toilet',5.55,-.67,yaw=D);w(r,0,4.6,1.25,'towbar');c(r,4.9,-1.45,'de_flu')
r=I['jan'];a('usink',6.24,-3.40,yaw=E);a('steelsh',4.75,-2.99,yaw=D);a('broom',5.65,-2.86,yaw=D);c(r,4.9,-3.35,'flush')
# the penthouse, lower floor
H.y=V
r=I['hall'];t=a('de_con',-2.95,-.32,yaw=W);on(t,-.2,.83,0,'de_pho',0,IV);on(t,.22,.83,0,'de_va2',0,GO);w(r,1,-.32,1.72,'de_sun');a('grcl',1.20,-.42,yaw=E);a('de_urn',-2.84,-3.68);a('de_urn',1.13,-3.68);sco('hall',(1,-2.62),(3,-2.62),(1,.32));c(r,-2.45,-3.25,'de_flu');c(r,.75,-.05,'de_flu')
r=I['living'];f=a('ph_fir',-2.92,1.76,yaw=W);on(f,0,1.36,-.10,'de_clk');on(f,-.45,1.36,-.10,'de_va2',0,TE);on(f,.45,1.36,-.10,'de_gaz')
w(r,1,1.76,2.25 if 0 else 2.30,'de_sun') if 0 else None;a('de_sof',-1.05,5.00,yaw=D,t=EM);t=a('de_cof',-1.10,3.72);on(t,.12,.42,.05,'booken',15);on(t,-.18,.42,-.05,'de_vas',20,GO);a('de_arm',-2.30,3.34,yaw=W+15 if 0 else 115,t=GO);a('de_arm',.22,3.30,yaw=E,t=GO);t=a('de_sid',.36,4.98);on(t,0,.57,0,'de_tlp');a('rugar',-1.05,3.45,t=EM)
a('grandp',3.80,4.30,yaw=-150);a('de_gra',1.55,.93);w(r,0,1.55,1.95,'a_calmse');a('de_flo',2.42,5.22);a('de_urn',4.54,2.98) if 0 else None;a('prubber',4.58,.98);a('de_scr',2.35,.88) if 0 else None;c(r,.85,3.1,'ph_cha');sco('living',(1,3.25),(3,1.15) if 0 else (0,2.45))
r=I['dining'];t=a('de_tab',-4.92,3.15,yaw=90);[a('de_din',-4.92+s*.74,3.15+z,yaw=E if s>0 else W,t=PL) for s in(-1,1) for z in(-.58,.58)];[a('de_din',-4.92,3.15+s*1.24,yaw=D if s>0 else N,t=PL) for s in(-1,1)];on(t,0,.76,0,'de_va2',0,GO);on(t,-.55,.76,0,'candle');on(t,.55,.76,0,'candle');t=a('de_con',-3.86,.92);on(t,0,.83,0,'de_vas',0,IV);w(r,0,-3.86,1.75,'a_peach');a('de_urn',-6.22,5.22);a('prubber',-6.28,1.02);w(r,3,2.2,1.80,'a_rosfru');a('rugdr',-4.92,3.15,t=PL);c(r,-4.9,3.1,'ph_cha');sco('dining',(1,1.75),(1,4.55))
r=I['kitchen'];a('de_ran',-5.92,-3.66,t=IV);w(r,0,-5.92,2.10,'hd_str');a('de_bas',-5.02,-3.68,t=TE);w(r,0,-4.98,1.86,'de_wal',TE);a('de_bas',-6.22,-2.90,yaw=W,t=TE);a('de_snk',-6.22,-2.03,yaw=W,t=TE);a('de_bas',-6.22,-1.17,yaw=W,t=TE);a('de_drw',-6.22,-.54,yaw=W,t=TE);a('de_fri',-6.16,.15,yaw=W,t=IV);w(r,1,-.52,1.86,'de_wal',TE)
a('kettle',-6.15,-3.76,y=.92 if 0 else 1.0) if 0 else None;a('toast',-5.02,-3.70,y=.91);a('soapd',-6.36,-1.36,y=.92);a('jarp',-6.22,-1.05,y=.91);t=a('de_tb',-3.86,-.36,yaw=90,t=GO);[a('de_tc',-4.58,-.36+z,yaw=W,t=WI) for z in(-.28,.28)];on(t,0,.76,0,'mlemb');w(r,3,-.36,1.85,'de_wck',WI);a('trashp',-3.62,-3.72);c(r,-4.9,-1.7,'de_pen')
r=I['serv'];a('washer',-6.18,-7.31);a('dryer',-5.50,-7.31);on(top()-1,0,.86,0,'deterg');a('usink',-4.80,-7.34);a('pshelf',-3.06,-6.32,yaw=E);a('pshelf',-3.06,-4.98,yaw=E);a('gm_jars',-6.28,-4.95,yaw=W);a('hamper',-4.05,-7.35);a('ironb',-5.15,-5.05,yaw=0);c(r,-4.9,-5.9,'de_flu')
r=I['lib'];a('og_lad',2.02,-3.40,yaw=W);a('bs_bks',1.84,-.30,yaw=W);t=a('de_dsk',4.02,-3.02,yaw=E);on(t,0,.76,.02,'de_typ',0,EM);on(t,.52,.76,-.05,'de_tlp');a('de_din',4.55,-3.02,yaw=E,t=WI);a('de_cha',4.22,.05,yaw=-140,t=BK);t=a('de_sid',3.55 if 0 else 4.52,-.42 if 0 else -.38) if 0 else None;a('rugdr2',3.15,-1.6,t=WI);a('globew',0,0) if 0 else None;w(r,3,-.30,1.95,'a_stars') if 0 else None;c(r,3.2,-2.2,'de_chd');w(r,2,2.2,1.95,'a_toledo')
r=I['pass'];w(r,2,-.50,1.60,'de_wck',IV) if 0 else None;a('umbst',-.48,-4.35);w(r,1,-5.2,1.75,'a_venice');c(r,.02,-5.4,'de_flu')
r=I['powder'];a('de_ped',2.24,-5.30,yaw=E,t=BK);w(r,3,-5.30,1.62,'de_med');a('toilet',2.15,-6.75,yaw=E);w(r,2,1.35,1.25,'towbar');c(r,1.65,-6.1,'de_flu')
r=I['closet'];a('closet',-1.75,-7.37);c(r,-1.75,-6.7,'de_flu')
r=I['snug'];a('de_div',3.92,-7.24,t=EM);t=a('de_shl',2.81,-6.45,yaw=W);shelf(t,(('recds','books2'),('recds','books'),('recds','books2'),('de_va2',None)));a('vgram',2.94,-5.15,yaw=W);a('de_arm',4.25,-5.20,yaw=-125,t=WI);t=a('de_sid',4.52,-5.92 if 0 else -7.32) if 0 else None;a('rugdr1',3.65,-6.05,t=EM);w(r,2,4.35,1.85,'a_violin');c(r,3.7,-6.2,'de_pen')
# upstairs
H.y=U
r=I['landu'];t=a('de_nig',1.21,-.02,yaw=E);on(t,0,.58,-.03,'de_tlp');w(r,3,-.02,1.62,'a_boating');a('de_urn',1.13,-3.68);a('de_pou',-2.80,-3.62,t=GO);w(r,1,-3.2,1.70,'a_applbl');sco('landu',(1,.25),(3,-2.6));c(r,-2.45,-3.25,'de_flu')
r=I['sit'];a('de_arm',-2.45,1.42,yaw=60,t=TE);a('de_arm',-2.45,2.80,yaw=120,t=TE);t=a('de_sid',-2.82,2.10,yaw=W);on(t,0,.57,0,'de_tlp');a('ph_tel',.62,2.86,yaw=0);t=a('de_dsk',1.08,1.55,yaw=E);on(t,-.1,.76,0,'booken');on(t,.45,.76,-.1,'de_fan',0,TE);a('de_tc',.42,1.55,yaw=W,t=GO);a('rugdr1',-1.45,2.1,t=TE);w(r,0,.55,1.70,'a_seasid');w(r,1,2.1,1.72,'de_mir');c(r,-.85,2.1,'de_chd')
r=I['main'];bed(1.60,1.72,W,PL,None);t=a('de_drs',4.08,-1.61);on(t,-.35,.86,0,'perfum');on(t,.35,.86,0,'jewel');w(r,0,4.08,1.55,'de_mir');a('de_cha',4.25,2.98,yaw=-140,t=PL) if 0 else a('de_arm',4.28,2.95,yaw=-135,t=PL);a('rugar',3.35,1.75,yaw=90,t=PL);a('de_flo',1.86,-.28) if 0 else None;c(r,3.3,.8,'de_chd');w(r,1,-.25,1.72,'a_lilies')
r=I['dress'];a('closet',1.84,-3.31,yaw=W);a('de_war',3.98,-2.36,yaw=D);a('wardr',4.12,-4.26);t=a('de_ves',4.58,-3.32,yaw=E);on(t,.45,.63,0,'perfum');a('de_pou',3.72,-3.32,t=PL);c(r,3.2,-3.3,'de_flu')
r=I['mbath'];a('de_bth',4.42,-6.62,yaw=E,t=IV);a('shower',4.31,-5.24,yaw=E);[(a('de_ped',1.57,z,yaw=W,t=EM),w(r,1,z,1.62,'de_med')) for z in(-6.30,-5.35)];a('toilet',2.02,-7.29);a('de_pou',3.05,-7.28,t=GO);a('bmat',3.55,-6.62,yaw=90);w(r,2,4.25,1.25,'towbar') if 0 else w(r,2,1.75,1.25,'towbar');c(r,3.0,-6.1,'de_chd')
r=I['two'];bed(-5.02,-1.18,N,EM,None,(-1,));a('wardr',-6.20,2.45,yaw=W);t=a('de_dsk',-4.75,3.16,yaw=D);on(t,.4,.76,0,'de_tlp');on(t,-.2,.76,0,'books2');a('de_tc',-4.75,2.50,t=GO);a('de_tal',-3.55,1.35,yaw=E);on(top(),0,1.22,-.1,'de_clk');a('rugdr',-4.95,.95,t=EM);w(r,3,.55,1.65,'a_pines');c(r,-4.9,1.3,'de_pen')
r=I['three'];[a('bs_bd2',-4.30,z,yaw=E,t=NV) for z in(-5.42,-3.42)];t=a('de_nig',-3.52,-4.42,yaw=E);on(t,0,.58,-.03,'de_tlp');t=a('de_dsk',-6.17,-3.45,yaw=W);on(t,-.4,.76,0,'globew');on(t,.2,.76,0,'books2');a('de_tc',-5.68,-3.45,yaw=E,t=WI);a('dollh',-5.60,-1.57,yaw=D);a('rhorse',-4.55,-1.98,yaw=-150) if 0 else a('gr_blk',-4.55,-1.60,yaw=D);a('rugdr1',-5.95,-4.75,t=NV) if 0 else None;w(r,2,-6.05,1.55,'a_winter') if 0 else None;c(r,-4.9,-3.7,'de_pen')
r=I['passu'];a('de_war',.86,-5.25,yaw=E);w(r,3,-7.0,1.65,'a_olean');c(r,.25,-5.6,'de_flu')
r=I['bath'];a('de_bth',-3.52,-7.23,t=TE);a('de_ped',-2.10,-7.37,t=IV);w(r,0,-2.10,1.62,'de_med');a('toilet',-2.45,-6.52,yaw=D);a('bmat',-3.30,-6.62);w(r,2,-3.55,1.25,'towbar');c(r,-2.5,-6.9,'de_flu')
r=I['clos'];a('steelsh',-6.27,-6.92,yaw=W);a('lf_rck',-4.71,-6.92,yaw=E);c(r,-5.5,-6.9,'de_flu')
# the sun room and the gardens in the sky
H.y=T_
r=I['sol'];a('de_cha',-2.42,-.32,yaw=130,t=TE);a('prubber',-2.88,.36);a('de_cha',.85,-.10,yaw=-130,t=TE);t=a('de_dtb',1.08,-3.0,t=IV);a('de_urn',1.13,-3.70);a('prubber',-2.90,-3.72);a('prubber',.42,-3.76);c(r,-2.45,-3.25,'de_flu')
a('ph_per',3.25,2.12);[a('de_dck',x,2.15,yaw=180,t=t) for x,t in((2.55,TE),(3.95,GO))];a('de_dtb',3.25,2.45,t=IV);a('de_urn',-1.95,1.10);a('de_urn',.22,1.10);a('de_urn',4.45,.62) if 0 else None
a('gd_pot',-3.72,-3.60,yaw=E);[a('gd_box' if 0 else 'de_urn',-6.02,z) for z in(-6.9,-4.6,-.2,2.8)];t=a('de_tb',-5.15,.95,yaw=90,t=TE);[a('de_tc',-5.15,.95+s*.80,yaw=D if s>0 else N,t=IV) for s in(-1,1)];[a('de_dck',-5.05,z,yaw=90,t=WI) for z in(-3.4,-2.2)]
[a('de_urn',4.35,z) for z in(-6.9,-4.3,-.1)];a('de_dck',3.25,-3.0,yaw=-90,t=EM);a('de_dtb',3.5,-2.3 if 0 else -2.25,t=IV)
H.y=U
t=a('de_tb4',-4.2,4.70,t=IV);[a('de_tc',-4.2+.93*math.sin(q),4.70+.93*math.cos(q),yaw=180+math.degrees(q),t=TE) for q in(.5,2.6,4.7)];a('de_dck',3.55,4.62,yaw=180,t=GO);[a('de_urn',x,4.12) for x in(-2.05,.45,4.40)]
H.y=V
a('ph_tel',5.75,6.75,yaw=0);[a('de_dck',x,6.75,yaw=180,t=EM) for x in(-4.9,-3.7)];a('de_dtb',-4.3,6.95,t=IV);t=a('de_tb4',3.4,6.85,t=IV);[a('de_tc',3.4+s*.82,6.85,yaw=E if s>0 else W,t=WI) for s in(-1,1)];[a('de_urn',x,6.42) for x in(-6.12,-2.05,.02,2.52)];[a('de_urn',6.12,z) for z in(-7.1,-3.2,.4,4.1)]
# below
H.y=-2.80
r=KI=M.KI;R2={q[0]:i for i,q in enumerate(H.R) if i>=KI};a('steelsh',6.24,-5.0,yaw=E);c(R2['cst'],3.2,-5.4,'flush');c(R2['cst'],.2,-6.0,'flush')
a('de_con',-2.0,-.42,yaw=D) if 0 else None;[c(R2['chall'],x,-2.1,'de_flu') for x in(-1.7,1.7)]
r=R2['mech'];a('boilr',-5.70,-7.27);a('wheat1',-4.55,-7.32);a('wsoft',-3.85,-7.40);w(r,1,-4.6,1.45,'epanl');t=a('ws_ben',-6.08,-2.45,yaw=W);w(r,1,-2.45,1.72 if 0 else 1.65,'ws_pbt');a('ws_ext',-3.42,-1.0);a('steelsh',-3.55,-4.6,yaw=E);a('firwd',0,0) if 0 else None;[c(r,-4.9,z,'flush') for z in(-6.0,-2.2)]
r=R2['laun'];[a('washer',x,-3.66) for x in(3.95,4.60)];[a('dryer',x,-3.66) for x in(5.25,5.90)];a('deterg',3.95,-3.72,y=.86);a('usink',6.24,-2.35,yaw=E);t=a('de_tb',5.35,-.62,yaw=D,t=TE);a('dryrk',4.10,-.60,yaw=D);[c(r,x,-2.1,'flush') for x in(4.0,5.8)]
r=R2['gym'];a('gm_tmil',-5.95,1.25,yaw=0);a('gm_bike',-4.75,.95);a('gm_bnch',-4.1,4.85);a('gm_dumb',-6.26,4.85,yaw=W);a('gym_med',-6.18,6.70);a('yogam',-.80,6.9);w(r,1,3.3,1.35,'mirr') if 0 else None;w(r,3,3.2,1.35,'mirr');a('locker' if 0 else 'cg_lk1',-.44,.75,yaw=E);a('cg_lk1',-.44,1.07,yaw=E);[c(r,x,z,'flush') for x in(-4.8,-1.8) for z in(2.0,5.6)]
r=R2['stor'];[a('tc_lok',6.24,z,yaw=E) for z in(1.10,2.72,4.34)];[a('pshelf',x,7.42,yaw=D) for x in(1.0,2.3)];a('cardb',.35,2.6,yaw=10);a('cardb',.33,2.58,y=.345);a('cardb',.38,3.3);[c(r,x,z,'flush') for x in(1.7,4.8) for z in(1.8,5.6)]
H.y=0
E_=M.EXT;dd=lambda n,m:(I[n],I[m]);fd={dd('lobby','porch'):('drfra' if 0 else 'drgla','#8a6a42')}
[fd.update({dd(p,q):('drfre' if 0 else 'drgla','#3a3a38')}) for p,q in(('living','terr'),('living','terre'),('lib','terre'),('sit','terru'),('sol','roof'),('sol','roofe'),('sol','roofw'))]
SK=tuple((min(p,q),max(p,q)) for p,q in())
lift={(I[h],I[l]) for h,l in(('lobby','l0'),('hall','l1'),('landu','l2'),('sol','l3'))}|{(KI+1,KI+6)}
H.doors(('drgla','#8a6a42'),('drgla','#3a3a38'),('drfla','#7a4a30'),skip=lift,extra=fd)
H.floor(lobby='diamt',back='check',bike='concr',mail='linol',office='w_walnut',lounge='basketw',gwc='check',jan='concr',hall='diamt',living='basketw',dining='basketw',kitchen='check',serv='linol',lib='w_walnut',powder='bwpenny',snug='w_walnut',mbath='hexa',bath='penny',sol='check',porch='granite',terr='terraz' if 0 else 'slate',terre='slate',terru='slate',roof='slate',roofw='slate',roofe='slate',cst='concr',chall='check',mech='concr',laun='check',gym='w_oak',stor='concr')
H.floor(**{k:'w_walnut' for k in 'pass closet landu sit main dress two three passu clos'.split()});H.floor(**{k:'nero' for k in('l0','l1','l2','l3','l9')})
P=lambda r,t:H.paint(r,['paint',t] if isinstance(t,str) and t[0]=='#' else t)
P('lobby','#d8c7a4');[H.S.update({f'lobby.{k}':['burl',None]}) for k in(0,)];P('back jan bike','#d9d6c8');P('mail','#cfd8cd');P('office','#8ea093');P('lounge','#c7a97a');P('gwc',['vitro','#a9cbb4'])
P('hall landu sol','#e8dcc0');P('living','#d9c79c');H.S['living.1']=['wfans','#d9c48c'];P('dining','#5c3f56');H.S['dining.0']=['wjazz',None];P('kitchen',['vitro','#f0ebdd']);H.S['kitchen.3']=['paint','#bcd3c8'];H.S['kitchen.2']=['paint','#bcd3c8'];P('serv','#e2e6dc');P('lib','#2f5145');P('pass closet passu clos','#e4dac4');P('powder',['vitro','#2f5f55']);P('snug','#6b2f38')
P('sit','#a9c4bd');P('main','#cdb9c9');H.S['main.1']=['wfans','#cbb6c6'];P('dress','#d9c9d4');P('mbath',['vitro','#a9cbb4']);P('two','#9fb79a');P('three','#8ea6bd');P('bath',['vitro','#cfe0de']);P('l0 l1 l2 l3 l9','#8a6a42');P('cst mech stor','#dcd8cc');P('chall laun','#d5dccf');P('gym','#d9d2c1')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_ or i>=KI),['paint','#f6f0e2'])
H.S.update({'ext.0':['brick','#d9b98c'],'ext.1':['limest','#e3dac6'],'ext.2':['concr','#8d8c87'],'ext.3':['granr' if 0 else 'granite','#8f8a84'],'ext.4':['paint','#e2d8c2']})
H.save()
