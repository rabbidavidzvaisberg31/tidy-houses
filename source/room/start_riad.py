"""Furnishes the 1880s Moroccan courtyard house -> site/start_riad.json (things then settle onto whatever is under them)"""
import json,math,riad
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H1,H2=riad.U,riad.H1,riad.U+riad.H2
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y):return a(id,x,z,y,ab=True)
def round_(cx,cz,r,g,id,ts=(None,)):   # seats in a ring, each facing the middle
    for i,q in enumerate(g):a(id,cx+r*math.sin(q),cz+r*math.cos(q),yaw=math.degrees(q)+180,t=ts[i%len(ts)])
RED,BLU,GRN,SAF,TEA,CRM='#8f3427','#2f4f86','#3f6b4c','#c98f35','#2f6f78','#d8c7a6'
# ---- entry
a('rugrd5',0,5.35,yaw=W);[a('ri_jar',q*1.26,6.98) for q in(-1,1)];a('ri_stl',-1.32,3.95);a('ri_mir',-1.6,6.42,1.62,W,wl=1);a('ri_shl',1.6,6.42,1.65,E,wl=3);a('ri_slp',1.36,6.30,yaw=E);c('ri_lan',0,5.3,H1);a('ri_ja2',1.38,3.9)
# ---- small sitting room
a('ri_cor',-6.6,7.0,yaw=W,t=RED);a('ri_ban',-5.08,7.0,yaw=D,t=RED);a('ri_ban',-6.6,5.48,yaw=W,t=RED);a('rugrd',-4.75,5.35);t=a('ri_tra',-5.05,5.40);on(t,0,.46,0,'ri_tst');a('ri_puf',-3.70,6.05,t=None);a('ri_puf',-4.05,4.45,t='#b5642f');b=a('ri_bks',-3.67,3.36);[on(b,u,y,0,k) for u,y,k in((-.35,.44,'books2'),(.3,.44,'ri_box'),(-.3,.82,'booken'),(.3,.82,'books2'),(.0,1.20,'ri_ja2'),(.3,1.58,'books2'))]
a('ri_flo',-2.05,7.05);a('ri_pan',-1.72,6.55,1.62,E,wl=3);a('ri_sco',-3.2,7.4,1.95,D,wl=2);c('ri_lan',-4.6,5.3,H1);a('ri_ja2',-2.05,3.45)
# ---- study
d=a('ri_des',6.67,5.30,yaw=E);on(d,-.42,.77,.05,'ri_tbl');on(d,.2,.77,.10,'booken');a('ri_cha',6.02,5.30,yaw=W,t=GRN);a('ri_bks',6.20,3.36);b=len(L);[on(b,u,y,0,k) for u,y,k in((-.35,.44,'books2'),(.3,.44,'booken'),(-.3,.82,'booken'),(.3,.82,'globew'),(-.3,1.20,'books2'),(.3,1.20,'booken'),(-.1,1.58,'books2'))]
b=a('ri_bks',2.85,7.18,yaw=D);[on(b,u,y,0,k) for u,y,k in((-.35,.44,'booken'),(.3,.44,'books2'),(-.3,.82,'books2'),(.3,.82,'booken'),(.0,1.20,'books2'),(.1,1.58,'ri_ja2'))]
a('rugsw',4.25,5.35);a('ri_arm',5.75,6.75,yaw=205,t=GRN);a('ri_sid',5.05,6.95);on(len(L),0,.60,0,'ri_cnd');a('ri_bra',3.55,4.05);a('ri_lut',2.15,3.75,yaw=35);a('ri_drm',2.85,3.55);a('ri_pil',3.55,5.75,t=SAF);a('ri_pl2',3.10,6.35,t=RED);a('ri_pn2',1.72,6.6,1.62,W,wl=1);c('ri_lan',4.3,5.3,H1);a('ri_ja2',6.72,7.10)
# ---- stair hall, furnace room, laundry
a('ri_pla',5.0,-.05,1.65,E,wl=3);c('ri_cei',4.54,1.2,H1);c('ri_cei',4.54,-1.7,H1);a('ri_ja2',3.40,2.72)
a('furn',6.42,.48);a('wheat2',5.52,.40);a('epanl',7.0,2.0,1.25,E,wl=3);a('broom',6.4,2.95,yaw=D);a('basket',5.45,2.72);c('ri_cei',6.05,1.7,H1)
a('washer',5.52,-.42,yaw=D);on(len(L),0,.87,0,'deterg');a('dryer',6.20,-.42,yaw=D);on(len(L),0,.87,0,'ri_bsk');a('ri_shl',5.86,-.06,1.75,D,wl=2);a('ri_wsh',6.71,-1.60,yaw=E);a('ri_toi',6.45,-2.71);a('tp',6.0,-2.90);a('hamper',5.42,-2.80);c('ri_cei',6.05,-1.6,H1)
# ---- kitchen
a('ri_fri',2.19,-7.92);b=a('ri_bs1',3.13,-7.98);on(b,0,.88,.02,'ri_spc');b=a('ri_bs2',4.06,-7.98);on(b,.1,.88,0,'ri_bwl');a('ri_bs1',4.99,-7.98);on(len(L),0,.88,0,'toast');r=a('ri_rng',6.08,-7.94);on(r,.30,.91,.05,'ri_taj');a('ri_hod',6.08,-8.3,2.24,N,wl=0);a('ri_upr',3.13,-8.3,1.98,N,wl=0)
a('ri_bs2',6.69,-6.27,yaw=E);on(len(L),0,.88,0,'standm');a('ri_bs1',6.69,-5.33,yaw=E);on(len(L),0,.88,0,'ri_ta2');a('ri_upr',7.0,-4.45,1.98,E,wl=3);a('ri_snk',5.85,-3.43,yaw=D);a('ri_jar',6.70,-4.35)
i=a('ri_isl',4.05,-5.75);on(i,-.38,.90,0,'ri_ta2');on(i,.36,.90,.02,'ri_sug');[c('ri_ln2',4.05+q*.42,-5.75,H1) for q in(-1,1)];c('ri_cei',5.7,-6.5,H1);c('ri_cei',2.7,-4.4,H1);a('ri_pla',3.45,-3.14,1.70,D,wl=2);a('ri_bsk',2.35,-3.55,yaw=D);a('ri_jar',2.05,-4.4)
# ---- long salon
a('ri_cor',-6.6,-7.9,t=BLU);a('ri_ban',-5.08,-7.9,t=BLU);a('ri_ban',-2.84,-7.9,t=BLU);a('ri_ban',-6.6,-6.38,yaw=W,t=BLU);a('ri_bn2',-6.6,-4.50,yaw=W,t=BLU)
a('rugrd4',-4.05,-5.95);t=a('ri_tea',-5.05,-6.55,t=TEA);on(t,0,.40,0,'ri_tst');t=a('ri_tra',-2.85,-6.45);on(t,-.12,.46,0,'ri_sug');on(t,.22,.46,.10,'ri_cnd');a('ri_puf',-4.30,-5.30,t='#8f3427');a('ri_puf',-5.35,-5.35);a('ri_puf',-2.55,-5.40);a('ri_pil',-3.45,-5.15,t=SAF)
f=a('ri_fir',.86,-7.95);[on(f,q*.5,1.30,-.12,'ri_ja2') for q in(-1,1)] if 0 else on(f,0,1.30,-.05,'ri_box');a('ri_arm',-.35,-6.75,yaw=145,t=RED);a('ri_sid',-1.0,-7.0);on(len(L),0,.60,0,'ri_tbl');a('ri_flo',-1.40,-7.98);b=a('ri_bks',1.38,-4.35,yaw=E);[on(b,u,y,0,k) for u,y,k in((-.3,.44,'books2'),(.3,.44,'booken'),(-.3,.82,'ri_box'),(.3,.82,'books2'),(.0,1.20,'ri_ta2'),(-.2,1.58,'ri_ja2'),(.3,1.58,'booken'))]
a('ri_pan',-3.60,-8.3,1.75,N,wl=0);a('ri_pn2',-2.10,-8.3,1.75,N,wl=0);a('ri_wov',-3.62,-3.14,1.70,D,wl=2);c('ri_chd',-4.05,-5.95,H1);c('ri_lan',.1,-5.6,H1);a('ri_flo',-3.0,-3.55)
# ---- dining room
a('rugsw4',-4.98,0,yaw=W);t=a('ri_din',-4.98,0,yaw=W);[a('ri_cha',-4.98+q*.76,z,yaw=W if q<0 else E,t=GRN) for z in(-.60,0,.60) for q in(-1,1)];[a('ri_cha',-4.98,q*1.26,yaw=N if q<0 else D,t=GRN) for q in(-1,1)];on(t,0,.76,0,'ri_cou');on(t,-.55,.76,0,'ri_bwl');on(t,.55,.76,0,'ri_cnd')
a('ri_arc',-6.70,-2.28,yaw=W,t=TEA);b=a('ri_buf',-6.72,1.55,yaw=W);on(b,-.45,.88,0,'ri_ta2');on(b,.40,.88,0,'ri_tst');a('ri_stm',-7.0,1.55,1.70,W,wl=1);a('ri_flo',-3.48,2.66);a('ri_flo',-3.48,-2.66);c('ri_chd',-4.98,0,H1);a('ri_jar',-3.95 if 0 else -6.62,2.72)
# ---- upstairs
FL[0]=U
a('ri_pn2',5.0,.3,1.60,E,wl=3);c('ri_cei',4.54,-.3,H2);c('ri_cei',4.54,2.3,H2)
a('rugrd5',-3.1,-3.80);a('rugrd5',.2,-3.80);a('ri_che',-3.35,-4.22,t=RED);b=a('ri_bks',-1.25,-4.29);[on(b,u,y,0,k) for u,y,k in((-.3,.44,'booken'),(.3,.44,'books2'),(-.3,.82,'books2'),(.3,.82,'booken'),(.0,1.20,'ri_ja2'),(.2,1.58,'books2'))];a('ri_buf',2.55,-4.22,t=GRN);on(len(L),0,.88,0,'ri_tbl');a('ri_pf2',0,-3.46);a('ri_flo',-6.62,-3.85) if 0 else a('ri_jar',-6.62,-4.12)
a('ri_wov',-3.35,-4.5,1.72,N,wl=0);a('ri_stm',2.55,-4.5,1.70,N,wl=0);[c('ri_ln2',x,-3.80,H2) for x in(-4.9,-1.2,2.3)];a('ri_jar',6.55,-4.05)
b=a('ri_bed',-4.40,-7.26,t=RED);[a('ri_nst',-4.40+q*1.18,-8.07) for q in(-1,1)];[on(len(L)-j,0,.62,.02,'ri_tbl') for j in(0,2)];a('rugrd',-4.40,-6.35);a('ri_drs',-2.28,-7.10,yaw=E);on(len(L),.35,.84,.08,'perfum');a('ri_bn2',-6.58,-5.42,yaw=W,t=SAF);a('ri_che',-3.05,-4.91,yaw=D,t=TEA);a('ri_slp',-3.25,-6.55,yaw=-20,t='#7a2f3a');c('ri_lan',-4.4,-5.95,H2);a('ri_sco',-2.0,-6.25,1.75,E,wl=3) if 0 else None;a('ri_pla',-3.05,-4.62,1.65,D,wl=2)
a('ri_arc',-1.04,-8.0);a('rackd',-.46,-6.60,yaw=E);a('ri_drs',-1.60,-7.0,yaw=W) if 0 else None;a('hatbx',-.50,-5.65);a('ri_mir',-1.04,-4.62,1.35,D,wl=2);a('ri_puf',-.62,-5.05,t='#b5642f');c('ri_cei',-1.04,-6.4,H2);a('ri_shl',-1.88,-7.05,1.60,W,wl=1);a('ri_bsk',-1.60,-7.05,yaw=W)
a('ri_tub',1.06,-7.86);a('ri_wsh',1.90,-6.10,yaw=E);a('ri_mir',2.2,-6.10,1.86,E,wl=3);a('ri_toi',.24,-6.35,yaw=W);a('tp',.05,-5.85);a('ri_stn',.27,-7.10,yaw=W);a('bmat',1.10,-7.10);a('towbar',-.08,-5.20,1.30,W,wl=1);c('ri_ln2',1.06,-6.46,H2);a('ri_jar',1.88,-5.05)
a('ri_day',2.83,-6.95,yaw=W,t=BLU);a('ri_bd2',5.55,-7.26,t=BLU);a('ri_nst',6.42,-8.07);on(len(L),0,.62,0,'ri_tbl');a('rugsw',4.75,-6.35,yaw=W);a('ri_drs',6.72,-5.22,yaw=E);b=a('ri_bks',3.25,-4.83,yaw=D);[on(b,u,y,0,k) for u,y,k in((-.3,.44,'ri_drm'),(.3,.44,'books2'),(-.3,.82,'bear'),(.3,.82,'booken'),(.0,1.20,'books2'),(.2,1.58,'ri_ja2'))];a('ri_pil',4.05,-6.15,t=SAF);a('ri_pl2',4.45,-6.75,t=RED);a('ri_puf',5.85,-5.55);c('ri_lan',4.7,-6.2,H2)
a('ri_bed',-5.96,1.95,yaw=W,t=TEA);a('ri_nst',-6.77,.62,yaw=W);on(len(L),0,.62,0,'ri_tbl');a('rugsw',-4.95,.75,yaw=W);a('ri_arc',-6.70,-1.62,yaw=W,t='#8f3427');d=a('ri_des',-3.84,2.69,yaw=D);on(d,.38,.77,.05,'ri_cnd');on(d,-.2,.77,.08,'booken');a('ri_cha',-3.84,2.12,t=TEA);a('ri_arm',-3.70,-2.35,yaw=-50,t=TEA);a('ri_tr2',-4.45,-2.0);on(len(L),0,.52,0,'candle');a('ri_wov',-4.0,-3.02,1.75,N,wl=0);c('ri_lan',-4.9,0,H2)
a('ri_shw',6.48,-2.53);a('ri_wsh',6.71,-.02,yaw=E);a('ri_mir',5.12,-.02,1.55,W,wl=1);a('ri_toi',5.60,2.71,yaw=D);a('tp',5.25,2.35);a('ri_stn',5.32,1.15,yaw=W);a('bmat',6.0,-1.75);a('towbar',7.0,1.55,1.30,E,wl=3);a('hamper',6.62,2.72,yaw=D);c('ri_cei',6.06,.2,H2)
# ---- terrace on the roof
a('rugsw4',-4.35,5.35);a('ri_awn',-4.35,5.35,t=None);t=a('ri_tra',-4.35,5.35);on(t,0,.46,0,'ri_tst');round_(-4.35,5.35,.93,(.75,2.35,3.95,5.5),'ri_pil',(RED,SAF,BLU,GRN));a('ri_ban',.10,6.98,yaw=D,t=SAF);a('ri_ban',2.36,6.98,yaw=D,t=SAF);a('ri_tea',1.23,5.98,t=TEA);on(len(L),0,.40,0,'ri_sug');a('ri_bra',2.45,5.75)
t=a('ri_btb',5.55,5.85);on(t,0,.75,0,'ri_cnd');a('ri_bch',4.92,5.85,yaw=W);a('ri_bch',6.18,5.85,yaw=E);a('ri_olv',-6.45,3.75);a('ri_org',-6.40,6.80);a('ri_org',6.40,3.80);a('ri_olv',6.42,6.85);a('ri_flo',3.75,3.55);a('ri_flo',-1.15,6.95);a('ri_flo',5.35,3.50) if 0 else None;a('ri_jar',.2,3.55);a('ri_ja2',.72,3.45)
# ---- the court and the front step
FL[0]=0
a('ri_org',-2.42,-2.42);a('ri_org',2.33,2.33,yaw=50);a('ri_olv',-2.42,2.42);t=a('ri_btb',2.12,-2.05);on(t,0,.75,0,'ri_tst');a('ri_bch',1.52,-2.42,yaw=60);a('ri_bch',2.62,-1.45,yaw=-160);[a('ri_flo',q*1.50,2.72) for q in(-1,1)];a('ri_jar',-2.66,-1.32);a('ri_ja2',-2.76,1.32) if 0 else a('ri_jar',-2.66,1.32)
[a('ri_jar',q*1.36,7.90) for q in(-1,1)]
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in riad.PLAN['rooms']]
KD={(0,17):'drriaq_o',(0,19):'drriaw',(2,3):'drria_o',(3,4):'drria',(3,5):'drria',(3,6):'drria_o',(6,7):'drriaw_o',(7,17):'drriaq_o',(8,17):'drriaw_o',(9,16):'drria',(9,18):'drria',(10,11):'drria_o',(11,12):'drria_o',(10,13):'drria',(10,14):'drria_o',(10,15):'drria_o'}
for A,B,lo,hi,h in riad.PLAN['doors']:
    if (A,B) not in KD:continue
    k_=KD[A,B]
    if A in(3,9,10) and B<17:A,B=B,A   # hall doors swing into the rooms
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=riad.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
T=lambda c:['tadel',c]
for r in('sitting','study','dining','kitchen','gallery','landing','main','closet','two','guest','terrace','laundry'):S[r+'.5']=['bejmt',None]
for r in('entry','salon','court'):S[r+'.5']=['zelst',None]
S['hall.5']=['zeldi','#3f6f5a'];S['bath.5']=['zeldi','#2f5f7a'];S['shower.5']=['zeldi','#3f6f5a'];S['stoop.5']=['zeldi','#8a4a34'];S['mech.5']=['concr',None]
P('entry',T('#f7e3bd'));P('sitting',T('#d9a083'));P('study',T('#a9b8a4'));P('hall',T('#e8dcc6'));P('mech','#e4e0d4');P('laundry',['majol','#e4ecd8']);P('kitchen',T('#e6cfa8'));P('salon',['carvp','#fbe6c0']);P('dining',T('#c2714b'));P('landing',T('#e8dcc6'));P('gallery',T('#e8dcc6'));P('main',['carvp','#dcb9a0']);P('closet',T('#e8dcc6'));P('bath',T('#7fa0a6'));P('two',T('#d8b878'));P('guest',T('#a9b8a4'));P('shower',['majol','#dfe8e4'])
S['ext.0']=T('#b9654a');S['ext.1']=T('#fcecc9');S['ext.2']=['rtile','#3f7a5c'];S['ext.3']=['zelst',None];S['ext.4']=['paint','#2f5a4a']
[r.append(1) for r in L if r[1]=='ri_cei']   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_riad.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
