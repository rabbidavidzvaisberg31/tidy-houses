"""Furnishes the split-level of 1958 -> site/start_splt.json (things then settle onto whatever is under them)"""
from startlib import *
import splt
H=House('splt');a,on,w,c=H.a,H.on,H.w,H.c;L_,U=splt.L_,splt.U
PNK,TQ,YEL,COR,CRM,GRN='#e8a8ac','#7fbab4','#ecd08a','#d98a72','#f2ead8','#a9b98a'
# living room: the picture window in front, the television opposite the sofa under plastic
a('sl_pld',-2.75,2.95,yaw=90);a('dmat',-1.5,3.45);s=a('sl_sof',-5.7,3.05,yaw=D);t=a('dcoff',-5.7,1.95,yaw=D);on(t,-.3,.40,0,'booken');on(t,.25,.40,0,'bowl2');q=a('dside',-4.25,3.25);on(q,0,.50,0,'dtlam');q=a('dside',-7.15,3.25);on(q,0,.50,0,'dtlam')
v=a('sl_tv',-4.40,-.85);a('dlnch',-7.35,1.35,yaw=60,t=TQ);a('sl_trs',-7.75,-.35,yaw=W);a('dhifi',-2.95,-.90) ;on(len(H.L),.2,.77,0,'sl_tlm');a('rugsh',-5.6,1.2,t='#b9c8b4');w(0,3,2.5,1.62,'drays');w(0,0,-3.6,1.65,'dclok');c(0,-1.5,1.2,'flush');a('dcone',-3.35,3.45);c(0,-5.6,.9,'flush')
# kitchen: yellow steel, copper trim
x=-3.70;b=a('sl_bas',-3.66,-3.87);k=a('sl_snk',-2.10,-3.87);b2=a('sl_bas',-2.89,-3.87);b3=a('sl_bas',-1.31,-3.87);r=a('sl_ckt',-.55,-3.87);o=a('sl_ovn',-.42,-2.95,yaw=E);f=a('dfrid',-.46,-2.15,yaw=E,t=YEL);w(1,0,-3.45,1.75,'sl_upr');w(1,0,-.55,1.70,'sl_hod')
on(b,0,.91,.02,'toast');on(b2,0,.91,.02,'coffm');on(b3,0,.91,.02,'mlemb');c(1,-2.2,-2.5,'flush');w(1,3,-1.62,1.5,'telcl')
# dining room
t=a('sl_din',-6.15,-2.75);[a('sl_chr',x,z,yaw=y) for x,z,y in((-6.45,-3.38,N),(-5.85,-3.38,N),(-6.45,-2.12,D),(-5.85,-2.12,D))];on(t,.32,.76,.0,'bowl2');q=a('dcred',-7.88,-2.70,yaw=W);[on(q,x_,.71,0,i) for x_,i in((-.55,'sl_rec'),(.5,'dtlam'))];c(2,-6.15,-2.75,'dpend');w(2,3,-2.30,1.6,'paint1')
# the stairwell
c(3,1.0,0,'globe')
H.y=L_
# lower hall
c(4,3.0,.0,'flush');w(4,3,-.55,1.4,'mirr')
# family room: bar, train, games, slides
a('sl_bar',1.35,-3.75);a('sl_trn',6.55,-1.85);s=a('sofa2',4.75,-4.05,t=GRN);a('sl_bwl',7.35,-4.25,yaw=-35);w(5,0,1.3,1.5,'dartb');a('sl_scn',.95,-1.85,yaw=125);a('sl_prj',3.85,-2.75,yaw=-80);c(5,1.4,-2.7,'flush');c(5,4.2,-2.9,'flush');c(5,6.5,-2.9,'flush');a('ottoman',4.75,-3.05)
# furnace and laundry
a('furn',.52,4.05,yaw=D);a('wheat2',.42,2.95,yaw=W);q=a('washer',1.75,4.12,yaw=D);a('dryer',2.40,4.12,yaw=D);a('ironb',2.65,2.75,yaw=20);a('hamper',3.55,4.15,yaw=D);w(6,1,1.8,1.5,'epanl');c(6,2.0,2.8,'flush');a('lbask',3.05,3.95);a('steelsh',.95,1.48)
# garage
a('drgas',5.85,4.5,yaw=D,wl=2,t='#efe6d6');a('car_classic',5.85,1.72,t=TQ);w(7,0,6.6,1.45,'dartb');H.L.pop();c(7,5.85,1.2,'flush')
H.y=U
# upstairs hall
a('hcons',3.45,-.93);H.L.pop();c(8,3.4,0,'flush');w(8,0,3.45,1.5,'mirr')
# main bedroom
a('dbedd',1.55,2.86,yaw=W);H.L[-1][3][0]=1.20;a('ddres',2.98,4.24,yaw=D);q=len(H.L);on(q,-.45,.81,0,'dtlam');on(q,.4,.81,0,'jewel');w(9,3,2.75,1.5,'mirr');a('sl_dry',3.72,2.55,yaw=E);a('vstool',3.10,2.40);c(9,2.1,2.9,'flush')
# second bedroom
a('bedt',5.15,3.35,t='#7fa0b4');a('bedt',6.95,3.35,t='#7fa0b4') ;H.L[-1][4]=math.pi;H.L[-2][4]=math.pi
for k in(-1,-2):H.L[k][5]=[0,1,0,0]
q=a('dnigh',6.05,4.22,yaw=D);on(q,0,.54,0,'dtlam');a('dtall',7.42,1.80,yaw=E);w(10,1,2.8,1.5,'art0');a('rugr1',6.0,1.95);c(10,5.9,2.6,'flush')
# third bedroom
a('bedt',7.0,-3.42,t=PNK);q=a('dnigh',6.05,-4.33);on(q,0,.54,0,'sl_rec');q=a('ddesk',4.55,-4.18);on(q,.3,.76,0,'dlamp');a('ddinc',4.55,-3.62,yaw=D);a('pouf',5.7,-2.0,t=PNK);w(11,2,6.3,1.5,'art1');c(11,5.8,-2.9,'flush');a('rugr1',5.6,-2.75,t='#e8c4c4');a('dtall',7.42,-1.75,yaw=E)
# the pink bathroom
a('sl_tub',.95,-4.15);v=a('sl_van',1.45,-1.55,yaw=D);w(12,2,1.45,1.5,'mirw');a('sv_toi',3.35,-3.45,yaw=E,t='#f0b4b8');a('bmat',1.0,-3.35,t=PNK);c(12,1.9,-2.8,'flush');a('hamper',3.45,-2.35,yaw=E,t=PNK);a('scale',2.55,-1.65);w(12,1,-2.7,1.35,'towbar')
# walk-in closet
a('rackd',6.2,-.78);a('rackd',7.35,.35,yaw=E);a('shoer',6.4,.90,yaw=D);c(13,6.4,0,'flush')
# outside
H.y=0
a('pfern',-2.68,4.55)
H.y=L_
a('grill',1.15,-7.75);t=a('picnic',4.6,-6.6);on(t,0,.76,0,'mlemb');a('dlawn',2.0,-5.9,yaw=60,t=TQ);a('dlawn',2.0,-7.0,yaw=110,t=YEL);a('dlawn',6.9,-5.6,yaw=-70,t=COR);a('cooler',6.75,-7.6)
H.doors(('drwsix',TQ),('drgla','#e9e4d8'),('drwsix','#e8dcc4'),skip=((7,16),))
OK=['w_oak',None]
H.floor(living='w_oak',kitchen=['check',None],dining='w_oak',stairs=['loop','#8f9a80'],lower=['check',None],rec=['check','#b9a48c'],mech='concr',garage='concr',landing=['loop','#b9b094'],main=['loop','#c7b4a0'],two=['loop','#a9b4b8'],three=['loop','#d9b8b4'],bath=['hexa',None],closet=['loop','#b9b094'],stoop='concr',patio='flagt',apron=['concr','#e4e0d8'])
P=H.paint
P('living dining','#dfe3cf');P('stairs landing lower','#ece4cc');P('kitchen','#f3e6bc');P('rec',['hpine',None]);P('mech garage','#e6e4dc');P('main','#cfdcd4');P('two','#b8cdd6');P('three closet','#f0d6d2');P('bath',['subway','#f0b4b8'])
H.ceil('living kitchen dining stairs lower rec mech garage landing main two three bath closet',['paint','#f8f5ec'])
H.S['ext.0']=['clap','#ecdcb4'];H.S['ext.1']=['brick',None];H.S['ext.2']=['rslate','#8a877f'];H.S['ext.3']=['brick',None];H.S['ext.4']=['paint','#f6f2e6']
H.save()
