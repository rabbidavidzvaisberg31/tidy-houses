"""Furnishes the mountain lodge -> site/start_lodge.json (things then settle onto whatever is under them)"""
import json,math
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
RD='#7c3a2a';GN='#3f5340';OC='#8a6d3f';NV='#2f3e55';BR='#6b4a35';OA='#a89a80';CR='#d8c8a4';U=2.75
# great room: seats round the big fire, the long table under the tall windows
a('lo_fir',-5.85,0,yaw=W);a('lo_ski',-6.28,-1.78,3.55,W,wl=1) if 0 else None
a('rugwb',-3.45,-.1,yaw=W) if 0 else a('rugw',-3.45,-.1,yaw=W);s=a('lo_sof',-1.55,-.1,yaw=E,t=RD);a('lo_lov',-3.45,1.42,yaw=D,t=GN);t=a('lo_cof',-3.35,-.1,yaw=W);on(t,-.30,.44,.04,'booken',12);on(t,.30,.44,-.03,'mug');on(t,.12,.44,.10,'candle')
for x,y in((-4.45,18),(-2.75,-14)):a('lo_arm',x,-1.75,yaw=y,t=BR)
e=a('lo_sid',-1.5,1.42);on(e,0,.5,0,'lo_tlp');e=a('lo_sid',-1.5,-1.62);on(e,0,.5,0,'lo_tlp');a('firwd',-5.98,-1.98 if 0 else 1.78,yaw=W);a('cfirt',-4.95,-1.02,yaw=W) if 0 else None
t=a('lo_tab',-3.45,3.12);[a('lo_din',-3.45+x,3.12+z,yaw=y,t=GN) for x in(-.62,0,.62) for z,y in((-.62,N),(.62,D))];on(t,0,.757,0,'fltul');[on(t,x,.757,z,'plates') for x,z in((-.7,.0),(.7,.0))]
a('lo_chn',-3.45,3.12,4.3) if 0 else None
a('lo_shl',-5.55,-3.90,yaw=N);a('lo_flo',-4.72,-3.75);a('lo_bea',-.35,-3.70,yaw=-25);a('lo_sno',-1.12,-4.16,2.25,N,wl=0);a('lo_rck',-.55,-2.35,yaw=-60,t=OA);a('ferns',-5.81,3.61);a('lo_oar',-3.1,-4.16,4.2,N,wl=0) if 0 else None
for y,l in((.63,('books','books2')),(1.05,('globew','books')),(1.47,('books2','basket')),(1.89,('candle','booken'))):
    for i,o in enumerate(l):a(o,-5.55+(-.28,.28)[i],-3.90,y)
a('lo_ant',-3.08,.6,4.93)
for z in(-1.72,1.72):a('lo_scn',-6.36,z,2.35,W,wl=1)
a('a_lgeorg',.2,-1.0,1.75,E,wl=3)
# kitchen: a run of cabinets under the windows, a small table in the middle
Z=3.84
for id,x in(('lo_drw',3.00),('lo_bas',3.55),('lo_bas',5.05)):a(id,x,Z,yaw=D,t=GN)
k=a('lo_snk',4.30,Z,yaw=D,t=GN);a('vstove',5.82,Z-.13,yaw=D);a('ct_bred',3.55,Z,.91,D);a('standm',3.0,Z+.05,.91,D);a('soapd',4.72,Z+.18,.91,D);a('caniset',5.02,Z+.08,.91,D)
a('fridge',5.88,.81,yaw=N,t='#d8c8a4');a('lo_shl',3.45,.65,yaw=N);a('lo_shf',4.72,.40,1.75,N,wl=0);a('lo_drw',4.45,.72,yaw=N,t=GN);a('lo_drw',4.95,.72,yaw=N,t=GN);a('coffm',4.45,.70,.91);a('toast',4.95,.70,.91)
for x,o in((-.35,'mug'),(0,'teapo'),(.35,'v5')):a(o,4.72+x,.54,1.74)
for y,l in((.63,('plates','bowls')),(1.05,('mixbo','plates')),(1.47,('s_jug','mug')),(1.89,('basket','booken'))):
    for i,o in enumerate(l):a(o,3.45+(-.28,.28)[i],.65,y)
t=a('lo_tb2',4.55,2.35);[a('lo_din',4.55+x,2.35+z,yaw=y,t=RD) for x,z,y in((-.28,-.60,N),(.32,-.60,N),(-.0,.60,D))];on(t,0,.757,0,'bowl2');a('lo_lan',4.55,2.35,2.45);a('dmat',4.3,3.15) if 0 else None
# hall
a('lo_bnc',2.36,.45,yaw=E);a('lo_hok',2.60,.45,1.72,E,wl=3);a('coakm',2.45,.25,1.6,E,wl=3) if 0 else None;a('boots',2.36,1.30,yaw=E) if 0 else None;a('rugs1',1.6,3.15,yaw=N);a('dmat',1.7,3.92);a('umbst',2.42,3.95);a('lo_la2',1.7,2.9,2.45);a('lo_la2',2.0,-2.6,2.45);a('lo_nig',.65,-3.82,yaw=N);a('ferns',.62,1.12) if 0 else None;a('a_andes',.32,3.75 if 0 else -3.55,1.6,W,wl=1)
# mud room: boots, coats, skis and the wash
a('washer',3.06,-.06,yaw=D);a('dryer',3.70,-.06,yaw=D);a('deterg',3.05,.05,.87);a('towel',3.70,.0,.87);a('lo_bnc',5.05,.05,yaw=D);a('lo_hok',5.05,.28,1.75,D,wl=2);a('boots',4.75,-.32,yaw=D);a('lo_ski',3.35,-1.50,2.12,N,wl=0);a('lo_sld',4.25,-1.23,yaw=W,t=RD);a('rugs2' if 0 else 'dmat',5.98,-.75,yaw=W);a('flush',4.5,-.6,2.45);a('basket',6.05,.02)
# downstairs bathroom
a('lo_wst',4.24,-2.30,yaw=E);a('mirg',4.60,-2.30,1.32,E,wl=3);a('lo_scn',4.60,-2.95,1.75,E,wl=3);a('toilet',4.12,-3.82);a('shower',3.23,-2.13,yaw=D);a('towbar',2.72,-3.98,1.3,W,wl=1) if 0 else None;a('bmat',3.55,-2.95,yaw=W);a('flush',3.6,-2.9,2.45);a('tp',4.55,-3.45) if 0 else None
# furnace room
a('furn',5.82,-3.76,yaw=N);a('wheat1',5.04,-3.85);a('epanl',6.36,-2.3,1.4,E,wl=3);a('exting',6.25,-1.85,yaw=E);a('broom',4.85,-2.9,yaw=W);a('smokd',5.3,-2.2,2.45);a('flush',5.4,-2.8,2.45)
# landing with a reading corner over the great room
a('lo_rck',.90,-3.42,U,35,t=GN);e=a('lo_sid',1.45,-3.82,U);on(e,0,.5,0,'lo_tlp');a('lo_shl',2.36,-1.95,U,E);a('rugs1',1.9,2.9,U,W);a('lo_bnc',1.45,3.92,U,D);a('lo_la2',2.0,-1.5,4.55);a('lo_la2',2.0,2.4,4.55)
for y,l in((.63,('books','books2')),(1.05,('books','globe')),(1.47,('books2','books')),(1.89,('booken','teddy' if 0 else 'basket'))):
    for i,o in enumerate(l):a(o,2.36,-1.95+(-.28,.28)[i],U+y,E)
# main bedroom
b=a('lo_bed',5.18,3.02,U,E,t=RD)
for z in(1.69,):n=a('lo_nig',6.08,z,U,E);on(n,0,.64,0,'lo_tlp')
d=a('lo_drs',3.06,3.38,U,W);on(d,-.35,.96,0,'jewel');on(d,.38,.96,0,'candle');a('mirg',2.72,3.38,U+1.5,W,wl=1);a('rugr4',4.5,2.7,U,t=OA);a('lo_arm',3.41,1.10,U,45,t=GN);a('lo_ant',4.4,2.35,U+2.05) if 0 else a('lo_la2',4.4,2.6,U+2.0);a('radc',4.4 if 0 else 4.55,.52,U)
# bunk room
a('lo_bnk',5.60,-2.97,U,D,t=RD);t_=a('lo_tb2',3.80,-1.80,U);on(t_,0,.765,0,'chess');[a('lo_stl',x,-2.52,U) for x in(3.45,4.15)];a('lo_sld',4.62,-2.05,U);a('lo_drs',3.62,-3.82,U);on(len(L),-.4,.96,0,'globe');on(len(L)-1,.35,.96,0,'books');a('rugr1' if 0 else 'rugs1',4.3,-3.1,U);a('lo_la2',4.3,-2.95,U+1.95)
a('lo_sno',2.72,-2.35,U+1.65,W,wl=1)
# upstairs bathroom and closet
a('ct_shwr',4.58,-.11,U,D);a('lo_wst',3.55,-.86,U,N);a('mirg',3.55,-1.18,U+1.32,N,wl=0);a('lo_scn',4.22,-1.18,U+1.65,N,wl=0);a('toilet',4.62,-.85,U,E) if 0 else None;a('toilet',4.66,-.93,U,E);a('bmat',3.25,-.45,U) if 0 else None;a('flush',3.6,-.4,U+2.0)
a('rail',5.74,-.92,U,N);a('basket',5.36,-.93,U);a('hamper',6.02,-.92,U);a('flush',5.7,-.45,U+2.0)
# front deck, side steps, back terrace with the hot tub
a('lo_adi',-4.6,5.75,yaw=8,t=GN);a('lo_adi',-3.3,5.75,yaw=-8,t=GN);a('lo_sid',-3.95,5.85);a('lo_rck',4.1,5.35,yaw=0,t=OA);a('lo_rck',5.3,5.35,yaw=-12,t=OA);a('lo_bnc',-1.2,4.62);a('firwd',3.45 if 0 else -5.75,4.66);a('lo_bea',.42,4.78,yaw=0);a('dmat',1.7,4.72)
a('lo_la2',1.7,5.1,2.5)
a('hottub',-5.05,-6.05);a('gfirb',-1.9,-6.1);[a('lo_adi',-1.9+x,-6.1+z,yaw=y,t=RD) for x,z,y in((-1.15,.15,95),(1.15,.05,-95),(.0,1.05 if 0 else -.0,0))[:2]];a('grill',-.45,-4.80);a('firwd',-5.45,-4.60)
for r in L:
    if r[1] in('flush','lo_lan','lo_la2','lo_tlp','lo_scn','lo_flo') and r[3][2]<4.2:r.append(1)   # lamps on: logs are dark
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,y=0,t=BR):a(id,x,z,y,H9[w],wl=w,t=t)
dr('drpanw' if 0 else 'drpan',1.7,4.25,2,t='#5b3a22');dr('drglaw',-3.1,-4.25,0)
for x,z,w in((2.66,-.925,1),(2.66,-3.175,1),(2.66,2.25,1),(6.43,-.75,3)):dr('drpan' if z!=2.25 else 'drpanw',x,z,w) if z!=2.25 else None
dr('drpan',5.375,-1.56,0)
for x,z,w in((2.66,2.025,1),(2.66,-3.325,1),(2.66,-.6,1),(5.70,.34,0)):dr('drpan',x,z,w,U)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(great='widep',kitchen='widep',hall='slate',mud='slate',bath='hexa',mech='concr',landing='widep',bed='widep',bunk='widep',closet='widep',bathu='bwpenny').items():S[r+'.5']=[f,None]
for r in('great','kitchen','hall','mud','landing','bed','bunk','closet'):S[r+'.4']=['cedar',None]
P('great',['logs','#e8c79a']);P('hall',['logs','#e8c79a'],(0,2));P('landing',['logs','#e8c79a'],(0,2));P('bed',['logs','#e8c79a'],(2,3));P('bunk',['logs','#e8c79a'],(0,3));P('kitchen',['logs','#e8c79a'],(2,3))
P('kitchen','#efe4cb',(0,1));P('hall','#efe4cb',(1,3));P('landing','#efe4cb',(1,3));P('bed','#efe4cb',(0,1));P('bunk','#8a9a86',(1,2));P('mud',['logs','#e8c79a'],(1,3));P('mud','#8a9a86',(0,2));P('bath','#cfd6c4');P('bathu',['zellige',None]);P('mech','#e6e1d6');P('closet',['cedar',None])
for r in('porch','stoop','patio'):S[r+'.4']=['cedar',None]
S['porch.5']=['widep',None];S['stoop.5']=['bluest',None];S['patio.5']=['bluest',None]
S['ext.0']=['logs','#a8794e'];S['ext.1']=['shakes','#9a7148'];S['ext.2']=['shakes','#6b5a4b'];S['ext.3']=['fstone','#b3a895'];S['ext.4']=['paint','#5b3a22']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_lodge.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
