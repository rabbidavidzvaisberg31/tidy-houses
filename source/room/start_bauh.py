"""Furnishes the Bauhaus house -> site/start_bauh.json (things then settle onto whatever is under them)"""
from startlib import *
import bauh
H=House('bauh');a,on,w,c=H.a,H.on,H.w,H.c;U=bauh.U
RED,BLU,YEL,BLK,GRY,WHT,CB='#a83428','#2f5a98','#d9a52c','#26272a','#8f9294','#e9e6de','#7f9daa'
m=lambda q:'='+q
# hall
a('bh_rg2',-.42,2.75,yaw=W);a('bh_cha',-.98,.42,yaw=W,t=None);w(0,1,.45,1.72,'bh_hng');w(0,1,3.45,1.62,'mirg') if 0 else w(0,1,3.40,1.60,'lo_hok') if 0 else w(0,1,3.35,1.58,'mirw');a('umbst',-1.08,2.72);c(0,-.42,3.3,'bh_cei');c(0,-.42,.2,'bh_cei')
# living room
a('bh_rug',3.95,1.75);s=a('bh_sof',5.42,1.75,yaw=E);t=a('bh_tab',4.05,1.75);on(t,.08,.43,.05,'booken',20);on(t,-.16,.43,-.06,'mug');a('bh_arm',2.72,2.55,yaw=125);a('bh_arm',2.72,.95,yaw=55,t=None)
k=a('bh_shl',1.83,.0,yaw=W);[on(k,x,y,0,i) for x,y,i in((0,.108,'books'),(-.6,.435,'books'),(.6,.435,'books2'),(-.6,.995,'books2'),(0,.995,'vase1' if 0 else 'jarp'),(0,1.395,'books'),(.6,1.395,'booken'),(-.45,1.87,'pcact'),(.45,1.87,'globew'))]
a('bh_flr',5.55,3.55,yaw=W);a('prubber',5.55,-1.12);c(1,3.9,1.75,'bh_cei')
# dining room
t=a('dtable',3.75,-3.25,yaw=0,t=m(BLK));[a('bh_cha',3.75+x,-3.25+q*.78,yaw=D if q>0 else N,t='#b8b8b8') for x in(-.5,.5) for q in(-1,1)];on(t,0,.76,0,'vfruit' if 0 else 'bowl2');b=a('dcred',4.92,-4.54,t=m(WHT));w(2,0,4.92,1.62,'bh_hn2');on(b,-.6,.71,0,'plates');on(b,.55,.71,0,'mjug');on(b,.0,.71,0,'candle');c(2,3.75,-3.25,'bh_cei')
# the fitted kitchen: everything within a step or two
a('de_drw',.16,-4.46,t=CB);a('de_snk',.90,-4.46,t=CB);r=a('de_ran',1.15,-2.44,yaw=E,t=WHT);d=a('de_drw',1.16,-1.68,yaw=E,t=CB);a('dfrid',.36,-1.79,yaw=D,t=m(WHT))
b1=a('de_bas',-.96,-3.36,yaw=W,t=CB);b2=a('de_bas',-.96,-2.60,yaw=W,t=CB);w(3,1,-2.98,1.86,'bh_ktc');on(b1,0,.91,0,'kc_brd');on(b2,.1,.91,0,'kc_msr');on(1 and d,0,.91,0,'kettle');c(3,.0,-3.1,'bh_cei');w(3,3,-1.95,1.60,'cloc') if 0 else None
# studio
d=a('bh_dsk',-4.90,3.72,yaw=D);a('bh_cha',-5.02,3.02,yaw=N,t='#ffe08a');on(d,-.35,.77,0,'st_pnc');on(d,.25,.77,.05,'st_wat');on(d,.58,.77,-.08,'st_brs');l=a('st_lom',-2.95,3.48,yaw=D);a('st_yrn',-2.05,3.75);a('st_ozb',-5.42,1.55,yaw=75);a('st_stl',-4.72,1.75)
a('st_shl',-3.05,.06);a('st_whl',-2.05,.42,yaw=-20);a('st_cnv',-4.05,.12);a('bh_blk',-3.75,1.75,yaw=15);w(4,3,3.35,1.62,'bh_hn2');c(4,-4.8,2.2,'bh_cei');c(4,-2.6,2.2,'bh_cei')
# furnace and laundry room
a('boilr',-5.42,-2.60);a('wheat1',-4.50,-2.66);a('washer',-3.94,-1.35 if 0 else -2.60,yaw=E);a('dryer',-3.94,-1.92,yaw=E);a('hamper',-3.86,-1.15,yaw=E);w(5,1,-.95,1.45,'epanl') if 0 else w(5,3,-.68,1.50,'epanl');a('broom',-5.78,-.55) if 0 else None;on(len(H.L)-1 if 0 else 1,0,0,0,'mug') if 0 else None;c(5,-4.7,-1.6,'bh_cei')
# washroom
a('toilet',-2.05,-2.64);a('tp',-1.60,-2.62);p=a('de_ped',-3.20,-1.45,yaw=W,t=WHT);w(6,1,-1.45,1.62,'de_med');w(6,1,-2.35,1.25,'towbar');a('bmat',-2.55,-1.45,yaw=W);c(6,-2.4,-1.5,'bh_cei')
# upstairs hall
H.y=U
a('bh_rg2',-.42,1.0,yaw=W);a('pcact',.95,3.72);a('bh_cha',-1.0,-.05,yaw=W,t='#8fb0e0');w(7,1,3.25,1.45,'bh_hng');c(7,-.4,3.1,'bh_cei');c(7,-.4,-.6,'bh_cei')
# main bedroom
a('bh_bed',4.45,3.12,yaw=D);[(a('ntable',x,3.90,yaw=D,t=m(BLK)),on(len(H.L),0,.55,0,i)) for x,i in((3.36,'booken'),(5.52,'candle'))];a('bh_rug',4.45,2.05) if 0 else a('bh_rg2',3.1,1.65);q=a('dresser',1.90,1.85,yaw=W,t=m(WHT));on(q,-.3,.87,0,'books2');w(8,1,1.85,1.60,'mirw');c(8,3.7,2.5,'bh_cei')
# closet and dressing corner
a('closet2',2.62,-.30);a('bh_arm',2.05,.42,yaw=W) if 0 else None;c(10,2.65,.25,'bh_cei')
q=a('dresser',4.75,-.34,t=m(WHT));on(q,-.35,.87,0,'jewel');on(q,.35,.87,0,'perfum');w(11,0,4.75,1.55,'mirw');a('bh_cha',4.75,.32,yaw=D,t='#ffe08a') if 0 else None;c(11,4.9,.2,'bh_cei')
# weaver's bedroom
a('bh_bed',5.08,-1.80,yaw=D);a('ntable',3.98,-1.0,yaw=D,t=m(WHT));on(len(H.L),0,.55,0,'booken');a('st_lom',4.35,-4.02,yaw=N) ;a('st_stl',4.35,-3.18);a('st_yrn',5.35,-4.35);k=a('bh_shl',1.83,-3.66,yaw=W);[on(k,x,y,0,i) for x,y,i in((0,.108,'st_yrn' if 0 else 'books'),(-.6,.435,'throw'),(.6,.435,'throw'),(-.6,.995,'books2'),(0,.995,'st_glz' if 0 else 'books'),(0,1.395,'throw'),(.6,1.395,'booken'))]
a('bh_rug',3.55,-2.35) if 0 else a('bh_rg2',3.1,-2.75,yaw=W);w(9,2,2.75,1.55,'bh_hn2');c(9,3.8,-2.7,'bh_cei')
# bathroom
a('tub',.30,-4.32) if 0 else a('de_bth',.28,-4.38,t=WHT);p=a('de_ped',-1.03,-3.35,yaw=W,t=WHT);w(12,1,-3.35,1.62,'de_med');a('toilet',1.14,-3.10,yaw=E);a('tp',1.36,-2.70);w(12,3,-3.95,1.25,'towbar') if 0 else w(12,2,.55,1.25,'towbar');a('bmat',.25,-3.62);a('hamper',.55,-2.76,yaw=D) if 0 else None;c(12,.1,-3.5,'bh_cei')
# roof terrace, balcony
[a('de_dck',x,1.0,yaw=y,t=t) for x,y,t in((-5.0,20,RED),(-3.7,-5,BLU))];a('oside',-4.35,1.35);t=a('mbist',-2.6,3.05);[a('bh_cha',-2.6+q*.68,3.05,yaw=E if q>0 else W,t='#ffe08a') for q in(-1,1)];on(t,0,.75,0,'mug');[a(i,x,z) for i,x,z in(('olivet' if 0 else 'prubber',-5.55,3.7),('pcact',-1.85,.25))];a('bh_cha',6.75,1.95,yaw=N,t='#b8b8b8') if 0 else a('oside',6.95,3.25);a('de_dck',6.72,2.15 if 0 else 1.95,yaw=W,t=YEL) if 0 else a('bh_cha',6.95,2.55 if 0 else 1.95,yaw=20,t='#ffe08a')
# front step, back terrace
H.y=0
a('dmat',-.45,4.72) if 0 else None;a('pcact',1.32,4.75);t=a('odine',4.55,-6.35);[a('bh_cha',4.55+x,-6.35+q*.76,yaw=D if q>0 else N,t='#8fb0e0') for x in(-.45,.45) for q in(-1,1)];on(t,0,.75,0,'bowl2');[a('prubber',x,z) for x,z in((-.8,-6.9),(5.6,-5.4))]
H.doors(('drcn',m(BLK)),('drgla',m(BLK)),('drfla',m(WHT)),only=(),skip=((1,2),(8,11)),extra={(0,1):('drfla',m(BLU)),(0,4):('drfla',m(RED)),(0,6):('drfla',m(GRY)),(0,3):('drfla',m(YEL)),(7,8):('drfla',m(BLU)),(7,9):('drfla',m(RED)),(7,12):('drfla',m(GRY))})
L_=[['linol','#8f9aa0'],['linol','#a8483a']]
for r in 'hall living dining kitchen landing main two closet nook'.split():H.S[r+'.5']=['linol','#7d878c']
H.S['kitchen.5']=['linol','#8a9ba6'];H.S['studio.5']=['w_floor0',None];H.S['two.5']=['linol','#9a5a44'];H.floor(mech='concr',wc='hexa',bath='hexa',terrace='concr',patio='concr',stoop='concr',balc='concr')
H.paint('hall living dining landing main two closet nook studio mech',WHT);H.paint('living','#7d9bb8',(1,));H.paint('dining','#c9a24a',(0,));H.paint('hall','#d9d6ce',(0,2));H.paint('landing','#b9564a',(0,)) if 0 else H.paint('landing','#d8b25a',(2,));H.paint('main','#8fa6b8',(1,));H.paint('two','#c07a5c',(1,));H.paint('studio','#b7b9b8',(3,))
H.S.update({f'{r}.{i}':['square','#eeece6'] for r in('wc','bath') for i in range(4)});H.S.update({f'kitchen.{i}':['paint','#dfe5e6'] for i in range(4)});H.S['kitchen.0']=['square','#eeece6'];H.S['kitchen.3']=['square','#eeece6']
H.S['ext.0']=['smooth','#f3f1ea'];H.S['ext.1']=['smooth','#e3e1da'];H.S['ext.2']=['concr','#a9a69e'];H.S['ext.3']=['smooth','#8d8f90'];H.S['ext.4']=['paint','#26272a']
H.save()
