"""Furnishes the 1910 Prairie house -> site/start_prair.json (things then settle onto whatever is under them)"""
import json,math,prair
L=[];S={};UP=[];U=prair.U
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    if UP and y<U-.01:y+=U
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
U=prair.U;C0=prair.H1;C1=U+prair.H2;OL='#6f7f4a';RU='#b9694f';OC='#c99a45';BR='#7a4a35';SA='#d8c8a4';GR='#4f5f58';DK='#c98f60'
# living room: everything turned to the hearth
m=a('pr_fir',-2.36,1.86,yaw=E);on(m,-.55,1.24,-.12,'pr_urn');on(m,.05,1.24,-.12,'pr_man');on(m,.62,1.24,-.12,'pr_cdl');a('rugsq5' if 0 else 'rugsq',-4.35,2.25,yaw=W);a('pr_set',-4.55,2.10,yaw=W,t=RU);c=a('pr_cof',-3.46,2.10,yaw=W);on(c,-.30,.40,0,'books2');on(c,.30,.40,0,'pr_tb2')
b=a('pr_lbk',-3.98,.80);on(b,-.45,.80,0,'pr_vas');on(b,.40,.80,0,'globew');[on(b,x,y,0,'booken' if (i%2) else 'books2') for i,(x,y) in enumerate(((-.36,.36),(.36,.36),(-.36,.09),(.36,.62)))];a('parlor',-7.25,.95);a('pstool',-7.25,1.62);a('pr_flo',-7.86,1.75);a('pr_arm',-7.62,2.70,yaw=W,t=OL);a('pr_end',-7.75,3.62,yaw=W);on(len(L),0,.58,0,'pr_tbl');a('pr_arm',-6.95,4.42,yaw=D,t=OL);a('pr_plt',-3.0,4.45) if 0 else a('ferns',-2.60,4.42);a('a_rattray',-3.98,.60,1.35,wl=0);a('a_andes',-7.25,.60,1.55,wl=0);a('pr_pen',-5.05,2.80,C0);a('pr_sco',-1.90,.72 if 0 else 4.92,1.55,E,wl=3) if 0 else None
# dining room
a('rugtg',.20,2.90);t=a('pr_din',.20,2.90);on(t,0,.75,0,'pr_plt') if 0 else on(t,-.12,.75,0,'pr_urn');on(t,.42,.75,0,'pr_cdl');[a('pr_chr',.20+x,2.90+q*.78,yaw=N if q<0 else D,t=OL) for x in(-.62,0,.62) for q in(-1,1)];a('pr_chr',-1.12,2.90,yaw=W,t=OL);a('pr_chr',1.52,2.90,yaw=E,t=OL);a('pr_lin',.20,2.90,C0)
s=a('pr_sid',2.42,3.72,yaw=E);on(s,-.42,.94,.05,'pr_vas');on(s,.35,.94,.05,'pr_tb2');a('pr_chi',1.62,.85);c=a('pr_con',-1.57,2.05,yaw=W);on(c,-.30,.80,0,'pr_tbl');on(c,.35,.80,0,'books2');a('a_iris8',-1.78,2.05,1.35,W,wl=1)
# entry hall
a('pr_hal',3.06,-2.30,yaw=W);on(len(L),-.25,.47,.05,'pr_cus') if 0 else None;c=a('pr_con',3.44,-4.20);on(c,-.38,.80,0,'pr_urn');on(c,.36,.80,0,'pr_vas');a('rugtg5',3.46,.55,yaw=W);a('dmat',3.46,2.28);a('pr_pen',3.46,1.85,C0);a('pr_bul',3.46,-2.6,C0);a('pr_clk',2.82,.32,1.15,W,wl=1);a('pr_sco',4.35,2.6,1.55,D,wl=2)
# study
k=a('pr_dsk',6.85,2.20,yaw=D);on(k,0,.76,.10,'lap');on(k,.45,.76,.10,'pr_tb2') if 0 else on(k,-.50,.76,.12,'typew') if 0 else None;a('pr_dch',6.85,1.42,yaw=N);b=a('pr_bks',5.52,.36,yaw=W);on(b,0,1.55,0,'globew');a('pr_arm',7.60,.42,yaw=-40,t=BR);a('pr_flo',7.90,1.35) if 0 else a('pr_flo',7.90,2.30);a('rugsq1',6.75,.95);a('pr_sky',6.76,1.10,C0);a('a_wave',5.80,-.40,1.45,wl=0)
# sunroom
a('pr_lov',7.72,-2.50,yaw=E,t=OL);c=a('pr_end',6.75,-2.50,yaw=W);on(c,0,.58,0,'teas1');a('pr_arm',5.95,-2.55,yaw=W,t=OL) if 0 else a('pr_rad',5.49,-2.45,yaw=W);p=a('pr_pst',7.80,-.90);on(p,0,.77,0,'pfern');p=a('pr_pst',5.72,-.90);on(p,0,.77,0,'pfern');a('wheat1' if 0 else 'ferns',7.75,-3.95) if 0 else None;a('pr_fan',6.76,-2.46,C0);a('rugtg1',6.60,-2.45,yaw=W);a('dmat',6.75,-4.12)
# kitchen
a('pr_sin',-6.20,-4.09);a('pr_bs1',-7.14,-4.09);on(len(L),0,.90,0,'toast');a('pr_bs2',-5.26,-4.09);on(len(L),.12,.90,0,'cutlc');a('pr_bs1',-4.49,-4.09);on(len(L),0,.90,0,'mixer') if 0 else on(len(L),0,.90,.04,'jarsp') if 0 else None;a('pr_upr',-4.46,-4.4,1.50,wl=0);a('pr_upr',-8.2,-3.95,1.50,W,wl=1);a('crang',-4.23,-3.15,yaw=E);a('fridge',-4.30,-2.10,yaw=E);i=a('pr_isl',-6.25,-2.05);on(i,-.38,.93,0,'frubo') if 0 else on(i,-.35,.93,0,'pr_urn') if 0 else None;[a('pr_ch2',-6.25+q*.40,-1.30,yaw=D,t=OC) for q in()];a('pr_chi',-7.94,-.62,yaw=W);a('pr_sky',-6.05,-2.05,C0);a('rugtg5',-6.20,-3.20) if 0 else a('rugtg1',-6.2,-3.05) if 0 else None;a('pr_clk',-3.9,.12,1.2,E,wl=3);a('pr_lib',-7.0,.02) if 0 else None
# back passage
b=a('pr_lbk',-2.30,.29,yaw=D);on(b,.40,.80,0,'candle');on(b,-.35,.80,0,'pr_cdl');a('pr_mir',-2.30,.48,1.15,D,wl=2);a('pr_win',1.35,.24,yaw=D,t=RU);a('a_moon',1.35,.48,1.40,D,wl=2);a('rugtg5',-.55,-.48);a('pr_bul',-2.4,-.48,C0);a('pr_bul',1.2,-.48,C0)
# laundry and pantry
a('washer',-3.45,-3.98,yaw=W);on(len(L),0,.85,0,'deterg');a('dryer',-3.45,-3.30,yaw=W);a('pr_bs1',-2.21,-3.90,yaw=E);a('pr_bs2',-2.21,-3.12,yaw=E);a('pr_upr',-1.9,-3.90,1.5,E,wl=3);a('pr_upr',-1.9,-3.08,1.5,E,wl=3);a('pr_bul',-2.84,-2.9,C0)
# furnace room
a('furn',-1.25,-3.95);a('wheat2',-.45,-4.10);a('epanl',.9,-3.4,1.05,E,wl=3);a('hampr',.45,-4.05) if 0 else None;a('broom',.60,-4.28);a('no_bul',-.44,-2.9,C0)
# powder room
a('toilet',1.45 if 0 else 2.35,-4.06);a('tp',2.70,-3.60 if 0 else -3.55,.70,E,wl=3) if 0 else a('tp',1.95,-4.20);a('pr_wst',2.42,-2.55,yaw=E);a('pr_mdc',2.7,-2.55,1.15,E,wl=3);a('towbar',1.02,-3.2,1.3,W,wl=1);a('pr_bul',1.86,-3.0,C0)
UP.append(1)
# upstairs hall
a('pr_win',4.0,4.16,yaw=D,t=RU);b=a('pr_bks',5.0,1.52,yaw=E);on(b,-.2,1.55,0,'pr_urn');a('pr_arm',4.70,2.75,yaw=E,t=OL);a('pr_flo',3.10,4.10);c=a('pr_con',4.0,-4.20) if 0 else a('pr_pst',3.18,-2.2);on(c,0,.77,0,'pfern');a('rugtg5',3.45,-.6,yaw=W);a('pr_pen',3.9,2.9,C1);a('pr_bul',3.45,-2.4,C1);a('a_rocky',2.82,-2.2,1.35,W,wl=1)
# main bedroom
b=a('pr_bed',.25,1.34,t=OL);[on(a('pr_nst',.25+q*1.24,.43),0,.64,0,'pr_tb2') for q in(-1,1)];a('pr_chs',.25,2.78,t=None);a('pr_drs',-1.92,2.75,yaw=W);on(len(L),-.38,.90,.05,'jewel');on(len(L)-1,.36,.90,.05,'perfum');a('pr_arm',2.08,3.70,yaw=-140,t=RU);a('pr_flo',2.38,2.80);a('rugsq',.25,2.05,yaw=N);a('pr_fan',.25,2.35,C1);a('a_iris8',.25,.2,1.45,wl=0)
# dressing room
[a('pr_wdr',-2.66,z,yaw=E) for z in(2.32,3.70)];b=a('pr_lbk',-4.70,2.35,yaw=W);on(b,-.4,.80,0,'hatbx');on(b,.30,.80,0,'jewel');a('pr_win',-3.72,4.16,yaw=D,t=OC);a('rugtg1',-3.70,2.40,yaw=W);a('pr_sky',-3.6,2.3,C1)
# main bathroom
a('pr_tub',-3.62,-3.98);[a('pr_wst',-2.60,z,yaw=E) for z in(-1.05,-2.15)];[a('pr_mdc',-2.32,z,1.15,E,wl=3) for z in(-1.05,-2.15)];a('toilet',-4.56,-1.35,yaw=W);a('tp',-4.76,-1.85);a('bmat',-3.62,-3.15);a('towbar',-4.9,-.75,1.35,W,wl=1);a('pr_sky',-3.6,-2.0,C1)
# second bedroom
a('pr_bd2',-1.05,-3.72,yaw=W,t=OC);a('pr_bd2',1.55,-2.30,yaw=E,t=RU);a('pr_nst',-1.93,-2.80,yaw=W);on(len(L),0,.64,0,'pr_tbl');a('pr_drs',-.28 if 0 else -.05,-1.87,yaw=D) if 0 else a('pr_lbk',-.35,-1.78,yaw=D);on(len(L),.38,.80,0,'teddy') if 0 else None;on(len(L),-.35,.80,0,'books2');a('pr_blk',.02,-2.85,yaw=20);a('rugtg1',-.25,-2.85) if 0 else a('rugsq1',-.40,-2.75);a('pr_bul',.25,-3.0,C1);a('a_fbat',2.7,-2.30,1.40,E,wl=3);a('a_horses',-2.2,-3.72,1.40,W,wl=1)
# shared bathroom
a('shower',.93,-.96);a('toilet',1.80,-1.14);a('tp',2.15,-1.35);a('pr_wst',1.75,-.21,yaw=D);a('pr_mdc',1.75,.08,1.15,D,wl=2);a('pr_bul',1.55,-.7,C1);a('towbar',2.35,.08,1.35,D,wl=2)
# closet
a('rackd',-.55,-.22,yaw=D);[a('hatbx',x,-.22,1.62) for x in(-.95,-.20)];a('pr_bul',-.95,-.75,C1)
UP.clear()
# outside: the porch, the two terraces
a('pr_gbn',6.75,3.08);a('dmat',3.46,3.02);a('pr_sco',4.35,2.74,1.55,wl=0);a('pr_plt',5.0,3.35);a('pr_lan',7.35,4.55) if 0 else None
a('pr_gbn',.45,5.55);a('pr_gbn',-3.05,5.55);[a('pr_plt',x,5.95) for x in(-7.45,1.95)];t=a('bistro',-5.1,6.65) ;[a('pr_ch2',-5.1+q*.72,6.65,yaw=W if q<0 else E,t=OL) for q in(-1,1)] if 0 else None
a('osofa2' if 0 else 'pr_gbn',3.55,-5.75,yaw=W);a('pr_plt',7.55,-5.2);a('bistro',7.2,-6.2) if 0 else None;a('ferns',3.5,-6.5) if 0 else None;a('pr_sco',5.2,-4.54,1.5,D,wl=2)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r in('living','dining','hall','study','passage','landing','main','dress','two','closet2'):S[r+'.5']=['qoak',None]
for r in('sun','kitchen','laundry','powder','mbath','bathu'):S[r+'.5']=['sqtil',None]
S['mech.5']=['concr',None];S['porch.5']=S['terrace.5']=S['patio.5']=['flag' if 0 else 'sqtil',None] if 0 else ['stoner',None] if 0 else ['concr','#d9cfba']
P('living','#d9c08c');P('dining','#c08a5a');P('hall','#dccaa0');P('study','#8a9460');P('sun','#e6d9b8');P('kitchen','#e6d9b8');P('passage','#dccaa0');P('laundry','#e6dfca');P('mech','#d8d2c4');P('powder','#b9bf94');P('landing','#dccaa0');P('main',['wgras',None]);P('dress','#e0c9a0');P('mbath','#c3c8a2');P('two','#a9b58a');P('bathu','#d9c08a');P('closet2','#e6dfca')
for r in S.copy():
    pass
for r in('living','dining','study','main','two','landing','hall','sun'):S[r+'.4']=['paint','#efe4c8']
S['ext.0']=['paint','#dcc79c'];S['ext.1']=['rombr',None];S['ext.2']=['prtil','#8f4a34'];S['ext.3']=['rombr',None];S['ext.4']=['paint','#5a3d2a']
[r.append(1) for r in L if r[1] in('no_bul','pr_bul')]   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_prair.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py prair (run after this script)
