"""Furnishes the 1838 house -> site/start_greek.json (things then settle onto whatever is under them)"""
import json,math,greek
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
U=greek.U;C0=greek.H1;C1=U+greek.H2;CK=greek.HK;PC=.05
RD='#7d2f3a';GR='#2f5d4a';GO='#c9a24a';NV='#26344a';BF='#d9c9a8';PL='#5a3a5a';SB='#8fa3b0';SG='#7f9a86';BR='#8f3b30';SL='#3f5a6a';CR='#d9c9a0';WH='#efe9da';BK='#3a3a36'
# center hall
a('gr_tcl',-1.35,1.35,yaw=W);t=a('gr_pie',-1.25,-.9,yaw=W);on(t,-.32,.90,0,'gr_lam');on(t,.12,.90,.02,'gr_app');a('gr_pgl',-1.5,-.9,1.72,W,wl=1);a('gr_sco',-1.5,.35,1.75,W,wl=1);a('gr_sco',-1.5,4.35,1.75,W,wl=1);a('rugwr5',0,3.55,yaw=W);a('dmat',0,4.72);a('gr_hal',0,3.6,C0-PC);a('gr_hal',-.55,-3.6,C0);a('ct_pegr',-1.5,-2.75,1.62,W,wl=1);a('gr_wis',-1.22,-2.75,yaw=W,t=BK);a('gr_sam',1.5,-3.05,1.65,E,wl=3);a('gr_bas',-.05,-4.75) if 0 else None
# front parlor
m=a('gr_man',-6.285,2.63,yaw=W);on(m,-.55,1.28,-.09,'gr_cst');on(m,.0,1.28,-.09,'gr_shc');on(m,.60,1.28,-.09,'vase' if 0 else 'gr_lam');a('gr_fen',-6.02,2.63,yaw=W);a('gr_mir',-6.5,2.63,2.22,W,wl=1)
a('rugwr4',-4.05,2.6);t=a('gr_cen',-4.05,2.55);on(t,-.12,.74,.05,'books2',20);on(t,.16,.74,-.06,'gr_lam');a('gr_sof',-4.05,4.55,yaw=D,t=RD);a('gr_arm',-5.55,1.45,yaw=55,t=GO);a('gr_arm',-5.55,3.75,yaw=125,t=GO);a('gr_cha',-2.75,1.35,yaw=-60,t=RD);t=a('gr_pie',-1.86,1.35,yaw=E);on(t,-.30,.90,0,'gr_cst');on(t,.22,.90,0,'gr_tea');a('gr_pgl',-4.05,5.06,1.75,D,wl=2);a('gr_chd',-4.06,2.6,C0-PC);a('gr_cdl',-6.1,4.55);on(len(L),0,.70,0,'booken');a('a_cole' if 0 else 'gr_mir',-1.62,1.35,1.75,E,wl=3) if 0 else None;a('gr_sco',-1.62,.50,1.72,E,wl=3)
# music room
m=a('gr_man',-6.285,-2.5,yaw=W);on(m,-.52,1.28,-.09,'gr_cst');on(m,.48,1.28,-.09,'gr_urn');a('gr_fen',-6.02,-2.5,yaw=W);a('grandp',-3.05,-3.55,yaw=-35);a('gr_rec',-5.35,-4.62,t=GR);a('gr_cha',-5.45,-1.25,yaw=140,t=GR);t=a('gr_sew',-1.98,-1.35,yaw=E);on(t,0,.74,0,'gr_lam');a('gr_arm',-2.75,-.75,yaw=-160,t=GR);a('rugwr',-4.6,-2.5);a('gr_chd',-4.06,-2.52,C0-PC)
# dining room
t=a('gr_ped',3.9,2.6,yaw=W);[a('gr_cha',3.9+s*.86,2.6+q,yaw=W if s<0 else E,t=NV) for s in(-1,1) for q in(-.60,.0,.60)];a('gr_arm',3.9,4.05,yaw=D,t=NV);a('gr_arm',3.9,1.18,yaw=N,t=NV) if 0 else None;on(t,0,.745,0,'gr_app');on(t,-.52,.745,0,'gr_cst',W);on(t,.52,.745,0,'gr_cst',W)
b=a('gr_sid',4.25,.44);on(b,-.55,.99,0,'gr_urn');on(b,.42,.99,.02,'gr_tea');m=a('gr_man',6.285,2.63,yaw=E,t='#a9bccb');on(m,-.50,1.28,-.09,'gr_mug');on(m,.05,1.28,-.09,'gr_shc');on(m,.55,1.28,-.09,'gr_cst');a('gr_cup',2.02,.54,yaw=45,t=WH);a('rugwr4',3.9,2.6,yaw=W);a('gr_chd',4.06,2.6,C0-PC);a('gr_pgl',4.05,5.06,1.75,D,wl=2);a('gr_sco',4.25-1.0,.14,1.85,N,wl=0);a('gr_sco',5.35,.14,1.85,N,wl=0);a('gr_pem',4.05,4.72,yaw=D) if 0 else None
# library
t=a('gr_lib',4.0,-2.5,yaw=W);on(t,-.10,.745,-.16,'gr_ast');on(t,.35,.745,.05,'gr_ink');on(t,-.45,.745,.08,'books');a('gr_arm',3.30,-2.5,yaw=W,t=GR);m=a('gr_man',6.285,-2.5,yaw=E,t='#8fa08a');on(m,-.5,1.28,-.09,'gr_shc');on(m,.45,1.28,-.09,'gr_cst');a('gr_fen',6.02,-2.5,yaw=E);a('gr_arm',5.55,-3.65,yaw=-45,t=RD);a('gr_arm',5.55,-1.35,yaw=-135,t=RD);a('gr_sec',2.75,-4.78)
for x in(4.15,5.45):b=a('gr_bkc',x,-4.88);[on(b,q,y,.02,i) for y,q,i in((.14,-.25,'books'),(.14,.22,'gr_box'),(.52,-.18,'booken'),(.52,.28,'books2'),(.90,.0,'bookr'),(1.27,-.2,'booken'),(1.27,.25,'gr_jug' if x>5 else 'books2'))]
for x in(3.0,4.6):b=a('gr_bkc',x,-.17,yaw=D);[on(b,q,y,.02,i) for y,q,i in((.14,.2,'books'),(.52,-.18,'booken'),(.52,.28,'books'),(.90,.0,'bookr2'),(1.27,.2,'booken'))]
a('globew',5.9,-.42,.0);a('rugwr',4.4,-2.5,yaw=W);a('gr_chd',4.06,-2.52,C0-PC)
# kitchen
h=a('gr_khe',-3.35,-5.665,yaw=D);on(h,-.60,1.63,-.2,'gr_mug');on(h,.05,1.63,-.2,'gr_jug');on(h,.70,1.63,-.2,'gr_cst');a('gr_bel',-1.75,-5.22,1.95,D,wl=2);a('gr_ran',.52,-7.75,yaw=E);a('gr_dry',-4.61,-7.55,yaw=W,t=SG);d=a('gr_dre',-4.13,-10.15,t=SG);on(d,-.35,.875,.06,'gr_jug');on(d,.30,.875,.06,'gr_app');p=a('gr_pis',-1.55,-10.17,t=SG);on(p,0,1.43,0,'gr_box');a('vicebx',.35,-10.10)
t=a('gr_rnd',-2.1,-7.75);[a('gr_win',-2.1+.80*math.sin(math.radians(q)),-7.75+.80*math.cos(math.radians(q)),yaw=q+180,t=BK) for q in(45,135,225,315)];on(t,0,.745,0,'bread');on(t,.28,.745,.15,'gr_lam');a('rughk',-2.1,-7.75);a('gr_chn',-4.55,-5.75);a('gr_pot',-1.55,-5.55,yaw=90);a('gr_bas',-4.6,-6.45);a('gr_hal',-2.1,-7.75,CK);a('gr_lad',.60,-5.65,yaw=E,t=BR);a('broom',-4.65,-9.2)
# furnace room, washroom, laundry
a('boilr',2.9,-9.88);a('wheat1',3.75,-9.95);a('wsoft',4.55,-9.95);a('epanl',2.2,-8.1,1.5,D,wl=2);a('smokd',3.0,-9.0,CK);a('coals',1.4,-8.45,yaw=D);a('gr_lan',4.6,-8.5)
a('gr_toi',2.36,-7.69);t=a('gr_wst',2.76,-6.05,yaw=E);a('gr_pgl',3.0,-6.05,1.62,E,wl=3);a('towbar',1.02,-7.35,1.25,W,wl=1);a('bmat',2.1,-6.3,yaw=W);a('gr_hal',2.0,-6.6,CK);a('tp',1.3,-7.75)
a('washer',4.55,-6.72,yaw=E);a('dryer',3.70,-7.62) if 0 else a('dryer',4.55,-5.56,yaw=D);a('gr_irn',4.55,-6.72,.87);a('gr_bas',4.55,-5.56,.87);a('dryrk',3.47,-5.75,yaw=W);a('gr_hal',4.0,-6.6,CK)
# upstairs hall
a('gr_roc',-.55,4.35,U,155,t=BK);a('gr_cdl',.55,4.72,U);on(len(L),0,.70,0,'gr_lan');b=a('gr_blk',-1.24,1.0,U,W,t=SL);on(b,0,.58,0,'ct_quil');a('gr_sam',-1.5,1.0,U+1.6,W,wl=1);a('rughk5',-.45,-.6,U,W);t=a('gr_pie',-.0,-4.80,U) if 0 else a('gr_chs',.85,-4.77,U,N);on(t,0,1.15,0,'gr_lam');a('gr_hal',0,3.6,C1-PC);a('gr_hal',-.55,-3.4,C1);a('rughk1',-.3,3.7,U);a('gr_sco',-1.5,-2.45,U+1.7,W,wl=1)
# main bedroom
a('gr_fou',-2.76,1.62,U,E,t=RD);a('gr_cdl',-1.90,.42,U);on(len(L),0,.70,0,'gr_lam');m=a('gr_man',-6.285,2.63,U,W);on(m,-.5,1.28,-.09,'gr_cst');on(m,.0,1.28,-.09,'gr_shc');a('gr_fen',-6.02,2.63,U,W);a('gr_mir',-6.5,2.63,U+2.05,W,wl=1);a('gr_war',-5.55,.46,U);d=a('gr_drs',-4.05,4.79,U,D);on(d,-.36,.91,.10,'perfum');on(d,.34,.91,.10,'jewel');a('gr_rec',-4.45,2.75,U,-90,t=RD) if 0 else a('gr_sto',-4.35,1.62,U,W,t=RD);a('gr_arm',-5.55,3.95,U,130,t=RD);a('rugwr4',-4.05,2.4,U);a('gr_chd',-4.06,2.6,C1-PC);a('gr_wst',-1.92,4.35,U,E)
# dressing room, main bathroom
a('gr_war',-5.55,-1.89,U);a('gr_war',-4.05,-1.89,U);c=a('gr_chs',-2.55,-1.93,U);on(c,0,1.15,0,'hatbx');a('gr_sto',-4.6,-.75,U,t=SB);a('gr_pgl',-5.5,.02,U+1.6,D,wl=2);a('gr_hal',-4.06,-1.1,C1);a('rughk1',-3.9,-.75,U)
a('gr_tub',-5.65,-4.1,U,W,t=SL);a('gr_toi',-5.75,-2.61,U,D);a('gr_wst',-3.75,-2.56,U,D);a('gr_mir',-3.75,-2.32,U+1.65,D,wl=2);a('gr_wst',-2.65,-2.56,U,D);a('gr_mir',-2.65,-2.32,U+1.65,D,wl=2);a('gr_lad',-3.0,-4.7,U,t=WH);on(len(L),0,.46,0,'towel');a('bmat',-4.7,-4.1,U,W);a('gr_chd',-4.06,-3.7,C1);a('towbar',-1.62,-2.85,U+1.25,E,wl=3);a('tp',-4.95,-2.5,U)
# second bedroom, its closet, shared bathroom
a('gr_sle',4.05,3.72,U,D,t=SB);[(a('gr_cdl',x,4.72,U),on(len(L),0,.70,0,'gr_lam')) for x in(2.95,5.15)];m=a('gr_man',6.285,2.63,U,E,t='#a9bccb');on(m,0,1.28,-.09,'gr_shc');c=a('gr_chs',1.90,1.75,U,W);on(c,-.2,1.15,0,'gr_box');a('gr_roc',5.5,1.55,U,-60,t=BR);a('rughk',4.05,2.25,U);a('gr_hal',4.06,2.75,C1-0);a('gr_pgl',1.62,1.75,U+1.85,W,wl=1)
b=a('gr_blk',3.55,-.22,U,t=BR);on(b,0,.58,0,'ct_quil');a('hatbx',1.95,-.25,U);a('gr_hal',2.9,-.06,C1);a('hooks',4.18,-.05,U+1.65,E,wl=3)
a('gr_toi',4.6,-.62,U,W);a('gr_wst',6.24,.02,U,E);a('gr_mir',6.5,.02,U+1.65,E,wl=3);a('gr_tub',5.98,-1.02,U,E,t=SG);a('gr_hal',5.4,-.6,C1);a('bmat',5.35,-.35,U,W)
# third bedroom, its closet
a('gr_fou',4.05,-3.96,U,t=GO);[(a('gr_cdl',x,-4.78,U),on(len(L),0,.70,0,i)) for x,i in((2.92,'gr_lam'),(5.18,'gr_lan'))];a('gr_cra',5.65,-3.45,U,-20);m=a('gr_man',6.285,-2.66,U,E);on(m,-.3,1.28,-.09,'gr_box');c=a('gr_chs',1.90,-2.62,U,W);on(c,0,1.15,0,'gr_shc');a('rughk',4.15,-2.80,U);a('gr_hal',4.06,-3.2,C1);a('dollh',5.9,-4.75,U,-40) if 0 else None;a('gr_sam',1.62,-2.62,U+1.7,W,wl=1)
a('gr_blk',3.55,-1.25,U,D,t=CR);a('gr_hal',2.9,-1.1,C1);a('hooks',4.18,-1.1,U+1.65,E,wl=3)
# porch, stoop
[a('gr_roc',s*3.1+q*.55,6.0,yaw=-q*14,t=WH if s>0 else BK) for s in(-1,1) for q in(-1,1)];[a('gr_cdl',s*3.1,5.75) for s in(-1,1)];a('gr_jug',3.1,5.75,.71);a('gr_lan',-3.1,5.75,.71);[a('gr_pla',s*1.85,5.62,t=WH) for s in(-1,1)];a('gr_wis',5.35,5.62,t='#3f5a6a');a('gr_icb',-5.35,5.62,t='#2f4a3a');a('dmat',0,5.75)
a('gr_lad',-3.6,-11.0,yaw=W,t=BR);a('gr_chn',-1.75,-10.95);a('firwd',-1.75,-11.75,yaw=E) if 0 else None;a('gr_bas',-1.78,-11.6)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(hall='pdiam',parlor='ingrn',music='w_floor2',dining='w_floor2',library='w_floor2',kitchen='widep',mech='brick',bath='check',laundry='widep',landing='widep',main='widep',dress='widep',mbath='check',two='widep',closet2='widep',bathu='check',three='widep',closet3='widep',porch='widep',stoop='widep').items():S[r+'.5']=[f,None]
S['porch.5']=['widep','#8f9b9a'];S['stoop.5']=['widep','#8f9b9a']
P('hall','#e3dcc0');P('parlor',['wlaur',None]);P('music','#b9c3a2');P('dining',['wswag',None]);P('library','#5f7a6a');P('kitchen','#efe8d6');P('mech','#e4dfd2');P('bath','#dfe5e0');P('laundry','#e9e4d4');P('landing','#e3dcc0');P('main',['wstar','#c9a9a0']);P('dress','#e6d8c8');P('mbath','#cfdcd8');P('two',['wstar','#8fa7c2']);P('closet2','#ece6d8');P('bathu','#dfe5e0');P('three',['wstar','#d9c391']);P('closet3','#ece6d8')
S['ext.0']=['clap','#f4f2ec'];S['ext.1']=['paint','#24392e'];S['ext.2']=['shakes','#6f6a62'];S['ext.3']=['ashlar',None];S['ext.4']=['paint','#f6f3ea']
[r.append(1) for r in L if r[1]=='gr_hal' and (round(r[3][0],2),round(r[3][2],2)) in((2.0,-6.6),(2.9,-.06),(2.9,-1.1))]   # lit where no daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_greek.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py greek (run after this script)
