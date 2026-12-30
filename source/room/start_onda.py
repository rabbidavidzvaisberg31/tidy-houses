"""Furnishes the wave house -> site/start_onda.json"""
from startlib import *
H=House('onda');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);import random;rn=random.Random(7)
def turn(k,yaw):e=H.L[k-1];e[4]=math.radians(yaw);e[5]=[0,math.sin(e[4]/2),0,math.cos(e[4]/2)];return k
SEA,SA,CL,GR,IP='#8fa6a3','#c9b79a','#c98a5a','#4d6a6c','#6b4a38'
W1=['paint','#f6f4ee'];S1=['smooth','#fbfaf6']
FL=['w_floor3','#d8c0ad']
for k in 'great hall study lobby gal two three main dress loft film'.split():H.S[k+'.5']=FL
for k in 'kitchen pantry laun garage'.split():H.S[k+'.5']=['polconc','#e4e0d8']
for k in 'mbath bath'.split():H.S[k+'.5']=['terraz','#f4f1ea']
for k in 'porch dterr bterr terr kstep apron'.split():H.S[k+'.5']=['concr','#ece8df']
H.S.update({'cst.5':['terraz','#f4f1ea'],'gym.5':['rubber',None],'wine.5':['terraz','#e2dbcd'],'mech.5':['concr',None],'store.5':['concr','#e6e2da']})
for q in H.R:
    H.paint(q[0],W1);H.S.setdefault(q[0]+'.4',S1)
for k in 'great main two three dress loft kitchen garage'.split():H.S[k+'.4']=['smooth','#fdfcf9']
H.paint('mbath bath',['mosaic','#dfeeea']);H.paint('laun',['stack','#eef2ef']);H.paint('film',['paint','#3f5356']);H.S['film.4']=['paint','#33474a'];H.paint('wine',['plast','#d9c9b0']);H.paint('store mech garage',['paint','#efece5'])
H.S.update({'ext.0':['smooth','#fdfcf8'],'ext.1':['smooth','#f4f1ea'],'ext.2':['smooth','#fdfcf8'],'ext.3':['concr','#e9e5dc'],'ext.4':['paint','#ffffff']})
# ---- the great room under the wave
r=I['great'];a('on_fir',-4.17,3.60,yaw=W);lit();a('on_sof',-.95,3.60,yaw=E);a('on_cof',-2.35,3.55,yaw=90);on(top(),-.25,.305,.02,'books');a('rugr',-2.3,3.6,t='#e6ded0');a('on_arm',-3.0,5.75,yaw=150,t=SEA);a('on_arm',-3.0,1.45,yaw=28,t=SEA);a('on_plt',-3.85,.10);a('on_flo',-.55,5.85,yaw=D);lit();a('on_sid',-3.95,5.95);on(top(),0,.51,0,'booken')
k=a('on_cre',4.24,5.55,yaw=E);on(k,-.45,.75,0,'turnt');on(k,.42,.75,.02,'on_tab');lit();w(r,3,5.55,1.75,'on_rel');a('on_bnc',1.0,6.45,yaw=0);a('dmat',2.70,6.55,yaw=D);c(r,-2.2,3.1,'on_pn2');c(r,.35,2.0,'on_pn2');c(r,1.2,4.7,'on_pn2');a('on_plt',4.0,.35)
# ---- stair hall, passages, bathroom
r=I['hall'];a('pmonst',1.05,-5.62);w(r,1,-4.2,1.62,'on_mir');w(r,1,-3.35,1.75,'on_sco');lit();a('dmat',-1.17,-5.85);c(r,-1.45,-5.4,'flush')
r=I['lobby'];w(r,2,-3.05,1.60,'art1');a('on_sid',-4.12,-1.30) ;on(top(),0,.51,0,'on_bwl');c(r,-3.3,-2.1,'flush')
r=I['gal'];a('on_bnc',-5.56,-5.72,yaw=90);w(r,3,-5.2,1.55,'cg_plk');w(r,3,-3.9,1.75,'on_sco');lit();w(r,3,-.55,1.75,'on_sco');lit();c(r,-5.24,-4.6,'flush');c(r,-5.24,-.9,'flush')
r=I['bath'];a('on_van',-4.24,-4.55,yaw=W);w(r,1,-4.55,1.62,'on_mir');a('toilet',-3.92,-5.87);a('shower',-2.62,-5.68,yaw=E);a('bmat',-3.45,-4.55,yaw=90);c(r,-3.3,-4.7,'flush');w(r,3,-4.30,1.25,'towbar')
# ---- studio
r=I['study'];k=a('on_dsk',2.90,-5.82);on(k,-.05,.755,.02,'lap');on(k,-.52,.755,-.08,'on_tab');lit();a('officec',2.90,-5.10,yaw=D);k=a('on_shl',1.80,-3.35,yaw=W)
for y in(.43,.79,1.13,1.46,1.77):
    for x in(-.24,.20):q=rn.choice(['booken','books','ency','booken','bowl','books2']);on(k,x,y,0,q)
a('easel',3.85,-4.05,yaw=E-20);a('on_arm',3.75,-2.45,yaw=E+15,t=CL);a('rugr',2.95,-3.5,t='#d9cbb3');c(r,2.9,-4.3,'flush');c(r,3.2,-2.0,'flush')
# ---- kitchen and dining
r=I['kitchen'];X_=10.08;a('kbase',X_,-.06,yaw=E);a('krange',X_-.02,.62,yaw=E);w(r,3,.62,2.12,'hoodc');a('ys_snk',10.09,2.10,yaw=E);a('ys_wal',10.07,4.50,yaw=E)
k=a('on_isl',8.10,1.55,yaw=E);on(k,.55,.925,.05,'bread');on(k,-.45,.925,-.05,'on_bwl');[a('on_stl',7.42,1.55+z,yaw=W) for z in(-.62,0,.62)];[turn(c(r,8.10,1.55+z,'on_pnd'),0) for z in(-.55,.55)]
k=a('on_din',5.98,3.95,yaw=90);[a('on_chr',5.98+s*.80,3.95+z,yaw=W if s<0 else E) for s in(-1,1) for z in(-.78,0,.78)];turn(c(r,5.98,3.95,'on_pn3'),90)
k=a('on_shl',4.80,.12,yaw=W);[on(k,x,y,0,q) for y,L in((.43,('bowl','books')),(.79,('bowl','booken')),(1.13,('ency','bowl')),(1.46,('booken','books'))) for x,q in zip((-.24,.20),L)];a('on_plt',5.35,-1.62);c(r,6.4,-1.2,'flush');c(r,9.3,-1.4,'flush');c(r,9.2,4.7,'flush')
r=I['pantry'];k=a('steelsh',10.12,-4.05,yaw=E)
for y,L in((.13,('waterb','waterb','oliveo','oj')),(.64,('jarp','jarc','jarr','candyj')),(1.15,('pasta','cereal','cereal2','cracker')),(1.65,('honey','jam','pbut','pickl'))):
    for x,q in zip((-.40,-.14,.14,.38),L):on(k,x,y,.06,q)
k=a('pshelf',7.86,-3.95,yaw=W);a('pcrate',9.0,-4.72);c(r,9.0,-3.6,'flush')
r=I['laun'];k=a('washer',4.97,-4.62,yaw=W);a('dryer',4.97,-3.98,yaw=W);on(k,0,.85,0,'deterg');a('usink',4.92,-3.28,yaw=W);w(r,3,-4.45,1.6,'hooks');a('hamper',7.18,-3.55,yaw=E);a('dmat',6.16,-4.62);c(r,6.1,-3.6,'flush')
r=I['garage'];a('car_roadst',12.55,1.75,t='#3d7f86');a('bikea',14.05,-.35,yaw=0) ;w(r,1,2.2,1.25,'evwal');a('steelsh',11.35,-1.33) ;c(r,12.2,.2,'flush');c(r,12.2,3.4,'flush')
# ---- bedrooms
r=I['main'];a('on_bed',-7.95,2.13,t='#e9e0cf');[a('on_nst',-7.95+s*1.52,1.17) for s in(-1,1)];on(top()-1,0,.46,0,'on_tab');lit();on(top()-1,0,.46,0,'on_tab');lit();a('rugw',-7.95,2.75,yaw=0,t='#e6ded0');a('on_arm',-5.45,4.35,yaw=E-40,t=SEA);a('on_sid',-5.05,3.45);on(top(),0,.51,0,'books');a('on_plt',-9.55,4.75);c(r,-7.3,3.2,'on_pnd')
r=I['dress'];a('ys_war',-12.65,1.23,yaw=D);a('shoecb',-13.25,-.17);a('mirf',-10.47,.35,yaw=E);a('rugrg1',-11.5,.62);a('basket',-14.0,.35);c(r,-11.6,.4,'flush')
r=I['mbath'];a('on_tub',-12.55,3.68);a('on_van',-12.55,1.95);w(r,0,-12.55,1.62,'on_mir');a('shower',-10.84,3.88,yaw=E);a('toilet',-13.75,2.02);a('bmat',-12.55,2.70);a('pfern',-13.95,4.0);c(r,-11.9,2.75,'flush')
r=I['two'];a('on_bed',-8.96,-4.90,yaw=W,t=GR);a('on_nst',-9.93,-3.42,yaw=W);on(top(),0,.46,0,'on_tab');lit();a('on_nst',-9.93,-6.38,yaw=W);on(top(),0,.46,0,'books');k=a('on_dsk',-7.05,-6.42);on(k,0,.755,0,'on_tab');lit();a('on_chr',-7.05,-5.82,yaw=D);a('rugw',-7.9,-4.9,yaw=90,t='#cfd8d4');c(r,-7.6,-4.7,'on_pnd')
r=I['three'];a('on_bd1',-9.15,-.42,yaw=D,t=CL);a('on_nst',-7.92,.50,yaw=D);on(top(),0,.46,0,'on_tab');lit();k=a('on_shl',-6.85,.60,yaw=D);[on(k,x,y,0,q) for y,L in((.43,('books','globew')),(.79,('booken','books2')),(1.13,('bowl','booken')),(1.46,('books','ency'))) for x,q in zip((-.24,.20),L)];a('beanb',-7.2,-1.35,yaw=200,t=SEA);a('rugrb',-8.0,-1.75,t=None);w(r,0,-8.6,1.45,'surfr');c(r,-7.7,-1.3,'on_pnd')
# ---- the library in the crest
H.y=H.M.U
r=I['loft']
for s,yw in((-1,W),(1,E)):
    for z in(-5.35,-3.90,-2.45):
        k=a('booklow',s*2.78,z,yaw=yw);[on(k,x,y,0,rn.choice(['booken','ency','booken','books'])) for y in(.16,.46) for x in(-.44,.02,.46)];on(k,rn.choice((-.35,.3)),.76,0,rn.choice(['booken','books','on_bwl','globew']))
a('on_arm',-1.75,-5.05,yaw=150,t=CL);a('on_arm',1.95,-5.15,yaw=205,t=CL);a('on_sid',.35,-5.45);on(top(),0,.51,0,'on_tab');lit();a('on_flo',2.15,-1.75,yaw=D);lit();c(r,-1.55,-3.6,'on_pnd');c(r,.1,-4.1,'sm_com',on=0)
# ---- downstairs
H.y=-2.70
r=I['cst'];a('surfb',1.05,-5.90);c(r,-1.45,-1.6,'flush');c(r,-1.45,-5.3,'flush')
r=I['film'];w(r,3,1.95,1.25,'pscreen');[a('on_so2',x,1.95,yaw=W,t=GR) for x in(1.45,-.25)] ;a('rugw',2.55,1.95,yaw=90,t='#8fa6a3');[a('on_sid',2.6,z,t='#ffffff') for z in(.35,3.55)];on(top(),0,.51,0,'popc');c(r,2.1,1.95,'projc');c(r,0,4.3,'flush');c(r,3.4,4.3,'flush');c(r,3.4,-.4,'flush');a('on_plt',3.95,4.35)
r=I['gym'];w(r,1,2.0,1.15,'gym_mir') ;a('gm_tmil',-3.15,3.85,yaw=D);a('gm_bike',-2.05,3.95,yaw=D);a('gm_dumb',-2.45,-.62);a('gym_med',-3.55,-.62);a('gm_mat',-3.2,1.9,yaw=90);a('gym_bal',-1.95,2.3);c(r,-3.0,.6,'flush');c(r,-3.0,3.2,'flush')
r=I['wine'];[a('gm_wine',x,-6.02) for x in(2.62,)];[a('mwine',4.32,z,yaw=E) for z in(-5.7,-4.95,-4.2)];a('on_sid',2.55,-4.25);on(top(),0,.51,0,'on_bwl');c(r,3.0,-4.7,'flush')
r=I['mech'];a('wheat1',4.17,-2.78,yaw=E);a('wsoft',4.27,-1.42,yaw=E);w(r,0,2.9,1.45,'epanl');c(r,2.9,-2.1,'flush')
r=I['store'];w(r,1,-2.45,1.25,'surfr');w(r,1,-4.75,1.25,'surfr');[a('steelsh',x,-5.92) for x in(-3.55,)];a('surfb',-2.42,-5.85);[a('pcrate',-3.9+.6*i,-1.30,yaw=D) for i in(0,1,2)];c(r,-3.2,-2.4,'flush');c(r,-3.2,-4.8,'flush')
# ---- terraces
H.y=0
a('on_ham',-1.7,8.55,yaw=0);a('on_plt',-4.0,7.75);a('dmat',2.70,7.45)
a('on_din',7.55,8.35);[a('on_chr',7.55+x,8.35+s*.78,yaw=0 if s<0 else D) for s in(-1,1) for x in(-.62,.62)];a('on_plt',5.35,6.65)
[a('slounge',x,7.75) for x in(-9.3,-8.35)];a('on_sid',-7.55,7.4) ;a('on_plt',-5.35,6.35)
a('grill',-3.55,-6.85) ;a('on_bnc',.35,-8.85,yaw=0)
OAK=('drfla','#a8714a');WH=('drfla','#f4f2ec');k0=I['cst'];ex={}
for d in H.P['doors']:
    p,q=d[:2];ids={H.R[p][0],H.R[q][0]}
    if 'apron' in ids:ex[(p,q)]=('drgasw',None)
    elif ids&{'dterr','bterr'}:ex[(p,q)]=('drgla','#2b2b2b')
    elif ids=={'great','porch'}:ex[(p,q)]=('drfla','#8a5a3a')
    elif p>=k0:ex[(p,q)]=WH
H.doors(OAK,('drgla','#2b2b2b'),WH,extra=ex)
for e in H.L:
    if e[1].startswith('drgasw'):e[1]='drgasw'
H.save()
