"""Furnishes the Cape Cod house -> site/start_cape.json"""
from startlib import *
H=House('cape');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};U=H.M.U;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
NV,SG,CR,WH,RD='#33566b','#8fa79b','#efe6d0','#f4f2ea','#a4523f'
def shelf(k,L):   # books and little things on a shelf: rows of (height, [(x, id)])
    for y,R in L:[on(k,x,y,0,q) for x,q in R]
# ---- front hall
r=I['hall'];a('dmat',0,3.95);a('ct_rug',-.55,1.15,yaw=90);a('lh_che',-1.02,.55,yaw=W);w(r,1,.55,1.62,'lh_peg');w(r,1,-.55,1.62,'lh_por');a('umbst',1.10,4.2);a('gr_tcl',-1.12,3.35,yaw=W);c(r,0,3.45,'cd_oni');c(r,-.62,-.75,'no_bul')
SZ={e['id']:e['s'] for e in __import__('json').load(open('site/catalog.json'))}
def fill(k,*rows):   # things side by side on the boards of a steel shelf, from the bottom up
    for y,q in zip((.13,.64,1.15,1.65),rows):
        g=(1.02-sum(SZ[i][0] for i in q))/len(q);x=-.51
        for n,i in enumerate(q):x+=g/2+SZ[i][0]/2;on(k,round(x,3),y,.02*(-1)**n,i,yaw=(4,-6,3)[n%3]);x+=SZ[i][0]/2+g/2
# ---- living room: two seats face each other before the paneled hearth
r=I['living'];X=-1.42;a('cd_fir',X-.376,-1.76,yaw=E);lit();a('lh_shi',X-.385,-1.76,H.y+1.09,yaw=E);a('ct_rugl',-3.35,-1.76,yaw=90)
a('lh_sof',-3.35,-3.15,yaw=N,t=CR);a('lh_arm',-3.95,-.45,yaw=D+12,t=NV);a('lh_arm',-2.65,-.45,yaw=D-12,t=NV);t=a('lh_cof',-3.35,-1.72);on(t,.25,.434,0,'lh_shl');on(t,-.28,.434,.05,'books');a('lh_sid',-4.62,-3.15);on(top(),0,.564,0,'lh_tbl');lit();a('gr_roc',-4.75,-1.75,yaw=W);a('ct_wood',-1.72,-.35,yaw=E)
a('gr_sec',-3.30,4.10,yaw=D);w(r,1,1.40,1.55,'lh_sea');k=a('spinw',-4.95,3.75,yaw=140);t=a('lh_rnd',-3.75,1.75);[a('lh_win',-3.75+q*.82,1.75+z,yaw=W if q<0 else E) for q,z in((-1,0),(1,0))];on(t,0,.739,0,'ct_jarf');a('rugrb',-3.75,1.75);w(r,2,-1.75,1.55,'lh_bar');a('lh_flr',-1.80,3.95,yaw=D+30);lit();c(r,-3.35,-1.8,'no_bul');c(r,-3.75,1.75,'lh_chd')
# ---- keeping-room kitchen: a cooking hearth on the chimney, sink under the window
r=I['kitchen'];a('gr_khe',1.42+.44,-1.76,yaw=W);lit();a('lh_snk',3.86,-4.04);[a(i,x,-4.06) for i,x in(('lh_bas',3.08),('lh_bs2',4.64),('lh_bas',2.46),('lh_bas',5.27))];w(r,0,2.62,1.82,'lh_upr');k=a('lh_rge',5.29,-2.52,yaw=E);w(r,3,-2.52,2.06,'hoodk');a('lh_frg',5.27,-1.42,yaw=E)
a('ct_crok',5.40,-4.15,.915);a('lh_chw',5.29,-2.35,.93);t=a('lh_tab',3.55,-1.62,yaw=90);[a('lh_din',3.55+q*.72,-1.62+z,yaw=W if q<0 else E) for q in(-1,1) for z in(-.42,.42)];on(t,0,.759,0,'lh_pie');on(t,.55,.759,.05,'gr_app');c(r,3.55,-1.62,'ct_enam');a('gr_pis',4.2,.62,yaw=D);c(r,2.4,-3.3,'flush')
# ---- dining room
r=I['dining'];t=a('farmt',3.62,2.72);[a('lh_win',3.62+x,2.72+q*.82,yaw=N if q<0 else D) for q in(-1,1) for x in(-.70,0,.70)];on(t,0,.757,0,'ct_jarf');on(t,-.55,.757,0,'candle');lit();on(t,.55,.757,0,'candle');lit();a('gr_cup',5.13,1.54,yaw=-45);a('sideb',1.74,1.85,yaw=W);w(r,1,1.85,1.60,'cd_hul');w(r,0,4.35,1.55,'lh_map');c(r,3.62,2.72,'wheel')
# ---- buttery
r=I['butt']
for x in(-.70,.70):
    k=a('steelsh',x*0+(-.72 if x<0 else .72),-2.52,yaw=D)
    for y,L in((.13,('waterb','oliveo','oj')),(.64,('jarp','jarc','candyj')),(1.15,('pasta','cereal','cracker')),(1.65,('honey','jam','pickl'))) if x<0 else ((.13,('waterb','waterb','jarr')),(.64,('jam','honey','pbut')),(1.15,('cereal2','pasta','jarc')),(1.65,('jarp','candyj','jam'))):[on(k,q,y,.06,z) for q,z in zip((-.34,0,.34),L)]
a('no_bs1',-.72,-4.08);a('no_bs1',.72,-4.08);a('no_bs1',0,-4.08);a('bread',.72,-4.08,.88);a('ct_bred',-.72,-4.12,.88);c(r,0,-3.2,'flush')
# ---- breezeway, guest bathroom, laundry
r=I['mud'];a('dmat',7.4,1.35);a('dmat',6.10,.30,yaw=90);k=a('ec_wel',6.02,1.20,yaw=W);w(r,3,-.18,1.55,'ct_pegr');c(r,7.1,.5,'no_bul')
r=I['wash'];a('lh_toi',6.30,-2.76);a('lh_van',6.045,-1.62,yaw=W);w(r,1,-1.62,1.64,'lh_por');w(r,3,-2.35,1.30,'towbar');a('bmat',6.60,-1.62,yaw=90);c(r,6.35,-1.9,'flush')
r=I['laun'];k=a('washer',8.17,-1.18,yaw=E);a('dryer',8.17,-1.82,yaw=E);on(k,0,.85,0,'deterg');a('radcs',8.385,-2.62,yaw=E,t='#efece2');w(r,1,-2.3,1.55,'hooks');w(r,1,-1.5,1.55,'hooks');c(r,7.75,-1.9,'flush')
# ---- the garage: one place taken, one free; a bench, bicycles, a rowboat waiting for spring
r=I['garage'];a('drgar',11.56,2.5,yaw=D,wl=2,t='#f4f2ea');a('car_woody',10.80,-.42,t='#5b6f63');k=a('ws_ben',13.0,-3.13);a('lh_dor',13.75,-.72,yaw=90);k=a('steelsh',9.45,-3.33);fill(k,('pcrate','ws_pnt','ws_pnt'),('toolb','gbox'),('cbinl','cbinl'),('wbas2','wire'));w(r,1,-1.85,1.6,'lh_oar');w(r,3,2.05,1.5,'hooks');c(r,10.8,-.6,'flush');c(r,12.9,-.6,'flush')
# ---- upstairs hall
H.y=U
r=I['landu'];a('lh_drw',-1.04,-.55,yaw=W);on(top(),0,.92,0,'lh_bot');w(r,1,1.72,1.45,'lh_wpr');c(r,-.35,.4,'no_bul')
r=I['nookm'];a('cd_win',0,3.53,yaw=D);on(top(),.05,.52,.0,'books');c(r,0,2.95,'lh_cei')
# ---- main bedroom
r=I['main'];a('cd_bed',-4.52,.72,yaw=W);[(a('lh_nst',-5.43,z,yaw=W),on(top(),0,.60,0,'lh_tbl'),lit()) for z in(-.52,1.95)];a('ct_rugl',-3.85,.72,yaw=90);a('lh_drw',-3.23,-1.24);w(r,0,-3.23,1.52,'ky_mir');a('lh_arm',-1.98,1.88,yaw=-140,t=NV);w(r,3,1.62,1.45,'lh_shp');c(r,-3.5,.5,'no_bul')
r=I['nookl'];a('cd_win',I and H.M.DX[0],3.53,yaw=D);c(r,H.M.DX[0],2.95,'lh_cei')
# ---- dressing room, main bathroom
r=I['dress'];a('lh_war',-2.72,-2.75,yaw=W);a('rackd',-1.72,-3.55,yaw=E);a('shoer',-1.62,-2.35,yaw=E);a('bmat',-2.2,-2.9,yaw=90);c(r,-2.2,-3.0,'flush')
r=I['mbath'];a('lh_tub',-4.08,-3.98);a('lh_van',-4.74,-2.55,yaw=W);w(r,1,-2.55,1.64,'ky_mir');a('lh_toi',-3.51,-2.78,yaw=E);a('bmat',-4.1,-3.30);w(r,3,-3.35,1.35,'towbar');c(r,-4.1,-2.9,'flush')
# ---- passage, hall bathroom, linen
r=I['pasu'];c(r,.88,-2.3,'flush')
r=I['bathu'];a('lh_tub',-.48,-3.99);a('lh_van',-1.04,-2.80,yaw=W);w(r,1,-2.80,1.64,'lh_por');a('lh_toi',-.30,-2.60,yaw=D);a('bmat',-.25,-3.30);c(r,-.5,-3.1,'flush')
r=I['linen'];k=a('pshelf',.87,-4.22);c(r,.87,-3.8,'flush')
for y in(.30,.75,1.2):pass
# ---- second bedroom
r=I['two'];a('cd_bd1',4.55,.96,yaw=E);a('lh_nst',5.43,1.82,yaw=E);on(top(),0,.60,0,'lh_tbl');lit();k=a('lh_dsk',2.55,-.92);a('lh_cap',2.55,-.22,yaw=D);a('rugrb',3.35,.96);a('lh_bks',1.62,1.05,yaw=W);w(r,0,4.4,1.45,'lh_buo');a('lh_drw',4.35,-.98);on(top(),-.1,.92,0,'globew');c(r,3.5,.6,'no_bul')
r=I['nookr'];a('cd_win',H.M.DX[2],3.53,yaw=D);c(r,H.M.DX[2],2.95,'lh_cei')
# ---- the cousins' bunk room
r=I['three'];a('lh_bnk',4.42,-3.30,yaw=E);a('lh_bnk',2.50+.02,-1.95,yaw=D);a('lh_che',2.55,-4.10);a('lh_nst',1.65,-4.13);on(top(),0,.60,0,'lh_tbl');lit();a('ct_rug',2.70,-3.30);c(r,2.75,-3.3,'lh_cei')
# ---- cellar
H.y=-2.70
r=I['cst'];w(r,1,1.0,1.55,'lh_rng');a('lh_anc',-.80,-.60,yaw=20);c(r,-.4,.8,'lh_cei');c(r,-.3,3.6,'lh_cei')
r=I['rump'];a('cd_bar',-2.95,3.35,yaw=D);[a('lh_his',x,2.35,yaw=D) for x in(-3.6,-2.95,-2.3)];a('cd_shf',-4.92,1.05,yaw=90);t=a('no_caf',-2.35,.45);[a('lh_stl',-2.35+q*.55,.45) for q in(-1,1)];on(t,0,.742,0,'popc');w(r,2,-2.95,1.62,'lh_whl');w(r,0,-2.4,1.60,'dartb');w(r,1,2.95,1.55,'lh_clk');a('ct_rugl',-2.6,1.0,yaw=90);c(r,-2.95,3.0,'flush');c(r,-4.6,1.0,'flush')
r=I['ship'];a('cd_stk',-3.55,-2.60);k=a('lh_wrk',-4.45,-3.92);a('lh_his',-4.45,-3.28,yaw=180);k=a('ct_shlf',-5.33,-2.35,yaw=W);w(r,3,-2.6,1.55,'cd_hul');w(r,0,-2.45,1.60,'ws_pbt');a('lh_che',-2.45,-4.02);on(top(),0,.46,0,'lh_shi');c(r,-3.55,-2.6,'flush');c(r,-4.6,-3.4,'flush')
r=I['mech'];a('boilr',4.85,-3.92);a('wheat1',3.75,-4.02);a('wsoft',2.75,-4.02);w(r,3,-1.5,1.45,'epanl');a('usink',5.20,-2.55,yaw=E);k=a('steelsh',2.55,-.49,yaw=D);fill(k,('cbinl','cbinl'),('toolb','ws_pnt','ws_pnt'),('cbinl','gbox'),('wire',));c(r,3.4,-2.2,'flush')
r=I['jam'];[a('gm_jars',5.32,z,yaw=E) for z in(.75,2.0,3.25)];a('gd_pot',2.9,.25);[a('pcrate',x,4.05,yaw=D) for x in(3.1,4.1)];k=a('steelsh',1.74,1.75,yaw=W);fill(k,('pcrate2','ws_pnt','ws_pnt'),('basket','wbas2'),('gr_box','gbox'),('wbasket','gbox'));c(r,3.4,2.1,'flush')
# ---- steps and terrace
H.y=0
a('lh_rnd',-2.6,-5.95);[a('lh_ych',-2.6+q*1.12,-5.95,yaw=W if q<0 else E,t=WH) for q in(-1,1)];[a('lh_ych',x,-6.45,yaw=D+q,t=NV) for x,q in((.3,10),(1.55,-12))];a('lh_hyd',-5.05,-5.10);a('lh_hyd',2.0,-4.95) 
OK='w_oak'
for q in H.R:H.S[q[0]+'.5']=['widep',None]
H.floor(kitchen='widep',mud='brick',laun='brick',wash='hexa',mbath='hexa',bathu='check',garage='concr',cst='concr',ship='concr',mech='concr',jam='brick',rump='check',stoop='slate',terr='slate',bstep='slate',kstep='slate',apron='concr',butt='widep')
P=lambda r,t:H.paint(r,['paint',t])
P('hall landu nookm pasu linen','#f0ede2');P('living','#e8e4d4');P('kitchen butt','#ece9dc');P('dining','#5f7f83');P('mud laun','#dfe5e0');P('garage','#ece8dd');P('wash','#c9d8d6');H.paint('main nookl',['wstripe','#c9d6da']);P('two nookr','#c9d2bd');P('three','#33566b');P('dress','#efece2');P('mbath','#d3e0df');P('bathu','#e3e6da');P('cst','#e4e1d6');P('rump','#3f5f68');P('ship','#e9e4d6');P('mech','#e6e3da');P('jam','#e8e3d4')
H.ceil('hall living dining kitchen butt mud wash laun landu main two pasu bathu linen mbath dress nookl nookm nookr',['paint','#faf9f4']);H.ceil('three rump',['beadb','#f4f3ec']);H.ceil('garage cst ship mech jam',['paint','#f0ede4'])
H.S['ext.0']=['shakes','#b3afa4'];H.S['ext.1']=['paint','#2f4a5e'];H.S['ext.2']=['shakes','#75726b'];H.S['ext.3']=['fstone',None];H.S['ext.4']=['paint','#fbfaf5'];H.S['ext.6']=['concr',None]
H.doors(('drpan','#8f2f2a'),('drgla','#f4f2ea'),('drpan','#f4f2ea'),skip=((9,19),(8,30)))
H.save()
