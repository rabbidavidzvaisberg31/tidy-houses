"""Furnishes the A-frame cabin of 1962 -> site/start_afram.json"""
from startlib import *
H=House('afram');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U=M.U;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
OR,TE,MU,OL,BR,CR='#c8643c','#3f6f6d','#d9a441','#6f7f5a','#7a3b32','#e7dfcd';PN=['shiplap','#e6c492'];CL=['shiplap','#ecd0a2']
F=dict(great='w_oak',kitchen='slate',pantry='slate',hall='w_oak',bath='penny',nook='w_oak',main='w_oak',dress='w_oak',loft='w_oak',two='w_oak',porch='cedar',terr='cedar',cst='flagt',game='w_oak',bunk='w_oak',bathc='slate',sauna='cedar',mech='concr',laun='slate',ski='flagt')
for k,v in F.items():H.S[k+'.5']=[v,None]
H.paint('great kitchen pantry hall nook main dress loft two game bunk cst',PN);H.paint('bath bathc',['stack','#dfe6dd']);H.paint('sauna',['cedar','#f0d8b8']);H.paint('mech laun ski',['paint','#efe8da'])
for q in H.R:H.S.setdefault(q[0]+'.4',CL if q[0] in('great','loft','two','main','nook','hall','kitchen','dress','pantry','game','bunk') else ['paint','#f6efdf'])
H.S['sauna.4']=['cedar','#f0d8b8']
H.S.update({'ext.0':['shakes','#6f5d4c'],'ext.1':['ashlar',None],'ext.2':['shakes','#7b6a58'],'ext.3':['fstone',None],'ext.4':['paint','#4a3426']})
# ---- the big room
r=I['great'];a('sv_fir',M.FX,M.FZ,yaw=90,t=OR);lit();a('af_sof',-2.45,5.32,yaw=D,t=TE);a('ruglr',-2.20,4.18,t=None);a('af_sng',-.98,2.15,yaw=E-14,t=MU);a('af_sng',-.98,3.42,yaw=E+10,t=MU);a('af_wod',-3.52,1.40,yaw=W);a('lo_sid',-.94,4.62);on(top(),0,.50,0,'books2');a('af_lmp',-.92,5.72,yaw=D-20);lit()
t=a('af_tab',2.62,4.62,yaw=90);on(t,.0,.75,.02,'af_coc');on(t,-.62,.75,.05,'chess') if 0 else None;[a('af_bnc',2.62+s*.66,4.62,yaw=90) for s in(-1,1)];w(r,1,1,1,'x') if 0 else None;c(r,2.62,4.62,'af_pnd');c(r,0,3.6,'af_pn3')
t=a('af_low',3.77,1.95,yaw=E);on(t,-.45,.81,.17,'mjug');on(t,.35,.81,.18,'binoc');a('dmat',0,6.10,yaw=D);a('prubber',3.10,6.18)
# ---- kitchen: yellow steel and a pastel range
r=I['kitchen'];YE='#ffffff'
z=-3.27
for i,d in(('sl_bas',.604),('sl_bs2',.904),('sl_snk',.962),('sl_bas',.604)):a(i,-3.44,z+d/2,yaw=W);z+=d
on(top()-3,0,.91,.03,'toast');on(top()-2,0,.91,.03,'bread');on(top()-2,0,.91,.05,'sv_per') if 0 else None
a('dfrid',-1.60,-2.90,yaw=E,t=TE);a('sl_bas',-1.55,-2.20,yaw=E);on(top(),0,.91,.02,'coffm');a('drang',-1.585,-1.50,yaw=E);a('sl_bas',-1.55,-.80,yaw=E);on(top(),0,.91,.02,'sv_fnd',t=OR)
w(r,3,-1.50,2.06,'sl_hod');w(r,3,-2.32,1.86,'sl_upr') if 0 else None;w(r,3,-.66,1.86,'sl_upr');c(r,-2.45,-1.5,'flush')
r=I['pantry'];a('pshelf',-1.45,-4.01,yaw=E) if 0 else a('steelsh',-1.50,-4.01,yaw=E);a('pcrate',-3.30,-4.05,yaw=W);a('basket',-2.75,-4.33);c(r,-2.30,-4.0,'flush')
r=I['hall'];w(r,1,-1.55,1.62,'lo_hok');w(r,1,-3.45,1.45,'lo_ski');a('sh_win',-.93,-1.35,yaw=W);a('sh_hik',-.93,-1.70,yaw=W);c(r,-.45,-4.05,'flush')
r=I['bath'];a('sl_tub',3.62,-2.96,yaw=E);a('sl_van',2.12,-2.30,yaw=D);a('toilet',2.62,-4.25);a('bmat',2.85,-3.02,yaw=90);c(r,2.35,-3.35,'flush');w(r,2,2.12,1.62,'mirr')
r=I['nook'];a('af_shr',3.24,-1.735);a('af_low',3.77,-.66,yaw=E);on(top(),-.40,.81,.18,'mjug',t=TE);a('af_sng',1.90,-1.0,yaw=38,t=OL);a('af_lmp',1.50,-1.62,yaw=20);lit();a('rugrg1',2.55,-.55,yaw=90)
# ---- bedrooms
r=I['main'];a('af_bed',-2.20,-5.78,yaw=D,t=None);a('lo_sid',-3.36,-5.02);on(top(),0,.50,0,'sv_msh',t=OR);lit();a('ddres',.76,-4.98,yaw=D);on(top(),-.45,.80,0,'dtlam');lit();w(r,2,.72,1.62,'a_winter');a('rugrg2',-.45,-6.35,yaw=90) if 0 else a('ruglr1',-.35,-6.30,yaw=90);a('af_low',-3.77,-6.52,yaw=W);c(r,-.30,-6.1,'flush')
r=I['dress'];a('sv_war',2.62,-7.17);a('sv_war',2.62,-5.05,yaw=D);a('af_low',3.77,-6.12,yaw=E);c(r,2.65,-6.1,'flush')
H.y=U
r=I['loft'];a('af_shr',1.58,-4.435);a('af_sng',-1.55,-1.35,yaw=30,t=TE);a('af_sng',-.62,-1.55,yaw=-24,t=OR);a('lo_sid',-1.02,-.72);on(top(),0,.50,0,'chess') if 0 else on(top(),0,.50,0,'books');a('rugrg2',-1.02,-1.25);a('sv_crt',-1.95,-3.2,yaw=W) if 0 else None;a('af_lmp',-1.72,-2.25,yaw=40);lit();c(r,0,-1.6,'af_pnd');a('sv_fls',1.75,-1.2,t=MU);a('sv_fls',1.70,-2.05,t=OL);a('basket',1.80,-.30)
r=I['two'];[a('ch_bd2',s*1.22,-6.40) for s in(-1,1)];a('dnigh',0,-7.25);on(top(),0,.535,0,'dtlam');lit();a('ruglr1',0,-6.1,yaw=90);w(r,2,.95,1.30,'af_tri');c(r,0,-5.95,'af_pnd');a('basket',1.55,-5.02)
# ---- downstairs
H.y=-2.70
r=I['cst'];c(r,-.5,-3.0,'flush');w(r,1,-3.4,1.5,'af_map');a('basket',-.86,-2.7) if 0 else None
r=I['game'];a('sl_tv',-3.80,3.10,yaw=W);a('tr_sof',-1.10,3.10,yaw=E);a('rugsh2',-2.40,3.10,yaw=90,t='#c8643c');a('gm_foos',-2.55,5.45,yaw=90);a('sl_bar',-3.05,1.60);w(r,3,2.55,1.60,'dartb');c(r,-2.4,2.3,'flush');c(r,-2.4,5.3,'flush');a('beanb',1.25,5.95,yaw=-140,t=TE);a('sv_crt',1.55,3.55,yaw=E);a('dfire',0,0) if 0 else None;c(r,.6,4.4,'flush')
r=I['bunk'];[a('bunk',-3.47,z) for z in(-3.46,-.82)];a('dtall',-1.50,-3.75,yaw=E);a('rugrg2',-2.15,-2.0,yaw=90);on(top()-1,0,1.185,0,'books');w(r,3,-.45,1.45,'a_pines');c(r,-2.35,-2.1,'flush')
r=I['bathc'];a('shower',3.56,-4.06);a('toilet',2.66,-4.25);a('vanity',3.79,-3.02,yaw=E) if 0 else a('sl_van',3.82,-3.36+.0,yaw=E) if 0 else a('usink',3.78,-3.10,yaw=E);a('bmat',2.75,-3.45);c(r,2.5,-3.5,'flush')
r=I['sauna'];a('wl_ben',3.49,-1.10,yaw=E);a('wl_sto',1.66,-.16,yaw=W);on(1,0,0,0,'x') if 0 else None;a('wl_buc',2.55,-.02);c(r,2.4,-1.3,'flush')
r=I['mech'];a('furn',3.55,3.00,yaw=D);a('wheat1',2.62,3.08,yaw=D);a('wsoft',3.88,1.55,yaw=E);w(r,0,3.2,1.45,'epanl');c(r,2.9,1.9,'flush')
r=I['laun'];a('washer',3.77,4.12,yaw=E);a('dryer',3.77,4.74,yaw=E);on(top()-1,0,.85,0,'deterg');a('usink',3.79,5.45,yaw=E);a('hamper',2.32,6.28);a('dryrk',2.9,6.2,yaw=D) if 0 else None;c(r,2.9,5.0,'flush')
r=I['ski'];a('af_skr',-2.75,-7.23);a('af_dry',-1.10,-7.27);a('af_bnc',.62,-7.30);a('ch_sld',1.75,-7.0);a('firwd',3.30,-7.24);w(r,2,-2.55,1.62,'lo_hok');a('sh_win',-2.8,-4.90,yaw=D);a('sh_win',-2.45,-4.90,yaw=D,t=OR);a('sh_hik',-2.1,-4.90,yaw=D);a('steelsh',2.6,-5.0,yaw=D);w(r,2,.95,1.55,'lo_ski');c(r,-2.0,-6.1,'flush');c(r,2.0,-6.1,'flush')
# ---- decks
H.y=0
a('adir',-2.9,7.75,yaw=18,t=OR);a('adir',-1.95,7.65,yaw=-8,t=OR) if 0 else a('adir',2.9,7.75,yaw=-18,t=OR);a('af_wod',-3.35,8.85,yaw=0) if 0 else None;a('hottub',-1.55,-8.62)
IN=('drwbrd','#e2b987');k0=I['cst'];ex={(k0+p,k0+q):IN for p,q in((0,1),(0,2),(0,3),(3,4),(1,5),(1,6),(0,7))}
H.doors(('drwnin','#c89a6a'),('drwnin','#c89a6a'),IN,extra=ex)
H.save()
