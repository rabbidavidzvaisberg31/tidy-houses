"""Furnishes the West African earthen town house -> site/start_djen.json"""
from startlib import *
H=House('djen');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.Y1;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
RD,OC,CR,GN,BL,PL='#b5533a','#c98a3a','#e9dcc0','#5f7a5a','#4a6a8c','#7a4a5c';YE,TE,RE,GR='#e0a52e','#2f7a8c','#c8402f','#3f8a56'
IN_=[q[0] for q in H.R[:13]]
for q in IN_:H.paint(q,['plast','#e6cfae'])
for k,v in dict(entry='#dcbf98',shop='#d9c39e',store='#dcc5a2',sit='#e9c9a2',bath='#efe6d2',bathu='#efe6d2',kitchen='#f0e2c6',kids='#dfe3cf',salon='#f0dcbc',study='#dfcfae',main='#e8c6a8').items():H.paint(k,['plast',v])
FL=dict(bath=['hexa','#efe6d4'],bathu=['hexa','#efe6d4'],store=['concr','#d0b490'],front=['limest','#c49c74'],court=['limest','#c9a47c'],back=['limest','#c49c74'])
for q in H.R:H.S[q[0]+'.5']=FL.get(q[0],['terra','#d8a880'])
H.ceil(' '.join(IN_),['plast','#dcc39c'])
H.S.update({'ext.0':['plast','#c49a70'],'ext.1':['plast','#cfa880'],'ext.2':['plast','#b8926c'],'ext.3':['limest','#b89470'],'ext.4':['paint','#5c4029'],'ext.6':['concr',None]})
def shelf(x,z,yaw,rows):k=a('dj_shl',x,z,yaw=yaw);[on(k,*r) for r in rows]
# ---- street side: the vestibule, the tailor, stores and pumps
r=I['entry'];a('dj_mat',.15,5.75,yaw=90) if 0 else a('dmat',0,6.25);k=a('dj_can',-1.15,3.62);a('dj_cha',-1.05,6.12,yaw=150,t=TE);a('dj_stl',1.20,6.20);a('dj_bsk',1.10,3.50) if 0 else a('dj_stl',1.18,5.62,t='#7a4530');w(r,1,5.70,1.65,'hooks');c(r,0,4.8,'dj_pnd');w(r,0,-.55,1.70,'dj_cot') if 0 else None
r=I['shop'];a('treadl',-4.32,6.22,yaw=D);a('dj_stl',-4.32,5.62);k=a('dj_din',-3.55,4.35);on(k,-.35,.75,.05,'dj_sew',10);on(k,.55,.75,-.15,'dj_sew',200);on(k,.15,.75,.22,'dj_lmp');lit();a('dr_frm',-2.15,6.10,yaw=200);a('dr_frm',-2.85,6.18,yaw=170)
shelf(-5.22,4.95,W,[(-.20,.133,0,'dj_sew'),(-.18,.633,0,'dj_sew'),(.26,.133,0,'gr_bas'),(.25,.633,0,'gr_bas'),(-.1,1.133,0,'dj_sew')]);a('dj_cst',-3.0,3.47);w(r,0,-3.9,1.55,'ri_mir') if 0 else None;a('dj_bsk',-4.95,3.50);c(r,-3.5,4.9,'dj_pnd');a('hn_fan',-1.92,3.50,yaw=-40)
r=I['store'];a('boilr',4.85,3.57);a('ptank',3.75,3.50);w(r,0,2.85,1.5,'epanl');a('usink',2.05 if 0 else 5.10,4.65,yaw=E);a('dj_jar',5.0,6.15);a('dj_jar',4.25,6.20);a('dj_bsk',3.40,6.34,yaw=D);shelf(2.30,6.41,D,[(-.20,.133,0,'pcrate'),(.24,.133,0,'toolb'),(-.20,.633,0,'gr_bas'),(.22,.633,0,'je_olw'),(0,1.133,0,'pcrate2')]);a('broom',1.80 if 0 else 1.78,3.35);c(r,3.5,5.0,'ky_bul')
# ---- round the court
r=I['sit'];a('dj_sof',-4.96,.62,yaw=W,t=BL);a('dj_so1',-3.55,-.66,t=RD);k=a('dj_low',-3.62,.72);on(k,0,.36,.02,'dj_tea',90);a('dj_mat',-3.45,.80,yaw=90);a('dj_cha',-3.25,2.45,yaw=190,t=YE);k=a('dj_stl',-4.95,2.05);on(k,0,.32,0,'dj_lmp');lit();a('dj_kor',-4.85,2.72,yaw=140) if 0 else a('psnake',-5.05,2.72);w(r,1,.62,1.88,'dj_cot');c(r,-3.7,.9,'dj_pnd');a('dj_bsk',-5.02,-.82) if 0 else None
r=I['bath'];a('ct_shwr',-4.96,-2.86);a('toilet',-3.78,-2.98);k=a('washer',-4.98,-1.56,yaw=D);on(k,0,.85,0,'deterg');a('pr_wst',-3.35,-1.52,yaw=D);a('bmat',-3.35,-2.15);a('wbasket',-4.35,-1.45);w(r,0,-2.55,1.35,'towbar');c(r,-3.7,-2.25,'ko_cei')
r=I['stair'];a('dj_cst',2.91,1.55,yaw=W);a('dj_jar',5.0,-2.84);w(r,3,2.6 if 0 else -2.75,1.85,'sconu');lit();a('dj_mat',3.5,-1.0,yaw=90);c(r,3.5,-.6,'dj_pnd');a('shoer',2.84,2.68,yaw=W);w(r,1,1.55,1.70,'hooks')
r=I['kitchen'];a('sb_stv',-5.08,-5.36,yaw=W);w(r,1,-5.36,2.34,'khood');k=a('kbase',-5.05,-4.79,yaw=W,t='#8a5a34');on(k,0,.90,0,'jarr');k=a('kbase',-5.05,-5.93,yaw=W,t='#8a5a34');on(k,.05,.90,0,'caniset',90);a('ri_fri',-5.00,-3.92 if 1 else 0,yaw=W) if 0 else a('fridge',-4.90,-3.84,yaw=D);a('ct_sink',-4.10,-6.56);k=a('dj_din',-1.98,-5.42);on(k,-.45,.75,0,'qu_man');on(k,.35,.75,.05,'dj_cal',20);[a('je_cha',-1.98+x,-5.42+s*.70,yaw=N if s<0 else D) for s in(-1,1) for x in(-.42,.42)];a('dj_wdr',-.60,-6.20,yaw=E);a('dj_can',-.66,-4.30);a('dj_bsk',-3.95,-3.70,yaw=D);c(r,-1.98,-5.42,'dj_pnd');c(r,-4.0,-5.0,'ko_cei')
r=I['kids'];a('dj_be1',4.34,-6.34,yaw=E);a('dj_be1',4.34,-4.00,yaw=E);k=a('dj_stl',5.12,-5.17);on(k,0,.32,0,'dj_lmp');lit();a('dj_wdr',.14,-5.95,yaw=W);a('desk',2.45,-6.56);a('je_cha',2.45,-5.95,yaw=D);k=a('dj_low',2.05,-4.75);on(k,0,.36,0,'wr_owa');[a('dj_stl',2.05+x,-4.75,t=t) for x,t in((-.72,None),(.72,'#b5714a'))];a('dj_mat',2.05,-4.75);a('wr_wir',.50,-4.10,yaw=60);k=a('toych',-.02+.55,-3.78 if 0 else -6.62);on(k,0,.46,0,'bear');c(r,2.3,-5.1,'dj_pnd');a('hn_fan',5.05,-4.85) if 0 else None
a('ball',1.15 if 0 else .25,-3.72)
# ---- upstairs
H.y=U;r=I['salon'];a('dj_sof',-3.45,6.18,yaw=D,t=OC);a('dj_sof',-1.38,6.18,yaw=D,t=OC);a('dj_so1',-4.98,5.55,yaw=W,t=RD);k=a('dj_low',-3.45,5.05);on(k,0,.36,0,'dj_cal');k=a('dj_low',-1.55,5.05);on(k,0,.36,0,'dj_tea');a('dj_mat',-3.45,4.95);a('dj_mat',-1.35,4.95);[a('dj_cha',x,4.05,yaw=y,t=t) for x,y,t in((-3.25,10,TE),(-1.55,-8,RE))];a('dj_kor',.90,3.72,yaw=-20);a('dj_stl',.30,3.62);k=a('dj_stl',-.05,6.25);on(k,0,.32,0,'dj_lmp');lit();a('psnake',1.12,6.22);w(r,1,4.35,1.60,'dj_cot');[c(r,x,4.9,'dj_pnd') for x in(-3.6,-.9)]
r=I['study'];a('desk',3.40,6.25,yaw=D);on(top(),.35,.75,0,'globew');a('dj_cha',3.40,5.55,yaw=N,t=GR);[a('ri_bks',5.18,z,yaw=E) for z in(5.75,4.42)];a('ri_bks',4.35,3.42);a('dj_so1',2.15,6.16 if 1 else 0,yaw=D,t=GN);k=a('dj_stl',1.95,3.50);on(k,0,.32,0,'globew') if 0 else on(k,0,.32,0,'dj_lmp');lit();a('dj_mat',3.35,4.75);c(r,3.3,4.9,'dj_pnd')
r=I['main'];a('dj_bed',-3.10,.95,yaw=E);[on(a('dj_stl',-2.32,z),0,.32,0,'dj_lmp') and lit() for z in(-.12,2.02)];a('dj_wdr',-3.30,-.80);a('dj_cst',-3.10,2.78,yaw=D);a('dj_mat',-4.45,.9,yaw=90) if 0 else a('rugj2',-4.45,1.0,yaw=90);w(r,1,1.0,1.55,'dj_cot');a('dj_cha',-4.95,2.0,yaw=110,t=OC);a('dj_bsk',-4.98,-.15,yaw=W);c(r,-3.9,.9,'dj_pnd')
r=I['bathu'];a('tub',-4.48,-2.80);a('pr_wst',-2.34,-1.72,yaw=E);a('toilet',-3.35,-1.56,yaw=D);a('bmat',-4.35,-2.15);a('wbasket',-3.38,-3.08);w(r,1,-1.75,1.35,'towbar');c(r,-3.7,-2.2,'ko_cei')
r=I['stairu'];a('dj_jar',4.95,2.55);w(r,3,2.3,1.85,'sconu');lit();a('dj_bsk',2.86,2.45 if 0 else .68,yaw=W);c(r,3.5,.0,'dj_pnd')
# ---- the terrace, the court, the doorsteps
r=I['terr'];a('dj_sof',-4.68,-5.35,yaw=W,t=RD);k=a('dj_low',-3.45,-5.35);on(k,0,.36,0,'dj_tea',90);a('dj_mat',-3.5,-5.35,yaw=90);[a('dj_cha',x,z,yaw=y,t=t) for x,z,y,t in((-2.45,-4.85,-115,YE),(-2.45,-5.95,-65,TE))];a('gm_foos',.35,-5.35);a('je_lin',3.35,-5.0);a('jo_tnk',4.55,-6.10);a('potcl',1.9,-6.35);a('polive',2.25,-6.20) if 0 else a('paloe',2.35,-6.35);a('dj_bsk',-1.6,-3.72,yaw=0)
for x,wl in((-4.0,0),(4.45,0)):pass
w(r,2,-3.75,2.05,'lantw');lit();w(r,2,4.35,2.05,'lantw');lit()
H.y=0;r=I['court'];a('dj_mor',-1.42,2.52);a('dj_cal',-.72,2.72);a('polive',2.02,2.52);a('dj_can',-.25,-2.98);a('dj_sto',-.02 if 0 else .85,-1.15);k=a('dj_stl',.28,-1.05);[a('dj_cha',x,z,yaw=y,t=t) for x,z,y,t in((-1.38,-.55,70,YE),(-1.38,-1.45,95,RE),(1.95,1.35,-90,TE))];a('dj_stl',-.75,-.95);w(r,1,1.75,2.05,'lantw') ;lit();w(r,3,.75,2.10,'lantw');lit()
r=I['back'];w(r,2,.68,1.95,'lantw');lit();r=I['front'];w(r,0,.90,1.95,'lantw');lit()
DO='#8a6a48';J=lambda a,b:tuple(sorted((I[a],I[b])))
H.doors(('drtud',DO),('drwbrd','#8a5f3a'),('drwbrd','#9a6b42'),extra={J(q,'court'):('drwbrd','#8a5f3a') for q in('kitchen','kids')})
H.save()
