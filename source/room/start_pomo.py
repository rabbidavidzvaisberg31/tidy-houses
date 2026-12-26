"""Furnishes the 1986 postmodern house -> site/start_pomo.json (things then settle onto whatever is under them)"""
import json,math,pomo
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
U=pomo.U;C0=pomo.H1;C1=U+pomo.H2
CO='#e9786a';TE='#2a8c8c';YE='#f0c24a';BL='#4a62c0';LI='#b9a2dc';PI='#f2b6bc';MI='#8fd0b6';BK='#3a3a40';WH='#f4f1ea'
# entrance hall
a('pm_ben',-1.68,-.75,yaw=W,t=TE);a('pm_mir',-1.9,.62,.55,W,wl=1);a('pm_hok',-1.9,-1.75,1.6,W,wl=1);c=a('pm_con',.98,-4.40,t=WH);on(c,-.40,.82,0,'pm_vas',0,YE);on(c,.35,.82,0,'pm_pho',0,PI);a('pm_pen',-.55,2.4,C0);a('pm_pen',-.55,-2.9,C0);a('rugpz4',-.50,.15);a('dmat',0,3.25);a('pm_pla',-1.60,3.30) if 0 else a('prubber',-1.62,3.30)
# living room
m=a('pm_fir',-3.20,-.60);on(m,-.36,1.22,-.10,'pm_cdl');on(m,.30,1.22,-.10,'pm_tea');a('pm_art',-3.20,-1.0,1.55,wl=0);a('rugcf4',-4.35,1.55)
s=a('pm_sof',-4.40,2.90,yaw=D,t=BL);a('pm_cus',-4.95,2.86,.45,D,t=YE);a('pm_cus',-3.85,2.86,.45,D,t=PI);t=a('pm_cof',-4.30,1.55,t=PI);on(t,-.25,.40,0,'pm_bwl');a('pm_arm',-6.30,1.70,yaw=80,t=YE);a('pm_arm',-2.75,.95 if 0 else .70,yaw=-105,t=CO) if 0 else None
a('pm_sid',-6.35,2.75,t=MI);on(len(L),0,.54,0,'pm_tbl');a('pm_flo',-2.45,.30);a('pm_cst',-6.85,-.10,t=WH);[on(len(L),0,.40+.33*i,0,k) for i,k in enumerate(('books2','pm_cdl','pm_vas'))];a('pm_bkc',-5.40 if 0 else -2.22,3.42 if 0 else 0,yaw=E) if 0 else None;a('pm_ott',-5.10,.35,t=CO);a('pm_chd',-4.6,1.4,C0)
# game room
m=a('pm_med',-4.05,-1.41,yaw=D,t=WH);on(m,0,.50,0,'oldtv');on(m,-.02,.29,.02,'casp') if 0 else None;a('pm_gam',-5.65,-4.19,t=PI) if 0 else a('pm_gam',-4.35,-4.18,t=PI);a('pm_gam',-3.60,-4.18,t=MI)
a('pm_lou',-4.60,-2.75,yaw=35,t=LI) if 0 else a('pm_arm',-4.75,-3.00,yaw=20,t=CO);a('pm_arm',-3.55,-2.95,yaw=-15,t=TE);a('pm_box',-6.35,-4.33,t=YE);a('pm_bkc',-6.99,-1.95 if 0 else -1.86,yaw=W,t=WH) if 0 else None;c=a('pm_tdy',-6.93,-1.70 if 0 else -4.0+.0,yaw=W,t=WH) if 0 else None
t=a('pm_sid',-6.70,-2.0,t=WH);on(t,0,.54,0,'lava');a('rugpz',-4.15,-2.9);a('pm_neo',-3.95,-4.6,1.95,wl=0);a('skate',-2.30,-1.55,yaw=0,t=None);b=a('pm_cas',-2.25,-2.10,yaw=E,t=WH);a('boom',-2.25,-4.15 if 0 else -2.12,.35,E);a('pm_bul',-4.6,-2.8,C0);a('pm_clk',-7.2,-1.65 if 0 else -4.15,1.45,W,wl=1)
# kitchen
a('pm_sin',6.86,-2.60,yaw=E,t=WH);a('pm_drw',6.86,-1.85,yaw=E,t=WH);a('pm_bas',6.86,-1.25,yaw=E,t=WH) if 0 else a('kdish',6.86,-1.25,yaw=E);a('pm_bas',6.86,-3.35,yaw=E,t=WH);a('drang',6.79,-4.10 if 0 else -4.21+.17,yaw=E,t='#f0b8b4') if 0 else a('krange',6.82,-4.04,yaw=E);a('pm_upr',7.2,-1.45,1.55,E,t=WH,wl=3);a('khood',7.2,-4.04,1.60,E,wl=3)
a('fridge',2.52,-.76,yaw=D);i=a('pm_isl',4.35,-2.35,yaw=W,t=WH);on(i,.45,.92,.10,'pm_bwl');on(i,-.45,.92,0,'pm_tea');[a('pm_sto',3.45,-2.35+q*.45,t=(CO,YE)[q>0]) for q in(-1,1)];on(len(L)-20 if 0 else i,0,.92,-.22,'cooki')
a('toast',6.92,-1.75,.91,E,t=None);a('coffm',6.95,-3.30,.91,E);a('pm_pen',4.35,-2.85,C0);a('pm_pen',4.35,-1.85,C0);a('pm_bul',6.2,-2.6,C0);a('pm_clk',5.55,-4.6,1.55,wl=0);a('pm_cst',5.65,-4.32,t=WH) if 0 else None
# dining room
t=a('pm_dtb',4.70,1.75);[a('pm_din',4.70+q*.48,1.75+s*.78,yaw=D if s>0 else N,t=(CO,TE,YE,LI)[(q>0)*2+(s>0)]) for s in(-1,1) for q in(-1,1)];a('pm_dar',3.33,1.75,yaw=W,t=PI);a('pm_dar',6.07,1.75,yaw=E,t=PI);a('rugcf',4.70,1.75);on(t,0,.76,0,'pm_vas',0,CO);on(t,-.40,.76,0,'pm_cdl');on(t,.40,.76,0,'pm_cdl')
b=a('pm_sbd',5.95 if 0 else 5.70,.075,t=WH);on(b,-.55,.79,0,'pm_bwl');on(b,.45,.79,0,'pm_tbl');a('pm_rmr',5.70,-.2,1.20,wl=0);a('pm_chd',4.70,1.75,C0);a('pm_cst',2.32,.95,t=PI);a('prubber',6.90,3.25)
# washroom, laundry, furnace room
a('pm_wc',3.32,-6.66,t=PI);a('pm_bsn',2.29,-6.05,yaw=W,t=MI);a('pm_rmr',2.02,-6.05,1.15,W,wl=1);a('tp',2.86,-6.88);a('pm_bul',2.86,-5.9,C0);a('bmat',2.95,-6.02,yaw=W,t=None)
a('washer',5.17,-5.15 if 0 else -5.20,yaw=E);a('dryer',4.15,-6.40,yaw=W);a('pm_tdy',4.07,-5.62,yaw=W,t=WH);a('lbask',5.10,-6.70);on(len(L)-1,0,1.02,0,'deterg');a('ironb',4.75,-6.84) if 0 else None;a('pm_bul',4.66,-5.9,C0)
a('furn',6.71,-5.40 if 0 else -5.28,yaw=E);a('wheat1',6.88,-6.66);a('epanl',5.62,-5.15,1.3,W,wl=1);a('smokd',6.3,-6.0,C0);a('pm_bul',6.0,-6.2,C0);a('wsoft',5.95,-6.80)
# upstairs hall
a('pm_ben',-1.68,.55,U,W,t=YE);a('pm_art',-1.9,.55,U+1.25,W,wl=1);a('pm_bkc',0,-4.42,U,t=WH) if 0 else a('pm_cst',-1.60,-4.30,U,t=WH);a('pm_ott',0,3.15,U,t=TE);a('pm_wal',-1.9,-1.4,U+1.65,W,wl=1);a('pm_pen',-.55,2.3,C1);a('pm_pen',-.55,-2.9,C1);a('rugcf5',-.65,-.9,U,W);a('prubber',1.60,3.30,U)
# main bedroom
a('pm_bed',-5.60,.13,U,t=WH);[(a('pm_nst',x,-.75,U,t=c),on(len(L),0,.56,0,'pm_tbl')) for x,c in((-6.93,PI),(-4.32,MI))];a('rugcf4',-4.9,1.75,U);a('pm_chs',-2.29,.35,U,E,t=WH);a('pm_mir',-2.02,3.25,U+.45,E,wl=3) if 0 else a('pm_rmr',-2.02,.35,U+1.25,E,wl=3);a('pm_lou',-4.9,3.10,U,t=LI);a('pm_arm',-2.66,3.02,U,-140,t=TE) if 0 else a('pm_arm',-2.72,3.0,U,-135,t=TE);a('pm_sid',-6.75,3.10,U,t=YE);on(len(L),0,.54,0,'pm_vas',0,WH);a('pm_chd',-4.6,1.5,C1);a('pm_art',-5.60,-1.0,U+1.55,wl=0)
# main bathroom, dressing room
a('pm_tub',-6.42,-3.58,U,t=PI);a('pm_wc',-6.75,-1.47,U,D,t=PI);a('pm_bsn',-5.55,-1.37,U,D,t=PI);a('pm_rmr',-5.55,-1.12,U+1.15,D,wl=2);a('pm_tow',-5.0,-4.40,U,t=None);a('bmat',-5.30,-2.95,U,W);a('tp',-7.05,-2.05 if 0 else -2.0,U);a('pm_bul',-5.9,-2.8,C1)
a('pm_war',-4.17,-1.90,U,W,t=WH);a('pm_war',-2.33,-1.90,U,E,t=WH);a('pm_tdy',-4.23,-4.33,U,t=WH);a('pm_ott',-3.25,-2.75,U,t=CO);a('pm_mir',-4.48,-3.85,U+.45,W,wl=1);a('pm_bul',-3.25,-2.9,C1);a('hatbx',-2.32,-4.35,U)
# second bedroom, its closet
a('pm_bd2',6.12,2.05 if 0 else 3.02,U,E,t=WH);a('pm_nst',6.92,2.17,U,E,t=YE);on(len(L),0,.56,0,'pm_tbl');d=a('pm_des',4.42,.85,U,t=PI);on(d,-.20,.76,.02,'oldlap');on(d,.40,.76,0,'globew');a('pm_dsk',4.42,1.50,U,D,t=TE);a('rugpz',4.1,2.35,U);a('pm_box',2.29,1.45,U,W,t=MI);a('bear',2.30,1.50,U+.49,W);a('pm_neo',4.42,.5,U+1.35,wl=0);a('pm_chd',4.6,2.0,C1);a('skate',2.60,3.42,U,W);a('pm_clk',2.02,1.45,U+1.35,W,wl=1)
a('rackd',3.10,-.86,U);a('pm_tdy',3.93,-.10,U,E,t=WH);a('hatbx',2.32,.10,U,W);a('pm_bul',3.0,-.35,C1)
# shared bathroom
a('pm_tub',4.96,-.21-.05+.0,U,t=YE) if 0 else a('shower',6.72,-.72,U,E) if 0 else a('pm_wc',5.80,-.87,U,t=YE);a('shower',6.72,-.10,U,E);a('pm_bsn',4.60,-.28,U,W,t=YE);a('pm_rmr',4.32,-.28,U+1.15,W,wl=1);a('tp',6.18,-1.08,U);a('towbar',4.85,.38,U+1.25,D,wl=2);a('bmat',5.25,-.28,U,W);a('pm_bul',5.8,-.4,C1)
# third bedroom, its closet
a('pm_bd2',4.30 if 0 else 4.90,-3.52,U,t=PI);a('pm_nst',4.05,-4.35,U,t=MI);on(len(L),0,.56,0,'pm_tbl');a('pm_chs',3.40,-1.60,U,D,t=WH);a('pm_mir',2.02,-2.55,U+.45,W,wl=1);a('rugcf2',3.45,-2.95,U);a('pm_ott',2.45,-2.05,U,t=YE);a('bunny',4.05,-3.5 if 0 else -4.0,U) if 0 else a('bunny',4.85,-3.95,U+.66);a('pm_chd',3.75,-2.9,C1);a('pm_wal',5.5,-3.2,U+1.6,E,wl=3) if 0 else None
a('rackd',6.42,-4.26,U);a('pm_tdy',6.92,-1.60,U,E,t=WH);a('pm_box',6.92,-2.40,U,E,t=PI);a('pm_bul',6.4,-2.9,C1)
# front porch, garden terrace, roof deck
a('dmat',0,4.02);[a('pm_pla',x,4.15,t=c) for x,c in((-1.85,PI),(1.85,YE))]
a('pm_gbn',-6.70,-5.95,yaw=W,t=PI);t=a('bistro',-4.6,-6.0,yaw=0);[a('pm_pla',x,-5.10,t=WH) for x in(-3.9,1.35)];a('bbqg' if 0 else 'pm_pyr',-2.05,-5.05,t=WH)
a('lounr' if 0 else 'pm_lou',5.75,-6.30,U,20,t=CO);a('pm_lou',5.75,-5.45,U,8,t=TE) if 0 else None;a('pm_sid',4.45,-6.30,U,t=WH);on(len(L),0,.54,0,'pm_bwl');[a('pm_pla',x,-6.75,U,t=c) for x,c in((2.40,MI),(6.90,PI))];a('pm_ott',4.4,-5.4,U,t=YE)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(hall='diamt',living='greywash',den='dashc',kitchen='tgrid',dining='greywash',powder='tgrid',laundry='check',mech='concr',landing='greywash',main='dashc',mbath='tgrid',dress='dashc',two='colblk',closet2='greywash',bathu='check',three='dashc',closet3='dashc',porch='terraz',terrace='terraz',deck='terraz').items():S[r+'.5']=[f,None]
S['den.5']=['dashc','#4f8f8f'];S['main.5']=['dashc','#d98a90'];S['dress.5']=['dashc','#d98a90'];S['three.5']=['dashc','#8f7fb8'];S['closet3.5']=['dashc','#8f7fb8']
P('hall','#f7e7b8');P('living','#f6f1ea');S['living.0']=['paint','#f0a79c'];P('den',['wconf',None]);S['den.3']=['paint','#bfe3d6'];S['den.0']=['paint','#bfe3d6'];P('kitchen','#cdeee0');S['kitchen.3']=['tgrid',None];P('dining','#d9ccf2');S['dining.0']=['paint','#b9a2dc'];P('powder',['tgrid',None]);S['powder.2']=['paint','#f6cfd2'];S['powder.3']=['paint','#f6cfd2'];P('laundry','#f8e6b0');P('mech','#e4e2dc')
P('landing','#f7e7b8');P('main','#f9dcd2');S['main.0']=['paint','#8fc7c2'];P('mbath',['gblok',None]);S['mbath.2']=['tgrid',None];S['mbath.3']=['tgrid',None];P('dress','#f9dcd2');P('two','#cfe0f7');S['two.0']=['wconf',None];P('closet2','#f6f1ea');P('bathu',['tgrid',None]);S['bathu.0']=['paint','#f8e6b0'];S['bathu.2']=['paint','#f8e6b0'];P('three','#e6dbf6');S['three.0']=['paint','#f2b6bc'];P('closet3','#f6f1ea')
S['ext.0']=['smooth','#f3b9a6'];S['ext.1']=['paint','#2f8f8c'];S['ext.2']=['concr','#c9c4ba'];S['ext.3']=['smooth','#8f86a8'];S['ext.4']=['paint','#f6e3a4']
[r.append(1) for r in L if r[1]=='pm_bul']   # lit where no daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_pomo.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py pomo (run after this script)
