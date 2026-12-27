"""Furnishes the yacht -> site/start_yach.json (things then settle onto whatever is under them)"""
from startlib import *
import yach
H=House('yach');a,on,w,c=H.a,H.on,H.w,H.c;U,V=yach.U,yach.V
NAVY,CRM,TAN,WHT='#2f4360','#f1ece0','#b98d62','#f4f2ec'
# entrance hall
a('dmat',-4.4,1.95);c(0,-4.45,.6,'flush');c(0,-4.45,-1.6,'flush');a('consol',-4.45,-2.28)
# saloon: two sofas face each other over a marble table, a bar aft, a piano forward
a('rugw',4.0,.0);s=a('sofa',4.0,-1.72,t=CRM);[on(s,q*.7,.45,.05,'pillin',t=NAVY) for q in(-1,1)];s=a('sofa',4.0,1.72,yaw=D,t=CRM);[on(s,q*.7,.45,.05,'pillin',t=NAVY) for q in(-1,1)];t=a('cofm',4.0,0);on(t,-.25,.46,0,'shell')
a('teddy',2.05,-1.75,yaw=35);a('teddy',5.95,-1.75,yaw=-35);a('bo_bar',8.05,-1.62);a('sofa2',8.0,1.72,yaw=D,t=NAVY)
c(1,4.0,0,'flush');c(1,7.8,0,'flush');c(1,2.0,1.3,'flush');a('prubber',1.40,2.05)
# galley: cabinets on the window side, an island table with stools
f=a('fridge',-2.12,-2.08);x=-1.35;ids=('kdraw','kdish','ksink','kdraw')
b=a('kbase',-1.37,-2.18);d=a('kdish',-.78,-2.16);s=a('ksink',-.04,-2.18);r=a('krange',.56,2.12,yaw=D);k=a('kdraw2',-.30,2.18,yaw=D);on(k,0,.92,0,'coffm');on(b,0,.92,0,'toast');h=a('dtable',-.85,0,yaw=90);[a('dchair',-.85+q*.72,z,yaw=W if q<0 else E) for q in(-1,1) for z in(-.5,.5)];on(h,0,.76,0,'mlemb');c(2,-.85,0,'flush');c(2,-.1,1.5,'flush');on(k,.3,.92,0,'spices')
# the owner's cabin
b=a('bo_bed',-8.75,-1.40);[on(a('ntable',x,-2.27,t=WHT),0,.50,0,i) for x,i in((-10.15,'books'),(-7.35,'candle'))];a('rugw2',-8.75,-.7);a('teddy',-10.35,1.95,yaw=130);a('ubench',-8.75,.02,t=NAVY);a('dresser',-8.3,2.20,yaw=D,t=WHT);w(3,3,-.6,1.45,'lh_shp');c(3,-8.6,0,'flush')
a('tub',-12.9,1.08,yaw=W);a('toilet',-12.05,1.74,yaw=D);v=a('psink',-11.75,.35);w(4,0,-11.75,1.55,'mirr');c(4,-12.2,1.0,'flush')
a('rackd',-13.12,-1.08,yaw=W);a('shoer',-11.75,-.24,yaw=D);a('mirf',-12.0,-1.98);c(5,-12.2,-1.0,'flush')
# below: hall, cabins, gym, engine room
H.y=V
c(6,-4.45,2.2,'flush');c(6,-4.45,-1.2,'flush');a('washer',-3.05,-3.22);a('dryer',-3.70,-3.22);w(6,0,-5.2,1.5,'lh_map');a('bench',-4.2,3.32,yaw=D)
b=a('bo_bed',-8.35,2.42,yaw=D);[a('ntable',x,3.30,yaw=D,t=WHT) for x in(-9.72,-6.98)];w(7,1,.6,1.4,'art1');c(7,-8.2,1.2,'flush');a('rugw1',-8.3,.75)
a('shower',-12.28,.58);a('toilet',-12.42,2.45,yaw=W);a('psink',-11.4,2.62,yaw=D);w(8,2,-11.4,1.55,'mirr');c(8,-11.7,1.5,'flush')
a('bunk',-9.42,-2.93,yaw=90);a('desk',-7.2,-.40,yaw=D,t=WHT);a('officec',-7.2,-1.0);a('rugr1',-8.0,-1.7);c(9,-8.2,-1.8,'flush');w(9,3,-1.2,1.4,'art0');a('beanb',-9.9,-.60,t=NAVY)
a('shower',-12.28,-2.38);a('toilet',-12.42,-.62,yaw=W);a('psink',-11.4,-.30,yaw=D);w(10,2,-11.4,1.55,'mirr');c(10,-11.7,-1.4,'flush')
a('gm_tmil',-1.5,-2.35);a('gym_ell',.15,-2.5);a('gym_sna',1.12,2.72,yaw=D);a('dumbb',1.6,-1.2);c(11,-.4,-1.6,'flush');c(11,-.4,1.6,'flush');a('prubber',-2.2,-.6)
for z in(-1.55,1.55):a('bo_eng',4.6,z,yaw=90,ab=False)
a('furn',8.68,-2.95);a('boilr',7.4,-3.15);a('wheat2',6.4,-3.18);w(12,3,1.0,1.45,'epanl');a('ptank',8.75,2.9);a('bo_fnd',7.0,3.30,yaw=D);c(12,3.6,0,'flush');c(12,7.2,0,'flush')
# upper deck: hall, bridge, lounge
H.y=U
c(13,-4.4,-1.6,'flush');c(13,-3.7,.9,'flush');w(13,0,-4.4,1.45,'lh_whl');a('pfern',-3.15,-1.85)
a('bo_hel',-9.72,0,yaw=W);[a('bo_chr',-8.55,z,yaw=E) for z in(-.55,.55)];a('bo_map',-8.6,-1.88);a('sofa2',-8.3,1.76,yaw=D,t=NAVY);w(14,3,.2,1.5,'lh_clk');c(14,-8.2,0,'flush')
a('bo_sof',-.75,-1.38);a('sofa2',2.2,1.76,yaw=D,t=CRM);t=a('coffee',2.2,.55);a('teddy',2.7,-1.75,yaw=-30);c(15,-.7,0,'flush');c(15,2.4,0,'flush');a('prubber',1.6,-1.9)
a('hottub',9.65,-2.25);a('bo_sun',9.6,2.15);t=a('odine',6.6,0,yaw=90);[a('ochair',6.6+q*.85,z,yaw=W if q<0 else E) for q in(-1,1) for z in(-.55,.55)];a('grill',5.05,-3.0);a('mlemt',5.0,2.95)
# main deck, outside
H.y=0
a('osofa3',12.4,-3.0);a('osofa',14.75,-1.2,yaw=E);t=a('ocoff',12.9,-1.45);a('bo_tnd',12.9,2.3,yaw=90);w(19,1,2.48,1.45,'bo_vst')
a('bo_sun',-15.1,0,yaw=W);w(16,0,-5.85,1.40,'lh_rng');a('lh_rop',-14.1,-1.95)
H.doors(('drgla',WHT),('drgla',WHT),('drwsix','#a8764c'))
W1='w_walnut'
H.floor(hall=W1,living=W1,galley='traver',main=['loop','#d8d0c0'],bath=['marbt',None],closet=['loop','#d8d0c0'],below=['loop','#b9b4a8'],two=['loop','#d8d0c0'],bath2=['marbt',None],three=['loop','#b9b4a8'],bath3=['marbt',None],gym=W1,mech='chkpl',landing=W1,bridge=W1,sky=W1,walk='cedar',walk2='cedar',fore='cedar',aft='cedar',sun='cedar')
P=H.paint
P('hall living galley main closet landing sky below two three','#f0ebdf');P('hall landing below',['w_walnut',None],(1,));P('living',['w_walnut',None],(1,));P('main',['w_walnut',None],(1,));P('two',['paint','#8fa3b4'],(2,));P('three',['paint','#2f4360'],(0,));P('bath bath2 bath3',['marbt',None]);P('gym','#dfe3e2');P('mech','#eceeed');P('bridge','#3a3f46');P('sky',['w_walnut',None],(1,));P('galley',['subway',None],(0,2))
H.ceil('hall living galley main bath closet below two bath2 three bath3 gym mech landing sky',['paint','#f8f6f0']);H.ceil('bridge',['paint','#4a4f56'])
H.S['ext.0']=['paint','#f6f5f0'];H.S['ext.1']=['paint','#22344f'];H.S['ext.2']=['paint','#eceae4'];H.S['ext.3']=['paint','#7a2f2a'];H.S['ext.4']=['paint','#f6f5f0']
H.save()
