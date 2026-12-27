"""Furnishes the storybook castle of 1886 -> site/start_castle.json (things then settle onto whatever is under them)"""
import json,castle
import math
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H0,H2=castle.U,castle.H0,castle.H2
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
RED,BLU,GRN,GLD,VIO,CRM='#7a2430','#2a437e','#2c5a47','#a6752e','#5b3a66','#d9c9a4'
SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))};CX,CT=castle.CX,castle.CT
def r(id,ang,y=None,t=None,in_=0,R=castle.RI-.015):   # against the round wall, facing the middle of the room; ang: from +x towards +z. y: hung on it at that height
    w,_,d=SZ[id];g=math.radians(ang);q=math.sqrt(R*R-w*w/4)-(d/2+.025 if y is None else .004)-in_;return a(id,CX+q*math.cos(g),CT+q*math.sin(g),y or 0,math.degrees(math.atan2(-math.cos(g),-math.sin(g))),t,wl=-1 if y is None else (0 if math.sin(g)<-.71 else 2 if math.sin(g)>.71 else 1 if math.cos(g)<0 else 3))
# ---- great hall
a('cs_fir',.30,-.10);a('rugcs4',.0,2.15);a('cs_sof',.30,2.42,yaw=D,t=RED);a('cs_arm',-1.12,1.05,yaw=60,t=BLU);a('cs_arm',1.70,1.05,yaw=-60,t=BLU);t=a('cs_cof',.30,1.36);on(t,-.30,.45,0,'cs_plt');on(t,.32,.45,0,'cs_hrg')
a('cs_amr',-1.27,-.28,t=RED);a('cs_amr',1.80,-.28,t=BLU);b=a('cs_sid',-3.30,.95);on(b,0,.58,0,'cs_dra');a('cs_clk',-3.6,.30,1.75,W,wl=1);a('cs_tor',3.30,1.10);a('cs_bnc',-3.36,3.78,yaw=W,t=RED);a('cs_crs',-3.6,3.76,1.72,W,wl=1)
b=a('cs_che',3.27,4.02,yaw=E);on(b,0,.62,0,'cs_key') if 0 else None;a('cs_mir',3.6,4.02,1.75,E,wl=3);a('cs_tdr',3.6,1.22,3.55,E,wl=3);a('cs_ban',3.6,3.10,3.75,E,wl=3,t=GRN);a('cs_ban',3.6,-.13,3.75,E,wl=3,t=BLU);a('cs_ban',-3.6,-.10,3.75,W,wl=1,t=RED);a('cs_ban',-3.6,3.75,3.75,W,wl=1,t=BLU)
for x in(-1.75,1.75):a('cs_sco',x,4.60,1.95,D,wl=2)
c('cs_chd',0,1.2,H0-.12);c('cs_chd',0,3.1,H0-.12)
# ---- library
[a('cs_bks',x,-.39) for x in(-6.92,-5.66,-4.40)];k=a('cs_dsk',-7.25,1.97,yaw=W);on(k,.42,.76,.10,'cs_tbl');on(k,-.30,.76,.12,'cs_hrg');on(k,.0,.76,.14,'noteb');a('cs_din',-6.52,1.97,yaw=E,t=GRN);a('cs_map',-7.6,1.97,1.86,W,wl=1);a('rugdg4',-5.35,2.60,yaw=W);a('cs_arm',-6.55,3.92,yaw=140,t=RED);a('cs_arm',-4.42,3.98,yaw=-140,t=RED);b=a('cs_sid',-5.50,4.20);on(b,0,.58,0,'globew');a('cs_ott',-5.45,3.18,t=BLU);a('cs_scr',-7.32,.62)
a('cs_ban',-3.72,.60,1.75,E,wl=3,t=GRN);a('cs_crs',-3.72,3.72,1.70,E,wl=3) if 0 else a('cs_clk',-3.72,3.55,1.72,E,wl=3);c('cs_lan',-5.60,2.0,H2);a('cs_lut',-4.02,1.05,yaw=E)
# ---- round-table room
a('rugcs2',5.75,2.10) if 0 else a('rugrm',5.75,2.10,t='#8a5a3a') if 0 else a('rugcs4',5.70,2.45,yaw=15);t=a('cs_rnd',5.75,2.10);[a('cs_din',5.75+1.13*math.sin(math.radians(q)),2.10+1.13*math.cos(math.radians(q)),yaw=q+180,t=(BLU,RED)[i%2]) for i,q in enumerate((30,90,150,210,330))];on(t,0,.756,.05,'cs_pie');on(t,.50,.756,.10,'cs_gob');on(t,-.50,.756,-.12,'cs_gob');on(t,-.42,.756,.36,'cs_plt',30)
b=r('cs_cup',300);on(b,-.45,.97,.02,'cs_plt');on(b,.45,.97,.0,'cs_tbl');on(b,.0,.97,.02,'cs_trs');r('cs_ban',236,1.80,t=RED);r('radc',236,t='#2b2c2e');c('cs_lan',5.75,2.10,H2);r('cs_crs',143,1.72);r('cs_sco',207,1.8);r('cs_sid',143);on(len(L),0,.58,0,'cs_hrg')
# ---- stair hall
a('cs_tor',3.32,-3.95);a('cs_ban',3.60,-3.35,1.72,E,wl=3,t=BLU);a('cs_lil',3.05 if 0 else 3.02,-5.28) if 0 else None;c('cs_cei',2.80,-3.10,H2);a('rugcs1',2.80,-2.35,yaw=W);b=a('cs_stl',3.32,-2.98)
# ---- kitchen
a('cs_bas',-3.29,-5.47);a('cs_snk',-2.52,-5.47);b=a('cs_bs2',-1.75,-5.47);on(b,0,.91,-.02,'bread');b=a('cs_bas',-3.27,-4.55,yaw=W);on(b,.02,.91,.0,'cs_plt');b=a('cs_bs2',-3.27,-3.94,yaw=W);on(b,0,.91,.0,'toast');a('cs_upr',-3.60,-4.25,1.78,W,wl=1);a('cs_frg',.52,-5.34,yaw=E);a('cs_rng',.55,-4.15,yaw=E,t=BLU);b=a('cs_bas',.57,-3.22,yaw=E);on(b,0,.91,0,'cs_pie');a('cs_upr',.90,-3.05,1.78,E,wl=3)
t=a('cs_lng',-1.30,-3.10,yaw=W);[a('cs_stl',x,z) for x in(-1.98,-.62) for z in(-3.72,-2.55)];on(t,.55,.76,.0,'cs_gob');on(t,-.55,.76,.05,'gr_app');on(t,0,.76,-.05,'cs_plt');c('cs_lan',-1.30,-3.88,H2);c('cs_lan',-1.30,-2.62,H2);a('cs_cup' if 0 else 'cs_sid',.55,-1.10);a('cs_clk',.90,-1.9,1.70,E,wl=3)
# ---- pantry, boiler room, laundry, bathroom
a('pshelf',-4.66,-1.02,yaw=D);a('pshelf',-5.38,-2.35,yaw=W);b=a('cs_bas',-4.65,-5.47);on(b,0,.91,0,'cs_plt');a('gr_bas',-5.35,-5.45) if 0 else None;c('cs_cei',-4.66,-3.40,H2);a('cs_stl',-4.05,-4.75);[a(i,x,z,y,yw) for i,x,z,y,yw in(('jars',-5.02,-1.02,.92,D),('gr_bas',-4.35,-1.02,.92,D),('cbinl',-4.95,-1.02,.52,D),('cbinl',-4.38,-1.02,.52,D),('jars',-5.38,-2.62,.92,W),('pcrate',-5.38,-2.05,.13,W),('pcrate',-5.38,-2.62,.13,W))]
a('boilr',-7.04,-5.38);a('wheat2',-7.25,-1.10,yaw=D);a('epanl',-5.72,-2.45,1.45,E,wl=3);a('cs_che',-7.28,-2.35,yaw=W) if 0 else a('firwd',-7.25,-2.40,yaw=W);c('cs_cei',-6.66,-3.40,H2)
a('washer',6.62,-3.66,yaw=D);a('dryer',5.98,-3.66,yaw=D);a('hamper',5.30,-3.60,yaw=D);on(len(L)-2,0,.86,0,'deterg');a('cs_snk',5.30,-5.47);a('cs_bas',6.10,-5.47);a('cs_upr',4.45 if 0 else 6.10,-5.80,1.80,N,wl=0);c('cs_cei',5.30,-4.55,H2)
a('cs_toi',4.55,-2.86);a('cs_van',5.0,-.21,yaw=D);a('cs_mir',5.0,.08,1.78,D,wl=2);a('ri_shw',6.45,-2.66);c('cs_cei',5.35,-1.45,H2);a('rugcs1',5.10,-1.35)
FL[0]=U
# ---- gallery over the hall
a('cs_bnc',3.36,-3.85,yaw=E,t=BLU);a('cs_crs',3.60,-3.85,1.70,E,wl=3);c('cs_cei',2.80,-3.10,H0);a('cs_tor',3.30,-1.10)
# ---- star bedroom
a('cs_bed',-1.35,-1.87,yaw=D,t=BLU);a('rugcs2',-1.35,-3.75,yaw=0);n=a('cs_nst',-2.62,-.95,yaw=D);on(n,0,.63,0,'cs_tbl');n=a('cs_nst',-.08,-.95,yaw=D);on(n,0,.63,0,'cs_tbl');a('cs_vnt',.60,-3.05,yaw=E);a('cs_ott',-.12,-3.05,t=RED);b=a('cs_drs',-3.34,-4.42,yaw=W);on(b,.42,.91,.04,'cs_crw',t=RED);on(b,-.42,.91,0,'cs_trs');a('cs_mir',-3.60,-4.42,1.66,W,wl=1);a('cs_arm',-1.42,-5.35,t=RED);c('cs_lan',-1.35,-3.88,H0);a('cs_ban',.90,-1.55,1.75,E,wl=3,t=RED);a('cs_che',-2.62 if 0 else -1.35,-3.45) if 0 else None
# ---- dressing room and castle bath
a('cs_war',-5.26,-3.35,yaw=W);a('cs_war',-4.06,-4.10,yaw=E);b=a('cs_drs',-5.34,-1.72,yaw=W);on(b,0,.91,0,'cs_dra');a('cs_mir',-3.72,-1.45,1.45,E,wl=3);c('cs_cei',-4.66,-3.70,H0);a('rugcs1',-4.66,-2.35,yaw=W)
a('cs_tub',-6.66,-1.20,yaw=D);a('cs_van',-7.31,-2.62,yaw=W);a('cs_mir',-7.60,-2.62,1.80,W,wl=1);a('cs_toi',-6.95,-5.49);c('cs_cei',-6.66,-3.70,H0);a('rugcs1',-6.45,-3.75,yaw=W)
# ---- music gallery
a('rugcs4',5.45,-3.35,yaw=W);a('cs_hrp',6.35,-4.95,yaw=-35);a('cs_lut',4.15,-5.35,yaw=30);a('cs_stl',5.75,-4.35);a('no_mus',5.35,-5.05,yaw=30);a('cs_tap',3.72,-3.95,1.62,W,wl=1);a('cs_bnc',6.74,-3.45,yaw=E,t=RED);a('cs_arm',4.25,-3.55,yaw=90,t=BLU) if 0 else a('cs_sof',4.65 if 0 else 4.14,-.98,yaw=W,t=GRN) if 0 else a('cs_lov',6.20,-.35,yaw=D,t=GRN) if 0 else a('cs_arm',4.55,-3.10,yaw=130,t=GRN);a('cs_arm',4.50,-4.35,yaw=75,t=GRN);a('cs_lov',4.14,-.66,yaw=W,t=GRN);a('cs_tor',6.62,-5.48);c('cs_lan',5.40,-2.85,H0);c('cs_cei',5.40,-.65 if 0 else -4.05,H0) if 0 else None;b=a('cs_sid',6.65,-.25);on(b,0,.58,0,'cs_gob');a('cs_ott',5.35,-.70,t=RED);a('cs_amr',6.62 if 0 else 3.99,-1.30 if 0 else -5.0,yaw=90) if 0 else None
# ---- tower bedroom
r('cs_tow',205);r('cs_toy',345);r('cs_map',145,1.58);r('radc',145,t='#2b2c2e');r('cs_bks',300);r('cs_ban',238,1.72,t=BLU);a('rugdg2',7.0,1.75,yaw=20);c('cs_lan',5.95,2.30,H0);r('cs_ott',12,t=GRN,in_=.05)
# ---- lookout room
FL[0]=2*U
a('rugcs2',5.65,2.10,yaw=45);r('cs_thr',225,t=RED);b=r('cs_sid',246);on(b,0,.58,0,'cs_crw',t=BLU);r('th_tel',118,in_=.12);r('cs_arm',143,t=BLU,in_=.05);b=r('cs_dsk',300);on(b,.0,.76,.10,'cs_hrg');on(b,.42,.76,.10,'cs_tbl');r('cs_stl',300,in_=.80);r('radc',22,t='#2b2c2e');r('cs_scr',203);a('cs_ott',4.75,2.70,t=GRN);c('cs_lan',5.75,2.25,2*U+2.6)
# ---- terrace on the roof
FL[0]=U
a('cs_top',-7.05,4.05);a('cs_top',-4.15,4.05);a('cs_lil',-6.85,-.02);t=a('cs_sid',-5.55,2.15);on(t,0,.58,0,'cs_gob');a('cs_stl',-6.20,2.15);a('cs_stl',-4.95,2.45);a('th_tel',-5.65,3.45);a('cs_flg',-7.05,1.70) if 0 else None
FL[0]=0
# ---- court
a('cs_lng',-2.05 if 0 else -2.20,-7.25,yaw=W) if 0 else a('cs_rnd',-2.28,-7.25);[a('cs_stl',-2.28+1.12*math.sin(q),-7.25+1.12*math.cos(q)) for q in(-.2,3.1)] if 0 else [a('cs_stl',x,z) for x,z in((-2.28,-6.12),(-1.15,-6.75))];a('cs_top',.30,-8.0)
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in castle.PLAN['rooms']];OK_='#d2a57a';DK='#8a6248'
KD={(0,16):('drcasq' if 0 else 'drcas',DK),(4,18):('drcas',BLU),(11,17):('drcsg',BLU),(0,4):('drcas',OK_),(4,5):('drcas',OK_),(5,6):('drcas',OK_),(3,7):('drcas',OK_),(3,8):('drcas',OK_),(9,10):('drcas',BLU),(9,13):('drcsg',RED),(10,11):('drcas',BLU),(11,12):('drcas',BLU),(13,14):('drcas',RED)}
W9={(0,16):'w'}
for A,B,lo,hi,h in castle.PLAN['doors']:
    if (A,B) not in KD:continue
    k_,q_=KD[A,B];k_+=W9.get((A,B),'');x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=castle.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True,t=q_)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for q in castle.PLAN['rooms'][:16]:S[q[0]+'.4']=['paint','#efe6d0']
S['main.4']=S['two.4']=S['top.4']=['starc',None]
S['hall.5']=S['stair.5']=['enctl',None];S['kitchen.5']=S['pantry.5']=['terra',None];S['bath.5']=S['bathu.5']=['enctl','#c8cfe0'];S['laundry.5']=['terra',None];S['mech.5']=['bluest',None];S['library.5']=S['dining.5']=['oak',None];S['landing.5']=S['main.5']=S['dress.5']=S['gallery.5']=S['two.5']=S['top.5']=['widep',None]
P('hall',['blokp',None]);P('stair',['blokp',None]);P('landing',['blokp',None]);P('library',['lozcs','#a8c8a0']);P('dining',['lozcs',None]);P('kitchen','#ecdcb4');P('pantry','#ecdcb4');P('mech','#e4ddd0');P('laundry','#cfdcd6');P('bath',['swanp',None]);P('bathu',['swanp',None]);P('main',['starc',None],(0,2));P('main','#e8dcc0',(1,3));P('dress',['blokp','#d3dcec']);P('gallery','#a9402f' if 0 else '#c9a24e');P('two',['blokp','#cfe0d2']);P('top',['blokp',None])
S['porch.5']=S['terrace.5']=S['court.5']=['bluest',None]
S['ext.0']=['rubst',None];S['ext.1']=['rubst','#e8d6bc'];S['ext.2']=['rslate','#6d7a94'];S['ext.3']=['rubst','#b9bcc0'];S['ext.4']=['paint','#cfc4ad']
[r.append(1) for r in L if r[1] in('cs_cei','cs_lan','cs_chd','cs_sco','cs_tor','cs_tbl','cs_fir')]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_castle.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
