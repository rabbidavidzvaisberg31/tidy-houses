"""Furnishes the old school -> site/start_school.json (things then settle onto whatever is under them)"""
import json,math
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
GN='#3f5b4c';RD='#8a2f2b';NV='#33475c';YL='#c79a3c';OX='#5b2f22';OL='#2f3b33';U=3.85
def shelf(h,rows):   # books and things on the four boards of a library case
    for y,l in zip((.12,.495,.86,1.225,1.59),rows):
        for i,o in enumerate(l):on(h,(-.24,.22)[i],y,.0,o)
# living room, the old first classroom
a('rugw4' if 0 else 'rugpb',-4.15,2.1,yaw=W);a('sc_sof',-5.80,2.0,yaw=W,t=OX);a('sc_sf2',-4.05,4.42,yaw=D,t=OX);t=a('sc_cof',-4.15,2.05,yaw=W,t=OL);on(t,-.32,.46,.02,'booken',10);on(t,.30,.46,0,'sc_hbl')
a('sc_arm',-3.55,-.25,yaw=22,t=OL) if 0 else a('sc_arm',-5.85,-.50,yaw=50,t=OL);s=a('sc_sid',-5.95,3.52,yaw=W);on(s,0,.60,0,'sc_tlp',0,GN);a('sc_flo',-2.35,4.45,yaw=-150,t='#4a4c4e')
p=a('piano',-1.83,.55,yaw=E);a('pbench',-2.55,.55,yaw=E);on(p,-.45,1.195,0,'sc_apl');on(p,.50,1.195,0,'candle');a('sc_wmp',-1.5,.55,2.02,E,wl=3);a('pfiddle',-6.1,4.55)
for x,z in((-5.2,1.2),(-2.8,1.2),(-5.2,3.4),(-2.8,3.4)):a('sc_pen',x,z,3.6)
# kitchen, the old science room
Z=-4.70
for id,x in(('sc_bas',-6.18),('sc_drw',-5.62),('sc_bas',-5.06),('sc_snk',-4.30),('sc_bas',-3.54),('sc_drw',-2.98)):a(id,x,Z,t=GN)
X=-6.19;a('krange',X+.04,-3.98,yaw=W);[a(id,X,z,yaw=W,t=GN) for id,z in(('sc_bas',-3.28),('sc_bas',-2.67),('sc_drw',-2.11))]
a('fridge',-1.93,-2.10,yaw=E);t=a('sc_tb2',-3.95,-2.98)
for x in(-.30,.30):a('sc_din',-3.95+x,-2.30,yaw=D);a('sc_din',-3.95+x,-3.66,yaw=N)
on(t,0,.76,0,'fltul');a('ct_bred',X,-3.20,.91,W);a('spices',X,-2.62,.91,W);a('micro2',-5.05,Z,.91);a('standm',-2.98,Z,.91);a('soapd',-3.72,Z-.1,.91);a('kettle',X+.18,-3.80,.92,W);a('pherb',-3.45,Z-.1,.91);a('sc_lev',-1.5,-3.1,1.85,E,wl=3) if 0 else None
for x,z in((-5.0,-3.0),(-2.9,-3.0)):a('sc_pen',x,z,3.6)
# main hall: lockers, the card catalog, the bell
[a('sc_lkr',-1.18,z,yaw=W,t=c) for z,c in((-.75,GN),(-1.68,GN),(-2.61,GN))];c=a('sc_crd',-1.15,1.20,yaw=W);on(c,-.25,1.35,0,'globew');on(c,.26,1.35,0,'sc_apl');a('sc_clk',-1.38,1.20,2.42,W,wl=1);a('sc_blw',-1.38,-3.38,2.4,W,wl=1)
a('sc_bnc',-1.08,5.02,yaw=W);h=a('sc_hok',1.38,5.02,1.62,E,wl=3);a('backpk',1.10,4.75,yaw=E);a('dmat',0,5.45);a('rugr2' if 0 else 'rugs1',0,3.4,yaw=W)
for z in(4.4,1.9,-1.0,-4.1):a('sc_pen',-.35 if z<3 else 0,z,3.6)
# studio, the old second classroom: the lesson is still on the board
a('sc_brd',4.28,-.6,1.62,N,wl=0);d=a('sc_tdk',4.28,.85,yaw=D);a('sc_din',4.28,.12);on(d,-.50,.765,0,'globew');on(d,.45,.765,.05,'sc_apl');on(d,.05,.765,.02,'lap',D);t=a('sc_tab',4.05,3.15)
for x in(-.68,0,.68):a('sc_din',4.05+x,3.90,yaw=D);a('sc_din',4.05+x,2.40)
on(t,-.35,.76,0,'sc_aba',20);on(t,.40,.76,.05,'pens');on(t,.65,.76,-.1,'books',15);b=a('sc_shl',5.98,-.19);shelf(b,(('books','books2'),('books2','books'),('booken','books'),('books','booken'),('books2','globew')))
m=a('sc_map',1.90,1.35,yaw=W);on(m,0,.865,0,'sc_orr');a('sc_lev',1.5,.05,1.80,W,wl=1);a('radc',6.36,2.0,yaw=E)
for x,z in((2.9,1.2),(5.2,1.2),(2.9,3.4),(5.2,3.4)):a('sc_pen',x,z,3.6)
# cloakroom
c=a('sc_cub',2.32,-2.27);on(c,-.52,.07,.02,'boots');on(c,.18,.46,0,'backpk');on(c,.52,.46,0,'lunchb');on(c,-.18,.07,.02,'basket') if 0 else None;a('sc_hok',1.5,-1.55,1.62,W,wl=1);a('sc_flu',2.8,-1.6,3.6);a('umbst' if 0 else 'cumbs',3.85,-2.25);a('sc_sol' if 0 else 'cork',3.35,-2.48,1.5,N,wl=0)
# bathroom
a('sc_wst',3.86,-3.55,yaw=E);a('mirw',4.1,-3.55,1.62,E,wl=3);[a('sc_scn',4.1,z,2.1,E,wl=3) for z in(-4.05,-3.05)];a('hitlt',2.90,-4.70);a('shower',2.02,-3.11,yaw=W);a('tp',3.45,-4.9);a('bmat',3.25,-3.55,yaw=W);a('towbar',2.9,-2.6,1.3,D,wl=2);a('sc_flu',2.8,-3.8,3.6)
# boiler room
a('boilr',5.55,-4.62);a('wheat1',4.62,-4.62);a('epanl',6.5,-1.45,1.45,E,wl=3);a('usink',6.15,-3.3,yaw=E);a('wsoft',4.5,-3.3,yaw=W);a('smokd',5.4,-2.2,3.6);a('exting',4.38,-1.05,yaw=W);a('broom',6.3,-2.2,yaw=E);a('sc_flu',5.36,-2.9,3.6)
# upstairs hall: chairs in the window, a planet chart
for x,y in((-.82,150),(.82,-150)):a('sc_arm',x,5.05,U,y,t=NV)
s=a('sc_sid',0,5.45,U,D);on(s,0,.60,0,'sc_tlp',0,YL);a('sc_sol',-1.38,1.15,U+1.62,W,wl=1);b=a('sc_shl',-.965,-.33,U,W);shelf(b,(('books2','books'),('books','books2'),('booken','sc_hbl'),('books','books'),('books2','books')))
a('rugs1',-.55,3.6,U) if 0 else None;a('pfern',-1.05,-3.1,U);a('sc_bnc' if 0 else 'radc',-.0,-4.85,U)
for z in(4.2,1.0,-2.0,-4.4):a('sc_flu',-.45 if abs(z)<3 else 0,z,U+2.88)
# main bedroom
a('rugpb',-2.95,1.7,U);b=a('sc_bed',-2.95,.88,U,t='#4a4c4e');n=a('sc_nig',-4.12,.02,U);on(n,0,.62,0,'sc_tlp',0,GN);n=a('sc_nig',-1.76,.02,U);on(n,0,.62,0,'sc_tlp',0,GN);a('sc_cof',-2.95,2.22,U,t=OX);d=a('sc_drs',-1.77,4.28,U,E);on(d,-.4,.88,0,'booken');on(d,.35,.88,0,'fltul');a('mirg',-1.5,4.28,U+1.45,E,wl=3)
a('sc_arm',-5.75,4.25,U,140,t=OX);s=a('sc_sid',-6.2,3.25,U,W);on(s,0,.60,0,'sc_orr' if 0 else 'books');a('sc_dsk',-5.75,1.1,U,W) if 0 else a('pfiddle',-6.1,.25,U);a('sc_lev',-2.95,-.2,U+1.95,N,wl=0) if 0 else None
for x,z in((-5.0,2.4),(-2.9,2.9)):a('sc_pen',x,z,U+3.1)
# closets and the laundry
a('sc_war',-5.90,-2.09,U);a('sc_lkr',-4.40,-2.20,U,t=GN);a('hamper',-4.15,-.62,U);a('sc_hok',-6.5,-1.25,U+1.6,W,wl=1);a('sc_flu',-5.2,-1.3,U+3.1)
a('washer',-3.42,-2.07,U);a('dryer',-2.78,-2.07,U);a('usink',-2.08,-2.10,U);a('deterg',-3.42,-2.1,U+.86);a('lbask',-2.78,-2.05,U+.86);a('ironb',-3.45,-0.98,U,W);a('sc_flu',-2.6,-1.3,U+3.1)
a('sc_cub',2.70,-.68,U);a('sc_flu',2.7,-.25,U+3.1);a('sc_war',4.68,.07,U,D);a('sc_lkr',5.90,.18,U,D,t=RD);a('sc_flu',5.3,-.4,U+3.1)
# upstairs bathroom
a('tub',-3.98,-4.52,U);a('sc_wst',-2.40,-4.76,U);a('mirw',-2.40,-5.0,U+1.62,N,wl=0);[a('sc_scn',x,-5.0,U+2.1,N,wl=0) for x in(-3.0,-1.8)];a('shower',-5.98,-3.03,U,W);a('toilet',-3.4,-2.86,U,D);a('tp',-2.95,-2.65,U);a('hamper',-6.15,-4.65,U);a('bmat',-3.98,-3.75,U);a('towbar',-4.6,-2.52,U+1.3,D,wl=2);[a('sc_flu',x,-3.75,U+3.1) for x in(-5.2,-2.7)]
# bedroom two, for a schoolchild
a('rugrm',3.6,3.1,U);a('sc_bed',4.72,1.56,U,t=RD);n=a('sc_nig',3.62,.72,U);on(n,0,.62,0,'sc_tlp',0,RD);d=a('sc_dsk',5.75,4.15,U,D);n=a('sc_nig',5.80,.72,U);on(n,0,.62,0,'sc_aba');a('sc_lkr',1.71,1.45,U,W,t=YL);a('easel',2.15,4.40,U,140);a('hoopw',1.5,4.35,U+1.9,W,wl=1) if 0 else None;a('teddy' if 0 else 'backpk',5.9,3.35,U,-60);a('sc_sol' if 0 else 'sc_br2',4.72,.5,U+1.85,N,wl=0) if 0 else None
for x,z in((2.9,2.6),(5.2,2.9)):a('sc_pen',x,z,U+3.1)
# bedroom three
a('rugpb',3.2,-2.75,U,W);a('sc_bed',2.58,-2.55,U,W,t=GN)
for z in(-3.66,-1.42):n=a('sc_nig',1.74,z,U,W);on(n,0,.62,0,'sc_tlp',0,YL)
d=a('sc_tdk',4.35,-4.57,U);a('sc_din',4.35,-3.95,U,D);on(d,-.5,.765,0,'sc_tlp',0,GN);on(d,0,.765,.05,'lap');on(d,.5,.765,0,'pens');b=a('sc_shl',6.09,-1.52,U,E);shelf(b,(('books','books2'),('books2','books'),('books','booken'),('globew','books'),('books','books2')))
d=a('sc_drs',4.05,-1.26,U,D);on(d,-.3,.88,0,'v5');on(d,.35,.88,0,'books2');a('sc_wmp',4.0,-1.0,U+1.95,D,wl=2) if 0 else a('mirg',4.05,-1.0,U+1.45,D,wl=2)
for x,z in((2.9,-3.0),(5.2,-3.0)):a('sc_pen',x,z,U+3.1)
# front steps and back terrace
a('dmat',0,6.55);a('sc_scn',-1.15,6.04,1.9,N,wl=2) if 0 else None;a('sc_bnc',2.02,-5.52,yaw=D);a('potcl',-1.62,-5.62);a('potcl',2.62,-7.05);a('pfern',-1.6,-7.1);a('dmat',-.07,-5.55)
LIT={'sc_flu','sc_scn'}
for r in L:
    if r[1] in LIT or(r[1]=='sc_pen' and abs(r[3][0])<1):r+=[1]   # lamps on where little daylight comes
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,y=0,t=None):a(id,x,z,y,H9[w],wl=w,t=t)
DW='#b5834f'
def wid(k,lo,hi,at,w,y=0):c=(lo+hi)/2;dr(k,*((c,at) if w in(0,2) else (at,c)),w,y,DW)
import school
Rm=[r[2:6] for r in school.PLAN['rooms']]
for q in school.PLAN['doors']:
    A,B,lo,hi,h=q;x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=school.PLAN['rooms'][A][8]
    if (A,B) in((0,1),(0,2),(2,3)):continue   # wide openings between the big rooms stay open
    w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];k='drpan' if (A,B)!=(2,16) else 'drglaw'
    if (A,B)==(2,17):k='drgla'
    elif B in(12,8,14,1,3) or A in(3,):k='drgla'
    wid(k,lo,hi,at,w,y)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(great='FL',kitchen='FL',hall='FL',studio='FL',cloak='FL',landing='FL',bed='FL',closet='FL',two='FL',three='FL',closet2='FL',closet3='FL',laundry='hexa',bath='hexa',bathu='bwpenny',mech='concr').items():S[r+'.5']=[{'FL':'w_floor1'}.get(f,f),None]
P('great','#e9e4d3');P('studio','#dfe4d8');P('kitchen','#ece7d8');P('hall','#e6dfc9');P('landing','#e6dfc9');P('cloak','#dfd8c2');P('bath',['subway',None]);P('bathu',['subway',None]);P('mech',['brick',None]);P('bed','#b9c4b4');P('two','#eadcb0');P('three','#a9b9c2');P('closet','#ece7da');P('closet2','#ece7da');P('closet3','#ece7da');P('laundry','#dfe6e4')
S['kitchen.1']=S['kitchen.0']=['subway',None]
for r in('great','studio','kitchen','hall','landing','bed','two','three'):S[r+'.4']=['panel','#f1eee4']
S['porch.5']=['limest',None];S['terrace.5']=['limest',None]
S['ext.0']=['brick',None];S['ext.1']=['paint','#efece2'];S['ext.2']=['rslate','#5d646b'];S['ext.3']=['ashlar','#b9b0a0'];S['ext.4']=['paint','#cfc6b2']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_school.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
