"""Furnishes the underground house -> site/start_bunkr.json (things then settle onto whatever is under them)"""
from startlib import *
import bunkr
H=House('bunkr');a,on,w=H.a,H.on,H.w;m=lambda q:'='+q
WHT,BLK,GRN,TEA,RST,NVY='#efece4','#26272a','#5f7560','#1f5560','#a8552c','#2f3f5b'
SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))};SZ.update(lb_crv=[2.11,2.72,.54],lb_cr2=[2.11,2.72,.54],lb_crl=[2.11,.92,.51],lb_str=[1.55,2.72,.5],lb_lad=[.53,2.38,.71],rn_bed=[2.31,1.11,2.33],rn_sc1=[3.07,1.36,.47],rn_sc2=[3.07,1.36,.47])
WC,EC,SC,NC,CC=(bunkr.WX,bunkr.CZ),(bunkr.EX,bunkr.CZ),(bunkr.CX,bunkr.SZ),(bunkr.CX,bunkr.NZ),(bunkr.CX,bunkr.CZ);RI=bunkr.RI-.015;I=bunkr.IX
C_,f=WC,None
def level(k):H.y=-bunkr.HF*k
def r(id,ang,y=None,t=None,in_=0,R=None,C=None,turn=0):   # against a round wall, facing the middle; ang: from +x towards +z. y: hung on it with its middle that high
    C=C or WC;R=R or (RI if C is CC else math.hypot(bunkr.HW,.75)-.015);wd,_,d=SZ[id];g=math.radians(ang);curv=id[:5] in('lb_cr','rn_sc');q=(R if curv else math.sqrt(R*R-wd*wd/4))-(d/2+.025 if y is None else .004)-in_
    return a(id,C[0]+q*math.cos(g),C[1]+q*math.sin(g),y or 0,math.degrees(math.atan2(-math.cos(g),-math.sin(g)))+turn,t,wl=-1 if y is None else (0 if math.sin(g)<-.71 else 2 if math.sin(g)>.71 else 1 if math.cos(g)<0 else 3))
def o(id,face,u=0.,y=None,t=None,in_=0,C=None,h=None,turn=0):   # against one of the eight walls (0 east, 2 south, 4 west, 6 north), u along it
    C=C or EC;h=h or (bunkr.HS_ if C in(SC,NC) else bunkr.HE);g=math.radians(45*face);n=(math.cos(g),math.sin(g));d=h-(SZ[id][2]/2+.03 if y is None else .004)-in_
    s=math.sin(g);return a(id,C[0]+n[0]*d-n[1]*u,C[1]+n[1]*d+n[0]*u,y or 0,math.degrees(math.atan2(-n[0],-n[1]))+turn,t,wl=-1 if y is None else (0 if s<-.71 else 2 if s>.71 else 1 if n[0]<0 else 3))
def p(id,x,z,yaw=0,t=None,C=None):C=C or WC;return a(id,C[0]+x,C[1]+z,yaw=yaw,t=t)
def c(room,id,x=0,z=0,t=None,on=1):q=bunkr.ROOMS[I[room]];return H.c(I[room],(q[2]+q[3])/2+x,(q[4]+q[5])/2+z,id,t,on)
def vent(C,ang,R):g=math.radians(ang);a('regis',C[0]+R*math.cos(g),C[1]+R*math.sin(g),yaw=-ang)
# ---- garden room on the lawn, and the head of the stairs
a('rugj',-1.55,2.0,yaw=W);[a('lounge',x,z,yaw=y) for x,z,y in((-2.75,2.35,115),(-2.75,1.0,65))];t=a('cofw',-1.75,1.7);on(t,0,.40,.2,'booken',15);on(t,.05,.40,-.25,'mug')
[a(i,x,z) for i,x,z in(('prubber',-3.15,3.85),('polive',3.05,-2.35),('pcact',1.9,3.95),('prubber',-.55,-2.45))];a('bench',-1.45,-2.75) if 0 else None;H.c(0,-1.6,2.0,'linear');H.c(0,1.2,.6,'linear');a('umbst',-.55,4.1);a('dmat',-1.6,3.75);a('regis',.2,-.6)
t=a('mbist',1.05,1.6);[a('foch',1.05,1.6+q*.74,yaw=D if q>0 else N) for q in(-1,1)];on(t,0,.74,0,'mug')
RC=2.42
for k in range(1,bunkr.NL+1):   # every landing: lamps, a vent, something on the wall
    level(k);n=f'c{k}'
    for g in(45,135):q=math.radians(g);c(n,'flush',RC*math.cos(q),RC*math.sin(q))
    vent(CC,40,2.55);[r('sconb',g,1.75,C=CC) for g in(215,325)]
# ---- the vault under the garden: a warm place to arrive, and the heavy door
level(1);G=I['gate'];a('dmat',1.25,-2.45,yaw=N);a('rugw',.55,1.0,yaw=W,t='#d8cfbd');a('gym_bnc' if 0 else 'lf_bnc',-.20,.35,yaw=W);b=len(H.L);on(b,.45,.46,0,'booken',10);w(G,1,.35,1.72,'pr_hok');a('boots',-.18,1.55,yaw=W);a('sc_lkr' if 0 else 'cg_lok',-.17,2.55,yaw=W,t=TEA)
a('prubber',-.05,-2.55);a('polive',.20,3.35);a('lounge',1.35,2.75,yaw=200);a('sidet',.72,3.25);b=len(H.L);on(b,0,.52,0,'mushl');w(G,2,1.95,1.55,'rn_sc2');w(G,0,.12,1.5,'ws_fak');w(G,0,2.35,1.62,'epanl');a('ws_ext',2.32,-2.80);[H.c(G,x,z,'bk_sky') for x,z in((.75,-1.5),(.75,.8))];H.c(G,.95,2.6,'globe');a('regis',1.9,-1.9)
# ---- 1: great room, kitchen, washroom
level(1);r('rn_sc1',180,1.62);r('rn_sc2',262,1.62);a('rugdr',WC[0]-.9,WC[1]+.1,t='#d8cfbd') if 0 else None;p('rugw',-.75,.0,W,'#d8cfbd');p('ys_sof',.72,.0,E,'#e9e4d8');t=p('cofm',-.95,.0);on(t,.1,.46,.1,'booken',20);on(t,-.25,.46,-.1,'mug')
[p('egg',x,z,y) for x,z,y in((-1.9,-1.65,35),(-1.9,1.65,145))];r('bk_aqu',42);r('piano',312);r('credenza',96);b=len(H.L);on(b,-.8,.70,0,'mushl');on(b,.7,.70,0,'books');r('arc',276,in_=.4);r('prubber',22,in_=.05) if 0 else None
[c('great','bk_sky',x,z) for x,z in((-1.6,-1.1),(-1.6,1.1),(.9,-1.6),(.9,1.6))];c('great','sputnik',-.6,0);vent(WC,330,3.1);vent(WC,150,3.2)
[o(i,0,u,t=GRN) for i,u in(('kdraw2',-.80),('ksink',.10))];o('kdish',0,.86,t=WHT);[o('kup2',0,u,1.95,t=GRN) for u in(-.80,.86)];o('krange',7,0);o('khood',7,0,1.95);[o('kdraw2',7,u,t=GRN) for u in(-.84,.84)];b=len(H.L);on(b,0,.92,0,'coffm');on(b-1,0,.92,0,'kc_ket')
o('fridge',6,-.55);o('pantry',6,.42,t=GRN);[o('kbase2',1,u,t=GRN) for u in(-.46,.46)];b=len(H.L);on(b,0,.92,0,'kc_gdn');on(b-1,0,.92,0,'bowl2');[o('kup2',1,u,1.95,t=GRN) for u in(-.46,.46)]
i_=p('island',1.15,-.15,W,C=EC);[on(i_,q,.92,0,k) for q,k in((-.6,'bowl2'),(.55,'kc_brd'))];[p('barst',.42,z,W,C=EC) for z in(-.80,-.15,.50)]
t=p('rtable',-.35,2.05,C=EC);on(t,0,.76,0,'candle') if 0 else None;[p('dinch',-.35+1.0*math.sin(q),2.05+1.0*math.cos(q),math.degrees(q)+180,C=EC) for q in(math.radians(x) for x in(45,135,225,315))]
c('kitchen','linear',1.15,-.15);c('kitchen','globe',-.35,2.05);c('kitchen','track',.2,-2.2);vent(EC,200,3.2);o('prubber',5,.2,in_=.05)
o('toilet',6,0,C=NC);o('vanity',4,0,C=NC);o('mirw',4,0,1.72,C=NC);p('bmat',-.70,0,W,C=NC);o('towbar',0,0,1.25,C=NC);c('powder','globe') if 0 else c('powder','flush');vent(NC,45,1.35)
# ---- 2 and 3: the library, two floors high, with a round opening between them; the movie room and the studio
level(2)
for i,g in enumerate((32,63,94,125,235,266,297,328)):r(('lb_crv','lb_cr2')[i%2],g)
r('rn_sc2',180,1.55);r('sc_sf2',180,t=TEA);vent(WC,205,3.0);c('libup','cs_chd') if 0 else c('libup','sputnik');[c('libup','flush',3.0*math.cos(q),3.0*math.sin(q)) for q in(0,pi_/2,pi_,1.5*pi_)] if (pi_:=math.pi) else 0
o('pscreen',0,0,1.50);[p('bk_rec',x,z,W,C=EC) for x,z in((.55,-.94),(.55,.94),(-1.35,.0))];[o('wspk',0,u,1.3) for u in(-1.32,1.32)];c('cinema','projc',-.5,0,on=0);o('gm_popc',5,0,in_=.1);c('cinema','flush',-2.2,1.6);c('cinema','flush',-2.2,-1.6);p('rugsh',.6,0,W,'#6a6f86',C=EC);o('credenza',2,0);b=len(H.L);on(b,-.7,.70,0,'bowl2');on(b,.6,.70,0,'books');o('bk_per',6,0) if 0 else o('beanb',6,.3,t=RST);vent(EC,315,3.3)
level(3)
for i,g in enumerate((32,63,94,125,235,266,297,328)):r(('lb_cr2','lb_crv')[i%2],g)
for g in(78.5,281.5):q=math.radians(g);p('lb_lad',3.17*math.cos(q),3.17*math.sin(q),math.degrees(math.atan2(-math.cos(q),-math.sin(q))))
r('rn_sc1',180,2.12);r('sc_crd',180);p('rugr',0,0,t='#7d6b5a') if 0 else p('rugrm',0,0);t=p('sc_tab',.1,0,W);on(t,-.6,.77,.1,'banker');on(t,.6,.77,-.1,'banker');on(t,.1,.77,-.3,'globew');on(t,0,.77,.05,'booken',12);[p('sc_arm',x,z,y,TEA) for x,z,y in((-1.55,-1.15,50),(-1.55,1.15,130))];[p('dinch',x,z,y) for x,z,y in((1.05,-.5,E),(1.05,.5,E))];t=p('sidet',-1.95,0);on(t,0,.52,0,'mug');vent(WC,205,2.9);[c('library','flush',3.0*math.cos(q),3.0*math.sin(q)) for q in(0,math.pi/2,math.pi,1.5*math.pi)]
o('st_kil',7,.55);o('st_shl',7,-.55);o('st_wdg',0,-.85);t=o('wtab2',0,.45);on(t,-.3,.81,0,'st_glz');on(t,.25,.81,0,'st_brs');p('st_whl',1.35,-1.05,E,C=EC);p('st_stl',.72,-1.05,C=EC);p('st_ozl',-.6,-2.2,30,C=EC);p('st_ozb',.55,-2.55,-20,C=EC);o('st_cnv',6,.9);o('st_flt',1,.35);b=len(H.L);on(b,0,.71,0,'st_wat');o('digpi',2,-.55);o('pstool',2,-.55,in_=.62);o('no_gui',2,.75);o('no_bas',3,-.4);o('no_drm',3,.65,in_=.05);p('st_drf',-1.6,1.0,E,C=EC);p('st_stl',-2.25,1.0,C=EC);p('rugsun',-.1,1.35,C=EC)
c('studio','track',1.3,-1.2);c('studio','track',-.6,1.4);c('studio','bk_sky',.2,.0);vent(EC,200,3.2)
# ---- 4: main bedroom, bath, dressing room
level(4);p('rn_bed',-2.62,0,W,'#d9d2c5');r('rn_sc2',90,1.62);r('rn_sc1',270,1.62);[r('ntable',g) for g in(147,213)];b=len(H.L);on(b,0,.55,0,'mushl');on(b-1,0,.55,0,'mushl');r('dresser',90);r('hcons',270);b=len(H.L);on(b,-.35,.82,0,'bowl2');on(b,.3,.82,0,'books');p('rugw',-.4,0,W,'#c9c2b4');[p('lounge',x,z,y) for x,z,y in((1.35,1.75,-140),(2.15,.85,-115))] ;t=p('sidet',2.25,1.85);on(t,0,.52,0,'mug');r('prubber',322,in_=.05);0
[c('main','bk_sky',x,z) for x,z in((-1.1,-1.3),(-1.1,1.3))];c('main','globe',1.5,0);vent(WC,300,3.1)
p('ys_tub',1.05,.15,W,C=EC);o('rn_sc1',0,0,1.62) if 0 else o('bk_sc2',0,0,1.72);o('shower',1,.0);o('ys_van',6,0);o('ys_toi',3,.1);p('bmat',.15,.15,W,C=EC);o('towbar',7,0,1.25);o('towlw',5,0,1.15);o('steelsh',2,.0,t=BLK);b=len(H.L);p('oside',1.05,1.35,C=EC);on(len(H.L),0,.47,0,'candle');o('polive',7,.0,in_=.1);c('bath','bk_sky',.4,.0);c('bath','flush',-2,1.2);c('bath','flush',-1.2,-2.2);vent(EC,200,3.2)
[o('closet',f_,0,C=SC) for f_ in(0,2,4)];p('stott',0,-.10,C=SC);c('closet','globe',0,.1) if 0 else c('closet','flush');vent(SC,315,1.35)
# ---- 5: pods, guest room, bathroom
level(5);[r('bk_pod',g,in_=.02) for g in(146,210,274)];r('rn_sc2',88,1.62);r('booklow',88);[p('beanb',x,z,y,t) for x,z,y,t in((.2,1.3,200,RST),(1.35,1.5,170,TEA),(.75,.3,0,NVY))];p('rugsun',.4,.9);r('dresser',318,t=WHT);r('prubber',44,in_=.05);[c('kids','bk_sky',x,0) for x in(-1.2,1.2)];vent(WC,28,3.2)
o('platf',0,0,t=None);[o('ntable',0,u) for u in(-1.24,1.24)];b=len(H.L);on(b,0,.55,0,'mushl');on(b-1,0,.55,0,'mushl');o('bk_sc4',0,0,1.72);p('rugw',.6,0,W,'#c9c2b4',C=EC);o('closet',6,0);o('credenza',2,0);b=len(H.L);on(b,-.7,.70,0,'books');on(b,.7,.70,0,'bowl2');o('bk_sc3',2,0,1.7);p('lounge',-1.4,-1.7,35,C=EC);p('lounge',-1.4,1.7,145,C=EC);t=p('sidet',-1.75,.95,C=EC) if 0 else 0;o('prubber',7,0,in_=.1);o('polive',1,0,in_=.1);c('guest','bk_sky');c('guest','flush',-2.2,0);vent(EC,200,3.2)
o('shower',2,0,C=SC);o('toilet',0,.15,C=SC);o('vanity',4,0,C=SC);o('mirw',4,0,1.72,C=SC);p('bmat',-.2,-.35,C=SC);c('bath2','flush');vent(SC,315,1.35)
# ---- 6: water room, gym
level(6);p('hottub',-1.15,0);r('rn_sc1',180,1.62);r('gym_sna',272);[r('lounger',g,in_=.05,turn=0) for g in(98,136)];b=p('oside',-1.05,2.65);on(b,0,.47,0,'mug') if 0 else on(b,0,.47,0,'towelr');[r(i,g,in_=.05) for i,g in(('prubber',228),('pcact',58))];r('gym_mas',30,in_=.0,turn=90) if 0 else p('gym_mas',1.75,-1.95,25);b=r('hcons',38);on(b,-.3,.82,0,'towelr');on(b,.3,.82,0,'candle');[c('spa','bk_sky',x,z) for x,z in((-1.15,-1.2),(-1.15,1.2),(1.5,0))];[c('spa','flush',x,z) for x,z in((.4,-2.4),(.4,2.4),(-2.9,0))];vent(WC,340,3.2)
[o('gym_mir',f_,0,1.25) for f_ in(6,7)];o('gm_dumb',6,0,in_=.05);o('gym_kbr',7,0,in_=.05);p('gm_tmil',1.95,.85,W,C=EC);p('gm_bike',1.95,-.35,W,C=EC);p('gym_row',.4,2.25,W,C=EC);p('gm_bnch',-.3,-1.5,0,C=EC);p('gm_mat',-.35,.55,0,TEA,C=EC);o('gym_clm',2,0,1.18);o('gym_wal',3,0,1.18);o('gym_bal',1,.1,in_=.1);o('gym_med',5,0);o('bk_sc4',0,0,1.72);[c('gym','flush',x,z) for x in(-1.6,1.6) for z in(-1.7,1.7)];c('gym','bk_sky',1.0,0);c('gym','bk_sky',-1.2,0);vent(EC,200,3.2)
# ---- 7: vegetable farm, food store
level(7);[r(i,30+25*k) for k,i in enumerate('bk_gtm bk_gty bk_gpp bk_ghb bk_gst bk_gro bk_gmc bk_gmu bk_grt bk_gbn bk_gcu bk_gtm bk_gro'.split())]
for i,(x,z) in enumerate(((-.95,-.9),(-.95,.9))):p(('gd_hib','bk_gtw')[i],x,z,0)
t=p('wtab2',.95,-.95,W);on(t,-.3,.80,0,'spray2');on(t,.2,.80,0,'lettu');p('gd_str',1.0,1.0);[c('grow','linear',x,0) for x in(-1.0,1.0)];vent(WC,345,3.2)
[o('bk_fod',f_,u) for f_,u in((7,-.67),(7,.67),(0,-.67),(0,.67),(1,-.67),(1,.67))];o('gm_wine',6,0);o('gm_frz',2,-.35);o('steelsh',3,0);p('ladder',1.1,-1.35,30,C=EC);t=p('wtab2',.2,.2,W,C=EC);on(t,-.25,.80,0,'ws_glv');on(t,.2,.80,0,'bowl2');o('ct_crat',5,0) ;[c('store','linear',x,z) for x,z in((1.3,-1.4),(1.3,1.4),(-1.5,0))];vent(EC,200,3.2)
# ---- 8: machines, workshop
level(8);r('bk_air',150);r('bk_wat',196);r('bk_bat',235,1.25);r('bk_bat',262,1.25);r('boilr',300);r('wheat1',322);r('epanl',122,1.50);r('my_gen',88,in_=.05);r('washer',58);r('dryer',41);b=p('wtab2',-.5,.3,W);on(b,0,.80,0,'ws_whs');p('msto2',.35,.3);[c('mech','linear',x,z) for x,z in((-1.5,-1.5),(-1.5,1.5),(1.3,0))];r('codet',108,1.5);r('ws_ext',68)
o('ws_ben',0,0);o('ws_pbt',0,0,1.62);o('ws_brl',7,0);o('ws_pbb',7,0,1.62);o('ws_chr',6,-.7);o('ws_slt',6,.55,1.55);o('ws_bxs',6,.55);o('ws_lum',2,0,1.55);p('ws_saw2',-.2,.75,0,C=EC);o('ws_cab',1,0,1.62);o('ws_brl',1,0);b=len(H.L);on(b,-.4,.95,0,'ws_drl');on(b,.3,.95,0,'ws_soc');o('ws_ext',5,.3);p('ws_mat',2.0,0,W,C=EC);c('shop','track',1.2,-1);c('shop','track',1.2,1.1);[c('shop','linear',x,0) for x in(-1.5,.7)];vent(EC,200,3.2)
# ---- front step and back terrace
H.y=0
a('pcact',-.70,5.85);t=a('mbist',-3.15,-4.75) if 0 else 0;a('foch',-3.2,-4.9,yaw=25);a('pcact',-2.3,-3.45)
H.doors(('drgla',m(BLK)),('drgla',m(BLK)),('drfla',m('#d8d2c6')),only=(),skip=((1,I['c1']),)+tuple((x,I[n]) for x,n in((I['c2'],'libup'),(I['c3'],'library'),(I['c1'],'great'))))
H.y=-bunkr.HF;a('drblst',bunkr.CX,(bunkr.ROOMS[I['c1']][5]+bunkr.ROOMS[1][4])/2,-3.4,yaw=N,t='#6d7a74',ab=True);H.y=0;w(I['stoop'],0,-.72,1.45,'bell');w(I['stoop'],0,-2.5,2.62,'wcam')
H.floor(garden='concr',great='w_oak',kitchen='stonef',powder='slate',libup='w_oak',library='w_oak',cinema='loop',studio='w_oak',main='w_oak',bath='slate',closet='w_oak',kids='w_oak',guest='w_oak',bath2='slate',spa='slate',gym='rubber',grow='hexa',store='concr',mech='concr',shop='concr',stoop='concr',patio='concr',gate='stonef',**{f'c{k}':'concr' for k in range(1,9)})
H.paint('great main closet kids store mech guest',WHT);H.paint('kitchen','#dfe3da');H.paint('garden','#e6e2d8');H.paint('libup library','#2f4a45');H.paint('studio','#ece8de');H.paint('shop','#d5d9d6')
H.S['garden.0']=['polconc',None];H.S.update({f'gate.{i}':v for i,v in enumerate((['polconc',None],['slatw',None],['slatw',None],['polconc',None]))})
for n in[f'c{k}' for k in range(1,9)]:H.S.update({f'{n}.{i}':['polconc',None] for i in range(4)})
H.S.update({f'cinema.{i}':['paint','#3a2a34'] for i in range(4)});H.S['cinema.4']=['paint','#1f1b22'];H.S['cinema.5']=['loop','#4a3540']
H.S.update({f'{q}.{i}':['zellige',t] for q,t in(('spa','#5f8f92'),('bath','#dfe6e2'),('bath2','#b9c9c4'),('powder','#8fa39a')) for i in range(4)});H.S.update({f'grow.{i}':['square','#f1f1ec'] for i in range(4)});H.S['kitchen.3']=['stack','#e9e7df']
H.paint('gym','#cfd6d6');H.paint('gym',TEA,(0,));H.paint('mech','#d5d9d6')
H.S['ext.0']=['polconc','#cfcac0'];H.S['ext.1']=['concr','#b9b4aa'];H.S['ext.2']=['grass','#8fa468'];H.S['ext.3']=['concr','#8f8c86'];H.S['ext.4']=['paint','#26272a']
H.save()
