"""Furnishes the underground house -> site/start_bunkr.json (things then settle onto whatever is under them)"""
from startlib import *
import bunkr
H=House('bunkr');a,on,w,c=H.a,H.on,H.w,H.c;m=lambda q:'='+q
WHT,BLK,GRN,TEA,RST='#efece4','#26272a','#5f7560','#1f5560','#a8552c'
# garden room on the lawn
a('rugj',-1.55,2.0,yaw=W);[a('lounge',x,z,yaw=y) for x,z,y in((-2.75,2.35,115),(-2.75,1.0,65))];t=a('cofw',-1.75,1.7);on(t,0,.40,.2,'booken',15);on(t,.05,.40,-.25,'mug')
[a(i,x,z) for i,x,z in(('prubber',-3.15,3.85),('polive',-3.0,-2.35),('pcact',1.55,3.95),('prubber',1.9,-2.55),('polive',3.05,-2.6))];a('bench',1.15,-2.72);a('pcact',.22,-2.7);c(0,-1.6,2.0,'linear');c(0,.6,-.8,'linear');a('umbst',-.55,4.1);a('dmat',-1.6,3.75)
H.y=bunkr.V
# stair lobby
a('hcons',-.70,-.9,yaw=W);on(len(H.L),-.35,.80,0,'mushl');on(len(H.L)-1,.3,.80,0,'bowl2');w(1,1,-.9,1.65,'mirw');a('rugg',.95,.3,yaw=W);c(1,.8,-2.2,'bk_sky');c(1,.8,.2,'bk_sky');c(1,.8,2.9,'bk_sky');a('prubber',-.45,-2.95);w(1,0,1.0,1.55,'bk_sc4');a('bench',1.35,-3.1);w(1,3,-3.0,1.55,'thermo')
# great room: a wall of screens, a place to sit, a long table
[w(2,1,z,1.62,'bk_sc1') for z in(-.4,2.15)];w(2,2,-4.05,1.62,'bk_sc3')
a('rugw',-6.35,2.25,t='#d8cfbd');a('sofac',-6.35,3.72,yaw=D);t=a('cofm',-6.35,2.15);on(t,.1,.46,.1,'booken',20);on(t,-.25,.46,-.1,'mug');[a('egg',x,.55,yaw=y) for x,y in((-7.3,20),(-5.35,-20))];a('arc',-8.55,3.75,yaw=W);a('prubber',-8.95,4.15);a('polive',-1.55,-.35)
a('bk_aqu',-1.95,4.28,yaw=D);t=a('farmt',-3.1,-1.55,yaw=0);[a('dinch',-3.1+x,-1.55+q*.78,yaw=D if q>0 else N) for x in(-.7,0,.7) for q in(-1,1)];on(t,0,.78,0,'bowl2');on(t,-.6,.78,.0,'candle');on(t,.6,.78,0,'candle')
b=a('credenza',-3.1,-3.10);on(b,-.8,.70,0,'mushl');on(b,.7,.70,0,'books');w(2,0,-3.1,1.72,'bk_sc2');a('booktall',-1.22,.75,yaw=E);a('piano',-9.05,-2.6,yaw=W) ;[c(2,x,z,'bk_sky') for x in(-7.6,-4.9) for z in(-1.4,2.0)];c(2,-3.1,-1.55,'cluster');c(2,-2.2,3.2,'globe')
# kitchen: counters on two sides, an island with stools
[a(i,-9.07,z,yaw=W,t=GRN) for i,z in(('kdraw2',-7.45),('kbase2',-5.63))];a('ksink',-9.07,-6.54,yaw=W,t=GRN);a('kdish',-9.05,-4.86,yaw=W,t=WHT);a('krange',-8.06,-8.06);w(3,0,-8.06,1.95,'khood');a('kdraw2',-7.2,-8.07,t=GRN);on(len(H.L),0,.92,0,'coffm');a('fridge',-6.28,-8.0);a('pantry',-5.37,-8.08,t=GRN);[w(3,1,z,1.95,'kup2',t=GRN) for z in(-7.45,-5.63)]
i_=a('island',-7.05,-5.75,yaw=W);[on(i_,q,.92,0,k) for q,k in((-.6,'bowl2'),(.55,'kc_brd'))];[a('barst',-6.35,z,yaw=E) for z in(-6.4,-5.75,-5.1)];c(3,-7.05,-5.75,'linear');c(3,-6.6,-7.0,'track');c(3,-8.0,-4.3,'globe')
# food store
[a('bk_fod',x,-8.12) for x in(-4.05,-2.62)];a('gm_frz',-2.32,-6.3,yaw=E);a('gm_wine',-3.18,-3.78,yaw=D);a('steelsh',-4.45,-4.35,yaw=W) ;a('ladder',-2.25,-5.05,yaw=E);c(4,-3.3,-6.0,'flush')
# vegetable room
[a('bk_gro',x,-8.08) for x in(-.95,.55)];[a('bk_gro',1.68,z,yaw=E) for z in(-7.05,-4.3)];a('bk_gro',-1.46,-6.95,yaw=W) ;t=a('wtab2',-1.35,-4.35,yaw=W);on(t,-.3,.80,0,'spray2');on(t,.2,.80,0,'lettu');c(5,.0,-5.9,'linear')
# air, water and power
a('bk_air',2.95,-8.05);a('bk_wat',4.62,-8.02);w(6,1,-7.0,1.25,'bk_bat');a('wheat1',2.55,-3.98,yaw=D);a('boilr',3.55,-4.0,yaw=D);w(6,3,-7.0,1.50,'epanl');a('msto2',5.2,-6.3);a('washer',5.33,-3.95,yaw=E);c(6,3.9,-6.9,'flush');c(6,3.9,-4.8,'flush')
# bathroom and closet
a('vanity',8.35,-8.02);w(7,0,8.35,1.75,'mirw') ;a('toilet',6.55,-8.02);a('tp',6.1,-8.15);a('tub',8.92,-6.56,yaw=E);a('shower',6.38,-6.28,yaw=W) ;a('bmat',8.1,-6.5,yaw=W);w(7,3,-7.4,1.25,'towbar');c(7,7.7,-7.0,'bk_sky')
[a('closet',x,-5.28) for x in(6.85,)];a('closet',9.08,-4.55,yaw=E);a('dresser',6.15,-4.4,yaw=W);a('stott',7.65,-4.5);c(8,7.6,-4.5,'globe')
# main bedroom
b=a('platf',6.35,.28,yaw=D);[(a('ntable',x,1.08,yaw=D),on(len(H.L),0,.52,0,i)) for x,i in((5.05,'mushl'),(7.65,'mushl'))];a('rugw',6.35,-1.0,t='#c9c2b4');w(9,3,-1.0,1.6,'bk_sc2');a('lounge',8.55,-2.65,yaw=-35);a('sidet',8.95,-1.85);a('dresser',5.6,-3.12);w(9,0,5.6,1.62,'mirw');w(9,1,-1.0,1.6,'bk_sc2');a('prubber',4.15,-2.95);c(9,6.35,-.9,'bk_sky');c(9,8.2,-2.2,'globe')
# water room
a('hottub',7.95,7.45);w(10,2,7.9,1.85,'bk_sc1');a('gym_sna',4.55,2.30);a('lounger',8.35,4.95);a('lounger',8.35,3.45);a('oside',8.85,4.2);w(10,3,4.2,1.6,'bk_sc1');[a(i,x,z) for i,x,z in(('prubber',4.25,8.1),('polive',9.0,2.0),('pcact',6.4,8.15))];a('towelr',9.0,5.9);a('gym_mas',5.35,7.0);[c(10,x,z,'bk_sky') for x,z in((6.5,3.4),(7.6,6.7))]
# gym
w(11,2,1.35,1.25,'gym_mir');a('gm_tmil',.05,6.0,yaw=D);a('gym_row',1.45,6.15);a('gm_dumb',2.95,8.3,yaw=D);a('gm_mat',2.35,7.0,t=TEA);a('gym_bal',-.45,8.15);w(11,0,2.4,1.6,'bk_sc4');c(11,.4,6.8,'track');c(11,2.6,6.6,'track')
# sleeping pods
a('bk_pod',-4.05,8.02,yaw=D);a('bk_pod',-1.61,7.44,yaw=E);w(12,0,-3.1,1.62,'bk_sc3');a('beanb',-4.55,5.32,yaw=20,t=RST);a('beanb',-3.55,5.45,yaw=-10,t=TEA);a('booklow',-2.0,4.94);on(len(H.L),0,.80,0,'globew');a('rugsun',-3.2,6.3);c(12,-3.1,6.1,'bk_sky')
# movie room
w(13,1,6.9,1.50,'pscreen');[a('bk_rec',-6.55,z,yaw=E) for z in(5.9,7.70)];w(13,1,5.45,1.2,'wspk') ;w(13,1,8.3,1.2,'wspk');c(13,-7.2,6.9,'projc',on=0);a('gm_popc',-8.85,5.15,yaw=60);c(13,-8.6,6.9,'flush');c(13,-6.0,6.9,'flush');a('rugsh',-7.9,6.9,yaw=W,t='#6a6f86')
# front step and back terrace
H.y=0
a('pcact',-.70,5.85);t=a('mbist',-2.3,-4.5);[a('foch',-2.3,-4.5+q*.72,yaw=D if q>0 else N) for q in(-1,)];a('polive',1.2,-5.2)
H.doors(('drgla',m(BLK)),('drgla',m(BLK)),('drfla',m('#d8d2c6')),only=(),skip=((2,3),(8,9),(1,2)))
H.floor(garden='concr',lobby='w_oak',great='w_oak',kitchen='stonef',store='concr',grow='hexa',mech='concr',bath='slate',closet='w_oak',main='w_oak',spa='slate',gym='rubber',kids='w_oak',cinema='loop',stoop='concr',patio='concr')
H.paint('lobby great main closet kids store mech',WHT);H.paint('kitchen','#dfe3da');H.paint('garden','#e6e2d8')
H.S['great.0']=['slatw',None];H.S['main.2']=['slatw',None];H.S['lobby.3']=['polconc',None];H.S['garden.0']=['polconc',None]
H.S.update({f'cinema.{i}':['paint','#3a2a34'] for i in range(4)});H.S['cinema.4']=['paint','#1f1b22'];H.S['cinema.5']=['loop','#4a3540']
H.S.update({f'{r}.{i}':['zellige',t] for r,t in(('spa','#5f8f92'),('bath','#dfe6e2')) for i in range(4)});H.S.update({f'grow.{i}':['square','#f1f1ec'] for i in range(4)});H.S['kitchen.1']=['stack','#e9e7df'];H.S['kitchen.0']=['stack','#e9e7df']
H.paint('gym','#cfd6d6');H.paint('gym',TEA,(0,));H.paint('kids','#e8c9a8',(2,));H.paint('mech','#d5d9d6')
H.S['ext.0']=['polconc','#cfcac0'];H.S['ext.1']=['concr','#b9b4aa'];H.S['ext.2']=['grass','#8fa468'];H.S['ext.3']=['concr','#8f8c86'];H.S['ext.4']=['paint','#26272a']
H.save()
