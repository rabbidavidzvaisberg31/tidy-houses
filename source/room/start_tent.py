"""Furnishes the tent house -> site/start_tent.json (things then settle onto whatever is under them)"""
from startlib import *
H=House('tent');a,on,w,c=H.a,H.on,H.w,H.c
OLV,TAN,RED,CRM='#7c7c54','#c9ab7c','#a4442f','#efe6d0'
# living tent: sofa and chairs round a trunk, a kitchen along the right
a('rugj',-1.55,1.75,yaw=90);a('tn_skn',-2.05,.98,yaw=70);s=a('lh_sof',-2.95,2.05,yaw=W,t='#efe6d0');on(s,-.6,.52,.05,'pillin',t=RED);t=a('lh_che',-1.65,2.05,yaw=W);on(t,.2,.46,0,'lantn');on(t,-.25,.46,0,'books2')
a('ri_puf',-.72,1.62);a('ri_puf',-.78,2.50);a('ct_camp',-1.75,3.55,yaw=160);a('tn_lan',-3.05,3.42,yaw=60);w(0,0,-2.15,1.98,'tn_bun');a('wstov',-2.95,.10);H.L[-1][3][2]=-.20
k=a('cp_gal',3.17,.12,yaw=E);on(k,.68,.89,-.1,'pherb');f=a('cooler',2.55,-.36)
t=a('lh_rnd',1.85,3.0);[a('ct_camp',1.85+x,3.0+z,yaw=y) for x,z,y in((-.85,0,W),(.95,0,E))];on(t,0,.74,0,'lantn');on(t,.3,.74,.2,'cg_mug')

a('tn_lic',0,1.82,y=3.24);H.L[-1].append(1);a('tn_lic',0,6.95,y=3.20);H.L[-1].append(1)   # bulbs from the cross poles, inside and over the deck
# bedroom
b=a('tn_bed',2.28,-2.90,yaw=E);[on(a('lh_nst',3.2,z,yaw=E),0,.60,0,i) for z,i in((-1.42,'lantn'),(-4.40,'books'))];a('cp_trk',-2.6,-1.05,yaw=D);a('rugj2',.45,-2.95,yaw=90);a('tn_skn',.62,-2.95,yaw=8);a('tn_lan',-.62,-4.62);d=a('cp_rol',-2.9,-2.9,yaw=W);on(d,0,.46,0,'lantn');a('fsto',-2.2,-2.9);a('ct_stov',-3.08,-4.62,yaw=W)
# bathroom with a composting toilet; closet; the room with the pump, the water tank and dry firewood
a('th_tub',-2.70,-6.62);a('ct_toil',-1.05,-7.0);a('cp_wsh',-3.18,-5.42,yaw=0);a('bmat',-1.9,-6.1);w(2,3,-6.4,1.3,'towbar');c(2,-2.0,-6.2,'cg_cei')
a('rackd',.36,-7.12);a('shoer',1.02,-6.2,yaw=E);c(3,.36,-6.3,'cg_cei')
a('gd_pmp',2.98,-6.85,yaw=E);a('cg_rnb',3.08,-5.75,t='#5f7f8f');a('firwd',1.62,-6.35,yaw=W);a('bucke',1.58,-5.42);c(4,2.4,-6.4,'cg_cei')
# small tent
w(5,0,7.35,1.72,'tn_lit');a('tn_skn',7.35,.45,yaw=95)
a('cp_cot',6.40,-.60);a('cp_cot',8.30,-.55);q=a('lh_che',7.33,-1.28);on(q,0,.46,0,'lantn');a('rugj1',7.35,.5,yaw=90);a('ct_stov',8.62,1.52,yaw=D);a('tn_lic',7.35,.15,y=2.28,yaw=90);H.L[-1].append(1)
# decks
a('lh_rok',-2.4,5.5,yaw=20);t=a('cg_drt',-1.5,5.0);on(t,0,.53,0,'mug');a('lo_adi',2.1,5.55,yaw=-15);a('dmat',0,5.0)
t=a('picnic',6.6,5.8);a('cp_jug',4.25,-.9);a('pfern',4.0,3.85)
H.doors(('drcnv','#cfbd8e'),('drcnv','#cfbd8e'),('drlin','#e9dcc0'),only=((0,1),),extra={(0,1):('drlin','#e9dcc0')})
for e in H.L:
    if e[1]=='drlinw':e[1]='drlinw_o'
H.floor(living='w_floor1',main='w_floor1',bath='w_floor1',closet='w_floor1',mech='w_floor1',two='w_floor1',porch='cedar',side='cedar',nook='cedar',back='cedar')
CV=lambda c:['tcanv',c]
H.paint('living main bath',CV('#f2e6cc'));H.paint('closet mech',CV('#dccba2'));H.paint('two',CV('#f2e6cc'));H.ceil('two',['tfold','#f6e8d2']);H.ceil('closet bath mech',CV('#f2e6cc'));H.ceil('living main',CV('#f2e6cc'))
H.S['ext.0']=CV('#f2e6cc');H.S['ext.1']=CV('#dccba2');H.S['ext.2']=CV('#f2e6cc');H.S['ext.3']=['cedar','#a98f70'];H.S['ext.4']=['cedar',None]
H.save()
