"""Furnishes the Victorian -> site/start_vic.json (things then settle onto whatever is under them)"""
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
# parlor
a('rugpr',-3.6,3.1,yaw=0);a('csofa',-3.9,2.0);a('carm',-5.15,3.75,yaw=110);a('wingc',-1.95,-1.8,yaw=-60,t='#7d3f4a');a('coffo',-3.75,3.3);a('teas2',-3.55,3.25,.53);a('teapo',-3.9,3.35,.53);a('books',-4.2,3.15,.53,20)
a('parlor',-1.72,1.85,yaw=W3);a('pstool',-2.4,1.85) if 0 else None;f=a('firepl',-5.72,2.92,yaw=W1);on(f,-.45,1.15,.0,'brcan');on(f,.45,1.15,.0,'brcan');on(f,0,1.15,0,'mantc');a('mirg',-6,2.92,2.0,W1,wl=1)
a('sidet',-5.55,1.35);a('tiff',-5.55,1.35,.53);a('grcl',-1.65,2.78,yaw=W3);a('chan3',-3.66,2.95,3.05);a('panth',-5.6,4.6);a('curtv',-6,2.0,1.3,W1,'#7d3f4a',1) if 0 else None;a('paint1',-1.9,.9,1.75,W0,wl=0);a('pillin',-4.4,2.03,.5,8,'#7d3f4a');a('pillin',-3.4,2.03,.5,-8,'#c9962e')
# bay window
a('chaise',-3.9,6.1,yaw=0) if 0 else a('smtab',-3.9,6.25);a('pfern',-3.9,6.25,.54);a('wst1',-4.85,6.3) if 0 else a('ottoman',-4.75,5.85,yaw=20);a('panth',-3.0,6.45)
# library
a('booktall',-4.95,-2.8);a('booktall',-4.0,-2.8);a('booktall',-3.05,-2.8);a('booktall',-2.1,-2.8)
for i,x in enumerate((-4.95,-4.0,-3.05,-2.1)):
    for j,y in enumerate((.10,.48,.86,1.24,1.62)):a(['bookr','ency','bookr2','bookr'][(i+j)%4],x-.2,-2.8,y+.03);((i+j)%3 and a(['globew','v1','horse','bust','photof','eleph','gold1'][(2*i+j)%7],x+.24,-2.78,y+.03))
d=a('metald' if 0 else 'desk',-2.05,-.5,yaw=W3);on(d,-.35,.75,.0,'banker');on(d,.1,.75,.05,'noteb');on(d,.42,.75,0,'cup');a('officec' if 0 else 'armch',-2.75,-.5,yaw=W1);a('rugpb',-3.75,-1.0,yaw=0);a('ottoman',-4.55,-.55,yaw=30);a('wingc',-5.25,-.75,yaw=70,t='#2f4a43');a('sidet',-5.55,-1.55);a('oill',-5.55,-1.55,.53);a('globew',-2.35,-.1,.76) if 0 else None;a('chan2',-3.66,-1.1,3.05);a('paint2',-6,-1.1,1.75,W1,wl=1);a('grcl',-1.62,.42,yaw=W3) if 0 else a('gcom',-1.65,-2.25,yaw=W3) if 0 else None
# downstairs bathroom
a('tub',-5.05,-4.45);a('vanity',-3.8,-3.42,yaw=W2,t='#2f4a43');a('mirw',-3.8,-3.12,1.55,W2,wl=2);a('toilet',-2.75,-4.62);a('tp',-2.3,-4.85);a('hamper',-1.7,-4.75) if 0 else a('pfern',-1.7,-4.7);a('towbar',-2.6,-3.12,1.25,W2,wl=2);a('flush',-3.66,-4.0,3.05);a('bmat',-4.6,-3.85);a('towelr',-3.45,-3.4,.86,t='#efece6');a('pump',-4.2,-3.42,.86)
# front hall
h_=a('conso',.86,1.55,yaw=W3);on(h_,-.45,.95,0,'tiff');on(h_,.4,.95,0,'flrose');on(h_,0,.95,.05,'ringd');a('ovmir',1.2,1.55,1.85,W3,wl=3);a('halltr',.95,-.3,yaw=W3);a('hat',.95,-.55,1.62) if 0 else None;a('umbst',.95,-1.15);a('rugj5',.55,1.2,yaw=90) if 0 else a('rugpc',.52,3.6,yaw=90) if 0 else a('dmat',0,4.55);a('chanl',.55,3.9,3.05);a('flush',.5,-.9,3.05);a('gallc',.85,.55,yaw=W3);a('polive',.85,-4.55);a('paint1',1.2,-1.9,1.7,W3,wl=3)
# dining room
t=a('dtable',3.66,2.75,yaw=0)
for x in(3.1,4.25):a('dchair' if 0 else 'cstool' if 0 else 'dinch',x,2.0,yaw=0);a('dinch',x,3.5,yaw=W2)
a('dinch',2.3,2.75,yaw=W1);a('dinch',5.02,2.75,yaw=W3);on(t,0,.75,0,'flrose')
for x in(-.55,.6):[on(t,x,.75,z,'placeset',yaw=0 if z>0 else 180) for z in(.27,-.27)]
for x in(-.28,.3):on(t,x,.75,0,'candst')
a('hutch',5.6,.85,yaw=0) if 0 else a('hutch',4.55,.78);a('buffet',1.62,.95+.1,yaw=W1,t='#6b3f26') if 0 else a('sideb',5.66,2.7,yaw=W3);a('brcan',5.7,2.35,.84);a('gold3',5.7,3.0,.84);a('chan3',3.66,2.75,3.05);a('rugpr',3.66,2.75);a('paint2',1.32,1.3,1.7,W1,wl=1);a('panth',5.6,4.6);a('gold1',4.1,.75,.95) if 0 else None
# kitchen
r=a('estove',2.6,-4.62);k1=a('kbase2',3.4,-4.67,t='#8fa08d');k2=a('ksink',4.3,-4.67,t='#8fa08d');k3=a('kdraw2',5.2,-4.67,t='#8fa08d');a('fridge',5.6,.0-.12,yaw=W2);a('hutch',4.25,-.08,yaw=W2) if 0 else a('pncab2',4.6,-.1,yaw=W2);i=a('farmt',3.75,-2.3,yaw=90,t='#efece6');[a('wstool',x,z) for x in(3.0,4.5) for z in(-2.8,-1.8)]
on(i,0,.76,0,'bowl');on(i,.02,.82,.03,'apple');on(i,-.05,.82,-.04,'apple');on(i,-.7,.76,0,'bread');on(i,.6,.76,.1,'mixbo');a('kettle',2.5,-4.6,.88);a('caniset',3.3,-4.7,.92);a('teapo',3.65,-4.7,.92);a('standm',5.3,-4.7,.92);a('herb' if 0 else 'pherb',4.9,-4.75,.92);a('cage',3.75,-2.9,3.05);a('cage',3.75,-1.7,3.05);a('hpoth',5.5,-4.4,3.05);a('shelfo',1.32,-4.3,1.5,W1,wl=1);a('kbase2',1.7,-1.4,yaw=W1,t='#8fa08d');a('coffm',1.65,-1.6,.92);a('toast',1.65,-1.2,.92);a('kup2',1.32,-1.4,1.85,W1,'#8fa08d',1);a('trashp',1.6,-.45,yaw=W1);a('broom',1.6,-.02) if 0 else None
# front porch
a('pnben',2.4,5.62,yaw=0);a('pillin',2.1,5.6,.68,4,'#7d3f4a');a('rocker',4.5,6.0,yaw=-18);a('rocker',5.4,6.3,yaw=-50);a('oside',4.95,5.6);a('teas2',4.95,5.6,.47);a('hspid',1.9,6.9,2.8);a('hspid',3.6,6.9,2.8);a('hspid',5.2,6.9,2.8);a('fbox',-1.9,6.95) if 0 else a('pdais',-1.95,6.8);a('boxball',.95,5.55);a('boxball',-.95,5.55);a('dmat',0,5.6);a('chanl',0,6.2,2.8) if 0 else a('lantn',1.35,7.0)
# garden terrace
a('firep' if 0 else 'fotab',2.6,-7.2);[a('foch',2.6+.72*math.sin(q),-7.2+.72*math.cos(q),yaw=math.degrees(q)+180) for q in(.4,2.5,4.6)];a('birdb',-2.6,-9.0);a('raisedb',-5.2,-6.4);a('raisedb',-5.2,-8.2) if 0 else a('fboxl',-5.4,-9.6);a('obench',-2.6,-5.6,yaw=W2);a('topiary',-1.35,-5.55);a('topiary',1.35,-5.55);a('trellis',4.6,-5.4,yaw=W2);a('pdais',5.8,-9.6);a('boxball',5.9,-6.0);a('gnome',-4.0,-9.7,yaw=160);a('wcan',-4.3,-6.0);a('potcl',3.9,-9.6)
# ---- upstairs
Y=3.4
a('hcons',.98,1.1,yaw=W3);a('v5',.98,.8,.82);a('tlamp',.98,1.4,.82,t='#efece6');a('gallw',1.2,-.6,1.6,W3,wl=3);a('flush',.5,-.4,2.75);a('flush',0,3.8,2.75);a('wingc',-.6,4.4,yaw=140,t='#6d7f92');a('panth',.8,4.5);a('pbench',.0,-4.55) if 0 else a('trech',0,-4.6)
# main bedroom
a('canop',-3.66,2.1,t='#efe3d3');a('nightc',-5.0,1.2);a('nightc',-2.32,1.2);a('tiff',-5.0,1.2,.71);a('tlamp',-2.32,1.2,.71,t='#efece6');a('rugpc',-3.66,2.9);a('gcom',-5.68,2.95,yaw=W1);a('jewel',-5.7,2.7,1.22);a('perfum',-5.7,3.1,1.22);a('mirg',-6,2.95,1.95,W1,wl=1) if 0 else None;a('vanityt',-1.6,2.1,yaw=W3);a('vstool',-2.15,2.1,yaw=W1);a('stott',-3.66,3.6,t='#c79a96') if 0 else a('ubench',-3.66,3.55,t='#c79a96') if 0 else a('ubench',-3.66,3.55);a('chan3',-3.66,2.95,2.75);a('mirf',-1.6,4.6,yaw=-140);a('pfern',-5.6,4.6)
a('chaise',-3.9,6.15,yaw=0);a('sidet',-2.95,5.95);a('books',-2.95,5.95,.53);a('flush',-3.9,6.0,2.75)
# sewing room
s_=a('lgtab' if 0 else 'wtab2',-5.6,-1.1,yaw=W1);a('spinw',-2.0,-1.9,yaw=-40);a('daybed',-3.6,.3,yaw=W2);a('pillin',-4.2,.3,.6,175,'#c79a96');a('rugr',-3.9,-1.2,t='#eee6d8');a('dresser',-4.4,-2.72);a('clock' if 0 else 'fltul',-4.7,-2.75,.87);a('gbox',-4.1,-2.75,.87);a('carm',-4.7,-1.3,yaw=-80) if 0 else a('pnch1',-5.0,-1.1,yaw=W3);a('tees',-5.6,-.8,.81);a('sewbx' if 0 else 'jars',-5.6,-1.4,.81);a('cluster' if 0 else 'drump',-3.66,-1.1,2.75);a('ladsh',-2.9,-2.75);a('jars',-2.9,-2.72,1.2);a('gbox',-2.9,-2.7,.8);a('towel',-2.9,-2.7,.4)
# dressing closet
c=a('closet',-5.0,-4.72,t=F);c2=a('closet2',-5.68,-3.6,yaw=W1,t=F) if 0 else None
for x,i_,t in((-.78,'hgown','#7d3f4a'),(-.67,'hsund','#c79a96'),(-.56,'hblaz','#3a4659'),(-.45,'hcard','#efe3d3'),(.36,'hshirt','#f4f2ec'),(.45,'hshirt','#a9c7dc'),(.56,'hblaz','#57413a'),(.67,'htrou','#3b3a3a'),(.78,'hgwood','#e2b98a')):hung(c,x,i_,t,1.71)
on(c,-.1,.43,0,'tees');on(c,0,.77,0,'sweat',t='#8f9a8b');on(c,0,1.11,0,'jeans');on(c,0,1.45,.02,'gbox');on(c,-.55,1.85,0,'suitcase') if 0 else on(c,.55,1.85,0,'gbox');a('shoecb',-2.62,-4.82);a('hat',-2.62,-4.82,1.09);a('pouf',-3.6,-4.0,t='#c79a96');a('mirf',-1.75,-4.6,yaw=-45);a('flush',-3.66,-4.0,2.75);a('rackn',-5.0,-3.45,yaw=W2)
# second bedroom
a('bedt',2.42,.1,t='#c9d8de');a('bedt',4.88,.1,t='#c9d8de');a('ntable',3.65,-.8);a('oill',3.65,-.8,.55);a('rugm',3.65,2.6);a('toych',5.6,1.9,yaw=W3);a('bear',2.42,.1,.9);a('bunny',4.88,.1,.9);a('teepe',2.0,4.3) if 0 else a('sdesk' if 0 else 'schd',2.0,2.2,yaw=W1);a('booklow',3.2,4.75,yaw=W2) if 0 else a('horse',5.6,1.9,.65) if 0 else None;a('blocks',3.9,2.7);a('bookr',2.9,4.75) if 0 else None;a('booklow',4.7,-.86) if 0 else None;a('drump',3.66,2.2,2.75);a('trech',5.55,4.55,yaw=-45);a('globew',2.0,2.2,.9);a('easel',2.0,4.45,yaw=140);a('pnnig',4.7,4.65,yaw=W2)
# upstairs bathroom
a('tub',4.9,-4.4,yaw=W0);a('vanity',1.75,-4.0,yaw=W1,t='#f4f2ec') ;a('mirw',1.32,-4.0,1.5,W1,wl=1);a('toilet',2.75,-4.62);a('tp',2.35,-4.8);a('shower',5.45,-1.75,yaw=W2) if 0 else a('towbar',4.6,-1.2,1.25,W2,wl=2);a('pantry',2.6,-1.55,yaw=W2,t='#f4f2ec');a('hamper',3.5,-1.5,yaw=W2);a('towelr',1.75,-4.4,.86);a('pump',1.75,-3.6,.86);a('bmat',4.9,-3.4);a('rugr',3.6,-3.0,t='#a9b9bd');a('flush',3.66,-3.1,2.75);a('pfern',5.6,-1.65)
# ---- cellar, unfinished
Y=-2.7
a('washer',1.0,-3.25);a('dryer',1.7,-3.25);a('deterg',1.0,-3.25,.86);a('lbask',1.7,-3.2,.86);a('hgwire',2.3,-3.2) if 0 else None;a('dryrk',3.2,-2.9);s1=a('steelsh',5.7,-2.5+.0,yaw=W3);s2=a('steelsh',5.7,.4,yaw=W3)
for h,L_ in((s1,'cardb crate gbox'),(s2,'crate cardb toolb')):
    for y,id in zip((.16,.72,1.28),L_.split()):on(h,0,y,0,id)
w=a('wtab2',2.6,4.55,yaw=W2);on(w,-.2,.8,0,'toolb');on(w,.3,.8,0,'jars');a('peg',2.6,5.0,1.5,W2,wl=2);a('msto2',2.6,3.9);a('trech',5.4,4.4,yaw=-120);a('ladder',4.2,4.75,yaw=W2) if 0 else a('ladder',4.1,4.6,yaw=W2);a('umbst',.3,4.7);a('cooler',-.7,4.55,yaw=W2);a('pshelf',.95-.0,2.6,yaw=W1) if 0 else a('pshelf',5.75,-.9,yaw=W3) if 0 else None;a('suitcase',.2,3.9,yaw=20)
for x,z in((1.35,-2.2),(3.3,1.0),(2.6,3.9),(4.9,-1.0)):a('cage',x,z,2.35)
for r in L:
    if r[1] in('cage','banker','lantn') and (r[1]!='cage' or r[3][1]<0):r.append(1)
NR1=len(L);Y=0
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,t='#f4f2ec'):a(id,x,z,yaw=H9[w],wl=w,t=t)
dr('drpan',-1.33,-4.125,3);dr('drpan',1.33,-3.05,1);dr('drpan',2.55,.27,2);dr('drpan',0,4.99,2,'#7d3f4a');dr('drgla',0,-4.99,0,'#2f4a43')
Y=3.4
for x,z,w in((-1.33,3.65,3),(-1.33,-2.485,3),(-1.33,-4.125,3),(1.33,3.45,1),(1.33,-3.175,1)):dr('drpan',x,z,w)
def W(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
P=lambda c:['w_floor1',None]
FL=dict(parlor='basketw',bay='basketw',library='darkpl',bathd='encau',hall='basketw',dining='cherry',kitchen='check',landing='cherry',main='cherry',nook='cherry',sewing='w_floor3',closet='w_floor3',second='w_floor3',bathu='bwpenny',cellar='concr')
for r,f in FL.items():S[r+'.5']=[f,None];S[r+'.4']=['paint','#f7f6f3']
W('parlor',['wdamask','#c9b08a']);W('bay',['wdamask','#c9b08a']);W('library',['wregal','#2f4a43']);W('bathd',['wvine',None]);W('hall',['wregal','#a9b99a']);W('dining',['wdamask','#7d3f4a']);W('kitchen','#f1ead8');S['kitchen.0']=['subway','#ffffff'];W('landing',['wregal','#a9b99a']);W('main',['wdamask','#8fa08d']);W('nook',['wdamask','#8fa08d']);W('sewing',['wvine',None]);W('closet',['wregal','#c79a96']);W('second',['wstripe','#c9d8de']);W('bathu',['subway','#ffffff']);W('cellar',['brick',None])
S['cellar.4']=['darkpl',None];S['porch.5']=['pink','#8a9498'];S['porch.4']=['shiplap','#cfe0e4'];S['garden.5']=['herbrick',None]
S['ext.0']=['clap','#9db4bd'];S['ext.1']=['fscale','#d9a08c'];S['ext.2']=['rslate','#4f545c'];S['ext.3']=['brick',None];S['ext.4']=['paint','#f7f3ea']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_vic.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};print(len(L),{x[1] for x in L}-C)
