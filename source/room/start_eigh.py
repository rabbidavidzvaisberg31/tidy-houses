"""Furnishes the house of 1986 -> site/start_eigh.json (things then settle onto whatever is under them)"""
from startlib import *
import eigh
H=House('eigh');a,on,w,c=H.a,H.on,H.w,H.c;U=eigh.U
MAU,TEA,PNK,BLK,GRY,CRM='#c99aa2','#4f9a9c','#e59aae','#26272a','#9a9a9c','#efe6da'
m=lambda q:'='+q
# entry
a('pm_pla',-.88,.10,yaw=N);w(0,0,.75,1.62,'pm_mir') if 0 else None;c(0,-.2,1.6,'pm_chd');a('ei_neo' if 0 else 'pm_cst',-.94,4.10,yaw=W)
# great room: the sofa turns its back on the hall and looks at the fire
s=a('ei_sec',-3.15,2.0,yaw=E);t=a('ei_cof',-4.75,1.72,yaw=W);on(t,.25,.43,0,'pm_bwl');on(t,-.3,.43,.05,'booken',15);a('pm_fir',-6.96,2.05,yaw=W);a('ei_tor',-7.05,4.05,yaw=W);a('pm_arm',-5.7,3.55,yaw=140)
k=a('ei_eta',-6.35,-.16);[on(k,x,y,0,i) for x,y,i in((-.25,.13,'books2'),(.2,.13,'pm_vas'),(0,.57,'pm_tea'),(-.2,1.01,'pcact'),(.22,1.01,'books'),(0,1.45,'ei_neo'))];a('ppalm',-2.02,.34);w(1,0,-1.72,1.62,'pm_art') if 0 else None;a('pm_ben',-3.3,4.08,yaw=D);c(1,-4.6,1.4,'pm_chd')
# family room
v=a('pm_med',-6.10,-.82,yaw=D);on(v,0,.67,.02,'ei_tv');a('ei_vcr',-4.98 if 0 else -5.05,-.72,yaw=D) if 0 else None;b=a('pm_box',-5.0 if 0 else -7.02,-1.75,yaw=W);on(b,-.25,.49,0,'ei_vcr',0);on(b,.30,.49,-.06,'ei_tap',0);a('ei_rug',-5.9,-2.1);a('sv_lov',-5.95,-3.35,t=TEA);a('sv_bag',-4.35,-2.25,yaw=-60);a('pm_gam',-1.76,-4.35,yaw=E);a('pm_sid',-6.98,-3.55);on(len(H.L),0,.55,0,'pm_pho');[w(1,2,x,1.40,'ei_bld') for x in(-5.48,-3.22)];c(2,-5.4,-2.0,'ei_trk')
# kitchen
b1=a('pm_bas',-.88,-4.46);k=a('pm_sin',-.10,-4.46);b2=a('pm_drw',.68,-4.45);b3=a('pm_bas',1.30,-4.46);f=a('fridge',1.66,-2.72,yaw=E);b4=a('pm_drw',1.74,-1.94,yaw=E);r=a('krange',1.72,-1.22,yaw=E);w(3,3,-1.22,1.72,'khood') ;w(3,0,1.12,1.78,'pm_upr') if 0 else None
on(b4,0,.91,0,'toast');on(b2,.0,.91,0,'coffm');on(b1,.05,.91,0,'pm_tea');on(b3,.05,.91,0,'ei_crd');t=a('pm_brk',-.10,-2.45);a('pm_din',-.10,-3.12);a('pm_din',-.10,-1.78,yaw=D);on(t,0,.76,0,'fruit' if 0 else 'bowl2');c(3,.3,-3.1,'pm_bul');c(3,.3,-1.4,'pm_bul')
# exercise room
w(4,0,4.1,1.20,'gym_mir');a('ei_stp',4.15,-3.62);a('gm_bike',6.85,-3.85,yaw=E);x=a('pm_ben',6.55 if 0 else 5.95,-4.55);on(x,-.2,.51,0,'ei_box');a('gm_dumb',7.22,-2.62,yaw=E) if 0 else a('gym_bal',7.15,-2.75);c(4,4.9,-3.5,'ei_trk')
# powder room
a('pm_wc',2.62,.10,yaw=D);w(5,2,3.12,1.0,'tp') if 0 else None;a('pm_bsn',3.70,-.55,yaw=E);w(5,3,-.55,1.62,'pm_rmr');c(5,3.1,-.8,'pm_bul')
# furnace and laundry room
a('furn',4.72,.02,yaw=D);a('wheat1',4.50,-1.0);a('washer',7.24,-1.68,yaw=E);q=a('dryer',7.24,-1.02,yaw=E);on(q,0,.86,0,'deterg');a('hamper',7.30,-.32,yaw=E);w(6,1,-1.75,1.5,'epanl');c(6,5.9,-.8,'pm_bul')
# garage
a('drgar',4.9,6.6,yaw=D,wl=2,t='#d8cfc0');a('car_coupe',5.85,3.85,yaw=0,t='#b8322c')
a('gm_frz',2.60,1.30,yaw=W);a('steelsh',2.52,2.45,yaw=W);[on(len(H.L)-i_,0,y,0,i) for i_,y,i in((0,.16,'cardb'),(1,.72,'toolb'),(2,1.28,'pcrate'))];a('bikek',2.62,4.75);a('laddr',3.2,6.1,yaw=D) if 0 else a('mower',2.7,5.75);a('skate',3.05,1.95);a('trcan',4.0,.95);c(7,4.9,2.4,'pm_bul')
# upstairs
H.y=U
g=a('pm_con',-.60 if 0 else .15,-1.98 if 0 else -1.98);L_=H.L.pop();a('pm_cst',1.75,4.08,yaw=E);w(8,3,-.80,1.55,'ei_pst');a('ppalm',-.62,3.80) if 0 else a('pm_pla',-.86,3.95,yaw=W);c(8,-.2,-.9,'pm_bul');c(8,-.2,3.4,'pm_bul')
# main bedroom
a('ei_bed',6.42,3.35,yaw=E);[(a('pm_nst',7.32,z,yaw=E),on(len(H.L),0,.57,0,i)) for z,i in((2.15,'pm_tbl'),(4.55,'pm_tbl'))];q=a('pm_chs',2.50,1.55,yaw=W);on(q,0,1.13,0,'sv_btf' if 0 else 'jewel');a('pm_lou',3.55,5.75,yaw=N);w(9,1,5.15,1.25,'pm_mir');w(9,3,3.35,1.80,'pm_art');a('ei_rug',4.55,3.35,yaw=W) if 0 else None;c(9,4.9,3.4,'pm_chd')
# walk-in closet
a('rackd',2.52,-.38,yaw=W);a('shoer',4.28,-.55,yaw=E);a('hatbx',2.55 if 0 else 4.18,.12);c(10,3.3,-.3,'pm_bul')
# main bathroom
a('tub',6.62,-.62);a('pm_wc',4.96,-.45,yaw=W);a('pm_bsn',6.62,.22,yaw=D);w(11,2,6.62,1.60,'sv_mir');a('bmat',6.55,.0 if 0 else -.0);H.L.pop();c(11,6.0,-.2,'pm_bul')
# passage
c(12,4.9,-1.7,'pm_bul');w(12,0,5.2,1.55,'pm_art')
# teenager's room
a('pm_bd2',2.55,-3.66);a('pm_nst',1.72,-4.52);on(len(H.L),0,.57,0,'ei_neo');d=a('pm_tdy',-.94,-3.05,yaw=W);q=a('pm_chs',.32,-4.50);on(q,0,1.13,0,'ei_box');w(13,3,-3.55,1.60,'ei_pst');a('sv_bag',.15,-3.12,yaw=35,t=TEA) ;a('sv_skt',1.35,-2.7,yaw=20);w(13,1,-4.05,1.55,'pm_clk');a('ei_tap',1.75,-3.2,yaw=30) ;c(13,.9,-3.5,'pm_bul')
# upstairs bathroom
a('tub',4.70,-3.92,yaw=E);a('pm_wc',3.68,-4.25,yaw=W);a('pm_bsn',3.60,-3.15,yaw=W);w(14,1,-3.15,1.62,'pm_rmr');c(14,4.25,-3.5,'pm_bul')
# computer room
d=a('ei_dsk',7.26,-3.60,yaw=E);on(d,-.05,.76,-.02,'ei_com');on(d,.30,1.25,-.17,'pm_cas');on(d,-.25,1.25,-.17,'books');a('pm_dsk',6.55,-3.60,yaw=W);a('pm_bkc',5.52,-3.65,yaw=W);[on(len(H.L)-i_,x_,y_,0,i) for i_,x_,y_,i in((0,.4,.12,'books2'),(1,.0,.5,'books'))];a('printr',5.75,-4.5) if 0 else None;c(15,6.4,-3.5,'ei_trk')
# outside
H.y=0
a('dmat',-.48,4.86);a('pm_pla',1.72 if 0 else -.02 if 0 else 1.55,5.55,yaw=N);a('sv_htb',-.35,-6.35,yaw=W);a('grill',-6.45,-7.4,yaw=0);t=a('picnic',-4.8 if 0 else -3.6 if 0 else -3.55,-6.5);L_=H.L.pop();a('sv_lwn',-3.55,-7.1,yaw=20);a('sv_lwn',-2.6,-7.2,yaw=-15);a('cooler',-3.05,-6.35 if 0 else -7.45);a('sv_pln',-3.0,-5.25)
H.doors(('drsix' if 0 else 'drpan','#4f8a8c'),('drgla',CRM),('drwsix',CRM),extra={(2,17):('drgla','#efe6da'),(6,7):('drwsix',CRM),(0,7):('drwsix',CRM)},skip=((7,18),))
F='shag' if 0 else 'loop'
H.floor(entry='square',living=['loop','#d3a7ac'],family=['loop','#d3a7ac'],kitchen='check',gym=['loop','#8fb3b4'],powder='square',mech='concr',garage='concr',landing=['loop','#d3a7ac'],main=['loop','#d3a7ac'],closet=['loop','#d3a7ac'],mbath='square',teen=['loop','#8fb3b4'],bathu='square',comp=['loop','#a9b0b8'],stoop='brickb',deck='cedar',apron=['concr','#e4e0d8']);H.floor(**{'pass':['loop','#d3a7ac']})
P=lambda r,c_,ws=(0,1,2,3):H.paint(r,c_,ws)
P('entry living landing pass','#efe4d8');P('living','#e3b9b6',(1,));P('family','#e8dccb');P('family','#7fb0ae',(2,));P('kitchen','#f1e2d4');P('gym','#e9e3da');P('powder','#efcdd0');P('mech garage','#e9e5dc');P('main','#d9b3b4');P('closet','#f0e6dc');P('mbath',['square','#8fbab8']);P('teen','#8f86b8');P('teen','#e9e3da',(0,3));P('bathu',['square','#e8b6bd']);P('comp','#c9d3d3')
H.S['ext.0']=['stucco','#e6d5bf'];H.S['ext.1']=['paint','#5f9797'];H.S['ext.2']=['slate','#a89a8c'];H.S['ext.3']=['brickb','#c79a86'];H.S['ext.4']=['paint','#f3ece0'];H.S['ext.6']=['concr',None]
H.save()
