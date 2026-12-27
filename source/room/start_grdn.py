"""Furnishes the garden house and greenhouse -> site/start_grdn.json"""
from startlib import *
H=House('grdn');a,on,w,c=H.a,H.on,H.w,H.c
GRN,CRM='#6f8a68','#f1ecdc'
# greenhouse: benches along the glass, a citrus tree in the middle, a potting bench by the kitchen
L=[a('lf_tab',-5.86,z,yaw=W,t='#cfd6cc') for z in(-1.45,1.35)];K=a('lf_tab',-3.45,-2.66,t='#cfd6cc')
for t,I in((L[0],('pdais','mherb','potcl','plav')),(L[1],('paloe','pherb','psuc2','ppink')),(K,('porch','pperi','dbowl','potcl'))):[on(t,-.85+.56*i,.76,.08*(-1)**i,x) for i,x in enumerate(I)]
[on(t,.75,.12,0,'potcl') if 0 else None for t in L]
a('ri_org',-3.65,.25);a('plntb2',-3.65,1.75);a('pmonst',-1.65,-2.35);a('gd_pot',-1.24,-.72,yaw=E);a('ps_wat',-1.25,2.75);a('polive',-5.75,2.85) if 0 else a('moliv',-3.5,2.75)
c(0,-5.0,0,'no_frn',on=0) if 0 else None
# garden kitchen: sink under the side window, stove, a long table for washing and sorting
a('ksink',5.06,1.25,yaw=E,t=CRM);a('kbase2',5.06,2.15,yaw=E,t=CRM);k=a('kbase2',5.06,.35,yaw=E,t=CRM);a('crang' if 0 else 'krange',3.0,2.84,yaw=D) if 0 else a('krange',5.04,-.50,yaw=E)
on(k,0,.90,0,'ct_crok');a('dfrid',-.40,2.80,yaw=D) if 0 else a('dfrid',-.36,2.78,yaw=W,t='#a9c2ac')
t=a('lh_tab',1.55,1.05);[a('wstool',1.55+x,1.05+z) for x,z in((-.5,.68),(.4,.68),(-.45,-.68),(.45,-.68))];on(t,-.55,.76,.05,'tomat');on(t,-.15,.76,.12,'carro');on(t,.22,.76,-.08,'lettu');on(t,.62,.76,.05,'corn');on(t,-.30,.76,-.22,'cucum')
p=a('pshelf',.95,-.68) if 0 else a('pnshe',3.40,-.66,t=GRN);w(1,2,3.0,1.55,'th_hrb') if 0 else None;b=a('kbase2',4.05,2.86,yaw=D,t=CRM);on(b,.1,.90,0,'jarl');on(b,-.15,.90,.05,'jars');on(b,.28,.90,.05,'pickl');a('dmat',2.1,2.75)
c(1,1.55,1.05,'ct_enam');c(1,4.0,1.05,'ct_enam')
# washroom, seed and tool room, water and heat
a('toilet',-.36,-2.0,yaw=W) if 0 else a('toilet',.72,-1.62,yaw=E) if 0 else a('toilet',-.42,-1.95,yaw=W);a('ct_sink',.75,-1.98,yaw=E) if 0 else a('ct_sink',.86,-2.45,yaw=E);w(2,3,-2.45,1.62,'mirr');w(2,3,-1.50,1.30,'bt_ptow');a('trashp',.98,-1.72,yaw=E);c(2,.2,-2.1,'flush')
a('gd_see',1.66,-2.35,yaw=W);a('gd_tls',3.18,-2.35,yaw=E);a('basket',2.35,-2.90) if 0 else a('wbas2',2.35,-2.92);w(3,1,-1.45,1.3,'hosew');c(3,2.35,-2.1,'flush')
a('furn',4.02,-2.78);a('wheat2',5.06,-2.86) if 0 else a('wheat2',4.95,-2.86);w(4,1,-1.6,1.5,'epanl');w(4,3,-1.35,1.3,'tankl') if 0 else None;c(4,4.45,-2.0,'flush')
# terrace under the beams
t=a('picnic',4.0,4.75);on(t,-.3,.80,0,'cg_lem');on(t,.35,.80,0,'ct_jarf');a('obench',.45,3.72);a('mherb',-.45,3.70);a('ri_ja2',3.05,3.66) if 0 else a('oljas',3.05,3.66);a('dmat',2.1,3.75);a('wcan',-1.25,3.7);a('barro',-4.6,4.6,yaw=60);[a('potcl',x,3.62) for x in(-3.5,-3.85,-4.2)];a('bs_rok' if 0 else 'lh_rok',.6,5.1,yaw=20)
H.doors(('drgla',GRN),('drwsix',GRN),('drwsix',CRM),extra={(0,5):('drgla',CRM),(0,1):('drgla',CRM)},only=((0,1),))
H.floor(green='pebble',kitchen='brick',bath='hexa',store='brick',mech='concr',porch='herbrick')
H.paint('green',['smooth','#eef0e6']);H.paint('kitchen',['beadb','#f3eedd']);H.paint('bath',['smooth','#dbe5d8']);H.paint('store',['beadb','#dfe3cf']);H.paint('mech','#dad7ca');H.ceil('green',['smooth','#f6f5ee']);H.ceil('kitchen bath store mech',['smooth','#f4f1e6'])
H.S['ext.0']=['clap','#f0eee4'];H.S['ext.1']=['brick',None];H.S['ext.2']=['rslate','#7d8584'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['herbrick',None]
H.save()
