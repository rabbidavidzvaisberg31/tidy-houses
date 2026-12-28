"""Furnishes the glass and concrete house -> site/start_calco.json"""
from startlib import *
H=House('calco');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
last=lambda:len(H.L)
# entry hall
a('dmat',-.4,3.55);a('ys_scu',-1.15,.2,yaw=W);w(0,1,1.6,1.55,'art1');a('ys_plt',-1.0,-3.45);c(0,-.5,2.6,'ys_hal');c(0,-.6,-2.6,'cluster')
import random;rn=random.Random(4)
def full(n):   # books, bowls and boxes in the squares of a cube shelf, some left empty
    for j in range(4):
        for i in range(4):
            q=rn.choice(['booken','ency','books','books2','bowl','booken',None,'books2']);q and on(n,-.545+.363*i,.055+.362*j,.0,q)
def shelf_():
    for x in(-6.5,-4.95,-3.4):full(a('bookw',x,3.78,yaw=D))
# living room: a long curved sofa toward the fire and the sea
w(1,1,1.05,.95,'wfire');w(1,1,1.05,1.85,'tvart');a('ys_con',-7.72,2.95,yaw=W);a('rugb',-5.2,.9,yaw=90);a('ys_sof',-3.9,.9,yaw=E);a('ys_cof',-5.5,.9,yaw=90);on(last(),0,.45,0,'ys_orb') if 0 else None;a('ys_arm',-5.6,-1.35,yaw=-15);a('ys_arm',-4.2,-1.5 if 0 else -1.45,yaw=-20) if 0 else None;shelf_();a('ys_flo',-2.05,2.3,yaw=E);a('grandp',-3.0,-2.55 if 0 else -2.6,yaw=E) if 0 else None;a('ptree',-7.45,-3.45);a('ys_sf2',-3.2,-3.1,yaw=D+0) if 0 else a('ppalm',-2.45,-3.2);c(1,-5.2,.9,'ys_riv')
# kitchen: a wall of machines, a range under a hood that goes up through the ceiling, an island with the sink
a('ys_wal',7.67,-.42,yaw=E);a('krange',7.66,-2.42,yaw=E);w(2,3,-2.42,2.12,'hoodc');[a('kbase2',7.68,z,yaw=E) for z in(-3.33,)];a('ys_snk',5.75,-1.75,yaw=E)
t=a('ys_din',3.45,-1.7,yaw=90);[a('ys_dch',3.45+q*.86,-1.7+z,yaw=W if q<0 else E) for q in(-1,1) for z in(-.95,0,.95)];on(t,0,.755,0,'gr_app') if 0 else None;c(2,3.45,-1.7,'linear');c(2,6.6,-1.6,'track');a('ys_plt',2.15,.42)
# washroom, office, laundry
a('ys_toi',2.26,1.42);a('psink',2.66,2.75,yaw=E);w(3,3,2.75,1.55,'mirr');w(3,1,1.6,1.25,'towbar');c(3,2.26,2.4,'flush')
a('ys_dsk',4.3,2.55);a('officec',4.3,1.92 if 0 else 1.9);on(last()-1,.15,.76,0,'lap');a('booktall',5.42,2.0,yaw=E);a('booktall',5.42,2.92,yaw=E);a('teaks' if 0 else 'ys_arm',3.55,3.45 if 0 else 1.5,yaw=60) if 0 else None;c(4,4.3,2.5,'globe')
q=a('washer',6.06,3.62,yaw=W);a('dryer',6.06,2.98,yaw=W);on(q,0,.85,0,'deterg');w(5,1,1.75,1.55,'hooks');a('dmat',7.6,1.75,yaw=E);c(5,6.6,1.9,'flush')
# ---- upstairs
H.y=U
a('ys_orb',-1.05,.6);w(6,1,.6,1.5,'art0');a('ubench',-.3,3.55,yaw=D) ;c(6,-.5,2.6,'ys_hal');c(6,-.6,-2.9,'flush')
b=a('ys_bed',-6.85,-1.25,yaw=W);a('rugb',-5.6,-1.2,yaw=90);a('ys_arm',-2.45,-.3,yaw=-130);a('ys_flo',-1.95,-1.3 if 0 else .1,yaw=E) if 0 else None;a('ys_con',-4.6 if 0 else -4.6,.12,yaw=D);w(7,2,-4.6,1.5,'tvart');c(7,-4.6,-1.7,'globe')
[a('ys_war',-7.67,z,yaw=W) for z in(1.55,)];a('ys_war',-6.6,3.65,yaw=D) if 0 else None;a('dr_isl',-6.3,2.35,yaw=90);a('rackd',-5.8,3.72,yaw=D);a('mirf',-5.12,2.0,yaw=E);a('shoecb',-7.86,3.2,yaw=W);c(8,-6.4,2.2,'track')
a('ys_tub',-3.25,3.42);a('ys_van',-1.89,2.15,yaw=E);a('shower',-4.26,1.05,yaw=W);a('ys_toi',-4.42,2.35,yaw=W);a('bmat',-3.2,2.6);c(9,-3.2,2.2,'flush')
a('platf',6.85,-1.75 if 0 else -1.95,yaw=E);[a('cornt',7.7,z,yaw=E) for z in(-.78,-3.2)];[on(last()-k,0,.54,0,'tlamp') for k in(0,1)] if 0 else None;a('rugg',5.4,-1.95,yaw=90);a('desk',4.4,-.95,yaw=D) ;a('officec',4.4,-1.55);c(10,4.6,-2.2,'globe')
a('rackd',2.55 if 0 else 2.45,.62,yaw=D);c(11,2.45,.2,'flush');a('rackd',4.2,-.2);c(12,4.2,.2,'flush')
a('toilet',5.5,-.12,yaw=W);a('psink',5.38,.52,yaw=W);w(13,1,.52,1.55,'mirr');a('shower',7.46,.37,yaw=E);c(13,6.4,.2,'flush')
a('platf',6.85,2.35,yaw=E);a('cornt',7.7,3.55,yaw=E);a('rugg',5.3,2.4,yaw=90);a('teddy',2.3,3.3,yaw=150);full(a('bookw',2.45,1.24));a('beanb',3.6,3.35 if 0 else 3.3,yaw=170);c(18,4.6,2.5,'globe')
# ---- below: movie room with a wine wall, machine room
H.y=-2.7
w(19,0,4.6,1.45,'pscreen');[a('recln',x,-.6,yaw=D) for x in(3.4,4.6,5.8)];a('ys_sf2',4.6,1.0,yaw=D);a('rugb',4.6,-1.6);c(19,4.6,-1.2,'projc');a('ys_bar',3.2,3.0,yaw=D) if 0 else None;[a('mwine',1.82,z,yaw=W) for z in(1.6,2.35,3.1)];c(19,3.0,2.6,'track');c(19,6.5,-2.8,'flush');c(19,3.0,-3.0,'flush')
a('furn',-3.7,-2.55);a('wheat1',-2.7,-2.6);a('wsoft',-1.7,-2.6);a('elbat' if 0 else 'steelsh',1.2,-2.2,yaw=E);w(20,1,.1,1.45,'epanl');c(20,-1.4,-.9,'flush')
# ---- outdoors
H.y=0
a('dmat',-.4,4.55);a('ys_plt',5.0,5.4) ;a('obench' if 0 else 'ubench',3.4,4.55) if 0 else None
a('ys_osf',-5.9 if 0 else -6.3,-5.95,yaw=D);a('ys_sid',-4.4,-6.6);[a('slounge',x,-7.4,yaw=D) for x in(1.4,2.7,-1.2)];a('ovalt',5.9,-6.6) if 0 else a('grill',7.3,-4.75)
H.y=U
[a('ys_sun',x,-5.05 if 0 else -4.95,yaw=90) for x in(-6.6 if 0 else -.9,)];a('bistro',4.6,-5.2) if 0 else a('ys_osf',-6.6,-5.0,yaw=D) if 0 else None;a('cordc',6.4,-5.0,yaw=D+20);a('cordc',7.4,-5.05,yaw=D-20) if 0 else None;a('ys_plt',7.75,-4.7);H.y=0
H.doors(('drfla','#8a5a3a'),('drysg',None),('drfla','#f4f3ef'),extra={k:('drfla','#f4f3ef') for k in((18,13),(18,12),(19,20),(6,18))})
H.floor(**{k:['concr','#e9e7e2'] for k in('hall','living','kitchen','porch','terrace','stoop')},wc='marbt',office='w_oak',mud=['concr','#e9e7e2'],landing='w_oak',main='w_oak',closet1='w_oak',mbath='marbt',two='w_oak',closet2='w_oak',closet3='w_oak',bathu='marbt',three='w_oak',balc='w_bamboo',base=['loop','#7c8085'],mech='concr')
P=lambda r,t:H.paint(r,['paint',t])
P('hall living kitchen office landing main closet1 two closet2 closet3 three mud','#f4f3ef');H.paint('wc mbath bathu',['marbt','#f2f2f0']);P('base','#33383d')
H.ceil('hall living kitchen office wc mud landing main closet1 mbath two closet2 closet3 bathu three base',['paint','#f7f6f3'])
H.S['ext.0']=['concr','#eceae5'];H.S['ext.1']=['cedar',None];H.S['ext.2']=['paint','#c9c8c4'];H.S['ext.3']=['concr','#c8c6c0'];H.S['ext.4']=['concr','#f1efea']
H.save()
