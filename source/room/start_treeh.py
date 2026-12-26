"""Furnishes the treehouse -> site/start_treeh.json (things then settle onto whatever is under them)"""
import json,treeh
import math
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H1,H2,U2=treeh.U,treeh.H1,treeh.U+treeh.H2,treeh.U2
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
GRN,GLD,BLU,RST,CRM,PLM,SGE='#5f8f72','#e0b04a','#4f8aa3','#c9654a','#efe6cf','#7d6f9c','#8aa05a';FG,FO,FB,FR,FC='#4f7a5a','#c98a3a','#3f6f86','#b5563f','#e2d6b8'
# ---- living room: around the little stove
a('th_stv',-4.08,-.22,yaw=W,t=GRN);a('th_log',-4.28,.62,yaw=W,t=FC);a('ruglf',-2.95,-.15,yaw=W);a('th_sof',-1.78,-.20,yaw=E,t=FG);t=a('th_cof',-2.92,-.20);on(t,-.10,.415,.05,'th_mug');on(t,.20,.415,-.08,'th_smo',yaw=30);a('th_arm',-3.05,1.55,yaw=D,t=FO)
a('th_flo',-1.78,1.22);n=a('th_sid',-1.80,-1.46);on(n,0,.55,0,'th_msh',t=RST);a('th_tre',-1.70,-2.93);c('th_lea',-3.78,-2.15,H1,40,t=FC);a('th_uke',-2.62,-2.92);a('th_tel',-3.95,2.62,yaw=20);h=a('th_che',-1.60,2.93,yaw=D,t=FC);on(h,-.22,.48,0,'th_nbk');on(h,.26,.48,0,'th_bin');a('th_map',-1.58,3.20,1.55,D,wl=2)
a('th_peg',.74,3.20,1.66,D,wl=2);c('th_jrs',-2.92,0,H1-.11,W);c('th_cei',-.45,-1.92,H1);c('th_cei',-.45,1.92,H1)
# ---- kitchen
K=GRN;b=a('th_bas',2.68,2.88,yaw=D,t=K);on(b,.02,.91,0,'th_gor');a('th_snk',3.39,2.88,yaw=D,t=K);b=a('th_bs2',4.10,2.88,yaw=D,t=K);on(b,.05,.91,0,'th_acn');a('th_frg',4.86,2.86,yaw=D,t=GLD);a('th_upr',5.20,2.52,1.80,E,wl=3,t=CRM);a('th_rng',4.90,1.92,yaw=E,t=RST);b=a('th_bas',4.89,1.30,yaw=E,t=K);on(b,0,.91,0,'toast')
t=a('th_tab',3.02,.78);a('th_bch',3.02,.06);[a('th_chr',3.02+q*.48,1.45,yaw=D) for q in(-1,1)];on(t,0,.74,0,'th_acn');on(t,-.55,.74,.05,'th_lnt',t=BLU);on(t,.5,.74,-.02,'bread');c('th_chd',3.02,.78,H1-.02);c('th_pot',3.40,2.55,H1);a('th_hrb',1.62,.95,1.55,W,wl=1);a('th_lvs',3.45,-.90,1.55,N,wl=0)
# ---- bath and furnace room
a('th_tub',2.22,-2.45,yaw=E);a('th_toi',3.32,-2.86,t=SGE);a('th_van',3.45,-1.72,yaw=E);a('th_mir',3.70,-1.72,1.55,E,wl=3);a('th_tow',1.82,-1.45,yaw=W);c('th_cei',2.66,-1.95,H1);a('furn',4.32,-2.80);a('wheat2',4.90,-2.06,yaw=E);a('epanl',3.82,-1.70,1.45,W,wl=1);c('th_cei',4.45,-1.75,H1)
# ---- upstairs hall: a reading corner under the gable window
FL[0]=U
s=a('th_shl',-1.07,.10,yaw=W);on(s,-.20,.19,0,'books');on(s,.18,.53,0,'th_squ',yaw=-20);on(s,-.22,.87,0,'books2');on(s,.20,1.21,0,'th_nes');on(s,-.1,1.55,0,'th_wlk',t=GLD);a('rugrn5' if 0 else 'rugrn1',-.42,2.30) if 0 else None;b=a('th_stu',-.72,1.42 if 0 else 2.98 if 0 else -1.10,t=RST);c('th_cei',-.42,-2.45,H2);c('th_cei',-.42,1.70,H2);a('th_shw',.60,-3.20,1.45,N,wl=0) if 0 else None;a('th_pkt',-1.30,-1.95,1.40,W,wl=1,t=FC)
# ---- bedroom, its closet
a('th_bed',-3.60,-.50,t=FG);[a('th_scn',x,-1.70,1.30,N,wl=0,t=GLD) for x in(-2.70,)];a('th_drs',-1.68,.55,yaw=E,t=CRM);on(len(L),-.30,.87,0,'th_jar');on(len(L)-1,.28,.87,0,'th_acn');a('th_mir',-1.42,.55,1.52,E,wl=3);a('rugrn2',-2.75,1.75);a('th_arm',-3.90,2.48,yaw=130,t=FR);n=a('th_nst',-3.18,2.88);on(n,0,.485,0,'th_msh',t=GLD);on(n,-.02,.485,.12,'th_cmp') if 0 else None;c('th_cei',-2.55,1.20,H2)
a('th_war',-4.26,-2.52,yaw=W,t=SGE);a('th_cub',-2.56,-3.02);a('washer',-3.64,-2.86);c('th_cei',-2.95,-2.45,H2)
# ---- bunk room, its bath and closet
b=a('th_bnk',2.32,.95,t=BLU);on(b,.08,.52,-.55,'bear');a('th_dsk',3.62,2.88,yaw=D);on(len(L),-.32,.76,.05,'th_jar');a('th_chr',3.62,2.36);a('ruglf2',3.95,.95,yaw=W);[a('th_stu',x,z,t=q) for x,z,q in((4.62,.55,RST),(4.72,1.30,GLD))];a('th_crt',4.93,2.05,yaw=E);a('th_crt',4.93,2.62,yaw=E);a('th_net',5.20,2.42,1.75,E,wl=3);n=a('th_nst',3.45,-.62);on(n,0,.485,0,'th_msh',t=RST);a('th_kit',3.45,-.90,1.62,N,wl=0,t=RST);c('th_cei',3.55,.95,H2);a('th_flg',1.62,.95,2.06,W,wl=1)
a('th_tub',2.95,-2.60,yaw=D);a('th_toi',3.36,-1.52,yaw=E,t=BLU);a('th_van',1.88,-1.72,yaw=W);a('th_mir',1.62,-1.72,1.52,W,wl=1);c('th_cei',2.60,-1.75,H2);a('th_war',4.50,-2.89,t=GLD);a('th_che',4.94,-1.72,yaw=E,t=FB);a('th_crt',4.05,-1.75,yaw=W);c('th_cei',4.50,-1.95,H2)
# ---- clubhouse, and the lookout for stars above it
FL[0]=0
c('th_swi',-1.78,-12.72,2.5,W);a('rugrn',-1.05,-12.55,yaw=W);h=a('th_che',-2.33,-11.05,yaw=W,t=FB);on(h,-.20,.48,0,'th_tin');on(h,.30,.48,0,'th_cmp');a('th_map',-2.60,-11.08,1.50,W,wl=1);a('th_knt',-1.72,-10.40,1.50,D,wl=2);a('th_pkt',.72,-10.40,1.45,D,wl=2,t=FO);a('th_bag',-.42,-13.55,yaw=-30,t=FR);a('th_stu',-.62,-11.75,t=RST);a('th_stu',-.12,-12.35,t=CRM);a('th_crt',-2.32,-14.38);a('th_crt',-1.76,-14.38);on(len(L),0,.30,0,'th_wlk',t=RST);a('th_str',-1.15,-14.60,2.22,N,wl=0);a('th_bir',.35,-14.60,1.55,N,wl=0,t=CRM) if 0 else None;c('th_cei',-.62,-12.45,2.5)
FL[0]=U2
a('th_ham',-2.02,-12.55,yaw=W,t=FO);a('th_tel',-1.35,-10.98,yaw=160);n=a('th_sid',-1.05,-14.18);on(n,-.05,.55,0,'th_bin');a('th_bag',-.38,-11.35,yaw=35,t=FB);a('ruglf2',-.65,-12.60,yaw=W);b=a('th_stu',-.12,-13.70,t=GLD);on(b,0,.45,0,'th_lnt',t=RST) if 0 else a('th_lnt',-.55,-14.22,t=RST);c('th_wnd',-2.28,-14.28,U2+2.3);c('th_cei',-.62,-12.50,U2+2.3)
# ---- deck
FL[0]=0
a('th_arm',2.45,4.20,yaw=N,t=FB);a('th_arm',4.10,4.20,yaw=N,t=FB);t=a('th_sid',3.28,4.10);on(t,0,.55,0,'th_mug',t='#a33f30');a('th_pln',-3.25,3.66);a('th_bch',-2.6,5.30,yaw=D);a('th_lnt',4.92,3.66,t=RST);a('pfern',1.05,3.72) if 0 else None
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in treeh.PLAN['rooms']]
KD={(0,12):('drtre',RST),(0,13):('drbrn',GRN),(1,2):('drtre',GRN),(1,3):('drtre',GRN),(4,5):('drtre_o',GLD),(5,6):('drtre',SGE),(4,7):('drtre_o',BLU),(4,8):('drtre',CRM),(7,9):('drtre',GLD),(7,8):('drtre',CRM),(10,13):('drtre',GLD)}
SW={(4,5),(4,7),(4,8)}   # these swing into the second room
for A,B,lo,hi,h in treeh.PLAN['doors']:
    if (A,B) not in KD:continue
    k_,q_=KD[A,B]
    if (A,B) in SW:A,B=B,A
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=treeh.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True,t=q_)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
FLR_='hpine'
for q in treeh.PLAN['rooms'][:12]:S[q[0]+'.5']=[FLR_,None];S[q[0]+'.4']=['paint','#f4eddc']
S['bath.5']=S['bathu.5']=['leaft','#e9d3a0'];S['mech.5']=['concr',None]
P('living',['shiplap',None]);P('kitchen',['leaft',None],(2,3));P('kitchen','#f1e8d2',(0,1));P('bath',['leaft',None]);P('mech','#e9e6df');P('land','#dfe6d2');P('main',['canop',None]);P('closet2','#dfe6d2');P('bunk',['plkmx',None]);P('bathu',['leaft','#bcd2e0']);P('closet','#e8d9b0');P('club',['plkmx',None]);P('look','#2f4a5e')
S['porch.5']=S['bridge.5']=['cedar',None];S['club.5']=['reclw',None];S['look.4']=['paint','#22384a']
S['ext.0']=['barks',None];S['ext.1']=['clap','#7f9f86'];S['ext.2']=['mossy',None];S['ext.3']=['fstone',None];S['ext.4']=['paint','#f0e3bf']
[r.append(1) for r in L if r[1] in('th_cei','th_chd','th_jrs','th_stv')]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_treeh.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
