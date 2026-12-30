"""Furnishes the Tashkent courtyard house -> site/start_tashk.json"""
from startlib import *
H=House('tashk');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.U;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
SZ={e['id']:e['s'] for e in __import__('json').load(open('site/catalog.json'))}
IV,RU,BL,YE,GN,OK='#f1e7d2','#a8452f','#2f5d7c','#d9a441','#4f7a5c','#b98f62'
def nic(x,z,yaw,*rows,i='uz_nic',Y=(.20,.90,1.42,1.94),W_=1.70):   # an arched niche wall with something in the cells
    k=a(i,x,z,yaw=yaw)
    for y,q in zip(Y,rows):
        n=len(q)
        for j,e in enumerate(q):e and on(k,-W_/2+W_*(j+.5)/n,y,.0,e,yaw=(5,-7,3,-4)[j%4])
    return k
STEEL=(.13,.64,1.15,1.65)
def shelf(x,z,yaw,*rows):
    k=a('steelsh',x,z,yaw=yaw)
    for y,q in zip(STEEL,rows):[on(k,-.51+1.02*(n+.5)/len(q),y,0,e) for n,e in enumerate(q)]
def chair(x,z,yaw,t=OK):return a('hv_mch',x,z,yaw=yaw)
# ---- entry passage: shoes come off here, and there is water to wash your hands
r=I['entry'];a('dmat',0,8.45);a('shoer',-1.03,7.45,yaw=W);k=a('hv_low',.86,6.55,t=OK);on(k,0,.32,0,'uz_jug');w(r,3,7.55,1.55,'hv_mir',t=OK);c(r,0,7.6,'hv_lan');c(r,0,5.2,'hv_cei')
# ---- guest room: quilts round a low table, a great embroidered hanging, a painted chest
r=I['guest'];a('uz_pal',-5.45,6.7,yaw=90);a('uz_kol',-5.60,6.7,yaw=W);k=a('uz_das',-5.45,6.7,yaw=W);on(k,-.38,.34,0,'uz_tea');on(k,.22,.34,0,'uz_non');w(r,1,6.6,1.62,'uz_suz')
[a('uz_bol',x,z,yaw=y) for x,z,y in((-6.72,6.2,90),(-6.72,7.3,90))] if 0 else None
k=a('uz_san',-2.30,8.70,yaw=D);on(k,-.28,.52,0,'ct_lamp');lit();on(k,.25,.52,0,'ct_jarf');nic(-1.55,7.75,E,('basket','basket') if 0 else ('ct_jarf',),('ps_bqt',) if 0 else ('uz_mel',),('hv_wat',) if 0 else (),i='uz_nis',Y=(.20,.96),W_=.70);a('hv_arm',-3.75,8.45,yaw=D,t=RU);a('hv_arm',-3.45,4.75,yaw=-20,t=GN) if 0 else None;c(r,-5.4,6.7,'hv_lan');c(r,-2.7,6.7,'hv_lan')
# ---- stair hall
r=I['stair'];k=a('uz_san',6.55,5.35,yaw=E);on(k,0,.52,0,'gr_bas');w(r,2,3.6,1.55,'uz_su2');a('uz_pa2',3.2,5.5,yaw=90) if 0 else None;c(r,3.4,5.55,'hv_cei');c(r,6.2,5.5,'hv_cei')
# ---- guest bathroom
r=I['bathg'];a('lh_toi',2.62,8.66,yaw=D);a('lh_van',3.62,7.45,yaw=E,t=IV);w(r,3,7.45,1.68,'hv_mir',t=OK);a('ct_shwr',1.78,8.55,yaw=W);a('bmat',1.78,7.78);w(r,1,7.1,1.25,'towbar');c(r,2.6,7.5,'hv_cei')
# ---- laundry and utility room
r=I['mech'];k=a('washer',4.42,8.66,yaw=D);a('dryer',5.08,8.66,yaw=D);on(k,0,.85,0,'deterg');a('usink',5.90,8.70,yaw=D);a('wheat2',6.68,8.62,yaw=D);shelf(6.72,7.30,E,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('wbasket','gbox'),('wire',));w(r,1,7.3,1.45,'epanl');c(r,5.5,7.5,'hv_cei')
# ---- winter porch: the dining room, with chairs for those who like them
r=I['dahliz'];k=a('hv_tab',-5.10,-2.25,yaw=90,t=OK);[a('hv_chr',-5.10+s*.72,-2.25+z,yaw=W if s<0 else E,t=RU) for s in(-1,1) for z in(-.62,.0,.62)];on(k,0,.76,0,'uz_osh');on(k,-.62,.76,.05,'uz_non');on(k,.62,.76,0,'uz_tea')
nic(-5.35,-4.06,N,('gr_bas','basket' if 0 else 'ct_jarf','gr_bas'),('sc_bow' if 'sc_bow' in SZ else 'uz_tea','ct_jarf','uz_tea') if 0 else ('ct_jarf',None,None,'ct_jarf'),(None,)*4,(None,)*4);k=a('hv_nst',-3.98,-3.85,yaw=E,t=OK);on(k,0,.58,0,'ct_lamp');lit();c(r,-5.10,-2.7,'hv_lan');c(r,-5.10,-1.3,'hv_lan')
# ---- kitchen
r=I['kitchen'];a('lh_frg',-6.60,.46,yaw=W);a('lo_bas',-6.66,1.22,yaw=W,t=OK);k=top();on(k,0,.90,.02,'uz_jug') if 0 else on(k,0,.90,.02,'bread');a('lh_snk',-6.65,2.00,yaw=W);a('lh_rge',-6.60,3.02,yaw=W);lit();w(r,1,3.02,2.22,'hoodk');w(r,1,1.62,1.75,'uz_shl');a('je_spk',-6.62,3.86 if 0 else 3.80,yaw=W) if 0 else None
a('hv_cup',-4.00,2.0,yaw=E,t=OK) if 0 else a('hv_cup',-4.02,3.35,yaw=E,t=OK) if 0 else a('uz_das',-4.75,2.45,yaw=90) if 0 else None
a('sc_isl' if 0 else 'lo_bas',-4.05,2.62,yaw=E,t=OK);a('lo_bas',-4.05,3.24,yaw=E,t=OK);k=top();on(k,0,.90,0,'uz_mel');on(k-1,0,.90,0,'jarp');a('je_spk',-4.06,.02+.0 if 0 else 1.98,yaw=E);c(r,-5.3,.9,'hv_lan');c(r,-5.3,2.9,'hv_lan')
# ---- family room: the winter table in the middle, niches on both sides for everything the family owns
r=I['khona'];a('uz_pal',0,-8.70,yaw=90);a('uz_snd',0,-8.70);[a('uz_kor',s*1.12,-8.70) for s in(-1,1)];[on(top()-q,0,.075,-.78,'uz_bol') for q in(0,2)]
nic(-3.20,-9.32,W,('gr_bas','gr_bas','gr_bas'),('books','ct_jarf','books2','bookr'),('bookr2',None,'ct_jarf','books'),(None,'ct_jarf',None,None));k=a('uz_niq',3.11,-9.40,yaw=E);q=on(k,0,.14,0,'uz_san');on(q,0,.525,0,'uz_kur')
a('uz_lut',-2.95,-8.0 if 0 else -7.02,yaw=140) if 0 else a('uz_lut',2.95,-7.0 if 0 else -8.28,yaw=E);w(r,0,1.18 if 0 else -1.2,1.85,'uz_dru');k=a('hv_low',-1.35,-7.10,t=OK);on(k,0,.32,0,'ct_lamp');lit();a('je_ger',1.35,-7.02,yaw=D);c(r,-1.7,-8.0,'hv_lan');c(r,1.7,-8.0,'hv_lan');c(r,0,-9.7,'hv_cei')
# ---- main bedroom and bathroom
r=I['main'];a('uz_bed',-5.90,-8.95,yaw=W);[(a('hv_nst',-6.75,-8.95+s*1.18,yaw=W,t=OK),on(top(),0,.58,0,'ct_lamp'),lit()) for s in(-1,1)];w(r,1,-8.95,1.98,'uz_su2') if 0 else w(r,0,-3.95 if 0 else -4.05,1.70,'hv_mir',t=OK);nic(-6.80,-7.20 if 0 else -99,W) if 0 else None;k=a('uz_san',-4.12,-10.12);on(k,0,.525,0,'gr_bas');a('hv_cup',-6.15,-7.05,yaw=D,t=OK);a('hv_arm',-4.10,-9.05 if 0 else -8.75,yaw=E,t=BL);a('uz_pa2',-4.75,-8.4 if 0 else -8.95,yaw=0);c(r,-5.3,-8.0,'hv_lan');c(r,-5.3,-9.7,'hv_cei')
r=I['bathm'];a('lh_tub',-6.60,-5.45);a('lh_toi',-5.30,-4.75,yaw=D);a('lh_van',-3.82,-5.05,yaw=E,t=IV) if 0 else a('lh_van',-4.40,-4.68,yaw=D,t=IV);w(r,2,-4.40,1.72,'hv_mir',t=OK);a('bmat',-5.85,-5.55,yaw=90);w(r,0,-4.25,1.25,'towbar');c(r,-5.2,-5.5,'hv_cei')
# ---- second bedroom and bathroom
r=I['two'];a('uz_be2',5.90,-9.72,yaw=E);a('uz_be2',5.90,-7.98,yaw=E);a('hv_nst',6.75,-8.85,yaw=E,t=OK);on(top(),0,.58,0,'ct_lamp');lit();a('uz_san',4.30,-10.12);k=top();on(k,.2,.525,0,'bear');nic(3.76,-9.10,W,('basket',) if 0 else ('gr_bas',),('books',),(),i='uz_nis',Y=(.20,.96),W_=.70);a('uz_pa2',4.55,-8.65,yaw=0);w(r,3,-8.85,1.75,'hv_clo') if 0 else None;c(r,5.2,-8.0,'hv_lan');c(r,5.2,-9.6,'hv_cei')
r=I['bathb'];a('ct_shwr',6.56,-6.14,yaw=D) if 0 else a('ct_shwr',6.56,-4.84,yaw=E);a('lh_toi',4.10,-4.75,yaw=D);a('lh_van',3.82,-5.90,yaw=W,t=IV);w(r,1,-5.90,1.72,'hv_mir',t=OK);a('bmat',5.72,-4.90,yaw=90);w(r,3,-6.0,1.25,'towbar');c(r,5.2,-5.6,'hv_cei')
# ---- porches
a('uz_kor',-2.30,-6.18,yaw=90);on(top(),0,.075,-.80,'uz_bol');a('uz_dsm',-2.30,-5.36);on(top(),0,.30,0,'uz_tea');a('uz_korb' if 'uz_korb' in SZ else 'uz_kor',2.30,-6.18,yaw=90);on(top(),0,.075,-.80,'uz_bol');a('uz_dsm',2.30,-5.36);on(top(),0,.30,0,'uz_mel');a('je_ger',-3.0,-4.66,yaw=0) if 0 else None
a('uz_kob',3.10,3.64,yaw=90);k=a('hv_lov',3.10,2.92,t=OK);on(k,0,.36,0,'uz_tea');k=a('uz_san',5.35,3.78,yaw=D) ;on(k,0,.525,0,'ct_jarf');a('sp_pot',-3.25,3.75);a('je_ger',6.55,2.62,yaw=E);a('hv_arm',1.35,3.55,yaw=D,t=IV) if 0 else None
# ---- the court: a platform under the vine, fruit, roses, bread and rice cooked outdoors
a('uz_vin',4.95,-2.80);a('uz_tap',4.95,-2.92);k=top();on(k,-.62,.51,.05,'uz_korg' if 'uz_korg' in SZ else 'uz_kor');on(k,.62,.51,.05,'uz_kor');q=on(k,0,.51,.10,'hv_lov' if 0 else 'uz_dsm') if 0 else None
a('uz_apr',2.95,.62);a('uz_ros',4.05,1.55);a('uz_tan',6.38,1.12,yaw=E);a('uz_hrt',6.25,-.25,yaw=E);a('je_ger',-3.28,-.55 if 0 else -.35,yaw=W);a('je_ger',-3.28,-3.45,yaw=W);a('je_pom',-1.55,.95)
H.y=U
# ---- upstairs
r=I['hallu'];k=a('uz_san',-.55,5.72,yaw=D) ;on(k,0,.525,0,'ct_jarf');a('psnake',6.70,4.50);w(r,2,4.6,1.45,'hv_mir',t=OK);c(r,.4,5.4,'hv_cei');c(r,4.4,5.5,'hv_cei')
r=I['bolo'];a('uz_pal',1.35,7.70,yaw=90);[(a(i,x,8.55,yaw=90),on(top(),0,.075,-.80,'uz_bol')) for i,x in(('uz_korg',.15),('uz_kor',2.35))];k=a('uz_das',1.25,7.62);on(k,-.30,.34,0,'uz_tea');on(k,.34,.34,0,'uz_mel');nic(.25,6.34,N,('gr_bas','gr_bas','gr_bas'),('books','books2','bookr','ct_jarf'),('bookr2','ct_jarf','books','books2'),())
k=a('hv_dsk',3.45,7.62,yaw=E,t=OK);on(k,.0,.40,-.12,'ct_lamp') if 0 else None;a('hv_cus',2.95 if 0 else 2.85,7.62,t=RU);k=a('hv_nst',3.62,8.55,yaw=E,t=OK);on(k,0,.58,0,'ct_lamp');lit();c(r,.4,7.6,'hv_lan');c(r,2.4,7.6,'hv_lan')
r=I['bathu'];a('lh_toi',4.50,8.66,yaw=D);a('lh_van',6.68,7.10,yaw=E,t=IV);w(r,3,7.10,1.66,'hv_mir',t=OK);a('ct_shwr',6.55,8.55,yaw=E);a('bmat',5.75,8.45,yaw=90);w(r,1,7.3,1.25,'towbar');c(r,5.4,7.6,'hv_cei')
MB='marbt';OKF='oakw' if 0 else None
H.floor(entry='slate',guest='terra',stair='slate',bathg=MB,mech='concr',dahliz='terra',kitchen='slate',khona='terra',main='terra',bathm=MB,two='terra',bathb=MB,hallu='terra',bolo='terra',bathu=MB,front='gsand',ayvan='terra',court='gsand',ayvang='terra',back='gsand')
P_=lambda r,t:H.paint(r,['paint',t])
P_('entry stair hallu','#f0e6d2');P_('guest','#efe7d8');P_('dahliz','#cfe0dc');P_('kitchen','#f3ead8');P_('mech','#eadfc8');P_('bathg bathm bathb bathu','#d5e3e0');P_('khona','#f3ecdd');P_('main','#cddbe4');P_('two','#f0dfb6');P_('bolo','#dbe6d2')
H.ceil(' '.join(q[0] for q in H.R[:15]),['paint','#f5eedd'])
CL_=['sandp','#c9a67a']
for q in H.R[15:]:
    H.S[q[0]+'.4']=CL_
for i in(0,2):H.S[f'ext.{i}']=CL_
H.S['ext.1']=['paint','#d6cbb6'];H.S['ext.3']=['brick','#d8a878'];H.S['ext.4']=['paint','#e2d8c4']
H.doors(('drwdia','#a08a70'),('drwbrd','#a08a70'),('drwbrd','#b39a7e'))
H.save()
