"""Furnishes the Jerusalem courtyard house -> site/start_jer.json (things then settle onto whatever is under them)"""
from startlib import *
import jer
H=House('jer');a,on,w,c=H.a,H.on,H.w,H.c;U=jer.U
RED,BLU,GRN,OCH,PLU,SND='#8f3427','#2f4f86','#3f6b4c','#b98a3a','#6b4a78','#d8c7a6'
# 0 entry 1 kitchen 2 study 3 dining 4 wash 5 mech 6 salon 7 guest 8 hall 9 main 10 closet 11 bath 12 two 13 three 14 upper 15 court 16 terrace 17 gallery 18 stoop
# entry
c(0,0,5.3,'je_iro');a('je_run',0,5.35);t=a('je_sid',-.88,4.25);on(t,0,.51,0,'je_gls');w(0,3,6.35,1.55,'je_mir');a('je_sto',.92,6.55,t='#4f86a6');a('oljar',-.88,6.62)
# kitchen: sink under the window, range on the left, table in the middle
a('je_snk',-3.80,6.68,yaw=D);b1=a('je_bs1',-2.80,6.68,yaw=D);b2=a('je_bs2',-4.80,6.68,yaw=D);on(b1,.08,.89,0,'je_oil',yaw=0);on(b2,.0,.89,.02,'je_olw');a('mrang',-5.92,5.75,yaw=W);b3=a('je_bs1',-5.98,4.75,yaw=W);on(b3,0,.89,0,'mmoka');a('ri_fri',-2.98,4.0);w(1,0,-3.98,1.45,'je_upr') if 0 else w(1,1,4.75,1.62,'je_upr')
t=a('mbist',-3.95,5.15);[a('je_cha',x,z,yaw=y,t='#4f86a6') for x,z,y in((-3.95,4.55,N),(-4.55,5.20,W),(-3.35,5.20,E))];on(t,0,.75,0,'je_brd',yaw=15);a('je_spk',-1.72,4.05,yaw=E);c(1,-3.8,5.3,'ironl')
# study
d=a('mdeskv',5.93,5.45,yaw=E);a('je_cha',5.25,5.45,yaw=W,t='#c89a64');w(2,2,2.05,1.04,'je_nic');b=a('booktall',5.2,3.78);[on(b,0,y,0,i) for y,i in((.42,'books'),(.80,'books2'),(1.18,'booken'),(1.56,'books'))];a('je_dv2',2.35,4.08,t=GRN);t=a('je_sid',2.35,5.55);on(t,0,.51,0,'books2');a('je_rg2',3.85,5.35,yaw=W);a('je_pom',5.85,6.55);c(2,3.8,5.3,'je_iro');w(2,3,5.45,1.62,'a_wheat')
# dining: the long table under the two vaults
t=a('je_tbl',-4.72,.35,yaw=W);[a('je_cha',-4.72+q*.72,z,yaw=W if q<0 else E,t='#5f8a62') for z in(-.35,.35,1.05) for q in(-1,1)];on(t,-.45,.77,0,'je_pot');on(t,.45,.77,0,'oliveo' if 0 else 'je_brd');b=a('je_inc',-6.0,.35,yaw=W);on(b,-.25,.93,0,'je_gls');on(b,.32,.93,0,'booken') ;w(3,1,.35,1.62,'je_pla');c(3,-4.72,.35,'je_lmp');a('je_rug',-4.72,.35);w(3,3,.42,1.55,'je_til');a('oljar',-3.42,-2.25);a('ri_jar',-6.0,3.05)
# laundry and washroom
a('washer',5.92,-1.05,yaw=E);a('dryer',5.92,-1.75,yaw=E);a('toilet',4.75,-2.32);a('psink',3.75,-.86,yaw=D);w(4,2,3.75,1.55,'mtmir');a('hamper',5.95,-2.38);c(4,4.65,-1.6,'flush')
# furnace room
a('boilr',5.80,.05);a('wheat2',4.85,.0);w(5,3,1.45,1.35,'epanl');a('broom',6.05,2.9,yaw=E);a('ladder' if 0 else 'basket',5.75,2.95);b=a('shelfw' if 0 else 'je_sto',3.45,.05,t='#c89a64');c(5,4.7,1.5,'flush')
# vaulted salon: low divans round three walls, coffee on a copper tray, a game waiting
a('je_div',-4.35,-7.14,t=BLU);a('je_div',-5.85,-5.35,yaw=W,t=BLU);a('je_dv2',-2.62,-7.14,t=BLU);t=a('je_cof',-4.25,-5.35);a('je_rug',-4.05,-5.45,yaw=W);[a('ri_puf',x,z) for x,z in((-3.35,-4.75),(-3.15,-5.75))]
t=a('je_sid',-1.02,-4.65);on(t,0,.51,0,'je_bkg');[a('je_sto',x,-4.65,t='#c89a64') for x in(-1.52,-.52)];b=a('je_inc',.35,-7.32);on(b,-.3,.93,0,'je_pot');on(b,.35,.93,0,'candle');w(6,0,.92 if 0 else 1.0,1.0,'je_nic') if 0 else w(6,3,-6.65,1.03,'je_nic');a('je_htr',.95,-3.45,t='#3f6b5a');w(6,1,-5.35,1.55,'je_til');w(6,2,-2.75,1.50,'je_pla');c(6,-4.35,-5.3,'ri_lan');c(6,-.45,-5.2,'je_lmp');a('je_cat',-3.0,-3.35,t='#4f86a6');a('ri_jar',1.12,-7.22) if 0 else a('oljar',-5.95,-3.25)
# guest room
a('je_bed',4.05,-6.52,t=GRN);[a('je_nst',4.05+q*1.18,-7.34) for q in(-1,1)];on(len(H.L),0,.59,0,'candle');on(len(H.L)-2,0,.59,0,'booken');a('je_rg2',4.05,-4.65,yaw=W);a('je_war',5.98,-4.35,yaw=E);a('je_cha',2.05,-3.3,yaw=E if 0 else W,t='#c89a64');w(7,2,3.8,1.55,'a_iris8');a('je_sid',2.05,-6.6);on(len(H.L),0,.51,0,'je_gls');c(7,3.95,-5.1,'je_iro')
# upstairs
H.y=U
[a('je_run',x,-3.52,yaw=W) for x in(-3.6,.35,4.0)];[c(8,x,-3.52,'je_iro') for x in(-4.2,0,4.2)];t=a('je_inc',-.55,-3.88);on(t,0,.93,0,'je_pot');w(8,1,-3.52,1.55,'je_mir');a('je_cha',-2.15,-3.12,yaw=D,t='#4f86a6');w(8,3,-3.52,1.55,'je_pla');a('je_ger',2.15,-3.05) if 0 else a('ri_jar',2.15,-3.08)
a('je_bed',-4.25,-6.52,t=RED);[a('je_nst',-4.25+q*1.18,-7.34) for q in(-1,1)];on(len(H.L),0,.59,0,'ri_tbl');on(len(H.L)-2,0,.59,0,'ri_tbl');a('je_rug',-4.25,-5.35,yaw=W);b=a('je_inc',-6.0,-5.3,yaw=W);on(b,-.2,.93,0,'jewel');w(9,1,-5.3,1.60,'je_mir');a('je_sto',-2.55,-6.6,t='#c89a64');c(9,-4.25,-5.7,'je_lmp')
a('je_war',-1.28,-7.28);a('rail',-.80,-5.9,yaw=E);a('hatbx',-1.7,-6.45) if 0 else None;a('je_sto',-1.75,-4.62,t='#5f8a62');c(10,-1.3,-5.8,'flush')
a('tub',.72,-7.15);a('toilet',-.05,-5.55,yaw=W);a('mbasn',1.50,-5.85,yaw=E);w(11,3,-5.85,1.55,'mtmir');a('bmat',.72,-6.25);a('oljas',1.52,-6.75) if 0 else None;c(11,.7,-5.5,'je_iro')
a('je_bd2',2.75,-6.52,t=OCH);a('je_bd2',5.45,-6.52,t=OCH);t=a('je_nst',4.10,-7.34);on(t,0,.59,0,'ri_tbl');a('je_rg2',4.10,-5.65);a('je_war',5.98,-4.95 if 0 else -4.98,yaw=E) if 0 else a('je_inc',5.15,-4.62,yaw=D);on(len(H.L),0,.93,0,'je_olw' if 0 else 'books2');w(12,2,5.15,1.60,'je_mir');c(12,4.1,-5.8,'je_iro')
a('je_bd2',-5.20,.95,yaw=W,t=PLU);a('je_nst',-6.02,-.05,yaw=W);on(len(H.L),0,.59,0,'candle');d=a('desk',-3.45,.35,yaw=E);on(d,.1,.76,.05,'books2');a('je_cha',-4.02,.35,yaw=W,t='#5f8a62');a('je_war',-5.95,2.55,yaw=W);a('je_rug',-4.62,-1.45 if 0 else -1.25);w(13,1,.95,1.62,'je_til');a('je_cat',-3.55,2.85,t='#8f3427');c(13,-4.65,-1.1,'je_iro');c(13,-4.65,1.95,'je_iro')
# upper salon: a seat in the window box, divans, music
a('je_div',-4.75,6.48,yaw=D,t=GRN);a('je_dv2',-1.70,6.50,yaw=D,t=GRN);a('je_div',1.35,6.48,yaw=D,t=GRN);a('je_rg2',-1.70,5.05,yaw=W);t=a('je_cof',-1.70,5.10);[a('ri_puf',x,z) for x,z in((-2.65,5.0),(-.75,5.0))];a('ri_lut',-3.05,3.95);b=a('booktall',-5.95,5.2,yaw=W);[on(b,0,y,0,i) for y,i in((.42,'books'),(.80,'books2'),(1.18,'booken'),(1.56,'books'))];b=a('je_inc',-.15,3.92);on(b,0,.93,0,'je_gls');w(14,0,-3.95 if 0 else -3.05,1.55,'je_pla');t=a('je_sid',2.45,4.15);on(t,0,.51,0,'je_bkg');[c(14,x,5.3,'je_iro') for x in(-4.8,1.4)];c(14,-1.7,5.3,'je_lmp')
# terrace: lemon and pomegranate, a long table in the evening air, washing, warm water from the sun
t=a('ri_btb',4.75,4.15);[a('ri_bch',4.75+q*.72,4.15,yaw=W if q<0 else E) for q in(-1,1)];on(t,0,.75,0,'je_brd');a('je_pom',5.85,6.5);a('tlemo',4.00,2.75);a('je_div',4.7,6.45 if 0 else 1.95,yaw=N,t=BLU) if 0 else a('banco',5.95,2.75,yaw=E);a('je_ger',3.45,1.0,yaw=W);a('je_ger',5.95,4.95,yaw=E) if 0 else None;a('je_lin',5.70,.55,yaw=E);a('je_sol',5.45,-1.60,yaw=W) if 0 else None
# gallery
[a('je_ger',x,-1.72) for x in(-1.6,.6)];a('je_sto',-2.55,-2.35,t='#4f86a6')
H.y=0
# the court
a('ri_olv',-2.35,2.75);a('je_pom',-2.40,-.85) ;t=a('ri_btb',.40,1.55);[a('ri_bch',x,z,yaw=y) for x,z,y in((-.30,1.55,W),(1.10,1.55,E))];on(t,0,.75,0,'je_oil');a('je_ger',1.30,3.10,yaw=D);a('je_ger',-1.5,3.12,yaw=D) if 0 else None;a('je_sto',-2.2,-2.3,t='#c89a64');a('ri_jar',.85,-2.35)
# front step
[a('ri_jar',q*1.33,7.92) for q in()];a('dmat',0,7.55)
H.doors(('drwnin','#3f7f86'),('drwtwo','#3f7f86'),('drwtwo','#7a5236'),skip=((0,15),(6,15)))
for r in 'entry court stoop gallery terrace'.split():H.S[r+'.5']=['jersl',None]
H.floor(kitchen='encst',study='encst',dining='encst',wash='limest',mech='concr',salon='jersl',guest='encst',hall='encst',main='encst',closet='encst',bath='limest',two='encst',three='encst',upper='encst')
P=H.paint;V=lambda q:['plast',q]
P('entry',['jersb',None]);P('salon',V('#f6ead2'));P('kitchen',V('#cfe0dc'));P('study',V('#e6d3a8'));P('dining',V('#f1dcc0'));P('wash bath',['limest','#f5ead6']);P('mech','#e9e4d8');P('guest',V('#cfdcc8'));P('hall closet',V('#f6efe0'));P('main',V('#ecc9b0'));P('two',V('#f0dcae'));P('three',V('#cdd0de'));P('upper',V('#d6e2d2'))
H.ceil('entry kitchen study dining wash mech salon guest hall main closet bath two three upper',V('#fbf6ea'))
H.S['ext.0']=['jersb',None];H.S['ext.1']=['jersb',None];H.S['ext.2']=['jersl','#efe6d2'];H.S['ext.3']=['jersb','#e6dcc8'];H.S['ext.4']=['paint','#3f7f86']
H.save()
