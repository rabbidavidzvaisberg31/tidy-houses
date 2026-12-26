"""Furnishes the 1904 Glasgow house -> site/start_glas.json (things then settle onto whatever is under them)"""
import json,math,glas
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
U=glas.U;C0=glas.H1;C1=U+glas.H2
LI='#8f86a3';RO='#b87c90';SA='#7f8f82';OA='#cfc6b8';PL='#4c4757';TA='#a39a86';SG='#cfd6cf'
def mantel(m,h=1.42):on(m,-.66,h,-.17,'gw_cst');on(m,.66,h,-.17,'gw_cst');on(m,-.36,h,-.17,'gw_vas',0,'#8f86a3');on(m,.30,h,-.17,'gw_box')
# entrance hall
a('gw_set',-1.615,-1.30,yaw=W,t=LI);a('gw_hal',-1.68,.15,yaw=W,t=RO);a('gw_hal',-1.68,-2.75,yaw=W,t=RO);a('gw_umb',-1.68,3.40);a('gw_hok',-1.9,2.75,1.62,W,wl=1);c=a('gw_con',1.02,-4.40);on(c,-.36,.80,0,'gw_vas',0,'#5f6f86');on(c,.30,.80,0,'gw_tbl');on(c,-.02,.80,.05,'gw_box')
a('gw_clk',-1.9,-2.10 if 0 else -.42,1.72,W,wl=1);a('gw_pen',-.55,2.7,C0);a('gw_pen',-.55,-.6,C0);a('gw_pen',-.30,-3.6,C0);a('rugsk5',-.55,-.55,yaw=W);a('dmat',-.95,3.22);a('rugsk1',-.35,1.72 if 0 else 2.05)
# drawing room
m=a('gw_fir',-7.62,.20,yaw=W);mantel(m);a('gw_fen',-7.02,.20,yaw=W);a('gw_pan',-8.0,.20,1.86,W,wl=1)
a('gw_win',-6.40,3.315,yaw=D,t=LI);a('rugro',-5.55,.35);a('gw_sof',-4.05,.30,yaw=E,t=LI);t=a('gw_tea',-5.45,.32);on(t,0,.66,0,'gw_tst',W);a('gw_one',-5.95,1.95,yaw=-150,t=RO);a('gw_flo',-4.05,1.62)
for x,v in((-4.85,'gw_vas'),(-3.35,'gw_frm')):c=a('gw_cab',x,-.69);on(c,0,.0,0,'bread') if 0 else None
d=a('gw_des',-2.265,2.86,yaw=E);a('gw_arm',-3.05,2.86,yaw=W,t=RO);a('gw_pn4',-5.0,1.35,C0);a('gw_cus',-4.02,.95,.46,E,t=OA);a('ferns',-2.62,1.62) if 0 else a('gw_nst',-3.35,3.38,yaw=D,t='#4c4757');on(len(L),0,.70,0,'gw_vas',0,'#efeadf');a('gw_emb',-2.02,.12,1.42,E,wl=3)
# dining room
t=a('gw_dtb',5.0,3.35);[a('gw_din',5.0+q*.52,3.35+s*.70,yaw=D if s>0 else N,t=LI) for s in(-1,1) for q in(-1,1)];a('gw_arm',3.72,3.35,yaw=W,t=LI);a('gw_arm',6.28,3.35,yaw=E,t=LI);a('rugsk4',5.0,3.35)
on(t,0,.745,0,'gw_vas');on(t,-.35,.745,0,'gw_cst');on(t,.35,.745,0,'gw_cst');m=a('gw_inl',5.75,1.0);mantel(m,1.552);a('gw_fen',5.75,1.62)
b=a('gw_sid',2.29,4.42,yaw=W);on(b,-.55,.92,.06,'gw_tst');on(b,.50,.92,.05,'gw_tbl');a('gw_pn4',5.0,3.35,C0);a('gw_wal',8.0,3.0,1.55,E,wl=3);a('gw_wal',2.02,1.55,1.55,W,wl=1);a('ferns',7.40,4.92);a('gw_sto',7.6,1.0)
# kitchen
a('gw_ran',5.60,.13,yaw=D);a('gw_sin',2.29,-1.0,yaw=W,t=SG);d=a('gw_dre',4.85,-3.65,t=SG);on(d,-.40,.90,.10,'bread');on(d,.35,.90,.10,'gr_jug')
t=a('gw_kta',5.0,-1.75,t=SG);[a('gw_bch',5.0+q*.38,-1.75+s*.62,yaw=D if s>0 else N,t=SG) for s in(-1,1) for q in(-1,1)];on(t,.05,.75,0,'gr_app');a('vicebx',7.66,-1.45,yaw=E);k=a('gw_kta',7.58,-.70 if 0 else -2.9,yaw=E,t=SG);on(k,-.30,.75,0,'gr_jug');on(k,.30,.75,.05,'bread')
a('gw_pen',5.0,-1.75,C0);a('gw_pen',2.9,-1.0,C0);a('gr_brm' if 0 else 'broom',7.7,-3.65 if 0 else .20);a('rughk1',3.1,-1.0,yaw=W);a('gw_bul',7.1,-2.9,C0)
# laundry and pantry, furnace room
a('washer',2.40,-7.06);a('dryer',3.05,-7.06);a('gw_sin',4.63,-5.55,yaw=E,t=SG);a('gr_irn',2.40,-7.06,.86);a('gr_bas',3.05,-7.06,.86);a('dryrk',3.05,-5.6 if 0 else -5.75,yaw=N);a('gw_bul',3.45,-5.7,C0);a('gr_blk' if 0 else 'gw_blk',4.05,-7.13,t='#e3bd8f')
a('boilr',5.56,-7.02);a('wheat1',7.62,-7.08);a('wsoft',7.77,-6.05,yaw=E);a('epanl',8.0,-4.9,1.5,E,wl=3);a('smokd',6.5,-5.7,C0);a('coals',5.35,-4.45,yaw=W);a('gw_bul',6.5,-6.2,C0)
# library
t=a('gw_wri',-6.35,-3.05);a('gw_arm',-6.35,-3.85,yaw=N,t=SA);on(t,-.52,.752,0,'gw_tbl');on(t,.10,.752,.05,'books');on(t,.55,.752,.05,'gw_frm',D);[a('gw_bkc',-4.415,z,yaw=E) for z in(-1.68,-2.90,-4.0)];a('rugsk',-6.2,-2.7);a('gw_one',-7.40,-4.0,yaw=50,t=SA);a('globew',-5.45,-1.45);a('gw_pen',-6.1,-2.8,C0);a('gw_flo',-7.70,-3.42 if 0 else -1.4);a('gw_pan',-8.0,-4.1,1.50,W,wl=1);a('a_moon',-5.08,-3.88,U+1.72,W,wl=1)
# washroom
a('gw_wc',-2.55,-1.33,yaw=D);a('gw_bas',-3.81,-2.45,yaw=W);a('gw_mir',-4.08,-2.45,1.86 if 0 else 1.88,W,wl=1);a('gw_tow',-2.16,-2.60,yaw=W);a('bmat',-3.1,-2.45,yaw=W);a('gw_bul',-3.05,-2.8,C0);a('tp',-2.02-.06,-1.95) if 0 else a('tp',-3.05,-1.12)
# upstairs hall
b=a('gw_blk',0,-4.35,U);on(b,0,.50,0,'ct_quil');a('gw_set',-1.615,-1.0,U,W,t=SA);a('gw_hal',-.80,3.35,U,D,t=LI);c=a('gw_tea',1.38,3.10 if 0 else 2.0,U) if 0 else None;a('gw_clk',-1.9,2.55,U+1.55,W,wl=1);a('gw_pen',-.55,2.5,C1);a('gw_pen',-.55,-2.4,C1);a('rugsk5',-.55,-.7,U,W);a('gw_emb',-1.9,.30,U+1.38,W,wl=1);a('gw_wal',1.9,-3.05 if 0 else -2.95,U+1.5,E,wl=3);t=a('gw_nst',1.20,3.38,U,D,t='#4c4757');on(t,0,.70,0,'ferns') if 0 else on(t,0,.70,0,'gw_vas',0,'#efeadf')
# main bedroom
m=a('gw_fir',-7.62,.20,U,W);mantel(m);a('gw_fen',-7.02,.20,U,W);a('gw_pan',-8.0,.20,U+1.84,W,wl=1);a('gw_bed',-5.0,.18,U);[(a('gw_nst',x,-.70,U),on(len(L),0,.70,0,'gw_tbl')) for x in(-6.14,-3.90)];a('rugro4',-5.0,1.35,U);a('gw_war',-2.345,2.88,U,E);c=a('gw_chs',-5.15,3.325,U,D);on(c,-.30,.94,0,'gw_box');on(c,.30,.94,0,'gw_frm')
a('gw_win',-6.62,3.31,U,D,t=RO);a('gw_pn4',-5.0,1.55,C1);a('gw_mir',-2.02,.15,U+1.32,E,wl=3);a('gw_one',-6.75,1.85,U,-140,t=RO);a('gw_bch',-3.35,3.25,U,D);a('gw_cus',-3.35,3.25,U+.45,D,t=LI)
# main bathroom, dressing room
a('gw_tub',-7.0,-4.18,U,W);a('gw_wc',-5.68,-1.33,U,D);a('gw_bas',-7.15,-1.285,U,D);a('gw_mir',-7.15,-1.02,U+1.88,D,wl=2);a('gw_tow',-5.36,-3.75,U,W);a('bmat',-7.0,-3.35,U);a('gw_pen',-6.6,-2.8,C1);a('gw_nst',-7.78,-1.9 if 0 else -2.0,U,W);on(len(L),0,.70,0,'towel');a('tp',-6.2,-1.12,U)
a('gw_war',-2.345,-1.75,U,E);v=a('gw_van',-4.40,-1.27,U,D);on(v,-.35,.74,.06,'perfum');on(v,.36,.74,.06,'gw_box');a('gw_bch',-4.40,-1.98,U,N);c=a('gw_chs',-4.815,-3.88,U,W);on(c,.18,.94,0,'hatbx');a('gw_mir',-2.02,-4.25 if 0 else -2.70,U+1.32,E,wl=3);a('gw_pen',-3.5,-2.8,C1);a('rugro2',-3.55,-2.9,U,W);a('gw_hok',-3.6 if 0 else -2.55,-4.6,U+1.62,N,wl=0)
# second bedroom, its closet
a('gw_bd2',6.955,4.60,U,E,t=SA);a('gw_nst',7.80,3.55,U,E,t='#4c4757');on(len(L),0,.70,0,'gw_tbl');a('gw_war',4.65,1.32,U,t=SG);c=a('gw_chs',2.29,4.45,U,W,t=SG);on(c,-.3,.94,0,'gw_frm');on(c,.25,.94,0,'gw_vas',0,'#7f8f82');a('gw_mir',2.02,1.68,U+1.32,W,wl=1);a('rugsk',5.0,3.15,U);a('gw_pn4',5.0,3.25,C1);a('gw_one',4.35,4.75,U,150,t=SA);d=a('gw_con',7.32,1.20,U);on(d,.32,.80,0,'gw_tbl');on(d,-.1,.80,0,'books');a('gw_din',7.32,1.72,U,D,t=SA)
b=a('gw_blk',4.15,-.65,U);on(b,0,.50,0,'ct_quil');a('hatbx',2.35,-.60,U);a('gw_bul',3.45,0,C1);a('gw_hok',2.02,.05,U+1.65,W,wl=1)
# shared bathroom
a('gw_tub',7.58,-1.05,U);a('gw_wc',7.45,.57,U,D);a('gw_bas',5.265,-.95,U,W,t=SG);a('gw_mir',5.0,-.95,U+1.88,W,wl=1);a('gw_tow',5.17,-2.25,U,W);a('bmat',6.8,-1.05,U,W);a('gw_pen',6.5,-.95,C1);a('tp',6.95,.76,U)
# third bedroom, its closet
a('gw_bed',4.65,-3.97,U,D);a('gw_cot',7.60,-3.62,U);c=a('gw_chs',5.72,-7.13,U);on(c,-.28,.94,0,'gw_tbl');on(c,.25,.94,0,'gw_box');a('gw_war',7.25,-7.07,U);a('dollh',2.62,-7.12,U);a('gw_one',7.30,-5.45,U,-75,t=RO);a('rugro2',4.65,-5.85,U);a('gw_pn4',5.0,-5.35,C1);a('gw_emb',2.02,-4.90,U+1.38,W,wl=1);a('gw_bch',2.35,-5.75 if 0 else -5.25,U,W);a('gw_mir',8.0,-6.45 if 0 else -4.45,U+1.32,E,wl=3)
b=a('gw_blk',4.15,-1.27,U,D);a('hatbx',2.35,-1.30,U);a('gw_bul',3.45,-1.9,C1);a('gw_hok',2.02,-1.9,U+1.65,W,wl=1)
# front terrace, garden terrace
a('gw_gbn',-7.45,4.85,yaw=W);a('gw_tea',-6.35,4.85);on(len(L),0,.66,0,'gw_vas');a('gw_gbn',-4.0,4.95,yaw=D) if 0 else None;[a('gw_pla',x,5.40) for x in(-5.2,-3.4)];a('gw_pla',-2.55,4.08);a('dmat',-.95,4.10)
a('gw_gbn',-7.45,-6.15,yaw=W);t=a('gw_tea',-4.6,-6.35);on(t,0,.66,0,'gw_tst');[a('gw_bch',-4.6+s*.72,-6.35,yaw=E if s>0 else W) for s in(-1,1)];[a('gw_pla',x,-5.06) for x in(-1.95,.10)]
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(hall='w_floor2',drawing='matsq',dining='w_floor2',kitchen='slate',pantry='slate',mech='brick',library='w_floor2',cloak='trose',landing='w_floor2',main='matsq',mbath='trose',dress='w_floor2',two='w_floor2',closet2='w_floor2',bathu='trose',three='w_floor2',closet3='w_floor2',porch='slate',terrace='slate').items():S[r+'.5']=[f,None]
S['main.5']=['matsq','#c9bfae'];S['drawing.5']=['matsq','#9a94a6']
P('hall','#e2dccb');P('drawing',['wrose',None]);P('dining','#6f6a78');S['dining.0']=['wsqr','#8f86a0'];P('kitchen','#dfe5da');P('pantry','#dfe5da');P('mech','#dcd8cc');P('library','#8a9080');P('cloak',['trose',None]);P('landing','#e2dccb');P('main',['wrose',None]);P('mbath','#efece4');S['mbath.0']=['trose',None];P('dress','#efe9e2');P('two',['wsqr','#cfd6cf']);P('closet2','#efece4');P('bathu','#e4dfe8');S['bathu.3']=['trose',None];P('three',['wsqr','#d9c9d2']);P('closet3','#efece4')
S['ext.0']=['harl','#d6d3ca'];S['ext.1']=['paint','#5a3f58'];S['ext.2']=['rslate','#6b7078'];S['ext.3']=['ashlar',None];S['ext.4']=['paint','#e0dbcf']
[r.append(1) for r in L if r[1]=='gw_bul']   # lit where no daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_glas.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py glas (run after this script)
