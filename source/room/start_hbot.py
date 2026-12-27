"""Furnishes the houseboat of 1975 -> site/start_hbot.json (things then settle onto whatever is under them)"""
from startlib import *
import hbot
H=House('hbot');a,on,w,c=H.a,H.on,H.w,H.c;U=hbot.U
TEAL,CREAM,RUST,MUS='#3f8a8c','#f1ead8','#b8582f','#d2a13c'
# living room, with the helm under the left window
a('bo_hel',-5.66,-1.18,yaw=W);a('bo_chr',-4.72,-1.18,yaw=E);a('rugrb',-3.2,-.95);a('lh_sof',-3.25,-2.28);on(len(H.L),-.62,.52,.05,'pillin',t=RUST);t=a('lh_cof',-3.2,-1.05);on(t,-.2,.43,0,'books2');on(t,.28,.43,.05,'lh_shl');k=a('lh_bks',-1.80,-1.70,yaw=E)
s=a('lh_sid',-1.96,-2.46);on(s,0,.56,0,'lh_tbl');a('lh_arm',-2.24,.93,yaw=205);w(0,0,-5.72,1.55,'lh_clk');w(0,1,-2.36,1.5,'lh_bar');c(0,-3.2,-1.05,'lh_chd');c(0,-4.9,.7,'lh_cei');a('pfern',-5.64,1.22)
# galley
f=a('lh_frg',-1.03,-2.37);b=a('lh_bs2',-.28,-2.42);s=a('lh_snk',.48,-2.42);d=a('lh_bas',1.19,-2.42);r=a('lh_rge',1.12,-1.56,yaw=E);e=a('lh_bs2',1.17,-.70,yaw=E);w(1,3,-.70,1.62,'lh_upr');on(b,0,.91,0,'toast');on(d,0,.91,-.05,'pherb');on(e,0,.91,0,'coffm');on(r,-.2,.98,.05,'lh_chw')
t=a('lh_rnd',-.32,.86);a('lh_win',-1.10,.92,yaw=W);a('lh_win',.50,.86,yaw=E);a('lh_din',-.32,.06);on(t,0,.74,0,'lh_pie');on(t,.3,.74,-.2,'mug');c(1,-.32,.86,'lh_lan',on=1);c(1,.0,-1.35,'lh_cei');H.L[-1][3][0]=.05
# hall and stairs
w(2,3,-.34,1.66,'bo_vst');a('dmat',3.0,1.18,yaw=0);c(2,3.0,.75,'lh_cei');w(2,3,-2.3,1.5,'lh_por')
# bathroom
a('shower',6.26,.30);v=a('lh_van',4.12,.04);a('lh_toi',6.46,1.13,yaw=E);w(3,0,4.12,1.62,'lh_por');w(3,2,4.20,1.3,'towbar');a('bmat',5.0,.75);c(3,5.2,.7,'lh_cei')
# engine room
a('my_dsl',4.72,-2.27,yaw=E);a('my_ful',6.23,-2.36);a('my_gry',4.45,-.72,yaw=D);a('my_wat',5.92,-.71,yaw=D);w(4,3,-.76,1.55,'my_pan');w(4,2,4.10,1.42,'my_sea');w(4,2,6.62,1.10,'my_fir');c(4,5.2,-1.5,'lh_cei')
# upstairs hall
H.y=U
w(5,3,-.62,1.5,'lh_map');c(5,2.95,.95,'lh_cei');c(5,2.95,-1.9,'lh_cei');a('psnake',3.24,-2.48);w(5,0,2.1,1.5,'lh_knt')
# main bedroom
a('rugrr2',-.5,-.95);a('lh_bed',-.5,-1.62);[on(a('lh_nst',x,-2.52),0,.60,0,i) for x,i in((-1.66,'lh_tbl'),(.64,'booken'))];a('lh_war',1.16,-1.92,yaw=E);q=a('lh_drw',1.22,-.66,yaw=E);on(q,-.25,.92,0,'lh_shi');a('bo_map',-.5,1.14,yaw=D);a('lh_cap',-.5,.46);w(6,1,.75,1.5,'lh_shp');w(6,1,-1.95,1.45,'lh_wpr');c(6,-.5,-.2,'lh_cei');a('paloe',-2.16,1.3)
# bunk room
a('lh_bnk',6.22,.40,yaw=E);q=a('lh_che',3.92,-.40,yaw=W);on(q,.2,.46,0,'globew');on(q,-.25,.46,0,'books');w(7,0,4.25,1.5,'lh_whl');a('rugrb1',4.7,.7);c(7,5.1,.3,'lh_cei')
# closet, with the washer and dryer
q=a('washer',4.52,-2.42);on(q,0,.85,0,'dryer');a('lh_war',6.47,-1.92,yaw=E);a('shoer',4.40,-1.30,yaw=D);c(8,5.1,-1.9,'lh_cei')
# decks
H.y=0
a('fbox2',.45,1.93);a('fboxl',-2.05,1.93);w(9,0,1.90,1.35,'lh_rng');a('lh_rop',4.0,1.95);a('lh_hyd',5.05,2.05)
a('lo_adi',-7.35,-1.35,yaw=E);a('lo_adi',-7.35,1.45,yaw=E);on(a('de_dtb',-7.35,.05),0,.5,0,'cg_lem');a('lh_anc',-6.52,-2.40,yaw=40);a('lh_grs',-7.6,-2.5)
a('grill',8.80,-2.28,yaw=E);t=a('ri_btb',8.25,.85);on(t,0,.77,0,'cg_mug');a('cg_cha',8.25,1.65,yaw=D);a('cg_cha',8.25,.02);a('bo_fnd',7.55,2.62,yaw=D);a('cooler',7.40,.0,yaw=W);a('cg_pla',7.37,1.25)
# sun deck on the roof
H.y=U
a('bo_sun',-4.95,-1.45);a('fbox2',-4.6,1.27,yaw=D);a('lo_adi',-3.35,.40,yaw=215);a('de_dtb',-3.65,-1.55);a('mlemt',-2.98,-2.3);a('cg_pla',-5.6,.6)
H.doors(('drgla',TEAL),('drgla',TEAL),('drwsix','#c99a68'),extra={(4,11):('drwsix',TEAL)})
H.floor(living='cedar',galley=['linol','#7fb0aa'],hall='cedar',bath=['penny',None],mech='concr',landing='cedar',main='cedar',two='cedar',closet='cedar',walk='cedar',fore='cedar',aft='cedar',sun='cedar',plank='chkpl')
P=H.paint
P('living',['trencw',None]);P('living',['paint','#8fb4b0'],(1,));P('galley',['paint','#f3ecd9']);P('galley',['square',None],(0,3));P('hall landing',['trencw',None]);P('bath',['subway',None]);P('mech','#dfe3e0');P('main',['trencw',None]);P('main',['paint','#7ea3a8'],(0,));P('two',['shiplap',None]);P('closet','#efe8d8')
H.ceil('living galley hall landing main two',['shiplap',None]);H.ceil('bath mech closet',['paint','#f5f2ea'])
H.S['ext.0']=['cedar',None];H.S['ext.1']=['paint','#2f6f73'];H.S['ext.2']=['tinrf','#c9ccc8'];H.S['ext.3']=['paint','#23303c'];H.S['ext.4']=['paint','#f4f1e6']
H.save()
