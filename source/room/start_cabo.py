"""Furnishes the railway caboose -> site/start_cabo.json"""
from startlib import *
H=House('cabo');a,on,w,c=H.a,H.on,H.w,H.c;top=lambda:len(H.L);U=H.M.U
I={q[0]:i for i,q in enumerate(H.R)};lit=lambda:H.L[-1].append(1)
RD,GN,CR,NV='#8f2f26','#2f4a3e','#e9dfc8','#2c3e55'
# ---- the big room: a desk and a stove at one end, a galley under the lookout
r=I['living'];d=a('rr_dsk',-5.34,-.975);on(d,-.36,1.43,-.18,'rr_lan',t='#e8402c');H.L[-1].append(1);on(d,.10,1.43,-.18,'tclk') if 0 else None;on(d,.28,1.43,-.17,'books');a('gr_lad',-5.30,-.36,yaw=D)
a('th_stv',-4.15,-.78);lit();a('firwd',-3.32,-1.02) if 0 else None
b=a('rr_ben',-5.18,.945,yaw=D,t=GN);on(b,-.42,.50,.02,'pillin',12,'#c8a24a');a('ct_rug',-5.0,.10,yaw=90) if 0 else None
a('cp_gal',-1.05,.985,yaw=D);w(r,2,-.55,1.66,'hoodu');w(r,3,-.27,1.52,'rr_map');a('ct_frig',-2.13,.985,yaw=D,t=CR);on(top(),0,.85,0,'rr_pot')
w(r,2,-2.38,1.45,'rr_wal');lit();w(r,1,-.60,1.62,'a_harvest') if 0 else None;c(r,-4.6,.1,'lf_cei');c(r,-3.0,.45,'lf_cei')
# ---- passage, bathroom, heater
r=I['hall'];w(r,2,2.52,1.42,'rr_flg');w(r,2,.86,1.72,'lo_hok') if 0 else None;c(r,1.7,.77,'lf_cei')
r=I['bath'];a('ct_shwr',1.57,-.85);a('ct_toil',.86,-.97);a('ct_basn',1.79,-.14,yaw=E);w(r,3,-.14,1.52,'mirr') if 0 else None;c(r,1.2,-.35,'lf_cei')
r=I['mech'];a('rv_fur',2.47,-.72,yaw=W);on(top(),.0,.32,.0,'rv_wh',0) if 0 else a('rv_wh',2.42,-.98,y=.33,yaw=0);a('rv_pmp',2.50,-.45,y=.33,yaw=90);w(r,1,-.62,1.55,'epanl');c(r,2.53,-.5,'lf_cei')
# ---- bedroom: a berth across the end, a locker for clothes
r=I['main'];b=a('rr_bed',4.86,-.57,yaw=E,t=RD);a('oc_loc',3.42,-1.0,t=CR) ;w(r,2,5.45,1.55,'rr_wal');lit();c(r,4.05,.72,'lf_cei');a('ct_rug',4.6,.70,yaw=0,t=None)
# ---- the lookout: two high seats and a table between them
H.y=U;r=I['cup'];s=a('rr_sea',-1.80,.90,yaw=W,t=GN);a('rr_sea',.0,.90,yaw=E,t=GN);t=a('rr_tbl',-.90,.94,yaw=D);on(t,.12,.725,.08,'rr_lan',t='#3fae6a');lit();on(t,-.12,.725,-.14,'mug');w(r,1,-.35,1.60,'bk') if 0 else None;c(r,-.95,.2,'lf_cei')
# ---- outside
H.y=0;a('rr_crt',-5.35,3.05,yaw=90);on(top(),-.22,.42,.0,'rr_pot');on(top()-1,.28,.42,0,'gr_app') if 0 else None;a('adir',-4.75,1.98,yaw=18,t=RD) if 0 else None
a('adir',-6.05,2.35,yaw=40,t=CR) if 0 else None;a('adir',-1.75,2.35,yaw=-28,t=RD);a('adir',-5.55,1.98,yaw=12,t=RD) if 0 else None;a('rr_crk',-2.72,1.72);a('dmat',-3.52,2.0);a('rr_sig',-1.30,3.75)
H.floor(porch='cedar',sporch='cedar',bporch='cedar',living='w_oak',hall='w_oak',main='w_oak',cup='w_oak',bath='linol',mech='smooth')
H.paint('living hall main cup',['beadb','#efe6d0']);H.paint('bath',['beadb','#dfe6df']);H.paint('mech',['paint','#d9d4c6']);H.ceil('living hall main cup bath mech',['beadb','#e9d3a8'])
H.S['ext.0']=['clap','#a8352a'];H.S['ext.1']=['paint','#2b2c2e'];H.S['ext.2']=['tinrf','#4a4d50'];H.S['ext.3']=['paint','#2b2c2e'];H.S['ext.4']=['paint','#cda545']
IN=('drwtwo','#c89a6a');OU=('drwnin','#a8352a')
H.doors(OU,OU,IN,extra={})
H.save()
