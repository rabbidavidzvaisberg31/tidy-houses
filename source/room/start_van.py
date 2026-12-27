"""Furnishes the camper van -> site/start_van.json (things then settle onto whatever is under them)"""
from startlib import *
H=House('van');a,on,w,c=H.a,H.on,H.w,H.c
SAGE,CREAM,RUST='#8fa58c','#f1ead8','#b8623a'
# living room and kitchen: the driver's seats turned to face the table
a('cp_dsh',-2.97,0,yaw=W);a('cp_cab',-2.12,0,yaw=W);t=a('lh_sid',-1.42,-.72);on(t,0,.56,0,'mug')
k=a('cp_gal',-.37,-.77,t=None);on(k,.68,.89,-.12,'pherb');c(0,-1.3,.1,'cg_cei');c(0,-.2,.1,'cg_cei');a('dmat',-1.2,.72)
b=a('cooler',-.12,.80,yaw=D);on(b,0,.47,0,'books')
# hall and shower room
c(1,1.25,.55,'cg_cei');w(1,2,1.25,1.52,'cg_sun')
a('ct_shwr',.98,-.60,yaw=0);a('toilet',1.755,-.70);c(2,1.72,-.4,'cg_cei')
# bedroom
b=a('cp_bed',3.44,0,yaw=0);c(3,2.6,.0,'cg_cei');on(b,.35,.76,-.1,'books2')
# gear closet: power, water, heat
a('rv_bat',4.68,-.86);q=a('rv_wh',4.58,.75,yaw=D);on(q,0,.44,0,'rv_pmp');w(4,1,.70,1.50,'my_pan');w(4,1,-.80,1.40,'my_fir')
# decks
t=a('cp_rol',.75,2.35);on(t,-.2,.46,0,'cg_mug');a('ct_camp',.35,3.18,yaw=D);a('ct_camp',1.15,3.18,yaw=D);on(t,.25,.46,0,'lantn');a('fbox',-2.32,2.35,yaw=W);a('cp_stv',1.42,1.55)
a('ct_camp',5.95,.45,yaw=D)
H.doors(('drgla',SAGE),('drwsix',SAGE),('drwsix','#d9b98a'),extra={(0,5):('drgla','#e9e4d6')})
H.floor(cab='w_floor1',hall='w_floor1',bath=['penny',None],main='w_floor1',mech='chkpl',porch='cedar',ramp='cedar')
H.paint('cab hall main',['shiplap',None]);H.paint('main',['paint','#8fa58c'],(0,));H.paint('cab',['paint','#8fa58c'],(1,));H.paint('bath',['square',None]);H.paint('mech','#d8dad6');H.ceil('cab hall main',['cedar',None]);H.ceil('bath mech',['paint','#f3f1ea'])
H.S['ext.0']=['paint','#f0eadb'];H.S['ext.1']=['paint','#8a9f86'];H.S['ext.2']=['paint','#f0eadb'];H.S['ext.3']=['paint','#3c3d3f'];H.S['ext.4']=['paint','#f3efe4']
H.save()
