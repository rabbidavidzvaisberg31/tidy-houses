"""Furnishes the 1898 Vienna apartment house -> site/start_vien.json (things then settle onto whatever is under them)"""
import json,math,vien
L=[];S={};UP=[]
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    if UP and y<(vien.U if UP[0]==1 else vien.V)-.01:y+=vien.U if UP[0]==1 else vien.V
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
G0=vien.HA;C1=vien.U+vien.HA;V=vien.V;C2=V+vien.HC;GN='#4f6f63';WI='#7a3440';NA='#2f3f5b';OC='#b8944e';CR='#d8d1bf';LI='#7d6b8a';BK='#34343a'
def v(id,x,z,y=0,yaw=0,t=None,wl=-1):return a(id,x,z,y,yaw,t,wl)
def two(x,z,yaw,l,r=None,y=.0):pass
# lobby
a('vn_ben',-1.50,.55,yaw=W,t=GN);a('vn_new',-1.75,.55,1.35,W,wl=1);a('vn_umb',-1.55,5.05);a('vn_cot',-1.38,-1.25);a('vn_pst',-1.52,1.75);on(len(L),0,.88,0,'pfern');a('vn_mir',-1.75,-.55,1.05,W,wl=1) if 0 else a('vn_hok',-1.75,-.75,1.55,W,wl=1);a('dmat',0,4.75);a('vn_pen',-.4,4.1,G0);a('vn_pen',-.4,-3.9,G0);a('vn_pst',1.50,-4.95) if 0 else a('vn_pst',1.52,-4.98);on(len(L),0,.88,0,'pfern');a('rugvc5',-.35,.4,yaw=W);a('vn_clk',1.75,-3.6,1.0,E,wl=3)
# studio: easel by the big window, a model's daybed... of flowers, plan chest, coffee table
a('easel',-5.55,3.35,yaw=150);a('vn_stl',-5.15,2.50);a('paints',-4.10,3.55) if 0 else None;c=a('vn_cft',-4.35,3.35);on(c,.0,.74,0,'paints');a('vn_chs',-6.98,.55 if 0 else 1.55,yaw=W,t=OC);k=a('vn_dsk',-3.05,-.24);on(k,-.05,1.21,0,'vn_vas');a('vn_caf',-3.05,.62,yaw=D);a('vn_stv',-6.95,-.25);a('vn_bks',-4.55,-.40);on(len(L),0,1.99,0,'globew');[on(len(L)-(2 if 0 else 1) if 0 else c0,x,y,0,'booken' if i%2 else 'books2') for c0 in[len(L)-1] for i,(x,y) in enumerate(((-.2,.44),(.22,.80),(-.2,1.16),(.2,1.16),(.15,.44)))];a('vn_flo',-6.95,2.95);a('vn_lus',-4.65,2.35,G0);a('rugvk',-4.70,2.05);a('vn_pan',-1.87,1.35,1.30,E,wl=3);a('vn_cof',-2.55,1.35) ;on(len(L),0,.54,0,'vn_cfs');a('vn_arm',-2.45,.45 if 0 else 2.25,yaw=-125,t=GN);a('vn_pst',-7.12,4.95);on(len(L),0,.88,0,'pfern')
# furnace room and laundry
a('furn',-6.75,-4.85);a('wheat2',-5.85,-4.98);a('epanl',-7.4,-2.6,1.05,W,wl=1);a('washer',-7.02,-3.55 if 0 else -1.15,yaw=W) if 0 else a('washer',-6.95,-1.10,yaw=D);on(len(L),0,.85,0,'deterg');a('dryer',-6.22,-1.10,yaw=D);a('vn_sin',-4.90,-1.05,yaw=D);a('vn_bs1',-3.75,-1.05,yaw=D);a('vn_upr',-3.75,-.72,1.5,D,wl=2);a('hamper',-3.55,-4.95);a('broom',-2.10,-5.10);a('vn_bul',-4.6,-2.9,G0);a('vn_bs2',-2.9 if 0 else -2.55,-1.05,yaw=D) if 0 else None
# garden apartment
s=a('vn_set',4.05,2.05,yaw=0,t=NA) if 0 else a('vn_set',6.98,1.65,yaw=E,t=NA);c=a('vn_cof',5.75,1.65);on(c,0,.54,0,'vn_cfm');a('vn_tub',4.62,1.65,yaw=W,t=OC);a('rugvc1',5.75,1.70,yaw=W);d=a('vn_cft',3.15,1.05 if 0 else 1.15);[a('vn_caf',3.15+q*.62,1.15,yaw=W if q<0 else E) for q in(-1,1)];on(d,-.12,.74,.05,'vn_cak') ;on(d,.17,.74,-.10,'vn_cfs') if 0 else None
b=a('vn_buf',4.65,4.98,yaw=D) if 0 else a('vn_bks',7.22,4.6,yaw=E);[on(b,x,y,0,'booken' if i%2 else 'books2') for i,(x,y) in enumerate(((-.2,.44),(.22,.80),(-.2,1.16),(.2,1.50)))];a('vn_flo',6.95,3.85 if 0 else .55);a('vn_pst',2.12,5.05);on(len(L),0,.88,0,'pfern');a('vn_rng',4.55,-.82);a('vn_sin',4.55,-.82) if 0 else a('vn_bs1',5.55 if 0 else 3.60+.0,-.88) if 0 else None;a('fridge',6.94,-.80,yaw=0) ;a('vn_bs1',2.18 if 0 else 2.18,.75 if 0 else .52,yaw=W);on(len(L),0,.88,0,'toast');a('vn_sin',2.18,-.55,yaw=W);a('vn_upr',1.87,.52,1.5,W,wl=1);a('vn_pen',5.75,2.4,G0);a('vn_pen',3.15,1.15,G0);a('a_moon',1.87,1.75,1.40,W,wl=1);a('vn_nes',5.55,4.70,yaw=D) ;on(len(L),0,.70,-.0,'vn_tb2');a('vn_arm',4.35,4.55,yaw=D,t=GN);a('vn_bul',5.4,-.35,G0)
# its bedroom and bathroom
b=a('vn_bed',2.98 if 0 else 3.0,-4.10 if 0 else -3.95,yaw=W,t=GN) if 0 else a('vn_bed',3.0,-4.38,yaw=W,t=GN);a('vn_nst',2.10,-3.25,yaw=W);on(len(L),0,.68,0,'vn_tb2');a('vn_wdr',4.56,-2.75,yaw=E);a('vn_mir',1.87,-2.05,1.05,W,wl=1);a('rugvk1' if 0 else 'rugvk5',3.3,-2.75);a('vn_pen',3.4,-3.3,G0);a('vn_caf',2.15,-2.05,yaw=W)
a('vn_tu2',5.48,-4.10,yaw=W);a('toilet',6.55 if 0 else 6.98,-4.72,yaw=E);a('tp',7.4,-5.10,.70,E,wl=3) if 0 else a('tp',7.15,-5.12);a('vn_wst',7.12,-2.25,yaw=E);a('vn_mdc',7.4,-2.25,1.32,E,wl=3);a('towbar',5.02,-2.2,1.3,W,wl=1);a('bmat',6.25,-3.4,yaw=W);a('vn_sky',6.2,-3.2,G0)
UP.append(1)
# first landing
a('vn_con',.0,5.02,yaw=D) if 0 else None;c=a('vn_con',1.55,-3.0,yaw=E) if 0 else a('vn_ben',1.48,-2.95 if 0 else -2.95,yaw=E,t=WI) if 0 else None;a('vn_pst',1.52,5.05);on(len(L),0,.88,0,'pfern');a('vn_pst',-1.52,5.05);on(len(L),0,.88,0,'pfern');a('vn_con',0,-5.08) if 0 else a('vn_con',-.0,-5.1);on(len(L),-.32,.82,0,'vn_vas');on(len(L)-1,.30,.82,0,'vn_tbl');a('vn_pen',0,3.9,C1);a('vn_pen',0,-3.9,C1);a('rugvc5',.0,3.9);a('a_mada' if 0 else 'vn_mir',1.75,-3.0 if 0 else -2.95,1.15,E,wl=3)
# salon
a('vn_stv',-6.95,-.05);s=a('vn_set',-4.62 if 0 else -4.70,.95 if 0 else 1.05,yaw=0,t=WI);a('rugvk',-4.70,2.35);c=a('vn_cof',-4.70,2.15);on(c,0,.54,0,'vn_cfs');a('vn_tub',-6.05,2.35,yaw=W,t=GN);a('vn_tub',-3.35,2.25,yaw=E,t=GN);b=a('vn_vit',-2.32 if 0 else -2.10,1.10,yaw=E);g=a('piano',-6.98,4.35 if 0 else 4.50,yaw=W);on(g,.45,1.28,0,'vn_met');a('pstool' if 0 else 'vn_stl',-6.20,4.50);a('vn_flo',-2.15,2.15);a('no_mus',-5.45,4.85,yaw=150);a('vn_lus',-4.70,2.35,C1);a('a_mada',-1.87,.25,1.35,E,wl=3);a('vn_pst',-2.15,5.02);on(len(L),0,.88,0,'vn_bsk');a('vn_sco',-7.4,2.10,1.55,W,wl=1);a('vn_man',-3.3,1.0) if 0 else None;k=a('vn_nes',-3.35,.05);on(k,0,.70,0,'vn_man')
# dining room
a('rugvc',-4.70,-2.90);d=a('vn_din',-4.70,-2.90);on(d,0,.75,0,'vn_bsk');on(d,.52,.75,.05,'vn_cak');on(d,-.52,.75,.05,'vn_str');[a('vn_caf',-4.70+x,-2.90+q*.80,yaw=N if q<0 else D) for x in(-.60,0,.60) for q in(-1,1)];[a('vn_caf',-4.70+q*1.28,-2.90,yaw=W if q<0 else E) for q in(-1,1)];b=a('vn_buf',-4.65,-5.04) if 0 else a('vn_buf',-2.14,-1.62,yaw=E);on(b,-.35,.95,.08,'vn_cfm');on(b,.42,.95,.06,'vn_jar');a('vn_lus',-4.70,-2.90,C1);a('vn_pst',-7.14,-5.05);on(len(L),0,.88,0,'pfern');a('a_mada',-1.87,-1.62,1.45,E,wl=3);a('vn_vit',-7.18,-1.15,yaw=W)
# kitchen
a('vn_sin',3.10,-4.98);a('vn_bs2',4.17,-4.98);on(len(L),0,.88,0,'standm') ;a('vn_rng',4.60+.55+.0,-4.96) ;a('vn_bs1',6.15,-4.98);on(len(L),0,.88,0,'jars');a('vn_bs1',7.08 if 0 else 6.95,-4.98) if 0 else None;a('fridge',7.02,-2.42,yaw=E) if 0 else a('fridge',6.95,-2.42,yaw=D);i=a('vn_isl',4.60,-3.35);on(i,-.35,.90,0,'vn_str');on(i,.32,.90,.0,'vn_bsk');a('vn_upr',4.45,-5.3,1.55,wl=0);a('vn_bs2',5.75,-2.32,yaw=D);on(len(L),0,.88,0,'toast');a('vn_upr',5.75,-2.0,1.5,D,wl=2);a('vn_bs1',4.75,-2.32,yaw=D);a('vn_jar',4.60,-2.35,.88);a('vn_jar',4.88,-2.35,.88);a('vn_clk',3.4,-2.0,1.05,D,wl=2);a('vn_sky',4.6,-3.6,C1);a('crang',7.1,-3.75,yaw=E) if 0 else None
# main bedroom
b=a('vn_bed',6.30,2.65 if 0 else 2.45,yaw=E,t=LI) if 0 else a('vn_bed',4.62,2.42 if 0 else 2.32,yaw=0,t=LI) if 0 else a('vn_bed',6.28,3.20,yaw=E,t=LI);[a('vn_nst',7.18,3.20+q*1.14,yaw=E) for q in(-1,1)];on(len(L),0,.68,0,'vn_tbl');on(len(L)-2,0,.68,0,'vn_tbl');a('rugvk',4.9 if 0 else 5.0,3.2,yaw=W) if 0 else a('rugvk1',4.6,3.25,yaw=W);d=a('vn_drs',4.45,1.46);on(d,-.42,.74,0,'jewel');on(d,.42,.74,0,'perfum');a('vn_stl',4.45,2.05);a('vn_chs',3.35,4.90,yaw=D,t=CR);a('vn_flo',2.15,4.60 if 0 else 4.25);a('vn_pst',2.12,1.50);on(len(L),0,.88,0,'pfern');a('vn_lus',4.6,3.2,C1);a('vn_sco',7.4,1.55,1.5,E,wl=3);a('vn_frm',7.2,2.24,.68)
# dressing room and main bathroom
[a('vn_wdr',2.20,z,yaw=W) for z in(-1.12,.32)];a('vn_wdr',3.95,-1.12,yaw=E);a('vn_ben',3.0,-1.62) if 0 else None;a('vn_mir',4.3,.25,1.0,E,wl=3);a('vn_stl',3.95,.25);on(len(L),0,.44+.02,0,'vn_box');a('vn_sky',3.1,-.4,C1);a('rugvc5',3.08,-.4,yaw=W) if 0 else None
a('vn_tu2',5.35,-1.42);a('toilet',6.62 if 0 else 6.98,-1.45 if 0 else -1.42,yaw=E) if 0 else a('toilet',6.75,-1.48);a('tp',7.15,-1.65);a('vn_wst',4.70,-.25,yaw=W);a('vn_mdc',4.42,-.25,1.32,W,wl=1);a('vn_wst',7.12,.62 if 0 else .60,yaw=E);a('vn_mdc',7.4,.60,1.32,E,wl=3);a('towbar',4.95,1.08,1.35,D,wl=2);a('bmat',5.75 if 0 else 5.6,-.62);a('vn_sky',5.9,-.4,C1)
UP.clear();UP.append(2)
# second landing
a('vn_cot',1.40,4.95);a('vn_ben',.0,-5.02) if 0 else None;a('vn_ben',1.48,.2,yaw=E,t=OC);a('vn_new',1.75,.2,1.35,E,wl=3) if 0 else a('a_moon',1.75,.2,1.45,E,wl=3);a('rugvc5',.45,-3.6,yaw=W) if 0 else a('rugvc5',.45,.6,yaw=W);a('vn_pen',.4,3.6,C2);a('vn_pen',0,-3.9,C2);a('vn_con',-.0,-5.1);on(len(L),0,.82,0,'pfern')
# top apartment: living, eating and cooking in one long room
s=a('vn_set',-6.98,2.45,yaw=W,t=GN);c=a('vn_cof',-5.85,2.45);on(c,0,.54,0,'chess');a('vn_lou',-4.55,1.65 if 0 else 1.75,yaw=-60);a('vn_arm',-4.65,3.35,yaw=-115,t=OC);a('rugvk',-5.6,2.6,yaw=W);a('vn_flo',-7.05,1.15);b=a('vn_bks',-3.6,5.08,yaw=D) if 0 else a('vn_bks',-2.09,1.75,yaw=E);[on(b,x,y,0,'booken' if i%2 else 'books2') for i,(x,y) in enumerate(((-.2,.44),(.22,.80),(-.2,1.16),(.2,1.50)))];a('vn_bks',-2.09,.62,yaw=E);[on(len(L)-0 if 0 else c0,x,y,0,'books2' if i%2 else 'booken') for c0 in[len(L)] for i,(x,y) in enumerate(((-.2,.80),(.22,1.16),(-.2,1.50)))];a('vn_pst',-7.12,5.02);on(len(L),0,.88,0,'pfern');a('vn_dsk',-2.23,-.62,yaw=E);a('vn_caf',-3.02,-.62,yaw=W)
d=a('vn_cft',-5.35,-1.35) if 0 else a('vn_din',-5.55,-1.45,yaw=0);[a('vn_caf',-5.55+x,-1.45+q*.80,yaw=N if q<0 else D) for x in(-.45,.45) for q in(-1,1)];on(d,.0,.75,0,'vn_bsk');a('vn_sin',-7.08,-4.0,yaw=W);a('vn_rng',-6.0 if 0 else -4.65,-4.96);a('vn_bs1',-5.70,-4.98);on(len(L),0,.88,0,'toast');a('vn_bs2',-6.62,-4.98) if 0 else None;a('vn_bs2',-3.62,-4.98);on(len(L),0,.88,0,'vn_cfm');a('fridge',-2.30,-4.90);a('vn_upr',-4.65 if 0 else -2.10 if 0 else -7.4,-2.95 if 0 else -4.95,1.45,W,wl=1) if 0 else None;a('vn_isl',-4.65,-3.35);on(len(L),0,.90,0,'vn_bsk');a('vn_lus',-5.55,-1.45,C2);a('vn_pen',-5.6,2.6,C2);a('vn_sky',-4.65,-3.7,C2);a('vn_clk',-1.87,-2.4,.95,E,wl=3);a('vn_pan',-7.4,-.65 if 0 else -.45,1.25,W,wl=1)
# its bedroom, closet, bathroom
b=a('vn_bed',6.28,2.35 if 0 else 1.65,yaw=E,t=NA);[a('vn_nst',7.18,1.65+q*1.14,yaw=E) for q in(-1,1)];on(len(L),0,.68,0,'vn_tb2');on(len(L)-2,0,.68,0,'vn_tb2');a('vn_bd2',3.05,.10 if 0 else .45,yaw=W,t=OC);a('vn_jac',1.87,-.55,1.15,W,wl=1);a('bear',3.2,.45,.62);a('rugvk1',4.75,1.8,yaw=W);a('vn_drs',4.65,4.98 if 0 else 5.05,yaw=D);on(len(L),-.42,.74,0,'vn_box');a('vn_stl',4.65,4.35);a('vn_wdr',7.06,4.35 if 0 else 4.55,yaw=E);a('vn_pst',2.12,5.02);on(len(L),0,.88,0,'pfern');a('vn_pen',4.6,2.2,C2)
a('rackd',3.02,-5.0) ;[a('hatbx',x,-5.0,1.62) for x in(2.65,3.4)];a('vn_wdr',2.20,-3.55,yaw=W);a('vn_bul',3.0,-3.2,C2)
a('vn_tu2',4.78 if 0 else 5.35,-4.86);a('toilet',6.95,-4.85) ;a('tp',7.2,-4.45,yaw=E) if 0 else a('tp',6.50,-5.1);a('vn_wst',7.12,-2.25,yaw=E);a('vn_mdc',7.4,-2.25,1.32,E,wl=3);a('towbar',4.32,-2.6,1.35,W,wl=1);a('bmat',5.4,-4.0);a('vn_sky',5.8,-3.2,C2)
UP.clear()
# the front step and the garden terrace
[a('vn_plt',s*1.50,6.30) for s in(-1,1)];a('dmat',0,5.85)
d=a('vn_cft',-2.75,-6.9);on(d,0,.74,0,'vn_cfs');[a('vn_caf',-2.75+q*.68,-6.9,yaw=W if q<0 else E) for q in(-1,1)];a('vn_gbn',2.95,-5.85,t=None);[a('vn_plt',s*3.85,z) for s in(-1,1) for z in(-8.15,)];a('vn_pst',1.55,-5.78);on(len(L),0,.88,0,'vn_bsk');a('vn_sco',-1.35,-5.44,1.6,D+0,wl=0) if 0 else None
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in vien.PLAN['rooms']];KD={(0,1):'drvndw_o',(0,3):'drvnd',(0,2):'drvnd',(3,4):'drvnd_o',(3,5):'drvnd',(6,7):'drvndw_o',(6,8):'drvndw',(7,8):'drvndw_o',(6,10):'drvnd_o',(6,9):'drvnd_o',(10,11):'drvnd',(10,12):'drvnd',(13,14):'drvndw_o',(13,15):'drvnd_o',(15,16):'drvnd',(15,17):'drvnd',(0,18):'drvndw',(0,19):'drvndw'}
for A,B,lo,hi,h in vien.PLAN['doors']:
    if (A,B) not in KD:continue
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=vien.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;k=KD[A,B];a(k,*((c,at) if w in(0,2) else (at,c)),y,H9[w],wl=w,t='#5f7f73' if B in(18,19) else None)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r in('studio','flat','flatbed','dress','hallc','top','topbed','topcl'):S[r+'.5']=['herbrick' if 0 else 'w_floor2',None]
for r in('salon','dining','main'):S[r+'.5']=['vnpar',None]
for r in('lobby','flatbath','hallb','kitchen','mbath','topbath'):S[r+'.5']=['vnfl',None]
S['mech.5']=['concr',None];S['patio.5']=['concr','#d9d4c6'];S['porch.5']=['concr','#d9d4c6']
P('lobby','#e9e6da');P('studio','#efece2');P('mech','#e4e0d4');P('flat','#a9bfae');P('flatbed',['wvnro',None]);P('flatbath',['majol','#f3efe2']);P('hallb','#e9e6da');P('salon',['wvngo',None]);P('dining','#6f8f80');P('kitchen',['majol','#f3efe2']);P('main','#b9aec4');P('dress','#e6dfd0');P('mbath',['majol','#bcd3c8']);P('hallc','#e6d9a8');P('top','#e3dcc6');P('topbed','#9fb4c4');P('topcl',['wvngo',None]);P('topbath',['majol','#c9d6e2'])
S['ext.0']=['majol','#f3efe2'];S['ext.1']=['stucco','#efe7d4' if 0 else '#f3e6d6'];S['ext.2']=['tinrf','#8f9a93'];S['ext.3']=['concr','#b9b3a4'];S['ext.4']=['paint','#4f7466']
RM=[(q[2:6],q[8]) for q in vien.PLAN['rooms']]
for i,r in enumerate(L):   # ferns stand clear of the walls, stand and all
    if r[1]!='pfern':continue
    p=r[3];(x0,x1,z0,z1),_=min((q for q in RM if q[0][0]-.05<p[0]<q[0][1]+.05 and q[0][2]-.05<p[2]<q[0][3]+.05),key=lambda q:abs(p[1]-1-q[1]));p[0]=min(max(p[0],x0+.37),x1-.37);p[2]=min(max(p[2],z0+.34),z1-.34)
    if L[i-1][1]=='vn_pst':L[i-1][3][0],L[i-1][3][2]=p[0],p[2]
[r.append(1) for r in L if r[1] in('vn_bul','vn_sky')]   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_vien.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
