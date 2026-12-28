"""Furnishes the Dutch canal house -> site/start_dutch.json"""
from startlib import *
H=House('dutch');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U,V,Q=M.U,M.V,M.Q_
GR,BL,RD,OC='#3f5f4c','#3d5674','#7c2f2c','#c39a4c'
top=lambda:len(H.L)
def fire(u,wl,x,z,yaw,t=None):on(u,-.55,1.73,.05,'gr_cst') if 0 else None
# ---- the main floor
a('dmat',2.22,6.75);w(0,3,4.6,1.55,'du_mir');a('du_chr',2.86,4.6,yaw=E);a('du_chr',1.60,3.75,yaw=W);w(0,1,4.35,1.75,'a_bridge');c(0,2.22,5.2,'tu_lan');w(0,3,6.2,1.7,'tu_hal')
h=a('du_hrt',-2.74,4.75,yaw=W);on(top(),0,1.73,.05,'du_jar') if 0 else None
a('tu_wng',-1.0,3.74,yaw=15,t=GR);a('tu_wng',-1.15,5.80,yaw=145,t=GR);t=a('tu_cof',-1.55,4.77,yaw=90);on(t,0,.45,0,'tu_tea');a('du_fot',-2.0,3.85,yaw=20);a('rugvc2',-1.5,4.7,yaw=90)
a('du_tul',.80,3.95);t=a('tu_sid',-2.85,6.70);on(t,0,.64,0,'tu_tbl');a('du_lea',.75,6.62,yaw=160);w(1,3,4.55,1.65,'a_rosfru');c(1,-1.0,5.25,'du_chd');w(1,0,.72 if 0 else .62,1.75,'du_mir') if 0 else None
w(2,3,-2.75,1.7,'a_stoke');a('tu_clk',.82,1.2,yaw=W);a('tu_trk',.95,-.9 if 0 else -1.35,yaw=W);w(2,1,-1.35,1.7,'a_shore');c(2,1.35,-.2,'tu_lan')
for z in(-2.35,-.79,.77,2.33):a('lb_str',-2.90,z,yaw=W)
a('ne_lad',-2.25,-.3,yaw=W) if 0 else a('lb_lad',-2.28,.0,yaw=W)
t=a('tu_dsk',.10,-1.35,yaw=E);a('du_lea',-.68,-1.30,yaw=W);a('globew',.0,.25) if 0 else None;t=a('tu_sid',.18,.55);on(t,0,.64,0,'globew');a('tu_arm',-1.0,1.75,yaw=-150,t=RD);t=a('tu_sid',-.05,2.2 if 0 else 2.55);on(t,0,.64,0,'tu_tbl');w(3,3,.75,1.75,'a_lute');c(3,-1.33,.0,'tu_ch2')
t=a('du_tab',.05,-5.15);[a('du_chr',x,-5.15+s*.72,yaw=N if s<0 else D) for x in(-.55,.05,.65) for s in(-1,1)];a('du_arm',-1.30,-5.15,yaw=W);a('du_arm',1.42,-5.15,yaw=E);on(t,0,.76,0,'a' if 0 else 'tu_pew');on(t,-.55,.76,0,'gr_cst');on(t,.55,.76,0,'gr_cst');a('rugrs4',.05,-5.15)
a('tu_wel',-2.88,-5.1,yaw=W);a('tu_sid',2.8,-6.85);on(top(),0,.64,0,'ve_vas' if 0 else 'tu_tbl');w(4,3,-5.0,1.7,'a_oyster');a('tu_che',2.86,-4.15 if 0 else -5.0,yaw=E);c(4,.05,-5.25,'du_chd');w(4,2,-.55,1.75,'du_plt')
# ---- first floor
H.y=U
c(5,1.35,-.2,'tu_lan');w(5,1,-1.35 if 0 else -.9,1.65,'a_vethe');a('du_chr',.88,-.9 if 0 else -.95,yaw=W);w(5,3,-2.72,1.65,'a_pines')
a('tu_bed',-2.0,4.45 if 0 else 4.95,yaw=W);[(a('tu_nst',-2.9,4.95+s*1.18,yaw=W),on(top(),0,.66,0,'tu_tbl')) for s in(-1,1)];a('tu_che',-.42 if 0 else -.40,4.95,yaw=W);a('du_hrt',2.74,5.35,yaw=E);a('tu_wng',1.35,5.6 if 0 else 6.1,yaw=-130,t=BL);a('tu_drs',2.86,3.72+.1,yaw=E) ;on(top(),0,.96,0,'du_jar');a('rugwr2',.75,5.3,yaw=90);c(6,-.3,5.25,'tu_chd');w(6,0,-.6,1.6,'a_teapot')
a('tu_tub',-2.72,1.60,yaw=90);a('tu_toi',-.55,2.90,yaw=D);w(7,2,.02,1.0,'toilp') if 0 else None;a('tu_van',.20,1.35,yaw=E);w(7,3,1.35,1.62,'tu_mir');a('bmat',-2.0,1.55,yaw=90);w(7,0,-2.6,1.35 if 0 else 1.3,'towbar');c(7,-1.33,1.6,'tu_cei');w(7,2,-2.4,1.6,'du_pic')
a('tu_war',-1.70 if 0 else -1.85,-2.86);a('tu_war',-.50,-2.86);a('shoer',-1.15,-.30,yaw=D);a('tu_stu',-1.2,-1.5);c(8,-1.33,-1.6,'tu_cei');w(8,1,-1.7 if 0 else -1.4,1.5,'tu_mir') if 0 else None
a('du_bed',-2.0,-3.98,yaw=D) if 0 else a('du_bed',-2.50,-5.3,yaw=W);a('du_gat',1.05 if 0 else .9,-5.75);[a('du_chr',.9+q,-5.75,yaw=W if q<0 else E) for q in(-.86,.86)];on(top()-2,0,.74,0,'ct_pit' if 0 else 'tu_tea');a('du_kas',2.74,-4.85 if 0 else -5.15,yaw=E) if 0 else a('tu_drs',2.86,-5.1,yaw=E);on(top(),0,.96,0,'tu_can');w(9,3,-5.1,1.75,'a_peony');a('rugrr2',-1.05,-5.3,yaw=90);c(9,0,-5.25,'tu_ch2');a('tu_nst',-2.86,-6.85 if 0 else -6.80,yaw=W);on(top(),0,.66,0,'tu_tbl')
# ---- second floor
H.y=V
c(10,1.35,-.2,'tu_lan');w(10,1,.55 if 0 else .75,1.6,'a_ferry')
a('st_ozl',-1.1,5.9,yaw=150);a('tu_stu',-.75,5.15);t=a('tu_isl',2.70,5.3,yaw=E);on(t,-.4,.9,0,'st_brs' if 0 else 'du_jar') if 0 else None;a('st_shl',-2.93,4.2,yaw=W);a('st_dry',.4 if 0 else -2.8,5.5,yaw=W);a('easel',.75,6.35,yaw=-150);a('du_chr',1.35,4.2,yaw=200);w(11,0,-1.2,1.5,'a_gulf');w(11,0,2.35 if 0 else 2.45,1.5,'a_olive');w(11,3,5.3,1.65,'a_dance');c(11,0,5.25,'tu_ch2')
a('ps_tub',-2.72,1.15 if 0 else 1.75,yaw=90);a('tu_toi',-.55,2.90,yaw=D);a('tu_van',.20,1.15 if 0 else 1.35,yaw=E);w(12,3,1.35,1.62,'mirov' if 0 else 'tu_mir');a('bmat',-2.0,1.75,yaw=90);c(12,-1.33,1.6,'tu_cei');w(12,0,-2.5 if 0 else -2.45,1.3,'towbar')
a('du_kas',-2.76 if 0 else -2.74,-1.60,yaw=W);c(13,-.10,-.42,'tu_cei')
a('tu_bd2',-2.60,-5.75,yaw=0) if 0 else None;[a('tu_bd2',x,-6.12) for x in(-2.60,-.62 if 0 else -.9)];a('tu_nst',-1.75,-6.95);on(top(),0,.66,0,'tu_tbl');a('toych',-1.75,-3.60 if 0 else -3.62,yaw=D);t=a('tu_isl',2.76,-5.3,yaw=E);on(t,-.35,.9,0,'chess') if 0 else on(t,.3,.9,0,'globew') if 0 else None;a('tu_stu',2.05,-5.3,yaw=90);a('rugrr2',.7,-5.2);w(14,3,-5.3,1.62,'a_iris8');w(14,2,-2.5,1.5,'a_seasid');c(14,0,-5.25,'tu_ch2')
# ---- under the roof
H.y=Q
c(15,0,3.4,'tu_ch2');t=a('tu_gat',.55,3.0);[a('tu_cha',.55+q,3.0,yaw=W if q<0 else E,t=RD) for q in(-.92,.92)];on(t,0,.74,0,'chess');a('tu_sof',-1.52,5.4,yaw=W,t=GR);a('tu_cof',-.50,5.4,yaw=90);a('tu_bks',1.75,5.0,yaw=E);a('tu_bks',1.75,6.2,yaw=E) ;a('rugvc2',-.45,5.4,yaw=90);w(15,3,1.55,1.4,'a_ginger');w(15,1,1.6,1.4,'a_lgeorg')
a('tu_bd2',-1.42,-6.1);a('tu_nst',-.62,-6.95);on(top(),0,.66,0,'tu_tbl');a('tu_drs',1.70,-5.9,yaw=E);w(16,3,-5.9,1.55,'tu_mir');a('rugrr1',.2,-5.6,yaw=90);a('du_chr',.55 if 0 else 1.55,-4.55,yaw=-120);w(16,1,-4.4,1.45,'a_basket');c(16,0,-5.2,'tu_ch2')
# ---- below the street
ki=I['kitchen'];H.y=H.R[ki][8];K='#ffffff'
a('tu_eng',-2.83,5.05,yaw=W);w(ki,1,5.05,2.0,'tu_hod');[a('du_drw',-2.83,z,yaw=W) for z in(4.18,)];[a('du_bas',-2.83,z,yaw=W) for z in(5.92,6.54)];[w(ki,1,z,1.86,'du_upr') for z in(3.75 if 0 else 4.10,6.1)]
a('du_snk',-1.65 if 0 else -1.75,6.86,yaw=D);[a('du_bas',x,6.86,yaw=D) for x in(-.86,-.24)];a('tu_frg',.55,6.80,yaw=D);t=a('refec' if 0 else 'tu_isl',-.35,4.95,yaw=90);on(t,0,.9,0,'tu_pie');[a('tu_stu',.35 if 0 else .32,4.95+q,yaw=90) for q in(-.38,.38)];t=a('du_gat',2.25,5.35,yaw=90);[a('du_chr',2.25,5.35+q,yaw=N if q<0 else D) for q in(-.94,.94)];a('du_chr',1.45 if 0 else 1.40,5.35,yaw=W);w(ki,3,5.35,1.55,'du_plt');w(ki,0,-.85 if 0 else -.55,1.6,'du_pic');a('stepst',2.8,6.85) if 0 else None;[c(ki,x,5.2,'tu_cei') for x in(-1.6,1.9)]
k=I['cst'];c(k,1.35,-.2,'flush');a('umbst',.85,-2.4) if 0 else None
k=I['wine'];[a('mwine',-2.98,z,yaw=W) for z in(-2.6 if 0 else -1.5,-.7,.1)];a('steelsh',-2.85,1.7,yaw=W);a('steelsh',-.10 if 0 else .20,.2,yaw=E);w(k,3,-1.7,1.5,'a_strawb') if 0 else None;[c(k,-1.33,z,'flush') for z in(-1.5,1.5)]
k=I['mech'];a('boilr',-2.55,-6.75);a('wheat1',-1.62,-6.85);a('wsoft',-1.0,-6.9);w(k,1,-4.6,1.45,'epanl');[c(k,-1.33,-5.2,'flush')]
k=I['laun'];q=a('washer',2.80,-5.0,yaw=E);on(q,0,.85,0,'deterg');a('dryer',2.80,-4.32,yaw=E);a('ct_sink',2.82,-5.85,yaw=E);a('dryrk',1.0,-6.75);a('hamper',.95,-4.2 if 0 else -4.0) if 0 else a('hamper',2.85,-3.7);c(k,1.9,-5.2,'flush')
# ---- doors, floors, walls
E_=M.EXT;dd=lambda n,m:(I[n],I[m])
fd={dd('hall','porch'):('drtud','=#2c4236'),dd('dining','terr'):('drgla','=#2c4236')}
cd=[I[n] for n in('kitchen','cst','wine','mech','laun')];fd.update({(p,q):('drpan',None) for p in cd for q in cd})
H.y=0
H.doors(('drtud','=#2c4236'),('drgla','=#2c4236'),('drpan',None),extra=fd)
H.floor(hall='check',stair='check',kitchen='check',mbath='hexa',bathv='square',laun='terra',cst='flagt',wine='cobble',mech='concr',porch='bluest',terr='bluest')
H.floor(**{k:'w_oak' for k in 'parlor lib dining landu main dress two landv studio linen three loft guest'.split()})
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair landu landv linen dress kitchen laun loft guest three','#f1ebdd');P('parlor','#5f7466');P('lib','#6d4a3a');P('dining','#46607a');P('main','#b7a27c');P('two','#8d5a48');P('studio','#e9e4d6');P('mbath bathv','#dfe6e8')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_)+' kitchen laun cst wine',['plast','#f7f3ea'])
H.S.update({'ext.0':['brickw','#8a5544'],'ext.1':['brickw','#8a5544'],'ext.2':['rtile','#a4543a'],'ext.3':['brickw','#6a5048']})
for x in H.L:
    if x[1].startswith('dr') and x[2] and x[2][0]=='=':x+=[0]*(9-len(x))+[{k:['card',x[2][1:]] for k in('oak','walnut','front')}];x[2]=None
H.save()
