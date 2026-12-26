"""Furnishes the 2012 house of shipping containers -> site/start_cargo.json (things then settle onto whatever is under them)"""
import json,math,cargo
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H1,H2=cargo.U,cargo.H1,cargo.U+cargo.H2
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
RED,TEA,YEL,BLU,GRN,CRM,CHR='#c8472a','#1f7f86','#e0a52c','#3a5f94','#6f8f48','#ece9e0','#3a3d40'
# ---- stair hall
a('cg_lk1',-.70,-.10,yaw=W,t=YEL);a('rugrg5',-.32,.95,yaw=W);c('cg_cei',-.35,-1.2,H1);c('cg_jr3',-.30,1.35,H1);a('cg_hub',-.94,-1.95,1.6,W,wl=1);a('backpk',-.72,.24,yaw=W)
# ---- living room
s=a('cg_lov',-5.50,1.18,yaw=W,t='#2f4a6d');a('rugdn',-4.05,1.20);t=a('cg_twr',-4.40,1.18);on(t,.12,.43,.08,'cg_lem');on(t,-.18,.43,-.10,'booken');a('cg_arm',-2.52,1.52,yaw=230,t=RED);b=a('cg_cr4',-1.70,2.12,yaw=D);on(b,.15,.765,0,'turnt');on(b,-.36,.765,0,'cg_rob',t=TEA);[on(b,x,y,0,k) for x,y,k in((-.26,.02,'books2'),(.26,.40,'booken'),(.26,.02,'books2'))]
a('cg_tri',-5.60,.44,yaw=50,t=YEL);a('cg_rec',-1.75,.42,yaw=E) if 0 else a('cg_rec',-5.55,2.08,yaw=W);c('cg_whl',-3.9,1.2,H1);a('cg_sun',-2.28 if 0 else -5.42,2.30,1.62,D,wl=2)
# ---- kitchen
a('cg_fri',-5.57,-1.96,t=TEA);a('broom',-5.05,-2.18);b=a('cg_bs2',-4.46,-1.99,t=YEL);on(b,-.12,.91,0,'cg_pou');on(b,.22,.91,.05,'cg_mug',t=RED);b=a('cg_bas',-3.65,-1.99,t=TEA);on(b,-.15,.91,-.05,'toast');on(b,.2,.91,.05,'knifeb') if 0 else None;a('cg_snk',-2.74,-1.99);a('cg_rng',-1.86,-1.97,t=RED);a('cg_hod',-1.86,-2.30,2.10,N,wl=0,t=RED);a('trash',-1.28,-2.08) if 0 else a('binre',-1.27,-2.0) if 0 else None
t=a('cg_din',-3.55,-.47,t='#8fb3b5');[a('cg_cha',-3.55+q*.58,-1.09,yaw=N) for q in(-1,1)];[a('cg_dst',-3.55+q*.62,.30,yaw=D,t=(YEL,RED,GRN)[q+1]) for q in(-1,0,1)];on(t,-.55,.765,.05,'cg_avo');on(t,.12,.765,-.08,'cg_smo');on(t,.58,.765,.06,'cg_tac');c('cg_jar',-3.55,-.47,H1);c('cg_cei',-1.9,-1.1,H1);a('cg_rcd',-5.96,-.30,1.55,W,wl=1) if 0 else None
# ---- workshop
b=a('cg_isl',5.10,-.45,t=CHR);on(b,-.32,.93,0,'cg_can');a('cg_peg',5.10,-.80,1.50,N,wl=0);b=a('cg_tch',1.63,.30,yaw=W,t=RED);on(b,-.2,.93,0,'cg_pou');on(b,.25,.93,0,'cg_mug',t=TEA);a('cg_upr',1.38,.30,1.62,W,wl=1);d=a('cg_dsk',3.35,1.95,yaw=D,t=TEA);on(d,-.52,.76,0,'cg_tbx',t=YEL);on(d,.42,.76,0,'cg_rob',t=RED);on(d,0,.76,.05,'booken');a('cg_bar',3.35,1.36,yaw=N,t=YEL);a('cg_stv',5.42,1.72,yaw=E);a('firwd',4.62,2.05,yaw=D) if 0 else None;a('rugrg',3.35,.62);a('cg_lad',2.98,-.52) if 0 else a('cg_rcd',2.98,-.80,1.45,N,wl=0);c('cg_col',3.1,.8,H1,t=TEA);c('cg_col',4.6,.8,H1,t=YEL);a('cg_skw',5.96,-.45,1.6,E,wl=3,t=GRN) if 0 else None
# ---- laundry, furnace room
a('washer',3.36,-1.96);a('dryer',3.36,-1.96,y=.86);a('cg_van',4.02,-1.98,t=YEL);a('cg_mir',4.02,-2.30,1.62,N,wl=0);a('cg_toi',4.63,-1.92);a('cg_shw',5.46,-1.82,t=TEA);c('cg_cei',4.2,-1.25,H1);a('tp',3.18,-1.10) if 0 else None
a('furn',1.88,-1.88);a('wheat2',2.58,-1.98);a('epanl',2.90,-1.30,1.45,E,wl=3);c('cg_cei',2.15,-1.25,H1)
# ---- upstairs hall and closet
FL[0]=U
b=a('cg_rec',.98,1.62,yaw=D);a('cg_drw',1.26,.0,1.62,E,wl=3) if 0 else a('cg_bik',1.26,-1.05,1.42,E,wl=3,t=RED);a('cg_plk',.52,1.90,1.55,D,wl=2);a('psnake',-.70,.35);c('cg_cei',-.2,-2.25,H2);c('cg_cei',-.35,.8,H2);a('cg_clk',.66,-2.70,1.6,N,wl=0,t=YEL);a('cg_dst',.98,-2.42,t=TEA)
a('cg_lok',1.02,-3.46,yaw=E,t=BLU);a('hamper',.42,-3.84);c('cg_cei',.1,-3.46,H2);a('cg_skw',-.94,-3.46,1.65,W,wl=1,t=RED)
# ---- bedroom over the front door
a('cg_bed',.165,5.08,yaw=E,t='#c8673a');n=a('cg_nst',1.06,3.92,yaw=E);on(n,0,.58,0,'cg_bot',t=YEL);on(n,.02,.08,0,'books2');n=a('cg_tch',-.70,3.45,yaw=W,t=TEA);on(n,.28,.93,0,'cg_tbx',t=RED);on(n,-.25,.93,0,'psucc');a('rugrg2',.18,3.20,yaw=W);a('cg_mir',1.26,2.62,1.52,E,wl=3);a('cg_pil',.10,5.5) if 0 else None;c('cg_btl',.16,3.9,H2) if 0 else c('cg_jr3',.16,3.3,H2);a('cg_pil',.72,2.42,yaw=200) if 0 else a('cg_drt',.88,2.52,t=YEL);on(len(L),0,.54,0,'candle')
# ---- bath
a('cg_tub',.24,-5.56,t='#c4c8ca');a('cg_van',.95,-4.55,yaw=E,t=RED);a('cg_mir',1.26,-4.55,1.58,E,wl=3);a('cg_toi',-.56,-4.98,yaw=W);a('cg_twl',1.10,-5.02,yaw=E);a('bmat',.35,-4.92);c('cg_cei',.2,-5.0,H2)
# ---- bedroom across the deck
a('cg_bd2',-4.86,-2.32,yaw=W,t='#2f4a6d');n=a('cg_nst',-5.72,-1.50,yaw=W);on(n,0,.58,0,'cg_bot',t=TEA);b=a('cg_cr4',-5.785,.05,yaw=W);on(b,-.12,.765,0,'boom');on(b,.40,.765,.02,'psucc');[on(b,x,y,0,k) for x,y,k in((-.26,.02,'books2'),(.26,.40,'booken'),(-.26,.40,'recds'))]
d=a('cg_dsk',-4.86,2.58,yaw=D,t=GRN);on(d,-.55,.76,0,'cg_tbx',t=RED);on(d,.35,.76,0,'booken');on(d,.62,.76,-.1,'pens');a('cg_cha',-4.86,1.95);a('cg_tir',-4.15,-.15);a('cg_dst',-4.20,1.05,t=YEL);a('rugdn2',-4.75,.55,yaw=W);c('cg_whl',-4.86,.2,H2);a('cg_drw',-3.76,-2.15,1.60,E,wl=3);a('cg_sun',-3.76,2.35 if 0 else -.0,1.60,E,wl=3) if 0 else a('cg_hub',-3.76,2.40,1.55,E,wl=3);a('cg_lk1',-5.72,1.55,yaw=W,t=RED)
# ---- roof deck
a('cg_lou',-2.95,.72,yaw=60);a('cg_lou',-1.72,1.35,yaw=205) if 0 else a('cg_lou',-3.02,1.72,yaw=95);a('cg_drt',-2.10,1.25,t=TEA);on(len(L),0,.54,0,'cg_lem');b=a('cg_bxp',-2.35,-1.88,t='#c4c8ca');a('cg_pla',-1.52,1.92);a('cg_str',-3.62,1.05,2.0,W,wl=1) if 0 else a('cg_pgr',-1.08,-.35,1.25,E,wl=3) if 0 else None
# ---- decks and patio
FL[0]=0
a('cg_day',-5.44,3.95,yaw=W,t='#c99a3a');t=a('cg_cof',-3.95,4.05,yaw=W);on(t,0,.42,0,'cg_lem');a('cg_lou',-1.85,3.45,yaw=E);a('cg_lou',-1.85,4.45,yaw=E);a('cg_str',-3.6,2.44,2.42,N,wl=0) if 0 else None
a('cg_pla',1.02,2.90);c('cg_swg',.88,4.55,2.70);a('cg_skb',-.80,4.62 if 0 else 5.42,yaw=W) if 0 else None;a('cg_dst',-.72,2.80,t=YEL)
t=a('cg_drt',.55,-4.4,t=TEA);on(t,0,.54,0,'cg_lem');[a('cg_dst',.55+q*.55,-4.4+.12*q,yaw=E*q,t=(RED,YEL)[q>0]) for q in(-1,1)];a('grill',.62,-2.85,yaw=D) if 0 else a('cg_pgr',.80,-2.44,1.15,D,wl=2) if 0 else a('cg_pla',.95,-2.90)
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in cargo.PLAN['rooms']]
KD={(0,3):'drcn_o',(3,4):'drcn',(3,5):'drcn',(0,11):'drcn',(0,13):'drcn',(1,12):'drglaw_o',(6,7):'drcn_o',(6,8):'drcn_o',(8,9):'drcn_o',(6,14):'drcn_o',(10,14):'drcn_o'}
for A,B,lo,hi,h in cargo.PLAN['doors']:
    if (A,B) not in KD:continue
    k_=KD[A,B]
    if A==6 and B in(7,8):A,B=B,A   # upstairs doors swing into the rooms
    elif (A,B) in((0,3),(8,9),(1,12)):A,B=B,A
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=cargo.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],t={(0,11):RED,(13,0):TEA,(0,13):TEA,(3,4):BLU,(3,5):CHR}.get((A,B),YEL),wl=w,ab=True)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
PL=['plyb',None]
for r in('living','over','main','two'):S[r+'.5']=['strand',None]
for r in('hall','kitchen','work'):S[r+'.5']=['polconc',None]
for r in('dress',):S[r+'.5']=['plyb',None]
for r in('wash','bath','mech'):S[r+'.5']=['chkpl','#aeb2b4']
for r in('porch','deck','roof'):S[r+'.5']=['silverd',None]
S['patio.5']=['concr',None]
P('hall',PL);P('living',PL);P('living',['reclw',None],(1,));P('kitchen',PL);P('work',['strand',None]);P('work',PL,(2,));P('wash',['corrug','#f1efe8']);P('mech',PL);P('over',PL);P('over',['corrug','#d9562f'],(3,));P('main',PL);P('main',['reclw',None],(3,));P('dress',PL);P('bath',['corrug','#f1efe8']);P('bath',PL,(2,));P('two',PL);P('two',['corrug','#e0a52c'],(1,))
for r in('hall','living','kitchen','work','wash','mech','over','main','dress','bath','two'):S[r+'.4']=['paint','#f4f1e8']
S['ext.0']=['corrug','#1f7f86'];S['ext.1']=['corrug','#d9562f'];S['ext.2']=['corrug','#5a5f63'];S['ext.3']=['corrug','#e0a52c'];S['ext.4']=['paint','#33373a']
[r.append(1) for r in L if r[1]=='cg_cei']   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_cargo.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
