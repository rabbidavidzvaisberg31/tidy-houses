"""Furnishes the balancing house -> site/start_stak.json"""
from startlib import *
H=House('stak');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);Y=H.M.Y
def fill(rows):
    k=top();[on(k,x,y,z,i_,q,t) for x,y,z,i_,q,t in [(*r,0,None)[:6] if len(r)==4 else (*r,None)[:6] for r in rows]]
def lights(r,P,id='flush'):[c(I[r],x,z,id) for x,z in P]
TC,TL,YL,SG,CR,GY='#c9724f','#3f7376','#d9a441','#8fa38a','#ece4d4','#5c6468'
FL=['w_floor3','#e2cdb2']
for q in H.R:H.paint(q[0],['paint','#f7f5f0']);H.S[q[0]+'.4']=['smooth','#fbfaf6'];H.S[q[0]+'.5']=FL
for k in 'hall bh mech store film':H.S.update({q+'.5':['polconc','#dcd9d2'] for q in('hall','bh','mech','store','film')})
for k in('hall','h2','h3','head','bh'):H.S[k+'.1']=['polconc','#d6d3cc'];H.S[k+'.0']=['polconc','#d6d3cc']   # the concrete stair tower shows inside too
for k in('wc','bath2','wc3','mbath','laun'):H.S[k+'.5']=['terraz','#efece4']
H.paint('mbath',['kitkat','#dfe8e4']);H.paint('bath2',['kitkat','#f0c9b2']);H.paint('wc3',['kitkat','#c9d6d4']);H.paint('wc',['paint',TL]);H.paint('film',['paint','#3a4a52']);H.S['film.4']=['paint','#313f46'];H.paint('store mech',['paint','#efece5'])
H.S['studio.0']=['paint','#e9b26a'];H.S['three.0']=['paint','#9dbdb8'];H.S['two.3']=['paint','#e6a58c'];H.S['lib.2']=['paint','#33484c']
for k in 'porch port terw'.split():H.S[k+'.5']=['polconc','#d2cfc8']
for k in('roof','rooft'):H.S[k+'.5']=['widep','#d9c3a6']
H.S.update({'ext.0':['smooth','#fbfaf6'],'ext.1':['cedar','#ffe2c0'],'ext.2':['concr','#d9d6cf'],'ext.3':['polconc','#cfccc5'],'ext.4':['paint','#ffffff'],'ext.6':['concr',None]})
GL=('drgla','#2b2b2b');H.doors(GL,GL,('drfla','#f7f5f0'))
# ---- the foot: hall, small bathroom, laundry, drawing room
H.y=0;r=I['hall'];a('dmat',-3.05,1.80,yaw=D,t=GY);w(r,3,-1.35,1.55,'mirr');w(r,3,-.72,1.55,'hooks');a('gv_hou',-2.50,-1.35);a('psnake',-2.50,-4.70);lights('hall',[(-2.95,1.45),(-2.95,-1.2),(-2.95,-4.4)])
r=I['wc'];a('toilet',-.62,-2.60);a('ct_basn',-.45,-1.80,yaw=D);w(r,2,-.45,1.55,'mirr');None;lights('wc',[(-1.0,-2.2)])
r=I['laun'];k=a('washer',.35,-4.66);a('dryer',.98,-4.66);on(k,0,.85,0,'deterg');a('usink',1.72,-4.62);a('steelsh',.24,-2.55,yaw=W);fill(((-.35,.64,0,'pcrate'),(.2,.64,0,'pcrate2'),(-.2,1.15,0,'towelr'),(.25,1.15,0,'towelr'),(0,1.65,0,'pcrate')));w(r,3,-3.95,1.55,'hooks');a('dmat',2.55,-2.80,yaw=90,t=GY);a('hamper',.32,-3.62);lights('laun',[(1.5,-3.3)])
r=I['studio'];a('piano',-.95,-1.07);a('gv_drs',2.42,-1.16);on(top(),.0,1.09,0,'gv_brd');a('easel',2.35,1.35,yaw=E-25);a('gv_hou',1.75,.95);a('gv_hou',-.95,-.40);c(r,.55,1.05,'gv_swg',TC);a('pmonst',-1.45,1.55);a('rugj2',.55,.95);w(r,0,.45,1.60,'art1');lights('studio',[(-1.0,.4),(1.9,.4)])
# ---- outside, under the boxes
H.y=0;a('on_plt',2.05,3.55);a('ubench',.15,2.72);a('gv_stn',-4.60,4.10)
a('osofa3',-9.9,-4.35,t=GY);a('ochair',-11.4,-2.55,yaw=W,t=TC);a('ochair',-8.4,-2.55,yaw=E,t=TC);a('coffee',-9.9,-2.65);c(I['terw'],-6.6,-1.0,'gv_swg',YL);a('polive',-11.5,1.4);a('odine',-9.3,.75);[a('ochair',-9.3+s*.55,.75+q*.85,yaw=D if q>0 else 0,t=CR) for s in(-1,1) for q in(-1,1)]
# ---- the white box
H.y=Y[2];lights('h2',[(-2.95,1.45),(-2.95,-1.2),(-2.95,-4.4)]);a('gv_tes',-2.52,-.55);on(top(),0,.52,0,'gv_gyr');w(I['h2'],3,-.55,1.60,'cg_plk')
r=I['dress'];a('wardr',-7.65,-.78,yaw=W);a('wardr',-5.47,-.78,yaw=E);a('on_bnc',-6.55,.45,yaw=0);a('mirf',-5.45,.45,yaw=E);a('shoer',-7.80,.45,yaw=W);lights('dress',[(-6.55,-.3),(-6.55,1.4)])
r=I['mbath'];a('on_tub',-6.35,-4.42);a('on_van',-5.40,-2.62,yaw=E);w(r,3,-2.62,1.62,'on_mir');a('toilet',-7.64,-2.25,yaw=W);a('bmat',-6.35,-3.55);a('pfern',-7.65,-4.70);lights('mbath',[(-6.5,-2.6),(-6.5,-4.3)])
r=I['main'];k=a('gv_bed',-10.70,-3.80,t=CR);on(k,-1.17,.425,-.92,'gv_mon');lit();on(k,1.17,.425,-.92,'books');a('rugrg1',-10.7,-1.6);a('gv_drs',-8.42,-.85,yaw=E);on(top(),0,1.09,0,'gv_lev');a('on_arm',-12.65,.55,yaw=60,t=TL);a('gv_tes',-12.75,-.55);on(top(),0,.52,0,'booken');c(r,-11.3,1.05,'gv_mob');lights('main',[(-10.7,-.9),(-12.6,-3.4),(-8.9,-3.4)])
r=I['bath2'];a('shower',-1.52,-2.40);a('toilet',-.48,-2.60);a('ct_basn',-.42,-1.35,yaw=E);w(r,3,-1.35,1.55,'mirr');a('ct_basn',-.42,-.45,yaw=E);w(r,3,-.45,1.55,'mirr');w(r,1,-.9,1.25,'towbar');a('bmat',-1.25,-1.55);lights('bath2',[(-1.1,-1.6),(-1.1,.1)])
r=I['gal2'];a('booklow',.35,1.14);fill(((-.30,.16,0,'books'),(.30,.16,0,'booken'),(.45,.46,0,'blocks'),(-.3,.46,0,'booken'),(0,.76,0,'gv_brd')));a('booklow',1.85,1.14);fill(((-.30,.16,0,'booken'),(.30,.16,0,'books'),(.40,.46,0,'books'),(-.3,.46,0,'ency'),(-.35,.76,0,'gv_lev')));w(r,0,1.10,1.75,'gv_shl');lights('gal2',[(-1.0,1.55),(1.2,1.55),(3.5,1.55)])
r=I['two'];a('on_bd1',1.15,-3.70,t=TC);a('gv_tes',2.42,-4.62);on(top(),0,.52,0,'gv_mon');lit();a('on_dsk',4.33,-3.35,yaw=E);k=top();on(k,-.05,.755,.02,'lap');on(k,-.55,.755,-.05,'gv_crd');a('officec',3.62,-3.35,yaw=W);a('gv_lea',.17,-1.05,yaw=W);a('beanb',1.55,-.35,yaw=200,t=YL);a('rugrb',2.30,-1.55);a('wardr',4.35,-1.45,yaw=E);lights('two',[(2.3,-1.5),(2.3,-3.8)])
r=I['three'];a('on_bd1',7.10,-3.70,t=TL);a('gv_tes',8.42,-4.62);on(top(),0,.52,0,'gv_mon');lit();a('wardr',5.17,-2.95,yaw=W);a('gv_lea',5.02,-1.35,yaw=W);a('on_dsk',7.35,1.80,yaw=D);k=top();on(k,.05,.755,0,'lap');on(k,.55,.755,0,'gv_gyr');a('officec',7.35,1.08,yaw=0);a('rugrg1',7.2,-1.25);c(r,8.55,-.75,'gv_swg',YL);lights('three',[(7.1,-1.4),(5.6,1.3),(8.6,1.2)])
# ---- the timber box
H.y=Y[3];lights('h3',[(-2.95,1.45),(-2.95,-1.2),(-2.95,-4.4)]);a('gv_hou',-2.50,-1.55)
r=I['kit'];a('fridge',-1.55,-2.55);a('kbase2',-.62,-2.65);k=top();a('krange',.22,-2.62);w(r,0,.22,2.10,'hoodc');a('kbase2',1.06,-2.65);on(k,.1,.90,-.05,'cutlc');w(r,0,-.62,1.88,'kup2');w(r,0,1.06,1.88,'kup2')
a('kbase2',2.27,-1.68,yaw=E);a('ksink',2.27,-.78,yaw=E);a('kdish',2.27,-.03,yaw=E);a('kbase2',2.27,.72,yaw=E);on(top(),0,.90,0,'bowl');k=a('on_isl',.20,-.30);on(k,-.55,.925,.05,'bread');on(k,.5,.925,0,'gv_lev');[a('on_stl',.20+q,.55,yaw=D) for q in(-.62,0,.62)];lights('kit',[(-1.0,-1.5),(1.3,-1.5),(-.9,1.2)]);[c(r,.20+q,-.30,'ky_pen') for q in(-.5,.5)]
r=I['wc3'];a('toilet',2.15,-3.80,yaw=E);a('ct_basn',.30,-3.45,yaw=W);w(r,1,-3.45,1.55,'mirr');lights('wc3',[(1.3,-4.1)]);w(r,2,1.3,1.25,'towbar')
r=I['lib'];[a('lb_str',x,-5.38,yaw=D) for x in(-1.80,-.25)];a('lb_lad',-1.35,-5.85,yaw=D);a('on_sof',-1.15,-7.45,t=TL);a('gv_tes',.95,-7.55);on(top(),0,.52,0,'books');a('gv_arc',-3.90,-7.75,t=GY);a('on_dsk',2.20,-6.65,yaw=E);k=top();on(k,-.05,.755,.02,'lap');on(k,-.55,.755,-.05,'gv_crd');a('officec',1.50,-6.65,yaw=W);a('on_arm',-4.35,-6.65,yaw=W,t=YL);lights('lib',[(-3.4,-6.4),(1.6,-6.1),(-.6,-6.2)])
r=I['live'];a('gv_lea',-2.10,2.52);a('on_sof',-4.22,5.95,yaw=W,t=CR);a('gv_ten',-2.55,5.95,yaw=90);on(top(),.2,.41,.05,'books');on(top()-1,-.25,.41,0,'on_bwl');a('on_arm',-1.15,5.05,yaw=E,t=TC);a('on_arm',-1.15,6.85,yaw=E,t=TC);a('rugj',-2.55,5.95,yaw=90);a('gv_arc',-3.60,7.95,yaw=0,t=GY);lit()
a('gv_tab',1.30,4.85,yaw=90);on(top(),.35,.75,0,'on_bwl');on(top()-1,-.65,.75,.1,'gv_brd');[a('on_chr',1.30+s*.74,4.85+z,yaw=E if s>0 else W) for s in(-1,1) for z in(-.95,-.15)];a('pmonst',2.0,7.65);c(r,1.30,4.70,'on_pn3',None);lights('live',[(-3.6,3.2),(.3,3.0),(-.2,7.6),(-2.5,5.0)])
r=I['nose'];a('on_arm',-4.48,10.30,yaw=W,t=TL);a('on_arm',2.10,9.60,yaw=E,t=TL);a('gv_tes',2.18,10.70);on(top(),0,.52,0,'gv_lev');a('pfiddle',-4.62,8.95);a('pfiddle',2.22,11.62);a('gv_stn',-4.62,11.62);lights('nose',[(-4.4,10.3),(2.1,10.3)]);c(r,-1.2,10.3,'gv_mob')
# ---- the roof
H.y=Y[4];lights('head',[(-2.95,1.45),(-2.95,-3.2)]);a('broom',-2.40,-1.2,yaw=E);a('steelsh',-2.50,-2.25,yaw=E);fill(((-.3,.64,0,'pcrate'),(.25,.64,0,'pcrate2'),(-.2,1.15,0,'towelr'),(.2,1.15,0,'towelr'),(0,1.65,0,'pcrate')))
[a('lounger',x,9.75,yaw=-90,t=CR) for x in(-3.9,-2.9,.5,1.5)];a('umbb',-1.2,9.2);a('gv_stn',2.15,11.4);a('on_plt',-4.05,3.35);a('osofa3',1.95,6.0,yaw=E,t=GY);a('coffee',.75,6.0,yaw=90);a('ochair',-.45,5.55,yaw=W,t=TC);a('ochair',-.45,6.45,yaw=W,t=TC);a('polive',-4.35,6.9)
a('gd_hib',2.05,-1.75,yaw=E);a('gd_str',-1.20,-2.10);a('bistro',.55,.85);a('ko_chr',-.15,.85,yaw=W,t=TC);a('ko_chr',1.25,.85,yaw=E,t=TC);a('polive',2.10,1.55)
# ---- the cellar that holds it all down
H.y=Y[0];lights('bh',[(-2.95,1.45),(-2.95,-1.2),(-2.95,-4.4)]);a('exting',-2.35,-.9,yaw=E)
r=I['mech'];a('boilr',.10,-2.50);a('tc_pmp',2.45,-1.10,yaw=E);a('furn',-1.20,-2.50);w(r,2,-.75,1.55,'epanl');a('exting',.6,-.52,yaw=D);lights('mech',[(-.8,-1.4),(1.5,-1.4)])
r=I['store'];a('steelsh',.72,-4.70);fill(((-.35,.13,0,'pcrate'),(.2,.13,0,'pcrate2'),(-.3,.64,0,'pcrate2'),(.3,.64,0,'pcrate'),(0,1.15,0,'pcrate')));a('steelsh',2.10,-4.70);fill(((-.35,.13,0,'pcrate'),(.2,.64,0,'pcrate2'),(-.2,1.15,0,'towelr'),(.3,1.65,0,'pcrate')));lights('store',[(1.4,-3.9)])
r=I['film'];w(r,2,.5,1.45,'pscreen');c(r,.5,1.05,'projc');[a('sofa',x,1.45,yaw=0,t=t) for x,t in((-.78,TC),(1.72,TL))];a('beanb',-.75,3.15,yaw=10,t=YL);a('beanb',1.75,3.15,yaw=-10,t=SG);a('gm_popc',-1.68,4.72,yaw=D);lights('film',[(-1.0,.6),(2.0,.6),(.5,3.4)])
H.save()
