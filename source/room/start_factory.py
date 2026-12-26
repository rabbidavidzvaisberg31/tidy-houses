"""Furnishes the factory lofts, three homes and a lobby -> site/start_factory.json (things then settle onto whatever is under them)"""
import json,math,factory
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
CH='#2f3437';GR='#4d5a55';RD='#7a2f28';OC='#c08a2e';NV='#33475c';CR='#c9c4b6';SG='#6f7a6a';TN='#7a4a2c';BK='#2f2a27';OX='#5b2f22';OL='#4a4f45';DW='#7a5a40';U=factory.U;C1=factory.H1;C2=factory.U+factory.H2
def shelf(h,rows):   # books and things on the planks of a pipe bookcase
    for y,l in zip((.135,.595,1.055,1.515),rows):
        for i,o in enumerate(l):on(h,(-.30,.02,.34)[i],y,.0,o)
def joists(z0,z1):c=max(1,round((z1-z0)/1.16));return [z0+(z1-z0)*(i+.5)/c for i in range(c)]
def lamp(id,x,z,r,t=None):   # hung from the joist nearest to z
    q=factory.PLAN['rooms'][r];j=min(joists(q[4],q[5]),key=lambda v:abs(v-z));a(id,x,j,q[8]+q[9]-.175,t=t)
def cols(id,x,zs,y=0,t=CH):
    for z in zs:a(id,x,z,y,t=t);L[-1]+=[0,None,0,1]   # held in place
MX=(factory.L0-1.67)/2   # where the long beam runs in the left lofts; the right ones are its mirror image
cols('lf_col',MX,(2.18,));cols('lf_col',-MX,(2.18,));cols('lf_co2',MX,(-1.95,1.95),U)
# loft one: living room and kitchen
a('rugpb',-6.55,3.35,yaw=W);s=a('lf_sof',-8.12,3.35,yaw=W,t=TN);t=a('lf_cof',-6.55,3.35,yaw=W);on(t,-.32,.43,.05,'booken',10);on(t,.30,.43,0,'lf_bo3');a('lf_arm',-5.05,4.05,yaw=-105,t=BK);a('lf_flo',-8.25,1.75,yaw=-20,t=CH)
s=a('lf_shl',-4.85,-1.21);shelf(s,(('books','books2','books2'),('books2','v5','books'),('booken','lf_vis','books'),('recds','books2','globew')));a('pfiddle',-8.25,-.95);a('lf_gew',-8.66,2.2,2.6,W,wl=1)
m=a('lf_med',-3.05,5.50,yaw=D,t=CH);on(m,-.45,.63,0,'turnt');on(m,.35,.63,0,'recds')
X=-1.98;a('fridge',-2.10,-.93,yaw=E);a('lf_bas',X,-.18,yaw=E,t=GR);a('lf_snk',X,.57,yaw=E,t=GR);a('lf_drw',X,1.32,yaw=E,t=GR);a('krange',-2.03,2.01,yaw=E);a('lf_wsh',-1.67,.57,2.12,E,wl=3);a('kettle',-2.03,1.85,.92,E);a('ct_bred',-1.98,-.20,.91,E);a('spices',-1.86,1.35,.91,E);a('soapd',-1.80,.95,.91,E)
i=a('lf_isl',-3.62,.62,yaw=E,t=GR);on(i,-.35,.93,0,'pherb');[a('lf_stl',-4.32,z,yaw=W) for z in(.17,1.07)];a('lf_lin',-3.62,.62,C1,W);lamp('lf_big',-6.55,3.4,0);lamp('lf_cei',-5.9,-.8,0)
def dish(x,z,y,yaw):   # plates, bowls and mugs on the two planks
    h=a('lf_wsh',x,z,y,yaw);L.pop();r=math.radians(yaw)
    for lx,ly,i in((-.30,.0,'plates'),(.02,.0,'bowls'),(.30,.0,'jarp'),(-.30,-.34,'jarc'),(-.02,-.34,'mug'),(.14,-.34,'mug'),(.32,-.34,'glass')):a(i,x+lx*math.cos(r)+.135*math.sin(r),z-lx*math.sin(r)+.135*math.cos(r),y+ly+.215,yaw)
dish(-1.67,.57,2.12,E);dish(4.70,-1.4,2.10,N);dish(-1.67,-3.75,U+2.12,E)
# loft one: bedroom, bathroom, closet with the washer
a('rugrm',-7.0,-2.9);b=a('lf_bed',-5.97,-2.86,yaw=E,t='#6f7a80');n=a('lf_nig',-5.12,-1.79,yaw=E,t=CH);on(n,0,.59,0,'lf_tlp',0,RD);d=a('lf_drs',-8.39,-3.65,yaw=W,t=NV);on(d,-.40,.87,0,'books2');on(d,.40,.87,0,'v5');a('psnake',-8.35,-5.45);a('lf_mir',-8.66,-5.25,1.65,W,wl=1);lamp('lf_pul',-7.0,-3.1,1,NV);a('lf_sid',-5.15,-5.45);
a('lf_van',-4.52,-2.46,yaw=W);a('lf_mir',-4.78,-2.46,1.62,W,wl=1);a('toilet',-3.35,-3.06);a('tp',-2.98,-3.28);a('shower',-2.19,-2.89,yaw=E);a('towbar',-2.25,-1.52,1.25,D,wl=2);a('bmat',-3.95,-2.46,yaw=W);a('lf_cei',-3.6,-2.2,C1);a('lf_cei',-2.4,-2.5,C1)
a('washer',-3.95,-5.42);a('dryer',-3.32,-5.42);a('deterg',-3.95,-5.45,.86);a('lbask',-3.32,-5.42,.86);a('lf_war',-2.00,-4.55,yaw=E,t=CR);a('lf_rck',-3.15,-3.77,yaw=0);a('lf_cei',-3.3,-4.6,C1)
# lobby: the time clock, the shipping scale and the way up
a('lf_tim',-1.55,.75,1.55,W,GR,wl=1);a('lf_bnc',-1.30,-.55,yaw=W);a('lf_sgn',-1.55,4.85,2.35,W,CH,wl=1);a('lf_scl',-1.18,-2.45,yaw=W,t=GR);a('bikea',-1.18,1.95,yaw=8);a('lf_trk',1.20,5.35,yaw=E,t=RD);a('lf_hok',-1.55,-.55,1.72,W,wl=1);a('dmat',0,5.35);a('rugs1',0,3.4,yaw=W);a('lf_blu',1.55,4.95,1.7,E,wl=3)
a('lf_big',0,4.6,C1);[a('lf_cei',-.45,z,C1) for z in(1.6,-1.2,-4.6)];a('exting',1.40,-5.55,yaw=E)
# loft two: a painter's place
Z=-1.09;a('krange',3.62,-1.03);a('lf_bas',4.31,Z,t=OC);a('lf_snk',5.07,Z,t=OC);a('lf_drw',5.83,Z,t=OC);a('lf_wsh',4.70,-1.4,2.10,N,wl=0);a('fridge',8.24,-.93,yaw=E);a('soapd',4.70,-1.22,.91);a('kettle',3.44,-1.0,.92);a('pherb',5.83,-1.2,.91);a('spices',4.31,-1.25,.91)
t=a('lf_tab',6.62,.95)
for x in(-.62,.10,.80):a('lf_din',6.62+x,1.68,yaw=D);a('lf_din',6.62+x,.22)
on(t,0,.76,0,'v5');on(t,-.6,.76,.1,'plates');lamp('lf_pul',6.05,.9,5,OC);lamp('lf_pul',7.2,.9,5,OC)
a('rugpc',6.9,4.15);a('lf_sf2',6.9,5.25,yaw=D,t=OX);c=a('lf_spo',6.9,4.05);on(c,.16,.47,.1,'books2',20);a('lf_arm',5.0,4.35,yaw=75,t=OL);a('lf_sid',8.25,5.35);a('lf_tlp',8.25,5.35,.57,D,OC);a('prubber',8.3,2.2)
a('easel',2.75,4.95,yaw=160);a('lf_prt',1.86,.55,yaw=W,t=CR);a('lf_bob',1.88,.35,1.32,W);a('globew',1.88,.85,1.32);s=a('lf_shl',1.85,1.90,yaw=W);shelf(s,(('books','books2','books'),('lf_bo3','books','books2'),('books2','booken','v5'),('books','books2','recds')));a('pmonst',4.6,5.15);lamp('lf_big',6.9,4.0,5);lamp('lf_cei',3.2,2.78,5);lamp('lf_cei',3.2,.4,5)
b=a('lf_bed',7.05,-4.68,t='#8a5a3c')
for x in(5.94,8.16):n=a('lf_nig',x,-5.53,t=CH);on(n,0,.59,0,'lf_tlp',0,OC)
a('lf_drs',8.39,-2.42,yaw=E,t=SG);a('rugj',7.0,-3.35);a('lf_gew',5.42,-2.3,1.8,W,wl=1);lamp('lf_pul',7.05,-3.1,6,SG)
a('lf_war',4.45,-4.85,yaw=W,t=OC);a('lf_rck',4.38,-2.25,yaw=W);a('lf_hok',5.30,-4.85,1.7,E,wl=3);a('lf_cei',4.7,-3.5,C1)
a('lf_van',1.93,-2.65,yaw=W);a('lf_mir',1.67,-2.65,1.62,W,wl=1);a('toilet',2.68,-3.24);a('tp',2.35,-3.45);a('shower',3.48,-3.08,yaw=E);a('towbar',3.55,-1.52,1.25,D,wl=2);a('bmat',2.55,-2.40,yaw=W);a('lf_cei',2.75,-2.5,C1)
# boiler room for the whole building
a('boilr',3.15,-5.38);a('wheat1',3.66,-4.30,yaw=E);a('epanl',4.0,-4.85,1.5,E,wl=3);a('usink',2.30,-5.44);a('wsoft',2.35,-4.02,yaw=D);a('smokd',2.8,-4.8,C1);a('broom',1.80,-5.5,yaw=W);a('lf_cei',2.8,-4.5,C1)
# upstairs landing
a('lf_clk',-1.55,1.1,U+1.9,W,wl=1);a('lf_con',-1.36,1.1,U,W);a('books',-1.36,.8,U+.85,W);a('psnake',-1.36,1.45,U+.85);a('lf_arm',-.75,5.10,U,165,t=OX);a('prubber',1.15,5.35,U);a('lf_sid',.15,5.35,U);a('lf_bnc',-1.30,-1.6,U,W);[a('lf_cei',x,z,C2) for x,z in((0,4.3),(-.6,1.0),(-.6,-1.6),(0,-4.7))];a('lf_ger',.15,5.35,U+.57);a('pfern',-1.1,-5.35,U)
# loft three, the big one: living room in front, a long table and the kitchen behind
a('rugpb',-6.55,3.55,U,W);a('lf_sof',-8.12,3.55,U,W,t=OX);t=a('lf_cof',-6.55,3.55,U,W);on(t,.25,.43,0,'booken');on(t,-.35,.43,0,'lf_vis',0,RD);a('lf_sf2',-6.35,5.28,U,D,t=OX);a('lf_arm',-6.6,1.85,U,10,t=BK);a('lf_flo',-8.25,5.35,U,40,t=OC);a('pfiddle',-8.2,2.15,U)
m=a('lf_med',-1.91,1.35,U,E,t=CH);on(m,0,.63,-.02,'tv');s=a('lf_shl',-1.85,-.45,U,E);shelf(s,(('books','books2','books'),('booken','lf_vis','books'),('books2','books','lf_bo3'),('globew','books2','books')));a('lf_tim',-1.67,4.95,U+1.6,E,RD,wl=3)
t=a('lf_tab',-6.95,-2.55,U,W)
for z in(-.72,0,.72):a('lf_din',-7.68,-2.55+z,U,W);a('lf_din',-6.22,-2.55+z,U,E)
on(t,0,.76,0,'pherb');on(t,.6,.76,0,'lf_ger');[a('lf_big',-6.95,z,C2) for z in(-3.25,-1.95)]
a('fridge',-2.10,-5.28,U,E);a('lf_drw',X,-4.50,U,E,t=NV);a('lf_snk',X,-3.75,U,E,t=NV);a('lf_bas',X,-3.0,U,E,t=NV);a('krange',-2.03,-2.32,U,E);a('lf_bas',X,-1.64,U,E,t=NV);a('lf_wsh',-1.67,-3.75,U+2.12,E,wl=3);a('hoodc',-1.67,-2.32,U+2.05,E,wl=3);a('kettle',-2.03,-2.45,U+.92,E);a('ct_bred',X,-1.62,U+.91,E);a('soapd',-1.80,-3.40,U+.91,E)
i=a('lf_isl',-3.70,-3.35,U,E,t=NV);on(i,.3,.93,0,'plates');[a('lf_stl',-4.40,z,U,W) for z in(-3.85,-2.90)];a('lf_lin',-3.70,-3.35,C2,W);lamp('lf_big',-6.55,3.5,11);lamp('lf_cei',-3.3,.6,11);a('ductr',-3.55,2.30,C2,W);a('pmonst',-8.0,-5.1,U);a('lf_gew',-1.67,2.35,U+2.15,E,wl=3)
# loft three: bedroom, closet, bathroom
a('rugpc',4.75,3.05,U);b=a('lf_bed',4.75,2.10,U,t='#3f4a45')
for x in(3.62,5.88):n=a('lf_nig',x,1.24,U,t=OC);on(n,0,.59,0,'lf_tlp',0,NV)
d=a('lf_drs',1.95,4.95,U,W,t=OC);on(d,-.35,.87,0,'v5');on(d,.30,.87,0,'books2');a('lf_mir',1.67,4.95,U+1.70,W,wl=1);a('lf_arm',7.95,5.02,U,-140,t=TN);a('tripod',8.25,2.15,U);a('lf_blu',8.66,1.7,U+1.7,E,wl=3);lamp('lf_pul',3.7,2.8,12,OC);lamp('lf_pul',6.0,2.8,12,OC)
a('lf_war',2.45,-1.28,U,t=SG);a('lf_rck',4.14,-.55,U,E);a('hamper',1.95,.60,U,W);a('lf_cei',3.0,-.3,C2)
a('tub',5.60,-1.12,U);a('lf_van',7.55,-1.34,U);a('lf_mir',7.55,-1.6,U+1.62,N,wl=0);a('toilet',8.32,.47,U,E);a('tp',8.5,.05,U);a('shower',5.04,.36,U,W);a('bmat',5.60,-.38,U);a('towbar',7.8,.88,U+1.25,D,wl=2);a('lf_cei',6.6,-.3,C2)
# studio: weaving, making, mending
t=a('lf_tab',5.0,-3.72,U)
for x in(-.55,.55):a('lf_stl',5.0+x,-2.95,U,D);a('lf_stl',5.0+x,-4.48,U)
on(t,-.75,.76,0,'lf_bob');on(t,.0,.76,.1,'lf_vis',0,GR);on(t,.7,.76,0,'lf_bo3');a('treadl',7.0,-5.42,U);d=a('lf_dsk',8.30,-3.65,U,E,t=GR);on(d,-.35,.765,0,'lap');on(d,.45,.765,-.12,'lf_tlp',0,RD);a('lf_din',7.62,-3.45,U,W);a('lf_prt',2.35,-1.91,U,D,t=RD);a('lf_ger',2.35,-1.91,U+1.32);s=a('lf_shl',3.60,-1.90,U,D);shelf(s,(('lf_bob','books'),('books','lf_bo3','books2'),('lf_bob','v5'),('books2','books')))
a('lf_blu',5.6,-1.72,U+1.75,D,wl=2);a('lf_clk',7.2,-1.72,U+1.9,D,wl=2);a('spinw',7.75,-2.35,U,-140);a('lf_trk',1.95,-3.2,U,W,t=OC);a('pfern',5.0,-5.45,U);lamp('lf_big',3.9,-3.7,15);lamp('lf_big',6.2,-3.7,15)
# loading dock and back landing
for x in(-3.55,3.55):a('lf_pln',x,6.46,t=CH)
a('lf_bnc',-3.4,7.35,yaw=D);a('lf_trk',4.72,7.35,yaw=-150,t=GR);a('lf_spo',2.55,7.15);a('dmat',0,6.35);a('dmat',-.80,-6.25);a('lf_pln',0.6,-6.75,t=CH)
LIT={'lf_cei'}
for r in L:
    if r[1] in LIT:r+=[1]   # lamps on where little daylight comes
H9={0:0,1:90,2:180,3:-90};Rm=[r[2:6] for r in factory.PLAN['rooms']]
for A,B,lo,hi,h in factory.PLAN['doors']:
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=factory.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;k='drglaw' if hi-lo>1.3 else 'drgla' if B in(17,15,12,10) else 'drpan';a(k,*((c,at) if w in(0,2) else (at,c)),y,H9[w],wl=w,t=DW if k=='drpan' else '#3a3230')
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(one='w_floor3',onebed='w_floor3',two='widep',twobed='widep',twocl='widep',three='w_floor3',threebed='w_floor3',threecl='w_floor3',studio='w_floor3',landing='w_floor3',lobby='polconc',onecl='polconc',mech='concr',onebath='hexa',twobath='hexa',threebath='slate').items():S[r+'.5']=[f,None]
BR=['brick',None];BW=['brickw',None]
P('one','#e9e6de');P('two','#f0ece2');P('three','#eae7df');P('onebed','#5b6670');P('twobed','#d9d2c3');P('threebed','#e6e2d8');P('studio','#efece4');P('lobby','#d8d6cf');P('landing','#e4e1d8');P('mech',BR);P('onecl','#e2e0da');P('twocl','#e2e0da');P('threecl','#e2e0da')
for r,ws in dict(one=(1,2),two=(2,3),three=(0,1,2),onebed=(0,1),twobed=(0,3),threebed=(2,3),studio=(0,3),landing=(2,),lobby=(1,)).items():P(r,BW if r in('two','twobed','studio') else BR,ws)   # the old outside walls, bare brick
for r in('onebath','twobath','threebath'):P(r,['subway',None])
for r in('one','onebed','two','twobed','three','threebed','studio'):S[r+'.4']=['widep','#c9a27a']   # the planks of the floor above
S['porch.5']=['concr',None];S['patio.5']=['concr',None]
S['ext.0']=BR;S['ext.1']=['paint','#7d8285'];S['ext.2']=['concr','#8a8d8f'];S['ext.3']=['ashlar','#aaa295'];S['ext.4']=['paint','#c4b9a2']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_factory.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
