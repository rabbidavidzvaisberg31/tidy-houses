"""Furnishes the lighthouse keeper's house of 1874 -> site/start_lhouse.json (things then settle onto whatever is under them)"""
import json,lhouse
import math
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,T2,T3,T4=2.9,5.75,8.6,11.4;H0,HU,HT,H2,H3=2.75,U+2.6,U+2.7,T2+2.7,T3+2.65
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
WH,BL,NV,RD,GR,YE='#e9ebe6','#5f7f96','#2f4566','#a5392f','#7f9c8c','#d9b45a';FN,FB,FR,FY,FG='#f1eee4','#4a6584','#a5433a','#c8a552','#6f8f86'
SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))};CX,CT=lhouse.CX,lhouse.CT
def r(id,ang,y=None,t=None,in_=0,R=2.205):   # against the round wall, facing the middle of the room; ang: from +x towards +z. y: hung on it at that height
    w,_,d=SZ[id];g=math.radians(ang);q=math.sqrt(R*R-w*w/4)-(d/2+.025 if y is None else .004)-in_;return a(id,CX+q*math.cos(g),CT+q*math.sin(g),y or 0,math.degrees(math.atan2(-math.cos(g),-math.sin(g))),t,wl=-1 if y is None else (0 if math.sin(g)<-.71 else 2 if math.sin(g)>.71 else 1 if math.cos(g)<0 else 3))
# ---- entry
b=a('lh_che',-2.74,2.62,yaw=W,t=NV);a('lh_peg',-3.0,2.62,1.72,W,wl=1,t=WH);a('lh_por',-1.52,.55,1.65,E,wl=3);a('ruglr1',-2.03,2.45,yaw=W);c('lh_lan',-2.26,1.75,H0);a('lh_rng',-1.52,3.42,1.65,E,wl=3)
# ---- parlor
a('ruglc',.90,2.10);a('lh_sof',.90,3.45,yaw=D,t=FN);t=a('lh_cof',.90,2.32);on(t,-.25,.43,0,'lh_bot');on(t,.28,.43,0,'lh_shl');a('lh_arm',2.60,2.80,yaw=E,t=FB);a('lh_stv',2.72,1.38)
b=a('lh_bks',-.62,-.09,t=NV);a('lh_rok',-.88,.92,yaw=75);t=a('lh_sid',-.62,3.50);on(t,0,.56,0,'lh_tbl');a('lh_flr',2.72,3.52) if 0 else None;a('lh_whl',2.10,-.30,1.72,N,wl=0);a('lh_shp',3.12,2.95,1.68,E,wl=3);a('lh_clk',.85,3.90,1.80,D,wl=2);c('lh_chd',.90,2.05,H0)
# ---- foot of the tower
r('lh_set',45,t=BL);r('lh_buo',45,1.95);r('lh_bks',134,t=NV);r('lh_crt',232);r('lh_bel',208,1.75);r('lh_rng',236,1.65);t=r('lh_sid',92);on(t,0,.56,0,'lh_oil',30);r('lh_rop',254);r('radc',208);a('rugrb',4.75,1.05);c('lh_lan',4.75,1.0,H0)
# ---- keeper's office
b=a('lh_dsk',-3.45,2.60,yaw=E);on(b,-.30,1.24,-.14,'lh_bot') if 0 else None;a('lh_cap',-4.12,2.60,yaw=W);a('lh_bks',-5.99,.42,yaw=W,t=GR);a('lh_arm',-5.52,3.20,yaw=135,t=FR);a('globe',-3.42,.12);a('lh_sea',-6.2,3.16,1.70,W,wl=1);a('lh_map',-3.88,-.30,1.65,N,wl=0);a('lh_clk',-3.12,2.60,1.80,E,wl=3);a('ruglr2',-4.70,1.70);c('lh_lan',-4.66,1.80,H0);a('lh_flr',-3.62,3.52,yaw=200)
# ---- kitchen
b=a('lh_bas',-1.08,-4.07,t=BL);on(b,0,.91,-.05,'bread');a('lh_snk',-.31,-4.07,t=BL);b=a('lh_bs2',.46,-4.07,t=BL);on(b,0,.91,0,'lh_shl');b=a('lh_rge',-1.02,-2.80,yaw=W,t='#3f5f86');on(b,.30,.89,.15,'lh_chw',90);b=a('lh_bas',-1.07,-1.92,yaw=W,t=BL);on(b,0,.91,0,'towel');a('lh_upr',-1.40,-1.80,1.78,W,wl=1,t=WH);a('lh_frg',-1.02,-.92,yaw=W,t=WH)
a('lh_dre',2.86,-1.45,yaw=E,t=WH);t=a('lh_rnd',1.12,-2.42,t=WH);on(t,0,.74,0,'lh_pie');[a('lh_din',1.12+x,-2.42+z,yaw=y,t=q) for x,z,y,q in((-.70,0,W,RD),(.70,0,E,RD),(0,-.70,N,NV),(0,.70,D,NV))];a('lh_wha',2.45,-.42,1.72,D,wl=2);c('lh_lan',1.12,-2.42,H0);a('lh_stl',2.80,-3.95,t=YE)
# ---- washroom and laundry
a('washer',-3.56,-4.05);b=a('dryer',-2.94,-4.05);on(b,0,.86,0,'deterg');a('lh_snk',-2.04,-4.07,t=WH);a('lh_toi',-3.57,-2.30,yaw=W,t=WH);a('lh_van',-3.64,-1.22,yaw=W,t=NV);a('lh_por',-3.90,-1.22,1.68,W,wl=1);a('hamper',-1.76,-3.05,yaw=E);a('ruglr1',-2.62,-2.0,yaw=W);c('lh_cei',-2.7,-2.4,H0)
# ---- boiler room
a('boilr',-5.56,-4.02);a('wheat2',-4.38,-4.10);a('epanl',-6.2,-1.35,1.50,W,wl=1);a('firwd',-4.28,-2.25,yaw=E);a('broom',-4.36,-.55,yaw=D);a('lh_oil',-5.95,-3.10,yaw=60);c('lh_cei',-5.1,-2.3,H0)
FL[0]=U
# ---- tower landing
r('lh_bks',137,t=WH);r('lh_win',42,t=RD,in_=.12);t=r('lh_sid',63);on(t,0,.56,0,'lh_tbl');r('lh_tel',12,in_=.10);r('lh_por',228,1.62);r('radc',228);r('lh_knt',42,1.75);a('rugrb',4.75,1.05);c('lh_lan',4.75,1.0,HT)
# ---- upstairs hall
n=a('lh_nst',-5.99,.14,yaw=W);on(n,0,.60,0,'lh_tbl');a('ruglc5',-1.6,.14);a('ruglc5',1.35,.14);a('lh_buo',-.62,-.50,1.62,N,wl=0);a('lh_rng',-1.35,.78,1.62,D,wl=2);a('lh_knt',-3.25,-.50,1.62,N,wl=0);a('lh_whl',2.10,-.50,1.62,N,wl=0);[c('lh_cei',x,.14,HU) for x in(-4.6,-1.2,2.0)]
# ---- main bedroom
a('ruglr4',.80,-2.75);a('lh_bed',.80,-3.30,t=WH);n=a('lh_nst',-.34,-4.18);on(n,0,.60,0,'lh_tbl');n=a('lh_nst',1.94,-4.18);on(n,0,.60,0,'lh_tbl');a('lh_che',.80,-1.90,t=BL);b=a('lh_drw',2.86,-1.45,yaw=E);on(b,.22,.92,0,'lh_gul',20);on(b,-.25,.92,0,'lh_shl');a('lh_por',3.12,-1.45,1.58,E,wl=3)
a('lh_arm',-.95,-1.18,yaw=W,t=FB);a('lh_shp',-1.40,-1.22,1.62,W,wl=1);a('lh_sng' if 0 else 'lh_win',-.99,-3.55,yaw=60,t=NV);c('lh_lan',.80,-2.3,HU)
# ---- closet
a('lh_war',-2.26,-4.06,t=WH);a('lh_peg',-3.0,-2.95,1.62,W,wl=1,t=BL);a('lh_che',-2.73,-1.75,yaw=W,t=GR);a('hatbx',-2.72,-2.95);c('lh_cei',-2.26,-2.4,HU)
# ---- upstairs bathroom
a('lh_tub',-5.79,-2.45,yaw=W,t=NV);a('lh_toi',-3.62,-4.07,t=NV);a('lh_van',-3.39,-2.55,yaw=E,t=NV);a('lh_por',-3.12,-2.55,1.62,E,wl=3);b=a('lh_stl',-5.80,-3.85,t=WH);on(b,0,.465,0,'towel');a('lh_wpr',-5.45,-.62,1.60,D,wl=2);a('ruglr1',-4.65,-2.45,yaw=W);c('lh_cei',-4.6,-2.4,HU);a('lh_peg',-3.12,-1.30,1.62,E,wl=3,t=WH) if 0 else None
# ---- bunk room
a('lh_bnk',-.81,2.40,yaw=W,t=BL);a('lh_sng',2.58,1.93,t=RD);t=a('lh_sid',1.78,1.18);on(t,0,.56,0,'lh_tbl');a('lh_che',1.80,3.60,yaw=D,t=YE);a('ruglr2',1.10,2.45,yaw=W);a('lh_rng',3.12,2.0,1.62,E,wl=3);a('lh_bel' if 0 else 'lh_wha',2.28,.90,1.72,N,wl=0);c('lh_lan',1.0,2.4,HU);a('lh_ott',.62,3.15,t=FY)
# ---- model boat workroom
b=a('lh_wrk',-3.48,3.50,yaw=D);a('lh_his',-3.48,2.80,t=RD);b=a('lh_drw',-5.93,1.42,yaw=W);on(b,0,.92,0,'lh_shi');a('lh_bks',-1.73,1.45,yaw=E,t=RD);a('lh_wpr',-1.52,2.70,1.60,E,wl=3);a('ruglr2',-4.55,2.30);a('lh_win',-2.25,2.75,yaw=-60,t=BL);a('lh_knt',-5.25,.90,1.60,N,wl=0);c('lh_lan',-3.86,2.3,HU);b=a('lh_nst',-5.96,3.55,yaw=W);on(b,0,.60,0,'lh_bot')
FL[0]=T2
# ---- chart room
b=r('lh_cht',90,t=NV);a('lh_his',5.45,1.18,t=NV);r('lh_bks',132,t=NV);r('globe',157);b=r('lh_drw',184,t=None);on(b,-.22,.92,0,'lh_sex');on(b,.24,.92,.05,'lh_spy',15);r('lh_bar',184,1.72);r('lh_por',228,1.60);r('radc',226);r('lh_arm',40,t=FG,in_=.06);r('lh_rng',40,1.72);a('rugrm',4.85,.55,t='#5f7f96') if 0 else a('ruglr1',5.0,.62,yaw=30);c('lh_lan',4.75,.95,H2)
FL[0]=T3
# ---- watch room
t=a('lh_rnd',5.72,1.22,t=WH);on(t,-.05,.74,.05,'lh_log');on(t,.30,.74,-.25,'lh_tbl');a('lh_cap',5.72,1.86,yaw=D);b=r('lh_che',135,t=RD);on(b,0,.46,0,'lh_oil');r('lh_clk',135,1.75);r('lh_tel',18,in_=.12);r('radc',180);r('lh_bar',45,1.62);r('lh_shp' if 0 else 'lh_knt',315,1.62);c('lh_cei',5.75,1.15,H3)
FL[0]=T4
# ---- lantern room
a('lh_len',5.70,.50);r('lh_oil',42,R=1.70);r('radcs',330,R=1.70)
FL[0]=0
# ---- porch and deck
a('lh_rok',.10,4.72);a('lh_rok',1.80,4.72);t=a('lh_sid',.95,4.55);on(t,0,.56,0,'lh_pie');a('lh_hyd',2.62,4.52);a('lh_rok',-4.70,4.72);a('lh_grs',-5.55,4.75);a('lh_ych',-.42,-5.55,yaw=W,t=WH);t=a('lh_sid',-.62,-4.86);a('lh_grs',.45,-5.10);a('lh_bel',2.28,-4.54,1.75,D,wl=0) if 0 else None
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in lhouse.PLAN['rooms']];K1,K2='drlhp','drlhg'
KD={(0,2):(K1,WH),(1,2):(K2+'w_o',WH),(1,3):(K1,WH),(1,5):(K1,WH),(2,4):(K2+'w_o',WH),(3,6):(K1,WH),(1,17):(K2,RD),(4,19):(K2,NV),(7,8):(K1,WH),(8,9):(K1,WH),(8,10):(K1,WH),(8,11):(K1,WH),(8,12):(K1,WH),(8,13):(K1,WH),(9,10):(K1,WH),(16,18):(K2,NV)}
for A,B,lo,hi,h in lhouse.PLAN['doors']:
    k_,q_=KD[A,B];x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=lhouse.PLAN['rooms'][A][8];w=2 if A==16 else 3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True,t=q_)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for q in lhouse.PLAN['rooms'][:17]:S[q[0]+'.4']=['paint','#f6f4ec']
for r in 'entry parlor office land hallu main closet bunk work study watch'.split():S[r+'.5']=['widep',None]
S['foot.5']=['bluest',None];S['kitchen.5']=['pntck',None];S['bath.5']=S['bathu.5']=['cmpst',None];S['mech.5']=['concr',None];S['lamp.5']=['chkpl','#8a9096']
P('foot',['whibr',None]);P('land',['whibr',None]);P('watch',['whibr',None]);P('entry',['gulgr',None]);P('parlor',['ropst',None]);P('office','#c4d2d6');P('kitchen','#f3e9c8');P('bath','#dbe6e6');P('mech','#e6e2d6');P('hallu',['gulgr','#f0dcc4']);P('main',['gulgr','#c9dcec']);P('closet','#eef0ea');P('bathu','#d3e2e4');P('bunk',['botwv',None]);P('work','#e9dfc4');P('study',['ropst','#d6e6d0']);P('lamp','#39424a')
S['porch.5']=S['stoop.5']=['widep','#c9ced0'];S['gallery.5']=['chkpl','#6d747a'];S['porch.4']=['beadb','#cfe0e4']
S['ext.0']=['clap','#f2f1eb'];S['ext.1']=['whibr',None];S['ext.2']=['rslate','#7b838b'];S['ext.3']=['rubst',None];S['ext.4']=['paint','#fbfaf5']
[r.append(1) for r in L if r[1] in('lh_lan','lh_cei','lh_chd','lh_sco','lh_len','lh_tbl','lh_flr','lh_stv')]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_lhouse.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
