"""Furnishes the Craftsman -> site/start_craft.json (things then settle onto whatever is under them)"""
import json,math
from math import pi
L=[];S={};OAK=['w_floor0',None]
Y=0   # the floor being furnished
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    y+=Y
    q=[0,math.sin(math.radians(yaw)/2),0,math.cos(math.radians(yaw)/2)];L.append([len(L)+1,id,t,[x,y,z],math.radians(yaw),q,p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):   # in the host's own directions
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01-Y,math.degrees(e[4])+yaw,t)
def hang(h,px,t,py=1.71):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);x,z=e[3][0]+px*c,e[3][2]-px*s;w=e[4]+math.pi/2;a('coat',x-.035*math.sin(w),z-.035*math.cos(w),py-.47,t=t,p=h);L[-1][4]=e[4];L[-1][5]=[0,math.sin(w/2),0,math.cos(w/2)]
HS={e['id']:e['hs'] for e in json.load(open('site/catalog.json')) if 'hs' in e}
def hung(h,px,id,t,py=1.7125,pz=0):   # clothes on a hanger, on the rod of a closet
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);w=e[4]+math.pi/2;x,y,z=HS[id];X,Y_,Z=x,-z,y;C_,S_=math.cos(w),math.sin(w)   # flat to upright, then turned across the rod
    a(id,e[3][0]+px*c-(X*C_+Z*S_),e[3][2]-px*s-(-X*S_+Z*C_),py-Y_,t=t,p=h);k=math.sqrt(.5);L[-1][4]=e[4];L[-1][5]=[k*math.cos(w/2),k*math.sin(w/2),-k*math.sin(w/2),k*math.cos(w/2)]
F='#f4f2ec';B='#7f927f'

W0,W1,W2,W3=0,90,180,-90   # facing away from each wall
# living room: hearth on the left wall between the high windows
f=a('firepl',-6.22,2.7,yaw=W1);on(f,-.5,1.15,0,'gold4');on(f,0,1.15,0,'mantc');on(f,.45,1.15,0,'brlan');a('paint2',-6.5,2.7,1.75,W1,wl=1)
a('booklow',-6.25,1.35,yaw=W1);a('bookr',-6.25,1.1,.8,90);a('v2',-6.25,1.65,.8);a('booklow',-6.25,4.1,yaw=W1);a('bookr2',-6.25,3.9,.8,90);a('tiff',-6.25,4.35,.8)
a('rugg4',-3.9,2.7,yaw=90,t='#c98f5a');a('sofa_a',-3.9,1.35) if 0 else a('sofa',-3.95,4.25,yaw=W2,t='#5f7a6c');a('pillin',-4.6,4.2,.5,170,'#c9962e');a('pillin',-3.3,4.2,.5,190,'#a85a48');a('teddy',-2.2,2.0,yaw=-110) if 0 else a('recln',-2.35,1.75,yaw=-60);a('rocker',-5.2,1.25,yaw=25);a('coffee',-3.95,2.75);a('books',-4.1,2.75,.46);a('pbons',-3.75,2.65,.46);a('tripod',-5.9,4.75) if 0 else a('flamp',-2.6,4.55);a('chanl',-3.5,2.7,2.75);a('psnake',-.95,4.7);a('halltr',-.75,1.0,yaw=W3) if 0 else a('bench',-1.4,.7);a('hooks',-1.35,.4,1.5,0,wl=0) if 0 else a('frame_wood',-1.1,.4,1.6,0,wl=0);a('umbst',-.75,.7);a('dmat',-1.42,4.6)
# dining room
t=a('dtable',1.65,2.7);[a('dchair',x,z,yaw=y) for x,z,y in((1.15,1.95,0),(2.15,1.95,0),(1.15,3.45,W2),(2.15,3.45,W2),(.35,2.7,W1),(2.95,2.7,W3))]
[on(t,x,.75,z,'placeset',yaw=0 if z>0 else 180) for x in(-.5,.5) for z in(.27,-.27)];on(t,0,.75,0,'bowl');on(t,.03,.81,0,'apple');a('rugj4',1.65,2.7) if 0 else a('rugb',1.65,2.7,t='#a85a48');a('sideb',3.3,1.2,yaw=W3) if 0 else a('buffet',2.6,.7,t='#6b3f26');a('v5',2.1,.7,.88);a('brcan',3.1,.7,.88);a('plates',2.6,.7,.88);a('wheel',1.65,2.7,2.75);a('hutch',3.2,3.0,yaw=W3) if 0 else a('dispsh',3.35,1.7,yaw=W3) if 0 else a('panth',3.15,4.6);a('frame_hills',3.6,2.7,1.95,W3,wl=3) if 0 else a('gallw',3.6,2.7,1.98,W3,wl=3) if 0 else None
# kitchen
G='#8fa08d';a('kbase',-.24,-4.67,t=G) if 0 else a('fridge',-.05,-3.6,yaw=W1) if 0 else None
a('kdraw',1.15,-4.67,t=G);a('ksink',1.92,-4.67,t=G);a('kbase2',2.82,-4.67,t=G);k_=a('kbase2',3.26,-3.95,yaw=W3,t=G) if 0 else None;a('krange',3.24,-2.0+.4,yaw=W3);a('kbase2',3.27,-2.5,yaw=W3,t=G);a('kbase2',3.27,-3.42,yaw=W3,t=G);a('khood',3.6,-1.6,1.9,W3,wl=3) if 0 else None;a('fridge',-.12,-2.5,yaw=W1);a('pantry',-.26,-1.45,yaw=W1,t=G);a('hutch',.0,-.4) if 0 else None
a('coffm',3.25,-3.6,.92,W3);a('toast',3.25,-3.1,.92,W3);a('knifb',3.25,-2.6,.92,W3);a('caniset',2.7,-4.75,.92);a('fltuy',1.2,-4.75,.92);a('cutlc',3.0,-4.7,.92);a('board',3.2,-2.35,.92,90);a('kettle',3.2,-1.5,.92)
t=a('farmt',1.1,-2.3);[a('pnch1',x,z,yaw=y) for x,z,y in((.55,-3.0,0),(1.65,-3.0,0),(.55,-1.6,W2),(1.65,-1.6,W2))];on(t,0,.77,0,'flsun');on(t,.4,.77,.12,'mug');a('chanl',1.1,-2.3,2.75);a('rugw5' if 0 else 'rugrb2',1.1,-2.3);a('clock',-.58,-3.9,1.9,W1,wl=1) if 0 else a('clock',2.2,.28,1.9,W2,wl=2);a('trashp',3.35,-1.05,yaw=W3);a('broom',-.35,-.15) if 0 else None;a('calen',-.58,-.45,1.6,W1,wl=1)
# back hall
a('hcons',-2.05,.1,yaw=W2) if 0 else None;a('halltr',-2.72,-.1,yaw=W1) if 0 else a('rugs5',-2.35,-2.2,yaw=90,t='#a85a48');a('hooks',-2.9,-2.1,1.6,W1,wl=1);a('coat',-2.88,-2.25,1.1,W1,'#3a4659',1) if 0 else None;a('boots-0',-1.0,-4.8) if 0 else None;a('flush',-2.35,-1.3,2.75);a('flush',-2.35,-4.4,2.75);a('frame_tree',-2.9,-3.6,1.6,W1,wl=1);a('shoecb',-2.0,.14,yaw=W2) if 0 else None
# bedroom, closet, bathroom
a('platf',-4.7,-3.0,yaw=W2,t='#5f7a6c') if 0 else a('bed',-4.75,-3.85,t='#8fa08d');a('nightc',-5.95,-4.7);a('nightc',-3.5,-4.7);a('tlamp',-5.95,-4.7,.71,t='#e3c9a4');a('tiff',-3.5,-4.7,.71);a('rugrb4' if 0 else 'rugs',-4.75,-2.95,yaw=90,t='#c98f5a') if 0 else a('rugb',-4.75,-3.3,t='#8fa08d');a('chest6',-3.3,-3.7,yaw=W3) if 0 else a('gcom',-4.6,-2.2,yaw=W2) if 0 else a('dresser',-6.24,-3.0,yaw=W1,t='#8a5a3a');a('mirr',-4.45,-1.9,1.55,W2,wl=2);a('jewel',-6.2,-3.4,.87);a('photof',-6.2,-2.6,.87,90);a('chanl',-4.75,-3.2,2.75);a('psnake',-6.2,-4.7) if 0 else None
c=a('closet',-5.38,-.75,yaw=W3,t=F)
for x,i_,t in((-.78,'hcard','#8fa08d'),(-.66,'hblaz','#57413a'),(-.54,'hshirt','#f4f2ec'),(-.44,'hshirt','#c98f5a'),(.38,'hsund','#a85a48'),(.48,'hblaz','#3a4659'),(.60,'htrou','#6b5a48'),(.70,'hshirt','#a9c7dc'),(.80,'hgwood','#e2b98a')):hung(c,x,i_,t,1.71)
on(c,0,.43,0,'jeans');on(c,0,.77,0,'sweat',t='#c98f5a');on(c,0,1.11,0,'tees');on(c,0,1.45,.02,'gbox');a('shoer',-6.0,.05,yaw=W2) if 0 else a('basket',-6.25,.03);a('flush',-5.8,-.75,2.75)
a('tub',-4.55,-.62,yaw=W1) if 0 else a('shower',-4.45,-1.25,t=None);a('vanity',-4.68,-.25,yaw=W1,t='#6b3f26');a('mirw',-4.98,-.25,1.5,W1,wl=1);a('toilet',-3.4,-1.45) if 0 else a('toilet',-3.95,-.04,yaw=W2);a('tp',-3.6,.1);a('towbar',-3.02,-1.5,1.25,W3,wl=3);a('flush',-3.95,-.8,2.75);a('bmat',-3.75,-1.0,yaw=90);a('pump',-4.7,.1,.86);a('towelr',-4.7,-.6,.86)
# front porch
a('swing',-5.3,6.3,2.6) if 0 else a('osofa',-5.3,5.75,t='#8fa08d') if 0 else a('pnsof',-4.6,5.72);a('pillin',-5.3,5.7,.85,4,'#a85a48');a('pillin',-4.0,5.7,.85,-6,'#c9962e');a('rocker',-3.0,6.3,yaw=-40);a('oside',-3.7,6.5);a('brlan',-3.7,6.5,.47);a('potcl',-.55,5.5) if 0 else a('pfern',-.3,5.7);a('boxball',.35,6.7);a('hspid',-5.2,7.2,2.6);a('hspid',-3.4,7.2,2.6);a('dmat',-1.42,5.55);a('lantn',-.55,7.1);a('bell',-.62,5.14,1.35,0,wl=0) if 0 else None
# back deck
a('grill',3.0,-5.9,yaw=W2);t=a('odine',-1.4,-6.9);[a('ochair',x,z,yaw=y) for x,z,y in((-1.9,-7.55,0),(-.9,-7.55,0),(-1.9,-6.2,W2),(-.9,-6.2,W2))];on(t,0,.73,0,'fltuy');a('adir',2.6,-7.6,yaw=-140) if 0 else a('adir',2.8,-7.7,yaw=-60);a('oside',2.1,-8.0);a('fboxl',-3.0,-8.1) if 0 else a('pdais',-3.05,-5.5);a('raisedb',.9,-5.7,yaw=W2) if 0 else a('topiary',.0,-5.5) if 0 else a('boxball',1.5,-5.55);a('cooler',3.2,-6.9,yaw=W3)
# garage, unfinished
a('steelsh',9.3,3.0,yaw=W3);a('steelsh',9.3,4.2,yaw=W3)
for z in(3.0,4.2):
    for y,id in zip((.16,.72,1.28),('cardb','crate','toolb') if z<4 else ('pcrate','bucke','cardb')):a(id,9.3,z,y,90 if id in('cardb','crate') else -90)
w=a('wtab2',5.7,-.6);a('wtab2',4.6,-.6) if 0 else None;on(w,.3,.8,0,'toolb');on(w,-.3,.8,0,'jars');a('peg',5.7,-1,1.55,0,wl=0);a('msto2',5.7,.1);a('ladder',6.8,-.75) if 0 else a('ladder',9.2,-.5,yaw=-90);a('trcan',4.3,2.2,yaw=W1);a('bbat',4.05,1.3);a('bball2',4.15,1.6);a('fball',4.15,3.0);a('skate',4.2,3.7);a('broom2',4.1,.45,yaw=W1);a('surfb',4.05,4.75) if 0 else a('cooler',4.25,4.5,yaw=W1);a('washer',7.3,-.62);a('dryer',8.0,-.62);a('deterg',7.3,-.65,.86);a('lbask',8.0,-.62,.86)
for x in(5.7,7.8):a('cage',x,2.2,2.75)
# ---- basement
Y=-2.7
a('sofac',2.0,-.2,yaw=W3) if 0 else a('sofac',1.7,-.6,yaw=W2,t='#6d7f92');a('tvst',1.6,-4.72);a('tv',1.6,-4.72,.56);a('rugrb4' if 0 else 'rugs4',1.6,-2.6,t='#c98f5a');a('coffm2',1.6,-2.4);a('chess',1.6,-2.4,.41);a('beanb',.0,-3.6,yaw=70,t='#a85a48');a('wingc',-2.2,-4.3,yaw=40,t='#a85a48');a('barst',.3,1.6) if 0 else a('ktable',2.7,1.3) if 0 else a('booktall',3.1,2.0,yaw=W2) if 0 else a('bookw',2.7,1.95,yaw=W2);[a(i_,2.7+x,1.95,y,180) for i_,x,y in(('bookr',-.5,.06),('cam',0,.06),('bookr2',.5,.06),('eleph',-.5,.55),('ency',0,.55),('bball',.5,.55),('v4',-.5,1.03),('bookr',0,1.03),('horse',.5,1.03))];a('dartb',-.2,-5,1.6,0,wl=0);a('turnt',-.9,1.95,.82) if 0 else a('booklow',-.6,1.95,yaw=W2);a('turnt',-.8,1.95,.8,180);a('recds',-.3,1.95,.8,180)
for x,z in((-.0,-3.4),(1.8,-3.4),(.0,.4),(1.8,.4)):a('flush',x,z,2.35)
a('bedt',-5.2,-3.88,t='#c98f5a');a('ntable',-4.3,-4.75);a('mushl',-4.3,-4.75,.55);a('rugm',-4.4,-2.5) if 0 else a('rugrb',-4.0,-2.4,t='#8fa08d');a('desk',-3.35,-3.9,yaw=W3);a('lap',-3.35,-3.9,.76,-90);a('officec',-4.0,-3.9,yaw=W1) if 0 else a('dchair',-3.95,-3.9,yaw=W1);a('art1',-3.02,-3.9,1.6,W3,wl=3);a('chest6',-6.2,-1.5,yaw=W1);a('flush',-4.76,-2.9,2.35)
a('closet2' if 0 else 'rail',-5.6,.35,yaw=W2) if 0 else a('ladsh',-3.4,.4,yaw=W2);a('ubox',-5.9,.35,yaw=W2);a('cardb',-3.4,.4,.05) if 0 else None;c=a('rackn',-5.2,.35,yaw=W2);a('flush',-4.76,0,2.35)
a('shower',-5.95,2.3,yaw=W1);a('vanity',-4.6,1.16,t='#8fa08d');a('mirw',-4.6,.82,1.5,0,wl=0);a('toilet',-4.6,2.55,yaw=W2);a('tp',-4.1,2.7);a('flush',-4.7,1.9,2.35);a('bmat',-4.6,1.75);a('hamper',-3.5,2.6)
w=a('wtab2',2.6,4.6,yaw=W2) if 0 else a('lgtab',.0,4.55,yaw=W2) if 0 else a('wtab2',-.2,4.6,yaw=W2);on(w,.2,.8,0,'toolb');on(w,-.3,.8,0,'paints');a('peg',-.2,5,1.5,W2,wl=2);a('msto2',-.2,3.9);a('steelsh',3.25,3.6,yaw=W3)
for y,id in zip((.16,.72,1.28),('crate','cardb','pcrate')):a(id,3.25,3.6,y,90)
a('gallt',-2.4,4.6);a('suitcase',-2.4,3.6,yaw=80);a('dryrk',1.6,4.3) if 0 else a('ironb',1.7,4.55,yaw=W2);a('umbst',-2.7,2.7)
for x in(-1.0,1.8):a('cage',x,3.6,2.35)
NR1=len(L);Y=0
for r in L:
    if r[1] in('cage','tiff') or (r[1]=='flush' and (r[3][1]<0 or r[3][0]==-3.95)):r.append(1)
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,t='#7a4a2a'):a(id,x,z,yaw=H9[w],wl=w,t=t)
dr('drpan',-1.425,5,2,'#5f7a6c');dr('drpan',-2.96,-2.875,1);dr('drpan',-2.96,-.775,1);dr('drpan',3.6,-.325,3) if 0 else None;dr('drgla',.65,-5,0,'#5f7a6c')
dr('drgar',6.7,5,2,'#5f7a6c')
Y=-2.7
dr('drpan',-2.96,-2.975,1);dr('drpan',-2.96,1.55,1)
def W(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
FL=dict(living='w_floor1',dining='w_floor1',kitchen='check',hall='w_floor1',bed='w_floor1',closet='w_floor1',bath='hexa',garage='concr',den='loop',guest='loop',gcloset='loop',bbath='penny',shop='concr')
for r,f in FL.items():S[r+'.5']=[f,None];S[r+'.4']=['paint','#f3ecdd']
S['kitchen.5']=['cork',None];S['den.5']=['loop','#b9a88c'];S['guest.5']=S['gcloset.5']=S['den.5']
W('living','#c7c19a');W('dining','#a85a48' if 0 else '#b88a5a');W('hall','#ece0c4');W('kitchen','#f1e6c8');W('bed',['wleaf','#a9bba9']);W('closet','#ece0c4');W('bath',['subway','#e9e2d4']);W('den','#d9ccb0');W('guest','#a9b99a');W('gcloset','#ece0c4');W('bbath',['square','#c3cbbd']);W('shop',['brickb',None]);W('garage','#e4e0d6')
S['kitchen.0']=['subway','#c3cbbd'];S['shop.4']=['w_floor3',None];S['porch.5']=['silverd',None];S['porch.4']=['cedar',None];S['deck.5']=['cedar',None];S['drive.5']=S['ext.6']=['concr',None]
S['ext.0']=['shakes','#5f7a6c'];S['ext.1']=['shakes','#a98d6c'];S['ext.2']=['rslate','#6b5a4a'];S['ext.3']=['brickb',None];S['ext.4']=['paint','#e9dcc0']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_craft.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
