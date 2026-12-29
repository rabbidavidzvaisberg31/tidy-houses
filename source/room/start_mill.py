"""Furnishes the windmill home -> site/start_mill.json"""
from startlib import *
import json as _j
H=House('mill');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U,T_,L_,C_=(H.R[I[k]][8] for k in('two','main','lib','cap'))
SZ={e['id']:e['s'] for e in _j.load(open('site/catalog.json'))}
GR,BL,RD,OC='#33513f','#2f4a7a','#a83a2c','#c9a14a'
top=lambda:len(H.L)
def rd(id,deg,R,t=None,g=.03,y=0,s=1,turn=0):   # against the round wall: its back to the wall at this angle (0 = +x, 90 = the front)
    W_,_,D_=SZ[id];r=math.sqrt(R*R-(W_/2)**2)-g-D_/2 if id not in('wm_shl','wm_ben') else R-g-D_/2-(.0 if s else 0);q=math.radians(deg);return a(id,r*math.cos(q),r*math.sin(q),y,math.degrees(math.atan2(-math.cos(q),-math.sin(q)))+turn,t)
R0,R1,R2,R3=4.66,4.30,4.12,4.02
# --- the big round room
r=I['living'];a('du_drw',1.08,.40);a('lh_rge',1.96,.45);w(r,0,1.96,2.08,'hoodk');a('du_snk',3.10,.40);a('tu_frg',4.08,.41);w(r,0,1.06,1.86,'du_upr');w(r,0,3.10,1.93,'du_plt')
on(1,0,.90,0,'bread');rd('wm_bin',24,R0);on(top(),-.2,.90,-.14,'gr_jug')
t=a('wm_din',2.10,2.65);on(t,0,.75,0,'gr_app');[a('du_chr',2.10+.80*math.cos(q),2.65+.80*math.sin(q),yaw=-90-math.degrees(q)) for q in(math.radians(z) for z in(15,105,195,285))];c(r,2.10,2.65,'wm_pul')
t=a('du_hrt',-2.68,.48);on(a('bs_stb',-4.02,.42),0,.70,0,'wm_mod');rd('wm_ben',153,R0,GR);a('wm_rug',-2.25,2.35,t=RD);t=a('wm_tab',-2.25,2.35);on(t,.12,.42,.1,'books2');a('du_lea',-2.30,3.42,yaw=180);a('du_arm',-1.12,2.20,yaw=E);a('du_fot',-1.35,1.55);w(r,0,-1.25,1.75,'wm_til');c(r,-2.25,2.35,'du_chd')
a('dmat',0,4.10)
r=I['hall'];a('dmat',0,-3.95);w(r,3,-2.15,1.62,'hooks');a('umbst',1.50,-3.45);w(r,3,-2.95,1.60,'wm_mir') if 0 else None;c(r,.85,-1.9,'bs_cei')
r=I['wc'];a('hitlt',-3.05,-.37,yaw=D);a('psink',-2.09,-2.05,yaw=E);w(r,3,-2.05,1.60,'du_mir');c(r,-2.8,-1.7,'bs_cei')
r=I['pantry'];[a('pshelf',2.05,z,yaw=W) for z in(-1.75,-2.96)];a('wardr',3.45,-.39,yaw=D);rd('wm_sac',333,R0);c(r,3.0,-1.7,'bs_cei')
# --- level 2
H.y=U
r=I['two'];a('du_bed',-2.72,.72);rd('wd_dsk',112,R1);on(top(),0,.93,-.12,'gr_ink') if 0 else None;a('du_chr',-1.22,2.98,yaw=-14);a('lh_drw',-.33,2.25,yaw=E);on(top(),0,.92,0,'du_tul');rd('gr_blk',131,R1);w(r,3,1.0,1.55,'a_pinkfl');a('rugrb',-2.2,2.35,t=None);c(r,-2.1,2.2,'bs_cei')
r=I['three'];a('bunk',2.35,1.16);a('gr_blk',3.45,.34,t=BL) if 0 else a('lh_nst',3.24,.30);rd('bc_drs',45,R1);rd('rhorse',14,R1-.25,turn=60);t=rd('og_tel',68,R1-.12,turn=180);a('gchrk' if 'gchrk' in SZ else 'gr_lad',.42,3.2,yaw=W);w(r,1,2.2,1.55,'a_stars');a('rugrb',2.2,2.55 if 0 else 2.75,t=None) if 0 else a('og_rug',1.75,2.95,t='#3c4c6c');c(r,1.9,2.7,'bs_cei')
r=I['landu'];a('gr_lad',1.40,-2.55,yaw=E);w(r,3,-2.55,1.60,'a_winter');c(r,.85,-1.7,'bs_cei')
r=I['bathu'];rd('lh_tub',207,R1);a('toilet',-2.85,-.40,yaw=D);a('psink',-2.09,-1.85,yaw=E);w(r,3,-1.85,1.55,'cmir' if 'cmir' in SZ else 'du_mir');a('bmat',-2.72,-1.75,yaw=60);c(r,-2.8,-1.6,'bs_cei')
r=I['clos'];a('closet',2.10,-2.10,yaw=W);rd('steelsh',318,R1);rd('gr_box',345,R1);a('hamper',2.95,-.30,yaw=D);c(r,2.9,-1.6,'bs_cei')
# --- level 3
H.y=T_
r=I['main'];a('gr_fou',-.88,1.18,t=None);a('lh_nst',-1.98,.29);on(top(),0,.60,0,'bs_tbl');rd('wm_ben',141,R2,OC);rd('lh_rok',38,R2-.25);a('bs_stb',2.35,2.72);on(top(),0,.70,0,'books2');a('gr_blk',-.88,2.62,yaw=180,t=GR);w(r,0,1.78,1.60,'a_seasid') if 0 else None;a('dresser',3.55,.33) if 0 else None;rd('gr_urn',5,R2) if 0 else None;a('rugrb',2.0,1.75,t=None);c(r,1.0,1.9,'gr_hal');[w(r,0,-.88,1.9,'a_x')] if 0 else None
r=I['mbath'];rd('bs_tub',215,R2);a('hitlt',-3.38,-.37,yaw=D);a('no_nst',-2.10,-1.52,yaw=E);w(r,3,-1.52,1.60,'gr_mir');a('bmat',-2.45,-1.62 if 0 else -2.2,yaw=55) if 0 else None;c(r,-2.7,-1.4,'bs_cei')
r=I['dress'];a('du_kas',2.26,-1.98,yaw=W);rd('vdtab',342,R2);a('pstool',3.20,-1.02);c(r,3.0,-1.2,'bs_cei')
r=I['landv'];a('dmat',0,-3.45);c(r,.85,-1.7,'bs_cei')
# the deck round the tower
o=lambda id,deg,r=5.35,t=None:a(id,r*math.cos(math.radians(deg)),r*math.sin(math.radians(deg)),yaw=math.degrees(math.atan2(math.cos(math.radians(deg)),math.sin(math.radians(deg)))),t=t)
o('adir',28);o('bs_stb',40,5.2);on(top(),0,.70,0,'cg_lem');o('adir',52);o('no_rok',150,5.3,GR);o('ferns',172,5.4);o('gr_wis',215,4.95)
# --- the round library
H.y=L_
r=I['lib'];[rd('wm_shl',q,R3) for q in(45,135,214,331)];a('ruglf',.35,.55,yaw=0);t=a('du_gat',.35,.55);on(t,-.30,.75,.1,'bs_stu');on(t,.36,.75,-.1,'globew');on(t,.10,.75,.28,'gr_ink');a('gr_arm',-1.05,.75,yaw=W,t=GR);a('gr_arm',1.75,.70,yaw=E,t=GR);a('du_arm',.40,1.50,yaw=180);a('bs_stb',-2.30,1.0) if 0 else None;c(r,.35,.55,'wheel')
# --- under the cap
H.y=C_
r=I['cap'];c(r,0,2.35,'wm_whl');a('lh_sng',2.20,-.35,t=BL);a('lh_nst',2.22,-1.75 if 0 else .98) if 0 else None;a('rugrr2' if 'rugrr2' in SZ else 'ct_rug',.25,.35,yaw=90);a('og_tel',.55,-3.0,yaw=180) if 0 else a('bs_tel' if 'bs_tel' in SZ else 'gr_blk',1.9,-3.3) if 0 else None;a('gr_roc',-1.75,.85,yaw=105);a('gr_blk',-2.45,-.55,yaw=W,t=RD);a('ferns',-1.95,3.05) if 0 else None;a('beanbag' if 'beanbag' in SZ else 'pouf',-1.55,2.55 if 0 else 2.0,t=GR) if ('beanbag' in SZ or 'pouf' in SZ) else None;c(r,.6,-.6,'flush')
# --- below
H.y=-2.70
r=I['cst'];c(r,.85,-1.9,'lf_cei')
r=I['game'];a('parlor',-2.55,.40);on(top(),-.45,1.34,0,'bs_ste') if 'bs_ste' in SZ else None;a('pstool',-2.55,.98);rd('bs_sof',140,R0,GR) ;a('bs_stb',-2.05,3.55) if 0 else None;a('rugbf',-2.0,2.2,yaw=50) if 0 else a('ruglr',-1.75,2.05,yaw=40);a('gm_foos',2.75,1.35);t=a('gr_rnd',1.35,3.05);on(t,0,.745,0,'chess');[a('gr_lad',1.35+q*.74,3.05,yaw=E if q>0 else W) for q in(-1,1)];rd('bs_mus',92,R0) if 0 else rd('vgram',100,R0) if 0 else None;w(r,0,-.35,1.45,'a_gpiano') if 0 else None;w(r,0,2.75,1.55,'du_pic') if 0 else None;[c(r,x,z,'flush') for x,z in((-2.0,2.2),(2.1,2.1))]
r=I['mech'];a('boilr',-3.42,-.44,yaw=D);a('wheat1',-2.18,-1.55,yaw=E);a('wsoft',-2.08,-2.25,yaw=E);w(r,3,-3.0,1.45,'epanl');rd('ws_ben',216,R0) if 0 else rd('steelsh',222,R0);rd('ws_ext',196,R0);c(r,-3.0,-1.7,'flush')
r=I['laun'];q=a('washer',2.18,-1.50,yaw=W);on(q,0,.85,0,'deterg');a('dryer',2.18,-2.14,yaw=W);a('usink',2.14,-2.85,yaw=W);rd('dryrk',325,R0);a('hamper',3.55,-.30,yaw=D);c(r,3.0,-1.7,'flush')
H.y=0
E_=M.EXT;dd=lambda n,m:(I[n],I[m]);LT='#c89a6a'
fd={dd('living','porch'):('drwsta' if 'drwsta' in SZ else 'drtug',None),dd('hall','bporch'):('drgla',LT),dd('main','stage'):('drgla',LT),dd('landv','stage'):('drgla',LT)}
cd=[i for i in range(M.KI,len(H.R))];fd.update({(p,q):('drpan','#a3b0a0') for p in cd for q in cd})
H.doors(('drtug',None),('drgla',LT),('drpan','#a3b0a0'),extra=fd)
H.floor(living='terra',hall='terra',wc='bwpenny',pantry='terra',bathu='penny',mbath='hexa',laun='check',mech='concr',cst='brick',cap='cedar',porch='brick',bporch='brick',stage='cedar')
H.floor(**{k:'w_oak' for k in 'two three landu clos main landv dress lib game'.split()})
P=lambda r,t:H.paint(r,['paint',t])
P('living hall landu landv','#f1ebdd');P('pantry clos dress','#dfe4d8');P('wc','#8fa6b8');P('bathu','#c9d6dc');P('mbath','#dbe3da');P('two','#e3c1a8');P('three','#9fb6c9');P('main','#a9b79b');P('lib','#3e5548');P('cap','#efe6d2');P('game','#c8a878');P('cst laun','#ece6d6')
H.ceil(' '.join(q[0] for i,q in enumerate(H.R) if i<E_)+' game cst laun',['paint','#f8f4ea'])
H.S.update({'ext.0':['brick','#ffd9bd'],'ext.1':['thatch','#d9cdb8'],'ext.4':['paint','#f3efe4']})
H.save()
