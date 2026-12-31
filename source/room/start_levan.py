"""Furnishes the triple-arch house by the sea -> site/start_levan.json"""
from startlib import *
from math import pi,sin,cos
import json;SZ={q['id'] for q in json.load(open('site/catalog.json'))};H=House('levan');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
CO=dict(hall='#f4e6cb',salon='#c9d9cd',kitchen='#f3ecd9',main='#cfdbe2',bath='#eef1ea',two='#f0dcc0',back='#f4e6cb',cel='#ece4d4',mech='#ece4d4')
for k,v in CO.items():H.paint(k,['plast',v])
FL=dict(hall=['ciment',None],salon=['cement',None],kitchen=['check','#e8e2d4'],main=['cement','#e4ecec'],bath=['hexa','#f2f2ec'],two=['cement','#f0e4d0'],back=['ciment',None],cel=['limest','#cfc2a6'],mech=['concr',None],terr=['limest','#e4d6b8'],stoop=['limest','#e4d6b8'])
for k,v in FL.items():H.S[k+'.5']=v
for k in('hall','salon','kitchen','main','bath','two','back'):H.S[k+'.4']=['plast','#f2ead8']
H.S.update({'ext.0':['stucco','#eec48c'],'ext.1':['stucco','#eec48c'],'ext.2':['rtile','#d2643f'],'ext.3':['ashlar','#e6d6b4'],'ext.4':['paint','#f6f1e4'],'ext.6':['concr',None]})
WD='#f1ebdc';H.doors(('drgla',WD),('drgla',WD),('drpan',WD))
GR='#6f8f86';OC='#c9a45c'
# ---- the hall: the family's room, with the light of three arches
r=I['hall'];k=a('lv_tab',0,-3.55);on(k,0,.775,0,'mjug');[a('vn_caf',.94*sin(q),-3.55+.94*cos(q),yaw=q*180/pi+180,t='#5a3524') for q in(pi/4,3*pi/4,5*pi/4,7*pi/4)];c(r,0,-3.55,'lv_lan')
a('lv_set',-1.93,-3.92,yaw=W,t=GR);k=a('je_inc',2.0,-3.75,yaw=E);on(k,0,.916,0,'tu_rad');w(r,3,-3.75,1.95,'a_adress');w(r,1,-3.92,1.95,'a_vethe');a('lv_arm',-1.80,-.62,yaw=135,t=GR);a('lv_arm',1.80,-.62,yaw=-135,t=GR);a('ri_org',-1.75,-6.55)
# ---- the sitting room
r=I['salon'];a('je_div',-6.44,-2.3,yaw=W);a('je_div',-5.2,-.46,yaw=D);a('je_cof',-5.35,-2.2);on(top(),0,.59,0,'je_bkg');a('rugj2',-4.9,-2.3,yaw=90);k=a('booklow',-5.3,-4.40);on(k,0,.76,0,'tv');a('hl_bks' if 'hl_bks' in SZ else 'booklow',-3.4,-4.40);a('on_flo' if 0 else 'panth',-6.45,-4.15);c(r,-4.66,-2.3,'je_lmp');w(r,3,-3.6,1.70,'a_genera')
# ---- the kitchen: the big table is where everything happens
r=I['kitchen'];z=-9.27;IV='#e3dccd'
a('kbase',-2.73,z,t=IV);a('ksink',-3.48,z,t=IV);a('kbase',-4.23,z,t=IV);on(top(),0,.9,0,'mmoka');k=a('krange',-4.91,z,t='#f4f2ec');a('kbase',-5.59,z,t=IV);on(top(),0,.9,0,'je_oil');a('lh_frg',-6.40,-9.21,t='#e9ebe6');w(r,0,-4.91,2.05,'hoodp');w(r,3,-7.0,1.75,'je_pla')
k=a('je_tbl',-4.75,-6.75);on(k,-.42,.765,0,'lv_mez');on(k,.62,.765,0,'je_gls');[a('je_cha',x,-6.75+s*.72,yaw=(D if s>0 else N)) for x in(-5.25,-4.25) for s in(-1,1)];a('lv_buf',-4.9,-5.0,yaw=D);c(r,-4.75,-6.75,'sc_pen');a('lv_orn',-6.58,-5.6,yaw=W)
# ---- the main bedroom
r=I['main'];a('lv_bed',4.18,-3.12);k=a('je_nst',2.98,-3.90);on(k,0,.58,0,'jo_lam');a('je_war',6.56,-3.40,yaw=E);a('rugm2',4.2,-1.55);a('lv_arm',6.35,-.60,yaw=-135,t=OC);k=a('je_sid',6.52,-1.45);w(r,1,-.85,1.55,'mirr');c(r,4.66,-1.9,'je_lmp');a('toych',4.67,-.30,yaw=D);w(r,0,4.18,1.95,'a_olive')
# ---- the bathroom
r=I['bath'];a('lh_tub',5.95,-5.89);a('toilet',4.55,-5.96);k=a('lv_wsh',3.42,-6.02);w(r,0,3.42,1.62,'mirr');a('bmat',5.9,-5.18);w(r,2,4.35,1.35,'towbar');k=a('je_sid',2.80,-4.62);on(k,0,.51,0,'lv_sop');c(r,4.6,-5.3,'ky_bul')
# ---- the second bedroom, for two
r=I['two'];a('lv_be1',6.28,-7.50,yaw=D);a('lv_be1',4.52,-7.50,yaw=D);k=a('je_nst',5.40,-6.72,yaw=D);on(k,0,.58,0,'alarm');a('rugrb1',5.40,-8.0);k=a('desk',4.66,-9.26);on(k,-.40,.75,0,'globew');on(k,.38,.75,0,'pens');a('vn_caf',4.66,-8.80,yaw=D,t='#5a3524');a('wardr',6.25,-9.25,t='#f1ebdc');w(r,2,5.40,1.95,'a_seasid');c(r,4.6,-8.2,'ky_bul');a('dbear' if 'dbear' in SZ else 'panth',3.0,-9.2)
# ---- the garden hall
r=I['back'];a('lv_con',-1.52,-7.34,yaw=D);a('shoer',1.62,-7.30,yaw=D);w(r,2,1.62,1.62,'hooks');a('dmat',1.77,-9.28,t='#8a6b4a');c(r,.2,-8.0,'ky_bul')
# ---- the cellar: a year of oil, soap and olives, and the washing
H.y=-2.70;r=I['cel'];k=a('steelsh',-6.62,-6.2,yaw=W);fill([(-.28,.13,0,'lv_orn'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'hv_jar'),(.25,.64,0,'hv_jar'),(-.27,1.15,0,'lv_sop'),(.27,1.15,0,'lv_sop'),(0,1.65,0,'pcrate')])
a('steelsh',-6.62,-5.05,yaw=W);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate'),(-.28,.64,0,'toolb'),(.25,.64,0,'je_olw'),(.0,1.15,0,'je_pot'),(0,1.65,0,'pcrate2')]);a('ri_jar',-5.6,-4.85);a('ri_jar',-4.95,-4.80);a('ri_jar',-4.3,-4.85);a('je_spk',-3.4,-4.85)
a('washer',-.35,-4.74,yaw=D);on(top(),0,.85,0,'deterg');a('dryer',-1.0,-4.74,yaw=D);a('usink',.35,-4.70,yaw=D);a('dryrk',-1.6,-6.4,yaw=90);k=a('desk',-4.4,-9.24);on(k,-.35,.75,0,'lv_sop');on(k,.3,.75,0,'toolb');a('lv_net',-5.9,-9.1);a('bikea',-6.2,-7.9,yaw=8);a('laddr',1.95,-7.3,yaw=E);[c(r,x,-7.0,'ky_bul') for x in(-5.2,-1.6)]
r=I['mech'];a('boilr',5.9,-9.20);a('wheat1',4.75,-9.26);a('ptank',6.55,-6.6,yaw=E);w(r,2,3.6,1.35,'epanl');a('broom',2.75,-4.62,yaw=D);a('furn' if 0 else 'steelsh',5.5,-4.70,yaw=D);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(0,.64,0,'toolb'),(0,1.15,0,'pcrate')]);c(r,4.6,-7.0,'ky_bul')
# ---- the terrace and the garden steps
H.y=0;k=a('vn_cft',-2.45,1.62);on(k,0,.74,0,'jo_cof' if 0 else 'je_gls');a('vn_caf',-3.02,1.45,yaw=W,t='#2b2523');a('vn_caf',-1.88,1.45,yaw=E,t='#2b2523');a('mlemt',2.95,.62);a('je_ger',2.2,2.35);a('je_cat',2.6,1.5,yaw=150)
H.save()
