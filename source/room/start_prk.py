"""Furnishes the park building -> site/start_prk.json"""
from startlib import *
H=House('prk');a,on,w,c=H.a,H.on,H.w,H.c
GRN,CRM,OAK='#4d6b4a','#efe9d8','#b98d5a'
# nature room: a work table to look at finds, maps and books, a fish tank
t=a('lh_tab',-2.05,-2.75);[a('wstool',-2.05+x,-2.75+z) for x,z in((-.5,-.62),(.35,-.62),(-.45,.62),(.45,.62))]
on(t,-.55,.76,.05,'micro2',yaw=180);on(t,.10,.76,-.1,'pterr');on(t,.55,.76,.12,'books2');on(t,.62,.76,-.2,'noteb');on(t,-.15,.76,.22,'binoc',yaw=30)
m=a('sc_map',.48,-3.75,yaw=E);on(m,-.2,.86,0,'globew');on(m,.32,.86,.1,'pterr');w(0,3,-2.35,1.55,'th_map')
b=a('lo_shl',.66,-1.55,yaw=E);w(0,0,-2.20,1.55,'sc_lev')
q=a('cubby',-4.70,-2.95,yaw=W);on(q,-.3,.85,0,'books');on(q,.25,.85,0,'pfern',t=None);a('lh_tel',-4.2,-1.25,yaw=200);a('booklow',-3.55,-4.30);a('ptree',-4.45,-4.05)
c(0,-3.2,-2.55,'sc_flu');c(0,-.9,-2.55,'sc_flu')
# washroom
a('lo_toi' if 0 else 'toilet',2.35,-4.15);a('lo_snk',1.36,-2.75,yaw=W);w(1,1,-2.75,1.72,'mirr');w(1,1,-1.85,1.30,'bt_ptow');a('trashp',1.24,-1.45,yaw=W);w(1,3,-1.9,1.25,'bt_dry');c(1,1.95,-2.6,'flush')
# tools and heat
a('furn',3.54,-4.10);a('wheat2',4.55,-4.16);w(2,1,-2.75,1.5,'epanl');a('mower',4.52,-2.75);a('gd_tls',3.22,-1.45,yaw=W);a('stsh2',4.62,-1.25,yaw=E);a('ladde' if 0 else 'trcan',4.45,-3.55) if 0 else None;c(2,3.95,-2.4,'flush')
# under the big roof
T=[a('picnic',x,z) for x in(-2.75,2.75) for z in(1.35,3.95)]
on(T[2],-.35,.80,0,'cg_lem');on(T[2],.35,.80,.05,'waterm');on(T[2],.05,.80,-.15,'salad');on(T[1],-.2,.80,0,'wbas2');on(T[1],.40,.80,.1,'sandw' if 0 else 'cooki');on(T[3],.1,.80,0,'ct_jarf')
a('obench',-3.55,-.16);a('kgrill',4.25,-.02) if 0 else None
H.doors(('drwsix',GRN),('drwsix',GRN),('drwsix',GRN))
H.floor(nature='w_floor1',bath='slate',mech='concr',porch='polconc')
H.paint('nature',['pine' if 0 else 'plank' if 0 else 'smooth','#e9e2cd']);H.paint('bath',['smooth','#cfdccf']);H.paint('mech','#d9d6c8');H.ceil('nature',['smooth','#f0e9d8']);H.ceil('bath mech',['smooth','#efeee6'])
H.S['ext.0']=['clap','#8b6f4d'];H.S['ext.1']=['fstone',None];H.S['ext.2']=['shakes','#6f6a58'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['polconc',None]
H.save()
