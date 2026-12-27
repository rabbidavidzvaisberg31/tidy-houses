"""Furnishes the stilt house -> site/start_palaf.json (things then settle onto whatever is under them)"""
from startlib import *
import palaf
H=House('palaf');a,on,w,c=H.a,H.on,H.w,H.c;U=palaf.U;L=H.L
last=lambda:L[-1][0]
SE,OC,WN,MO,CR='#3f6f78','#c98a3a','#8a3a40','#5f7455','#efe9dc'
# 0 hall 1 living 2 kitchen 3 stairs 4 bath 5 mech 6 landing 7 main 8 bay 9 two 10 closet 11 bathu 12 net 13 stoop 14 deck 15 side 16 perch
w(0,0,3.75,1.62,'pl_oil');w(0,1,1.55,1.5,'mirg');a('bench',4.45,1.62 if 0 else 3.55,yaw=E);a('rugrb',2.75,2.65);c(0,2.8,2.4,'missc' if 0 else 'ironl')
s=a('sofa' if 0 else 'medso',-1.75,3.62,yaw=D,t='#c9b48a');a('lh_rok',-3.95,1.25,yaw=60);a('morrr' if 0 else 'cg_arm' if 0 else 'frcar',-3.85,2.75,yaw=110);t=a('coffee' if 0 else 'mdoorc',-1.85,2.35);on(t,-.3,.46,0,'books2');on(t,.3,.46,0,'mjug' if 0 else 'cg_mug');a('rugrr',-1.9,2.2);a('lh_stv',-4.05,.68 if 0 else .62,yaw=W);b=a('booktall',.62,3.95 if 0 else .72,yaw=E);L.pop();b=a('booktall',.95,2.75 if 0 else 1.1,yaw=E);[on(b,0,y,0,i) for y,i in((.42,'books'),(.80,'books2'),(1.18,'booken'),(1.56,'books'))];w(1,3,2.25,1.55,'pl_shi');a('pl_wol',-4.15,3.75);t=a('sidet' if 0 else 'mednt',.80,3.70,yaw=E);on(t,0,.69,0,'pl_acc');c(1,-1.8,2.0,'ironc')
a('pl_stv',-3.05,-4.72);a('ri_bs1',-4.36,-3.0 if 0 else -3.35,yaw=W) if 0 else None;a('ct_sink',-.25,-4.85);a('ct_base',-1.0,-4.85);a('ct_drw',.42,-4.85);a('ct_base',.84 if 0 else .87,-3.95,yaw=E);a('fridge',.75,-3.05,yaw=E) ;on([r[0] for r in L if r[1]=='ct_base'][1],0,.9,0,'mmoka');on([r[0] for r in L if r[1]=='ct_base'][0],0,.9,0,'kc_brd');t=a('dtable' if 0 else 'refec',-2.05,-1.85);[a('lh_chr' if 0 else 'mladd',x,z,yaw=y) for x,z,y in((-2.7,-2.55,N),(-1.4,-2.55,N),(-2.7,-1.15,D),(-1.4,-1.15,D))];on(t,0,.77,0,'pl_pot');on(t,.65,.77,.0,'cg_mug');a('pl_ben',.88 if 0 else .90,-1.45 if 0 else -1.62,yaw=E) if 0 else None;a('pl_ben',-3.6,-.30,yaw=D) ;a('pl_cid',.72,-.52);c(2,-2.05,-1.85,'ct_enam');c(2,-.4,-4.0,'ct_enam')
w(3,1,-.35,1.55,'a_wheat');c(3,2.5,-.6,'ironl');a('rubpl' if 0 else 'pmonst',1.75,-.15 if 0 else .25)
a('ct_shwr',4.25,-2.62);a('toilet',3.25,-3.12,yaw=D) if 0 else a('toilet',3.35,-3.15);L[-1][4]=0;a('psink',1.62,-3.20 if 0 else -2.95,yaw=W);w(4,1,-2.95,1.55,'mtmir');c(4,2.9,-2.8,'flush')
a('boilr',4.12,-4.40 if 0 else -4.78);a('washer',1.72 if 0 else 2.55,-4.82);a('dryer',3.20,-4.82);w(5,1,-4.95 if 0 else -4.95,1.35,'epanl');c(5,3.0,-4.4,'flush')
H.y=U
a('ch_chs' if 0 else 'banco',1.65,.35 if 0 else -.35,yaw=W);w(6,1,-.35 if 0 else 1.25 if 0 else -.35,1.62,'cf_pls');c(6,2.5,-.2,'ironl');a('rugj' if 0 else 'rugrb',2.5,.35)
b=a('cf_bed',-1.75,1.25 if 0 else 3.05,yaw=D,t='#5f8a94');[a('mednt',x,3.92,yaw=D) for x in(-2.98,-.52)];[on(r,0,.69,0,'mistl') for r in(last()-1,last())];a('marmo',-3.95 if 0 else -4.35,2.25,yaw=W);a('lh_rok',.45,.95,yaw=-60) if 0 else a('lh_rok',.35,3.35 if 0 else 2.75,yaw=-110);a('ruglr',-1.75,1.9);a('blkt' if 0 else 'pl_wol',-4.2,3.75);c(7,-1.75,2.0,'ironc')
t=a('desk',3.0,3.72,yaw=D) if 0 else None;a('wrock',3.75,3.0,yaw=200);a('wrock',2.25,3.05,yaw=160);t=a('mednt',3.0,3.62 if 0 else 3.55,yaw=D);on(t,0,.69,0,'brspy' if 0 else 'books2');a('rugrb',3.0,2.7);c(8,3.0,2.9,'ironl')
b=a('cf_bd2',-3.75,-4.0,t='#c98a3a');a('cf_bd2',.35 if 0 else .30,-4.0,t='#c98a3a') if 0 else None;a('mednt',-2.85,-4.85);on(last(),0,.69,0,'mistl');a('desk',.72,-4.05,yaw=E);a('mladd',.02,-4.05,yaw=W);a('marmo',-1.35 if 0 else -.45,-2.32 if 0 else -2.30,yaw=D);a('rugrb',-1.75,-3.55);w(9,1,-2.45 if 0 else -2.4,1.55,'a_iris8');c(9,-1.8,-3.5,'ironl')
a('rail',-3.55,-1.25 if 0 else -1.42);a('hamper',-2.05,-1.35);a('hatbx',-4.35,-.35);c(10,-3.2,-.8,'flush')
a('tub',-.55,-.62 if 0 else -1.28);a('toilet',.80,-1.38 if 0 else -.42 if 0 else -1.42);a('psink',-1.05,-.32,yaw=D);w(11,2,-1.05,1.55,'mtmir');c(11,-.2,-.9,'flush')
a('st_lom',3.35,-4.15,yaw=180);a('lh_rok',2.05,-4.55,yaw=30);a('pl_wol',4.25,-2.75);a('basket',2.35 if 0 else 4.25,-4.75);b=a('booktall',3.1,-2.35 if 0 else -2.40,yaw=D);[on(b,0,y,0,i) for y,i in((.42,'books'),(1.18,'books2'))];w(12,1,-4.2,1.55,'cf_hat');a('rugrr',2.95,-3.5);c(12,3.0,-3.6,'ironc')
H.y=0
a('dmat',2.65,4.75);a('mtben' if 0 else 'fern' if 0 else 'pfern',3.55,4.75) if 0 else None
a('pl_ben' if 0 else 'pnben',-1.0 if 0 else .9,-5.75);a('lh_rok',-3.9 if 0 else -4.35,-6.4,yaw=170 if 0 else 30);t=a('mbist',2.9,-7.2);a('mladd',2.15,-7.2,yaw=W);a('mladd',3.65,-7.2,yaw=E);on(t,0,.75,0,'cg_mug');a('mherb',4.35,-5.8);a('firwd',-5.55,-3.6,yaw=W);a('mherb',-5.7,-7.9)
H.y=U;a('mherb',-2.85,-6.1);a('wrock',-.75,-5.95,yaw=190);H.y=0
H.doors(('drwtwo','#b0563c'),('drwtwo','#b0563c'),('drwfou','#c9a274'))
H.floor(hall='w_floor0',living='w_floor0',kitchen='w_floor0',stairs='w_floor0',bath='hexa',mech='hexa',landing='w_floor0',main='w_floor0',bay='w_floor0',two='w_floor0',closet='w_floor0',bathu='hexa',net='w_floor0',stoop='silverd',deck='silverd',side='silverd',perch='silverd')
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('hall stairs landing',['shiplap','#e6d3b0']);P('living',['shiplap','#d9bd8a']);P('kitchen',['shiplap','#efe2c4']);P('bath',['shiplap','#a9c4c4']);P('mech','#e9e4d8');P('main',['shiplap','#8fb0b2']);P('bay',['shiplap','#e9d9b4']);P('two',['shiplap','#c4cfa8']);P('bathu',['shiplap','#e6d3b0']);P('net',['shiplap','#d8a98a']);P('closet',['shiplap','#e6d3b0'])
H.ceil('hall living kitchen stairs landing main bay two net',['shiplap','#e9dcc0'])
H.S['ext.0']=['shakes','#c98f3c'];H.S['ext.1']=['fscale','#3f7f86'];H.S['ext.2']=['tinrf','#8a3a34'];H.S['ext.3']=['shakes','#c98f3c'];H.S['ext.4']=['paint','#d9b25a']
H.save()
