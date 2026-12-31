"""Furnishes the Persian courtyard house -> site/start_persi.json"""
from startlib import *
H=House('persi');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,YC,YK=H.M.U,H.M.YC,H.M.YK;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
OK,WN,IV,TQ,SG,RO='#b98f62','#7d5b3e','#f1e7d2','#3f7f80','#7f8a63','#b0705a'
def cells(k,W_,*rows):   # things in the cells of a niche wall: (foot, [ids])
    for y,q in rows:
        for j,e in enumerate(q):e and on(k,-W_/2+W_*(j+.5)/len(q),y,.03 if e=='gr_bas' else 0,e,yaw=(5,-7,3,-4)[j%4])
def nic(x,z,yaw,lo,mid,hi):k=a('pe_nic',x,z,yaw=yaw);cells(k,1.70,(.22,lo),(1.14,mid),(1.90,hi));return k
def nis(x,z,yaw,e,hi=(None,)*3):k=a('pe_nis',x,z,yaw=yaw);e and on(k,0,.42,0,e);cells(k,.80,(1.90,hi));return k
STEEL=(.13,.64,1.15,1.65)
def shelf(x,z,yaw,*rows):
    k=a('steelsh',x,z,yaw=yaw)
    for y,q in zip(STEEL,rows):[on(k,-.51+1.02*(n+.5)/len(q),y,0,e) for n,e in enumerate(q)]
def nst(x,z,yaw):a('hv_nst',x,z,yaw=yaw,t=WN);on(top(),0,.58,0,'pe_lal');lit()
# ---- entry room and turned passage
r=I['entry'];a('dmat',0,8.62);a('shoer',-1.33,7.45,yaw=W);k=a('pe_che',0,6.60);on(k,.30,.56,0,'pe_vas');on(k,-.30,.56,0,'pe_box');w(r,0,0,1.72,'pe_til');c(r,0,7.65,'hv_lan')
r=I['dalan'];a('pe_run',2.27,7.02);a('pe_jar',2.60,8.66);w(r,3,7.45,1.55,'hv_mir',t=WN);c(r,2.27,8.32,'hv_cei');c(r,2.27,5.58,'hv_cei')
# ---- guest bathroom
r=I['bathg'];a('lh_toi',-1.17,5.62,yaw=W);a('lh_van',.05,5.89,yaw=D,t=IV);w(r,2,.05,1.72,'hv_mir',t=WN);a('bmat',.05,5.25);w(r,0,.95,1.25,'towbar');c(r,0,5.5,'hv_cei')
# ---- kitchen
r=I['kitchen'];a('lh_frg',-6.60,8.50,yaw=W);[a('lo_bas',x,8.66,yaw=D,t=OK) for x in(-5.90,-4.32,-3.70,-3.08)];k=top();a('lh_snk',-5.12,8.66,yaw=D);on(k,0,.90,0,'pe_pmg');on(k-1,0,.90,0,'jarp');on(k-3,0,.90,0,'bread')
a('lh_rge',-2.02,7.30,yaw=E);lit();w(r,3,7.30,2.20,'hoodk');a('lo_bas',-1.96,6.45,yaw=E,t=OK);k=top();on(k,0,.90,0,'uz_jug');a('lo_bas',-1.96,8.14,yaw=E,t=OK);a('hv_cup',-6.70,6.70,yaw=W,t=WN)
k=a('hv_tab',-4.45,6.75,t=WN);on(k,-.42,.76,0,'pe_san');on(k,.45,.76,0,'pe_pol');[a('hv_mch',-4.45+q,6.75+s*.72,yaw=N if s<0 else D,t=OK) for q in(-.5,.5) for s in(-1,1)];a('je_spk',-6.60,5.40,yaw=W);c(r,-5.66,6.95,'hv_lan');c(r,-2.98,6.95,'hv_lan')
# ---- stair hall
r=I['stair'];a('sp_pot',6.72,5.20);w(r,3,5.60,1.55,'hv_mir',t=WN);a('pe_jar',6.66,8.66);c(r,3.50,5.45,'hv_cei');c(r,6.35,5.45,'hv_cei')
# ---- dining room
r=I['dining'];a('pe_rgb',-5.45,1.90);k=a('hv_tab',-5.45,1.90,yaw=90,t=WN);[a('hv_chr',-5.45+s*.72,1.90+z,yaw=W if s<0 else E,t=SG) for s in(-1,1) for z in(-.62,0,.62)];on(k,0,.76,0,'pe_pol');on(k,-.62,.76,.02,'pe_pmg');on(k,.62,.76,0,'pe_tea')
nic(-6.83,1.90,W,('gr_bas','pe_jar' if 0 else 'ct_jarf','gr_bas','ct_jarf'),('pe_box','ct_jarf','bookr'),(None,'pe_vas' if 0 else 'ct_jarf',None,None));c(r,-5.45,1.90,'pe_lus');lit() if 0 else None;c(r,-5.45,4.2,'hv_cei')
# ---- winter room: everyone round the warm table, colored light on the floor
r=I['winter'];a('pe_kor',-5.02,-2.62);k=a('pe_che',-4.55,-4.60);on(k,0,.56,0,'pe_sam');w(r,1,-2.62,1.72,'pe_til');a('gr_bas',-4.15,-.72);c(r,-5.02,-1.75,'hv_lan');c(r,-5.02,-3.70,'hv_cei')
# ---- mirror room for guests
r=I['mirror'];a('pe_rug',5.40,1.95);a('hv_set',6.60,1.95,yaw=E,t=TQ);k=a('pe_tab',5.45,1.95);on(k,0,.36,0,'pe_tea');a('hv_arm',5.45,.55,t=IV);a('hv_arm',5.45,3.35,yaw=D,t=IV);w(r,3,1.95,1.85,'pe_mir');a('hv_low',6.62,.42,t=WN);on(top(),0,.32,0,'pe_lal');lit();a('hv_low',6.62,3.48,t=WN);on(top(),0,.32,0,'pe_vas');c(r,5.45,1.95,'pe_lus');c(r,5.45,4.1,'hv_cei')
# ---- study
r=I['study'];a('pe_ru1',5.25,-2.62);a('pe_fir',6.78,-2.62,yaw=E);lit();k=a('hv_dsk',4.75,-2.62,yaw=E,t=WN);a('hv_cus',4.22 if 0 else 4.24,-2.62,t=TQ);a('hv_arm',6.05,-4.05 if 0 else -1.20,yaw=215,t=SG);nis(4.62,-4.77,N,'books',('bookr2','bookr2' if 0 else None,'bookr2'));nis(6.42,-.57,D,'bookr',(None,)*3);a('pe_set',4.30,-.90,yaw=140);c(r,5.2,-1.6,'hv_lan');c(r,5.2,-3.9,'hv_cei')
# ---- main bedroom, dressing room, bathroom
r=I['main'];a('pe_ru1',-4.95,-7.55);a('pe_bed',-5.90,-7.55,yaw=W,t=WN);nst(-6.75,-8.66,W);nst(-6.75,-6.44,W);w(r,1,-7.55,1.85,'uz_su2') if 0 else w(r,1,-7.55,1.72,'pe_til');c(r,-5.45,-7.40,'pe_lus');c(r,-5.0,-9.3,'hv_cei')
r=I['dress'];a('hv_cup',-6.70,-11.25,yaw=W,t=WN);w(r,3,-11.0,1.40,'hv_mir',t=WN);k=a('gr_bas',-5.75,-10.2,yaw=90);c(r,-6.2,-10.9,'hv_cei')
r=I['bathm'];a('lh_tub',-4.52,-11.58);a('lh_toi',-1.44,-11.62,yaw=E);a('lh_van',-3.05,-10.17,yaw=D,t=IV);w(r,2,-3.05,1.72,'hv_mir',t=WN);a('ct_shwr',-1.53,-10.33,yaw=E);a('bmat',-3.05,-10.95);w(r,1,-10.55,1.25,'towbar');c(r,-3.2,-10.9,'hv_cei')
# ---- music room
r=I['music'];a('pe_rug',5.45,-7.45);a('pe_ps2',6.52,-7.75,yaw=E);a('pe_psh',4.40,-7.95,yaw=W);k=a('pe_tab',5.45,-7.80);on(k,0,.36,0,'pe_bac');a('pe_set',6.60,-9.30,yaw=215);w(r,3,-7.75,1.65,'uz_dru');nis(4.62,-9.63,N,'bookr',(None,)*3);c(r,5.45,-7.40,'pe_lus')
r=I['hallb'];w(r,2,4.62,1.62,'pe_til');c(r,2.08,-10.55,'hv_cei');c(r,6.0,-10.95,'hv_cei')
# ---- summer hall, porch, gallery, terraces
r=I['talar'];a('pe_tak',0,-8.96);a('pe_rgb',0,-6.95,yaw=90);k=a('pe_tab',0,-7.05);on(k,.12,.36,.10,'pe_sam');a('hv_arm',-1.15,-6.75,yaw=W,t=IV);a('hv_arm',1.15,-6.75,yaw=E,t=IV);[a('pe_jar',s*1.55,-9.45) for s in(-1,1)];c(r,0,-7.65,'hv_lan')
r=I['porch'];a('hv_set',.18,4.36,yaw=D,t=SG);[a('je_ger',x,3.52) for x in(-1.62,1.62)];c(r,-1.6,4.1,'hv_lan');c(r,1.6,4.1,'hv_lan')
H.y=YK;a('pe_how',0,-.87);a('pe_fig',-3.27,-.87,yaw=90);a('pe_pom',3.27,-.87,yaw=90);a('je_ger',-1.55,2.80);a('je_ger',1.55,2.80)
r=I['court'];[w(r,s,z,2.05,'hv_sco') for s in(1,3) for z in(-2.0,.25) if 0]
H.y=U;a('pe_ps2',-2.55,4.24,yaw=D);on(top(),.0,.10,.12,'pe_tea') if 0 else None;a('je_ger',2.4,4.42,yaw=D);r=I['galu'];c(r,-1.8,4.1,'hv_lan');c(r,1.8,4.1,'hv_lan')
a('pe_tak',-5.75,-3.30,yaw=90);a('je_ger',-6.35,-1.10);a('hv_arm',5.0,-2.2,yaw=60,t=IV);a('hv_arm',5.0,-3.6,yaw=120,t=IV);a('pe_tab',5.95,-2.9);on(top(),0,.36,0,'pe_pmg');a('je_pom',6.2,-1.2) if 0 else a('je_ger',6.35,-1.10)
# ---- upstairs
r=I['hallu'];a('pe_jar',6.68,8.68);w(r,1,7.6,1.45,'hv_mir',t=WN);c(r,3.42,5.45,'hv_cei');c(r,6.5,5.45,'hv_cei')
r=I['passu'];a('pe_run',.30,5.43,yaw=90);c(r,-1.55,5.43,'hv_cei');c(r,1.6,5.43,'hv_cei')
r=I['bathu'];a('ct_shwr',-1.88,8.58,yaw=W);a('lh_toi',-.36,8.66,yaw=D);a('lh_van',-.27,7.25,yaw=E,t=IV);w(r,3,7.25,1.66,'hv_mir',t=WN);a('bmat',-1.12,8.30);w(r,1,7.3,1.25,'towbar');c(r,-1.15,7.5,'hv_cei')
r=I['sew'];a('treadl',1.52,8.70,yaw=D);a('hv_mch',1.52,8.02,yaw=N,t=OK);a('hv_cup',.44,7.45,yaw=W,t=WN);k=a('pe_che',2.62,7.45,yaw=E);on(k,0,.56,0,'uz_kur');a('gr_bas',2.62,8.55,yaw=E);c(r,1.52,7.5,'hv_cei')
r=I['bala'];a('pe_rug',-4.75,7.20,yaw=90);a('pe_ps2',-4.75,8.52,yaw=D);a('pe_ps2',-6.52,7.25,yaw=W);k=a('pe_tab',-4.80,7.25);on(k,0,.36,0,'pe_bac');nic(-2.61,7.55,E,('gr_bas','gr_bas','gr_bas','gr_bas'),('books','pe_box','bookr'),('bookr2','books2','bookr2','ct_jarf'));k=a('hv_low',-6.62,8.62,t=WN);on(k,0,.32,0,'pe_lal');lit();a('psnake',-6.68,5.35);c(r,-4.80,7.25,'pe_lus')
r=I['three'];[a('pe_be2',-5.90,z,yaw=W,t=OK) for z in(3.05,.95)];k=top();on(k,-.25,.62,-.2,'bear');nst(-6.75,2.0,W);a('pe_ru1',-4.55,2.0) if 0 else a('pe_ru1',-4.72,2.0);nis(-4.52,-.17,N,'bookr',('bookr2',None,'bookr2'));c(r,-5.4,2.0,'hv_lan');c(r,-5.4,4.2,'hv_cei')
r=I['four'];a('pe_bed',5.90,2.0,yaw=E,t=OK);nst(6.75,3.12,E);nst(6.75,.88,E);a('pe_ru1',4.72,2.0);nis(4.52,-.17,N,'pe_vas' if 0 else 'books',(None,'ct_jarf',None));c(r,5.4,2.0,'hv_lan');c(r,5.4,4.2,'hv_cei')
# ---- cellar
H.y=YC
r=I['celh'];a('pe_jar',6.68,-11.68);a('gr_bas',1.40,-11.7) if 0 else None;c(r,1.6,-10.45,'hv_cei');c(r,6.4,-10.45,'hv_cei')
r=I['sard'];a('pe_hos',0,-7.40);a('pe_tak',-2.55,-9.02);a('pe_ps2',3.24,-7.40,yaw=E);a('pe_rgb',0,-7.40) if 0 else None;k=a('pe_tab',-2.35,-5.75);on(k,0,.36,0,'pe_pmg');[a('pe_psh',x,-5.50,yaw=D) for x in(-3.18,) if 0];a('pe_jar',3.40,-5.40);c(r,-1.15,-5.9,'hv_cei');c(r,1.15,-5.9,'hv_cei');c(r,-1.15,-9.0,'hv_cei');c(r,1.15,-9.0,'hv_cei')
r=I['mech'];k=a('washer',-6.60,-9.42);a('dryer',-5.94,-9.42);on(k,0,.85,0,'deterg');a('usink',-5.10,-9.45);a('wheat2',-6.68,-5.36,yaw=D);shelf(-6.72,-7.60,W,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('wbasket','gbox'),('wire',));w(r,2,-4.5,1.45,'epanl');c(r,-5.4,-7.3,'hv_cei')
r=I['store'];shelf(6.72,-6.30,E,('je_spk',) if 0 else ('gr_bas','gr_bas'),('jarp','jarp','jarp','jarp'),('uz_mel','jarp','jarp'),('gr_bas',));shelf(6.72,-7.60,E,('gr_bas','gr_bas'),('jarp','jarp','jarp','jarp'),('jarp','jarp','jarp'),('gr_bas',));a('je_spk',4.35,-6.0,yaw=W);a('je_spk',4.35,-7.0,yaw=W);a('hv_wat',4.65,-9.42);c(r,5.4,-7.4,'hv_cei')
MB='marbt'
H.floor(entry='brick',dalan='brick',bathg=MB,kitchen='terra',stair='brick',dining='terra',winter='terra',mirror=MB,study='terra',main='terra',dress='terra',bathm=MB,music='terra',hallb='brick',hallu='terra',passu='terra',bala='terra',bathu=MB,sew='terra',three='terra',four='terra',celh='slate',sard='brick',mech='concr',store='concr',front='brick',court='brick',talar='terra',porch='brick',galu='terra',terl='brick',terr='brick',back='brick')
for q in 'entry dalan stair hallb sard front court porch terl terr back'.split():H.S[q+'.5']=['brick','#dcb488']
P_=lambda r,t:H.paint(r,['paint',t])
P_('entry dalan stair hallb hallu passu','#f2e7d0');P_('bathg bathm bathu','#d3e2df');P_('kitchen','#f4ead6');P_('dining','#e3ddc4');P_('winter','#ecd9bd');P_('mirror','#e6ecea');P_('study','#d9dfca');P_('main','#cfdedd');P_('music','#ead7c4');P_('dress sew','#f0e6d4');P_('bala','#dfe6d6');P_('three','#f0dfba');P_('four','#d8e0e6');P_('celh mech store','#e9dfc9');P_('sard','#efe2c6')
H.ceil(' '.join(q[0] for q in H.R[:25]),['paint','#f6efe0'])
CL_=['sandp','#d2ae80'];BR=['brick','#dcb488']
for q in H.R[25:]:H.S[q[0]+'.4']=CL_
for i in(0,2):H.S[f'ext.{i}']=CL_
H.S['ext.1']=BR;H.S['ext.3']=['brick','#c99a72'];H.S['ext.4']=['paint','#f0e4cb']
H.doors(('drwdia','#8a6a4c'),('drwbrd','#8a6a4c'),('drwbrd','#a5835c'))
H.save()
