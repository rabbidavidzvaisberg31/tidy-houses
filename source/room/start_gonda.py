"""Furnishes the Ethiopian highland castle -> site/start_gonda.json"""
from startlib import *
from math import pi
H=House('gonda');a,on,w=H.a,H.on,H.w;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);M=H.M;U1,U2,U3=M.U1,M.U2,M.U3
POLE=('hall','coffee','dining','pass','kitchen','weave','salon','main','lib','land','three','two')
def c(r,x,z,id,t=None):   # lamps hang from the underside of the poles
    k=H.c(r,x,z,id,t)
    if H.R[r][0] in POLE:H.L[k-1][3][1]-=.165
    return k
RED,BLU,GRE,OCH='#a8503a','#5a78a0','#6f8f6a','#c79a4a'
CRM=['smooth','#efe4cd'];STN=['limest','#a3978a'];WD=['widep','#7f6f5e']
for q in POLE:H.paint(q,CRM);H.ceil(q,['smooth','#e2d4b8']);H.S[q+'.5']=WD
for q in('hall','dining','pass','kitchen','laun','bathg'):H.S[q+'.5']=STN
for q,t in dict(coffee='#d9a86c',dining='#e6c58f',salon='#ead8b4',main='#c9b08a',lib='#8d9c7c',three='#a9bccb',two='#b7c5a4',weave='#e8d3b0').items():H.paint(q,['smooth',t])
for q in('laun','bathg','stg','st1','cap','watch'):H.paint(q,['smooth','#e9dfca']);H.S[q+'.5']=STN;H.ceil(q,['smooth','#e9dfca'])
for q,t in dict(gt1='#d3a183',gt2='#86a3aa',gt3='#e6dac0',gt4='#8a9a5e',ut1='#cfd9d2',ut2='#b9cdd6',ut3='#cdd6b8',ut4='#cb9180',rt1='#e9dcc0',rt2='#5f74a0',rt3='#a9c0c6',rt4='#dfbd8f').items():
    H.paint(q,['smooth',t]);H.ceil(q,['smooth',t if q in('rt2',) else '#eee3cc']);H.S[q+'.5']=STN if q in('gt3','ut1','ut2','ut3') else WD
for q in('porch','court','gard','roof'):H.S[q+'.5']=['limest','#b09a82']
H.S['bal.5']=['widep','#7f6f5e']
H.S.update({'ext.0':['rubst','#dcc6a8'],'ext.1':['rubst','#dcc6a8'],'ext.2':['limest','#b09a82'],'ext.3':['rubst','#c9b498'],'ext.6':['rubst',None]})
def side(x,z,yaw=N,lamp=1):
    k=a('et_nst',x,z,yaw=yaw)
    if lamp:on(k,0,.60,-.02,'et_lmp');lit()
    return k
def sc(r,wl,u,y=1.95):w(r,wl,u,y,'et_sco');lit()
def ch(x,z,yaw,t=None,i='et_cha'):return a(i,x,z,yaw=yaw,t=t)
# ---- entrance hall, passage
r=I['hall'];a('et_chs',-2.00,-4.15,yaw=W);on(top(),0,.56,0,'et_shm');w(r,1,-.95,1.75,'et_bsk');a('et_set',1.92,-4.05+2.95,yaw=E);a('rugr5' if 0 else 'rugj2',0,-2.45,yaw=90);a('umbst',-2.10,-.30);a('ferns',1.62,-4.35) if 0 else a('et_jar',1.95,-4.55);w(r,3,-4.05,1.72,'hooks');c(r,0,-2.5,'et_chd');sc(r,1,-4.15,2.15)
r=I['pass'];a('et_chs',1.98,-6.35,yaw=E);on(top(),0,.56,0,'et_bas');w(r,3,-6.35,1.62,'a_orchrd');a('booklow',2.08,-9.85,yaw=E,t='#6b4a33');[c(r,.5,z,'et_cei') for z in(-6.5,-9.2)];w(r,1,-8.40,1.60,'et_wea')
# ---- coffee room
r=I['coffee'];a('rugr',-5.55,-2.95,t='#a9825a');k=a('et_rtb',-5.55,-2.95);on(k,0,.415,0,'et_cof');[a('et_stl',-5.55+.98*x,-2.95+.98*z) for x,z in((-.75,.66),(.75,.66),(0,-1))];a('et_set',-5.60,-.42,yaw=D);a('et_arm',-3.60,-4.15,yaw=-50);a('et_arm',-7.35,-4.05,yaw=55)
k=side(-7.55,-5.72,N,0) if 0 else a('et_mes',-3.00,-5.48);a('et_jar',-8.18,-5.55);w(r,3,-4.55,1.62,'a_teapot');w(r,0,-4.55,1.70,'et_bsk');k=a('et_nst',-4.55,-5.74);on(k,0,.60,0,'et_geb');a('mlemt',-3.05,-.55);w(r,1,-2.75,1.62,'a_ginger');c(r,-5.55,-2.95,'et_chd');sc(r,0,-7.75);sc(r,3,-.95)
# ---- dining hall
r=I['dining'];a('rugw4',5.5,-2.95,t='#b0906a');k=a('et_tab',5.5,-2.95);on(k,0,.75,0,'et_inj');on(k,.62,.75,-.12,'et_hon');on(k,-.68,.75,.05,'pitch' if 0 else 'waterm');[ch(5.5+x,-2.95+s*.80,N if s<0 else D) for x in(-.70,0,.70) for s in(-1,1)];[a('et_arm',5.5+s*1.52,-2.95,yaw=W if s<0 else E) for s in(-1,1)]
a('et_mes',7.95,-5.40);a('et_chs',3.55,-5.68);on(top(),0,.56,0,'et_was' if 0 else 'basket');a('ferns',2.95,-.55) if 0 else a('mlemt',2.95,-.60);w(r,0,3.55,1.75,'a_apples');w(r,1,-4.55,1.70,'et_wea');w(r,3,-2.75,1.62,'a_harvest');c(r,5.5,-2.95,'et_chd');sc(r,0,7.35);sc(r,1,-.85)
# ---- kitchen
r=I['kitchen'];a('et_kit',3.02,-10.48);on(top(),-.18,.90,0,'kbrd' if 0 else 'board');a('et_snk',3.95,-10.48);a('tb_stv',6.46,-10.47);w(r,0,6.46,2.30,'khood');a('et_kit',7.24,-10.48);on(top(),-.20,.90,-.05,'jarp');on(top()-1,.10,.90,-.08,'jarc');a('fridge',2.98,-6.55,yaw=D);a('et_kit',3.92,-6.46,yaw=D);on(top(),0,.90,0,'kettle');a('et_kit',6.62,-6.46,yaw=D);k=top();on(k,-.20,.90,0,'gr_app');on(k,.22,.90,0,'bread') if 0 else None;a('et_mit',8.02,-6.90,yaw=E) if 0 else a('et_mit',7.72,-6.70,yaw=D)
k=a('et_tab',5.5,-8.42);on(k,-.55,.75,.05,'et_bas');on(k,.15,.75,0,'et_cof' if 0 else 'bowlf' if 0 else 'banan');on(k,.70,.75,-.1,'board');[a('et_stl',5.5+x,-8.42+s*.70) for x,s in((-.6,1),(.6,1),(0,-1))]
a('wm_sac',8.10,-8.15,yaw=E);w(r,1,-10.0,1.72,'et_bsk');[c(r,x,-8.4,'et_cei') for x in(4.0,7.0)]
# ---- weaving and painting
r=I['weave'];a('et_loo',-7.96,-7.45,yaw=W);a('et_stl',-7.02,-7.45);a('spinw',-7.70,-9.05,yaw=-30);a('st_yrn',-8.25,-8.45);a('hu_bsk',-6.60,-10.45);k=a('et_dsk',-4.80,-9.45,yaw=E);on(k,-.40,.76,.06,'et_lmp');lit();on(k,.25,.76,.05,'st_pal');ch(-5.40,-9.45,W);a('steelsh',-4.72,-7.15,yaw=E);k=top();[on(k,x,y,0,i) for x,y,i in((-.3,.13,'pcrate2'),(.25,.13,'basket'),(-.28,.64,'et_shm'),(.24,.64,'et_shm'),(-.3,1.15,'cansv'),(.05,1.15,'cansv'),(.35,1.15,'jarc'),(-.25,1.65,'basket'),(.25,1.65,'wbas2'))]
a('easel',-5.30,-7.95,yaw=-60);w(r,0,-6.45,1.70,'et_wea') if 0 else None;w(r,2,-7.75,1.65,'a_irises');[c(r,-6.5,z,'et_cei') for z in(-7.3,-9.6)]
# ---- laundry and store
r=I['laun'];a('washer',-3.97,-10.46);on(top(),0,.85,0,'deterg');a('dryer',-3.34,-10.46);a('usink',-2.55,-10.50);a('dryrk',-3.05,-8.88);w(r,1,-9.35,1.55,'tankl');w(r,3,-10.45,1.50,'epanl');a('wbasket',-4.05,-9.75);a('broom',-1.60,-8.66) if 0 else None;c(r,-2.9,-9.6,'et_cei')
# ---- guest bathroom
r=I['bathg'];a('toilet',-3.85,-8.01);a('psink',-2.95,-8.10);w(r,0,-2.95,1.62,'mirr');a('ct_shwr',-3.86,-6.58);a('bmat',-2.95,-7.35);w(r,2,-2.60,1.30,'towbar');a('et_bas',-1.68,-6.42);a('basket',-1.72,-8.05) if 0 else None;c(r,-2.9,-7.2,'et_cei')
# ---- round rooms on the ground
def tur(q):x0,x1,z0,z1=H.R[I[q]][2:6];return I[q],(x0+x1)/2,(z0+z1)/2
r,x,z=tur('gt1');a('rugr2',x,z);a('et_kra',x-1.15,z-.10,yaw=90);a('et_mas',x-.35,z+1.20,yaw=170);k=a('et_nst',x-.05,z-1.46);on(k,0,.60,0,'et_was');a('et_stl',x-.10,z+.05);a('no_mus',x+.55,z+.95,yaw=-145);c(r,x,z,'et_cei')
r,x,z=tur('gt2');a('rugr2',x,z,t=BLU);a('booktall',x,z+1.50,yaw=D,t='#6b4a33');a('beanb',x-.90,z-.15,yaw=80,t=RED);a('et_arm',x+.15,z-1.05,yaw=12);a('ri_pf2',x-.10,z+.55) if 0 else None;a('et_flo',x-.85,z-.98);lit();c(r,x,z,'et_cei')
r,x,z=tur('gt3');a('steelsh',x,z+1.43,yaw=D);k=top();[on(k,u,y,0,i) for u,y,i in((-.28,.13,'pcrate2'),(.25,.13,'pcrate2'),(-.38,.64,'jarp'),(-.12,.64,'jarc'),(.12,.64,'jarr'),(.36,.64,'jarp'),(-.25,1.15,'et_bas'),(.28,1.15,'jarl'),(0,1.65,'basket'))];a('wm_sac',x+.95,z-.10,yaw=E);a('et_jar',x-.15,z-1.25);a('pcrate',x+.55,z-1.10,yaw=-25);a('pcrate',x+.55,z-1.10,y=.25,yaw=-15);c(r,x,z,'et_cei')
r,x,z=tur('gt4');a('rugr2',x,z,t=GRE);k=a('et_rtb',x+.05,z+.05);on(k,0,.415,0,'et_geb');[a('et_stl',x+.05+.78*q,z+.05+.78*s) for q,s in((0,1),(.95,-.35),(-.1,-1))];a('toych',x,z-1.44);on(top(),0,.46,0,'chess') ;c(r,x,z,'et_cei')
# ---- the great hall
H.y=U1;r=I['salon'];a('rugw4',0,-2.35,t='#8f5138')
for s in(-1,1):
    a('et_set',s*2.62,-5.62);k=a('et_rtb',s*2.62,-4.62);on(k,0,.415,0,'et_cof' if s<0 else 'gr_app')
    [a('et_arm',s*(2.75+.42*q),-.55-.02,yaw=180+q*12) for q in(-1,1)] if 0 else a('et_arm',s*3.35,-.52,yaw=180-s*18)
    a('et_arm',s*1.55,-.50,yaw=180+s*14)
k=a('et_rtb',2.45,-.95);on(k,0,.415,0,'chess');k=a('et_rtb',-2.45,-.95);on(k,0,.415,0,'et_hon');a('et_mes',-3.45,-2.05);a('et_kra',3.45,-1.95,yaw=-95)
w(r,0,-2.62,1.85,'a_andes');w(r,0,2.62,1.85,'a_stars');w(r,1,-5.25,1.75,'et_bsk');w(r,3,-5.25,1.75,'et_wea');w(r,1,-1.55,1.70,'a_lion');[c(r,x,-3.0,'et_chd') for x in(-2.0,2.0)];[sc(r,0,x,2.2) for x in(-1.25,1.25)];[sc(r,2,x,2.2) for x in(-1.55,1.55)]
# ---- main bedroom and bathroom
r=I['main'];a('et_bed',-6.45,-4.84);side(-7.66,-5.75);side(-5.24,-5.75);a('et_chs',-6.45,-3.36);a('rugsq',-6.30,-2.15,t='#9c7a55');a('et_war',-4.42,-1.18,yaw=E);k=a('et_dsk',-6.30,-.40,yaw=D);on(k,.45,.76,.05,'et_lmp');lit();on(k,-.10,.76,.05,'books2');ch(-6.30,-1.02,N);a('et_arm',-8.02,-3.35,yaw=75) ;a('et_scr',-4.55,-5.55,yaw=-25) if 0 else None;w(r,1,-2.60,1.75,'a_moon');w(r,3,-4.90,1.65,'mirr');w(r,0,-6.45,1.85,'a_cypr');[c(r,-6.3,z,'et_cei') for z in(-4.3,-1.6)]
r,x,z=tur('ut1');a('lh_tub',x-1.03,z+.02,yaw=W);a('psink',x,z-1.45);w(r,0,x,1.62,'mirr');a('toilet',x+.05,z+1.34,yaw=D);a('rugr2' if 0 else 'bmat',x-.05,z-.05,yaw=90);a('et_bas',x+.85,z-1.10);w(r,0,x+.0,1.0,'towbar') if 0 else None;c(r,x,z,'et_cei')
# ---- library: shelves in two rows, a ladder that rolls
r=I['lib'];T_='#6b4a33'
for y in(0,2.03):
    for u in(4.51,5.42,6.33,7.24,8.14):a('booktall',u,-5.82,y=y,t=T_)
    for v in(-2.30,-1.38,-.47):a('booktall',4.22,v,y=y,yaw=W,t=T_)
    for v in(-3.78,-2.87,-1.96):a('booktall',8.42,v,y=y,yaw=E,t=T_)
a('lr_lad',5.85,-5.28);a('rugr',6.35,-3.05,t='#7f5a3c');k=a('et_rtb',6.35,-3.05);on(k,0,.415,0,'books2');a('et_arm',5.45,-3.35,yaw=75);a('et_arm',7.30,-3.05,yaw=-85);a('et_flo',7.55,-3.85) if 0 else a('et_flo',6.45,-4.15);lit();k=a('et_dsk',6.30,-.40,yaw=D);on(k,.45,.76,.05,'et_lmp');lit();on(k,-.15,.76,.05,'globew');ch(6.30,-1.02,N);[c(r,6.3,z,'et_cei') for z in(-4.6,-1.7)]
r,x,z=tur('ut4');a('rugr2',x,z,t=RED);k=a('et_dsk',x+1.14,z,yaw=E);on(k,-.42,.76,.06,'et_lmp');lit();on(k,.10,.76,.08,'gr_ink');ch(x+.52,z,W);a('booktall',x,z-1.51,t=T_);a('et_arm',x-.35,z+.98,yaw=165);c(r,x,z,'et_cei')
# ---- upstairs gallery
r=I['land'];a('et_set',-1.90,-9.72,yaw=W);a('et_chs',1.98,-9.85,yaw=E);on(top(),.25,.56,0,'et_lmp');lit();on(top()-1,-.25,.56,0,'et_shm');a('rugj2',0,-8.30,yaw=90) ;a('et_jar',-1.90,-6.55);a('booklow',2.08,-6.95,yaw=E,t=T_);w(r,3,-6.95,1.85,'a_ferry');w(r,1,-7.10,1.70,'a_iris8');w(r,1,-9.72,1.80,'sc_wmp');w(r,3,-9.85,1.80,'a_boating');[c(r,0,z,'et_cei') for z in(-7.2,-9.6)]
# ---- blue bedroom
r=I['three'];a('et_sgl',-6.90,-7.29,yaw=D);a('et_sgl',-4.75,-7.29,yaw=D);side(-5.82,-6.36,D);a('rugr',-5.80,-8.75,t=BLU);a('et_war',-2.81,-9.98,yaw=E);k=a('et_dsk',-5.65,-10.44);on(k,.45,.76,.05,'et_lmp');lit();on(k,-.05,.76,.06,'et_boa',90);ch(-5.65,-9.80,D);a('toych',-8.05,-10.50) if 0 else a('toych',-7.35,-10.52);on(top(),.18,.46,0,'bear');a('beanb',-7.85,-8.75,yaw=60,t=BLU);w(r,3,-7.05,1.65,'a_wave');w(r,2,-5.82,1.75,'a_fbat');a('booklow',-2.66,-6.95,yaw=E,t=T_);[c(r,x,-8.5,'et_cei') for x in(-7.1,-4.1)]
r,x,z=tur('ut2');a('psink',x,z+1.45,yaw=D);w(r,2,x,1.62,'mirr');a('toilet',x+.02,z-1.34);a('ct_shwr',x-1.02,z+.02);a('bmat',x+.05,z+.25);a('et_bas',x+.85,z+1.08);c(r,x,z,'et_cei')
# ---- garden bedroom
r=I['two'];a('et_bed',6.05,-7.28,yaw=D);side(4.84,-6.36,D);side(7.26,-6.36,D);a('rugsq',5.95,-9.15,t=None) if 0 else a('rugr',5.75,-9.15,t=GRE);a('et_war',2.81,-9.98,yaw=W);k=a('et_dsk',5.65,-10.44);on(k,.45,.76,.05,'et_lmp');lit();on(k,-.10,.76,.05,'booken');ch(5.65,-9.80,D);a('et_chs',8.28,-7.95,yaw=E);a('mlemt',8.05,-10.25) if 0 else a('mlemt',7.95,-10.35);a('et_arm',3.05,-7.05,yaw=130) ;w(r,3,-7.95,1.65,'a_rosfru');w(r,2,6.05,1.85,'a_sunfl');w(r,1,-6.85,1.65,'et_wea');[c(r,x,-8.5,'et_cei') for x in(4.1,7.1)]
r,x,z=tur('ut3');a('lh_tub',x+1.03,z+.02,yaw=E);a('psink',x,z+1.45,yaw=D);w(r,2,x,1.62,'mirr');a('toilet',x-.05,z-1.34);a('bmat',x+.05,z+.05,yaw=90);a('et_bas',x-.85,z+1.10);c(r,x,z,'et_cei')
# ---- domes on the roof
H.y=U2
r,x,z=tur('rt1');a('easel',x-.75,z-.35,yaw=70);a('et_stl',x-.05,z-.15);k=a('et_nst',x,z-1.46);on(k,0,.60,0,'st_pal');a('easel',x-.20,z+1.15,yaw=165);a('rugr2',x,z,t=OCH);c(r,x,z,'et_cei')
r,x,z=tur('rt2');a('og_tel',x-.55,z-.45,yaw=-140);a('et_arm',x+.25,z+1.05,yaw=170);k=a('et_nst',x-.50,z+1.20,yaw=160) if 0 else None;a('rugr2',x,z,t=BLU);a('globew',x+.75,z-1.10);c(r,x,z,'et_cei')
r,x,z=tur('rt3');ch(x+.55,z-.10,-90) if 0 else ch(x+.10,z+.05,90);k=a('et_nst',x+1.18,z+.10,yaw=E);on(k,0,.60,0,'binoc');k=a('et_nst',x-.05,z+1.44,yaw=D);on(k,0,.60,0,'th_nbk');a('et_stl',x+.10,z-1.15);a('rugr2',x,z,t=GRE);c(r,x,z,'et_cei')
r,x,z=tur('rt4');k=a('et_rtb',x+.15,z+.10);on(k,0,.415,0,'hm_tea');[a('ky_zab' if 0 else 'et_stl',x+.15+.80*q,z+.10+.80*s) for q,s in((.95,.3),(-.25,1),(.1,-1))];a('rugr2',x,z,t=RED);c(r,x,z,'et_cei')
# ---- roof terrace
r=I['roof'];k=a('et_rtb',-4.6,-5.0);on(k,0,.415,0,'et_cof');a('et_set',-4.6,-6.15);a('et_arm',-3.35,-4.75,yaw=-80);a('et_arm',-5.85,-4.75,yaw=80);a('hammk',4.6,-3.2,yaw=15);a('je_sol',6.0,-9.55);[a(i,x,z) for i,x,z in(('mlemt',-7.9,-4.0),('mlemt',7.9,-5.4),('mlemt',-2.9,-.75),('mherb',2.9,-.62),('potcl',3.4,-.62),('potcl',-3.5,-.62))];a('tu_gbn',0,-.75,yaw=D)
[(a('bolla',x,z),lit()) for x,z in((-7.9,-6.6),(7.9,-3.0),(-1.6,-.70),(1.6,-.70))]
# ---- stair tower
H.y=0
for q,y in(('stg',0),('st1',U1),('cap',U2)):
    H.y=y;r=I[q];w(r,2,1.35,1.95,'et_sco');lit()
H.y=0;r=I['stg'];c(r,1.95,-15.2+.0,'et_cei') if 0 else None
H.y=U3;r=I['watch'];c(r,0,-13.33,'et_cei');a('et_stl',1.95,-15.25);a('et_stl',-1.95,-15.25);a('globew' if 0 else 'et_jar',1.95,-11.40)
# ---- outdoors on the ground, and the balcony
H.y=0;F_=.745
for x in(-1.25,1.25):a('et_lan',x,F_,2.15,0,wl=0,ab=True);lit()
a('mlemt',-3.0,1.35);a('mlemt',3.0,1.35);a('potcl',-2.2,2.15);a('potcl',2.2,2.15)
B_=-10.8-.745
r=I['court'];a('et_lan',6.45,B_,2.15,180,wl=2,ab=True);lit();a('jo_tnk',7.45,-12.15,yaw=E);a('mherb',4.25,-12.0);a('et_jar',3.95,-13.55);a('pcrate',4.15,-12.75,yaw=90);a('barro',7.35,-13.45,yaw=-60) if 0 else None;a('compo',7.35,-13.45) if 0 else None
r=I['gard'];a('et_lan',-6.45,B_,2.15,180,wl=2,ab=True);lit();a('et_brz',-4.25,-12.1);k=a('et_rtb',-7.10,-12.75);on(k,0,.415,0,'et_was' if 0 else 'gr_app');[a('et_stl',-7.10+x,-12.75+z) for x,z in((.62,.55),(-.45,.72),(.25,-.80))];a('potcl',-4.0,-13.5)
H.y=U1;a('et_lan',-1.47,.705,U1+2.15,0,wl=0,ab=True);lit();a('et_arm',1.45,1.15,yaw=-25) ;a('potcl',-1.85,1.30);a('potcl',-1.45,1.35)
H.doors(('drwbrd','#8a6a4e'),('drwbrd','#8a6a4e'),('drwbrd','#8f6f54'))
H.save()
