"""Furnishes the Paris apartment house of 1868 -> site/start_paris.json (things then settle onto whatever is under them)"""
import json,paris
import math
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,V=3.7,7.2;H0,H1,H2=3.3,U+3.1,V+2.55
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
RED,GRN,GLD,BLU,VIO,CRM='#7a2430','#2c5a47','#b0862f','#3c4f86','#5b3a66','#cdb98f';IV,SG,LL,SK,BT='#efe9da','#a9bcb4','#c9b9c6','#9db0c6','#dcc58f'
# ---- entrance hall and stairs
b=a('ps_con',-1.50,1.12,yaw=W);on(b,0,.86,0,'ps_clk');a('ps_mir',-1.7,1.12,1.92,W,wl=1);a('ps_hat',1.38,.50);a('ps_gil',1.34,4.20,yaw=E,t=RED);a('ps_gil',-1.34,4.20,yaw=W,t=RED);a('ps_prn',1.7,1.45,1.75,E,wl=3);a('rugpr1',0,2.90,yaw=W);c('ps_lan',0,1.35,H0);c('ps_lan',0,3.95,H0)
a('ps_cag',-1.38,-1.05);a('ps_pbk',-1.7,-2.15,1.70,W,wl=1);c('ps_cei',-.55,-3.10,H0);b=a('ps_gue',-1.40,-5.15);on(b,0,.70,0,'ps_tbl')
# ---- the caretaker's apartment
a('ps_bas',-5.09,-2.07,t=SG);a('ps_snk',-4.32,-2.07,t=SG);b=a('ps_bs2',-3.55,-2.07,t=SG);on(b,.0,.91,0,'ps_cfe');a('ps_frg',-2.27,-2.04,t=SG);a('ps_rng',-5.02,-1.05,yaw=W);a('ps_upr',-3.60,-2.40,1.85,N,wl=0,t=SG);t=a('ps_cft',-3.15,-.10);on(t,0,.73,0,'gr_app');a('ps_caf',-3.72,-.10,yaw=W);a('ps_caf',-2.58,-.10,yaw=E)
a('ps_irn',-4.36,1.42,yaw=W,t=BLU);n=a('ps_nst',-5.20,.52,yaw=W);on(n,0,.70,0,'ps_tbl');a('ps_war',-2.14,1.05,yaw=E);b=a('ps_com',-2.10,3.98,yaw=E);on(b,.30,.86,0,'ps_tbl');on(b,-.25,.86,0,'ps_bqt',80);a('ps_mir',-1.82,3.98,1.70,E,wl=3);a('ps_arm',-4.55,4.45,yaw=150,t=GRN);a('ps_arm',-2.95,4.55,yaw=-160,t=GRN);b=a('ps_gue',-3.76,4.75);on(b,0,.70,0,'ps_cfe');a('rugpg2',-3.70,3.35);a('ps_pct',-5.4,3.25,1.65,W,wl=1);a('ps_pfl',-5.4,1.42,1.90,W,wl=1);c('ps_cei',-3.50,-.80,H0);c('ps_cei',-3.60,2.75,H0)
# ---- boiler room
a('boilr',-4.78,-5.80);a('wheat2',-3.55,-5.88);a('epanl',-5.4,-3.70,1.45,W,wl=1);a('firwd',-4.75,-2.86,yaw=D);a('gr_bkt' if 0 else 'broom',-2.20,-2.70,yaw=D);c('ps_cei',-3.6,-4.4,H0)
# ---- flower workroom
b=a('ps_fwt',5.02,1.20,yaw=E);a('ps_stl',4.26,1.20);a('ps_prf' if 0 else 'ps_pbl',5.4,3.15,1.70,E,wl=3);a('ps_bor',3.62,3.10,t=GRN);[a(i,x,z) for i,x,z in(('ps_bk1',2.10,4.98),('ps_bk2',2.52,5.08),('ps_bk3',2.94,4.98),('ps_bk2',4.00,5.02),('ps_bk1',4.42,5.08),('ps_bk3',4.84,4.98),('ps_bk1',5.18,4.62),('ps_bk3',2.08,4.52))]
a('ps_trk',2.45,-.70);a('ps_wat',3.00,-.12 if 0 else -.62);a('ps_pfl',2.50,-1.0,1.85,N,wl=0);b=a('ps_gue',4.75,-.62);on(b,0,.70,0,'ps_bqt',30);a('ps_ott',2.18,.62,t=RED);c('ps_lan',3.60,.60,H0);c('ps_lan',3.60,3.10,H0)
# ---- laundry and washroom
a('washer',2.24,-5.82);a('dryer',2.92,-5.82);on(len(L)-1,0,.86,0,'deterg');a('ps_snk',3.76,-5.87,t=IV);b=a('ps_bas',4.55,-5.87,t=IV);on(b,0,.91,0,'towel');a('hamper',5.10,-4.85,yaw=E);a('ri_shw',4.88,-3.62,yaw=E);a('ps_van',2.12,-2.05,yaw=W);a('ps_mir',1.82,-2.05,1.80,W,wl=1);a('ps_toi',2.20,-3.35,yaw=W);c('ps_cei',3.60,-4.6,H0);c('ps_cei',3.60,-2.4,H0);a('rugpg1',3.40,-2.65,yaw=W)
FL[0]=U
# ---- upstairs landing
b=a('ps_con',-1.50,-3.10,yaw=W);on(b,-.28,.86,0,'ps_tbl');on(b,.30,.86,0,'ps_bqt',70);a('ps_mir',-1.7,-3.10,1.85,W,wl=1);a('ps_gil',-1.28,-5.30,yaw=40,t=BLU);c('ps_lan',-.55,-3.10,H1);c('ps_lan',-.55,-1.0,H1)
# ---- grand salon
a('ps_fir',-5.05,2.76,yaw=W);a('rugpg4',-3.15,2.76,yaw=W);a('ps_sof',-1.98,2.76,yaw=E,t=RED);t=a('ps_cof',-3.12,2.76,yaw=W);on(t,-.28,.44,0,'ps_mac');on(t,.25,.44,.05,'ps_cfe');a('ps_arm',-3.65,4.48,yaw=170,t=GLD);a('ps_gil',-3.95,.92,yaw=20,t=RED) if 0 else a('ps_gil',-4.62,.92,yaw=50,t=RED);b=a('ps_cab',-2.55,.36);on(b,-.30,1.05,0,'ps_clk');on(b,.32,1.05,0,'ps_tbl');a('ps_prf',-2.90,.12,1.88,N,wl=0) if 0 else a('ps_prf',-2.55,.12,2.05,N,wl=0)
a('ps_tet',.80,.92,t=GRN);a('ps_tor',-5.02,4.95);a('ps_tor',1.32,4.95);a('ps_ort',-1.35,4.85);a('ps_prn',1.70,1.10,1.75,E,wl=3) if 0 else a('ps_prn',.80,.12,1.85,N,wl=0);b=a('ps_gue',-1.22,1.45);on(b,0,.70,0,'ps_bqt',20);a('ps_ott',-3.25,1.35,t=RED)
a('ps_sco',-5.4,1.42,1.85,W,wl=1);a('ps_sco',-5.4,4.10,1.85,W,wl=1);c('ps_chd',-3.12,2.76,H1);c('ps_chd',.55,2.76,H1)
# ---- dining room
a('rugpr4',3.68,3.02,yaw=W);t=a('ps_tab',3.68,3.02,yaw=W)
for z in(-.42,.42):a('ps_din',3.68-.84,3.02+z,yaw=W,t=GRN);a('ps_din',3.68+.84,3.02+z,yaw=E,t=GRN)
a('ps_din',3.68,3.02-1.30,yaw=N,t=GRN);a('ps_din',3.68,3.02+1.30,yaw=D,t=GRN);on(t,0,.75,0,'ps_mac');on(t,-.55,.75,.05,'ps_bag') if 0 else on(t,.55,.75,.0,'ps_cfe');on(t,-.55,.75,0,'gr_app')
b=a('ps_cab',5.15,1.05,yaw=E);on(b,0,1.05,0,'ps_tbl');a('ps_mir',5.4,1.05,2.02,E,wl=3);a('ps_cag',5.02,4.85);a('ps_pfl',1.82,1.00,1.80,W,wl=1);a('ps_ott' if 0 else 'ps_gue',2.22,.55);on(len(L),0,.70,0,'ps_bqt',10);c('ps_chd',3.68,3.02,H1);a('ps_sco',5.4,2.35,1.85,E,wl=3);a('ps_sco',5.4,3.75,1.85,E,wl=3)
# ---- kitchen
a('ps_bas',2.14,-5.87,t=SK);a('ps_snk',2.92,-5.87,t=SK);b=a('ps_bs2',3.70,-5.87,t=SK);on(b,0,.91,0,'ps_bag');b=a('ps_bas',4.32,-5.87,t=SK);on(b,0,.91,0,'bread');a('ps_bs2',4.94,-5.87,t=SK) if 0 else None;a('ps_rng',5.03,-4.25,yaw=E);b=a('ps_bs2',5.07,-3.35,yaw=E,t=SK);on(b,0,.91,0,'ps_cfe');a('ps_cop',5.4,-4.25,1.95,E,wl=3);a('ps_upr',5.4,-3.20,1.90,E,wl=3,t=SK) if 0 else None
a('ps_frg',2.20,-4.72,yaw=W,t=SK);a('ps_buf',2.09,-2.95,yaw=W,t=SK);t=a('ps_cft',4.55,-1.70);on(t,0,.73,0,'ps_cfe');a('ps_caf',4.55,-2.28,yaw=N);a('ps_caf',5.08,-1.55,yaw=E);a('ps_caf',4.45,-1.10,yaw=D);a('ps_pct',5.4,-1.70,1.70,E,wl=3);c('ps_lan',3.60,-4.30,H1);c('ps_lan',4.30,-1.70,H1)
# ---- the boat bedroom and its bath
a('ps_bed',-4.10,-2.10,yaw=W,t=VIO);n=a('ps_nst',-5.18,-.72,yaw=W);on(n,0,.70,0,'ps_tbl');n=a('ps_nst',-5.18,-3.48,yaw=W);on(n,0,.70,0,'ps_tbl');b=a('ps_com',-3.65,-.30,yaw=D);on(b,0,.86,0,'ps_clk');a('ps_mir',-3.65,0,1.75,D,wl=2);a('ps_vnt',-2.09,-2.85,yaw=E,t=LL);on(len(L),.32,.74,.10,'perfum');a('ps_ott',-2.62,-2.85,t=VIO);c('ps_cei',-3.0,-2.0,H1);a('ps_pfl',-1.82,-3.72 if 0 else -2.05,2.35,E,wl=3) if 0 else None
a('ps_tub',-4.40,-5.70);a('ps_toi',-5.08 if 0 else -5.02,-4.62,yaw=W) if 0 else a('ps_toi',-3.20,-5.80);a('ps_van',-2.37,-5.92);a('ps_mir',-2.37,-6.2,1.80,N,wl=0);c('ps_cei',-3.6,-5.1,H1);a('rugpg1',-4.30,-4.72)
FL[0]=V
# ---- under the roof: hall, studio, bedroom, box room, bathroom
a('ps_pbl',-1.7,-4.40,1.45,W,wl=1);a('ps_trk',-1.38,-5.55,yaw=W);c('ps_cei',-.55,-3.6,H2);c('ps_cei',-.55,-1.1,H2);a('ps_pbk',-1.7,-1.45,1.45,W,wl=1)
a('ps_dsk',-3.85,.48);a('ps_caf',-3.85,1.10,yaw=D);a('ps_bks',-2.35,.36);a('treadl',-5.10,2.20,yaw=W);a('ps_stl',-4.50,2.20);a('ps_maq',-4.95,3.30,yaw=W);a('ps_maq',-4.40,3.95,yaw=130);a('rugpr4',-1.55,2.95);a('easel',-2.75,3.55,yaw=20);t=a('ps_cft',-1.55,3.10);on(t,0,.73,0,'ps_wat') if 0 else on(t,0,.73,0,'ps_cfe');a('ps_lov',.90,.62 if 0 else 3.30,yaw=E,t=GLD);a('ps_arm',-1.10,4.40,yaw=170,t=BLU);a('ps_gue',.95,4.62);on(len(L),0,.70,0,'ps_tbl');a('ps_prf',-5.4,2.20,1.70,W,wl=1);a('ps_pct',.55,.12,1.50,N,wl=0);a('ps_cag',1.25,.62);c('ps_lan',-3.80,2.60,H2);c('ps_lan',-.60,2.60,H2)
a('ps_irn',4.36,2.55,yaw=E,t=RED);n=a('ps_nst',5.20,1.72,yaw=E);on(n,0,.70,0,'ps_tbl');a('ps_war',2.16,3.35,yaw=W) if 0 else a('ps_com',2.10,3.10,yaw=W);a('ps_dsk',3.70,4.55,yaw=N) if 0 else a('ps_vnt',4.90 if 0 else 3.75,4.55,yaw=D,t=SK) if 0 else a('ps_arm',4.55,4.30,yaw=200,t=GRN);b=a('ps_gue',3.75,4.60);on(b,0,.70,0,'ps_tbl');a('ps_mir',1.82,3.10,1.55,W,wl=1);a('rugpg2',3.35,1.55 if 0 else 3.75);a('ps_hat',2.20,.55);a('ps_pbl',5.4,3.60,1.40,E,wl=3);a('ps_pbk',5.4,.95,1.45,E,wl=3);c('ps_cei',3.60,2.70,H2)
a('ps_war',-5.08,-1.35,yaw=W);a('ps_war',-5.08,-2.95,yaw=W);b=a('ps_com',-3.70,-.30,yaw=D);on(b,0,.86,0,'hatbx');a('ps_trk',-2.12,-4.10,yaw=E);a('ps_trk',-4.90,-4.60,yaw=W);a('ps_hat',-2.20,-.55);c('ps_cei',-3.60,-2.6,H2);a('rugpr1',-3.50,-2.55,yaw=W);a('ironb',-3.55,-4.75) if 0 else None
a('ps_tub',2.35,-1.30,yaw=W);a('ps_toi',2.55,-3.18);a('ps_van',3.70,-3.32);a('ps_mir',3.70,-3.6,1.62,N,wl=0);a('ri_shw',4.88,-2.40,yaw=E) if 0 else a('ri_shw',4.90,-3.10);c('ps_cei',3.6,-1.8,H2);a('rugpg1',3.65,-1.80);a('hamper',5.10,-.40,yaw=E)
# ---- balcony, court
FL[0]=U
[a('ps_box',x,6.18,t=None) for x in(-4.45,-2.55,2.55,4.45)];a('ps_caf',4.95 if 0 else 3.50,5.92,yaw=E);a('ps_caf',-3.50,5.92,yaw=W)
FL[0]=0
t=a('ps_cft',-3.25,-7.85);on(t,0,.73,0,'ps_cfe');a('ps_caf',-3.85,-7.85,yaw=W);a('ps_caf',-2.65,-7.85,yaw=E);a('ps_ort',-4.60,-8.80);a('ps_ort',1.00,-8.80);a('ps_bch',-3.25,-6.72);a('ps_bk1',.95,-6.72);a('ps_bk2',.55,-6.70)
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in paris.PLAN['rooms']];K1,K2='drpar','drpgl'
KD={(0,1):(K2+'w_o',IV),(0,2):(K1,IV),(0,4):(K2,IV),(1,3):(K1,IV),(4,5):(K1,IV),(1,19):(K2,SG),(0,17):(K1+'w','#2c5a47'),(6,7):(K2+'w_o',IV),(6,10):(K1,IV),(7,8):(K2+'w_o',IV),(8,9):(K1,IV),(10,11):(K1,IV),(7,18):(K2+'w',IV),(12,13):(K1+'_o',IV),(12,15):(K1,IV),(13,14):(K1,IV),(14,16):(K1,IV)}
for A,B,lo,hi,h in paris.PLAN['doors']:
    if (A,B) not in KD:continue
    k_,q_=KD[A,B];x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=paris.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True,t=q_)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for q in paris.PLAN['rooms'][:17]:S[q[0]+'.4']=['paint','#f4f0e6']
S['hall.5']=S['stair.5']=S['dining.5']=['cabsq',None];S['kitchen.5']=S['lodge.5']=['ciment',None];S['fleur.5']=['ciment','#d4dcc0'];S['wash.5']=S['bathu.5']=S['tbath.5']=['cabsq','#d3dcd2'];S['mech.5']=['cement',None];S['land.5']=S['salon.5']=S['main.5']=['vnpar',None];S['hallt.5']=S['studio.5']=S['two.5']=S['box.5']=['herbrick' if 0 else 'w_floor2',None]
P('hall','#e9e1cd');P('stair','#e9e1cd');P('lodge',['rostr',None]);P('mech','#e4ddd0');P('fleur','#c3d0c2');P('wash','#dfe6e2');P('land','#e9e1cd');P('salon',['silkp',None]);P('dining',['silkp','#a8d8b0']);P('kitchen','#efe4c6');P('main',['rostr','#cfdcf0']);P('bathu','#cfdad8');P('hallt','#ece4d2');P('studio','#e7dfcc');P('two',['ballo',None]);P('box',['ballo','#e6d29a']);P('tbath','#d8e0dc')
S['porch.5']=S['balc.5']=['parst',None];S['court.5']=['bluest',None]
S['ext.0']=['parst',None];S['ext.1']=['parst','#ece4d8'];S['ext.2']=['rslate','#7d8794'];S['ext.3']=['parst','#dcdad4'];S['ext.4']=['paint','#f3efe4']
[r.append(1) for r in L if r[1] in('ps_cei','ps_lan','ps_chd','ps_sco','ps_tor','ps_tbl','ps_fir')]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_paris.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
