"""Furnishes the Swiss chalet -> site/start_chalet.json (things then settle onto whatever is under them)"""
from startlib import *
import chalet
H=House('chalet');a,on,w,c=H.a,H.on,H.w,H.c;U=chalet.U
RED,GRN,NAV,OAT,BRN='#a83a33','#3f6b4c','#39465c','#d8c7a0','#5b3a22'
# hall
a('rugrr',.2,3.1,yaw=W,t=None) if 0 else None;b=a('lo_bnc',-.45,1.15 if 0 else -1.0,yaw=W) if 0 else a('ch_chs',-.58,-.95,yaw=W);w(0,1,-.95,1.50,'ch_bll');w(0,3,2.2,1.62,'lo_hok') if 0 else None;a('umbst',-.72,3.35);w(0,1,3.35,1.55,'mirg') if 0 else w(0,1,3.35,1.6,'ch_pap');c(0,-.2,2.9,'lo_la2');c(0,-.35,-3.3,'lo_la2');w(0,3,1.9,1.55,'mirg') if 0 else None;a('dmat',.2,4.22)
# sitting room: the stove on the inner wall, the corner bench in the corner under the windows
a('ch_stv',-1.65,.42,yaw=E,t='=#4c7358');k=a('ch_cor',-4.32,3.72,yaw=D,t=RED);k=0;L=H.L;L.pop()
k=a('ch_cor',-4.52,3.51,yaw=W,t=RED);t=a('ch_tab',-4.18,3.18,yaw=W);[a('ch_chr',x,z,yaw=y) for x,z,y in((-3.42,2.85,E),(-3.42,3.50,E),(-4.18,2.22,N))];on(t,0,.77,0,'sv_fnd');[on(t,x,.77,z,'plates') for x,z in((-.38,.22),(.38,.22))];on(t,.02,.77,-.28,'candle');c(1,-4.18,3.18,'ch_pnd')
a('rugw',-3.3,1.0,yaw=0,t=OAT);s=a('lo_lov',-4.75,.75,yaw=W,t=GRN);a('lo_arm',-3.15,.28,yaw=-8,t=RED);q=a('lo_sid',-4.95,-.02+.10 if 0 else 1.90);L.pop();n=a('lo_stl',-3.55,1.42);w(1,0,-4.45,1.45,'ch_clk');b=a('lo_shl',-1.32,3.62,yaw=E);[on(b,u,y,0,i) for u,y,i in((-.28,.63,'books'),(.28,.63,'books2'),(-.28,1.05,'globew'),(.28,1.05,'books'),(-.28,1.47,'booken'),(.28,1.47,'candle'),(0,1.89,'books2'))];w(1,2,-1.45,1.5,'ch_pap') if 0 else None;c(1,-2.6,1.2,'lo_lan') if 0 else c(1,-2.5,2.0,'lo_la2')
# kitchen
a('lo_bas',-5.08,-4.28) if 0 else None;v=a('vstove',-3.60,-4.22);f=a('ref_' if 0 else 'fridge2' if 0 else 'fridge',-1.42,-4.24);L.pop()
for z,i in((-3.98,'lo_drw'),(-3.40,'lo_bas'),(-2.05,'lo_bas'),(-1.45,'lo_bas')):k=a(i,-5.08,z,yaw=W)
k=a('lo_snk',-5.07,-2.72,yaw=W);on(L[-2][0],.0,.90,0,'kc_mor');on(L[-3][0],0,.90,0,'kc_msr') if 0 else on(L[-4][0],0,.90,0,'kc_brd');on(L[-5][0],0,.90,0,'mjug')
a('ch_chz',-1.24,-2.55,yaw=E);t=a('lo_tb2',-3.05,-2.35);[a('lo_stl',x,-2.35) for x in(-3.75,-2.35)];on(t,0,.765,0,'kc_rol');c(2,-3.05,-2.35,'ch_pnd');c(2,-4.4,-1.0,'lo_la2');w(2,0,-2.35 if 0 else -4.62,1.62,'kc_cop');w(2,3,-1.35,1.55,'lo_shf');on(len(L),-.3,.35,.02,'plates') if 0 else None
# boot and ski room
b=a('lo_bnc',3.4,4.30 if 0 else 3.98,yaw=D);w(3,1,2.62,1.62,'lo_hok') if 0 else w(3,0,3.1,1.62,'lo_hok');w(3,0,4.45,1.25,'lo_ski');w(3,1,4.22,1.25,'lo_sno') if 0 else None;a('boots',2.35,2.46);a('ch_sld',4.85,3.05,yaw=0);a('firwd',4.62,4.28,yaw=D) if 0 else a('firwd',5.10,4.0,yaw=E);L[-1][3][0]=5.12;c(3,3.4,3.4,'lo_la2')
# bathroom
a('tub',4.98,.95 if 0 else .50,yaw=0);L.pop();a('lh_tub',4.35,.12);a('lo_wst',2.42,.08);w(4,0,2.42,1.48,'mirg');a('toilet',2.35,1.72,yaw=D);w(4,2,3.65,1.30,'towbar');a('bmat',4.35,.95);a('hamper',5.05,1.78,yaw=D);c(4,3.4,.95,'lo_la2')
# furnace and laundry
a('furn',2.05,-4.12);a('wheat2',2.95,-4.25);w(5,1,-2.6,1.30,'epanl');a('washer',5.02,-3.95,yaw=E);a('dryer',5.02,-3.28,yaw=E);on(len(L),0,.86,0,'basket');a('lo_shl',5.08,-1.55,yaw=E);k=len(L);[on(k,u,y,0,i) for u,y,i in((0,.63,'clean'),(-.25,1.05,'deterg'),(.25,1.05,'basket'),(0,1.47,'books2') )[:3]];a('ironb',3.3,-.85) if 0 else None;a('broom',1.65,-.95,yaw=W);c(5,3.4,-2.5,'lo_la2')
# upstairs
H.y=U
a('rugrg',.2,3.0 if 0 else 2.6,yaw=W) if 0 else None;a('ch_chs',-.0,4.12,yaw=D) if 0 else None;c(6,-.3,2.6,'lo_la2');c(6,-.3,-3.4,'lo_la2');a('lo_rck',-.32,1.75,yaw=60,t=OAT);w(6,1,1.75,1.55,'ch_pap');a('ferns',-.45,-4.2 if 0 else -4.22)
b=a('ch_bed',-4.32,2.95,yaw=W);[a('lo_nig',-5.08,z,yaw=W) for z in(1.72,4.18)];[on(len(L)-j,0,.65,0,'lo_tlp') for j in(0,2)];a('ch_arm',-2.05,.94,t='=#4f7476') ;a('rugw',-2.6,2.95,yaw=W,t=OAT);a('lo_arm',-1.62,4.05,yaw=200,t=RED);c(7,-3.0,2.6,'ch_pnd')
a('rail',-4.55,-.62);a('lo_drs',-3.72 if 0 else -5.04,.02,yaw=W) if 0 else None;a('basket',-3.65,-.68);a('ch_chs',-3.68 if 0 else -3.72,.12) if 0 else None;c(8,-4.35,-.2,'lo_la2');a('hatbx',-3.62,.18)
a('ct_shwr',-2.62,-.42);a('toilet',-1.80,-.62);a('lo_wst',-1.38 if 0 else -1.62,.17,yaw=D);w(9,2,-1.62,1.48,'mirg');c(9,-2.1,-.2,'lo_la2')
b=a('ch_bd2',-4.75,-3.45);a('lo_nig',-3.85,-4.30);on(len(L),0,.65,0,'lo_tlp');a('ch_arm',-1.42,-2.15,yaw=E,t='=#4c6b4c');d=a('lo_tb2',-2.35,-1.52,yaw=D);on(d,.2,.765,0,'booken');on(d,-.25,.765,0,'st_pnc');a('ch_chr',-2.35,-2.12);a('rugrr',-3.2,-2.75,t=None);w(10,0,-1.75,1.5,'lo_sno');c(10,-3.0,-2.8,'ch_pnd')
b=a('ch_bed',4.32,2.85,yaw=E);a('lo_nig',5.08,1.62,yaw=E);on(len(L),0,.65,0,'lo_tlp');a('ch_arm',2.20,1.34,t='=#7a3a2e');a('lo_drs',3.62 if 0 else 3.05,4.24,yaw=D) if 0 else None;a('rugw',2.75,2.75,yaw=W,t=OAT);a('lo_rck',4.75,4.02,yaw=200,t=RED);w(11,1,2.4,1.5,'ch_pap') if 0 else None;c(11,3.2,2.8,'ch_pnd')
a('mk_cp' if 0 else 'lo_shl',4.95,-.30);k=len(L);[on(k,u,y,0,i) for u,y,i in((-.28,.63,'throw'),(.28,.63,'throw'),(-.28,1.05,'tstack' if 0 else 'throw'),(.28,1.05,'basket'))];a('ch_chs',3.2,-.28);on(len(L),0,.61,0,'throw');a('ch_sld',2.2,.55,yaw=W);c(12,3.4,.2,'lo_la2')
a('lo_bnk',4.25,-3.35,yaw=E,t=RED);t_=a('lo_tb2',2.55,-2.05);on(t_,0,.765,0,'chess');[a('lo_stl',x,-2.05) for x in(1.85,3.25)];a('lo_drs',2.35 if 0 else 2.32,-4.24);on(len(L),-.3,.96,0,'globew');on(len(L)-1,.35,.96,0,'books');a('rugrg',2.9,-3.0,t=None);w(13,2,3.6,1.5,'lo_ski') if 0 else w(13,2,3.0,1.45,'ch_pap');c(13,3.0,-2.6,'lo_la2')
# the long balcony
[a('lo_adi',x,5.12,yaw=y,t=t) for x,y,t in((-4.55,8,RED),(4.55,-8,RED))];a('lo_bnc',-.95,5.02);a('lo_sid',-3.65,5.1);on(len(L),0,.51,0,'mug')
for x in(-5.0,-4.0,-3.0,-2.0,-1.0,.0,1.0,2.0,3.0,4.0,5.0) if 0 else ():pass
H.y=0
# front step, back terrace
a('lo_bnc',-.45,5.05);a('milkc' if 0 else 'ct_stol',1.18,5.15);a('ch_ket',-2.0,-6.35);t=a('picnic',-4.15,-6.15,yaw=W);a('firwd',-2.55 if 0 else -2.45,-5.02);a('lo_adi',-1.55 if 0 else -2.85,-7.0,yaw=60,t=GRN) if 0 else None
H.doors(('drwbrx','#3f5d49'),('drwbrd',BRN),('drwdia','#b07a4a'),extra={(6,15):('drwnin','#7a4a2a'),(7,15):('drwnin','#7a4a2a'),(11,15):('drwnin','#7a4a2a')})
H.floor(hall='widep',stube='widep',kitchen='flagt',boots='flagt',bath='hexa',mech='concr',landing='widep',main='widep',closet='widep',bathu='bwpenny',two='widep',three='widep',linen='widep',bunk='widep',stoop='bluest',balc='widep',terrace='flagt')
PN=['panel','#d9a873'];H.ceil('hall stube kitchen landing main two three bunk closet linen boots',['cedar','#d8ae80'])
H.paint('stube main bunk',['shiplap','#c98f58']);H.paint('hall landing','#efe6d2',(1,3));H.paint('hall landing',['shiplap','#c98f58'],(0,2));H.paint('kitchen','#efe6d2');H.paint('two',['shiplap','#c98f58'],(0,1));H.paint('two','#b9c7b4',(2,3));H.paint('three',['shiplap','#c98f58'],(2,3));H.paint('three','#c9b39a',(0,1));H.paint('boots mech','#e9e4d8');H.paint('bath bathu',['zellige','#e6efe6']);H.paint('closet linen',['cedar',None])
H.S['balc.4']=['cedar','#c08a5a'];H.S['stoop.4']=['cedar','#c08a5a']
H.S['ext.0']=['shiplap','#8a5532'];H.S['ext.1']=['paint','#3f6b4c'];H.S['ext.2']=['shakes','#8d8277'];H.S['ext.3']=['stucco','#f4efe2'];H.S['ext.4']=['paint','#5b3a22']
H.save()
