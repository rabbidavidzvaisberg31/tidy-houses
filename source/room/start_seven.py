"""Furnishes the cedar house of 1974 -> site/start_seven.json (things then settle onto whatever is under them)"""
import json,seven
import math
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H1,H0=seven.U,2.45,seven.H0;H2=H0-U
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
MUS,ORG,OLV,BRN,CRM,RUS,TEA='#c98a2c','#b5542a','#7a7a35','#5b3a26','#e6d8b8','#8c3f2a','#3f6a66';GLD,AVO,OR_,CR_='#d2902f','#7f8440','#c25a2c','#efe4c8'
# ---- living room: low sofa, the fire, music
a('sv_fir',6.22,0,yaw=E,t=OR_);a('rugsh4',4.05,-.10,yaw=W);a('sv_sec',2.55,.05,yaw=W,t=MUS);t=a('sv_cof',4.10,.45,yaw=W);on(t,-.28,.36,.02,'sv_grp');on(t,.25,.36,.05,'sv_cnd');a('sv_lou',5.55,-2.35,yaw=-40,t=BRN);a('sv_lou',5.75,2.15,yaw=-140,t=BRN)
h=a('sv_str',4.85,4.14,yaw=D);on(h,-.0,.70,0,'sv_opt') if 0 else None;a('sv_spk',3.72,4.18,yaw=D);a('sv_spk',5.98,4.18,yaw=D);b=a('sv_cub',2.05,1.98);on(b,0,.42,0,'sv_msh',t=OR_);a('sv_crt',6.55,3.55,yaw=E)
s=a('sv_wal',5.82,-4.16);on(s,-.62,.68,.02,'books');on(s,.62,.68,.02,'books2');on(s,0,.74,.02,'sv_lav');on(s,-.62,1.04,.02,'sv_rok');on(s,.62,1.04,.02,'sv_can') if 0 else on(s,.62,1.04,.02,'sv_ter');on(s,0,1.40,.02,'books');on(s,-.62,1.40,.02,'sv_tap');on(s,.62,1.40,.02,'sv_opt')
a('sv_org',.92,-2.35,yaw=W);a('sv_clk',.30,-2.35,1.72,W,wl=1);a('pmonst',.94,-3.82);a('sv_mac',.30,-.35,2.35,W,wl=1);a('sv_stp',.30,-1.2,3.75,W,wl=1);a('sv_btf',6.90,2.5,2.62,E,wl=3);c('sv_glb',2.2,-.73,H0);c('sv_glb',4.2,.73,H0);c('sv_bal',3.2,-2.2,H0);a('spiderh' if 0 else 'ferns',6.45,1.05) if 0 else None
# ---- den: television, games
a('rugar7',-4.95,2.75,yaw=E);t=a('sv_tv',-6.60,2.72,yaw=W);a('sv_lov',-3.40,3.55,yaw=E,t=ORG);a('sv_bag',-4.55,3.72);on(t,-.32,.77,.05,'sv_pad');a('sv_crt',-6.62,3.80,yaw=W);k=a('sv_dsk',-3.08,.66);on(k,-.40,.74,.0,'sv_tel',t=CR_);on(k,.35,.74,-.02,'sv_lav');a('sv_chr',-3.08,1.32,yaw=D,t=OLV)
a('sv_stg',-3.08,.32,1.62,N,wl=0);a('sv_pol',-2.55,4.10);a('sv_owl',-6.90,2.0,1.72,W,wl=1);a('sv_fls',-5.45,3.35,yaw=20,t=MUS);c('sv_spt',-5.14,2.35,H1,W);c('sv_spt',-3.97,2.35,H1,W)
# ---- kitchen and dining
b=a('sv_bas',-6.60,-4.10);on(b,0,.91,.02,'sv_per');a('sv_bas',-6.0,-4.10);b=a('sv_bs2',-5.40,-4.10);on(b,.05,.91,-.05,'sv_can');a('sv_snk',-4.65,-4.10);b=a('sv_bas',-3.90,-4.10);on(b,0,.91,0,'toast');b=a('sv_bs2',-3.30,-4.10);on(b,0,.91,-.03,'breadb') if 0 else on(b,0,.91,-.03,'sv_ter');a('sv_rng',-6.56,-3.40,yaw=W,t=GLD);a('sv_hud',-6.90,-3.40,1.72,W,wl=1,t=GLD);a('sv_frg',-6.53,-2.52,yaw=W,t=AVO);a('sv_upr',-2.95,-4.40,1.75,N,wl=0);a('sv_upr',-6.48,-4.40,1.75,N,wl=0)
t=a('sv_tab',-3.45,-1.00);[a('sv_chr',-3.45+.80*math.sin(q),-1.00+.80*math.cos(q),yaw=math.degrees(q)+180,t=ORG) for q in(.55,2.12,3.69,5.26)];on(t,-.02,.74,.05,'sv_fnd',t=OR_);on(t,.30,.74,-.22,'sv_dsh') if 0 else on(t,-.10,.74,-.36,'sv_dsh');c('sv_swg',-3.45,-1.00,H1);c('sv_spt',-5.14,-2.3,H1,W);a('sv_clk',-2.22,-.95,1.65,E,wl=3) if 0 else a('sv_btf',-2.22,-1.0,1.65,E,wl=3)
# ---- entry and stair hall
b=a('sv_nst',-1.20,-4.18);on(b,0,.52,.02,'sv_tel',t=GLD);a('sv_otm',-1.72,3.95,t=OLV) if 0 else None;a('sv_scn',.18,3.85,1.75,E,wl=3,t=OR_);a('ovmir' if 0 else 'sv_scn',.18,1.30 if 0 else 3.45,1.75,E,wl=3,t=OR_) if 0 else None;a('coat',-.05,4.05) if 0 else a('sv_otm',-.22,3.90,t=OLV);c('sv_cei',-1.45,-.90,H1);c('sv_cei',-.95,2.45,H1);c('sv_frn',-1.76,-3.95,H1) if 0 else None;a('rugar71' if 0 else 'rugsh1',-1.15,3.55,yaw=0)
# ---- bathroom, laundry, furnace room
a('shower',-9.09,.53);a('sv_van',-7.88,.29);a('sv_mir',-7.88,.02,1.52,N,wl=0);a('sv_toi',-8.95,1.26,yaw=D,t=GLD) if 0 else a('sv_toi',-8.20,1.26,yaw=D,t=GLD);c('sv_cei',-8.30,.95,H1)
a('washer',-8.05,-.43,yaw=D);a('dryer',-8.72,-.43,yaw=D);a('hamper',-9.32,-.36);on(len(L)-2,0,.86,0,'deterg');a('ironb',-9.36,-1.42,yaw=0) if 0 else None;a('sv_bs2',-7.68,-1.80 if 0 else -.43,yaw=D) if 0 else None;c('sv_cei',-8.30,-1.05,H1)
a('furn',-9.08,-3.98);a('wheat2',-7.38,-4.08);a('epanl',-7.02,-3.05,1.45,E,wl=3);a('broom',-9.52,-2.60,yaw=W) if 0 else None;a('thermo',-2.10,1.05,1.5,W,wl=1);c('sv_cei',-8.30,-3.0,H1)
# ---- upstairs hall: a hanging chair by the tall window
FL[0]=U
c('sv_hng',-.98,3.42,H0,D,t=OR_ if 0 else ORG);a('sv_cub',-1.84,4.08);on(len(L),0,.42,0,'sv_ter');a('rugsh1' if 0 else 'rugsh1',-1.0,2.75,yaw=0) if 0 else None;c('sv_cei',-1.45,.55,H0);a('sv_drs',-.80 if 0 else -.72,-4.12) if 0 else a('sv_crt',-1.88,-4.16);a('sv_mac',.18,1.95 if 0 else 2.6,1.95,E,wl=3) if 0 else None;c('sv_frn',-.12,4.12,H0)
# ---- main bedroom
a('sv_wbd',-3.95,1.62,t=RUS);a('rugar72' if 0 else 'rugsh2',-5.75,2.25,yaw=W);n=a('sv_nst',-5.24,.55);on(n,0,.52,0,'sv_msh',t=GLD);n=a('sv_nst',-2.60,.55);on(n,-.04,.52,.02,'sv_tel',t=OR_);a('sv_drs',-3.25,4.15,yaw=D);on(len(L),-.40,.77,.02,'sv_opt');on(len(L)-1,.42,.77,0,'sv_grp');a('sv_mir',-3.25,4.40,1.45,D,wl=2);a('sv_otm',-6.30,3.55,t=MUS);a('sv_clk',-6.90,1.55,1.62,W,wl=1);c('sv_swg',-5.72,3.75,H0);c('sv_cei',-4.0,3.25,H0)
a('sv_war',-6.58,-1.05,yaw=W);a('sv_war',-5.40 if 0 else -5.60,-1.54,yaw=N) if 0 else None;a('skate',-5.25,-1.62) if 0 else a('sv_skt',-5.35,-1.45,yaw=-20,t=CR_);a('sv_crt',-5.28,-.42) if 0 else None;c('sv_cei',-5.70,-.75,H0)
# ---- upstairs bathroom: the deep tub
a('sv_tub',-4.01,-1.29,t=AVO);a('sv_toi',-2.60,-1.49,t=AVO);a('sv_van',-4.22,-.08,yaw=D);a('sv_mir',-4.22,.20,1.50,D,wl=2);c('sv_cei',-3.45,-.62,H0)
# ---- second bedroom
a('sv_cap',-5.70,-3.80,yaw=W,t=TEA);a('sv_dsk',-3.95,-2.30,yaw=D);on(len(L),-.42,.74,.02,'sv_lav');on(len(L)-1,.30,.74,.05,'noteb');a('sv_chr',-3.95,-2.95,yaw=N,t=ORG);a('sv_bag',-3.20,-3.82);a('sv_war',-6.28,-2.29,yaw=D);a('sv_stp',-5.35 if 0 else -2.22,-2.45 if 0 else -2.50,1.6,E,wl=3) if 0 else None;a('sv_skt',-4.55,-3.25,yaw=30,t=GLD) if 0 else None;c('sv_glb',-4.5,-3.2,H0);a('rugar71',-4.30,-3.30 if 0 else -3.62,yaw=0)
FL[0]=0
# ---- the step and the deck
a('sv_pln',-1.62,5.32,yaw=W) if 0 else None;c('sv_frn',-1.86,5.55,2.5);a('sv_htb',5.46,-5.98,yaw=E);a('sv_lwn',1.05,-5.35,yaw=30,t=ORG) if 0 else a('sv_lwn',.95,-5.75,yaw=60,t=ORG);a('sv_lwn',.95,-6.95,yaw=110,t=OLV);c('sv_owl',.0,0,0) if 0 else None
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in seven.PLAN['rooms']];DB='#8a5a38'
KD={(3,12):('drced',OR_),(0,13):('drambq',DB),(1,4):('drfla',DB),(2,5):('drfla',DB),(5,6):('drfla',DB),(7,8):('drced',DB),(7,11):('drced',DB),(7,10):('drfla',DB),(8,9):('drfla',DB)}
for A,B,lo,hi,h in seven.PLAN['doors']:
    if (A,B) not in KD:continue
    k_,q_=KD[A,B];x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=seven.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True,t=q_)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for q in seven.PLAN['rooms'][:12]:S[q[0]+'.4']=['paint','#f3ead4']
SH=lambda c:['shag',c]
S['living.5']=SH('#c08a3c');S['den.5']=SH('#7d7a3a');S['main.5']=SH('#a5532e');S['two.5']=SH('#c79a4a');S['landing.5']=S['closet.5']=SH('#c08a3c');S['hall.5']=['qoak',None] if 0 else ['cork',None];S['kitchen.5']=['goldt',None];S['laundry.5']=['goldt','#c9d6a0'];S['bath.5']=['goldt',None];S['bathu.5']=SH('#7d7a3a') if 0 else ['goldt','#c9d6a0'];S['mech.5']=['concr',None]
S['living.4']=['cedar',None];P('living','#efe3c8',(0,1,2));P('living',['diagc',None],(3,));P('den',['pan70',None]);P('kitchen',['ovals',None],(0,1));P('kitchen','#efe3c8',(2,3));P('hall',['supst',None]);P('landing',['supst',None]);P('bath',['ovals','#f0e2c8']);P('laundry','#ead9ad');P('mech','#e9e6df');P('main',['bigfl',None],(0,));P('main','#ecdcb8',(1,2,3));P('closet','#ecdcb8');P('bathu',['ovals',None]);P('two',['pan70','#f0d2a8'],(0,2));P('two',['supst',None],(1,3))
S['porch.5']=S['deck.5']=['cedar',None]
S['ext.0']=['diagc',None];S['ext.1']=['diagc','#b8a596'];S['ext.2']=['shakes','#9a8f84'];S['ext.3']=['concr',None];S['ext.4']=['paint','#5a3d2a']
[r.append(1) for r in L if r[1] in('sv_cei','sv_glb','sv_spt','sv_swg','sv_msh','sv_lav','sv_opt','sv_fir','sv_scn')]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_seven.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
