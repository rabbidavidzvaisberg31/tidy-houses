"""Furnishes the ocean sailboat -> site/start_sailb.json (things then settle onto whatever is under them)"""
from startlib import *
import sailb
H=House('sailb');a,on,w,c=H.a,H.on,H.w,H.c;V=sailb.V
SEA,CRM='#3b5670','#ece7db'
# saloon: galley on the pier side, settee, table and chart table on the other
g=a('oc_gal',2.95,1.28,yaw=D);a('oc_stv',1.78,1.30,yaw=D);on(g,-.45,.89,.05,'mug')
a('oc_set',2.72,-1.22);t=a('oc_tab',2.72,-.46);on(t,.05,.74,0,'mlemb');a('oc_nav',.80,-1.26);
c(0,2.7,.10,'flush');c(0,.55,.15,'flush');w(0,3,1.28,1.35,'oc_jak');a('oc_sea',.45,1.32,yaw=D)
# below
H.y=V
a('oc_loc',-1.92,1.92,yaw=W);w(1,1,1.0,1.45,'oc_bok');c(1,-1.8,-1.7,'flush');c(1,-1.8,1.7,'flush');
a('oc_ber',-5.36,0,yaw=E);a('oc_loc',-3.05,-.72);w(2,0,-4.4,1.50,'oc_bok');w(2,2,-5.2,1.35,'oc_lam');c(2,-3.5,.1,'flush');c(2,-5.3,0,'flush');w(2,0,-5.6,1.35,'oc_lam')
a('oc_bas',-2.90,1.36);a('oc_hed',-3.60,2.10,yaw=D);c(3,-3.2,1.8,'flush');w(3,2,-2.80,1.25,'towbar')
a('oc_hed',-3.68,-1.75,yaw=W);a('oc_bas',-3.0,-2.16);c(4,-3.0,-1.7,'flush');w(4,2,-2.95,1.25,'towbar')
a('oc_bun',1.55,.80);a('oc_loc',2.32,1.72,yaw=E);a('oc_sea',.95,2.0,yaw=D);w(5,2,.95,1.62,'oc_shf');c(5,.8,1.8,'flush');w(5,0,.16,1.35,'oc_lam')
a('oc_dbl',1.55,-.74,yaw=D);w(6,2,1.55,1.40,'oc_bok');a('oc_sea',.02,-.10,yaw=W);c(6,1.0,-1.9,'flush');w(6,1,-1.25,1.35,'oc_lam')
# the engine room
a('my_dsl',4.35,.15,yaw=E);a('my_ful',3.40,2.18,yaw=D);a('my_gry',4.95,2.20,yaw=D);a('my_wat',6.40,1.10,yaw=E);a('my_mkr',6.60,-.55,yaw=E);a('my_bat',4.55,-2.36);a('my_blg',5.95,-2.30);w(7,3,-1.75,1.45,'my_pan');w(7,1,1.6,1.30,'my_sea');w(7,1,-1.30,1.20,'my_fir');c(7,3.6,-1.4,'flush');c(7,5.8,.2,'flush')
# decks
H.y=0
a('oc_whl',6.55,1.20,yaw=E);a('oc_whl',6.55,-1.20,yaw=E);a('oc_set',5.0,-1.98);a('oc_raf',9.3,0,yaw=W);a('oc_win',8.2,.9);w(8,1,-.95,1.35,'oc_ins')
a('oc_win',4.45,2.05);a('oc_wnd',-6.15,0,yaw=W);a('oc_wat',2.2,-2.12)
H.doors(('drysg','#c3c7cb'),('drysg','#c3c7cb'),('drlou','#a87850'))
H.floor(living='w_oak',below='w_oak',two='w_oak',three='w_oak',main='w_oak',bath='penny',bath2='penny',mech='chkpl',aft='cedar',walk='cedar',walk2='cedar',fore='cedar',stern='cedar')
P=H.paint
P('living below two three main','#f3efe6');P('bath bath2','#eef1f1');P('mech','#eceff0');P('living',['w_walnut',None],(3,));P('below',['w_walnut',None],(3,));P('two',['w_walnut',None],(3,));P('three',['shiplap',None],(0,));P('main',['shiplap',None],(2,))
H.ceil('living below two bath bath2 three main mech',['paint','#f8f7f3'])
H.S['ext.0']=['paint','#f1f2f1'];H.S['ext.1']=['paint','#1f3148'];H.S['ext.2']=['cedar',None];H.S['ext.3']=['paint','#7a2f2a'];H.S['ext.4']=['paint','#f1f2f1']
H.save()
