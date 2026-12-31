"""Furnishes the one-room stone farmhouse -> site/start_jord.json"""
from startlib import *
H=House('jord');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);UP=H.M.UP;RY=H.M.RY
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
WH='#f4ecdc';BL='#5d8f98'
for q in H.R:H.paint(q[0],['plast',WH]);H.S[q[0]+'.4']=['plast','#e2cfae']
H.S['low.5']=['limest','#d9c8a4'];H.S['high.5']=['smooth','#cdb18a'];H.S['kit.5']=H.S['bath.5']=['limest','#e2d6bd'];H.S['store.5']=['concr','#d8d0c2']
for k in('kit','bath','store'):H.S[k+'.4']=['plast','#f0e8d8']
H.S['court.5']=['limest','#d6c4a0'];H.S['roof.5']=['smooth','#c9ab83']
H.S.update({'ext.0':['rubst','#f0dfbf'],'ext.1':['stucco','#e8d8ba'],'ext.2':['smooth','#cbae88'],'ext.3':['rubst','#e2cfae'],'ext.4':['paint','#f4ecdc'],'ext.6':['concr',None]})
DB=('drwbrd',BL);H.doors(DB,DB,('drwbrd','#b08a63'))
# ---- the raised floor: seats by day, beds by night
H.y=UP;r=I['high'];a('jo_mt2',-3.92,-3.05,yaw=W);a('jo_mat',-.68,-5.62);a('jo_bed',-3.66,-5.68);k=a('jo_che',-3.35,-.32,yaw=D);on(k,.33,.63,0,'jo_lam');on(k,-.25,.63,0,'je_pot')
a('rugj',-2.55,-3.0,yaw=90);k=a('je_cof',-3.05,-3.0);on(k,0,.59,0,'jo_tea');a('je_sto',-2.35,-3.65);a('je_sto',-2.35,-2.35);a('jo_sup',-.70,-4.55);a('je_htr',-1.05,-1.05)
w(r,1,-1.02,1.32,'je_nic');w(r,1,-3.05,1.80,'jo_try');c(r,-3.1,-3.0,'ky_bul');c(r,-.75,-3.0,'ky_bul')
# ---- the lower floor by the door: work and stores
H.y=0;r=I['low'];a('jo_bn3',1.96,-5.63);a('je_spk',1.02,-4.55);a('ri_jar',2.95,-.42);a('dmat',1.48,-.32,t='#8a6b4a');a('je_sto',3.02,-2.68);w(r,3,-2.68,1.62,'hooks');a('jo_cof',1.04,-3.55,yaw=W);a('broom',2.42,-.22,yaw=D);c(r,2.0,-3.0,'ky_bul')
# ---- the kitchen
r=I['kit'];a('ksink',3.96,-5.66,t='#ffffff');k=a('je_bs1',4.88,-5.67);on(k,-.30,.88,.05,'je_oil');on(k,.16,.88,.0,'je_brd');a('lh_frg',5.82,-5.60);a('jo_coo',6.08,-3.52,yaw=E);w(r,0,4.88,1.72,'je_upr');k=a('bistro',4.55,-3.42);on(k,0,.74,0,'je_olw');a('je_cha',5.18,-3.42,yaw=E);a('je_cha',4.55,-4.05);c(r,4.9,-4.4,'ky_bul')
# ---- the bathroom
r=I['bath'];a('toilet',5.94,-2.28,yaw=E);a('ct_shwr',5.88,-1.32,yaw=E);a('ct_basn',4.72,-2.52);w(r,0,4.72,1.55,'mirr');a('washer',4.30,-1.24,yaw=D);on(top(),0,.85,0,'deterg');a('bmat',5.05,-1.55);w(r,2,5.02,1.35,'towbar');c(r,4.9,-1.8,'ky_bul')
# ---- the storeroom: water heater, tools, a year's supplies
r=I['store'];a('wheat2',3.82,-.44);w(r,0,4.62,1.35,'epanl');a('steelsh',5.99,-.05,yaw=E);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'hv_jar'),(.25,.64,0,'hv_jar'),(-.25,1.15,0,'toolb'),(.28,1.15,0,'pcrate2'),(0,1.65,0,'pcrate')]);a('bikea',5.95,1.95);a('je_spk',4.95,-.40);a('laddr',3.80,.62,yaw=W);a('raked',4.75,2.92,yaw=D);a('broom2',4.15,2.70,yaw=D);c(r,4.9,1.0,'ky_bul')
# ---- the walled yard
H.y=0;a('jo_wel',-1.75,1.55);k=a('je_cof',.05,4.75);on(k,0,.59,0,'jo_tea');a('af_bnc',-1.05,4.75,yaw=W);a('je_sto',.05,5.50);a('je_sto',.62,4.35);a('je_ger',.38,.92);a('je_pom',2.70,4.52);a('je_cat',2.45,1.35,yaw=200)
# ---- the roof
H.y=RY;a('jo_tnk',2.55,-5.25);a('je_sol',.55,-5.05);a('jo_rol',-1.6,-4.9,yaw=70);a('je_lin',-1.55,-2.3);k=a('jo_mat',2.55,-1.75,yaw=E);a('je_sid',1.65,-1.75);on(top(),0,.51,0,'je_gls')
H.save()
