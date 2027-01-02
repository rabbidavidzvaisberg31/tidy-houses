"""Furnishes the Haitian gingerbread house -> site/start_haiti.json"""
from startlib import *
H=House('haiti');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};M=H.M;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,y,x=0,z=0,t='#4fb3a9'):on(k,x,y,z,'hg_lmp',0,t);lit()
def L(r,x,z,i,t=None):c(I[r],x,z,i,t=t);lit()
def WL(r,s,u,y,i='hg_sco',t=None):w(I[r],s,u,y,i,t);lit()
CO,YE,TQ,CR,GN,BL='#d9654f','#e8a33d','#4fb3a9','#f4efe2','#7fa35a','#5b86b8'
B=lambda t:['shiplap',t]
for k,t in dict(hall='#efe6cf',salon='#dfe8d6',dining='#efcf9f',pantry='#f0ead9',study='#b9cfc4',music='#ecc4a8',bathg='#e9eee6',laun='#efe9da',kitchen='#f3e3b4',land='#efe6cf',main='#c4dcdc',dress='#efe4d2',mbath='#e6eeea',two='#f2d6a0',three='#eec3bb',bathu='#dfeae6',attic='#efe6cf',art='#f2ecdd',play='#cfe0c0',twa='#dfe8d6',twb='#c4dcdc',twc='#bcd3e2').items():H.paint(k,B(t))
W0=['widep','#9a7f66'];TL=['square','#d9d2c2']
FL=dict(hall=['ciment',None],pantry=['terra','#dcb296'],kitchen=['terra','#dcb296'],laun=['limest','#b9b2a4'],bathg=['encau',None],mbath=['encau',None],bathu=TL)
for k in 'salon dining study music land main dress two three attic art play twa twb twc'.split():FL[k]=W0
for k in 'gal gals ugal ugals bgal'.split():FL[k]=['widep','#a9a196'];H.S[k+'.4']=['paint','#dfe9e6']
for k,v in FL.items():H.S[k+'.5']=v
H.ceil(' '.join(q[0] for q in H.R[:22]),B('#f4f0e6'))
H.S.update({'ext.0':['clap','#a5cfc8'],'ext.1':['paint','#c04f3c'],'ext.2':['corrug','#a4513f'],'ext.3':['brick',None],'ext.4':['paint','#f4efe2'],'ext.6':['concr',None]})
# ---- hall and landings
L('hall',.5,4.06,'hg_pen');L('hall',.5,.56,'hg_pen');L('hall',.3,-3.81,'hg_pen');a('umbst',1.17,4.22);k=a('hg_par',.86,-.45);on(k,0,.73,0,'hn_vas');w(I['hall'],3,-.45,1.72,'mirr');a('hg_cha',1.05,.75,yaw=E);w(I['hall'],0,-.72,1.7,'hg_met');a('ferns',-.72,-5.55)
H.y=M.U1;L('land',.5,.56,'hg_pen');L('land',.35,-3.81,'hg_pen');L('land',.0,4.06,'hg_pen');a('booklow',1.15,1.55,yaw=E,t='#6a3c28');on(top(),-.35,.76,0,'globew');a('hg_arm',1.0,-.35,yaw=E);w(I['land'],3,-.35,1.75,'a_boating');a('hg_hib',.95,-2.75) ;w(I['land'],3,-2.0,1.75,'hg_fis')
H.y=M.U2;L('attic',.5,.4,'hg_cei',CR);L('attic',.3,-4.2,'hg_cei',CR);L('attic',.0,3.6,'hg_cei',CR);a('booklow',1.15,2.2,yaw=E,t='#6a3c28');a('hg_rok',.75,3.55,yaw=-130,t=YE);k=a('shoer',1.18,-2.55,yaw=E);a('rugr2',0 if 0 else .1,-4.7,t='#d98f6c');H.y=0
# ---- the salon and the tower corner
L('salon',3.5,1.76,'hg_chd');a('rugw',3.75,2.15,yaw=90,t='#c9a878');a('hg_set',5.17,2.15,yaw=E);k=a('hg_par',3.85,2.15);on(k,-.05,.73,.05,'hg_cof',15);a('hg_arm',4.35,.78);a('hg_arm',4.35,3.62,yaw=D);a('ferns',1.98,3.95);a('hg_hib',5.05,4.02) if 0 else None;k=a('hg_nst',5.33,-.02+.22,yaw=E);lamp(k,.64);w(I['salon'],1,.55,1.85,'hg_pnt');w(I['salon'],2,4.65,1.85,'a_olive');k=a('hg_nst',1.72,.35,yaw=W);on(k,0,.64,0,'hg_hou',0,TQ);WL('salon',1,3.72,2.0);WL('salon',0,5.0,2.0)
L('twa',3.1,6.34,'hg_cei',CR);a('hg_rok',2.52,6.05,yaw=-25+180,t=TQ) if 0 else a('hg_rok',2.35,6.15,yaw=60,t=TQ);a('hg_rok',3.85,6.15,yaw=-60,t=TQ);k=a('hg_nst',3.1,7.42,yaw=D);on(k,0,.64,0,'hg_bwl')
# ---- dining room
L('dining',3.535,-2.3,'hg_chd');k=a('hg_tab',3.55,-2.25);on(k,-.1,.75,0,'hg_sou');on(k,.62,.75,.05,'hg_man');[a('hg_cha',3.55+x,-2.25+s*.80,yaw=0 if s<0 else D) for s in(-1,1) for x in(-.62,0,.62)];[a('hg_arm',3.55+s*1.33,-2.25,yaw=W if s<0 else E) for s in(-1,1)]
k=a('hg_sid',4.35,-3.94);lamp(k,.94,-.5,.06,YE);on(k,.45,.94,.06,'hn_vas');w(I['dining'],2,1.98,1.8,'a_peach') ;w(I['dining'],2,5.0,1.85,'a_harvest');a('ferns',5.05,-.88);WL('dining',0,3.15,2.0);WL('dining',1,-.95,2.0)
# ---- pantry and kitchen
r=I['pantry'];L('pantry',3.4,-5.2,'hg_cei',CR);a('steelsh',3.62,-4.60,yaw=D);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.30,.64,0,'jarl'),(-.10,.64,0,'jarl'),(.10,.64,0,'jarl'),(.30,.64,0,'jarl'),(0,1.15,0,'caniset'),(0,1.65,0,'pcrate2')]);a('steelsh',4.76,-4.60,yaw=D);fill([(0,.13,0,'pcrate'),(-.28,.64,0,'cansv'),(.25,.64,0,'cansv'),(-.3,1.15,0,'jarc'),(-.15,1.15,0,'jarp'),(0,1.15,0,'jarr'),(.15,1.15,0,'jarc'),(.3,1.15,0,'jarp'),(0,1.65,0,'gbox')]);k=a('hg_kit',2.05,-5.69,t=TQ);on(k,.1,.90,0,'gr_bas');a('hg_pil',4.62,-5.74);a('hg_bas',5.22,-5.62);a('broom',1.55,-4.75,yaw=W)
r=I['kitchen'];L('kitchen',3.55,-8.1,'hg_pen')
[a('hg_kit',5.30,z,yaw=E,t=TQ) for z in(-6.60,-8.42,-9.33)];K=top();a('hg_snk',5.30,-7.51,yaw=E,t=TQ);on(K-2,0,.90,0,'caniset');on(K-1,0,.90,0,'hg_bwl',90);on(K,.05,.90,0,'hg_cof',90)
a('tb_stv',2.10,-9.97,t='#ece4d0');on(top(),.14,1.00,.05,'kettle') if 0 else None;w(r,0,2.10,2.05,'hd_can');a('hg_kit',2.87,-10.0,t=TQ);on(top(),0,.90,0,'jarl');a('hg_kit',3.78,-10.0,t=TQ);on(top(),0,.90,.02,'hg_man');a('fridge',1.88,-8.42,yaw=W)
k=a('hg_par',3.60,-8.05);on(k,0,.73,0,'hg_kay') if 0 else on(k,0,.73,0,'mherb');a('hg_chp',3.60,-7.32,yaw=D,t=YE);a('hg_chp',3.60,-8.78,t=CO);w(r,2,2.25,1.75,'hg_shf',t=CO) ;WL('kitchen',0,4.60,1.95)
# ---- library
L('study',-3.535,2.6,'hg_pen');DK='#6a3c28';a('gr_bkc',-1.68,1.31,yaw=E,t=DK);a('gr_bkc',-1.68,2.51,yaw=E,t=DK);a('gr_bkc',-4.92,.91,t=DK);a('booktall',-2.33,.88,t=DK);a('gr_bkc',-5.39,3.82,yaw=W,t=DK);k=a('hg_dsk',-3.52,4.14,yaw=D);lamp(k,.76,.42,.05,YE);on(k,-.35,.76,.02,'gr_ink');a('hg_arm',-3.52,3.42);a('hg_rok',-3.05,1.90,yaw=35,t=CO);a('hg_flo',-2.32,1.42) ;lit();a('rugr',-3.3,2.1,t='#c9a06a')
# ---- music room
L('music',-3.535,-1.6,'hg_chd');a('piano',-4.35,-3.40);a('hg_chp',-4.35,-2.72,yaw=D,t=CO);w(I['music'],0,-4.35,1.95,'a_violin');a('hg_set',-1.90,-1.15,yaw=E);k=a('hg_par',-3.20,-1.15);on(k,-.1,.73,.05,'no_acc',20);on(k,.15,.73,-.15,'cu_prc') if 0 else None;a('hg_bnz',-2.35,.12,yaw=200);a('hg_mnb',-5.20,-3.35 if 0 else -2.75,yaw=W) if 0 else a('hg_mnb',-4.75,.15,yaw=D);a('no_mus',-3.30,-3.1,yaw=160);a('hg_chp',-4.15,-.75,yaw=120,t=CO);w(I['music'],3,-1.15,1.95,'a_ginger');WL('music',0,-2.35,2.0);a('rugw',-3.35,-1.3,t='#cf9a78');k=a('hg_nst',-5.33,-.55,yaw=W);on(k,0,.64,0,'cu_prc',90);WL('music',1,.15,2.0)
# ---- guest bathroom and laundry
L('bathg',-2.4,-4.7,'hg_cei',CR);a('ct_shwr',-2.88,-5.58);a('toilet',-2.05,-5.66);a('psink',-3.05,-4.33,yaw=W);w(I['bathg'],1,-4.33,1.6,'th_mir');a('bmat',-2.55,-4.35,yaw=90);w(I['bathg'],2,-2.2,1.3,'towbar')
L('laun',-4.5,-4.9,'hg_cei',CR);a('washer',-5.27,-4.24,yaw=W);on(top(),0,.85,0,'deterg');a('usink',-3.73,-5.55,yaw=E);a('steelsh',-4.02,-4.16,yaw=D);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'cansv'),(.27,.64,0,'toolb'),(0,1.15,0,'pcrate'),(0,1.65,0,'pcrate2')]);w(I['laun'],0,-5.28,1.5,'epanl');w(I['laun'],3,-4.75,1.75,'tankl') if 0 else w(I['laun'],1,-5.68,1.5,'tankl') if 0 else None;a('hn_pmp',-5.33,-5.50,yaw=W);a('broom',-4.85,-5.88)
# ---- bedrooms
H.y=M.U1
L('main',3.0,1.76,'hg_chd');a('hg_bed',4.47,2.15,yaw=E);[lamp(a('hg_nst',5.38,2.15+s*1.17,yaw=E),.64,t=CR) for s in(-1,1)];a('hg_war',1.83,1.35,yaw=W);a('hg_arm',4.55,4.05,yaw=D);a('rugw',3.9,2.15,yaw=90,t='#9fb9b4');w(I['main'],0,4.7,1.85,'a_boating') if 0 else w(I['main'],0,4.7,1.85,'a_shore');w(I['main'],1,2.55,1.8,'hg_fis');WL('main',2,4.55,1.95)
L('dress',3.6,-1.27,'hg_cei',CR);a('hg_war',3.86,-.70,yaw=D);a('rackd',3.90,-1.94);a('shoer',5.28,-2.0) ;a('hg_cha',5.25,-.68,yaw=D) ;w(I['dress'],1,-1.27,1.6,'th_mir')
L('mbath',3.5,-4.1,'hg_cei',CR);a('ps_tub',5.16,-4.10,yaw=90);a('toilet',4.72,-5.66);a('ps_van',3.95,-2.64,yaw=D);w(I['mbath'],2,3.95,1.66,'th_mir');a('bmat',4.45,-4.1,yaw=90);a('hg_scr',2.55 if 0 else 2.4,-5.72,t=CR);w(I['mbath'],2,5.05,1.3,'towbar');WL('mbath',2,3.35,1.95);WL('mbath',2,4.55,1.95);a('ferns',1.95,-3.1) if 0 else None;a('hg_bas',3.35,-5.6)
L('two',-3.535,2.6,'hg_pen');a('hg_bed',-3.9,1.86);[lamp(a('hg_nst',-3.9+s*1.17,.93),.64,t=YE) for s in(-1,1)];a('hg_war',-1.81,2.38,yaw=E);k=a('hg_dsk',-3.52,4.14,yaw=D);on(k,.3,.76,.05,'hourg');a('hg_cha',-3.52,3.46);a('rugrm' if 0 else 'rugj2',-3.9,3.05,t='#d9b274') ;w(I['two'],0,-2.05,1.8,'a_orchrd')
L('three',-3.535,-1.6,'hg_pen');[a('hg_sgl',x,-.56,yaw=D) for x in(-2.06,-3.76)];lamp(a('hg_nst',-2.91,.34,yaw=D),.64,t=CO);k=a('hg_dsk',-4.62,-3.43);on(k,.35,.76,.0,'booken');lamp(k,.76,-.4,.05,TQ);a('hg_chp',-4.62,-2.75,yaw=D,t=TQ);a('hg_war',-3.15,-3.41);a('toych',-5.33,-.25,yaw=W);on(top(),0,.46,0,'bear');w(I['three'],2,-2.91,1.85,'a_fbat');a('rugr2',-2.91,-2.1,t='#e7b36a')
L('bathu',-3.4,-4.9,'hg_cei',CR);a('ps_tub',-5.16,-4.95,yaw=90);a('toilet',-4.35,-5.66);a('pr_wst',-3.35,-4.22,yaw=D);w(I['bathu'],2,-3.35,1.66,'th_mir');a('bmat',-4.4,-4.75,yaw=90);w(I['bathu'],0,-2.5,1.3,'towbar');WL('bathu',2,-4.05,1.95);WL('bathu',2,-2.65,1.95)
L('twb',3.1,6.34,'hg_cei',CR);a('hg_rok',2.45,6.2,yaw=55,t=CR);k=a('hg_nst',3.1,7.42,yaw=D);lamp(k,.64,t=CO);a('booklow',4.25,5.55,yaw=-45,t=DK) if 0 else None;a('hg_arm',3.8,6.2,yaw=-55);a('rugr2',3.1,6.3,t='#9fb9b4')
# ---- attic
H.y=M.U2
[L('art',-2.05,z,'hg_cei',YE) for z in(-3.2,.4,3.4)];k=a('hg_dsk',-2.60,4.12,yaw=D);on(k,-.3,.76,.03,'st_pal');a('hg_chp',-2.60,3.46,t=YE);a('easel',-3.15,1.35,yaw=40);a('easel',-3.25,-.35,yaw=70);a('steelsh',-1.75,.55,yaw=E);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.3,.64,0,'ws_pnt'),(-.1,.64,0,'ws_pnt'),(.1,.64,0,'ws_pnt'),(.3,.64,0,'ws_pnt'),(0,1.15,0,'gbox'),(0,1.65,0,'pcrate2')]);a('steelsh',-1.75,1.70,yaw=E);fill([(0,.13,0,'pcrate'),(-.25,.64,0,'gbox'),(.25,.64,0,'gbox'),(0,1.15,0,'wbasket'),(0,1.65,0,'pcrate')]);w(I['art'],3,-1.6,1.85,'hg_pnt',t=YE);a('hg_chp',-2.3,1.0 if 0 else -2.2,yaw=-60,t=TQ);a('rugrb' if 0 else 'rugr',-2.9,-3.9,t='#d98f6c');a('spinw' if 0 else 'hg_bas',-3.9,-5.35)
[L('play',2.05,z,'hg_cei',YE) for z in(-3.9,-.9,2.4)];k=a('cu_dom',2.75,-4.0);[a('hg_chp',2.75+x,-4.0+z,yaw=y,t=t) for x,z,y,t in((0,-.70,0,CO),(0,.70,D,TQ),(-.70,0,W,YE),(.70,0,E,GN))];a('gm_foos',2.75,1.35);a('booklow',3.95,-1.85,yaw=E,t=DK);k=top();a('hg_par',3.55,-.55) ;k=top();on(k,0,.73,0,'hg_kay',25);a('et_stl',3.0 if 0 else 2.85,-.45);a('beanb',3.75,3.5,t=CO);a('toych',1.78,3.65,yaw=W);k=top();on(k,0,.46,0,'hg_osl');a('hg_mar',2.45,3.75) ;w(I['play'],1,-2.9,1.8,'hg_met')
L('twc',3.1,6.34,'hg_cei',CR);a('og_tel',3.1,6.95);a('hg_arm',2.3,6.1,yaw=70);a('rugr2',3.1,6.2,t='#e7b36a');H.y=0
# ---- galleries
[L('gal',x,5.95,'hg_pen') for x in(-5.1,-.7)];[L('gals',-6.8,z,'hg_pen') for z in(-4.05,.95)];[w(I['gal'],0,s*1.03,2.0,'hg_lan') or lit() for s in(-1,1)]
k=a('hg_bnc',-3.52,5.02,t=CR);a('hg_rok',-5.55,5.45,yaw=10,t=TQ);a('hg_rok',-6.75,5.45,yaw=-15,t=CO);a('ferns',-1.62,5.18) if 0 else None;a('ppalm',-7.05,6.6) if 0 else None;a('hg_hib',-2.15,6.75) ;a('hg_hib',-4.6,6.75)
a('hg_rok',-6.35,-3.9,yaw=W,t=YE);a('hg_rok',-6.35,-5.1,yaw=W,t=GN);a('ferns',-7.25,-5.4) if 0 else None;a('bikea',-6.25,.15,yaw=0)
WL('bgal',2,-3.55,2.0,'hg_lan');WL('bgal',2,-.25,2.0,'hg_lan');WL('bgal',3,-6.45,2.0,'hg_lan');a('potcl',-5.2,-7.9);a('mherb',-4.75,-7.95) ;a('hg_chp',-1.1,-6.5,yaw=D,t=BL);a('basket',.95,-7.95);a('dryrk',-1.55,-7.75)
H.y=M.U1;[WL('ugal',0,s*1.0,1.95,'hg_lan') for s in(-1,1)];WL('ugal',0,-5.35,1.95,'hg_lan');[WL('ugals',3,z,1.95,'hg_lan') for z in(.55,-3.2)]
a('hg_rok',-1.75,5.35,yaw=15,t=YE);a('hg_rok',-3.55,5.35,yaw=-15,t=YE);k=a('hg_nst',-2.65,4.95);on(k,0,.64,0,'hg_mar') if 0 else on(k,0,.64,0,'hg_cof');a('hg_bnc',-6.30,-4.6,yaw=W) if 0 else a('hg_bnc',-6.12,-4.55,yaw=E,t=CR);a('hg_hib',.7,6.65);a('ferns',-7.15,6.6);a('hg_hib',-7.2,-5.3) ;a('hg_arm',-6.15,.2 if 0 else 4.0,yaw=E)
H.y=0
H.doors(('drlou','#a8523f'),('drlou','#a8523f'),('drpan','#efe8d8'),extra={})
H.save()
