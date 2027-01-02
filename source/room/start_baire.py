"""Furnishes the Buenos Aires patio house -> site/start_baire.json"""
from startlib import *
H=House('baire');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};T=H.M.T;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,y,x=0,z=0,t=None):on(k,x,y,z,'ba_lmp',0,t);lit()
def L(n,x,z,i,t=None):c(I[n],x,z,i,t=t);lit()
HB=dict(din=4.3,kit=4.3,bath=4.3,lav=4.3,stair=4.3,sup=2.45,alti=2.7)
def V(n,x,z,i,t=None):   # under the iron beam of a vaulted ceiling
    a(i,x,z,y=HB[n]-.137,t=t);lit()
def WL(n,wall,al,y,i,t=None):w(I[n],wall,al,y,i,t);lit()
GR='#2f5a48';P=lambda t:['smooth',t];KT='#a9c4b4'
WP=dict(sala=['wdamask','#b9c4ae'],main=['wvine','#d9d2bc'],two=['wstripe','#d3dde0'])
for k,t in dict(zag='#e6d2a8',din='#dcc9a2',kit='#ebe3cf',bath='#eef0ea',lav='#e9e4d6',stair='#ece0c6',sup='#ece0c6',alti='#cfdacb').items():H.paint(k,P(t))
for k,v in WP.items():H.paint(k,v)
PN=['widep','#9a7f66'];CI=['ciment',None];TR_=['terra','#d09c7c']
FL=dict(zag=CI,sala=PN,main=PN,two=PN,din=['encau',None],kit=['check',None],bath=['encau',None],lav=['limest','#b9b2a4'],stair=['limest','#cfc7b6'],sup=['limest','#cfc7b6'],alti=['widep','#8a705a'],front=['limest','#e2d9c6'],gf=CI,gr=CI,pat=['limest','#efe2c4'],pat2=['limest','#e6d8ba'],bstep=['limest','#d2c8b2'],azf=TR_,azm=TR_,azb=TR_)
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:11]),P('#f8f3e6'))
H.S.update({'ext.0':P('#ecd9a4'),'ext.1':P('#f7dfa8'),'ext.2':TR_,'ext.3':['corrug','#9aa5a0'],'ext.4':['paint','#f3ead6'],'ext.6':['concr',None]})
# ---- the entry passage
r=I['zag'];a('ba_coa',4.02,9.55,yaw=E,t='#2b2f30');a('dmat',3.11,11.0);L('zag',3.11,9.9,'ba_pen',GR);w(r,3,8.35,1.75,'a_boating' if 0 else 'a_ferry') if 0 else None;WL('zag',3,10.75,2.05,'ba_sco');a('ba_gep',2.38,10.45);w(r,1,10.9,1.75,'a_violin')
# ---- the parlor: an oval table, the piano, books
r=I['sala'];a('rugbs',-2.62,9.55);a('ba_set',-2.62,8.18,t='#3f6b5a');k=a('ba_cen',-2.62,9.50);on(k,.02,.74,0,'hn_vas');on(k,-.28,.74,.05,'booken',20)
for s in(-1,1):a('ba_arm',-2.62+s*.62,10.72,yaw=D+s*14,t='#8a3f3a')
[a('gr_bkc',-3.99,z,yaw=W,t='#6f4c34') for z in(8.55,10.95)];a('piano',1.56,10.95,yaw=E);a('ba_stl',.92,10.95);a('ba_flo',-1.42,8.16);lit();a('ferns',-.12,11.38);L('sala',-1.15,9.9,'ba_chd');w(r,0,-.35 if 0 else -2.62,2.15,'a_lilies');w(r,3,8.35,1.75,'a_roses');WL('sala',3,10.55 if 0 else 11.72,2.0,'ba_sco') if 0 else WL('sala',3,10.28,2.05,'ba_sco')
# ---- the bedrooms
r=I['main'];a('ba_bed',-3.06,5.16,yaw=W,t='#8a3f3a');lamp(a('ba_nst',-3.98,6.30,yaw=W),.72);a('ba_war',-3.40,7.32,yaw=D);k=a('ba_dre',-1.84,7.40,yaw=D);on(k,-.36,.84,.02,'photof');a('ba_car',-1.30,4.56);L('main',-1.55,5.95,'ba_chd') if 0 else L('main',-1.55,5.95,'ba_pen','#2b2f30');w(r,1,5.16,2.05,'a_pinkfl');a('rugw5',-1.55,5.95,yaw=90,t='#c9a46a');WL('main',1,6.30,1.95,'ba_sco');WL('main',3,6.45,2.0,'ba_sco')
r=I['two'];a('ba_sgl',-3.06,3.48,yaw=W,t='#3d5470');lamp(a('ba_nst',-3.98,2.62,yaw=W),.72);k=a('ba_dsk',-3.48,1.16);on(k,.42,.765,-.02,'globew');lamp(k,.765,-.45,-.02);a('ba_car',-3.48,1.80,yaw=D);a('ba_war',-1.92,1.18);k=a('toych',-1.70,3.55,yaw=E);a('ba_crt',-1.45,2.55,yaw=55,t='#1f5a66');a('ball',-2.35,2.35);a('rugr2',-1.75,2.55,t='#c9a46a');L('two',-1.75,2.45,'ba_pen',GR);w(r,1,3.48,1.95,'a_bubble');w(r,1,1.55,1.65,'cork');WL('two',3,3.45,2.0,'ba_sco')
# ---- the dining room, right across the house
r=I['din'];k=a('ba_tab',-1.4,-1.25);on(k,-.55,.755,0,'ba_emp',15);on(k,.55,.755,.05,'ba_med');on(k,0,.755,0,'hn_vas')
[a('ba_cha',-1.4+x,-1.25+s*.80,yaw=0 if s<0 else D) for s in(-1,1) for x in(-.60,0,.60)];[a('ba_car',-1.4+s*1.34,-1.25,yaw=W if s<0 else E) for s in(-1,1)]
k=a('ba_sid',-3.90,-1.20,yaw=W);on(k,.45,.94,.18,'ba_alf');V('din',-1.4,-1.25,'ba_chd');k=a('ba_dsk',3.32,-2.85);on(k,-.05,.765,.05,'ba_tru') if 0 else None;lamp(k,.765,.45,-.05);on(k,-.42,.765,.0,'booken',15);a('ba_car',3.32,-2.18,yaw=D);[a('booktall',4.02,z,yaw=E,t='#6f4c34') for z in(-1.42,-.50)];V('din',2.8,-1.3,'ba_pen','#2b2f30');w(r,0,-.45,1.95,'a_harvest');w(r,2,-2.35,1.95,'a_cypr');a('ba_arm',2.75,-.75 if 0 else -1.05,yaw=E+0,t='#c9973f') if 0 else None;WL('din',0,2.55,2.05,'ba_sco');WL('din',2,1.82,2.05,'ba_sco')
# ---- the kitchen
r=I['kit'];a('ba_kit',-3.89,-6.24,yaw=W,t=KT);k=top();on(k,0,.90,-.02,'caniset');a('ba_rng',-3.86,-5.27,yaw=W,t='#8fb0a4');lit();a('ba_kit',-3.89,-4.29,yaw=W,t=KT);k=top();on(k,.05,.90,0,'ba_mat',180)
[a('ba_kit',x,-6.39,t=KT) for x in(-3.12,-2.21)];k=top();on(k,0,.90,-.03,'gr_bas');on(k-1,0,.90,0,'lg_fru');a('fridge',-1.30,-6.29);a('ba_snk',-.21,-4.35,yaw=E,t=KT);k=a('ba_ptb',-1.85,-4.75,t='#2b2f30');on(k,0,.73,0,'hg_mar') if 0 else None;on(k,0,.73,0,'lv_orn');[a('ba_cha',-1.85+s*.60,-4.75,yaw=W if s<0 else E) for s in(-1,1)];V('kit',-2.05,-5.0,'ba_cei');w(r,2,-1.1,1.72,'nz_shl','#a9c4b4');k=top();[on(k,x,.112,-.01,i) for x,i in((-.38,'jarp'),(-.24,'jarc'),(-.10,'jarr'),(.12,'ba_alf'),(.36,'jarl'))];w(r,0,-2.66,1.72,'ri_pan');WL('kit',1,-4.29,1.95,'ba_sco');WL('kit',3,-5.15 if 0 else -3.56,2.0,'ba_sco') if 0 else None;a('ba_sif',-.62,-3.55)
# ---- the bathroom, the laundry
r=I['bath'];a('ps_tub',-3.28,-7.24);a('ct_shwr',-3.78,-8.38,yaw=0);a('toilet',-2.20,-8.45);a('ps_van',-1.45,-7.11,yaw=D);w(r,2,-1.45,1.66,'th_mir') if 0 else w(r,2,-1.45,1.70,'mirr');a('bmat',-2.10,-7.60);w(r,0,-1.25,1.30,'towbar');V('bath',-2.05,-7.8,'ba_cei');WL('bath',2,-2.15,1.95,'ba_sco');w(r,0,-2.75 if 0 else -1.72,.75,'bt_hold') if 0 else None;a('tpstand',-1.72,-8.58) if 0 else None
r=I['lav'];a('washer',-3.86,-9.35,yaw=W);on(top(),0,.85,0,'deterg');a('cu_wsh',-3.90,-10.45,yaw=W);w(r,2,-2.95,1.55,'tankl');w(r,2,-2.25,1.45,'epanl');a('steelsh',-2.05,-10.83);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'cansv'),(.27,.64,0,'toolb'),(-.25,1.15,0,'ws_pnt'),(.0,1.15,0,'ws_pnt'),(.28,1.15,0,'basket'),(-.25,1.65,0,'bin'),(.25,1.65,0,'cardb',90)]);a('ironb',-1.35,-9.55,yaw=90) if 0 else None;a('broom',-.32,-9.05 if 0 else -9.02) if 0 else None;a('ba_stl',-1.20,-9.35);V('lav',-2.05,-9.95,'ba_cei')
V('stair',3.65,-10.39,'ba_cei');WL('stair',3,-8.2,3.55,'ba_sco')
# ---- the patio and its gallery
r=I['gf'];a('ba_pbn',2.0,7.25 if 0 else 7.24,yaw=D,t=GR) if 0 else None;k=a('ba_gep',1.98,7.40);L('gf',2.3,7.0,'ba_pen',GR) if 0 else None;WL('gf',2,1.98,2.15,'ba_owl',GR)
r=I['gr'];WL('gr',1,3.72,2.15,'ba_owl',GR);WL('gr',1,1.38,2.15,'ba_owl',GR);a('ba_pbn',.64,3.85,yaw=W,t=GR);a('ba_gep',.52,6.05) if 0 else a('ferns',.72,1.28) if 0 else a('ba_gep',.52,1.35)
a('ba_alj',2.95,3.45,t='#2b2f30');a('ba_ger',3.78,1.48,yaw=E,t=GR);k=a('ba_ptb',3.45,5.30,t='#2b2f30');on(k,0,.73,0,'ba_tru');[a('ba_pch',3.45+s*.0 if 0 else 3.45,5.30+s*.62,yaw=0 if s<0 else D,t=GR) for s in(-1,1)];w(I['pat'],3,3.45,1.65,'ba_jaz');a('ps_ort',2.05,1.15);a('ba_gep',2.10,5.75) if 0 else None
# ---- the second patio: the grill, the toad game, the wash
r=I['pat2'];a('ba_gri',2.56,-8.35,yaw=E);a('ba_sap',2.60,-4.35,yaw=E);a('ba_gep',2.62,-5.25);a('tlemo',2.35,-10.3) if 0 else a('mlemt',2.45,-10.15);a('dryrk',2.45,-6.55,yaw=90);WL('pat2',1,-6.95 if 0 else -5.15,2.15,'ba_owl',GR);WL('pat2',1,-9.0 if 0 else -9.05,2.35,'ba_owl',GR) if 0 else WL('pat2',3,-9.55,2.15,'ba_owl',GR);a('ba_boc',.62,-3.85 if 0 else -9.22,yaw=90) if 0 else None
WL('front',0,2.06,2.37,'ba_owl') if 0 else None
# ---- the room on the roof, the terraces
H.y=T;r=I['alti'];k=a('ba_dsk',-3.85 if 0 else -3.86,-5.05,yaw=W);on(k,.38,.765,0,'ba_ban');lamp(k,.765,-.45,-.02);a('ba_car',-3.22,-5.05,yaw=E);a('no_gui',-3.85,-3.65,yaw=120) if 0 else a('no_gui',-3.80,-6.30,yaw=35);a('booktall',-1.20,-3.50,yaw=D,t='#6f4c34');a('easel',-.55,-6.10,yaw=-135+180 if 0 else -40);a('ba_arm',-1.35,-5.35,yaw=-60,t='#c9973f');V('alti',-2.05,-5.0,'ba_cei');a('rugr2',-2.05,-5.0,t='#c9a46a');w(r,1,-3.75,1.5,'a_shore') if 0 else None;a('no_mus',-2.55,-6.25);w(r,2,-3.45,1.55,'ba_fil',t='#1f5a66')
a('minis',4.2,-1.95,y=3.55,yaw=E,wl=3) if 0 else w(I['din'],3,-1.95,3.55,'minis');V('sup',3.65,-4.03,'ba_cei')
a('ba_cha',-.75,4.6) if 0 else None;k=a('ba_ptb',-2.1,6.2,t='#2b2f30');on(k,0,.73,0,'ba_mat');[a('ba_pch',-2.1+s*.66,6.2,yaw=W if s<0 else E,t=GR) for s in(-1,1)];a('hammk',-2.2,3.4);a('lounger',-3.1,9.6,yaw=0);a('lounger',-1.9,9.6,yaw=0);a('ppalm',3.2,11.0);a('ba_gep',-3.75,7.0) ;a('ba_gep',-3.75,1.4);a('ba_ger',3.55,9.2 if 0 else 9.3,yaw=E,t=GR);a('jo_tnk',-3.50,-2.15);a('dryrk',1.2,-1.4);a('ba_gep',3.75,.2);a('vn_lan',-.5,1.3);a('vn_lan',-.5,8.2);a('vn_lan',.6,-2.6)
H.doors(('drwsix','#7a5336'),('drpgl','#dfe6dc'),('drwfou','#a88a6c'),extra={k:('drpgl','#dfe6dc') for k in((0,I['gf']),(I['din'],I['pat']),(I['din'],I['gr']))}|{(I['pat2'],I['bstep']):('drwfou','#2f5a48')})
H.save()
