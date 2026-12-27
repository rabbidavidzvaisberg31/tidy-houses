"""Furnishes the yacht -> site/start_yach.json (things then settle onto whatever is under them)"""
from startlib import *
import yach
H=House('yach');a,on,w,c=H.a,H.on,H.w,H.c;U,V=yach.U,yach.V
PRL,SIL,GRA,INK='#eceae6','#c3c7cb','#5c6268','#22262b'
# entrance hall: a pedestal with mirrored rings, light in thin bars
a('ys_con',-4.45,-2.24);c(0,-4.45,.75,'ys_hal');c(0,-4.45,-1.9,'flush')
# saloon: a curved sofa and armchairs round a mirror table, the glowing bar aft
a('ys_sof',3.2,-1.62);t=a('ys_cof',3.2,.05);on(t,-.40,.45,.0,'shell');a('ys_arm',2.35,1.72,yaw=D);a('ys_arm',4.05,1.72,yaw=D);a('ys_sid',3.2,1.98);a('ys_scu',1.50,2.10);a('ys_flo',5.45,-2.1)
a('ys_bar',7.7,-1.75);[a('ys_stl',x,-.72,yaw=D) for x in(6.95,7.7,8.45)];a('ys_sf2',7.2,1.78,yaw=D);a('ys_plt',8.65,2.03);c(1,3.2,0,'ys_hal');c(1,6.1,0,'flush');c(1,8.2,0,'flush')
# galley: a wall of tall cabinets and a sink run under the windows, an island with stools
a('ys_snk',-.85,-2.18);a('ys_wal',-.62,2.16,yaw=D);a('ys_isl',-.85,.02);c(2,-.85,.02,'ys_riv');c(2,-1.9,1.2,'flush')
# the owner's cabin
a('ys_bed',-8.8,-1.38);a('ys_dsk',-8.9,2.12,yaw=D);a('ys_dch',-8.9,1.42);a('ys_arm',-7.2,.95,yaw=E);w(3,3,-.6,1.45,'tvw');c(3,-8.8,.55,'ys_hal')
a('ys_tub',-12.48,1.59,yaw=D);a('ys_toi',-13.06,.42);a('ys_van',-11.95,.33);c(4,-12.2,1.1,'flush')
a('ys_war',-12.35,-1.77);a('ys_nst',-13.16,-.45,yaw=W);c(5,-12.2,-1.0,'flush')
# below: hall, cabins, gym, engine room
H.y=V
c(6,-4.45,2.2,'flush');c(6,-4.45,-1.2,'flush');a('washer',-3.05,-3.22);a('dryer',-3.70,-3.22);w(6,2,-3.4,1.35,'ys_scn')
a('ys_bed',-8.35,2.42,yaw=D);w(7,1,.75,1.35,'ys_scn');c(7,-8.2,1.0,'flush');a('ys_con',-8.6,.33)
a('shower',-12.28,.58);a('ys_toi',-12.42,1.72,yaw=W);a('ys_van',-11.45,2.62,yaw=D);c(8,-11.7,1.5,'flush')
a('oc_bun',-9.55,-3.18);a('ys_dsk',-7.4,-.44,yaw=D);a('ys_dch',-7.4,-1.08);c(9,-8.2,-1.8,'flush');a('ys_nst',-6.58,-1.55,yaw=E)
a('shower',-12.28,-2.38);a('ys_toi',-12.42,-1.22,yaw=W);a('ys_van',-11.45,-.34,yaw=D);c(10,-11.7,-1.4,'flush')
a('gm_tmil',-1.5,-2.35);a('gym_ell',.15,-2.5);a('gym_sna',1.12,2.72,yaw=D);a('gym_wat',-1.5,2.9,yaw=D);c(11,-.4,-1.6,'flush');c(11,-.4,1.6,'flush');a('yogam',-.6,.9,yaw=90)
# the engine room: two diesels with their shafts aft, a generator on each side, tanks and pumps along the hull
for z in(-1.45,1.45):a('my_dsl',4.9,z,yaw=-90)
a('my_gen',7.35,-1.35,yaw=90);a('my_gen',7.35,1.35,yaw=90)
a('my_ful',2.95,-3.12);a('my_ful',2.95,3.12,yaw=D);a('my_wat',4.30,-3.16);a('my_gry',5.85,-3.14);a('my_mkr',7.45,-3.34);a('my_air',8.60,-3.30)
a('my_bat',4.55,3.30,yaw=D);a('my_blg',6.05,3.26,yaw=D);a('my_air',7.35,3.30,yaw=D);a('my_air',8.45,3.30,yaw=D);w(12,3,-1.6,1.45,'my_pan');w(12,3,1.5,1.35,'my_sea');w(12,1,1.3,1.30,'my_fir');c(12,3.4,0,'flush');c(12,6.2,0,'flush');c(12,8.4,0,'flush')
# upper deck: hall, bridge, lounge
H.y=U
c(13,-4.4,-1.7,'flush');c(13,-3.7,.9,'flush');a('ys_plt',-3.15,-1.75)
a('ys_hel',-9.72,0,yaw=W);[a('ys_chr',-8.50,z,yaw=E) for z in(-.62,.62)];a('ys_con',-7.75,-2.04);c(14,-7.8,0,'flush');w(14,3,.1,1.5,'my_pan')
a('ys_sof',-.6,-1.42);a('ys_cof',-.6,.15);a('ys_sf2',2.6,1.55,yaw=D);a('ys_arm',2.4,-1.62);a('ys_sid',3.4,-1.8);a('ys_flo',1.35,-1.95);c(15,-.7,0,'ys_hal');c(15,2.5,0,'flush');w(15,1,-.3,1.35,'tvw')
a('ys_spa',9.3,-1.95);a('ys_sun',9.9,1.0,yaw=E);a('ys_sun',9.9,2.6,yaw=E);a('ys_osf',6.3,-2.30);a('ys_cof',6.3,-.30);a('ys_plt',5.1,2.8)
# main deck, outside
H.y=0
a('ys_osf',12.5,-2.55);t=a('ys_cof',12.5,-.55);a('ys_osf',14.35,1.85,yaw=E);a('ys_sid',12.55,1.95);a('ys_plt',10.6,3.0);a('ys_plt',10.6,-3.0)
a('ys_sun',-17.0,-.85,yaw=W);a('ys_sun',-17.0,.85,yaw=W);a('ys_sid',-15.72,0)
H.doors(('drysg',SIL),('drysg',SIL),('drysw',PRL),only=((2,1),))
MB=['marbt',None]
H.floor(hall=MB,living=MB,galley=MB,main=['plush','#cfcdc8'],bath=MB,closet=['plush','#cfcdc8'],below=['polconc','#d8d8d6'],two=['plush','#bfc2c5'],bath2=MB,three=['plush','#bfc2c5'],bath3=MB,gym=['rubber','#6a6e72'],mech='chkpl',landing=MB,bridge=['polconc','#8e9296'],sky=['plush','#cfcdc8'],walk=['greypl',None],walk2=['greypl',None],fore=['greypl',None],aft=['greypl',None],sun=['greypl',None])
P=H.paint
P('hall living galley main closet landing sky below two three','#f2f1ee');P('hall landing below',['nero',None],(1,));P('living',['nero',None],(1,));P('main',['stucco','#8d9399'],(1,));P('two',['stucco','#a7adb3'],(2,));P('three',['stucco','#8d9399'],(0,));P('bath bath2 bath3',MB);P('gym','#e3e5e6');P('mech','#eef0f1');P('bridge','#3a3f46');P('sky',['nero',None],(1,))
H.ceil('hall living galley main bath closet below two bath2 three bath3 gym mech landing sky',['paint','#f7f7f5']);H.ceil('bridge',['paint','#2e3238'])
H.S['ext.0']=['paint','#eef0f1'];H.S['ext.1']=['paint','#9aa1a8'];H.S['ext.2']=['paint','#d9dad9'];H.S['ext.3']=['paint','#1d2126'];H.S['ext.4']=['paint','#eef0f1']
H.save()
