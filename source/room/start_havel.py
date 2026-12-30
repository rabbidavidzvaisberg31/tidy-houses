"""Furnishes the sandstone courtyard house -> site/start_havel.json"""
from startlib import *
H=House('havel');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,U2=H.M.U,H.M.U2;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
SZ={e['id']:e['s'] for e in __import__('json').load(open('site/catalog.json'))}
IV,RU,IN_,YE,GN,PL='#f1e7d2','#b5513f','#2f5d7c','#d9a441','#4f7a5c','#8d3f4e'
def fill(k,H_,W_,*rows,z=0):   # things side by side on the boards of a shelf, from the bottom up
    for y,q in zip(H_,rows):
        g=(W_-sum(SZ[i][0] for i in q))/len(q);x=-W_/2
        for n,i in enumerate(q):x+=g/2+SZ[i][0]/2;on(k,round(x,3),y,z+.02*(-1)**n,i,yaw=(4,-6,3)[n%3]);x+=SZ[i][0]/2+g/2
STEEL=(.13,.64,1.15,1.65);BK=(.515,.852,1.192,1.532)
def shelf(x,z,yaw,*rows):k=a('hv_bkc',x,z,yaw=yaw);fill(k,BK,1.06,*rows,z=-.02);return k
def low(x,z,*q,yaw=0,i='hv_low',h=.32):
    t=a(i,x,z,yaw=yaw)
    for n,e in enumerate(q):on(t,(n-(len(q)-1)/2)*(.30 if i=='hv_low' else .36),h,0,e)
    return t
# ---- entry passage: water for whoever comes in from the heat, pegs, a low chair to take off shoes
r=I['entry'];a('dmat',0,6.85);k=a('hv_wat',-.94,4.41,yaw=W);a('hv_mch',.86,4.30,yaw=E);w(r,3,6.72,1.50,'hv_mir');a('shoer',.93,6.72,yaw=E) if SZ['shoer'][2]<.45 else a('hv_low',.86,6.72);c(r,0,6.3,'hv_cei');c(r,0,4.6,'hv_cei')
# ---- reception room: floor seats under the windows, settle and armchairs for those who like a chair
r=I['guest'];a('hv_tak',-4.05,6.86,yaw=D,t=IV);low(-4.05,5.62,'teapo','hl_nut' if 'hl_nut' in SZ else 'bread',i='hv_lov',h=.36);a('hv_set',-5.90,5.25,yaw=W,t=GN);a('hv_arm',-3.35,4.17,yaw=N,t=RU);a('hv_arm',-2.42,4.17,yaw=N,t=RU);low(-1.74,6.92,'ct_lamp');lit();a('rugw4',-3.95,5.55,t='#c9a98a');w(r,1,5.25,1.72,'hv_clo');a('sp_pot',-5.88,6.95);c(r,-4.9,5.6,'hv_lan');c(r,-2.7,5.6,'hv_lan')
# ---- the family business: a low platform with a ledger desk, a table for the paperwork of today
r=I['office'];k=a('hv_tak',5.72,5.05,yaw=E,t=YE);on(k,.10,.447,.13,'hv_dsk');a('hv_tab',3.05,6.86);on(top(),-.55,.76,.05,'books');on(top()-1,.10,.76,-.05,'ct_lamp');lit();on(top()-2,.62,.76,.05,'bookr');a('hv_chr',3.05,6.20,yaw=N,t=YE)
shelf(2.32,3.98,N,('books','books2','books'),('bookr','bookr2','books2'),('booken','bookr'),('gr_bas','books2'));a('hv_che',5.86,6.60,yaw=E) if 0 else a('sp_pot',5.92,7.02);a('rugw2',3.35,5.15,t='#a9714f');c(r,3.0,5.6,'hv_lan');c(r,4.9,5.6,'hv_lan')
# ---- kitchen
r=I['kitchen'];a('lh_frg',-5.90,-.12,yaw=W);a('lo_bas',-5.96,.63,yaw=W);on(top(),0,.90,.05,'hv_spi');a('lh_snk',-5.95,1.40,yaw=W);a('lh_rge',-5.90,2.42,yaw=W);lit();a('hv_wat',-3.42,2.75,yaw=E);a('hv_cup',-3.45,.05,yaw=E)
low(-4.62,1.40,'bread','teapo',i='hv_tab' if 0 else 'hv_lov',h=.36,yaw=90);[a('hv_mch',-4.62+s*.74,1.40+z,yaw=W if s<0 else E) for s,z in((1,.42),)];a('hv_cus',-4.60,.40,t=RU);a('hv_cus',-4.60,2.42,t=IN_);c(r,-4.7,2.4,'hv_lan');c(r,-4.7,.3,'hv_lan')
# ---- grain and spices
r=I['store'];k=a('steelsh',-6.03,-1.35,yaw=W);fill(k,STEEL,1.02,('hu_bsk','gr_bas'),('hv_jar','hv_jar'),('jarp','jarr','jarc','jarl'),('basket','basket'));a('wm_bin',-3.46,-1.88,yaw=E) if 0 else a('hv_wat',-3.42,-1.85,yaw=E);a('je_spk',-5.94,-2.45,yaw=W);c(r,-4.7,-1.85,'hv_cei')
# ---- stair hall
r=I['stair'];a('hv_che',3.50,-1.50,yaw=W);on(top(),-.25,.71,0,'gr_bas');on(top()-1,.30,.71,0,'ct_jarf');a('psnake',3.48,2.65);c(r,4.2,-1.2,'hv_cei');c(r,4.2,2.3,'hv_cei')
# ---- the long hall: open to the court through three arches
r=I['long'];a('hv_set',-5.90,-4.35,yaw=W,t=YE);low(-4.75,-4.45,'ct_jarf');a('hv_che',-2.10,-5.05);w(r,0,-2.10,1.55,'hv_clo');a('sp_pot',.78,-5.08);a('hv_chd',3.32,-5.11);on(top(),-.28,.86,0,'ct_lamp');lit();on(top()-1,.28,.86,0,'gr_bas');w(r,0,3.32,1.68,'hv_mir');a('hv_arm',5.86,-4.72,yaw=E,t=GN);a('hv_arm',5.86,-3.84,yaw=E,t=GN);[a('rugw5',x,-4.27,t='#b0633f') for x in(-2.1,1.0)];[c(r,x,-4.27,'hv_lan') for x in(-4.4,-1.35,1.35,4.5)]
# ---- dining room
r=I['dining'];t=a('hv_tab',-3.95,-7.12);[a('hv_chr',-3.95+x,-7.12+s*.70,yaw=N if s<0 else D,t=RU) for s in(-1,1) for x in(-.62,0,.62)];on(t,0,.76,0,'ps_bqt' if 0 else 'ct_jarf');on(t,-.60,.76,0,'bread');on(t,.60,.76,0,'teapo');a('hv_cup',-5.99,-6.62,yaw=W);a('hv_wat',-2.32,-5.82,yaw=D) if 0 else None;a('psnake',-2.0,-8.05);a('rugw4',-3.95,-7.12,t='#c9a98a');c(r,-4.6,-7.12,'hv_lan');c(r,-3.3,-7.12,'hv_lan')
# ---- laundry and utility room
r=I['mech'];k=a('washer',-1.10,-8.05);a('dryer',-.46,-8.05);on(k,0,.85,0,'deterg');a('usink',.32,-8.09);a('wheat2',-1.14,-6.90,yaw=W);k=a('steelsh',.42,-6.95,yaw=E);fill(k,STEEL,1.02,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('wbasket','gbox'),('wire',));w(r,1,-6.08,1.45,'epanl');c(r,-.3,-7.4,'hv_cei')
# ---- downstairs bathroom
r=I['bath'];a('lh_toi',1.22,-8.05);a('lh_van',2.73,-7.15,yaw=E);w(r,3,-7.15,1.68,'hv_mir');a('ct_shwr',1.26,-6.85,yaw=W);a('bmat',2.02,-7.10,yaw=90);w(r,3,-6.15,1.25,'towbar');c(r,1.95,-7.0,'hv_cei')
# ---- downstairs bedroom
r=I['small'];a('hv_be2',3.80,-7.22,t=GN);a('hv_nst',4.72,-8.16);on(top(),0,.58,0,'ct_lamp');lit();a('hv_cup',5.99,-7.35,yaw=E);a('hv_mch',5.60,-6.05,yaw=D);w(r,1,-6.1,1.5,'wd_peg') if 0 else None;a('rugw1',5.0,-6.75,yaw=90,t='#c98f5a');c(r,4.8,-6.9,'hv_cei')
H.y=U
# ---- upstairs hall
r=I['hallu'];a('hv_set',3.54,-1.70,yaw=W,t=IV);a('psnake',3.50,3.24);w(r,1,-.05,1.5,'hv_sco') if 0 else None;c(r,4.2,-1.2,'hv_cei');c(r,4.2,2.3,'hv_cei')
# ---- the painted salon
r=I['salon'];a('hv_set',-5.90,5.75,yaw=W,t=RU);a('hv_tak',-2.00,6.86,yaw=D,t=IN_);a('hv_set',-2.95,4.13,yaw=N,t=RU);low(-2.80,5.45,'teapo','ct_jarf','bread',i='hv_lov',h=.36);a('hv_arm',-4.35,6.05 if 0 else 5.45,yaw=W,t=YE);a('hv_cus',-1.35,5.45,t=YE);low(.98,4.80,'ct_lamp');lit();a('hv_arm',.88,6.72,yaw=-150,t=YE);a('rugw4',-2.85,5.45,t='#c98f5a');a('sp_pot',-5.92,4.20);c(r,-4.4,5.5,'hv_lan');c(r,-1.9,5.5,'hv_lan');c(r,.2,5.5,'hv_lan')
# ---- library
r=I['lib'];R1=(('books','books2','books'),('bookr','bookr2','books2'),('booken','bookr'),('books2','bookr2','books'));shelf(6.06,4.56,E,*R1);shelf(6.06,5.82,E,*R1[::-1]);shelf(5.18,3.98,N,*(R1[1:]+R1[:1]));a('hv_arm',2.10,6.80,yaw=150,t=GN);a('hv_arm',4.98,6.85,yaw=-160,t=GN);low(2.95,6.82,'ct_lamp');lit();low(3.60,5.55,'books','bookr',i='hv_lov',h=.36);a('hv_cus',3.60,4.80,t=GN);a('rugw2',3.60,5.55,t='#7f8f6a');c(r,2.9,5.6,'hv_lan');c(r,4.8,5.6,'hv_lan')
# ---- hall with the swing
r=I['swing'];a('hv_swg',-5.62,.30,yaw=W,t=RU);low(-4.30,.95,'hl_nut' if 'hl_nut' in SZ else 'bread') if 0 else None;a('hv_mch',-3.58,2.15,yaw=E);low(-3.60,2.95,'ct_jarf');a('hv_cus',-3.60,-1.40,t=YE);a('hv_chd',-5.99,-2.10,yaw=W);on(top(),0,.86,0,'gr_bas');w(r,1,2.55,1.65,'hv_clo');a('rugw2',-4.35,.30,yaw=90,t='#b0633f');c(r,-4.4,2.1,'hv_lan');c(r,-4.4,-1.5,'hv_lan')
# ---- main bedroom
r=I['main'];a('hv_bed',-3.95,-7.21,t=IV);[(a('hv_nst',x,-8.14),on(top(),0,.58,0,'ct_lamp'),lit()) for x in(-5.13,-2.77)];a('hv_chd',-6.01,-6.55,yaw=W);w(r,1,-6.55,1.66,'hv_mir');a('hv_cup',-5.99,-5.20,yaw=W);a('hv_set',-3.80,-5.02,yaw=N,t=IN_) if 0 else a('hv_che',-3.95,-5.62);a('hv_arm',-2.05,-5.18,yaw=E,t=RU);a('rugw4',-3.95,-6.55,t='#c9a98a');c(r,-4.9,-4.7,'hv_lan');c(r,-3.0,-4.7,'hv_lan')
# ---- back hall
r=I['hallb'];a('hv_che',5.95,-3.82,yaw=E);on(top(),0,.71,0,'ct_jarf');a('rugw5',1.4,-3.75,t='#b0633f');a('hv_nst',3.02,-4.26);on(top(),0,.58,0,'gr_bas');[c(r,x,-3.82,'hv_cei') for x in(-.3,2.2,4.8)]
# ---- dressing room, bathroom, second bedroom
r=I['dress'];a('hv_cup',.41,-6.45,yaw=E);a('hv_cup',.41,-7.72,yaw=E);a('hv_chd',-1.17,-7.70,yaw=W);w(r,1,-5.25,1.55,'hv_mir');a('hv_low',-.38,-7.15) if 0 else None;c(r,-.4,-6.2,'hv_cei');c(r,-.4,-7.5,'hv_cei')
r=I['bathu'];a('lh_tub',1.25,-7.50,yaw=90);a('lh_toi',2.60,-8.05);a('lh_van',2.73,-6.70,yaw=E);w(r,3,-6.70,1.62,'hv_mir');a('bmat',1.95,-7.45,yaw=90);w(r,1,-5.9,1.25,'towbar');a('hv_nst',1.09,-5.60,yaw=W);c(r,1.95,-6.6,'hv_cei')
r=I['two'];a('hv_be2',3.80,-7.22,t=YE);a('hv_be2',5.64,-7.22,t=IN_);a('hv_nst',4.72,-8.16);on(top(),0,.58,0,'ct_lamp');lit();a('hv_chd',6.02,-5.35,yaw=E);on(top(),.20,.86,0,'bear');w(r,3,-5.35,1.65,'hv_mir');a('hv_mch',3.50,-5.55,yaw=W);a('rugw1',4.72,-5.95,t='#c98f5a');c(r,4.7,-5.9,'hv_lan')
H.y=U2
# ---- block printing under the roof
r=I['roofr'];a('hv_prt',3.64,.35,yaw=W);w(r,1,-2.35,1.55,'hv_clo') if 0 else None;a('hv_mch',4.55,.35,yaw=E);a('hv_nst',5.65,3.32,yaw=D);on(top(),0,.58,0,'ct_jarf');w(r,2,5.45,1.75,'hv_clo');k=a('hv_low',3.50,2.95);on(k,0,.32,0,'gr_bas');c(r,4.0,.35,'hv_cei');c(r,4.2,2.6,'hv_cei');c(r,4.4,-2.3,'hv_cei')
# ---- summer bedroom: two string beds where the air moves
r=I['summer'];a('hv_chp',4.06,-7.35,t=IV);a('hv_chp',5.72,-7.35,t=RU);a('hv_nst',4.89,-8.16);on(top(),0,.58,0,'ct_lamp');lit();a('hv_che',5.94,-4.55,yaw=E);a('hv_mch',3.60,-6.05,yaw=W);a('rugw2',4.75,-5.35,yaw=90,t='#c98f5a');c(r,4.7,-5.6,'hv_lan')
# ---- roof terraces
a('hv_tak',-5.16,6.55,yaw=D,t=IV);low(-5.16,5.60,'teapo');a('sp_pot',-3.55,7.05);a('sp_pot',-1.2,7.05);a('hv_mch',.38,6.85,yaw=D);a('hv_mch',1.72,6.85,yaw=D);low(1.05,6.92,'ct_jarf');a('mlemt',5.75,6.85);a('sp_pot',4.95,7.05)
a('hv_chp',-5.72,-.6,t=YE);a('mherb',-3.55,1.6,yaw=E);a('mherb',-3.55,2.4,yaw=E);a('sp_pot',-5.95,2.4)
a('dryrk',-1.4,-7.5,yaw=10);a('mlemt',-5.7,-7.8);a('sp_pot',2.55,-7.95);a('hv_mch',.6,-7.0,yaw=200);a('mherb',-3.4,-8.12);a('hv_chp',-4.6,-5.2,yaw=90,t=GN)
# ---- the court
H.y=0
[a(i,x,z) for i,x,z in(('ferns',-2.35,3.05),('mlemt',2.45,3.05),('sp_pot',-2.65,-.55),('psnake',2.70,-.55),('sp_pot',2.65,2.10))];low(0,.55,'ct_jarf');a('hv_mch',-.72,.55,yaw=W);a('hv_mch',.72,.55,yaw=E)
LM,MB='limest','marbt'
H.floor(entry=LM,guest=MB,office=LM,kitchen='slate',store='slate',stair=LM,long=LM,dining=LM,mech='concr',bath=MB,small=LM,hallu=LM,salon=MB,lib='ciment',swing='encau',main=LM,hallb=LM,dress=LM,bathu=MB,two=LM,roofr='terra',summer='terra',front='gsand',court=LM,galf=LM,gall=LM,galr=LM,galb=LM,jh0=LM,jh1=LM,jh2=LM,terrf='terra',terrw='terra',terrb='terra')
P_=lambda r,t:H.paint(r,['paint',t])
P_('entry stair hallu hallb long','#efe0c0');P_('guest','#dfe3d0');P_('office','#ecd6a6');P_('kitchen','#f1e4c6');P_('store mech dress','#eadfc8');P_('dining','#d9a07c');P_('bath','#cfdcd9');P_('small','#dfe0c6');H.paint('salon',['fresco','#ffffff']);P_('lib','#b9c7b6');P_('swing','#c4d6dc');P_('main','#e7c9ab');P_('bathu','#d3dfda');P_('two','#efdba8');P_('roofr','#f1e8d6');P_('summer','#d5dfe2')
H.ceil(' '.join(q[0] for q in H.R[:22]),['paint','#f3ead6'])
for q in H.R[22:]:H.S[q[0]+'.4']=['gsand',None]
for i in range(5):H.S[f'ext.{i}']=['gsand',None]
H.S['ext.2']=['limest','#ead2a4'];H.S['ext.4']=['limest','#fbdcae']
H.doors(('drwdia','#8f6a48'),('drwbrd','#8f6a48'),('drwbrd','#a07a54'))
H.save()
