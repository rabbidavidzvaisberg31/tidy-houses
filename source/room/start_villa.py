"""Furnishes the villa -> site/start_villa.json (things then settle onto whatever is under them)"""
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
# great room
f=a('firepl',-6.22,-1.95,yaw=W1);on(f,-.45,1.15,0,'v2');on(f,.45,1.15,0,'gold2');a('mirg',-6.5,-1.95,2.0,W1,wl=1);a('rugpr4',-3.9,-1.9,yaw=90);a('sofa3v',-3.9,-.35,yaw=W2,t='#a8542a');a('sofav',-3.9,-3.6,t='#c9a24a') if 0 else a('sofa2v',-3.9,-3.55,t='#3f5a73');a('coffo',-3.9,-1.95);a('books',-4.2,-1.95,.53);a('flrosw',-3.6,-1.95,.53);a('carm',-2.2,-2.6,yaw=-70);a('carm',-2.2,-1.3,yaw=-110);a('ccab',-1.2,-4.3,yaw=W3) if 0 else a('ccom',-3.4,1.9,yaw=W2);a('v5',-3.9,1.9,.79);a('tiff',-2.9,1.9,.79);a('paint2',-3.4,2.2,1.75,W2,wl=2);a('olive' if 0 else 'polive',-6.0,-4.5);a('ppalm',-1.6,-4.4);a('wheel',-3.7,-1.95,3.1);a('babyg',-2.0 if 0 else -5.5,1.15,yaw=30) if 0 else a('piano',-1.24,-.4+.05,yaw=W3);a('pstool',-1.85,-.35);a('pilvel',-4.6,-.4,.6,170,'#c9962e');a('pilvel',-3.2,-.4,.6,190,'#3f5a73');a('potcl',-6.2,.3) if 0 else a('gold1',-6.15,.4)
# entry hall
a('conso',1.65,-1.2,yaw=W3);a('flsun',1.68,-1.5,.95);a('brcan',1.68,-.8,.95);a('mirg',2.0,-1.2,1.95,W3,wl=3);a('chanl',.75,1.0,3.1);a('chanl',.95,-3.9,3.1);a('rugpb1',.75,.9,yaw=0) if 0 else a('rugrm2',1.15,.8,t='#7e9bad') if 0 else None;a('gallc',1.55,.1,yaw=W3) if 0 else None;a('umbst',1.8,2.0);a('polive',1.6,-4.55) if 0 else a('pfiddle',1.72,-3.3);a('dmat',.65,1.85)
# kitchen
G='#3f5a73';a('kbase2',3.0,-4.67,t=G);a('kdraw',3.75,-4.67,t=G);a('ksink',4.4,-4.67,t=G);a('kbase2',5.3,-4.67,t=G);a('krange',6.14,-1.95,yaw=W3);a('kbase2',6.17,-2.85,yaw=W3,t=G);a('kbase2',6.17,-3.77,yaw=W3,t=G);a('fridge',5.55,-1.62,yaw=W2) if 0 else a('fridge',2.62,-1.68+.0,yaw=W1);t=a('island',4.2,-2.95,t='#c9b08a') ;[a('wstool',x,-2.2) for x in(3.6,4.2,4.8)]
on(t,-.6,.9,0,'bowl');on(t,-.58,.96,.03,'orange' if 0 else 'apple');on(t,.5,.9,0,'board');on(t,.5,.93,0,'bread');a('brpot',6.1,-2.7,.92);a('jug',2.9,-4.7,.92);a('caniset',5.3,-4.75,.92);a('pherb',4.9,-4.78,.92);a('coffm',6.15,-3.7,.92,W3);a('knifb',3.75,-4.7,.92);a('indpl',3.6,-2.95,3.1);a('indpl',4.8,-2.95,3.1);a('shelfo',6.5,-4.35,1.6,W3,wl=3) if 0 else None;a('hpoth',2.6,-4.5,3.1)
# dining room
t=a('farmt',4.3,.6,t='#6b3f26');[a('dinch',x,z,yaw=y) for x,z,y in((3.6,-.15,0),(4.3,-.15,0),(5.0,-.15,0),(3.6,1.35,W2),(4.3,1.35,W2),(5.0,1.35,W2))];on(t,0,.76,0,'flrose');[on(t,x,.76,z,'placeset',yaw=0 if z>0 else 180) for x in(-.7,0,.7) for z in(.29,-.29) if x or 1];on(t,-.35,.76,0,'candst');on(t,.35,.76,0,'candst');a('chan3',4.3,.6,3.1);a('rugpb',4.3,.6);a('sideb',4.6,1.92,yaw=W2) if 0 else a('hutch',3.3,-.7) if 0 else a('sideb',6.2,1.55,yaw=W3);a('gold3',6.22,1.2,.84);a('v2',6.22,1.8,.84);a('panth',2.55,1.75) if 0 else None
# study
t=a('metald',-5.0,4.6,yaw=0) if 0 else a('desk',-5.2,4.3,yaw=W1);on(t,-.4,.76,0,'banker');on(t,.2,.76,.05,'lap');on(t,.5,.76,0,'pens');a('officec',-5.95,4.3,yaw=W1) if 0 else a('armch',-5.95,4.3,yaw=W1);a('booktall',-3.12,3.0+1.75,yaw=W3);a('booktall',-3.12,5.7,yaw=W3)
for z in(4.75,5.7):
    for j,y in enumerate((.10,.48,.86,1.24,1.62)):a(['bookr','ency','bookr2','bookr'][(j+int(z))%4],-3.12,z-.2,y+.03,-90);j%2 or a(['globew','v1','horse','gold1','eleph'][j],-3.12,z+.24,y+.03,-90)
a('rugpr2',-4.6,4.3,yaw=90);a('recln',-3.6,3.0,yaw=-60) if 0 else None;a('chanl',-4.7,4.3,3.1);a('psnake',-6.15,5.9);a('globew',-5.35,4.75,.76) if 0 else None
# guest bathroom, pantry and laundry
a('vanity',6.2,2.95+.3,yaw=W3,t='#3f5a73');a('mirr',6.5,3.25-.0,1.6,W3,wl=3) if 0 else None;a('toilet',6.15,4.35,yaw=W3);a('tp',6.3,4.8);a('towbar',4.1,3.7,1.25,W1,wl=1);a('flush',5.3,3.7,3.1);a('pfern',4.45,2.7) if 0 else None;a('pump',6.25,2.9,.86);a('towelr',6.25,3.6,.86)
a('washer',4.45,5.5,yaw=W1) if 0 else a('washer',6.15,5.45,yaw=W3);a('dryer',6.15,6.95-.05,yaw=W3) if 0 else a('dryer',4.45,6.85,yaw=W1);a('pshelf',4.32,5.85 if 0 else 6.0,yaw=W1) if 0 else a('pantry',4.42,5.95,yaw=W1,t='#f4f2ec');a('deterg',6.2,5.45,.86);a('lbask',4.45,6.85,.86);a('flush',5.3,6.2,3.1);a('basket',6.15,6.85)
# courtyard
for x,z in((-2.35,6.1),(3.5,2.8)):a('polive',x,z)
t=a('bistro',-1.3,4.9);a('foch',-1.95,5.0,yaw=80);a('foch',-.65,4.7,yaw=-80);on(t,0,.72,0,'flsun');a('fbox',-1.8,2.65,t=None);a('fbox',2.4,2.65);a('potcl',1.6,2.75);a('potcl',-.4,2.75);a('plav',1.6,3.2);a('trellis',-2.45,3.9 if 0 else 3.55,yaw=W1) if 0 else None;a('lantn',2.1,4.4);a('dmat',.65,2.75);a('topiary',-.75,6.0) if 0 else a('boxball',-.75,6.05);a('boxball',1.95,6.05)
# loggia
a('osofa3',-4.2,-5.65);a('olounge',-5.9,-7.0,yaw=70);a('olounge',-2.5,-7.0,yaw=-70);a('ocoff',-4.2,-7.0);a('lantn',-4.2,-7.0,.40);t=a('odine',3.2,-6.9);[a('ochair',x,z,yaw=y) for x,z,y in((2.7,-7.55,0),(3.7,-7.55,0),(2.7,-6.2,W2),(3.7,-6.2,W2))];on(t,0,.73,0,'fltuy');a('ppalm',5.8,-5.9);a('plav',1.7,-5.5);a('plav',-6.3,-5.5);a('diya',-4.2,-7.0,3.0);a('diya',3.2,-6.9,3.0);a('hspid',.65,-8.0,3.0);a('fanrat',0,-6.9,3.0) if 0 else None
# ---- upstairs
Y=3.45
a('hcons',1.8,-.6,yaw=W3);a('v5',1.8,-.9,.82);a('tlamp',1.8,-.3,.82,t='#e3c9a4');a('gallw',2.0,-.6+.0,1.6,W3,wl=3);a('chanl',.95,-.8,2.8);a('flush',.65,-4.3,2.8);a('rugpb5',1.2,-1.2,yaw=90);a('panth',1.55,-4.6);a('chaise',.6,1.7,yaw=W2) if 0 else None
a('canop',-5.38,.1,yaw=W1,t='#efe3d3');a('nightc',-6.25,1.4,yaw=W1);a('nightc',-6.25,-1.2,yaw=W1);a('tiff',-6.25,1.4,.71);a('tiff',-6.25,-1.2,.71);a('rugpc4',-4.6,.1,yaw=90);a('ubench',-3.9,.1,yaw=90);a('ccom',-3.3 if 0 else -4.0,-2.3) if 0 else a('gcom',-4.0,-2.25);a('mirg',-3.1+.0,-2.6,1.6,0,wl=0) if 0 else a('jewel',-3.8,-2.3,1.22);a('chanc',-3.7,-.2,2.8);a('wingc',-1.5,-1.9,yaw=-45,t='#3f5a73') if 0 else a('wingc',-1.45,.2,yaw=-75,t='#c9a24a');a('pfiddle',-6.1,1.8) if 0 else a('psnake',-1.25,-2.25)
c=a('closet',-5.4+.0,-4.72,t=F) if 0 else a('closet',-4.2,-3.9,yaw=W3,t=F)
for x,i_,t in((-.78,'hgown','#3f5a73'),(-.67,'hsund','#c9a24a'),(-.56,'hblaz','#3b3a3a'),(-.45,'hcard','#efe3d3'),(.36,'hshirt','#f4f2ec'),(.45,'hshirt','#c78f7c'),(.56,'hblaz','#57413a'),(.67,'htrou','#6b5a48'),(.78,'hgwood','#e2b98a')):hung(c,x,i_,t,1.71)
on(c,0,.43,0,'tees');on(c,0,.77,0,'sweat',t='#c78f7c');on(c,0,1.11,0,'jeans');on(c,0,1.45,.02,'gbox');a('mirf',-6.2,-4.7,yaw=35);a('stott',-5.4,-4.2,t='#c78f7c') if 0 else a('pouf',-5.4,-4.3,t='#c78f7c');a('flush',-5.3,-3.85,2.8);a('shoecb',-6.35,-3.1+.1,yaw=W1)
a('tub',-1.75 if 0 else -1.85,-4.45);a('vanity',-3.45,-3.9,yaw=W1,t='#6b3f26');a('mirw',-3.78,-3.9,1.5,W1,wl=1);a('toilet',-1.25,-3.05,yaw=W3);a('tp',-1.05,-3.5);a('pump',-3.5,-3.6,.86);a('towelr',-3.5,-4.3,.86);a('bmat',-2.3,-3.7);a('flush',-2.3,-3.85,2.8)
a('daybed',4.2,-.6 if 0 else -.62);a('pillin',3.6,-.65,.6,8,'#c78f7c');a('rugrm',4.3,.9,t='#c78f7c');a('desk',6.15,1.65-.2,yaw=W3) if 0 else a('vanityt',2.4,.4,yaw=W1) if 0 else a('desk',2.48,.25,yaw=W1);a('dchair',3.1,.25,yaw=W3);a('dlamp',2.45,-.15,.76);a('lap',2.45,.35,.76,90);a('drump',4.3,.6,2.8);a('ntable',2.75,-.8);a('mushl',2.75,-.8,.55);a('beanb',5.9,1.6,yaw=-140,t='#c9a24a');a('art1',2.12,.25,1.6,W1,wl=1);a('booklow',3.2 if 0 else 2.95,1.95,yaw=W2);a('bookr',2.7,1.95,.8,180);a('v4',3.3,1.95,.8)
a('shower',3.85,-4.45);a('vanity',2.45,-2.6,yaw=W1,t='#8fa08d');a('mirr',2.12,-2.6,1.55,W1,wl=1);a('toilet',4.05,-2.9,yaw=W3);a('tp',4.2,-2.4);a('flush',3.25,-3,2.8);a('bmat',3.2,-3.5);a('hamper',4.1,-1.55,yaw=W3)
a('rail',5.5,-4.65);a('drawc',4.85,-2.6,yaw=W1);a('suitcase',6.2,-4.4,yaw=-90);a('flush',5.5,-3,2.8);a('shoer',6.25,-2.6,yaw=W3);a('hat',6.25,-2.6,.5) if 0 else None
# roof terrace
a('slounge',-5.7,4.2,yaw=0);a('slounge',-4.6,4.2,yaw=0);a('oside',-5.15,3.5) if 0 else a('oside',-5.15,4.9);a('polive',-3.3,5.7);a('fbox',-5.3,5.95 if 0 else 5.9,yaw=W2) if 0 else a('plav',-6.2,5.8);a('potcl',-3.2,2.8);a('lantn',-5.15,4.9,.46)
# ---- wine cellar
Y=-2.7
t=a('rtab2',3.6,-.6);[a('msto2',3.6+.8*math.sin(q),-.6+.8*math.cos(q)) for q in(.5,2.6,4.7)];on(t,0,.7,0,'gobl');a('candst',3.85,-.75,.7);a('oldbk',2.2,-3.85);a('oldbk',3.7,-3.85);a('oldbk',5.2,-3.85)
for x in(2.2,3.7,5.2):
    for j,y in enumerate((.35,.85,1.35)):
        a(['crate','brpo2','jar'][(j+int(x))%3],x-.2,-3.85,y);a(['v1','gold2','jarl'][(j+int(x))%3],x+.35,-3.85,y)
a('trech',5.9,1.6,yaw=-120);a('gallt',5.0,1.85,yaw=W2);a('bucke',6.1,-2.6);a('carvp',3.6,2.2,1.5,W2) if 0 else None;a('hutch',2.4,1.8,yaw=W2) if 0 else a('smtab',2.2,1.9,yaw=W2);a('oill',2.2,1.9,.54)
for x,z in((1.4,-1.0),(3.6,-.6),(5.4,-2.2)):a('cage',x,z,2.35)
NR1=len(L);Y=0
for r in L:
    if r[1] in('cage','tiff','diya'):r.append(1)
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,t='#6b3f26'):a(id,x,z,yaw=H9[w],wl=w,t=t)
dr('drpan',.65,2.2,2);dr('drpan',2.06+.0,0,3) if 0 else None;dr('drpan',5.325,2.26,2);dr('drpan',5.3,5.06,2);dr('drpan',-4.95,2.26,2)
Y=3.45
dr('drpan',-.84,1.65,1);dr('drpan',-5.05,-2.66,0);dr('drpan',-2.45,-2.66,0);dr('drpan',2.06,1.65,3);dr('drpan',2.06,-3.95,3);dr('drpan',5.4,-1.14,0)
def W(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
FL=dict(great='terra',foyer='terra',kitchen='encst',dining='terra',study='w_floor2',powder='diamt',laundry='terra',gallery='w_floor2',suite='w_floor2',dress='w_floor2',sbath='traver',two='w_floor2',ubath='encau',closet='w_floor2',cellar='cobble')
for r,f in FL.items():S[r+'.5']=[f,None];S[r+'.4']=['paint','#f7f1e6']
P='#f3e6d0'
for r in('great','foyer','gallery'):W(r,['plast',P])
W('kitchen','#f6efe0');S['kitchen.0']=['zellige','#7e9bad'];W('dining',['plast','#d9a08c']);W('study','#3f5a73');W('powder',['encst',None],(0,));W('powder','#f3e6d0',(1,2,3));W('laundry','#f3ead8');W('suite',['plast','#e6cfae']);W('dress','#ecd9c4');W('sbath',['zellige','#c3cbbd']);W('two',['plast','#c9b0a0']);W('ubath',['square','#a9c7dc']);W('closet','#f3e6d0');W('cellar',['stonef' if 0 else 'brickb',None]);S['cellar.4']=['darkpl',None]
S['court.5']=['cobble',None];S['loggia.5']=['terra',None];S['loggia.4']=['cedar',None];S['roof.5']=['terra',None]
S['ext.0']=['stucco','#e9cfa6'];S['ext.1']=['stucco','#e9cfa6'];S['ext.2']=['rtile','#c2714b'];S['ext.3']=['stucco','#c9b99a'];S['ext.4']=['paint','#eddcbc']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_villa.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
