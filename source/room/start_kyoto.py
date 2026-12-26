"""Furnishes the Kyoto townhouse of the 1920s -> site/start_kyoto.json (things then settle onto whatever is under them)"""
import json,math,kyoto
L=[];S={};UP=[];U=kyoto.U
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    if UP and y<U-.01:y+=U
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
C0=kyoto.H1;C1=U+kyoto.H2;IN='#35466b';RD='#8a3b36';OL='#6f7a4c';OC='#c2a15a';PL='#5a4a63';CR='#d8cdb4'
# entry
g=a('ky_get',4.0,4.55,yaw=E);on(g,-.25,.92,0,'ky_vas');on(g,.28,.92,0,'ky_dol');a('ky_hok',4.2,5.80,1.45,E,wl=3);a('ky_san',3.75,5.75,yaw=E);a('sneak',2.35,3.20,yaw=30) if 0 else None;a('ky_umb',2.56,5.75,yaw=60,t=RD);a('ky_stl',2.35,5.52) if 0 else None;a('ky_bul',3.05,4.7,C0);a('ky_san',2.55,3.32,yaw=8) if 0 else None
# front room: tea and music
t=a('ky_low',-1.35,4.55);on(t,-.12,.33,0,'ky_tea');on(t,.40,.33,.12,'ky_box') if 0 else None;[a('ky_zab',-1.35+x,4.55+z,yaw=r,t=IN) for x,z,r in((-.32,-.72,0),(.32,-.72,0),(-.32,.72,180),(.32,.72,180))];a('ky_zit',-2.35,6.02);a('ky_zab',-2.35,5.62,yaw=D,t=RD) if 0 else None
a('ky_dis',1.60,5.80,yaw=E);k=len(L);on(k,-.25,.44,0,'ky_ket');on(k,.28,.68,0,'ky_box');on(k,0,1.10,0,'ky_bon');a('ky_scr',1.22,2.92,.55,wl=0);a('ky_vas',1.22,3.12);a('ky_hib',-3.72,3.38,t='#5f7a5c');a('ky_rnd',-1.35,4.55,C0);a('ky_and',.95,3.25) if 0 else a('ky_and',-3.85,6.05)
# mat room by the garden: the heated table
k=a('ky_kot',-1.45,1.25,t=RD);on(k,.10,.37,.05,'teas1');on(k,-.18,.37,-.10,'booken');[a('ky_zai',-1.45+x,1.25+z,yaw=r,t=IN) for x,z,r in((0,-.98,0),(.98,0,E),(0,.98,180))];n=a('ky_tan',1.18,2.56,yaw=D);on(n,-.22,1.06,0,'ky_vas') if 0 else on(n,-.22,1.06,0,'ky_tbl');on(n,.20,1.06,0,'ky_dol');a('ky_clk',.05,2.8,1.45,D,wl=2) if 0 else a('ky_clk',1.78,-.22,1.45,E,wl=3);a('ky_pen',-1.45,1.25,C0);b=a('ky_boo',-3.98,-.10,yaw=W) if 0 else None;a('ky_flo',-3.90,2.52);a('ky_bon',1.5,-.35) if 0 else None
# hall along the court
s=a('ky_stp',3.98,-2.52,yaw=E);on(s,-.68,.33,0,'ky_ket') if 0 else on(s,-.34,.66,0,'ky_dol');on(s,0,.98,0,'ky_vas') if 0 else None;a('ky_bul',2.6,-2.3,C0);a('ky_bul',2.55,1.0,C0);a('ky_cur',2.65,-3.62,1.50,wl=0,t=IN) if 0 else a('ky_cur',2.65,-3.74,1.50,D,wl=2,t=IN);a('rugwv5',2.55,-1.0,yaw=W)
# hearth room
a('ky_iro',-2.05,-5.45);a('ky_jiz',-2.05,-5.45,C0);[a('ky_zab',-2.05+x,-5.45+z,yaw=r,t=OC) for x,z,r in((0,-.90,0),(-.90,0,W),(.90,0,E),(0,.90,180))];m=a('ky_miz',-3.32,-6.96);on(m,0,1.63,0,'basket');a('ky_sc2',-2.05,-7.2,.55,wl=0);a('ky_bon',-2.05,-7.0) if 0 else a('ky_hib',-.32,-4.10,t='#8a4a34') if 0 else None;a('ky_and',-.20,-4.05);a('ky_sco',-.15,-7.2,1.45,wl=0) if 0 else a('ky_sco',-3.96+.0,-3.74,1.45,D,wl=2) if 0 else None
# kitchen
a('ky_bs1',3.89,-6.74,yaw=E);on(len(L),0,.90,0,'toast');a('ky_sin',3.88,-5.63,yaw=E);a('ky_bs2',3.89,-4.52,yaw=E);on(len(L),0,.90,0,'cutlc');k=a('ky_kam',2.72,-6.87);a('fridge',.67,-4.16,yaw=D);i=a('ky_isl',1.92,-5.45);on(i,-.35,.90,0,'cutbd') if 0 else on(i,-.35,.90,0,'ky_tea');on(i,.38,.90,0,'mixbo');a('ky_stl',1.55,-4.86);a('ky_stl',2.25,-4.86);a('ky_upr',3.70,-3.74,1.50,D,wl=2) if 0 else None;a('ky_pen',1.92,-5.45,C0)
# back passage
a('ky_mir',-3.45,-8.34,1.05,wl=0);a('ky_stl',-3.92,-7.52);a('ky_bul',-2.6,-7.83,C0);a('ky_bul',1.6,-7.83,C0);a('ky_win',2.95 if 0 else 3.80,-7.32,1.05,D,wl=2)
# bathing room
a('ky_tub',-3.55,-10.44);a('ky_stb',-2.45,-10.42);a('ky_wst',-1.76,-9.72,yaw=E);a('ky_mir',-1.5,-9.72,1.15,E,wl=3);a('towbar',-4.2,-8.95,1.3,W,wl=1) if 0 else a('towbar',-3.55,-8.46,1.3,D,wl=2);a('ky_bul',-2.85,-9.6,C0);a('ky_bmb',-4.0,-9.2) if 0 else None
# toilet
a('toilet',-.74,-10.52);a('tp',-.24,-10.62);a('ky_bul',-.74,-9.6,C0)
# furnace room
a('furn',.51,-10.50);a('wheat2',1.28,-10.58);a('epanl',1.7,-9.4,1.05,E,wl=3);a('no_bul',.86,-9.6,C0);a('broom',.28,-8.62)
# laundry
a('washer',2.20,-10.54);on(len(L),0,.85,0,'deterg');a('dryer',2.88,-10.54);a('ky_bs1',3.72,-10.58);on(len(L),0,.90,0,'basket');a('ky_upr',2.54,-10.9,1.5,wl=0);a('ky_hok',1.82,-9.3,1.5,W,wl=1);a('ky_bul',3.0,-9.6,C0)
UP.append(1)
# upstairs hall
b=a('ky_boo',2.75,-3.42);on(b,-.4,.68,0,'ky_bon');on(b,.15,.68,0,'booken');on(b,-.45,.03,0,'booken');on(b,-.15,.36,0,'books2');a('ky_arm',3.70,2.75,yaw=E,t=OL);a('ky_flo',3.98,3.90);a('rugwv5',2.5,1.2,yaw=W);a('ky_bul',2.55,-1.2,C1);a('ky_bul',3.0,3.3,C1);a('ky_win',1.9,.60,1.05,W,wl=1)
# main bedroom: a mat for two before a gold screen
a('ky_byo',-.75,2.60,yaw=D);a('ky_fut',-.75,1.34,yaw=D,t=IN);[a('ky_and',-.75+q*1.12,2.10) for q in(-1,1)] if 0 else a('ky_and',.36,1.95);n=a('ky_tan',1.55,.20,yaw=E);on(n,-.22,1.06,0,'jewel');on(n,.22,1.06,0,'ky_vas') if 0 else on(n,.22,1.06,0,'ky_box');a('ky_mir',1.78,1.15,1.05,E,wl=3) if 0 else None;k=a('ky_dsk',-3.05,-.32);on(k,-.30,.36,0,'ky_tbl');on(k,.15,.36,0,'booken');a('ky_zab',-3.05,.12,yaw=D,t=PL);a('ky_pen',-1.2,1.0,C1)
# bedding closet
[a('ky_fol',-3.82,z,yaw=W,t=t_) for z,t_ in((5.86,IN),(3.42 if 0 else 4.80,OL))];a('ky_bul',-3.55,4.6,C1);a('ky_hok',-2.9,5.0,1.5,E,wl=3)
# second bedroom
[a('ky_fu1',-1.72,z,yaw=W,t=t_) for z,t_ in((3.62,OL),(4.86,RD))];a('ky_wdr',1.44,5.30,yaw=E);k=a('ky_dsk',-1.0,6.12);on(k,.25,.36,0,'ky_tbl');on(k,-.15,.36,0,'pens') if 0 else on(k,-.15,.36,0,'booken');a('ky_zab',-1.0,5.72,yaw=N,t=OC);a('teddy',.55,3.20,yaw=-30) if 0 else a('bear',.35,3.20,yaw=-30);a('ky_dol',-2.55,5.75);a('ky_rnd',-.3,4.6,C1);a('ky_sc2',.70,2.92,.55,wl=0) if 0 else a('a_wave',.55,2.92,1.35,wl=0)
# upstairs washroom
a('ky_wst',3.94,4.86,yaw=E);a('ky_mir',4.2,4.86,1.15,E,wl=3);a('toilet',3.84,5.98,yaw=E);a('tp',3.98,5.52) if 0 else a('tp',3.98,6.27);a('shower',2.38,5.92);a('ky_bul',3.1,5.3,C1)
UP.clear()
# the court garden, the veranda, the front step
a('ky_lan',-3.45,-3.05);a('ky_wat',-3.25,-1.55);a('ky_bmb',1.42,-3.30) if 0 else a('ky_bmb',-1.1,-3.32) if 0 else None;a('ky_bon',.85,-3.05) if 0 else a('ferns',1.18,-3.02);a('ky_bnc',.62,-2.0,yaw=W) if 0 else None
a('ky_bnc',-4.62,4.80,yaw=W) if 0 else a('ky_arm',-4.85,5.55,yaw=E,t=IN);a('ky_stl',-4.85,4.82);on(len(L),0,.37,0,'ky_ket');[a('ky_zab',-5.25,z,yaw=E,t=CR) for z in(.55,1.55)];a('ky_bel',-5.4,2.85,2.40);a('ky_bnc',-4.62,3.0,yaw=W) if 0 else None
a('ky_cur',3.05,6.54,1.62,wl=0,t=IN) if 0 else None;a('ky_rnd',2.05,7.05,2.50) if 0 else a('ky_and',4.08,6.78);a('ferns',2.02,6.86) if 0 else None
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in kyoto.PLAN['rooms']];KD={(0,1):'drshow_o',(1,2):'drplmq_o',(2,3):'drshow_o',(2,16):'drshoq_o',(4,16):'drshow_o',(2,17):'drshoq_o',(0,18):'drglaw',(6,7):'drsho',(6,8):'drsho',(6,9):'drsho',(6,10):'drsho_o',(11,12):'drplm_o',(11,13):'drplm',(11,15):'drsho',(12,14):'drplm'}
for A,B,lo,hi,h in kyoto.PLAN['doors']:
    if (A,B) not in KD:continue
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=kyoto.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;k=KD[A,B];a(k,*((c,at) if w in(0,2) else (at,c)),y,H9[w],wl=w,t='#6b4a33' if k=='drglaw' else None)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['sandp',c] if isinstance(c,str) else c
for r in('front','living','dining','main','two'):S[r+'.5']=['tatam',None]
for r in('hall','passage','landing','kitchen','laundry','closet','wc','veranda'):S[r+'.5']=['widep',None]
S['entry.5']=S['stoop.5']=['bluest',None];S['court.5']=['pebble',None];S['mech.5']=['concr',None];S['bath.5']=S['ubath.5']=['slate',None]
P('entry','#d3b896');P('front','#ddcfae');P('living','#cdb287');P('hall','#e0d6be');P('dining','#b9765a');P('kitchen','#e0d6be');P('passage','#e0d6be');P('wc','#8a9478');P('mech',['paint','#e4dccb']);P('laundry','#e0d6be');P('landing','#e0d6be');P('main','#8a9478');P('two','#dcc8a4');P('closet',['wkumo',None]);P('bath',['cedar',None]);P('ubath','#a3b0b0')
for r in('entry','front','living','hall','dining','kitchen','passage','landing','main','two','bath'):S[r+'.4']=['cedar',None]
S['ext.0']=['sandp','#dcc8a0'];S['ext.1']=['charb','#4a4541'];S['ext.2']=['kawar','#5a6064'];S['ext.3']=['concr','#a39d90'];S['ext.4']=['paint','#4a3123']
[r.append(1) for r in L if r[1] in('no_bul','ky_bul','ky_iro')]   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_kyoto.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
