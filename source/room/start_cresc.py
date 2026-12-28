"""Furnishes the London crescent -> site/start_cresc.json"""
from startlib import *
H=House('cresc');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;r=M.r_;I={q[0]:i for i,q in enumerate(H.R)};U,V,Q=M.U,M.V,M.Q_
GR,NV,GO,RD,BL,CR,RO='#3f6650','#2c3c56','#c9a24a','#7d2f3a','#8fa9c4','#e9dfc8','#c98f86'
top=lambda:len(H.L)
def lamp(x,z,h='gr_lam'):a('gr_cdl',x,z);on(top(),0,.70,0,h)
def fire(rm,wl,u,pic=None,y=2.05,f=1):
    q=H.R[I[rm]];x=q[2]+.23 if wl==1 else q[3]-.23;yw=W if wl==1 else E;m=a('gr_man',x,u,yaw=yw);on(m,-.6,1.28,-.09,'gr_cst');s=1 if wl==1 else -1;f and a('gr_fen',x+s*.38,u,yaw=yw);pic and w(I[rm],wl,u,y,pic);return m
# ---- the middle house, ground floor
a('dmat',0,5.45);a('gr_pie',1.13,2.05,yaw=E);w(0,3,2.05,1.75,'gr_mir');a('gr_tcl',-1.24,2.05,yaw=W);a('gr_cha',-1.02,5.1,yaw=W,t=GR);w(0,3,5.2,1.8,'ne_rou');w(0,1,5.1,1.9,'gr_sco');c(0,0,3.6,'gr_hal')
[c(I[n],0,.75,'gr_hal') for n in('stair','landu','landv')]
w(1,2,-1.5,1.75,'ne_rou');w(1,2,1.5,1.75,'ne_rou')
t=a('gr_ped',3.42,3.95,yaw=90);[a('gr_cha',3.42+s*.88,3.95+q,yaw=W if s<0 else E,t=GR) for s in(-1,1) for q in(-.66,0,.66)];a('gr_arm',3.42,5.42,yaw=D,t=GR);on(t,0,.745,0,'gr_app');on(t,-.6,.745,0,'gr_cst');on(t,.6,.745,0,'gr_cst');a('rugwr4',3.42,3.95,yaw=90);a('gr_sid',2.72,1.74);on(top(),0,.99,.02,'gr_urn');w(2,0,2.72,2.12,'a_oyster');fire('dining',3,3.95,'gr_mir',2.0);c(2,3.42,3.95,'gr_chd')
fire('parlor',1,3.7,'a_calmse',2.0);s_=a('gr_sof',-3.4,5.45,yaw=D,t=BL);a('gr_arm',-4.45,2.35,yaw=30,t=GO) if 0 else a('gr_arm',-4.75,2.25,yaw=20,t=GO);a('gr_arm',-2.05,2.35,yaw=-60,t=GO);t=a('gr_cen',-3.45,3.85);on(t,0,.74,0,'gr_tea');a('rugpg2',-3.45,3.85);lamp(-5.2,5.5);a('gr_sew',-1.82,5.3,yaw=E);w(3,3,5.1,1.75,'gr_sam');c(3,-3.45,3.75,'gr_hal')
fire('lib',1,-2.35,'a_graywe',2.0)
for z,k in((-.62,'lb_str'),(.68,'lb_st2'),(-4.08,'lb_str'),(-5.38,'lb_st2')):a(k,-5.34,z,yaw=W)
for z,k in((-3.72,'lb_str'),(-2.12,'lb_str'),(-.82,'lb_st2')):a(k,-2.38,z,yaw=E)
a('lb_lad',-4.72,-4.15,yaw=W);t=a('gr_lib',-3.72,-4.15,yaw=90);on(t,-.4,.75,0,'gr_ast');on(t,.3,.75,.05,'gr_ink');a('gr_arm',-3.72,-5.35,t=RD) ;a('gr_arm',-4.45,-1.15,yaw=140,t=RD);a('gr_arm',-4.45,-3.1 if 0 else -3.05,yaw=60,t=RD) if 0 else a('gr_sof',-3.15,-1.75,yaw=E,t=RD) if 0 else None;a('rugtu',-3.9,-2.2,yaw=90);a('globew',-3.05,-.3) if 0 else on(t,-.05,.75,-.05,'globew');[c(4,-3.86,z,'gr_hal') for z in(-3.9,-.6)]
K='#c9d3c6'
a('mrang',5.22,-2.5,yaw=E);w(5,3,-2.5,2.04,'hoodc');[a('ps_bs2',5.26,z,yaw=E,t=K) for z in(-1.61,-1.0,-.39,-3.39)];w(5,3,-1.30,2.02,'ps_upr',t=K);w(5,3,-.42,2.02,'ps_upr',t=K);w(5,3,-3.55,2.02,'ps_upr',t=K);a('ps_frg',5.21,.45,yaw=E);a('ps_snk',4.65,-5.66,t=K);a('ps_bs2',3.88,-5.66,t=K);a('ps_bs2',3.27,-5.66,t=K);a('gr_dre',2.40,-2.6,yaw=W);t=a('gr_ped' if 0 else 'refec',3.72,-2.75,yaw=90);on(t,-.5,.76,0,'gr_app');[a('gr_sto',3.72,z,yaw=y,t=K) for z,y in((-1.40,D),(-4.1,N))];a('gr_win',2.42,-.72,yaw=W,t='#3a3a36');[c(5,3.86,z,'ps_cei') for z in(-3.9,-.7)]
w(6,2,.9,1.65,'ct_pegr');a('gr_wis',.9,-4.50,yaw=D,t='#3a3a36');a('umbst',-.62,-4.42);w(6,2,-1.2,1.65,'gr_sam');a('gr_pla' if 0 else 'pfern',1.45,-5.65);c(6,0,-5.1,'flush')
# ---- first floor
H.y=U
fire('draw',1,3.7,'a_rialto',2.12);fire('draw',3,3.7,'a_venice',2.2);[c(8,x,3.75,'ne_chd') for x in(-3.0,3.0)]
a('gr_sof',-2.35,3.75,yaw=E,t=GO);a('gr_rec',-3.4,5.45,yaw=D,t=GO);a('gr_arm',-4.9,2.2,yaw=30,t=BL);t=a('gr_cen',-3.75,3.75);on(t,0,.74,0,'ne_urn');a('rugwr4',-3.55,3.75,yaw=90)
a('gr_sof',2.35,3.75,yaw=W,t=GO);a('gr_rec',3.4,5.45,yaw=D,t=GO);a('gr_arm',4.9,2.2,yaw=-30,t=BL);t=a('gr_cen',3.75,3.75);on(t,0,.74,0,'gr_tea');a('rugwr4',3.55,3.75,yaw=90)
a('gr_pie',2.35,1.68);w(8,0,2.35,1.9,'gr_mir');a('gr_pie',-2.0,1.68);w(8,0,-2.0,1.9,'a_seasid');[a('gr_cha',x,5.55,yaw=D,t=GO) for x in(-1.13,1.13)]
fire('music',1,-1.0,'a_lgeorg' if 0 else 'a_ferry',2.0);p=a('grandp',-4.15,-4.25,yaw=W);a('gr_sto',-3.0 if 0 else -2.95,-4.25,yaw=E,t=RD);a('or_cel',-2.55,-5.45,yaw=-35);a('or_vio',-2.5,-2.9,yaw=E);a('or_std',-3.2,-2.75,yaw=0);a('lb_st2',-2.38,-1.6,yaw=E);[a('gr_cha',x,.62,yaw=y,t=GR) for x,y in((-5.2,150),)];a('gr_sof',-2.5 if 0 else -4.0,-2.0,yaw=N,t=GR) if 0 else None;a('gr_arm',-4.55,.35,yaw=165,t=GR) if 0 else None;a('rugpg2',-4.2,-1.0,yaw=90);a('gr_arm',-3.4,-.55,yaw=-105,t=GR);[c(9,-3.86,z,'gr_hal') for z in(-4.0,-.4)]
fire('writ',3,-2.4,'a_moon',1.95);d=a('gr_lib',4.05,-4.45);on(d,-.35,.75,0,'gr_ast');on(d,.3,.75,.05,'gr_ink');a('gr_arm',4.05,-5.25,t=NV);[a('lb_str',5.34,z,yaw=E) for z in(-.62,-4.2)];a('lb_st2',5.34,.68,yaw=E);a('gr_sec',2.42,-3.6,yaw=W);a('gr_bkc' if 0 else 'ne_mch',2.60,-1.7,yaw=W);on(top(),0,.94,0,'gr_box');w(10,1,-1.7,1.9,'mplat');a('rugpr',3.95,-2.3,yaw=90) ;a('gr_arm',4.45,-1.3,yaw=-140,t=NV);[c(10,3.86,z,'gr_hal') for z in(-4.2,-.5)]
def wash(i,y0,t):
    H.y=y0;a('ps_toi',.55,-4.54,yaw=D);a('psink',-.35 if 0 else -.45,-4.48,yaw=D);w(i,2,-.45,1.62,'gr_mir');c(i,0,-5.1,'ps_cei')
wash(11,U,None);a('gr_cha',1.35,-4.62,yaw=D,t=BL);a('gr_drs',-1.0,-5.70) if 0 else a('gr_chs',-1.70,-5.3,yaw=W);on(top(),0,1.14,0,'towel');w(11,1,-5.3,1.9,'a_strawb') if 0 else None;w(11,2,-1.35,1.3,'towbar');a('pfern',1.0,-5.65)
# ---- second floor
H.y=V
a('gr_fou',-4.47,3.75,yaw=W,t=BL);[lamp(-5.3,z) for z in(2.55,4.95)];fire('main',3,3.75,'a_olean',1.95);a('gr_rec',-1.85,5.42,yaw=D,t=BL);a('gr_drs',-2.55,1.72);a('rugwr4',-3.0,3.75);a('gr_arm',.22,2.15,yaw=-50,t=BL);a('gr_blk',-3.0,3.75,yaw=W) if 0 else None;c(13,-2.4,3.75,'gr_hal')
a('gr_sle',4.28,3.75,yaw=E,t=GR);[lamp(5.3,z) for z in(2.55,4.95)];a('gr_war',3.35,1.78);a('gr_chs',1.13,3.9,yaw=W);w(14,1,3.9,1.75,'gr_mir');a('gr_cha',1.35,5.4,yaw=135,t=GR);a('rugpg2',3.2,3.75);c(14,3.2,3.75,'gr_hal')
a('gr_war',-5.25,.45,yaw=W);a('rackd',-5.25,-.72,yaw=W) if 0 else a('gr_war',-2.47,.45 if 0 else -.2,yaw=E);a('gr_sto',-4.95,-.85,yaw=W,t=CR);w(15,1,-.85,1.6,'gr_pgl');a('shoer',-2.95,1.08,yaw=D) if 0 else None;c(15,-3.86,0,'ps_cei')
a('ps_tub',-3.85,-5.35);a('ps_van',-5.30,-3.0,yaw=W);w(16,1,-3.0,1.72,'gr_mir');a('ps_toi',-2.44,-2.3,yaw=E);a('cg_shw',-2.62,-5.45 if 0 else -4.0,yaw=E);a('bmat',-3.85,-4.55);a('gr_cha',-5.2,-1.85,yaw=W,t=BL);w(16,1,-4.3,1.3,'towbar');[c(16,-3.86,z,'ps_cei') for z in(-4.9,-2.6)]
a('gr_fou',4.47,-3.2,yaw=E,t=GO);[lamp(5.3,z) for z in(-4.4,-2.0)];a('gr_war',5.26,-.55,yaw=E);a('gr_chs',2.42,-1.6,yaw=W);w(17,1,-1.6,1.75,'gr_mir');a('gr_arm',4.3,-5.45,t=GO);a('rugpg2',3.6,-3.2,yaw=90);a('gr_blk' if 0 else 'gr_cha',4.6,1.0,yaw=D,t=GO);w(17,2,4.6,1.65,'a_peony');[c(17,3.86,z,'gr_hal') for z in(-3.2,.1)]
wash(18,V,None);a('vn_tu2' if 0 else 'ps_tub',-1.12 if 0 else -1.05,-5.5) if 0 else a('ps_tub',-1.57,-5.1,yaw=90);a('gr_cha',1.35,-4.62,yaw=D,t=GO);a('bmat',-.75,-5.35,yaw=90);w(18,2,1.35,1.55,'a_strawb') if 0 else w(18,0,1.2,1.3,'towbar')
# ---- under the roof
H.y=Q
a('daybed',-4.95,3.1,yaw=W,t=BL) if 0 else a('gr_sle',-4.2,3.3,yaw=W,t=RO) if 0 else a('misbd' if 0 else 'pr_bd2',-4.45,2.35,yaw=W,t=RO);a('pr_bd2',-4.45,4.15,yaw=W,t=RO);lamp(-5.3,3.25);a('bs_dol',-2.3,1.80);a('rhorse',-1.5,4.2,yaw=60);t=a('refec' if 0 else 'gr_rnd',1.9,3.9);[a('gr_win',1.9+.85*math.sin(q),3.9+.85*math.cos(q),yaw=math.degrees(q)+180,t='#7fa39a') for q in(.8,2.4,4.0,5.6)];on(t,0,.74,0,'bs_blk');a('hc_trn',3.9,2.3);a('toych',5.30,4.4,yaw=E);a('gr_bkc',2.5,1.65);a('gr_bkc',5.37,3.1,yaw=E) if 0 else a('pr_bks',5.36,3.1,yaw=E);a('teddy',4.5,4.7,yaw=-150) if 0 else a('wrock',4.3,4.6,yaw=-150);a('rugrb',1.9,3.9);[c(20,x,3.4,'flush') for x in(-3.2,2.2)];w(20,1,3.25,1.55,'a_strawb')
a('gr_sle',-4.28,-1.6,yaw=W,t=CR);lamp(-5.3,-.45);a('gr_chs',-4.5,1.0,yaw=D);w(21,2,-4.5,1.72,'gr_mir');a('gr_war',-2.47,-4.65,yaw=E);a('gr_arm',-4.6,-4.75,yaw=0,t=CR);a('rugpg2',-3.3,-2.6,yaw=90);w(21,3,-1.4,1.5,'a_winter');[c(21,-3.86,z,'flush') for z in(-3.8,.1)]
a('st_ozl',4.6,-3.4,yaw=-150);a('st_ozb',3.0,-3.9,yaw=150) ;t=a('refec',4.95,-.9,yaw=E);on(t,-.5,.76,0,'st_oil');on(t,.5,.76,0,'gr_jug');a('gr_sto',3.95,-.9,yaw=E) if 0 else a('gr_sto',4.15,-.9,yaw=W,t=GR);a('st_shl',5.36,-2.55,yaw=E);a('st_dry',2.5,-2.0,yaw=W);w(22,2,4.6,1.5,'a_teapot');w(22,3,-4.4,1.45,'a_rosbwl');[c(22,3.86,z,'flush') for z in(-3.4,.1)]
# ---- the two narrow houses: the same rooms the other way round, different colors and pictures
def slim(s,t,c1,c2,c3,pic,k1):
    X=lambda x:s*x;A=lambda i,x,z,yaw=0,**k:a(i,X(x),z,yaw=s*yaw,**k);wl=lambda q:{0:0,2:2,1:1 if s>0 else 3,3:3 if s>0 else 1}[q];i=lambda n:I[n+t]
    def w_(n,q,u,y,id,tt=None):return w(i(n),wl(q),u if q in(1,3) else X(u),y,id,tt)
    def c_(n,x,z,id):return c(i(n),X(x),z,id)
    def lamp_(x,z):A('gr_cdl',x,z);on(top(),0,.70,0,'gr_lam')
    H.y=0
    A('dmat',6.84,5.75);A('ps_frg',9.80,.30,E);[A('ps_bs2',9.86,z,E,t=k1) for z in(1.05,1.66,3.48,4.09)];A('mrang',9.82,2.57,E);w_('skit',3,2.57,2.04,'hoodc');w_('skit',3,1.36,2.02,'ps_upr',k1);w_('skit',3,3.75,2.02,'ps_upr',k1);A('ps_snk',9.86,4.86,E,t=k1);T_=A('gr_rnd',7.75,2.55);[A('gr_win',7.75+.82*math.sin(q),2.55+.82*math.cos(q),math.degrees(q)+180,t='#3a3a36') for q in(.8,2.4,4.0,5.6)];on(T_,0,.74,0,'gr_app');A('gr_dre',6.0,2.75,W) if 0 else A('gr_cup' if 0 else 'gr_chs',6.02,1.2 if 0 else 4.6,W);on(top(),0,1.14,0,'gr_jug');w_('skit',1,4.6,1.95,pic[0]);[c_('skit',7.75,z,'ps_cei') for z in(2.55,5.2)]
    A('gr_sof',6.12,-3.95,W,t=c1);T_=A('gr_cen',7.35,-3.95);on(T_,0,.74,0,'gr_tea');A('gr_arm',9.6,-3.6,E,t=c1);A('no_frn',9.75,-2.55 if 0 else -4.75,E) if 0 else A('ferns',6.35,-5.35) if 0 else A('no_frn',6.15,-2.45);A('gr_lib' if 0 else 'gr_pem',7.6,-2.5) if 0 else None;A('rugrb',7.4,-3.95);w_('sgar',1,-3.95,1.85,pic[1]);w_('sgar',3,-3.6,1.85,pic[2]);c_('sgar',7.9,-4.0,'gr_hal')
    H.y=U
    m=fire('slib'+t,wl(3),3.2,pic[3],2.0);A('gr_sof',7.55,3.2,W,t=c2);A('gr_arm',9.45,1.55,-35,t=c3);T_=A('gr_cen',8.75 if 0 else 8.72,3.25) if 0 else None;A('rugpg2',8.7,3.2,90);[A('lb_str',5.98,z,W) for z in(1.55,3.15)];A('lb_st2',5.98,4.50,W);A('lb_lad' if 0 else 'gr_cdl',7.7,4.75);on(top(),0,.70,0,'gr_ast');A('gr_cha',9.75,.25,E,t=c3);w_('slib',3,.0 if 0 else .3,1.85,pic[4]);[c_('slib',8.3,z,'gr_hal') for z in(3.2,.0)]
    A('desk' if 0 else 'gr_lib',7.6,-4.9);on(top(),-.35,.75,0,'gr_ast');A('gr_arm',7.6,-5.5,t=c3) if 0 else A('gr_arm',7.6,-4.15,D,t=c3);A('ne_mch',6.2,-3.0,W);on(top(),0,.94,0,'globew');A('easel',9.3,-4.7,-150);A('lb_str',9.94,-3.25 if 0 else -3.4,E) ;w_('sstu',1,-4.9 if 0 else -4.6,1.8,pic[5]);A('rugrm',7.8,-3.9) if 0 else None;c_('sstu',7.9,-4.0,'gr_hal')
    H.y=V
    A('gr_fou',9.07,3.1,E,t=c2);[lamp_(9.9,z) for z in(1.95,4.25)];A('gr_chs',6.02,3.2,W);w_('sbed',1,3.2,1.75,'gr_mir');A('gr_arm',7.9,5.6,D,t=c2);A('rugpg2',7.6,3.1,90);A('gr_blk',9.92,.2,E);w_('sbed',3,.2,1.6,pic[6]);[c_('sbed',8.1,z,'gr_hal') for z in(3.1,-.0)]
    A('ps_tub',6.12,-4.95,90);A('ps_toi',7.75 if 0 else 7.55,-2.34,D);A('psink',6.6,-2.28,D);w_('sbath',2,6.6,1.62,'gr_mir');A('bmat',6.95,-4.4 if 0 else -4.7,90);w_('sbath',1,-3.3,1.3,'towbar');c_('sbath',6.9,-4.0,'ps_cei')
    A('gr_war',9.86,-3.55,E);A('shoer',9.95 if 0 else 8.45,-3.1,W) ;A('gr_sto',9.75,-5.0,E,t=c2);w_('sclo',3,-5.0,1.6,'gr_pgl');c_('sclo',9.2,-4.0,'ps_cei')
slim(1,'',GR,BL,GO,['a_fbat','a_pines','a_shore','a_hayst','a_applbl','a_bridge','a_orchrd'],'#b7c4cf')
slim(-1,'2',BL,RO,GR,['a_basket','a_rouen','a_roses','a_marco','a_ginger','a_stoke','a_redbou'],'#d8cdb4')
# ---- below
H.y=H.R[I['mech']][8]
a('boilr',3.2,-5.55);a('wheat1',4.2,-5.6);a('wsoft',5.0,-5.6);w(I['mech'],1,-4.2,1.45,'epanl');q=a('washer',5.24,-3.3,yaw=E);on(q,0,.85,0,'deterg');a('dryer',5.24,-2.65,yaw=E);a('ct_sink',5.26,-1.75,yaw=E);a('dryrk',3.4,-3.6 if 0 else -2.9,yaw=90);a('hamper',5.3,-.85,yaw=E);a('steelsh',2.42,-1.2 if 0 else -1.5,yaw=W);[c(I['mech'],3.9,z,'flush') for z in(-4.2,-.8)]
[a('mwine',-5.40,z,yaw=W) for z in(-5.2,-4.3,-3.4,-2.5)] ;[a('mwine',x,-5.80) for x in(-4.4,-3.5)] if 0 else None;t=a('gr_rnd',-3.6,-3.4);on(t,0,.74,0,'gr_mug');[a('gr_win',-3.6,-3.4+q,yaw=N if q<0 else D,t='#3a3a36') for q in(-.85,.85)];a('gr_blk',-5.3,.3,yaw=W);[c(I['wine'],-3.86,z,'ironl') for z in(-3.4,.2)]
b=I['base'];w(b,1,3.7,1.35,'pscreen');[a('gr_sof',x,z,yaw=W,t=RD) for x,z in((-1.6,2.6),(-1.6,5.05),(.35,2.6),(.35,5.05))] if 0 else a('gr_sof',-1.9,3.7,yaw=W,t=RD);[a('gr_arm',-2.0,z,yaw=W,t=RD) for z in(5.4,)];[a('gr_arm',-.25,z,yaw=W,t=RD) for z in(2.6,4.1,5.2)];a('gm_popc',5.25,2.0,yaw=E);t=a('gr_ped',3.6,4.4);[a('gr_cha',3.6+x,4.4+s*.82,yaw=N if s<0 else D,t=GR) for x in(-.5,.5) for s in(-1,1)];on(t,0,.745,0,'chess');a('rugwr4',-2.9,3.8,yaw=90);c(b,-1.0,3.8,'projc');[c(b,x,3.7,'flush') for x in(-3.4,3.4)];a('gr_bkc',3.2,1.64);w(b,2,3.6,1.5,'a_whaler' if 0 else 'a_thundr');w(b,2,-.5,1.5,'a_peach')
c(I['cst'],0,.75,'flush');c(I['landw'],0,.75,'flush')
E_=M.EXT;sp,sp2=I['sporch'],I['sporch2'];gl=('drgla','=#f6f1e6');dd=lambda n,m:(I[n],I[m])
fd={dd('hall','porch'):('drwtwo','=#1f3a2f'),dd('skit','sporch'):('drwsix','=#24344a'),dd('skit2','sporch2'):('drwsix','=#7a2430'),dd('sgar','terr'):gl,dd('sgar2','terr'):gl,dd('draw','balc'):gl,dd('slib','sbalc'):gl,dd('slib2','sbalc2'):gl}
H.y=0
H.doors(('drwtwo','=#1f3a2f'),gl,('drwsix','=#f6f1e6'),extra=fd)
H.floor(hall='check',stair='check',dining='qoak',parlor='qoak',lib='qoak',kitchen='limest',lobby='check',landu='qoak',draw='versail',music='qoak',writ='qoak',wcu='marbt',landv='qoak',main='qoak',two='qoak',dress='qoak',mbath='marbt',three='qoak',bathu='hexa',landw='qoak',nurs='darkpl',guest='darkpl',stud='darkpl',porch='limest',sporch='limest',sporch2='limest',balc='limest',sbalc='limest',sbalc2='limest',terr='flagt',mech='concr',wine='cobble',cst='flagt',base='qoak',skit='limest',skit2='check',sgar='herbrick',sgar2='terra',slib='qoak',slib2='qoak',sstu='qoak',sstu2='qoak',sbed='qoak',sbed2='qoak',sbath='hexa',sbath2='marbt',sclo='qoak',sclo2='qoak')
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair landu landv landw cst','#eadfc6');P('dining','#8c3a37');P('parlor','#cfd8c4');P('lib','#3d5647');P('kitchen','#f0ead9');P('lobby','#d8dcd0');P('music','#c4cfd8');P('writ','#4b5f73');P('main','#c3d0da');P('two','#b9c7ad');P('dress guest','#e3d8c4');P('three','#e6cf9a');P('nurs','#efe2c2');P('stud','#f3f0e8');P('base','#5a2f33')
H.paint('draw',['silkp','#d9c078']);H.paint('wcu mbath bathu sbath sbath2',['stonef',None])
P('skit sclo','#eef0ea');P('sgar','#cbd6c4');P('slib','#b8c6d2');P('sstu','#efe8d6');P('sbed','#d3dbe2');P('skit2 sclo2','#f0e9d6');P('sgar2','#dbe2e2');P('slib2','#a9b99a');P('sstu2','#e8dccb');P('sbed2','#e8cfc6')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_)+' base cst',['paint','#faf7f0'])
H.S['ext.0']=['stucco','#f7efdc'];H.S['ext.1']=['brick','#e8c894'];H.S['ext.2']=['rslate','#6b727b'];H.S['ext.3']=['stonef','#e4dccb'];H.S['ext.4']=['paint','#fbf5e6']
for x in H.L:   # painted doors, not stained ones
    if x[1].startswith('dr') and x[2] and x[2][0]=='=':x+=[0]*(9-len(x))+[{'oak':['card',x[2][1:]]}];x[2]=None
H.save()
