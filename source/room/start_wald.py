"""Furnishes the cabin in the woods -> site/start_wald.json"""
from startlib import *
H=House('wald');a,on,w,c=H.a,H.on,H.w,H.c
GRN,WHT='#4f6b52','#f3efe4'
h=a('wd_hrt',0,-1.04);H.L[-1].append(1);on(h,-.52,1.53,.17,'candst');on(h,.10,1.53,.17,'gr_jug');on(h,.55,1.53,.17,'books2');a('gr_pot',.95,-1.12) if 0 else None;a('firwd',-1.42,-.35,yaw=W) if 0 else None
d=a('wd_dsk',-1.38,1.25,yaw=W,t=GRN);on(d,-.18,.93,-.21,'gr_ink');on(d,.24,.93,-.21,'books');a('gr_lad',-.90,1.25,yaw=E)
t=a('wd_tab',1.27,.92);on(t,-.12,.75,.10,'bread');on(t,.18,.75,-.15,'gr_app');on(t,.14,.75,.22,'mug');a('gr_lad',.66,.92,yaw=W)
b=a('wd_cot',1.185,2.60,yaw=D,t='#5f6f58');a('gr_lad',-1.40,2.32,yaw=W);a('no_trk',-1.35,3.15,yaw=W);on(len(H.L),0,.56,0,'wd_flu',yaw=20);a('ct_rug',-.15,.55,yaw=90)
w(0,1,2.65,1.66,'wd_peg');w(0,1,2.60,1.36,'coat') if 0 else None;a('bucke',-.98,-.92);a('broom2',1.45,-.35,yaw=E) if 0 else None;w(0,3,2.6,1.55,'a_harvest') if 0 else None
a('ct_toil',-1.22,-3.35);a('cp_wsh',-.55,-2.35,yaw=E);w(1,1,-2.55,1.3,'towbar');a('bmat',-1.05,-2.55,yaw=90)
w(2,1,-1.95,1.62,'wd_peg');w(2,3,-1.95,1.62,'wd_peg');a('shoer',.10,-1.95,yaw=W) if 0 else None
a('gd_pmp',.42,-3.28);a('firwd',.25,-2.75) if 0 else None;c(3,.7,-3.1,'tn_lan') if 0 else None
a('lo_bnc',-.55,4.40,yaw=0) if 0 else None;a('dmat',0,4.05)
H.doors(('drlhp','#c79b66'),('drlhp','#c79b66'),('drlhp','#c79b66'))
H.floor(main='widep',bath='widep',closet='widep',mech='widep',stoop='fstone',back='fstone')
H.paint('main',['smooth','#efe8d8']);H.paint('bath closet',['beadb','#efe9da']);H.paint('mech',['beadb','#d8c3a0']);H.ceil('main bath closet mech',['beadb','#e9dcc2'])
H.S['ext.0']=['brick',None];H.S['ext.1']=['shakes','#b9b2a4'];H.S['ext.2']=['fscale','#8d8678'] if 0 else ['shakes','#8f887b'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['cedar','#b7a88f']
H.save()
