"""Furnishes the brick colonial -> site/start_colon.json"""
from startlib import *
H=House('colon');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U,AT=H.M.U,H.M.AT;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
WH,NV,GR,RD,GD,CR='#f4f2ea','#2f4358','#4d6350','#8c3b35','#b8954f','#e9dfc8'
SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))}
def fill(k,*rows,hs=(.13,.64,1.15,1.65),W_=1.02):   # things side by side on the boards of a shelf, from the bottom up
    for y,q in zip(hs,rows):
        g=(W_-sum(SZ[i][0] for i in q))/len(q);x=-W_/2
        for n,i in enumerate(q):x+=g/2+SZ[i][0]/2;on(k,round(x,3),y,.02*(-1)**n,i,yaw=(4,-6,3)[n%3]);x+=SZ[i][0]/2+g/2
def lamp(x,z,yaw=0,id='gr_lam'):a('gr_cdl',x,z,yaw=yaw);on(top(),0,.70,0,id);lit()
# ---- center hall
r=I['hall'];a('dmat',0,4.15);a('rugwr',.10,1.55,yaw=90);t=a('gr_pie',-1.25,.35,yaw=W);on(t,.28,.90,0,'cn_tel');on(t,-.25,.90,0,'v5');w(r,1,.35,1.58,'gr_mir');a('gr_wis',-1.24,3.72,yaw=W);a('gr_tcl',1.34,3.55,yaw=E);a('umbst',1.28,4.25);c(r,0,3.1,'gr_hal');c(r,.35,-.55,'gr_hal')
# ---- living room: a camelback sofa before the hearth, a wing chair on each side
r=I['living'];a('gr_man',-5.98,0,yaw=W);lit();a('gr_fen',-5.55,0,yaw=W);w(r,1,0,1.97,'a_woodrd');a('rugtu',-4.05,0,yaw=90);a('cn_sof',-2.85,0,yaw=E,t=GD);t=a('cn_tlt',-3.95,0);on(t,.12,.716,.05,'gr_tea');on(t,-.2,.716,-.12,'books2')
a('wingc',-4.35,-1.38,yaw=N+10,t=NV);a('wingc',-4.35,1.38,yaw=D-10,t=NV);[lamp(-2.62,z) for z in(-1.36,1.36)]
a('gr_sec',-1.91,-2.45,yaw=E);a('cn_chr',-2.50,-2.45,yaw=W);a('gr_bkc',-1.835,-3.95,yaw=E);t=a('cn_low',-5.40,-4.38);on(t,0,.76,0,'cn_rad')
t=a('grandp',-4.85,3.62,yaw=90);a('gr_roc',-2.15,3.75,yaw=-150);lamp(-2.75,4.35);w(r,3,-.55,1.70,'a_basket');w(r,3,-1.35,1.62,'gr_sco');lit();w(r,3,.25,1.62,'gr_sco');lit();c(r,-3.9,-2.9,'no_bul');c(r,-3.6,2.9,'no_bul')
# ---- sunroom
r=I['sun'];a('cn_wsf',-8.86,0,yaw=W,t=GR);a('cn_wch',-7.50,-2.05,yaw=N-12,t=GR);a('cn_wch',-7.50,2.05,yaw=D+12,t=GR);a('rugrb',-7.85,0);a('cn_wag',-6.70,0,yaw=E);t=top();on(t,-.22,.712,0,'gr_tea');on(t,.24,.712,0,'gr_app');a('ferns',-8.68,2.36);a('ferns',-8.68,-2.36);c(r,-7.8,0,'fanrat')
# ---- dining room
r=I['dining'];X,Z=3.72,3.10;a('rugmg',X,Z);t=a('gr_ped',X,Z);[a('cn_chr',X+x,Z+q*.86,yaw=N if q<0 else D,t=NV) for q in(-1,1) for x in(-.55,.55)];[a('cn_arm',X+q*1.40,Z,yaw=W if q<0 else E,t=NV) for q in(-1,1)]
[(on(t,x,.745,0,'gr_cst'),lit()) for x in(-.45,.45)];on(t,0,.745,0,'flowb' if 'flowb' in SZ else 'v5');k=a('gr_sid',5.89,3.05,yaw=E);w(r,3,3.05,1.85,'a_oyster');a('gr_cup',5.65,1.55,yaw=-45);w(r,0,2.45,1.62,'cn_bnj');c(r,X,Z,'gr_chd')
[(w(r,1,z,1.62,'gr_sco'),lit()) for z in(3.45,)]
# ---- butler's pantry, guest bathroom
r=I['pant'];a('cn_pan',5.215,-.385);on(top(),-.66,.925,.10,'gr_tea');on(top()-1,.70,.925,.10,'candst');w(r,2,5.15,1.60,'a_strawb');c(r,4.3,.15,'flush')
r=I['powd'];a('hitlt',2.62,-.36);a('psink',2.82,.50,yaw=E);w(r,3,.50,1.62,'ky_mir');w(r,2,2.05,1.35,'towbar');a('bmat',2.25,.36);c(r,2.35,.1,'flush')
# ---- kitchen
r=I['kitchen'];a('crang',1.98,-3.30,yaw=W);w(r,1,-3.30,2.06,'hoodk');[a('no_bs1',x,-4.375) for x in(2.575,3.305,4.035,5.665)];a('ksink',4.85,-4.355);w(r,0,3.70,1.80,'no_upr');a('bread',3.30,-4.38,.885);a('kettle' if 'kettle' in SZ else 'teapo',2.55,-4.38,.885)
a('hoosr',4.80,-1.15,yaw=D);a('tu_frg',5.80,-1.16,yaw=D);t=a('gr_pem',3.95,-2.60);[a('gr_lad',3.95+q*.70,-2.60,yaw=W if q<0 else E) for q in(-1,1)];on(t,0,.72,0,'gr_app');c(r,3.95,-2.60,'ct_enam');c(r,2.5,-2.2,'flush')
# ---- mudroom, laundry
r=I['mud'];a('ec_wel',6.87,-2.38,yaw=D);w(r,3,-2.52,1.60,'hooks');w(r,2,8.52,1.60,'hooks');a('dmat',7.47,-4.05);a('dmat',7.78,-2.45);c(r,7.6,-3.3,'flush')
r=I['laun'];q=a('washer',9.95,-2.46,yaw=D);a('dryer',10.60,-2.46,yaw=D);on(q,0,.85,0,'deterg');a('usink',10.20,-4.20);a('no_bs1',11.10,-4.17);a('gw_tow',12.65,-3.35,yaw=E);a('ironb',11.35,-3.35);a('hamper',12.0,-4.22);k=a('pshelf',12.05,-2.35,yaw=D);[on(k,x,y,.02,i) for y,L in((.52,(('ct_quil',-.3),('ct_quil',.28))),(.98,(('throw',-.3),('throw',.25)))) for i,x in L];c(r,10.2,-3.3,'flush');c(r,12.0,-3.3,'flush')
# ---- the garage: two places, two doors
r=I['garage'];[a('drgas',sum(g)/2,3.6,yaw=D,wl=2,t=WH) for g in H.M.GD];a('car_hotrod',8.40,1.15,t='#22372d');a('car_roadst',11.47,1.15,t='#7a2f2b');k=a('steelsh',10.05,-1.72);fill(k,('pcrate','ws_pnt','ws_pnt'),('toolb','gbox'),('cbinl','cbinl'),('wbas2','wire'));a('ws_chr',11.15,-1.72);w(r,3,.65,1.5,'hooks');a('laddr',12.45,-1.50);w(r,1,1.2,1.60,'hooks');c(r,8.4,.6,'flush');c(r,11.4,.6,'flush')
# ---- upstairs hall
H.y=U
r=I['landu'];a('cn_set',1.06,3.60,yaw=E,t=RD);a('gr_blk',-.0,4.40,yaw=D);t=a('cn_low',1.20,1.0,yaw=E);on(t,-.2,.76,0,'gr_lam');lit();w(r,3,1.0,1.58,'gr_pgl');a('ct_rug',.55,2.0,yaw=90);w(r,1,3.95,1.55,'gr_sam');c(r,.55,2.6,'no_bul');c(r,.55,-.9,'no_bul')
# ---- main bedroom
r=I['main'];a('rughk',-3.75,.75,yaw=90);a('gr_fou',-2.73,.75,yaw=E);[lamp(-1.92,z) for z in(-.45,1.96)];a('cn_hib',-5.90,.35,yaw=W);a('gr_drs',-3.70,4.40,yaw=D);a('gr_sto',-3.70,3.72);a('wingc',-5.35,3.95,yaw=135,t=GR);lamp(-5.80,2.85);c(r,-4.1,2.2,'no_bul')
r=I['mbath'];a('no_cft',-5.74,-3.80);a('hitlt',-4.21,-4.25,yaw=E);a('psink',-4.15,-3.05,yaw=E);w(r,3,-3.05,1.62,'tu_mdc');a('gw_tow',-5.55,-1.52,yaw=D);a('bmat',-4.95,-3.75,yaw=90);w(r,3,-2.15,1.35,'towbar');c(r,-4.9,-2.6,'flush')
r=I['dress'];a('gr_war',-3.44,-3.35,yaw=W);a('rackd',-1.88,-3.80,yaw=E);a('shoer',-1.84,-2.45,yaw=E);t=a('gr_sew',-2.60,-4.45);on(t,0,.74,0,'gr_box');a('ct_rug',-2.70,-3.0,yaw=90);c(r,-2.7,-2.9,'flush')
# ---- front bedroom
r=I['two'];a('ct_rugl',4.35,2.35);a('gr_sle',4.88,2.35,yaw=E);[lamp(5.90,z) for z in(1.27,)];a('gr_chs',3.05,1.20);w(r,0,3.05,1.72,'ky_mir');t=a('gr_lib',3.70,4.32,yaw=D);on(t,-.45,.75,0,'globew');on(t,.35,.75,0,'bookr');a('gr_win',3.70,3.72);w(r,1,3.45,1.60,'a_applbl');c(r,3.3,2.6,'no_bul')
# ---- linen and sewing room
r=I['sewr'];[a('pshelf',x,.565,yaw=D) for x in(2.45,3.68)];k=top()
for q in(k-1,k):[on(q,x,y,.02,i) for y,L in((.52,(('ct_quil',-.3),('throw',.28))),(.98,(('throw',-.3),('ct_quil',.25))),(1.44,(('wbas2',-.3),('wbas2',.28)))) for i,x in L]
a('treadl',5.92,-.15,yaw=E);a('gr_win',5.35,-.15,yaw=W);a('dr_frm',4.72,.45,yaw=D);w(r,2,5.55,1.50,'tw_thr');c(r,2.9,-.1,'flush');c(r,5.0,-.1,'flush')
r=I['bathu'];a('tub',2.52,-4.22);a('hitlt',3.19,-3.05,yaw=E);a('psink',1.88,-2.75,yaw=W);w(r,1,-2.75,1.62,'cmedc');a('bmat',2.45,-3.45);w(r,3,-1.95,1.35,'towbar');a('hamper',3.22,-1.35);c(r,2.5,-2.5,'flush')
# ---- back bedroom, for a child
r=I['three'];a('cd_bd1',4.28,-3.52);lamp(5.14,-4.40);t=a('booklow',6.0,-2.55,yaw=E);on(t,-.35,.76,0,'bear');on(t,.30,.76,0,'bs_blk');a('dollh',5.90,-4.35,yaw=E);a('rhorse',5.65,-1.35,yaw=E);a('ct_rug',5.05,-3.0,yaw=90);w(r,1,-1.75,1.55,'a_orchrd');c(r,4.9,-2.6,'no_bul')
# ---- attic
H.y=AT
r=I['atth'];a('no_trk',.95,-2.55,yaw=E);a('ps_trk',-.95,-2.75,yaw=W);a('dr_frm',1.10,-1.35,yaw=E);a('ct_crat',1.28,1.55,yaw=E);c(r,.45,.35,'flush')
r=I['nookm'];a('gr_blk',0,3.60,yaw=D);on(top(),.1,.58,0,'books');c(r,0,2.95,'lh_cei')
r=I['play'];a('rugrb',-3.85,-.2);t=a('booklow',-5.98,0,yaw=W);on(t,-.35,.76,0,'bs_blk');on(t,.25,.76,0,'bs_trn');a('toych',-4.9,-2.55);a('pramd',-2.3,-2.45,yaw=-60);a('gr_roc',-3.0,1.45,yaw=-150);a('bs_dol',-5.35,1.75,yaw=135);a('wagon',-2.10,.55);a('gr_cra',-3.75,-2.45);c(r,-3.9,0,'flush')
r=I['nookl'];a('toych',H.M.DX[0],3.62,yaw=D);on(top(),0,.46,0,'bear');c(r,H.M.DX[0],2.95,'lh_cei')
r=I['train'];a('cn_trn',4.35,-1.55);t=None;w(r,3,0,1.35,'tw_rl2');a('gr_win',3.55,-.35,yaw=N+180);t=a('gr_pem',4.60,1.30);on(t,-.15,.72,0,'bs_trn');a('gr_win',3.95,1.30,yaw=W);a('gr_blk',2.55,-2.75);c(r,4.35,-.9,'flush');c(r,3.6,1.0,'flush')
r=I['nookr'];a('no_trk',H.M.DX[2],3.55,yaw=D);c(r,H.M.DX[2],2.95,'lh_cei')
# ---- basement
H.y=-2.70
r=I['cst'];w(r,3,.6,1.55,'hooks');a('ch_sld',1.22,.15);a('wagon',1.10,3.75);a('bikea',1.12,-1.45);a('bikek',.50,-1.35);w(r,0,.75,.93,'lo_ski');a('gr_blk',-1.18,1.70,yaw=W);a('tu_crq',-1.28,.55,yaw=W);a('golfb',-1.22,-.55,yaw=W);c(r,.3,.8,'flush');c(r,.3,3.3,'flush');c(r,.5,-3.6,'flush')
r=I['game'];a('gm_pool',-3.85,1.95);w(r,2,-4.2,1.35,'gm_cues');a('tu_grm',-5.62,-.45,yaw=W);a('wingc',-5.45,3.85,yaw=135,t=RD);w(r,3,1.2,1.65,'dartb');t=a('no_caf',-2.20,-.30);on(t,0,.742,0,'chess');[a('gr_win',-2.20+q*.60,-.30,yaw=W if q<0 else E) for q in(-1,)];c(r,-3.3,1.95,'ct_enam');c(r,-4.4,1.95,'ct_enam');c(r,-2.5,.1,'flush')
r=I['cold'];[a('gm_jars',x,-4.43) for x in(-5.35,-4.2,-3.05)];[a('pcrate2' if i%2 else 'pcrate',-5.68,z,yaw=W) for i,z in enumerate((-2.95,-2.40,-1.85))];a('ct_crat',-1.82,-3.0,yaw=E);a('gr_jug',-1.95,-1.75);a('gr_jug',-2.05,-2.05);c(r,-3.8,-2.6,'flush')
r=I['mech'];a('boilr',4.85,-3.92);a('wheat1',3.75,-4.05);a('wsoft',2.75,-4.05);w(r,3,-1.55,1.45,'epanl');a('usink',5.68,-2.55,yaw=E);k=a('steelsh',2.45,-.87,yaw=D);fill(k,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('cbinl','gbox'),('wire',));c(r,3.4,-2.2,'flush')
r=I['shop'];k=a('ws_ben',4.0,-.02);w(r,0,4.0,1.62,'ws_pbt');a('ws_lat',5.70,1.55,yaw=E);a('ws_dpr',5.68,2.95,yaw=E);a('ws_tsw',3.65,2.60);a('ws_chr',2.45,-.18);k=a('steelsh',2.35,4.32,yaw=D);fill(k,('toolb','ws_pnt','ws_pnt'),('cbinl','gbox'),('wbas2','wire'),('gbox','gbox'));a('msto2',4.1,.85);c(r,3.9,.7,'flush');c(r,3.9,2.7,'ct_enam')
# ---- outside: portico, terrace, the deck over the sunroom
H.y=0
[a('boxball',q*.78,5.32) for q in(-1,1)];t=a('no_caf',-4.95,-6.35);[a('gr_win',-4.95+x,-6.35+z,yaw=y) for x,z,y in((-.66,0,W),(.66,0,E))];a('gr_icb',-2.45,-6.45,yaw=E);a('topiary',-5.80,-5.25);a('topiary',-5.80,-7.80)
H.y=U
[a('lh_ych',-7.45,z,yaw=E+180+q,t=WH) for z,q in((-1.55,0),(-.35,0))];a('pfern',-8.75,2.35);a('pfern',-8.75,-2.35)
H.y=0
# ---- floors, walls, ceilings
for q in H.R:H.S[q[0]+'.5']=['w_oak','#a9713f']
H.floor(kitchen='check',pant='w_oak',powd='hexa',mud='brick',laun='check',garage='concr',mbath='hexa',bathu='hexa',sun='slate',cst='concr',game='w_oak',cold='brick',mech='concr',shop='concr',porch='slate',terr='brick',bstep='slate',apron='concr',deck=['widep','#a9b4b6'],play=['widep','#b98a5a'],train=['widep','#b98a5a'],atth=['widep','#b98a5a'],nookl=['widep','#b98a5a'],nookm=['widep','#b98a5a'],nookr=['widep','#b98a5a'])
P=lambda r,t:H.paint(r,['paint',t])
P('hall stair ld landu','#ecdfb8');P('living','#c9d2c0');P('sun','#eef0e8');P('dining','#54737a');P('pant','#dfe6df');H.paint('powd',['wstar','#c9d3dc']);P('kitchen','#f0ecd9');P('mud laun','#dfe6e2');P('garage','#ebe7db');H.paint('main',['wstripe','#d9cfae']);P('mbath','#dbe6e4');P('dress','#eee9da');P('two','#b9c7cf');P('sewr','#efe7d2');P('bathu','#e4e9dc');P('three','#d9c3bd');P('atth play nookl nookm','#ece6d4');P('train nookr','#a9bccb');P('cst','#e6e2d6');P('game','#4d6350');P('mech shop','#e8e5da')
H.ceil('hall living dining pant powd kitchen mud laun stair landu main mbath dress two sewr bathu three nookl nookm nookr atth play train game',['paint','#faf9f4']);H.ceil('sun',['beadb','#f6f7f2']);H.ceil('porch',['beadb','#c3d8dc']);H.ceil('garage cst mech shop',['paint','#f0ede4'])
H.S['ext.0']=['brick',None];H.S['ext.1']=['paint','#1f2b28'];H.S['ext.2']=['rslate','#5d646b'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['paint','#fbfaf5'];H.S['ext.6']=['concr',None]
H.doors(('drwsix','#24352f'),('drgla','#f4f2ea'),('drwsix','#f4f2ea'),skip=((I['garage'],I['apron']),))
for r in H.L:   # painted doors
    if r[1].startswith('drwsix'):r+=[None]*(8-len(r));r[8:]=[0,{'oak':['front',r[2]]}]
H.save()
