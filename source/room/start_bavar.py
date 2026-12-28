"""Furnishes the Bavarian farmhouse -> site/start_bavar.json"""
from startlib import *
H=House('bavar');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U
BL,GN,RD,OC,CR='=#4f7088','=#56744f','=#8f4a36','=#caa35a','#efe6d2'
last=lambda:len(H.L)
# hall
a('dmat',0,4.45);a('ch_chs',-.92,1.15,yaw=W);w(0,1,1.15,1.62,'lo_hok');a('umbst',-1.05,4.55);w(0,1,-1.7,1.55,'ch_pap');c(0,-.35,3.0,'lo_la2');c(0,-.50,-2.2,'lo_la2')
# sitting room: the stove by the kitchen wall, the corner bench under the windows
a('ch_stv',-2.18,.88,t='=#4c7358');a('ch_cor',-5.12,3.91,yaw=W,t='#8f4a36');t=a('ch_tab',-4.78,3.58,yaw=W);[a('ch_chr',x,z,yaw=y) for x,z,y in((-4.02,3.25,E),(-4.02,3.92,E),(-4.78,2.62,N))]
on(t,0,.77,0,'by_prz');[on(t,x,.77,z,'by_mug') for x,z in((-.34,.18),(.34,.20),(-.30,-.22))];on(t,.36,.77,-.22,'candle');c(1,-4.78,3.58,'ch_pnd');w(1,3,1.72,1.62,'ch_clk')
a('lo_lov',-5.38,1.32,yaw=W,t='#56744f');a('lo_arm',-2.05,4.30,yaw=205,t='#8f4a36');a('rugw',-3.35,1.95,yaw=90,t='#d8c7a0');s=a('lo_shl',-3.55 if 0 else -2.95,4.72,yaw=D) if 0 else None;c(1,-2.7,2.5,'lo_la2')
# kitchen
a('vstove',-3.45,-4.58);a('fridge',-1.80,-4.60);k=a('lo_drw',-5.67,-4.66,yaw=W);on(k,0,.90,0,'kc_mor');a('lo_snk',-5.66,-3.60,yaw=W);k=a('lo_bas',-5.67,-2.80,yaw=W);on(k,0,.90,0,'kc_brd');k=a('lo_bas',-5.67,-2.18,yaw=W);on(k,0,.90,0,'mjug')
k=a('lo_bas',-4.55,-4.67);on(k,0,.90,0,'kc_msr') if 0 else on(k,0,.90,0,'gr_jug');t=a('gw_kta',-3.35,-2.05);[a('lo_stl',x,z) for x,z in((-3.85,-1.35),(-2.85,-1.35))];on(t,0,.75,0,'kc_rol');on(t,.38,.75,.05,'by_prz') if 0 else on(t,.38,.75,.05,'gr_app')
a('gw_dre',-2.25,-.10,yaw=D);w(2,0,-4.55,1.70,'lo_shf');c(2,-3.35,-2.05,'ch_pnd');c(2,-2.4,-3.4,'lo_la2');w(2,3,-1.6,1.75,'kc_cop')
# music room
a('piano',3.35,1.56);a('no_mus',5.35,2.05,yaw=-40);a('by_zit',2.05 if 0 else 5.45,3.95 if 0 else 2.98,yaw=E);a('ch_chr',4.75,2.98,yaw=W);a('lo_lov',3.65,4.46,yaw=D,t='#4f7088');a('lo_arm',5.35,4.25,yaw=215,t='#8f4a36');t=a('lo_cof' if 0 else 'ct_stol',3.65,3.35);on(t,0,.45,0,'pl_acc') if 0 else None;a('rugw',3.7,3.1,t='#d8c7a0');a('ch_alp',1.75,2.2,yaw=90) if 0 else None;c(3,3.6,2.95,'lo_ant');w(3,1,2.05,1.55,'no_fid') if 0 else None
# bathroom
a('lh_tub',2.45,.63);a('toilet',1.80 if 0 else 1.75,-.55,yaw=W);a('lo_wst',3.25,-.38,yaw=E);w(4,3,-.38,1.60,'mirg');w(4,2,2.45,1.45,'towbar');a('bmat',2.45,-.05);c(4,2.5,0,'lo_la2')
# pantry
a('gm_jars',4.35,.90,yaw=D);a('gm_jars',5.44,.90,yaw=D);a('by_keg',5.62,-.48,yaw=E);w(5,1,.10,1.35,'lo_shf');c(5,4.8,0,'lo_la2')
# boot room and laundry
q=a('washer',5.64,-4.62,yaw=E);a('dryer',5.64,-3.94,yaw=E);on(q,0,.85,0,'deterg');a('usink',5.68,-3.08,yaw=E);a('lo_bnc',3.65,-1.36,yaw=D);w(6,2,3.65,1.62,'lo_hok');a('boots',2.55 if 0 else 4.60,-1.42 if 0 else -4.76);a('ch_sld',1.85,-2.35,yaw=90) if 0 else a('lo_shl',2.10,-4.72);k=last();[on(k,u,y,0,i) for u,y,i in((-.25,.63,'basket'),(.28,1.05,'clean'),(-.28,1.05,'basket'),(0,1.47,'basket'))][:0];a('hamper',5.70,-1.45,yaw=D);c(6,3.6,-3.1,'lo_la2')
# the barn: now a shop for woodworking
b=a('ws_ben',-3.3,-8.3,yaw=W);on(b,.4,.90,0,'ws_pla');on(b,-.5,.90,.05,'ws_mal');a('ws_tsw',.2,-8.2);a('ws_lat',5.55,-8.3,yaw=E);a('ws_dpr',4.85,-5.75,yaw=D) if 0 else a('ws_dpr',5.55,-5.75,yaw=-135);k=a('ws_brl',-4.6,-5.48,yaw=D);on(k,.3,.90,0,'ws_sds');on(k,-.4,.90,0,'ws_jar');w(7,2,-4.6,1.75,'ws_pbt');a('ws_chr',-3.10,-5.46,yaw=D);w(7,2,1.55,1.60,'ws_frc');w(7,2,-1.2,1.55,'ws_clr');w(7,0,-3.3,1.25,'ws_lum');a('hx_hay',4.55,-10.75);a('ws_saw2',3.1,-9.6,yaw=20);a('ws_chr',-5.55,-8.3,yaw=W) if 0 else a('firwd',-5.62,-8.3,yaw=W);a('ws_mat',-2.45,-8.3,yaw=90);w(7,3,-8.3,1.7,'ws_shd') if 0 else None;a('ladd' if 0 else 'broom',5.70,-10.0 if 0 else -11.1,yaw=E) if 0 else None;[c(7,x,-8.2,'wheel') for x in(-3.0,3.0)];w(7,2,5.2 if 0 else 4.6,1.4,'ws_ext')
# upstairs
H.y=U
a('ch_chs',-.90,1.55,yaw=W);w(8,1,1.55,1.55,'ch_pap');a('lo_rck',.70,4.05,yaw=200,t='#d8c7a0');a('ferns',-.92,4.55);a('rugrr',-.35,3.0) if 0 else None;c(8,-.40,2.6,'lo_la2');c(8,-.45,-3.9,'lo_la2')
def bed(id,x,z,yaw,t=None):return a(id,x,z,yaw=yaw,t=t)
bed('by_bed',-4.90,2.95,W,BL);[on(a('lo_nig',-5.68,z,yaw=W),0,.64,0,'lo_tlp') for z in(1.72,4.18)];a('by_cup',-2.55,1.24,t=BL);a('lo_arm',-1.98,4.35,yaw=210,t='#8f4a36') if 0 else a('ch_chs',-2.95 if 0 else -3.20,2.95,yaw=W);a('rugw',-3.4,3.0,yaw=90,t='#d8c7a0');c(9,-3.4,2.7,'ch_pnd')
a('rail',-5.60,-.35 if 0 else -.60,yaw=W) if 0 else a('rail',-5.25,-.82);a('by_cup',-4.22,-.25,yaw=E,t=GN);a('hatbx',-5.75,.45);c(10,-5.0,-.1,'lo_la2')
a('ct_shwr',-3.27,-.58);a('toilet',-2.40,-.74);a('lo_wst',-2.90,.45,yaw=D);w(11,2,-2.90,1.58,'mirg');w(11,3,-.80,1.35,'towbar') if 0 else None;a('bmat',-3.27,.02) if 0 else None;c(11,-2.5,0,'lo_la2')
[bed('ch_bd2',x,-3.90,N) for x in(-5.30,-3.10)];n=a('lo_nig',-4.20,-4.70);on(n,0,.64,0,'lo_tlp');a('by_cup',-4.65 if 0 else -2.30,-1.56,yaw=D,t=RD);a('ch_chr',-1.75 if 0 else -4.75,-1.62,yaw=D);a('rugw',-3.9,-2.45,t='#d8c7a0');c(12,-3.7,-2.9,'ch_pnd')
bed('by_bed',4.90,3.28,E,GN);n=a('lo_nig',5.68,4.62 if 0 else 4.52,yaw=E);on(n,0,.64,0,'lo_tlp');a('ch_arm',3.10 if 0 else 3.05,2.36,t='=#7a3a2e');a('rugw',3.2,3.4,yaw=90,t='#d8c7a0');c(13,3.4,3.3,'ch_pnd')
# library
[a('tu_bks',x,-1.45) for x in(2.02,3.21,4.40)];a('tu_bks',5.62 if 0 else 2.65+.40,1.63,yaw=D);a('tu_bks',4.25,1.63,yaw=D);a('tu_dsk',5.60,.10,yaw=E);a('ch_chr',4.95,.10,yaw=W);a('lo_arm',2.55,.0,yaw=60,t='#56744f');n=a('ct_stol',3.35,-.35);on(n,0,.45,0,'booken');a('rugw',3.4,.1,t='#d8c7a0');a('ck_glb',5.45,1.38) if 0 else None;c(14,3.6,.1,'lo_ant') if 0 else c(14,3.6,.1,'ch_pnd')
bed('ch_bed',4.85,-3.25,E);n=a('lo_nig',5.68,-4.55,yaw=E);on(n,0,.64,0,'lo_tlp');a('by_cup',2.75,-2.16,yaw=D,t=OC);a('lo_arm',2.45,-4.40,yaw=35,t='#4f7088') if 0 else a('ch_chr',3.0,-4.68);a('rugw',3.0,-3.3,yaw=90,t='#d8c7a0');c(15,3.3,-3.4,'ch_pnd')
[a('lo_adi',x,5.72,yaw=y,t=t) for x,y,t in((-4.55,8,'#8f4a36'),(4.30,-8,'#56744f'))]
H.y=0
# outside
a('ct_stol',1.35,5.42);t=a('by_gar',-7.85,-3.1);on(t,.1,.75,.3,'by_prz');on(t,-.15,.75,-.35,'by_mug');a('lo_adi',-7.0,-.55 if 0 else -.05,yaw=200,t='#56744f')
# the cellar
H.y=H.M.PLAN['rooms'][20][8]
[a('by_keg',x,-4.45) for x in(-4.9,-3.9,-2.9)];a('gm_jars',-5.78,-2.2,yaw=W);a('gm_jars',-5.78,-1.0,yaw=W);t=a('ch_tab',-2.9,-1.8);[a('ch_chr',x,z,yaw=y) for x,z,y in((-3.5,-1.8,W),(-2.3,-1.8,E),(-2.9,-1.05,D),(-2.9,-2.55,N))];on(t,0,.77,0,'by_prz');[on(t,x,.77,z,'by_mug') for x,z in((-.3,.2),(.3,-.2))];a('lo_shl',-4.4,1.08,yaw=D);k=last();[on(k,u,y,0,i) for u,y,i in((-.28,.63,'by_mug'),(0,.63,'by_mug'),(.28,.63,'by_mug'),(-.2,1.05,'gr_jug'),(.2,1.05,'gr_jug'))];c(20,-3.6,-1.6,'lo_la2') if 0 else c(20,-3.6,-1.6,'lo_lan') if 0 else [c(20,x,z,'flush') for x,z in((-2.9,-1.8),(-3.4,-3.93),(-3.4,.33))]
a('boilr',5.35,-4.45);a('wheat1',4.35,-4.62);a('wsoft',3.45,-4.62);w(21,3,-2.4,1.45,'epanl');a('firwd',2.3,-1.0,yaw=D);c(21,3.6,-2.8,'flush')
H.y=0
H.doors(('drwbrx','#56744f'),('drwbrd','#7a4a2a'),('drwdia','#b07a4a'),extra={(7,19):('drwbrd','#7a4a2a'),(6,7):('drwbrd','#7a4a2a'),(2,18):('drwnin','#56744f'),(8,17):('drwnin','#7a4a2a'),(9,17):('drwnin','#7a4a2a'),(13,17):('drwnin','#7a4a2a'),(20,21):('drwbrd','#7a4a2a')})
H.floor(hall='flagt',stube='widep',kitchen='flagt',parlor='widep',bath='hexa',pantry='flagt',mud='flagt',barn=['widep','#b09a80'],landing='widep',main='widep',dress='widep',bathu='hexa',two='widep',three='widep',lib='widep',four='widep',porch='bluest',balc='widep',terrace='flagt',byard='bluest',base='cobble',mech='concr')
H.ceil('hall stube kitchen parlor landing main two three four lib dress pantry mud',['cedar','#d8ae80']);H.ceil('barn',['cedar','#b98f62']);H.ceil('bath bathu',['paint','#f4efe2'])
H.paint('stube',['panel','#d9a873']);H.paint('hall landing kitchen pantry mud','#f1e8d6');H.paint('parlor','#a9b9a4');H.paint('main','#b9c6cc');H.paint('three','#c9b39a');H.paint('two','#e2cfa2');H.paint('four','#c4b7a0');H.paint('lib',['panel','#c08a5a']);H.paint('dress',['shiplap','#dcb184']);H.paint('bath bathu',['zellige','#e6efe6']);H.paint('barn',['shiplap','#a87a4e']);H.paint('base',['fstone','#d8cfbd']);H.paint('mech','#e9e4d8')
H.S['balc.4']=['cedar','#c08a5a'];H.S['porch.4']=['cedar','#c08a5a']
H.S['ext.0']=['stucco','#f6f1e6'];H.S['ext.1']=['cedar','#8a5a36'];H.S['ext.2']=['rtile','#9a5a44'];H.S['ext.3']=['stucco','#d9d2c4'];H.S['ext.4']=['paint','#5b3a22']
H.save()
