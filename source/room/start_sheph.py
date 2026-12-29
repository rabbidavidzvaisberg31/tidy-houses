"""Furnishes the shepherd's hut -> site/start_sheph.json"""
from startlib import *
H=House('sheph');a,on,w,c=H.a,H.on,H.w,H.c;top=lambda:len(H.L)
I={q[0]:i for i,q in enumerate(H.R)};lit=lambda:H.L[-1].append(1)
SG,CR,TC='#8fa287','#e9dfc8','#b3705a'
# ---- one room: the bunk across the end, a stove, the little kitchen, a table that folds down
r=I['living'];b=a('hu_bed',-2.815,0,yaw=W,t=SG);w(r,1,-.72,1.42,'hu_cup');w(r,1,.74,1.50,'rr_wal');lit()
a('th_stv',-1.30,-.76);lit();on(top(),0,0,0,'kettle') if 0 else None
a('hu_kit',.80,-.90,t='#a9b8a0');a('ct_frig',-.20,-.90,t=CR);on(top(),-.02,.86,.02,'gr_jug')
w(r,0,1.15,1.62,'hoodu');w(r,2,1.0,1.50,'hu_shl')
t=a('rr_tbl',-1.32,.90,yaw=D);on(t,.10,.725,.02,'cg_mug');on(t,-.16,.725,-.12,'rr_lan',t='#ffd9a0');lit();a('hu_stl',-1.55,.18);a('hu_stl',-.92,.16)
w(r,1,0,2.10,'hu_crk');a('ct_rug',-.55,-.05,yaw=0) if 0 else None;a('hu_bsk',.82,.95)
c(r,-2.0,0,'lf_cei') if 0 else None;c(r,-.6,0,'lf_cei');c(r,.95,.0,'lf_cei')
# ---- washroom, heater, coats
r=I['bath'];a('ct_basn',1.93,-.98);a('ct_toil',2.42,-.90);a('ct_shwr',3.09,-.81);w(r,2,2.18,1.50,'mirr') if 0 else None;c(r,2.35,-.20,'lf_cei')
r=I['mech'];a('rv_wh',2.30,.99,yaw=D);a('rv_pmp',2.22,.50,yaw=E) if 0 else None;w(r,2,1.93,1.50,'epanl');c(r,2.05,.62,'lf_cei')
r=I['closet'];c(r,3.0,.62,'lf_cei')
# ---- the porch
a('adir',-.98,2.0,yaw=20,t=TC);a('hu_chn',1.08,1.66);a('dmat',0,1.80)
H.floor(porch='cedar',living='widep',closet='widep',bath='hexa',mech='smooth')
H.paint('living closet',['beadb','#eee6d3']);H.paint('bath',['beadb','#cfdccf']);H.paint('mech',['paint','#d9d4c6']);H.ceil('living closet bath mech',['beadb','#f2ebdc'])
H.S['ext.0']=['corrug','#7f967f'];H.S['ext.1']=['paint','#2b2c2e'];H.S['ext.2']=['tinrf','#8d9396'];H.S['ext.3']=['paint','#3a3530'];H.S['ext.4']=['paint','#f0ead9']
H.doors(('drwsta','#c9d6c2'),('drwbrd','#d8c39c'),('drwbrd','#d8c39c'))
H.save()
