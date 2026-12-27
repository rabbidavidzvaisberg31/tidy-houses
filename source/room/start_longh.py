"""Furnishes the longhouse -> site/start_longh.json (things then settle onto whatever is under them)"""
from startlib import *
H=House('longh');a,on,w,c=H.a,H.on,H.w,H.c
def hang(x,z,id,y=3.30,lit=0):   # from a tie pole under the roof
    k=a(id,x,z,y=y);lit and H.L[k-1].append(1);return k
Z1=[1.76+k*(6.62-1.76)/4+.09 for k in range(5)];Z2=[-3.6+k*(1.38+3.6)/4+.09 for k in range(5)]   # where the ties run
# front storeroom: corn, firewood, snowshoes
a('lg_brl',-2.80,8.18);a('lg_brl',-2.78,7.36);a('lg_bsk',-2.08,8.32,yaw=8);a('firwd',2.45,8.28,yaw=D);w(0,3,7.55,1.45,'lo_sno');a('lg_mor',2.72,7.25);c(0,0,7.75,'lo_la2');a('lg_squ',1.45,7.28,yaw=D)
# first hearth: benches face each other, a table and stools for company
a('lg_fir',0,4.2);a('lg_bnk',-2.50,5.45,yaw=W);a('lg_bnk',-2.50,2.92,yaw=W);a('lg_bnk',2.50,5.45,yaw=E)
[a('lo_stl',x,z,yaw=y) for x,z,y in((1.15,5.35,30),(-1.25,3.15,80))];t=a('lg_bsk',2.75,3.55,yaw=E);a('lg_pot',2.70,3.02);a('lg_pot',2.30,2.72,t='#c9a58a');a('pl_wol',2.68,2.28);a('lg_mat',1.55,2.75,yaw=W)
[hang(x,z,'lg_crn') for x,z in((-1.55,Z1[1]),(1.55,Z1[1]),(-1.55,Z1[3]),(1.55,Z1[3]),(0,Z1[4]))];hang(0,Z1[1],'lo_lan',lit=1);hang(0,Z1[3],'lo_lan',lit=1)
# second hearth
a('lg_fir',0,-1.1,yaw=70);a('lg_bnk',2.50,.10,yaw=E);a('lg_bnk',2.50,-2.42,yaw=E);a('lg_bnk',-2.50,.10,yaw=W)
a('lg_brl',-2.82,-3.32);a('lg_brl',-2.80,-2.55);n=a('lg_ldl',-2.05,-3.38);a('lg_squ',-2.15,-2.80,yaw=W);a('gr_bas',-2.72,-1.88,yaw=W);a('lo_stl',-1.32,-2.1);a('lo_stl',1.22,.35);a('lg_mat',-1.45,.10,yaw=W);a('lg_mat',1.45,-2.42,yaw=W)
[hang(x,z,'lg_crn') for x,z in((-1.55,Z2[1]),(1.55,Z2[1]),(-1.55,Z2[3]),(1.55,Z2[3]),(0,Z2[2]))];hang(0,Z2[1],'lo_lan',lit=1);hang(0,Z2[3],'lo_lan',lit=1)
# the back end: what a house of today needs
c(3,0,-5.0,'lo_la2');c(3,0,-7.2,'lo_la2')
a('lh_tub',-2.28,-5.76);a('lh_toi',-2.74,-4.18,yaw=D);v=a('lo_wst',-1.62,-4.17,yaw=D);w(4,2,-1.62,1.62,'th_mir');c(4,-1.95,-4.9,'lo_la2');a('bmat',-1.6,-5.0)
a('rackd',-2.30,-7.70);a('shoer',-2.75,-6.52,yaw=D);c(5,-1.95,-7.1,'lo_la2')
r=a('ct_rang',2.88,-5.90,yaw=E);k=a('ct_drw',2.88,-5.38,yaw=E);s=a('ct_sink',2.88,-4.75,yaw=E);f=a('ct_frig',2.88,-4.10,yaw=E);on(k,0,.91,0,'lg_ldl');on(f,0,.84,0,'lg_bsk');on(r,0,.92,.12,'kettle');c(6,1.9,-5.0,'lo_la2');a('lg_squ',1.35,-4.12,yaw=D)
a('furn',2.68,-7.60);a('wheat1',1.90,-7.68);q=a('washer',2.86,-6.66,yaw=D);on(q,0,.85,0,'dryer');w(7,2,2.10,1.5,'epanl');c(7,1.7,-7.0,'lo_la2')
# outside
a('dmat',0,9.05);a('lo_stl',-1.15,9.2)
H.doors(('drtud','#c2a382'),('drtud','#c2a382'),('drwbrd','#d8bd98'),extra={},skip=((1,2),))
BK=['barks','#d2bda4']
H.floor(entry=['sandp','#a88a6c'],first=['sandp','#a88a6c'],second=['sandp','#a88a6c'],back='hpine',bath='slate',closet='hpine',kitchen='hpine',mech='concr',porch='hpine',stoop='hpine')
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('entry first second',BK);P('back bath closet kitchen',['widep','#ecdcc2']);P('mech','#e6ddcd');H.ceil('entry back bath closet kitchen mech',['widep','#e4d2b5']);H.ceil('first second',BK)
H.S['ext.0']=['barks','#b9a48c'];H.S['ext.1']=['barks','#b9a48c'];H.S['ext.2']=['barks','#a8937c'];H.S['ext.3']=['fstone','#c9bfb0'];H.S['ext.4']=['paint','#6b533c']
H.save()
