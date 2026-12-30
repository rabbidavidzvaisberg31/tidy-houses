"""Furnishes the public library -> site/start_libr.json"""
from startlib import *
H=House('libr');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U;I=H.M.IX;YB=H.M.YB
GN,OX,NV,TN='#2f4a3a','#6d2b2a','#26344a','#8a6a48'
CK=['cork','#b4aeab']
def chairs(P,m='sc_din',t=None):   # (x,z,yaw) each
    for x,z,y in P:a(m,x,z,yaw=y,t=t)
def lift3(y):a('lr_lft',-9.45,-7.06,yaw=D)
def stalls(n,rm):   # marble stalls along the back wall, a high-tank toilet in each, sinks and mirrors opposite
    for i in range(n):
        x=3.09+i*1.0;a('lr_stl',x,-8.80);a('hitlt',x,-9.28)
    a('sc_wst',5.80,-6.58,yaw=D);w(rm,2,5.80,1.62,'mirw')
    a('psink',2.82,-7.0,yaw=W)
    c(rm,3.6,-6.9,'sc_flu');c(rm,5.5,-6.95,'sc_flu')
# ---- the entrance floor
H.y=0
a('dmat',0,8.1,t='#4a4038');[a('ne_ped',x,5.05) for x in(-2.33,2.33)];a('bust',-2.33,5.05,y=1.06);a('ne_urn',2.33,5.05,y=1.06);a('cumbs',-2.38,8.32);w(0,3,8.08,1.72,'sc_hok');c(0,0,6.6,'lr_ch2')
# great hall: bookcases to the gallery on all four sides, a ladder for each long wall
for x in(-5.81,-4.27,-2.73,2.73,4.27,5.81):a('lr_bks',x,-3.76);a('lr_bks',x,4.24,yaw=D)
[a('lr_bk2',-6.36,z,yaw=W) for z in(-2.62,-1.62,2.12,3.10)]
a('lr_bks',6.36,-.14,yaw=E);a('lr_bk2',6.36,1.13,yaw=E);a('lr_bk2',6.36,3.40,yaw=E)
a('lr_lad',-5.55,-3.245);a('lr_lad',5.5,3.725,yaw=D)
a('lr_dsk',0,-.05)
for sx in(-1,1):
    for z in(-1.95,2.0):
        a('lr_tab',sx*3.95,z);chairs([(sx*3.95+q,z+s*.80,N if s<0 else D) for s in(-1,1) for q in(-.55,.55)])
a('lr_trk',1.95,-2.5,yaw=25);[a('lr_tor',x,z) for x,z in((-1.95,-3.25),(-1.95,3.42),(1.95,3.42))]
w(1,2,0,3.55,'sc_clk')
for x in(-4.0,0,4.0):c(1,x,.24,'lr_chn')
chairs([(.35,-.35,170)],'sc_stl')
# newspapers and magazines
for x in(-4.75,-7.05):a('lr_slp',x,6.55)
[w(2,0,x,1.45,'vn_new') for x in(-3.45,-4.35,-5.25,-6.15)];[a('lr_stw',x,4.78) for x in(-7.90,-11.96)]
a('sc_sof',-12.53,6.60,yaw=W,t=GN);a('sc_arm',-11.15,7.95,yaw=200,t=TN);a('sc_arm',-9.55,7.95,yaw=160,t=TN);a('sc_sid',-10.35,8.18,yaw=D);on(len(H.L),0,.60,0,'banker');a('rugb',-10.9,6.55,t=None);t=a('sc_tb2',-10.9,6.45,yaw=90);on(t,-.25,.76,.1,'books');on(t,.30,.76,-.1,'globew');a('cmags',-8.55,8.28,yaw=D)
for x in(-4.75,-7.05,-10.8):c(2,x,6.6,'sc_pen')
# the children's library: everything at their height
for x in(3.64,5.46,7.66,9.86,12.06):a('lr_lcs',x,8.40,yaw=D)
a('lr_lcs',3.50,4.80);a('lr_lcs',4.80,4.80);a('th_tre',6.12,4.90);a('tw_pup',7.45,4.88);a('lr_lcs',8.85,4.80);on(len(H.L),-.25,.96,0,'bear')
for x,z in((4.75,6.55),(7.05,6.75)):
    a('lr_ctb',x,z);chairs([(x+.72*math.sin(math.radians(q)),z+.72*math.cos(math.radians(q)),q+180) for q in(40,130,220,310)],'lr_cch')
a('lr_bin',9.05,6.70);a('sc_tb2',11.75,7.0,yaw=E);on(len(H.L),-.35,.76,.05,'banker');on(len(H.L)-1,.32,.76,.0,'booken');chairs([(12.55,7.0,E)]);w(3,0,12.25,1.75,'sc_lev');a('globew',9.55,8.40,y=.97)
for x in(4.75,7.6,10.45):c(3,x,6.6,'sc_pen')
# story circle: steps to sit on, shelves that follow the wall
cx,cz=10.76,2.24;pol=lambda r,q:(cx+r*math.sin(math.radians(q)),cz-r*math.cos(math.radians(q)))
x,z=pol(1.66,40);a('lr_sst',x,z,yaw=-40);x,z=pol(2.01,-45);a('lr_arc',x,z,yaw=45);a('rugsun4',cx,cz);x,z=pol(1.45,222);a('lh_rok',x,z,yaw=-222+0);x,z=pol(1.5,-8);a('bear',x,z,yaw=10);c(4,cx,cz,'lr_ch2')
# the secret nook behind the bookcase door
a('sc_sf2',7.56,.46,t=OX);a('lb_str',7.56,4.21,yaw=D);a('sc_sid',6.98,1.22,yaw=W);on(len(H.L),0,.60,.05,'banker');a('rugro5',7.56,2.35,yaw=90);c(5,7.56,2.25,'bs_cei')
# fiction: steel stacks two deep in rows, a table in the bay between
[a('lr_stw',x,-3.83) for x in(-12.04,-10.14)]
for z in(-2.45,1.95):[a('lr_stk',x,z) for x in(-11.95,-10.07)]

a('sc_tab',-10.6,-.15);chairs([(-11.15,-.95,N),(-10.05,-.95,N),(-11.15,.65,D),(-10.05,.65,D)]);on(len(H.L)-4,-.55,.76,0,'banker');on(len(H.L)-5,.6,.76,.1,'books');a('lr_stw',-7.82,4.31,yaw=D);a('sc_arm',-12.40,3.72,yaw=140,t=OX);a('lr_trk',-7.25,-2.6,yaw=80)
for z in(-2.9,.1,3.1):c(6,-10.0,z,'sc_pen')
# card catalog and reference
[a('lr_cat',x,-3.66) for x in(8.02,10.25)];[a('lr_stw',x,-.29,yaw=D) for x in(8.0,9.9,11.8)];a('sc_tab',9.9,-2.0,t=None);on(len(H.L),-.6,.76,0,'ency');on(len(H.L)-1,.65,.76,-.1,'banker');chairs([(9.35,-1.2,D),(10.45,-1.2,D),(9.35,-2.74,N)]);a('go_lec',12.45,-1.15,yaw=E);[c(7,x,-2.05,'sc_pen') for x in(8.6,11.2)]
# maps and travel
[a('sc_map',x,-6.75,yaw=y) for x,y in((9.3,N),(10.44,N))];a('ck_glb',7.55,-7.35);w(8,0,9.5,2.0,'sc_wmp');a('sc_tab',9.87,-5.55);on(len(H.L),-.6,.76,.05,'magni');on(len(H.L)-1,.6,.76,0,'banker');chairs([(9.35,-4.77,D),(10.4,-4.77,D)]);w(8,2,8.6,1.95,'a_rialto');a('ne_atl',12.35,-5.45,yaw=E);[c(8,x,-6.2,'sc_pen') for x in(8.4,11.3)]
w(9,2,9.4,2.3,'sc_scn')
# stair hall and the grand stair
a('sc_bnc',-4.2,-4.42,yaw=D);w(10,2,-4.2,2.0,'a_boating');a('sc_bnc',4.2,-4.42,yaw=D);w(10,2,4.2,2.0,'a_venice');[a('ne_ped',x,-5.97) for x in(-2.35,2.35)];a('ne_urn',-2.35,-5.97,y=1.06);a('v5',2.35,-5.97,y=1.06);[c(10,x,-5.15,'lr_ch2') for x in(-3.4,3.4)];c(11,0,-8.0,'lr_ch2')
H.y=2.05
a('sc_bnc',0,-11.10);[a('ferns',x,-10.85) for x in(-1.80,1.80)]
H.y=0
stalls(4,13)
a('bs_sin',-6.29,-8.55,yaw=W);a('steelsh',-4.90,-8.2,yaw=E);a('laddr',-5.05,-9.2,yaw=E);a('broom',-6.46,-7.55,yaw=W);a('bucke',-6.3,-9.3);c(15,-5.6,-8.0,'sc_flu')
c(16,-7.66,-5.4,'sc_flu');c(20,-12.4,-5.37,'sc_flu');c(21,-12.4,-5.37,'sc_flu');[w(19,wl,-10.2,y,'sc_scn') for wl,y in((0,2.86),(2,4.70),(0,6.60),(2,8.66))]
# staff entrance and workroom
a('sc_bnc',-7.02,-8.10,yaw=E);w(17,3,-8.10,1.72,'sc_hok');a('cumbs',-6.92,-7.0,yaw=E);w(17,1,-7.3,1.62,'lf_tim');a('dmat',-7.66,-9.2);c(17,-7.66,-8.2,'sc_flu')
lift3(0);a('sc_tab',-11.0,-8.98);on(len(H.L),-.6,.76,0,'books');on(len(H.L)-1,.1,.76,.1,'books2');on(len(H.L)-2,.75,.76,-.1,'sc_tlp');chairs([(-11.45,-8.2,D),(-10.4,-8.2,D)]);t=None;[a('lr_stw',x,-6.91,yaw=D) for x in(-11.0,)];a('lr_trk',-12.35,-7.35,yaw=10);c(18,-11.6,-8.2,'sc_pen');c(18,-9.7,-8.2,'sc_pen')

# ---- the galleries
H.y=U
w(22,0,3.30,1.75,'a_seasid');w(22,0,-2.75,1.75,'a_lute');[c(22,x,-5.15,'sc_flu') for x in(-4.2,0,4.2)]
# art gallery
for x,i in((-4.55,'a_peony'),(-2.73,'a_pitcher'),(-.91,'a_sunfl'),(.91,'a_orchrd'),(2.73,'a_redbou'),(4.55,'a_winter')):w(23,2,x,1.62,i)
[a('tu_bnc',x,6.6) for x in(-3.6,3.6)];a('ne_ped',0,6.6);a('whale',0,6.6,y=1.06);[(a('ne_ped',x,6.6),a(i,x,6.6,y=1.06)) for x,i in((-1.75,'horse'),(1.75,'v5'))];[c(23,x,6.4,'sc_flu') for x in(-4.4,-1.5,1.5,4.4)]
# history gallery (west) and science gallery (east)
a('lr_rar',-8.22,-2.25,yaw=W);w(24,1,-2.25,1.85,'a_montma');a('ck_cur',-8.33,2.35,yaw=W);a('sc_bnc',-8.30,4.70,yaw=W);w(24,1,4.70,1.85,'a_marco');a('grcl',-8.36,7.75,yaw=W);[c(24,-7.66,z,'sc_flu') for z in(-5.3,-1.2,3.0,7.2)]
a('lr_cas',8.20,-.55,yaw=E);w(25,3,-.55,1.90,'sc_sol');t=a('sc_tb2',8.13,3.75,yaw=E);on(t,-.28,.76,0,'sc_orr');on(t,.38,.76,.08,'micro2');w(25,3,3.75,1.80,'a_irises');a('ck_cur',8.31,-5.05,yaw=E);a('lr_lcs',8.41,7.85,yaw=E);on(len(H.L),0,.96,0,'ck_gem');[c(25,7.66,z,'sc_flu') for z in(-5.3,-1.2,3.0,7.2)]
# music room
a('grandp',-11.7,-2.55,yaw=0);a('pstool',-11.7,-1.42);a('cs_hrp',-10.05,-3.15,yaw=-20);a('or_cel',-9.35,-2.75,yaw=-35);a('no_mus',-9.95,-2.0,yaw=D);[a('sc_din',x,z,yaw=D) for z in(1.0,1.95) for x in(-11.9,-11.15,-10.4)];a('tu_grm',-9.08,4.12,yaw=D);a('lr_stw',-11.4,4.31,yaw=D);a('rugb',-11.0,-2.4);[c(26,-10.86,z,'sc_pen') for z in(-1.8,2.0)]
# quiet study
for x in(-12.06,-9.86):d=a('ddesk',x,8.20,yaw=D);on(d,.35,.755,-.05,'banker');a('sc_din',x,7.42)
d=a('ddesk',-12.62,6.25,yaw=W);on(d,.35,.755,-.05,'banker');a('sc_din',-11.85,6.25,yaw=E)
[a('lb_str',x,4.87) for x in(-12.1,-10.5)];a('lb_st2',-9.2,4.87);c(27,-10.86,6.5,'sc_pen')
# rare books
[(a('sc_shl',x,5.05),[a(('lr_old','lr_ol2')[(i+j)%2],x,5.03,y=y+.012,t=(None,'#d8c8b8','#c8b098')[(i*2+j)%3]) for j,y in enumerate((.10,.475,.84,1.205,1.57))]) for i,x in enumerate((9.6,10.85,12.1))];t=a('sc_tab',10.86,7.15);on(t,-.5,.76,0,'magni');on(t,.05,.76,.05,'books2');on(t,.7,.76,0,'banker');chairs([(10.3,7.92,D),(11.4,7.92,D)]);a('lr_rar',12.64,6.6,yaw=E);c(28,10.86,6.7,'lr_ch2')
# star room
a('th_tel',12.0,2.3,yaw=90) ;a('ck_sky',9.45,.75);w(29,0,11.4,1.75,'a_moon');t=a('sc_tb2',10.8,4.02,yaw=D);on(t,.1,.76,0,'ck_orr');a('lb_str',11.75,.29);a('rugrb4',10.7,2.25,t='#2f3c57');w(29,2,10.8,1.85,'ck_clk');c(29,10.86,2.25,'sc_pen');a('sc_arm',9.35,3.85,yaw=135,t=NV)
# local history: maps, a card file and models of the neighborhood's houses
[a('lb_str',x,-5.93) for x in(9.62,11.2)];a('sc_map',12.42,-.78,yaw=D);on(len(H.L),0,.86,0,'mod_vic');a('sc_crd',9.45,-.36,yaw=D);on(len(H.L),0,1.35,0,'booken');a('sc_map',10.95,-.52,yaw=D);on(len(H.L),0,.86,0,'mod_brown');t=a('sc_tab',10.95,-3.2);on(t,-.6,.76,0,'ency');on(t,.65,.76,0,'banker');chairs([(10.4,-2.42,D),(11.5,-2.42,D),(10.95,-3.98,N)]);c(30,10.86,-3.2,'lr_ch2')
# the librarian's office
lift3(U);t=None;d=a('sc_tdk',-11.3,-8.25,yaw=W);on(d,-.45,.75,0,'banker');on(d,.4,.75,.05,'books');a('sc_din',-12.05,-8.25,yaw=W);a('sc_arm',-9.75,-8.85,yaw=-75,t=OX);a('lb_str',-12.1,-7.03,yaw=D);a('sc_sid',-8.78,-9.28);w(31,2,-10.55,1.75,'wphone');a('bs_dsk',-7.17,-8.2,yaw=E);on(len(H.L),0,1.264,0,'mantc');a('cumbs',-6.92,-9.35,yaw=E);a('rugb',-10.9,-8.35);c(31,-10.9,-8.2,'lr_ch2');c(31,-7.8,-8.2,'sc_flu')
# staff lounge
a('sc_sof',9.0,-9.12,t=GN) ;a('ccoft',9.0,-8.2);on(len(H.L),0,.45,0,'tu_tea');a('sc_arm',7.35,-8.75,yaw=W+0,t=TN);a('bs_sin',11.2,-9.28);a('ct_rang',12.05,-9.28);a('no_ibx',12.68,-7.0,yaw=E);t=a('sc_tb2',10.6,-7.35);chairs([(10.6,-6.72,D),(9.75,-7.35,W),(11.45,-7.35,E)]);on(t,0,.76,0,'cteap');w(32,2,9.3,1.72,'sc_hok');a('sc_lkr',11.95,-6.54,yaw=D);[c(32,x,-8.0,'sc_flu') for x in(8.6,11.3)]
stalls(4,33)
[a('steelsh',x,z,yaw=y) for x,z,y in((-6.33,-8.6,W),(-4.90,-8.0,E))];a('cardb',-5.0,-9.2);a('cardb',-5.0,-9.2,y=.35,yaw=8);c(35,-5.6,-8.0,'sc_flu')
# ---- below
H.y=YB
[a('lr_trk',x,z,yaw=y) for x,z,y in((7.6,-7.55,15),(8.75,-7.7,-8))];t=a('sc_tab',10.6,-6.7);[on(t,x,.76,z,i) for x,z,i in((-.7,.1,'books'),(-.2,-.2,'books2'),(.4,.15,'books'),(.75,-.2,'ency'))];chairs([(10.2,-5.95,D)],'sc_stl');[a('lr_stw',x,-4.29,yaw=D) for x in(10.75,)];[a('steelsh',12.72,z,yaw=E) for z in(-6.4,-7.6,-5.2)];a('cardb',7.1,-6.6);a('cardb',7.1,-6.6,y=.35,yaw=-6);a('cardb',7.12,-6.05,yaw=95);[c(40,x,-6.4,'sc_flu') for x in(8.5,11.2)]
a('sc_bnc',0,-5.93);w(41,0,0,1.80,'a_whaler');a('sc_cub',2.9,-5.99);w(41,2,0,1.75,'sc_hok');w(41,2,1.35,1.75,'sc_hok');[c(41,x,-5.15,'sc_flu') for x in(-4.4,0,4.4)]
# lecture hall: platform and a white wall for pictures at one end, a magic lantern in the aisle at the other
a('lr_plt',5.55,.24,yaw=E);a('go_lec',4.95,1.30,yaw=E,y=.31);a('sc_arm',5.75,-.75,yaw=E,y=.31,t=OX);a('parlor',6.26,-2.75,yaw=E);a('pstool',5.72,-2.75)
[a('sc_din',x,z,yaw=W) for x in(2.95,2.0,1.05,.10,-.85) for z in(-1.9,-1.3,-.7,1.2,1.8,2.4)];a('lr_lan',-2.55,.24,yaw=W);chairs([(-3.4,.24,W)],'sc_stl');a('sc_bnc',-6.30,-1.9,yaw=W);[c(42,x,.24,'sc_flu') for x in(-4.6,-1.4,1.8,4.4)]
# closed stacks
for z in(-2.75,-1.3,.15,1.6,3.05,4.5,5.95):[a('lr_stk',x,z) for x in(-11.95,-10.07)]
[a('lr_stw',-6.89,z,yaw=E) for z in(4.3,6.25,-1.2)];[a('lr_stw',x,8.43,yaw=D) for x in(-11.95,-10.07)];a('lr_trk',-7.7,7.7,yaw=30);[c(43,-7.95,z,'sc_flu') for z in(-2.5,2.3,6.8)];[c(43,-11.0,z,'sc_flu') for z in(-.6,3.75)]
# boiler room
a('lr_blr',11.9,-.45,yaw=E);a('ap_cnd',12.60,1.2,yaw=E);a('coals',10.3,-3.55);a('lr_col',14.1,-3.15);a('lr_man',15.33,-1.95,yaw=E);c(50,14.45,-2.6,'lf_cei');a('ws_ben',9.6,8.12,yaw=D);w(44,2,9.6,1.62,'ws_pbn');w(44,1,1.2,1.6,'epanl');a('steelsh',7.0,3.2,yaw=W);a('laddr',7.05,4.6,yaw=W);a('trcan',12.5,6.6,yaw=E);a('trcan',12.5,5.7,yaw=E,t='#8d9a8c');a('barro',11.95,-3.48,yaw=W);[c(44,x,z,'sc_flu') for x,z in((9.4,-1.6),(9.4,2.2),(9.6,6.2))]
# book repair
lift3(YB);t=a('sc_tab',-11.4,-8.95);on(t,-.55,.76,0,'lr_sew');on(t,.55,.76,0,'lr_glu');t=a('sc_tab',-8.9,-8.95);on(t,-.6,.76,0,'lr_prs');on(t,.15,.76,.05,'books');on(t,.8,.76,-.2,'sc_tlp');chairs([(-11.95,-8.2,D),(-10.85,-8.2,D),(-8.9,-8.2,D)],'sc_stl');a('lr_stw',-11.3,-6.91,yaw=D);a('bs_sin',-7.03,-7.7,yaw=E);a('lr_trk',-12.4,-7.35,yaw=10);[c(45,x,-8.2,'sc_flu') for x in(-11.4,-8.4)]
# club and craft room
for x in(-4.0,3.55):t=a('sc_tab',x,6.75);chairs([(x+q,6.75+s*.78,N if s<0 else D) for s in(-1,1) for q in(-.55,.55)]);on(t,-.35,.76,0,'chess' if x<0 else 'paints');on(t,.6,.76,.1,'books' if x<0 else 'st_man')
a('treadl',-6.28,6.6,yaw=W);[a('easel',x,z,yaw=y) for x,z,y in((-.55,7.95,170),(.65,8.0,190))];a('lr_stw',-3.9,4.78);a('sc_war',3.6,4.94);a('st_yrn',-6.2,5.4);[c(46,x,6.6,'sc_flu') for x in(-4.2,0,4.2)]
stalls(4,47)
c(48,-7.66,-5.4,'sc_flu')
H.y=0
[w(36,0,x,2.35,'gaswl') for x in(-1.55,1.55)]
H.doors(('drwtwo','#4a3426'),('drwsix','#4a3426'),('drwsix','#6b4a33'),only=(),extra={(I['hall'],I['nook']):('drbok',None),(I['nook'],I['story']):('drwsix','#6b4a33'),(I['lect'],I['exh']):('drwtwo','#6b4a33'),(I['boil'],I['vlt']):('drfir',None)})
H.floor(vlt='concr',vest='marbt',hall=CK,news=CK,child=CK,story=CK,nook='qoak',fict=CK,cat=CK,maps='qoak',exr='slate',sf='marbt',stair='marbt',ld='marbt',bath='hexa',jan='hexa',pl='linol',sent='linol',work='linol',es='slate',hl0='slate',hl1='slate',uh=CK,gaf=CK,gal=CK,gar=CK,mus='qoak',stu=CK,rare='qoak',star='qoak',loc='qoak',off='qoak',staff='linol',bathu='hexa',sup='linol',sort='concr',bcor='linol',lect='qoak',stk='concr',boil='concr',mend='qoak',exh='linol',bathb='hexa',pb='linol',porch='limest',sporch='limest',bstep='limest',rstep='limest')
P=lambda r,t:H.paint(r,['paint',t])
P('vest sf stair ld uh','#ece3cd');P('hall','#dfe4cf');P('news cat','#e8dcbc');P('child story','#cfe0d0');P('nook','#5b7a63');P('fict','#dbe3d0');P('maps loc','#d8dfd6');P('gaf gal gar','#efe8d8');P('mus','#e6cfae');P('stu','#cdd9cb');P('rare','#d9c7a4');P('star','#3d4d6e');P('off','#d3dbc6');P('staff','#ead9b4');P('exr pl sent work es hl0 hl1 jan sup','#e9e2cd');P('sort bcor stk pb mend exh','#ebe6d6');P('lect','#e2dcc3');H.S['lect.3']=['paint','#ffffff'];H.paint('boil vlt',['brickw',None]);H.paint('bath bathu bathb',['subway',None])
H.ceil(' '.join(q[0] for q in H.R[:36])+' '+' '.join(q[0] for q in H.R[40:]),['paint','#faf8f2']);H.S['star.4']=['paint','#2a3757']
H.S['ext.0']=['brick',None];H.S['ext.1']=['ashlar','#f3e9d3'];H.S['ext.2']=['rslate','#737a80'];H.S['ext.3']=['ashlar','#e6dac2'];H.S['ext.4']=['stonef','#f3ead6']
H.save()
