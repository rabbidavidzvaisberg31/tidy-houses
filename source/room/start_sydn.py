"""Furnishes the Sydney terrace house -> site/start_sydn.json"""
from startlib import *
H=House('sydn');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,V=3.8,7.2;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
GR,CR,NV,RO,OC,SG,BL,BK='#1f3f33','#efe6d2','#2f4a63','#b5655a','#c98a3a','#8fa58a','#8fb0bd','#2b2c2e'
IN_=[q[0] for q in H.R[:17]]
for q in IN_:H.paint(q,['paint','#efe8d8'])
for k,v in dict(hall='#e9dfc6',hallu='#e9dfc6',hallv='#e9dfc6',parlor='#4f6f62',dining='#bb8674',kitchen='#e8ead9',main='#c3cfc4',dress='#d9d2c0',two='#b9c9d2',study='#36505c',kids='#f0dca8',three='#e2bfae').items():H.paint(k,['paint',v])
for k in('bathg','bathm','bathv'):H.paint(k,['subway','#eef1ec'])
H.paint('laun',['paint','#e9ece6'])
HP=['w_oak','#b07a4a'];TI=['encau',None]
FL=dict(hall=TI,porch=TI,kitchen=['check','#d9d2c2'],bathg=['hexa','#e9e7df'],bathm=['hexa','#e3e9e6'],bathv=['penny','#dfe8ea'],laun=['slate','#a8a59c'],balm=['strand','#c9b595'],balk=['strand','#c9b595'],court=['bluest','#b9b3a6'],garden=['bluest','#b9b3a6'])
for q in H.R:H.S[q[0]+'.5']=FL.get(q[0],HP)
H.ceil(' '.join(IN_),['plast','#f6f2e8'])
H.S.update({'ext.0':['stucco','#e6d3aa'],'ext.1':['brick','#b9795c'],'ext.2':['corrug','#9aa5a5'],'ext.3':['limest','#b3a68c'],'ext.4':['paint','#f5f1e6'],'ext.6':['concr',None]})
def bed(id,x,z,yaw,t,ns):
    a(id,x,z,yaw=yaw,t=t)
    for X_,Z_ in ns:k=a('bs_nst',X_,Z_,yaw=yaw);on(k,0,.80,0,'bs_tbl');lit()
# ---- the hall, the front parlor, the dining room
r=I['hall'];a('bs_tre',2.41,3.55,yaw=E);a('umbst',2.44,4.55);w(r,1,5.45,1.75,'a_calmse');c(r,1.65,4.6,'bs_hlg');c(r,1.18,1.2,'bs_cei');c(r,1.5,-3.0,'bs_cei');w(r,1,2.2,1.65,'qu_lea') if 0 else w(r,1,.9,1.75,'bs_brg') if 0 else w(r,1,.7,1.75,'a_vethe')
r=I['parlor'];a('sy_man',-2.27,4.30,yaw=W);w(r,1,4.30,1.98,'sy_ovr');a('bs_clm',-2.45,4.30,y=1.15,yaw=W);a('bs_dom',-2.45,4.85,y=1.15,yaw=W);a('piano',.25,2.85,yaw=E);a('balch',-.38,2.85,yaw=W,t=GR);a('bs_arm',-2.10,2.72,yaw=W,t=RO);k=a('bs_stb',-2.36,3.28);H.L.pop();a('bs_set',-.95,5.55,yaw=D,t=GR);k=a('bs_stb',-1.95,5.70);on(k,0,.70,0,'bs_tbl');lit();a('bs_ete',.39,5.44,yaw=E);a('rugwr2',-.95,4.35,t='#8a6a52');c(r,-1.0,3.95,'sy_gas')
r=I['dining'];a('sy_man',-2.27,-1.20,yaw=W);w(r,1,-1.2,1.95,'a_shore');a('bs_vas',-2.45,-.75,y=1.15,yaw=W);k=a('qu_tab',-.85,.15);[a('qu_chr',-.85+x,.15+s*.72,yaw=N if s<0 else D) for s in(-1,1) for x in(-.52,.08)];on(k,0,.76,0,'sy_vwa');on(k,-.58,.76,.10,'qu_pav');on(k,.55,.76,0,'sy_pie',90);a('sy_chi',.30,-2.45,yaw=E);a('bs_tea',.24,-2.45,y=.94,yaw=E);a('ferns',-.50,-3.02) ;a('rugbs2',-.85,.15,t='#9a7a5a') if 0 else None;c(r,-.85,.15,'sy_gas')
# ---- the wing: kitchen, bathroom, laundry
r=I['kitchen'];KT='#cfd8c8';a('fridge',2.19,-4.52,yaw=E);a('no_bs2',2.29,-5.34,yaw=E,t=KT);on(top(),0,.88,0,'bread');a('sb_stv',2.30,-5.965,yaw=E);w(r,3,-5.965,2.05,'hd_can',t='#efe8d8');a('no_bs1',2.29,-6.59,yaw=E,t=KT);on(top(),.05,.88,0,'kettle');a('ct_sink',2.29,-7.34,yaw=E,t=KT);a('no_bs1',2.29,-8.03,yaw=E,t=KT);on(top(),0,.88,0,'qu_man');w(r,3,-6.90,1.88,'no_upr',t=KT);w(r,3,-7.85,1.88,'no_upr',t=KT)
for z,i in((-7.05,'caniset'),(-7.79,'plates')):a('no_bs1',-.61,z,yaw=W,t=KT);on(top(),0,.88,0,i)
k=a('no_ktb',-.20,-4.80);on(k,.30,.76,0,'qu_lam');on(k,-.30,.76,0,'sy_vfl');[a('balch',-.20+x,-4.80+s*.62,yaw=N if s<0 else D,t=t) for s in(-1,) for x,t in((-.33,OC),(.33,SG))];a('balch',.72,-4.80,yaw=90 if 0 else E,t=RO);c(r,.85,-5.4,'no_bul');c(r,.85,-7.4,'no_bul');w(r,0,1.45,1.75,'clock')
r=I['bathg'];a('ct_shwr',2.16,-9.77);a('toilet',-.58,-9.72,yaw=W);a('psink',.72,-9.95);w(r,0,.72,1.62,'bs_ovm');a('bmat',.72,-9.35);w(r,0,-.10,1.35,'towbar');w(r,2,1.5,1.55,'hooks');c(r,.9,-9.35,'bs_cei')
r=I['laun'];a('qu_tub',-.60,-11.45,yaw=W);a('washer',-.05,-10.65,yaw=D);on(top(),0,.85,0,'deterg');a('dryer',.58,-10.65,yaw=D);a('boilr',2.08,-10.68,yaw=D);a('steelsh',2.33,-11.63,yaw=E);k=top();[on(k,x,y,0,i) for x,y,i in((-.28,.13,'toolb'),(.22,.13,'pcrate2'),(-.28,.64,'cbinl'),(.24,.64,'basket'),(-.3,1.15,'ws_pnt'),(-.05,1.15,'ws_pnt'),(.28,1.15,'gbox'),(0,1.65,'bin'))];w(r,0,1.55,1.5,'epanl');a('wbasket',.35,-10.95) if 0 else None;c(r,.9,-11.3,'ko_cei')
# ---- level 2
H.y=U;r=I['hallu'];w(r,1,.3,1.70,'bs_sam');w(r,1,-2.9,1.65,'sy_str') if 0 else None;c(r,1.18,1.9,'bs_cei');c(r,1.15,-2.9,'bs_cei')
r=I['main'];bed('bs_bed',1.48,4.45,E,GR,((2.36,3.29),(2.36,5.61)));a('no_fir',-2.27,4.30,yaw=W);w(r,1,4.30,1.95,'bs_ovm');a('bs_drs',0,5.71,yaw=D);a('bs_rok',-2.18,5.52,yaw=130,t=RO);a('rugpg2',-.75,4.45,yaw=90,t='#8f9a86');c(r,-.35,4.45,'bs_gs3')
r=I['dress'];a('bs_wdr',-1.82,1.07);a('qu_war',-.23,1.06);a('no_trk',-2.29,2.25,yaw=W);w(r,2,-.25,1.65,'bs_pie') if 0 else None;a('no_sto',.25,2.45) if 0 else None;c(r,-.9,2.0,'bs_cei')
r=I['two'];a('no_bd2',-1.55,-1.90,yaw=W,t=BL);k=a('bs_nst',-2.36,-.87,yaw=W);on(k,0,.80,0,'no_tbl');lit();k=a('bs_lib',-1.35,.19,yaw=D);on(k,-.40,.77,.05,'bs_stu',180);lit();on(k,.30,.77,0,'lap',180);a('balch',-1.35,-.45,t=NV);a('no_wdr',.22,-2.65,yaw=E);w(r,1,-1.9,1.90,'a_lion') if 0 else None;a('rugro2',-.35,-1.9,yaw=90,t='#9fb0b5');c(r,-.9,-1.1,'bs_cei')
r=I['pass'];w(r,3,-4.8,1.65,'qu_lea');c(r,2.13,-4.8,'bs_cei')
r=I['bathm'];a('no_cft',-.02,-5.43,yaw=90);a('bs_toi',-.58,-4.06,yaw=D);a('bs_wst',.40,-4.05,yaw=D);w(r,2,.40,1.68,'bs_mdc') if 0 else w(r,2,.40,1.66,'bs_ovm') if 0 else w(r,2,.40,1.66,'no_mir') if 0 else w(r,2,.40,1.60,'bs_mdc');a('bmat',.0,-4.80);w(r,3,-5.55,1.35,'towbar');c(r,.3,-4.8,'bs_cei')
r=I['study'];[a('booktall',x,-6.20,yaw=D,t='#6b4128') for x in(-.45,.475)];[a('booktall',2.43,z,yaw=E,t='#6b4128') for z in(-7.02,-7.945)];k=a('bs_lib',.85,-7.98);on(k,-.45,.77,0,'globew');on(k,.50,.77,-.05,'bs_stu');lit();a('balch',.85,-7.25,yaw=D,t=GR);a('bs_arm',-.50,-7.65,yaw=W,t=OC);w(r,0,-.42,1.65,'sy_str');a('rugtu2',.85,-7.2,t='#6a5a4a') if 0 else a('rugtu1',.9,-7.1,t='#7a6a55');c(r,.85,-7.2,'bs_cei')
# ---- level 3
H.y=V;r=I['hallv'];k=a('pr_lbk',2.39,1.90,yaw=E);on(k,-.35,.88,0,'bs_dol') if 0 else on(k,-.40,.88,0,'sf_trm');on(k,.35,.88,0,'bs_blk');c(r,1.25,1.95,'bs_cei');c(r,1.15,-2.9,'bs_cei')
r=I['kids'];bed('bs_bd2',-1.47,4.35,W,BL,());bed('bs_bd2',1.47,4.35,E,OC,());[(a('bs_stb',s*2.37,5.25),on(top(),0,.70,0,'no_tbl'),lit()) for s in(-1,1)];k=a('toych',-.15,3.16);on(k,0,.46,0,'sy_rok') if 0 else None;a('bs_dol',-1.95,3.30);a('sy_bod',2.27,3.12);a('qu_cri',-.95,3.14);a('rugsun1',0,5.3) if 0 else a('ruglc1',0,5.25,t='#8fb0bd');w(r,0,-.15,1.55,'a_whaler') if 0 else None;c(r,0,4.45,'no_bul')
r=I['bathv'];a('tub',-1.72,1.20);a('toilet',-2.26,2.35,yaw=W);a('psink',-.85,2.52,yaw=D);w(r,2,-.85,1.62,'no_mir');a('bmat',-1.4,1.95);w(r,0,-.35,1.35,'towbar');c(r,-.5,1.8,'bs_cei')
r=I['three'];a('ec_be2',-1.53,-1.35,yaw=W);k=a('bs_nst',-2.36,-.53,yaw=W);on(k,0,.80,0,'no_tbl');lit();a('treadl',-1.0,-3.33);a('balch',-1.0,-2.72,yaw=D,t=RO);a('no_wdr',.22,-2.65,yaw=E);a('easel',-1.9,.10,yaw=150);a('bs_bks',-.55,.33,yaw=D) if 0 else a('pr_lbk',-.55,.39,yaw=D);on(top(),-.35,.88,0,'sy_rok');a('rugrg2',-.30,-1.35,yaw=90,t='#b9a58a');c(r,-.9,-1.2,'no_bul')
# ---- the verandas
H.y=0;r=I['porch'];a('sy_bnc',-1.05,6.50,t=GR);a('sy_bnk',.42,6.52);a('sy_kpw',-2.15,6.55);a('bs_boo',2.36,6.35) if 0 else None;w(r,0,.50,2.15,'lantw');lit()
H.y=U;r=I['balm'];k=a('sy_tbl',0,6.85,t=GR);on(k,0,.72,0,'sy_vfl') if 0 else on(k,.0,.72,0,'qu_lam');[a('sy_chr',s*.62,6.85,yaw=s*-90,t=GR) for s in(-1,1)];w(r,0,0,2.05,'lantw');lit()
H.y=V;r=I['balk'];a('qu_squ',-.02,6.62,yaw=90);w(r,0,0,1.95,'lantw');lit()
# ---- the side court and the garden
H.y=0;r=I['court'];a('qu_elk',-2.48,-5.05,y=.55,yaw=W) if 0 else None;a('sy_bnk',-2.28,-7.10);k=a('sy_tbl',-2.20,-8.35,t=GR);on(k,0,.72,0,'sy_pie');a('sy_chr',-2.20,-9.05,yaw=0,t=GR);a('sy_chr',-2.20,-7.66,yaw=D,t=GR) if 0 else None;a('sy_kpw',-2.30,-10.0);a('ferns',-2.10,-4.95) if 0 else a('sy_kpw',-2.30,-4.60);w(r,3,-8.1,2.05,'lantw');lit()
r=I['garden'];a('sy_clo',-1.45,-15.05);a('sy_bnc',-.35,-12.75,yaw=0,t=GR) if 0 else a('sy_bnc',-.45,-12.80,t=GR);a('sy_bnk',-2.25,-13.45);a('qu_bbq',2.10,-14.95,yaw=E) if 0 else None;a('sy_bwl',-.5,-13.9);a('surfb',2.42,-12.75,yaw=E);a('sy_kpw',2.25,-15.85);a('sy_bnk',2.20,-14.6);w(r,2,1.75,2.0,'lantw');lit()
J=lambda p,q:tuple(sorted((I[p],I[q])));WD='#f0ead8'
H.doors(('drgla',WD),('drgla',WD),('drpan',WD),extra={J('kitchen','court'):('drgla',WD),J('laun','garden'):('drpan','#33504a'),J('hall','porch'):('drpan','#33504a')},only=(J('parlor','dining'),))
H.save()
