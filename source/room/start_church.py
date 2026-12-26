"""Furnishes the converted church -> site/start_church.json (things then settle onto whatever is under them)"""
import json,math
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
WI='#7a2436';NA='#2f4468';GR='#2f5d46';OC='#8a6a2f';CR='#d9cfba';SL='#33475c';U=2.95
# great room: seats around a chest table, looking up at the rose window; the piano by the front
a('rugpr5',0,3.75,yaw=N);a('go_sof',0,5.35,yaw=D,t=WI);t=a('go_cof',0,3.85);on(t,-.32,.44,.06,'booken',14);on(t,.30,.44,-.02,'go_can')
for x,y in((-.62,8),(.62,-8)):a('go_arm',x,2.45,yaw=y,t=NA)
a('go_sof2',-2.25,3.85,yaw=W,t=GR);s=a('go_sid',-2.3,5.0);on(s,0,.62,0,'go_tlp');s=a('go_sid',1.45,5.4);on(s,0,.62,0,'globew')
a('go_fla',-2.45,2.65,yaw=W);a('grandp',2.75,5.95,yaw=-140);a('pbench',2.12,5.12,yaw=-140) if 0 else None
a('go_pew',-3.93,3.05,yaw=W,t=OC);a('radc',-4.05,.8,yaw=W);a('radc',-4.05,5.4,yaw=W);a('radc',4.05,.8,yaw=E);a('go_bel',-3.0,6.55,yaw=D);a('go_lec',3.35,2.25,yaw=-60)
for z in(1.35,5.0):a('go_chn',0,z,5.6)
for x,w,y in((-4.2,1,W),(4.2,3,E)):a('go_scn',x,2.20,2.2,y,wl=w);a('go_scn',x,4.62 if w==3 else 4.55,2.2,y,wl=w)
a('go_tap',-1.62,7.2,3.3,D,wl=2);a('ferns',-3.62,-.45);a('pfiddle',3.62,-.40);a('bask2' if 0 else 'basket',1.35,2.3)
# kitchen under the loft: cabinets along the left wall, the table by the stairs
X=-3.885
for id,z in(('go_drw',-5.94),('go_bas',-3.50),('go_bas',-2.90),('go_drw',-2.35)):a(id,X,z,yaw=W,t=SL)
r=a('go_rng',X+.03,-5.185,yaw=W);k=a('go_snk',X+.01,-4.25,yaw=W,t=SL);a('hoodp',-4.2,-5.185,1.62,W,wl=1) if 0 else None;on(r,-.27,.93,.12,'kettle')
c=L[2] and a('ct_bred',X,-3.45,.91,W);a('spices',X,-2.86,.91,W);a('standm',X,-2.33,.91,W);a('soapd',X-.16,-3.74,.91,W)
a('fridge',-1.72,-5.79,yaw=N,t='#e6dfcf');a('go_shl',.66,-5.985,yaw=N)
for y,l in((.60,('plates','bowls')),(.955,('mug','teapo')),(1.305,('booken','candle')),(1.655,('v5','books2'))):
    for i,o in enumerate(l):a(o,.66+(-.28,.28)[i],-6.0,y)
t=a('go_tab',.55,-3.55,yaw=N)
for x in(-.62,0,.62):a('go_din',.55+x,-2.98,yaw=D,t=WI);a('go_din',.55+x,-4.12,yaw=N,t=WI)
on(t,-.0,.757,0,'fruit' if 0 else 'go_can');on(t,.55,.757,.02,'fltul');a('go_chs',.55,-3.55,2.7);a('go_lan',-2.35,-3.5,2.7);a('dmat',-3.05,-3.9) if 0 else None
# tower entry
a('go_pew',-1.16,8.75,yaw=W,t=GR);c=a('cumbs',1.22,9.55,yaw=E);a('coakm',1.43,8.10,1.62,E,wl=3) if 0 else None;a('go_ivy',1.05,7.80);a('go_lan',0,8.75,3.4);a('rugs1',0,8.75,yaw=W);a('dmat',0,9.75)
# bathroom, with the tub under the window
a('tub',-3.68,-7.85,yaw=W);a('hitlt',-1.95,-9.10,yaw=N);a('go_wst',-1.78,-7.95,yaw=E);a('mirg',-1.5,-7.95,1.28,E,wl=3);a('go_scn',-1.5,-8.62,1.62,E,wl=3);a('towbar',-3.3,-9.4,1.25,N,wl=0);h=a('ladsh',-3.72,-6.65,yaw=D);a('bmat',-2.85,-7.9,yaw=W);a('flush',-2.85,-7.85,2.5);a('radcs',-2.65,-9.27,yaw=N);a('tp',-1.62,-8.95)
# mechanical room
a('boilr',-.82,-9.02,yaw=N);a('wheat1',-.01,-9.06,yaw=N);a('epanl',.3,-7.6,1.35,E,wl=3);a('wsoft',-1.15,-7.95,yaw=W);a('smokd',-.55,-7.4,2.5);a('exting',.17,-6.75,yaw=E);a('broom',-1.24,-7.25,yaw=W);a('flush',-.55,-8.2,2.5)
# study in the old vestry, with a fire
a('go_fir',.68,-7.80,yaw=W);a('go_can',.66,-7.35,1.56,W);a('booken',.66,-8.3,1.56,W);a('ovmr',.42,-7.80,1.85,W,wl=1) if 0 else a('a_starry' if 0 else 'go_pan',.42,-7.80,2.2,W,wl=1) if 0 else None
a('rugpb1',2.0,-7.75,yaw=W)
for z,y in((-7.05,-72),(-8.35,-108)):a('go_arm',2.45,z,yaw=y,t=GR)
s=a('go_sid',2.55,-7.70);on(s,0,.62,0,'go_tlp');a('go_shl',3.98,-6.98,yaw=E)
for y,l in((.60,('books','books2')),(.955,('books2','globew')),(1.305,('books','booken')),(1.655,('books2','books'))):
    for i,o in enumerate(l):a(o,4.0,-6.98+(-.28,.28)[i],y,E)
d=a('desk',3.30,-9.05,yaw=N,t='#6b4a30');on(d,.42,.75,0,'pipel');on(d,-.1,.75,.04,'lap');a('go_din',3.30,-8.52,yaw=D,t=OC);a('flush',2.2,-7.8,2.5)
# loft bedroom under the rose window
b=a('go_bed',-.22,-3.75,U,W,t=NA);a('rugpc1',1.0,-3.7,U,W);c=a('go_cof',1.30,-5.86,U);on(c,-.3,.44,0,'throw',t=WI);on(c,.32,.44,0,'candle')
s=a('go_nig',-1.13,-1.62,U,W);on(s,0,.64,0,'go_tlp');a('go_arm',1.95,-1.75,U,-145,t=OC);s=a('go_sid',2.6,-1.62,U);on(s,0,.62,0,'booken',30);a('go_lan',.6,-3.7,5.6) if 0 else a('go_fla',.05,-5.80,U)
# loft bathroom
a('shower',-3.68,-5.65,U,W);a('toilet',-2.35,-4.10,U,D);a('go_wst',-2.45,-5.92,U,N);a('mirg',-2.45,-6.2,U+1.28,N,wl=0);a('go_scn',-1.82,-6.2,U+1.55,N,wl=0);a('hamper',-3.85,-4.05,U);a('flush',-2.7,-4.9,5.6);a('bmat',-2.45,-5.32,U)
# closet
a('go_war',-2.65,-3.24,U,N);a('rail',-3.0,-1.42,U,D);h=a('ladsh',-3.95,-2.35,U,W);a('basket',-3.7,-3.2,U);a('flush',-2.85,-2.4,5.6)
# walled terrace and front steps
a('go_ben',7.40,5.35,yaw=E);a('go_ivy',7.30,1.70);a('go_ivy',4.90,5.95);t=a('go_sid',7.25,3.9) if 0 else None;a('go_pin',7.35,6.18) if 0 else None;a('pteak' if 0 else 'go_ben',6.05,1.62,yaw=N);a('go_ivy',1.0 if 0 else -.95,11.18) if 0 else None;a('dmat',0,10.75)
for r in L:
    if r[1] in('flush','go_lan','go_tlp','go_chs') or(r[1]=='go_scn' and r[3][2]<-1):r+=[None]*0+[1]   # lamps on where little daylight comes
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,y=0,t=None):a(id,x,z,y,H9[w],wl=w,t=t)
DW='#6b4a30'
dr('drpanw',0,10.2,2,t=DW) if 0 else dr('drpanw',0,10.26,2,t='#7a2436');dr('drglaq' if 0 else 'drglaw',3.45,0,3,t=DW) if 0 else None
a('drglaw',4.27,3.45,0,E,DW,3)
for x in(-2.875,-.6,1.95):dr('drpan',x,-6.26,0,t=DW)
a('drpan',-1.46,-5.1,U,W,DW,1);a('drpan',-1.46,-2.4,U,W,DW,1)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(nave='widep',kitchen='widep',study='cherry',loft='widep',closet='widep',bath='hexa',bathu='bwpenny',mech='concr',entry='encau').items():S[r+'.5']=[f,None]
for r in('nave','loft','kitchen','closet'):S[r+'.4']=['cedar',None]
P('nave','#f1eadb');P('kitchen','#f1eadb');P('entry',['ashlar','#d9cdb4']);P('study',['wregal' if 0 else 'paint','#36483f']);P('loft','#e9e2d2');S['loft.0']=['paint','#4a5a6b'];P('bath',['subway',None]);P('bathu',['zellige',None]);P('mech','#e6e1d6');P('closet','#efe8da');S['kitchen.1']=['zellige',None] if 0 else ['subway',None]
S['study.4']=['paint','#efe8da'];S['steps.5']=['limest',None];S['garden.5']=['limest',None]
S['ext.0']=['ashlar','#cfc4b2'];S['ext.2']=['rslate','#6a6f76'];S['ext.3']=['ashlar','#8f8a84'];S['ext.4']=['paint','#ada28d']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_church.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
