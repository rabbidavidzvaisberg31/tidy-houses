"""Furnishes the Spanish Revival house -> site/start_spanish.json (things then settle onto whatever is under them)"""
from startlib import *
import spanish
H=House('spanish');a,on,w,c=H.a,H.on,H.w,H.c;U=spanish.U;L=H.L
BR,TC,SF,BL,GN,CR='#5b3a22','#a8503f','#c9a24a','#39465c','#5f7f6a','#efe9dc'
# 0 entry 1 hall 2 living 3 dining 4 kitchen 5 guest 6 mech 7 landing 8 nook 9 main 10 closet 11 mbath 12 pass 13 bathu 14 two 15 stoop 16 porch 17 patio 18 balc
w(0,3,2.75,1.55,'sp_pan');a('sp_pot',1.02,2.02);c(0,0,2.75,'ironl');w(0,1,1.9,1.5,'mtmir');L.pop()
a('sp_tel',1.02,-1.15 if 0 else -.75,yaw=E);w(1,3,-.75,1.62,'march');c(1,.4,-1.6,'ironl');a('oljar',.95,-4.62);c(1,.4,-4.2,'ironl')
# living room: the fire on the chimney wall, sofa across from it, the great window at the end
f=a('sp_fir',-6.40,2.20,yaw=W);s=a('medso',-3.45,2.20,yaw=E,t=CR);t=a('sp_tab',-4.72,2.20,yaw=W);on(t,.25,.47,0,'mlemb');on(t,-.28,.47,.05,'books2');[a('frcar',-4.75,z,yaw=y) for z,y in((3.85,195),(.62,-12))];a('rugrd',-4.7,2.25,yaw=W,t=None);d=a('sp_wri',-1.88,.55,yaw=E);a('frcha',-2.62,.60,yaw=W);w(2,3,.55,1.95,'a_wheat');a('grandp' if 0 else 'radcn' if 0 else 'gramo' if 0 else 'medch',-4.15,-.55);w(2,0,-4.15,1.70,'plat5');b=a('medbk',-6.62,.10 if 0 else -.28,yaw=W);L.pop();a('medbk',-6.35,-.66);k=len(L);[on(k,u,y,0,i) for u,y,i in((-.25,.62,'books'),(.25,.62,'books2'),(0,1.02,'booken'),(-.25,1.42,'v5'),(.25,1.42,'books'))]
a('moliv',-6.35,4.35);a('tu_flo',-1.90,4.40);a('oljas',-2.4,4.55);c(2,-4.2,2.2,'sp_chd');w(2,2,-6.15,1.75,'sp_scn');w(2,2,-2.15,1.75,'sp_scn')
# dining
t=a('refec',4.15,1.65);[a('mladd',x,z,yaw=y) for x,z,y in((3.55,.95,N),(4.70,.95,N),(3.55,2.35,D),(4.70,2.35,D))];a('frcar',2.62,1.65,yaw=W);a('frcar',5.68,1.65,yaw=E);on(t,0,.77,0,'mlemb');[on(t,x,.77,0,'candle') for x in(-.55,.55)];c(3,4.15,1.65,'ironc');s=a('medsb',5.55,.32) ;w(3,0,5.55,1.75,'mplat');on(s,-.5,.98,0,'mjug');on(s,.5,.98,0,'mjug');a('rpvf',4.15,1.65)
# kitchen: along the back wall and the right wall, a table by the hall
for x,i in((1.95,'ri_bs1'),(5.95 if 0 else 2.87,'ri_bs2'),(4.05,'mrang'),(5.20 if 0 else 5.12,'ri_bs1')):a(i,x,-4.68 if i!='mrang' else -4.63)
L.pop();a('fridge',6.42,-.55 if 0 else -4.58);L.pop()
a('ri_snk',6.58,-3.0,yaw=E);a('ri_bs2',6.58,-3.97 if 0 else -2.02,yaw=E);a('ri_bs1',6.58,-3.98,yaw=E);a('ri_fri',6.50,-.62,yaw=E);w(4,0,4.05,1.95,'hoodp') if 0 else None;on(3 if 0 else [r[0] for r in L if r[1]=='ri_bs1'][0],0,.89,0,'mmoka');on([r[0] for r in L if r[1]=='ri_bs2'][0],0,.89,0,'kc_brd');on([r[0] for r in L if r[1]=='ri_bs2'][1],0,.89,0,'orang' if 0 else 'mlemb')
t=a('mbist',2.45,-1.35);a('mladd',1.80 if 0 else 2.45,-.70,yaw=D);a('mladd',3.15,-1.35,yaw=E);on(t,0,.75,0,'fltul');c(4,4.2,-2.5,'sp_chd') if 0 else c(4,4.2,-2.6,'ironl');w(4,1,-1.35,1.6,'plat5')
# guest bedroom
b=a('sp_bd2',-3.35,-3.62 if 0 else -3.90);a('mednt',-2.35,-4.70);on(len(L),0,.69,0,'mistl');a('marmo',-1.80,-3.35 if 0 else -3.0,yaw=E);a('medch',-3.90,-1.42,yaw=D) if 0 else None;a('mdeskv',-3.98,-1.72 if 0 else -1.75,yaw=W);a('kilim',-3.0,-2.3 if 0 else -2.35) if 0 else a('rugm',-2.95,-2.55 if 0 else -3.1,yaw=W);w(5,1,-3.4,1.65,'mtaps') if 0 else None;c(5,-2.9,-2.9,'ironl')
# furnace and laundry
a('boilr',-6.45,-4.55);a('wheat2',-5.50 if 0 else -4.95,-4.62);w(6,1,-1.75,1.30,'epanl');a('washer',-4.86,-2.75,yaw=E);a('dryer',-4.86,-2.08,yaw=E);on(len(L),0,.86,0,'basket');a('hamper',-6.55,-2.3 if 0 else -2.45,yaw=W);a('broom',-6.75 if 0 else -6.6,-1.25,yaw=W);c(6,-5.7,-2.6,'flush')
# upstairs
H.y=U
c(7,.35,-2.6,'ironl');c(7,.35,.8,'ironl');a('banco',.92,-.75,yaw=E) if 0 else None;w(7,3,-.75,1.55,'a_toledo');a('oljas',1.0,-4.65);a('mcons',1.05,-3.4 if 0 else -3.55,yaw=E);on(len(L),0,.85,0,'candle');w(7,3,-3.55,1.55,'msunm')
d=a('mdeskv',.0,3.35,yaw=D);L.pop();d=a('mcons',-1.02,2.75,yaw=W);L.pop();d=a('sp_wri',-.92,2.95 if 0 else 3.02,yaw=W);a('frcha',-.12,3.02,yaw=E);a('frcar',.75,2.15,yaw=-60) if 0 else a('mcuru',.92,2.9,yaw=E);a('rugrd',.1,2.75,t=None);L.pop();w(8,3,2.35 if 0 else 2.7,1.65,'a_venice');c(8,0,2.75,'ironl')
b=a('sp_bed',2.60,2.05 if 0 else 1.75,yaw=W) if 0 else a('sp_bed',2.52,2.15,yaw=W,t=TC);[a('mednt',1.72,z,yaw=W) for z in(.98,3.18)];L.pop();on(len(L),0,.69,0,'mistl');a('marmo',2.35,-.62);a('savon',4.70,2.9 if 0 else -.0,yaw=-70) if 0 else None;a('mvanit',4.90,-.0 if 0 else -.70);L.pop();a('mvanit',3.95 if 0 else 4.35,-.70);a('mcuru',4.35,.0,yaw=D);a('rpvf',3.6,1.9);w(9,1,2.15,2.05 if 0 else 1.95,'mtaps');L.pop();c(9,3.4,1.4,'sp_chd');a('frcar',4.62,3.0,yaw=-130) if 0 else None
a('rail',6.1,-.68);a('basket',5.62,-.55);a('hatbx',6.6,.65);a('hamper',5.75,.80,yaw=D) if 0 else a('hamper',6.55,.72,yaw=E);L[-2][3][0]=5.7;L[-2][3][2]=-.15;c(10,6.1,.1,'flush')
a('mbasn',6.42,1.62 if 0 else 1.68,yaw=E);w(11,3,1.68,1.60,'mtmir') if 0 else None;a('toilet',5.72 if 0 else 6.45,3.02,yaw=E);a('ct_shwr' if 0 else 'ri_shw',5.75,2.95,yaw=D);L.pop();a('ct_shwr',5.72,3.02,yaw=D);w(11,0,6.40 if 0 else 5.95,1.55,'mtmir');c(11,6.1,2.2,'flush')
w(12,3,-1.9,1.5,'mmurl');L.pop();w(12,2,2.5,1.55,'mmurl');c(12,2.5,-1.75,'ironl')
a('cbclaw' if 0 else 'tu_tub',2.95 if 0 else 2.52,-4.60);L.pop();a('tub',2.52,-4.62);a('toilet',1.72 if 0 else 3.20,-3.35 if 0 else -3.55,yaw=E);a('psink',1.68,-3.35,yaw=W);w(13,1,-3.35,1.55,'mtmir');a('bmat',2.5,-3.85);c(13,2.5,-3.5,'flush')
b=a('sp_bd2',4.35,-3.90,t=BL);a('mednt',5.42 if 0 else 5.30,-4.70);on(len(L),0,.69,0,'mistl');a('marmo',6.48,-1.95 if 0 else -1.90,yaw=E);a('mdeskv',4.85 if 0 else 5.0,-1.52,yaw=D);a('mladd',5.0,-2.35,yaw=N);a('rugm',5.2,-3.1,yaw=W);w(14,1,-3.9 if 0 else -3.4,1.6,'a_harvest');c(14,5.2,-3.0,'ironl')
# the terrace over the porch
t=a('ibist' if 0 else 'mbist',5.1,4.55);a('mladd',4.4,4.55,yaw=W);a('mladd',5.8,4.55,yaw=E);a('mlemt',2.15,4.7);a('mboug',6.62,3.95) if 0 else a('moliv',6.5,4.85)
H.y=0
a('dmat',0,4.38);a('oljar',-.98,4.45);a('mtben',2.45,4.0);a('sp_stp',6.4,3.98);[on(len(L),x,h,z,i) for x,h,z,i in((-.2,.24,.22,'sp_pot'),(.2,.46,0,'oljas'))];a('rckch' if 0 else 'frcar',5.55,4.6,yaw=D-20 if 0 else 160);L.pop();c(16,4.3,4.6,'ironl')
t=a('tilec',2.6,-6.45);[a('ibars' if 0 else 'mladd',x,z,yaw=y) for x,z,y in((1.75,-6.45,W),(3.45,-6.45,E))];on(t,0,.46,0,'mlemb');a('mlemt',-.5,-5.65);a('moliv',5.5,-5.7);a('mvine',.3,-7.0);L.pop();a('mherb',3.55,-5.42);a('moven',5.15,-7.2,yaw=E)
H.doors(('drcas','#5a3a24'),('drgla','#3f5d4f'),('drwtwo','#6e4a30'),extra={(3,16):('drwnin','#5a3a24'),(9,18):('drwnin','#5a3a24')})
H.floor(entry='terra',hall='terra',living='w_floor2',dining='terra',kitchen='encst',guest='w_floor2',mech='concr',landing='w_floor2',nook='w_floor2',main='w_floor2',closet='w_floor2',mbath='traver',bathu='encau',two='w_floor2',stoop='terra',porch='terra',patio='terra',balc='terra');H.floor(**{'pass':'w_floor2'})
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('entry hall landing pass',['plast','#f3e8d2']);P('living',['plast','#f0e2c6']);P('dining',['plast','#d99f7a']);P('kitchen','#f3ead8');P('kitchen',['zellige','#4f7d8c'],(0,));P('guest',['plast','#cfd3b8']);P('mech','#e9e4d8');P('nook',['plast','#c98a5e']);P('main',['plast','#ecd3b0']);P('closet','#f3e6d0');P('mbath',['zellige','#5f8f86']);P('bathu',['square','#e8c25a']);P('two',['plast','#b9c9cf'])
H.ceil('living dining main entry nook',['cedar','#8a5d3c'])
for r in('porch','stoop'):H.S[r+'.4']=['plast','#f3e8d2']
H.S['ext.0']=['stucco','#f6efe0'];H.S['ext.1']=['paint','#3f5d4f'];H.S['ext.2']=['rtile','#c47a52'];H.S['ext.3']=['stucco','#d9c6a8'];H.S['ext.4']=['paint','#f3eadb']
H.save()
