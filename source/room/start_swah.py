"""Furnishes the Swahili town house -> site/start_swah.json (things then settle onto whatever is under them)"""
from startlib import *
import swah
H=House('swah');a,on,w,c=H.a,H.on,H.w,H.c;U=swah.U;L=H.L
IN_,MD,TQ,CR='#2f4a7c','#8a2f30','#2f6f73','#efe9dc'
# 0 entry 1 kitchen 2 sitting 3 hall 4 mech 5 bath 6 long 7 main 8 closet 9 bathm 10 landing 11 gallery 12 two 13 bathu 14 three 15 study 16 court 17 terrace 18 porch
# entry: a bench, a lantern, the plates
c(0,0,6.1,'sw_lan');a('sw_chs',-.85,4.98) if 0 else None;w(0,0,-.85,3.2,'march') if 0 else None;w(0,3,5.05,1.60,'mtmir');a('oljar',-1.15,4.95) if 0 else a('sw_mt2',0,6.55,yaw=N);w(0,1,5.05,1.60,'mplat')
# guest room: low seats round the walls, coffee in the middle
a('sw_chr',2.15,5.05,yaw=25);a('medso',4.55,6.20 if 0 else 5.75,yaw=E,t='#d8c49c');L[-1][3]=[5.10,0,6.20];t=a('ri_btb',3.55,6.15);L.pop();t=a('mdoorc',3.75,6.15,yaw=W);on(t,.25,.47,0,'sw_cof');on(t,-.35,.47,0,'mlemb');a('kilim' if 0 else 'sw_mat',3.75,6.15);a('ri_puf' if 0 else 'frcar',2.75,6.95,yaw=150);w(2,0,4.75,1.62,'sw_plt');a('sw_dho',4.75 if 0 else 2.0,7.18);L[-1][3]=[1.95,0,7.05];L.pop();s=a('medsb',4.95,4.92);on(s,-.4,.98,0,'sw_dho');on(s,.5,.98,0,'mjug');c(2,3.6,6.1,'sw_lan')
# kitchen: along the lane wall and the left wall, table in the middle
a('ri_bs1',-2.35,7.20 if 0 else 7.16,yaw=D);a('mrang',-5.25,5.15,yaw=W) if 0 else None;a('ri_snk',-3.80,7.17,yaw=D);a('ri_bs2',-4.82,7.17,yaw=D);a('ri_fri',-2.02,4.98,yaw=N) if 0 else a('ri_fri',-2.75,5.0);a('ct_stv' if 0 else 'mrang',-2.78,7.13,yaw=D);[L[-1][3].__setitem__(0,-2.62)];L[-5 if 0 else [r[1] for r in L].index('ri_bs1')][3][0]=-5.0;L[[r[1] for r in L].index('ri_bs2')][3][0]=-5.0;x_=[r[1] for r in L].index('ri_bs1');L[x_][3][0],L[x_][3][2]=-5.27,6.0;L[x_][4]=math.radians(90);L[x_][5]=[0,math.sin(math.pi/4),0,math.cos(math.pi/4)]
t=a('mbist',-3.55,5.80);[a('mladd',x,z,yaw=y) for x,z,y in((-3.55,5.15,N),(-4.2,5.85,W))];on(t,0,.75,0,'sw_spi');a('sw_jar',-1.98,6.75 if 0 else 4.98) ;a('sw_gra',-5.25,5.05,yaw=W);on(x_+1,0,.89,0,'mmoka');on([r[0] for r in L if r[1]=='ri_bs2'][0],0,.89,0,'kc_brd');c(1,-3.6,6.0,'ironl');w(1,3,4.95 if 0 else 6.95,1.55,'copot' if 0 else 'plat5')
# stair hall
a('sw_chs',2.98 if 0 else 2.99,-.05 if 0 else .25,yaw=W);on(len(L),0,.72,0,'v5');w(3,1,.25,1.62,'mtaps' if 0 else 'msunm');c(3,3.6,1.6,'sw_lan');a('sw_mt2',3.6,1.8)
# furnace and laundry, washroom
a('boilr',-5.15,2.62);a('washer',-4.32,2.55);a('dryer',-3.64,2.55);w(4,1,4.05,1.35,'epanl');a('hamper',-5.28,3.65 if 0 else 4.12,yaw=W);on([r[0] for r in L if r[1]=='dryer'][0],0,.86,0,'basket');c(4,-4.1,3.3,'flush')
a('ct_shwr',-3.18,1.50,yaw=E) if 0 else a('ct_shwr',-3.18,1.55,yaw=D);a('toilet',-5.20,1.62,yaw=W);a('mbasn',-5.30,-.35 if 0 else .66 if 0 else -.42,yaw=W);w(5,1,-.42,1.58,'mtmir');c(5,-4.1,.6,'flush')
# the long room on the court
a('sw_bd2',-5.02,-2.32 if 0 else -2.45,t=None);L.pop();a('sw_bar',-4.55,-3.20);L.pop();a('sw_bd2',-4.45,-2.98,yaw=W);a('sw_mat',-4.35,-1.72,yaw=W);t=a('sw_bao',-4.35,-1.70);[a('fcush' if 0 else 'ri_puf' if 0 else 'ri_puf',x,-1.70) for x in(-5.05,-3.65)];t=a('refec',1.05,-2.55);[a('mladd',x,z,yaw=y) for x,z,y in((.45,-3.2,N),(1.65,-3.2,N),(.45,-1.9,D),(1.65,-1.9,D))];on(t,0,.77,0,'mlemb');[on(t,x,.77,.0,'candle') for x in(-.55,.55)];a('sw_chr',5.10,-3.10,yaw=-25) if 0 else a('sw_chr',2.72,-3.12);b=a('booktall',5.35,-1.32,yaw=E) if 0 else None;a('oljar',5.25,-1.25);a('ppalm',-1.45,-3.12);[c(6,x,-2.2,'sw_lan') for x in(-4.35,1.05)];w(6,2,2.35,1.6,'a_venice' if 0 else 'sw_plt');w(6,2,-2.15,1.62,'sw_nc2')
# the room of niches
k=a('sw_nic',-1.15,-6.21) if 0 else None;b=a('sw_bed',-1.0 if 0 else -4.55,-5.05 if 0 else -4.88,yaw=W,t=None);L[-1][3]=[-4.45,0,-4.95];k=a('sw_nic',1.22,-4.35 if 0 else -4.95,yaw=E);L.pop();k=a('sw_nic',-1.88 if 0 else .10,-3.80,yaw=D);[on(k,(i-2)*.44,y+.03,0,id) for i,y,id in((0,.0,'basket'),(1,.0,'v5'),(3,.0,'oljas'),(4,0,'mjug'),(0,.55,'mlemb') ,(1,.55,'books'),(2,.55,'candle'),(3,.55,'books2'),(2,1.0,'v5'),(4,1.0,'candle'),(0,1.0,'mistl') ,(1,1.45,'books'),(3,1.0,'seash' if 0 else 'candle'))];a('sw_chs',.55,-6.08) ;L.pop();a('sw_chs',-1.55,-6.06);on(len(L),.30,.72,0,'mistl');a('sw_mat',-2.0,-5.05 if 0 else -4.9);c(7,-1.6,-5.0,'sw_lan')
# closet, bath with a deep basin
a('rail',2.25,-6.05);a('hatbx',1.80,-3.95);a('hamper',2.72,-4.05,yaw=E);c(8,2.25,-5.0,'flush')
a('tub',4.35,-5.95);a('toilet',5.25,-4.35,yaw=E);a('mbasn',3.40,-4.75,yaw=W);w(9,1,-4.75,1.58,'mtmir');a('bmat',4.35,-5.10);c(9,4.3,-5.0,'flush')
# upstairs
H.y=U
a('banco',2.95,1.45,yaw=W);w(10,1,1.45,1.55,'cf_pls') if 0 else w(10,1,1.45,1.55,'a_toledo');c(10,3.4,1.6,'sw_lan');a('oljas',2.95,3.9 if 0 else 2.35) if 0 else None
a('sw_kan',-5.15,-2.25,yaw=W) if 0 else a('sw_kan',-1.75,-3.20);a('medso',-.35 if 0 else 2.15,-3.02,yaw=N,t='#d8c49c');t=a('mdoorc',2.15,-1.95);on(t,.2,.47,0,'books2');on(t,-.3,.47,0,'mlemb');a('sw_mat',2.15,-2.15,yaw=W);a('frcar',.75 if 0 else 3.75,-1.55,yaw=-130);L.pop();a('wrock' if 0 else 'frcar',.62,-1.72,yaw=60);a('sw_bd2',-5.05,-2.0);L[-1][3][2]=-2.05;a('ppalm',5.15,-3.05);a('sw_dho',5.2,-1.3) if 0 else None;t=a('mednt',5.30,-1.25,yaw=E);on(t,0,.69,0,'sw_dho',yaw=90);[c(11,x,-2.2,'sw_lan') for x in(-3.2,2.15)]
b=a('sw_bed',-3.0 if 0 else -1.55,-5.30,t='#c46a4a');L[-1][3]=[-3.0,U,-5.28];[a('mednt',x,-6.15) for x in(-4.15,)];on(len(L),0,.69,0,'mistl');a('marmo',-.75,-5.0,yaw=E);a('sw_mt2',-1.5,-4.6);a('mladd',-5.25,-4.1,yaw=135);w(12,2,-1.7,1.55,'a_iris8');c(12,-2.4,-4.6,'sw_lan')
a('tub',.85,-5.98);a('toilet',1.65,-4.55,yaw=E);a('psink',.0,-4.6,yaw=W);w(13,1,-4.6,1.55,'mtmir');a('bmat',.85,-5.1);c(13,.85,-4.9,'flush')
b=a('sw_bd2',3.0 if 0 else 2.75,-5.35);a('sw_bd2',5.05,-5.35 if 0 else -5.35);L.pop();a('sw_bd2',5.0,-5.30);t=a('mednt',3.88 if 0 else 3.85,-6.13);on(t,0,.69,0,'mistl');a('sw_mt2',3.85,-5.0);a('sw_chs',2.42 if 0 else 2.45,-3.98 if 0 else -4.05,yaw=W) if 0 else a('marmo',5.0,-3.95,yaw=D);w(14,1,-5.3,1.55,'a_wheat');c(14,3.85,-5.0,'sw_lan')
d=a('desk',-5.15,.05 if 0 else .35,yaw=W);on(d,.1,.76,.1,'books2');a('mladd',-4.45,.35,yaw=E);[a('booktall',x,-.60) for x in(-3.05,)];b=len(L);L[-1][3]=[-5.35,U,3.35];L[-1][4]=math.radians(90);L[-1][5]=[0,math.sin(math.pi/4),0,math.cos(math.pi/4)];[on(b,0,y,0,i) for y,i in((.42,'books'),(.80,'books2'),(1.18,'booken'),(1.56,'books'))];a('sw_mat',-4.0,1.9);a('sw_chr',-3.2 if 0 else -3.05,1.65 if 0 else 1.65,yaw=E);t=a('sw_bao',-4.05,1.75,yaw=W) if 0 else None;w(15,0,-3.05 if 0 else -3.05,1.5,'sw_nc2');c(15,-4.1,1.9,'sw_lan')
# the thatched terrace: a long seat in the wind, a table, mats
[a('sw_bd2',x,6.85,yaw=W) for x in(-4.35,)];a('sw_mat',-1.85,6.35,yaw=W);t=a('sw_bao',-1.85,6.35);[a('ri_puf',x,6.35) for x in(-2.6,-1.1)];t=a('mbist',2.2,6.45);[a('mladd',x,6.45,yaw=y) for x,y in((1.5,W),(2.9,E))];on(t,0,.75,0,'mlemb');a('ri_org',5.05,6.95);a('oljar',5.1,5.1);a('banco',4.4,7.18 if 0 else 7.15,yaw=D);[c(17,x,6.2,'sw_lan') for x in()]
H.y=0
# the court: water, a tree in a pot, a bench in the shade, coffee
a('ri_org',-1.95,-.25);a('ppalm',1.95,-.25);a('sw_bar',-2.18,1.55 if 0 else 1.35,yaw=W);a('sw_jar',2.12,3.85);t=a('ri_btb',.55 if 0 else -.35,1.7);[a('mladd',x,z,yaw=y) for x,z,y in((-1.05,1.7,W),(.35,1.7,E))];on(t,0,.74,0,'sw_cof',yaw=20);a('mherb',-2.05,3.95) if 0 else a('oljar',-1.95,4.05);a('terj' if 0 else 'mherb',1.05 if 0 else 2.15,2.75)
# the porch: a bench on each side of the door
a('sw_bar',-1.62,8.50 if 0 else 8.58,yaw=W);a('sw_bar',1.62,8.58,yaw=E);a('dmat',0,8.05)
H.doors(('drwnin','#5a3a24'),('drwtwo','#5a3a24'),('drwtwo','#6e4a30'),skip=((6,16),))
H.floor(entry='polconc',kitchen='limest',sitting='polconc',hall='polconc',mech='concr',bath='limest',long='polconc',main='polconc',closet='polconc',bathm='pebble' if 0 else 'limest',landing='polconc',gallery='polconc',two='polconc',bathu='limest',three='polconc',study='polconc',court='coral' if 0 else 'flagt' if 0 else 'limest',terrace='limest',porch='limest')
for r in 'entry sitting hall long main landing gallery two three study closet'.split():H.S[r+'.5']=['polconc','#efe2cc']
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('entry hall landing long gallery main study',['plast','#f7f2e6']);P('sitting',['plast','#9fc0bd']);P('kitchen',['plast','#e8c98a']);P('mech','#e9e4d8');P('bath bathm',['tadel','#e6d8c0']);P('closet','#f3ece0');P('two',['plast','#b9d0cc']);P('bathu',['tadel','#cfdcd6']);P('three',['plast','#efc9a8'])
H.ceil('entry kitchen sitting hall long main landing gallery two three study',['plast','#f7f2e6'])
H.S['porch.4']=['plast','#f7f2e6']
H.S['ext.0']=['plast','#f4ead6'];H.S['ext.1']=['plast','#fbf7ee'];H.S['ext.2']=['thatc','#d9c49c'];H.S['ext.3']=['coral','#efe2cc'];H.S['ext.4']=['paint','#5a3a24']
H.save()
