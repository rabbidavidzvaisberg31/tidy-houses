"""Furnishes the Singapore shophouse -> site/start_singa.json"""
from startlib import *
H=House('singa');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};T=H.M.T;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,y,x=0,z=0,t=None):on(k,x,y,z,'ng_lmp',0,t);lit()
def L(n,x,z,i,t=None):c(I[n],x,z,i,t=t);lit()
def WL(n,wall,al,y,i='ng_sco',t=None):w(I[n],wall,al,y,i,t);lit()
GR='#2f6b62';P=lambda t:['smooth',t];WD_='#8a5a3c';BKT='#7a5336'
for k,t in dict(hall='#cfdccb',din='#e6dabb',work='#e9e2cf',kit='#e4e6d6',bath='#eef0ea',main='#e3d6bc',land='#dfe3d2',two='#c9dbd8',bathu='#eef0ea').items():H.paint(k,P(t))
TE=['terra','#c9a890'];WP=['widep','#8a705a'];ST=['limest','#c9c3b4']
FL=dict(hall=['ciment',None],din=TE,work=TE,kit=TE,bath=['hexa','#e6ebe6'],main=WP,land=WP,two=WP,bathu=['hexa','#e6ebe6'],way=['encau',None],step=ST,gal=TE,well=ST,court=ST,bstep=ST,ugal=WP,terr=TE)
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:9]),P('#f6f3e8'))
H.S.update({'ext.0':P('#8fc4b8'),'ext.1':P('#f6dfae'),'ext.2':['rtile','#c47a56'],'ext.3':['majol',None],'ext.4':['paint','#f4f1e6'],'ext.6':['concr',None]})
# ---- the front hall
r=I['hall'];a('ng_bnc',-2.46,6.05,yaw=W);a('ng_mat',-1.35,6.05,yaw=90);w(r,1,6.05,1.95,'ng_til');a('ng_cup',1.85,4.34);a('ng_sli',.95,7.55,yaw=170);a('dmat',0,7.45)
k=a('ng_rnd',1.75,6.45);on(k,0,.755,0,'ng_ndl');[a('ng_cha',1.75+.66*x,6.45+.66*z,yaw=y_) for x,z,y_ in((0,1,D),(0,-1,0),(-1,0,W))]
k=a('booktall',-1.95,4.28,t=BKT);a('ng_orc',-1.05,4.42);L('hall',0,6.0,'ng_pen');WL('hall',3,7.35,2.05);WL('hall',0,-1.13,2.05);w(r,3,5.35,1.95,'a_peach');w(r,1,7.35,1.55,'epanl')
# ---- the dining hall, the stair along its wall
r=I['din'];k=a('ng_tab',.75,.98,yaw=90);on(k,-.45,.755,0,'ng_kue');on(k,.50,.755,0,'ng_fru');on(k,.02,.755,.05,'hn_vas');on(k,-.82,.755,.05,'ng_tif')
[a('ng_cha',.75+s*.80,.98+z,yaw=W if s<0 else E) for s in(-1,1) for z in(-.60,0,.60)];a('ng_cha',.75,2.25,yaw=D)
k=a('ng_sid',2.49,2.95,yaw=E);k=a('booklow',2.57,-.60,yaw=E,t=BKT);on(k,-.30,.76,.0,'de_rad');a('ng_stl',-.45,-1.50);on(top(),0,.46,0,'ng_orc');L('din',.75,.98,'ng_pen');L('din',-.55,-1.0,'ng_cei');L('din',0,2.97,'ng_cei');WL('din',2,1.45,2.05);WL('din',3,-1.45,2.05);w(r,3,.98,1.85,'a_lilies');w(r,3,1.95,2.15,'clock')
# ---- music and crafts
r=I['work'];k=a('ng_tab',.95,-7.17,yaw=90);on(k,.62,.755,0,'ng_con');on(k,.05,.755,-.15,'st_pal');on(k,-.45,.755,.10,'ng_sli',25);[a('ng_stl',.95+s*.78,-7.17+z) for s,z in((-1,-.35),(1,.35))]
a('ng_bat',2.32,-7.95,yaw=E-18);a('treadl',2.44,-5.75,yaw=E);a('piano',-2.43,-7.15,yaw=W);a('ng_stl',-1.82,-7.15);a('no_mus',-1.95,-8.45,yaw=130);a('booktall',-2.58,-5.75,yaw=W,t=BKT);w(r,1,-7.15,1.95,'a_basket');w(r,1,-8.55,1.65,'no_fid');w(r,0,.25,1.85,'ng_kte');L('work',.95,-7.17,'ng_pen');L('work',-1.1,-7.17,'ng_cei');WL('work',3,-6.65,2.05);WL('work',0,-1.95,2.05)
# ---- the kitchen
r=I['kit'];k=a('ng_kit',-2.43,-9.83,yaw=W);on(k,.0,.90,.02,'ng_mor',90);a('ng_stv',-2.40,-10.88,yaw=W);lit();w(r,1,-10.88,1.95,'hd_vis');a('ng_snk',-.27,-10.45,yaw=E);a('washer',-2.42,-12.26);on(top(),0,.85,0,'deterg');a('fridge',-1.62,-12.19);k=L('kit',-1.35,-10.6,'ng_cei');WL('kit',0,-.75,2.05);a('ng_stl',-1.25,-10.55)
# ---- the downstairs bathroom
r=I['bath'];a('ps_tub',-1.90,-13.15,yaw=D);a('ct_shwr',-2.33,-14.08);a('toilet',-1.50,-14.16);a('ps_van',-.50,-13.03,yaw=D);w(r,2,-.50,1.70,'mirr');w(r,0,-.72,1.50,'tankl');L('bath',-1.3,-13.6,'ng_cei');WL('bath',2,-1.12,1.95)
# ---- the covered walkway, the passage, the air-well, the back court
r=I['way'];a('ng_pan',-2.30,8.56);a('ng_cha',1.45,8.42);a('ng_cha',2.20,8.42);a('ng_cap',1.84,8.95);w(r,0,2.62,1.6,'emetr');L('way',0,9.1,'ng_cei')
WL('gal',1,-3.57,2.15,'ng_owl',GR);a('ng_stl',-2.45,-3.57);on(top(),0,.46,0,'ng_orc')
a('ng_jar',2.28,-4.50);a('ng_orh',.45,-4.62);a('ng_pan',2.25,-2.62);WL('well',3,-3.57,2.15,'ng_owl',GR)
a('ng_orh',2.44,-12.3,yaw=E);a('ng_pan',2.35,-10.30);a('ng_arm',.72,-12.85,yaw=W,t='#4f8d83');WL('court',3,-12.4,2.1,'ng_owl',GR);WL('court',0,.72,2.2,'ng_owl',GR);a('wcan',2.48,-14.1)
# ---- upstairs: the front bedroom
H.y=T;r=I['main'];a('ng_bed',-1.60,6.95,yaw=W,t='#e6efe9');lamp(a('ng_nst',-2.53,5.78,yaw=W),.60);lamp(a('ng_nst',-2.53,8.12,yaw=W),.60);a('ng_war',2.43,5.50,yaw=E);a('ng_dre',2.49,7.25,yaw=E);k=a('ng_low',.55,8.75);on(k,0,.42,0,'ng_kop');a('ng_arm',1.45,9.05,yaw=-120,t='#d9a8a0');a('ng_arm',-.45,9.15,yaw=125,t='#d9a8a0');a('ng_mat',.45,7.0,yaw=90);a('ng_orc',2.40,9.55);L('main',.45,6.9,'ng_pen');WL('main',0,1.62,2.0);WL('main',2,-.89,2.0);a('ng_flo',-2.35,9.55);lit();w(r,0,-1.2,1.75,'a_peony')
# ---- the upstairs hall: books, a desk, a place to sit
r=I['land'];[a('booktall',2.58,z,yaw=E,t=BKT) for z in(3.45,2.52,1.59)];k=a('ng_dsk',2.43,.30,yaw=E);lamp(k,.76,-.46,.04);on(k,.42,.763,.02,'globew');a('ng_cha',1.72,.30,yaw=W);a('ng_set',1.20,-1.60,t='#4f8d83');k=a('ng_low',1.15,-.62);on(k,.05,.42,0,'ng_fiv');a('ng_flo',.20,-1.68);lit();a('booklow',-.10,3.78,yaw=D,t=BKT);L('land',.20,1.2,'ng_pen');L('land',-.9,-1.0,'ng_cei');WL('land',1,3.50,2.0);WL('land',3,-.98,2.0);a('ng_mat',.55,1.95,yaw=90);w(r,2,-1.10,1.70,'sc_wmp')
r=I['ugal'];a('ng_orc',-2.45,-4.60);WL('ugal',1,-3.57,1.95,'ng_owl',GR)
# ---- the back bedroom
r=I['two'];a('ng_sgl',-2.13,-8.08,t='#c9ded8');lamp(a('ng_nst',-2.53,-6.72,yaw=W),.60);a('ng_war',-2.43,-5.80,yaw=W);k=a('ng_dsk',.57,-8.40,yaw=E);on(k,.35,.763,.04,'ng_top');lamp(k,.76,-.46,.04);a('ng_cha',-.15,-8.40,yaw=W);k=a('ng_mat',-.55,-7.30,yaw=90);L('two',-.75,-7.1,'ng_pen');WL('two',0,.30,2.0);a('ball',.50,-7.35)
r=I['bathu'];a('ps_tub',2.34,-6.02,yaw=E);a('ps_van',2.46,-7.50,yaw=E);w(r,3,-7.50,1.70,'mirr');a('ct_shwr',2.33,-8.78);a('toilet',1.45,-8.86);L('bathu',1.75,-7.1,'ng_cei');WL('bathu',3,-8.15,1.95);w(r,1,-7.55,1.35,'towbar');w(r,1,-8.55,1.55,'tankl')
# ---- the roof terrace
a('jo_tnk',-2.05,-13.85);a('dryrk',-.62,-13.35,yaw=90);a('ng_set',-2.22,-12.35,yaw=W,t='#c9a24a');a('ng_low',-1.15,-12.10);on(top(),0,.42,0,'ng_con');a('ng_pan',-.60,-11.0);WL('terr',2,-2.05,2.0,'ng_owl',GR);a('vn_lan',-.25,-12.2);
H.doors(('drwfou',GR),('drlou',GR),('drwfou','#a07a5a'),extra={(I['work'],I['court']):('drlou',GR),(I['two'],I['terr']):('drlou',GR),(I['court'],I['bstep']):('drwfou',GR)})
H.save()
