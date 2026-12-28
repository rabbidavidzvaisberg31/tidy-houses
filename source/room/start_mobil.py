"""Furnishes the mobile home of 1972 -> site/start_mobil.json (things then settle onto whatever is under them)"""
from startlib import *
H=House('mobil');a,on,w,c=H.a,H.on,H.w,H.c
GOL,ORA,AVO,CRM,BRN='#c9952f','#c8642c','#7f8a45','#efe6d0','#7a4a2a'
# living room
a('tr_sof',-6.40,-1.64);w(0,0,-5.95,1.52,'tr_ptg');t=a('sv_cof',-6.40,-.62);on(t,-.2,.36,0,'mug');on(t,.25,.36,.05,'sv_rok')
a('sv_tv',-7.36,1.55,yaw=135);a('tr_rec',-5.30,.95,yaw=E);a('tr_trs',-5.13,-1.88);q=a('sv_cub',-7.62,-1.78);on(q,0,.42,0,'sv_lav');w(0,2,-4.92,1.55,'sv_owl');w(0,1,-1.45,1.62,'sv_clk');c(0,-5.8,.1,'sv_cei');w(0,3,1.80,1.6,'sv_stg')
k=a('sv_crt',-3.62,-1.86);a('sv_ter',-7.62,.0);H.L.pop()
# kitchen: along the front wall, the refrigerator behind
b=a('sv_bas',-2.86,1.76,yaw=D);r=a('sv_rng',-2.17,1.74,yaw=D);d=a('sv_bs2',-1.48,1.76,yaw=D);s=a('sv_snk',-.72,1.76,yaw=D);w(1,2,-2.17,1.70,'sv_hud');w(1,2,-2.86,1.72,'sv_upr') if 0 else None
on(b,0,.93,0,'sv_can');on(d,.12,.93,0,'toast');on(r,.18,.93,.1,'kettle');f=a('sv_frg',-2.66,-1.72);on(f,0,1.72,0,'basket')
n=a('tr_din',-.34,-.42,yaw=W);on(n,.1,.75,.0,'sv_per');on(n,-.22,.75,.12,'mug');c(1,-.34,-.42,'sv_swg');c(1,-1.8,.6,'sv_cei');w(1,3,.75 if 0 else -1.80,1.45,'sv_tel')
# hall
w(2,0,.72 if 0 else .66,1.5,'sv_btf');c(2,1.7,1.6,'sv_cei')
# bathroom
a('shower',.86,-1.57);a('sv_toi',1.62,-1.75);v=a('sv_van',.62,-.30,yaw=W);w(3,1,-.30,1.58,'sv_mir');on(v,.42,.86,.05,'soapd');c(3,1.2,-.4,'sv_cei');a('bmat',1.35,-.62,yaw=W)
# furnace and laundry closet
q=a('rv_fur',2.42,-1.42,yaw=W);on(q,.25,.33,0,'rv_wh');q=a('washer',2.40,-.32,yaw=W);on(q,0,.85,0,'dryer');w(4,3,.30,1.5,'epanl');c(4,2.75,.2,'sv_cei')
# bedroom
b=a('sv_wbd',5.035,.44,yaw=E);q=a('sv_drs',4.75,1.83,yaw=D);on(q,-.4,.78,0,'jewel');on(q,.35,.78,0,'sv_msh');w(5,0,3.80,1.5,'sv_mac');c(5,4.1,.3,'sv_cei');a('sv_fls',2.75,1.72) if 0 else None
# closet
a('rackd',3.93,-1.83);a('shoer',5.90,-1.90);c(6,4.8,-1.6,'sv_cei')
# sunroom
q=a('sv_str',.75,-2.50,yaw=D);on(q,-.35,1.06,0,'sv_grp') if 0 else None;a('sv_org',-2.34,-2.78,yaw=D);a('sv_hng',1.02,-4.75,yaw=-35);a('sv_lou',-2.30,-4.55,yaw=60);a('sv_bag',-.45,-4.55,yaw=170,t=None);t=a('sv_otm',-1.35,-4.75);c(7,-2.45,-5.0,'sv_frn');c(7,-.7,-3.8,'sv_bal');c(7,.6,-3.6,'sv_cei')
a('sv_crt',-.32,-2.56,yaw=D);w(7,3,-4.75,1.5,'sv_stp') if 0 else None;a('rugr' if 0 else 'sv_fls',-.1,-3.6)
# small bedroom
a('sv_cap',4.00,-4.26);q=a('sv_dsk',2.55,-2.58,yaw=D);on(q,.32,.74,0,'sv_lav');on(q,-.25,.74,.02,'sv_pad');a('sv_chr',2.55,-3.20);a('sv_war',3.98,-2.56,yaw=D);w(8,1,-4.75,1.5,'sv_btf') if 0 else None;a('sv_skt',2.05,-4.95,yaw=40);c(8,2.9,-3.9,'sv_cei');w(8,0,3.0 if 0 else 2.02,1.7,'sv_clk') if 0 else None
# porch, back deck, carport
a('dmat',-3.95,2.62);a('tr_gli',-2.0,2.72);w(9,0,-2.2,2.06,'tr_str');a('sv_pln',-1.45 if 0 else -2.0,4.02);c(9,-4.7,3.9,'tr_chm',on=0)
a('grill',-6.15,-3.55,yaw=W);a('sv_lwn',-3.62,-4.55,yaw=-70);a('sv_lwn',-3.62,-3.45,yaw=-105)
a('tarp' if 0 else 'cooler',9.25,2.1,yaw=E)
H.doors(('drwsix',ORA),('drwsix',CRM),('drpla' if 0 else 'drwsix','#d9b98a'),extra={(1,7):('drgla',CRM)})
H.floor(living=['shag','#b9853c'],kitchen=['linol','#e0b45a'],hall=['shag','#b9853c'],bath=['linol','#d9c79a'],mech='linol',main=['shag','#a3683a'],closet=['shag','#a3683a'],sun=['turf','#8fa06a'],two=['shag','#7f9a5c'],porch='cedar',deck='cedar',carport='concr')
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('living hall',['pan70',None]);P('kitchen','#efe0b8');P('kitchen',['bigfl',None],(3,));P('bath',['ovals',None]);P('mech','#e9e2d0');P('main',['pan70',None]);P('main',['supst',None],(3,));P('closet','#e6d9bd');P('sun','#e9dcc0');P('sun',['diagc',None],(0,));P('two','#dfd3ae');P('two',['bigfl',None],(1,))
H.ceil('living kitchen hall bath mech main closet sun two',['paint','#f1ebdd']);H.ceil('porch',['paint','#f2efe6'])
H.S['ext.0']=['paint','#efe5d2'];H.S['ext.1']=['paint','#4fa09c'];H.S['ext.2']=['tinrf','#d9d9d4'];H.S['ext.3']=['paint','#b7a48e'];H.S['ext.4']=['paint','#f6f2e8']
H.save()
