"""Furnishes the old Cairo merchant's house -> site/start_cairo.json"""
from startlib import *
H=House('cairo');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.U;UP=H.M.UP;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
RD,TL,GD,BL,PL,OK='#b5503c','#3f6b62','#c79a4a','#46607f','#8a4a5c','#8a5a36'
CO=dict(entry='#f1e4c9',**{'pass':'#f1e4c9'},mech='#ece4d2',kitchen='#f2e6cc',stair='#f1e4c9',bathg='#dfe8e0',iwan='#f1e6d0',durq='#f1e6d0',iwanr='#f1e6d0',hallu='#f1e4c9',corr='#ecdcc0',main='#cfdcd6',bathu='#dfe8e0',two='#ecd6b8',lat='#ead7c4')
for k,v in CO.items():H.paint(k,['plast',v])
H.paint('durq',['limest','#f6e6c4']);[H.paint(k,['plast','#fff0d2']) for k in('iwan','iwanr')]
FL=dict(entry=['limest','#e0cfa8'],mech=['concr',None],kitchen=['terra',None],stair=['limest','#e0cfa8'],bathg=['hexa','#eef0e6'],iwan=['terra','#e8c8a8'],durq=['cmpst',None],iwanr=['terra','#e8c8a8'],hallu=['w_floor1',None],corr=['terra','#e8c8a8'],main=['w_floor1',None],bathu=['hexa','#eef0e6'],two=['w_floor1',None],lat=['w_floor1',None],front=['limest','#e0cfa8'],court=['limest','#e0cfa8'],takht=['estar',None],maqad=['terra','#e8c8a8'],back=['limest','#e0cfa8'])
FL['pass']=['limest','#e0cfa8']
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:15]),['plast','#f2e8d4'])
for k in('takht','maqad'):H.S[k+'.4']=['plast','#f2e8d4']
H.S.update({'ext.0':['limest','#f0d8a8'],'ext.1':['limest','#f3e0b8'],'ext.2':['plast','#dcc8a0'],'ext.3':['limest','#e4cc9c'],'ext.4':['paint','#7a5232'],'ext.6':['concr',None]})
# ---- entry, and the passage that hides the house from the street
r=I['entry'];a('dmat',5.2,7.85);k=a('eg_che',6.62,5.45,yaw=E);on(k,-.26,.555,0,'eg_jug');a('eg_dv2',4.75,4.22);w(r,3,7.3,1.55,'hooks');a('shoer',6.72,7.3,yaw=E);c(r,5.2,6.2,'eg_lan')
r=I['pass'];a('ri_ja2',1.80,8.05);k=a('ri_sid',2.95,5.75,yaw=E);on(k,0,.60,0,'ri_tbl');lit();a('je_run',2.30,6.0);c(r,2.34,5.9,'eg_ln2')
# ---- pumps, boiler, tools
r=I['mech'];a('boilr',.72,8.02,yaw=D);a('ptank',-.55,8.05,yaw=D);w(r,2,-1.35,1.45,'epanl');a('steelsh',.55,4.00);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'toolb'),(.25,.64,0,'je_olw'),(0,1.15,0,'pcrate2'),(0,1.65,0,'pcrate')]);a('usink',-.55,4.04);a('broom',1.22,5.4,yaw=E);a('laddr',-1.62,6.6,yaw=W);c(r,-.25,6.0,'ky_bul')
# ---- kitchen
r=I['kitchen'];a('ri_rng',-6.60,6.40,yaw=W);lit();w(r,1,6.40,2.15,'ri_hod');a('ri_snk',-4.50,8.06,yaw=D);a('ri_fri',-6.60,7.90,yaw=W);[a('lo_bas',-6.65,z,yaw=W,t=OK) for z in(5.44,4.82)];k=top();on(k,0,.90,0,'eg_jug',90);on(k-1,0,.90,0,'ri_spc');a('eg_cup',-2.30,7.55,yaw=E)
k=a('ri_din',-4.35,5.95,yaw=90);on(k,-.10,.765,.20,'eg_kos');on(k,.50,.765,-.18,'eg_kos',40);on(k,-.55,.765,-.05,'ri_tst');[a('ri_cha',-4.35+s*.78,5.95+z,yaw=W if s<0 else E) for s in(-1,1) for z in(-.46,.46)];a('eg_brd',-2.42,6.05,yaw=E);a('eg_man',-6.72,4.12,yaw=W) ;a('je_spk',-2.95,8.05,yaw=D);c(r,-4.35,5.95,'eg_ln2');c(r,-6.0,7.1,'eg_ln2');c(r,-3.2,4.6,'eg_ln2')
# ---- stair hall and the bathroom with the laundry
r=I['stair'];w(r,0,4.85,1.6,'ri_pan');a('je_run',3.86,1.35);k=a('ri_sid',3.62,3.22);on(k,0,.60,0,'ct_jarf');c(r,3.8,1.2,'eg_ln2')
r=I['bathg'];a('ri_shw',6.44,3.04,yaw=D) ;a('ri_wsh',6.70,1.75,yaw=E);a('ri_toi',6.66,.65,yaw=E);a('washer',6.66,-.35,yaw=E);on(top(),0,.85,0,'deterg');a('dryer',6.66,-1.00,yaw=E);w(r,3,-.68,1.75,'ri_shl');a('bmat',6.0,1.75,yaw=90);w(r,1,1.75,1.35,'towbar');a('wbasket',5.65,-.6,yaw=W) ;c(r,6.2,1.9,'eg_ln2');c(r,6.2,-1.3,'eg_ln2')
# ---- the great hall: a fountain in the low middle, divans on the raised sides
r=I['durq'];a('eg_fnt',0,-5.5);c(r,0,-5.5,'eg_lan');a('ri_ja2',1.95,-3.05);a('ri_ja2',-1.95,-3.05);a('ri_slp',-1.95,-6.9,yaw=60);a('ri_slp',-1.90,-6.4,yaw=80)
H.y=UP;r=I['iwan'];a('rugmg',-4.45,-5.5,yaw=90);a('eg_div',-6.55,-4.20,yaw=W,t=RD);a('eg_div',-6.55,-6.78,yaw=W,t=RD);a('eg_div',-4.70,-7.86,t=RD);a('eg_div',-4.70,-3.16,yaw=D,t=RD);k=a('eg_trn',-4.95,-5.5);on(k,0,.462,0,'eg_cof');w(r,1,-5.5,2.5,'eg_tnt');a('eg_oud',-2.95,-3.25,yaw=150)
k=a('ri_stl',-6.62,-5.49,yaw=W);on(k,0,.46,0,'ri_tbl');lit();c(r,-4.7,-5.5,'eg_lan')
r=I['iwanr'];a('rugmg2',5.1,-5.5,yaw=90);a('eg_div',6.55,-5.95,yaw=E,t=TL);k=a('ri_tea',5.35,-5.95,yaw=90);on(k,.18,.40,0,'ri_tst');on(k,-.25,.40,0,'ri_sug');a('ri_pil',4.45,-6.4,t=TL);a('ri_pil',4.45,-5.5,t=TL);k=a('eg_che',5.65,-3.05,yaw=D);on(k,-.25,.555,0,'je_bkg');a('ri_scr',6.35,-3.35,yaw=-35);k=a('ri_stl',2.95,-8.0);on(k,0,.46,0,'ri_tbl');lit();c(r,5.1,-5.8,'eg_ln2')
# ---- the open summer room and the court
H.y=0;r=I['takht'];a('eg_div',-6.55,-1.35,yaw=W,t=BL);a('eg_div',-6.55,1.00,yaw=W,t=BL);a('eg_dv2',-4.95,-2.10,t=BL);k=a('eg_trn',-5.05,.30);on(k,-.05,.462,0,'ri_tst');k=a('ri_stl',-6.62,2.55,yaw=W);on(k,0,.46,0,'ct_jarf');a('ri_puf',-3.95,.85,t=BL);c(r,-4.8,.3,'eg_lan')
a('ri_org',2.55,3.0);a('je_ger',-1.95,3.10,yaw=D);a('je_ger',2.75,-2.15,yaw=E);a('ri_jar',-1.95,-2.10);a('ri_ja2',-1.50,-2.20);a('ri_org',.35,.5)
# ---- upstairs
H.y=U;r=I['hallu'];a('je_run',3.88,1.4);k=a('ri_sid',5.05,3.15,yaw=E);on(k,0,.60,0,'ri_tbl');lit();c(r,3.9,.6,'eg_ln2')
r=I['corr'];k=a('eg_che',-6.62,4.30,yaw=W);on(k,0,.555,0,'gr_bas');w(r,2,-2.4,1.55,'ri_pla');w(r,2,2.9,1.55,'ri_pn2');k=a('ri_stl',6.62,4.30,yaw=E);on(k,0,.46,0,'ri_ja2');[c(r,x,4.3,'eg_ln2') for x in(-4.8,-.6,3.8)]
r=I['main'];a('eg_bed',-5.92,6.95,yaw=W,t=PL);[(a('ri_nst',-6.70,6.95+s*1.18,yaw=W),on(top(),0,.62,0,'ri_tbl'),lit()) for s in(-1,1)];w(r,1,6.95,1.95,'ri_wov');a('ri_arc',-1.36,6.9,yaw=E);a('ri_drs',-1.95,5.34);a('ri_puf',-3.0,7.6,t=PL);a('ri_scr',-1.55,8.10,yaw=D);a('rugmg2',-4.0,6.9,yaw=90);c(r,-3.8,6.7,'eg_lan')
r=I['bathu'];a('ri_tub',-.38,7.35,yaw=90);a('ri_toi',1.25,7.95,yaw=E);a('ri_wsh',1.26,6.6,yaw=E);a('ri_stn',.58,8.10,yaw=D);a('bmat',.42,7.1,yaw=90);w(r,0,-.45,1.35,'towbar');c(r,.4,6.7,'eg_ln2')
r=I['two'];a('eg_be1',6.42,7.35,yaw=D,t=GD);a('eg_be1',4.60,7.35,yaw=D,t=TL);a('ri_des',2.14,6.55,yaw=W);a('ri_cha',2.85,6.55,yaw=E);k=a('eg_che',3.05,5.32);on(k,0,.555,0,'bear');a('eg_cup',6.72,5.65,yaw=E);k=a('ri_nst',5.51,8.15,yaw=D);on(k,0,.62,0,'ri_tbl');lit();a('je_rug',3.7,7.0,yaw=90);c(r,3.9,6.7,'eg_lan')
r=I['lat'];a('eg_dv2',2.90,-5.50,yaw=W,t=GD);a('ri_bks',6.76,-6.9,yaw=E);a('ri_bks',6.76,-5.45,yaw=E);a('ri_des',6.62,-3.85,yaw=E);a('ri_cha',5.90,-3.85,yaw=W);k=a('eg_trn',4.10,-5.50);on(k,0,.462,0,'je_bkg');a('ri_pil',4.95,-5.5,t=GD);a('je_rug',4.4,-5.5);a('psnake',2.75,-7.95);w(r,2,5.9,1.6,'ri_stm');c(r,4.5,-5.5,'eg_lan')
r=I['maqad'];a('eg_div',-6.55,-1.30,yaw=W,t=GD);a('eg_div',-6.55,1.05,yaw=W,t=GD);k=a('ri_tra',-5.3,-.1);on(k,0,.50,0,'eg_cof');k=a('ri_sid',-2.98,.50,yaw=E);on(k,0,.60,0,'eg_jug',90);a('ri_puf',-4.3,-.9,t=GD);a('je_ger',-3.0,-2.15,yaw=E);a('ri_olv',-6.4,2.95);c(r,-4.8,.3,'eg_lan')
H.doors(('drwsun','#8a5a36'),('drwdia','#9a6f48'),('drwdia','#a8794e'))
H.save()
