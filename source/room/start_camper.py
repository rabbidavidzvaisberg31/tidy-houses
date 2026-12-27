"""Furnishes the motorhome -> site/start_camper.json (things then settle onto whatever is under them)"""
from startlib import *
H=House('camper');a,on,w,c=H.a,H.on,H.w,H.c
NAVY,CREAM,GRY,CAR='#33465c','#f1ece0','#8d9094','#b98a5c'
# cab
a('cp_dsh',-5.96,0,yaw=W);a('cp_cab',-5.33,-.36,yaw=W);c(0,-5.3,0,'cg_cei')
# living room: a sofa in the slide-out, the booth across from it, a screen that faces both
s=a('tr_sof',-3.05,-1.60,t=GRY);on(s,-.6,.45,.05,'pillin',t=NAVY);on(s,.6,.45,.05,'pillin',t=CAR);a('rugs1',-2.9,-.15);t=a('lh_sid',-1.72,-1.72);on(t,0,.56,0,'cg_bot')
a('cp_din',-2.2,.66,yaw=90);c(1,-2.2,.55,'cg_cei')
# kitchen at the end of the room
k=a('cp_gal',-.35,-1.77);on(k,.7,.89,-.1,'pherb');f=a('fridge',.06,-.52,yaw=E);w(1,0,-.35,1.62,'lh_upr');c(1,-.4,-.7,'cg_cei');c(1,-3.2,-.8,'cg_cei')
# hall, bathroom, furnace
c(2,2.1,.7,'cg_cei');w(2,2,1.9,1.5,'cg_plk')
a('ct_shwr',1.06,-.78);a('toilet',1.92,-.88);c(3,1.7,-.4,'cg_cei');w(3,3,-.35,1.3,'towbar')
q=a('rv_fur',2.88,-.89);on(q,-.26,.32,0,'rv_wh');on(q,.26,.32,-.06,'rv_pmp',yaw=90);a('rv_bat',3.42,-.20,yaw=E);w(4,3,-.20,1.5,'my_pan');c(4,3.2,-.3,'cg_cei')
# bedroom in the other slide-out, a walk-in closet behind
b=a('cp_bed',4.46,-.95);[on(a('lh_nst',x,-1.76),0,.60,0,i) for x,i in()];c(5,4.7,.6,'cg_cei');t=a('cg_nst',5.40,1.0,yaw=E);on(t,0,.57,0,'books')
a('rackd',6.72,-.45,yaw=E);q=a('washer',6.15,.88,yaw=D);on(q,0,.85,0,'dryer');a('shoer',6.72,.80,yaw=E);c(6,6.4,0,'cg_cei')
# deck and patio
t=a('ri_btb',-1.2,2.6);on(t,0,.77,0,'cg_lem');[a('cg_cha',x,2.6,yaw=y) for x,y in((-1.95,W),(-.45,E))];a('lo_adi',-4.75,3.55,yaw=D);a('fbox',.55,2.6,yaw=E);a('dmat',-5.0,1.75);a('cooler',.42,3.9,yaw=D)
H.doors(('drgla','#e9e4d6'),('drwsix',CREAM),('drwsix',CREAM))
H.floor(cab='w_floor2',living='w_floor2',hall='w_floor2',bath=['hexa',None],main=['loop','#a9a59a'] ,closet=['loop','#a9a59a'],mech='linol',porch='cedar',patio='cobble')
H.paint('cab living hall main closet','#ece6d8');H.paint('living',['paint','#3f5268'],(3,));H.paint('main',['paint','#3f5268'],(0,));H.paint('living',['kitkat',None],()) ;H.paint('bath',['subway',None]);H.paint('mech','#e2e2de')
H.ceil('cab living hall bath mech main closet',['paint','#f6f3ec'])
H.S['ext.0']=['paint','#f2ede1'];H.S['ext.1']=['paint','#33465c'];H.S['ext.2']=['paint','#f2ede1'];H.S['ext.3']=['paint','#2c2e31'];H.S['ext.4']=['paint','#f3efe4']
H.save()
