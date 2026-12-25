"""Furnishes the beach house -> site/start_beach.json (things then settle onto whatever is under them)"""
# after running this, compare with the last start_beach.json: its resting heights came from settle.py and are lost by a plain re-run. Move single things in the json instead.
import json,math
from math import pi
L=[];S={};OAK=['w_floor0',None]
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    q=[0,math.sin(math.radians(yaw)/2),0,math.cos(math.radians(yaw)/2)];L.append([len(L)+1,id,t,[x,y,z],math.radians(yaw),q,p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):   # in the host's own directions
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
def hang(h,px,t,py=1.71):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);x,z=e[3][0]+px*c,e[3][2]-px*s;w=e[4]+math.pi/2;a('coat',x-.035*math.sin(w),z-.035*math.cos(w),py-.47,t=t,p=h);L[-1][4]=e[4];L[-1][5]=[0,math.sin(w/2),0,math.cos(w/2)]
HS={e['id']:e['hs'] for e in json.load(open('site/catalog.json')) if 'hs' in e}
def hung(h,px,id,t,py=1.7125,pz=0):   # clothes on a hanger, on the rod of a closet
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);w=e[4]+math.pi/2;x,y,z=HS[id];X,Y,Z=x,-z,y;C_,S_=math.cos(w),math.sin(w)   # flat to upright, then turned across the rod
    a(id,e[3][0]+px*c-(X*C_+Z*S_),e[3][2]-px*s-(-X*S_+Z*C_),py-Y,t=t,p=h);k=math.sqrt(.5);L[-1][4]=e[4];L[-1][5]=[k*math.cos(w/2),k*math.sin(w/2),-k*math.sin(w/2),k*math.cos(w/2)]
F='#f4f2ec';B='#7f927f'
# living
a('rugw4',1.0,-2.45,yaw=0,t='#eee6d8');a('sofa',1.3,-.56,yaw=180,t='#efece6');a('coffee',1.1,-2.35);a('teddy',-.85,-3.2,yaw=66,t='#eee6d8');a('lounge',-.75,-1.75,yaw=104);a('arc',2.6,-.9,yaw=180);a('ptree',2.55,-4.75);a('sidet',-.18,-.5)
c=a('credenza',-2.92,-3.35,yaw=90);on(c,0,.68,0,'tv');on(c,-.95,.68,.02,'v1',t='#a9b3a4');on(c,.95,.68,.02,'bookr2');a('pillin',.55,-.62,.6,170,'#6d7f92');a('pillin',2.1,-.62,.6,190,'#8f9a8b');a('throw',1.35,-.6,.6,180,'#a9a39b');a('books',1.0,-2.3,.45,20);a('bowl',1.32,-2.52,.45);a('candle',.86,-2.55,.45,t='#efece6');a('mug',-.18,-.45,.55,t='#6d7f92');a('pouf',.25,-3.65,t='#b9a68c')
a('frame_sea',1.3,0,1.68,180,wl=2);a('pclimb',-2.8,-4.85);a('basket',-2.85,-1.75);a('fan5',1.1,-2.4,2.85);a('pfiddle',-2.75,-.35);on(c,.55,.68,.1,'photof',yaw=-8)
# kitchen: cooking wall, sink wall, island, dining
fr=a('fridge_o',3.62,-.40,yaw=180);k=a('kdraw',4.40,-.345,yaw=180,t=F);r=a('krange',5.09,-.36,yaw=180);k2=a('kbase',5.78,-.345,yaw=180,t=F);u1=a('kup_o',4.40,0,1.85,180,F,2);a('khood',5.09,0,2.0,180,F,2);u2=a('kup_o',5.78,0,1.85,180,F,2);on(r,-.2,.94,-.14,'pot',t='#26374a');on(r,.2,.94,.14,'pan',yaw=60);on(k,0,.9,-.05,'jarp');on(k,.17,.9,-.05,'jarc');on(k,-.17,.9,-.05,'jarr');on(k2,0,.9,-.05,'spices');on(k2,-.05,.9,.13,'board')
for id,x in(('kbase2',4.0),('kdraw2',4.905),('ksink',5.81),('kdish',6.565),('kbase2',7.32)):a(id,x,-4.88,t=F)
a('kettle',4.1,-4.9,.92,30);a('psucc',5.2,-4.98,.92);a('towelr',6.6,-4.85,.92,t='#efece6');a('plates',7.1,-4.9,.92,t='#efece6');a('bowls',7.45,-4.9,.92,t='#a9b3a4');a('lemon',4.72,-4.85,.92);a('lemon',4.8,-4.9,.92,40)
i=a('island',5.1,-2.6,t=B);on(i,-.4,.91,.0,'bowl');on(i,-.42,.98,.02,'apple');on(i,-.35,.98,-.04,'apple');on(i,.5,.91,.05,'pcal');on(i,-.75,.63,.2,'cbinl');on(i,-.25,.63,.2,'cbinl');on(i,.27,.63,.2,'bowls',t='#efece6');on(i,.8,.63,.2,'pot',t='#c9a66b');on(i,-.75,.38,.2,'wbasket');on(i,.3,.38,.2,'plates',t='#6d7f92');on(i,.8,.13,.2,'kettle')
for x in(4.45,5.1,5.75):a('bstool',x,-3.4,t='#efece6')
a('linear',5.1,-2.6,2.85);a('dtable',8.0,-2.6,yaw=90)
for x,y in((7.35,90),(8.62,-90)):
    for z in(-3.15,-2.1):a('dchair',x,z,yaw=y,t='#d9d2c5')
a('pend',8.0,-2.6,2.85);a('v2',8.0,-2.6,.76,t='#c9a08c');a('plates',7.85,-3.2,.76,t='#efece6');a('glass',8.1,-3.0,.76);a('glass',8.12,-2.15,.76);a('pmonst',3.6,-2.4)
def shelf(h,y,z,ids,w):
    for i,id in enumerate(ids.split()):on(h,-w/2+(i+.5)*w/len(ids.split()),y,z,id)
shelf(fr,.69,-.06,'strawb lettu carro',.66);shelf(fr,.964,-.06,'eggs leftov yogs',.72);shelf(fr,1.234,-.06,'chees butter jam mayo ketch',.7);shelf(fr,1.504,-.06,'milkj oj almond waterb soda1 soda1',.7);shelf(fr,.07,-.02,'icec icec2 peasf fpizza',.68)
shelf(u1,-.347,.17,'plates bowls',.5);shelf(u1,-.101,.17,'mug mug mug mug',.5);shelf(u1,.147,.17,'teapo caniset',.5);shelf(u2,-.347,.17,'glass glass glass mixbo',.52);shelf(u2,-.101,.17,'honey oliveo syrup cocoa',.5);shelf(u2,.147,.17,'teab granb',.5)
a('coffm',6.95,-4.95,.92);a('toast',3.72,-4.95,.92);a('fltul',6.0,-2.5,.92);a('hpoth',3.7,-4.3,2.85)
# main bedroom
a('rugw',-6.0,-1.95,yaw=90,t='#eee6d8');a('bed',-6.84,-1.95,yaw=90,t='#8f9a8b');
for z in(-3.12,-.78):n=a('ntable',-7.74,z,yaw=90,t='#ffffff');on(n,0,.55,0,'tlamp',t='#efece6')
a('alarm',-7.6,-2.98,.56,90);a('books2',-7.6,-.66,.56,80);d=a('dresser',-3.6,-3.3,yaw=-90,t='#ffffff');on(d,-.35,.87,0,'v3',t='#ffffff');on(d,.35,.87,0,'gbox');a('mirg',-3.32,-3.3,1.6,-90,wl=3);a('bench',-5.35,-1.95,yaw=90);a('throw',-5.35,-2.2,.47,90,'#a9a39b');a('rocker',-4.5,-4.4,yaw=-150);a('pleaf',-7.55,-4.75);a('fan3',-5.9,-2.2,2.85)
# closet
c=a('closet',-6.75,3.93,yaw=180,t=F)
for x,t in((.36,'#8f9a8b'),(.67,'#57524e')):hang(c,x,t)
for x,i,t in((-.78,'hsund','#e6c36a'),(-.67,'hgown','#26374a'),(-.56,'hskir','#c79a96'),(-.45,'hblaz','#a98d6c'),(-.36,'hshirt','#f4f2ec'),(.45,'hjean','#6f8fb3'),(.56,'hdenj','#8fa9c4'),(.78,'hgwood','#e2b98a')):hung(c,x,i,t,1.71)
on(c,-.1,.43,0,'tees');on(c,0,.77,0,'sweat',t='#c9a7a0');on(c,-.02,1.11,0,'jeans');on(c,0,1.45,.02,'gbox');on(c,0,.09,0,'cbinl');on(c,-.6,.09,0,'boots');on(c,.55,.09,0,'suitcase');on(c,-.55,1.85,0,'cbinl');on(c,.6,1.85,0,'basket')
w=a('wardr',-5.82,1.9,yaw=-90,t=F);a('shoer',-7.82,1.95,yaw=90);a('pouf',-6.95,2.2,t='#c9a7a0');a('mirf',-7.6,3.2,yaw=60);a('rugr',-6.9,2.1,t='#eee6d8')
# bathroom
v=a('vanity',-5.1,1.95,yaw=90,t='#5d7c93');a('mirw',-5.38,1.95,1.55,90,wl=1);on(v,-.42,.86,0,'pump',t='#efece6');on(v,.42,.86,0,'towelr',t='#efece6');on(v,.45,.98,0,'candle');a('tub',-4.15,3.7,yaw=180);a('toilet',-3.27,2.45,yaw=-90);a('tp',-3.1,2.02);a('towbar',-2.9,3.05,1.25,-90,wl=3);a('panth',-5.05,3.75);a('basket',-3.2,.4);a('towelr',-3.2,.4,.2,t='#8fa39a');a('globe',-4.1,2.0,2.85);a('rugr',-4.2,2.0,t='#eee6d8')
# entry
b=a('bench',-2.57,1.45,yaw=90);h=a('hooks',-2.78,1.45,1.65,90,wl=1);on(b,.05,.45,0,'tote');on(b,-.3,.18,0,'boots');on(b,.35,.18,0,'cbin');o=a('booklow',-.4,1.35,yaw=-90);on(o,.3,.77,0,'tlamp',t='#efece6');on(o,-.35,.77,0,'tray');on(o,-.35,.81,.0,'cards');on(o,0,.77,0,'v5');a('mirr',-.2,1.35,1.6,-90,wl=3);a('rugj',-1.5,2.35,yaw=90);a('pclimb',-.55,3.85);a('globe',-1.5,3.4,2.85)
# bedroom two
a('rugr',2.75,2.35,t='#c9a7a0');a('bedt',1.15,1.28,t='#c79a96');n=a('ntable',.22,.36,t='#ffffff');on(n,0,.55,0,'tlamp',t='#efece6');d=a('desk',4.56,2.75,yaw=-90);on(d,-.05,.76,.02,'lap');on(d,.45,.76,-.05,'dlamp');on(d,-.45,.76,-.1,'pens');on(d,-.5,.76,.12,'noteb');a('egg',3.75,2.75,yaw=90);k=a('booktall',2.45,.3,t='#ffffff');on(k,-.2,.08,0,'cbinl');on(k,.2,.08,0,'cbins');on(k,-.1,.46,0,'bookr');on(k,.25,.46,0,'ency');on(k,-.2,.85,0,'boom');on(k,-.2,1.25,0,'books');on(k,.2,1.25,0,'horse');on(k,0,1.64,0,'bookr2')
a('peg',3.4,.12,1.5,0,wl=0);a('uke',3.15,.4,yaw=20);a('fball',3.6,.5);a('frame_hills',-.08,1.5,1.6,90,wl=1);a('frame_tree',-.08,.85,1.6,90,wl=1);a('tee',2.2,2.6,yaw=30);a('jeans',2.7,3.1,yaw=-40);a('sweat',3.0,2.0,yaw=70);a('pouf',.6,3.65,t='#eee6d8');a('phones',1.5,3.2);a('pillin',1.2,.8,.7,0,'#efece6');a('fanbl',2.4,2.3,2.85);a('monit',4.68,2.45,.76,-90);a('strings',2.4,.12,2.45,0,wl=0);a('bear',1.0,.5,.75,20)
# laundry and pantry
a('washer',6.3,3.88,yaw=180);a('dryer',6.92,3.88,yaw=180);k=a('kbase2',7.68,3.88,yaw=180,t='#5d7c93');on(k,-.2,.9,0,'towel');on(k,.25,.9,0,'cbin');a('clean',6.3,3.85,.86);a('hamper',8.65,3.8);pt=a('pantry_o',8.68,.68,yaw=-90,t='#5d7c93')
p=a('pshelf',5.24,2.95,yaw=90)
for y,l in((.13,('pcrate','pcrate2')),(.52,('cbinl','cbinl')),(.91,('jarp','jarc','jarr','jar','jarl')),(1.3,('cereal','cereal2','cracker','pasta','jars')),(1.69,('bin','wbasket'))):
    for i,id in enumerate(l):on(p,-.5+(i+.5)*1.0/len(l),y,0,id)
on(p,.35,1.69,0,'pota');a('globe',7.0,2.2,2.85);a('steelsh',5.93,.42)
shelf(pt,.519,-.04,'flour sugar riceb pancm',.72);shelf(pt,.859,-.04,'cansn cansb cansv',.7);shelf(pt,1.199,-.04,'mac pbut honey pickl popc',.74);shelf(pt,1.539,-.04,'cereal cereal2 chips chips2',.74);shelf(pt,.128,-.04,'papert soda6 spark',.7);shelf(pt,1.879,-.04,'cbinl cbinl',.7)
for e in L:   # the front rooms stand forward of the hallway
    if e[3][0]>-2.84 and e[3][2]>.06:e[3][2]+=1.6
NR0=len(L)
# hallway
a('rugj5',1.6,.88);a('rugj5',5.9,.88);c=a('hcons',1.9,.30);on(c,-.4,.815,0,'tlamp',t='#efece6');on(c,.35,.815,0,'v3',t='#8fb8c4');on(c,.0,.815,.03,'bowl');on(c,-.3,.23,0,'basket');on(c,.3,.23,0,'cbinl');a('gallry',1.9,.12,1.62,0,wl=0);a('bench',5.35,.34,yaw=0);a('pillin',5.1,.32,.47,8,'#6d7f92');a('mirr',5.35,.12,1.6,0,wl=0);a('pleaf',8.62,.5);a('ledge',2.6,1.6,1.35,180,wl=2);a('flush',.3,.86,2.85);a('flush',3.4,.86,2.85);a('flush',7.4,.86,2.85);a('sneak',5.6,.34)
# back deck
a('osofa3',-3.0,-5.86,yaw=180,t='#efece6');c=a('ocoff',-3.0,-7.05);on(c,0,.38,0,'tray');on(c,.3,.38,.1,'lantn');a('olounge',-4.75,-7.0,yaw=90,t='#6d7f92');a('olounge',-1.25,-7.35,yaw=-90,t='#6d7f92');a('pillin',-3.8,-5.9,.5,175,'#3f6f97');a('hottub',-7.0,-7.4);a('oside',-5.65,-8.1);a('towel',-5.65,-8.1,.46)
a('slounge',1.2,-7.35,yaw=180,t='#efece6');a('slounge',2.9,-7.35,yaw=180,t='#efece6');a('oside',2.05,-6.95);a('umbb',2.05,-7.5,t='#4f95a3');a('surfb',7.1,-5.5,yaw=180,t='#8fb8c4');a('grill',5.05,-5.75,yaw=180);d=a('odine',7.6,-7.0,yaw=90)
for x,y in((6.9,90),(8.3,-90)):
    for z in(-7.5,-6.6):a('ochair',x,z,yaw=y,t='#efece6')
on(d,0,.74,0,'v2',t='#c9a08c');on(d,.55,.74,.0,'plates',t='#efece6');on(d,-.55,.74,.0,'bowl');a('fbox2',-1.0,-8.2);a('fboxl',3.7,-8.2);a('boxball',8.6,-5.75);a('boxball',-7.75,-5.75);a('cooler',6.2,-5.7,yaw=180,t='#8fb8c4')
# front patio
a('firep',-5.55,6.75)
for x,z,y,t in((-6.95,6.35,72,'#f4f2ec'),(-6.6,7.85,140,'#8fb8c4'),(-4.5,7.95,-140,'#f4f2ec'),(-4.05,6.5,-82,'#8fb8c4')):a('adir',x,z,yaw=y,t=t)
a('raisedb',-7.35,5.0);a('obench',-4.7,4.62);a('topiary',-3.2,5.82);a('birdb',-7.45,8.15);a('fbox',-3.95,8.35);a('spole',-5.5,8.45)
NR1=len(L)
# doors, closed; the side door of the entry has glass
H9={0:0,1:pi/2,2:pi,3:-pi/2}
def dr(id,x,z,w,t='#f4f2ec'):a(id,x,z,yaw=H9[w]*180/pi,wl=w,t=t)
dr('drlou',-6.725,.07,0);dr('drpan',-4.625,.07,0);dr('drpan',-2.85,.975,3);dr('drpan',4.39,1.67,0);dr('drpan',7.1,1.67,0);dr('drpan',4.95,2.65,3);dr('drgla',-2.85,5.025,3,'#26374a')
W=lambda r,c,ws=(0,1,2,3):[S.__setitem__(f'{r}.{w}',['paint',c] if isinstance(c,str) else c) for w in ws]
for r in('living','kitchen','bed','closet','bath','hall','teen','laundry'):W(r,'#f3f0e9');S[r+'.4']=['paint','#f7f6f3'];S[r+'.5']=OAK
S['kitchen.2']=['stack','#ffffff'];S['kitchen.0']=['stack','#ffffff'];S['bed.1']=['paint','#b9ccd3'];S['closet.5']=['loop','#cfc6b8'];S['closet.2']=['grass','#e6dfd2'];S['bath.5']=['hexa','#ffffff'];W('bath',['zellige','#8fb6c9'],(1,2));S['hall.1']=['shiplap','#ffffff'];S['hall.3']=['shiplap','#ffffff'];S['teen.0']=['wcoralr',None];S['laundry.5']=['check',None];S['laundry.0']=['wscal','#c9d8de'];S['living.1']=['slats',None]
W('hway','#f3f0e9');S['hway.2']=['shiplap','#ffffff'];S['hway.4']=['paint','#f7f6f3'];S['hway.5']=OAK;S['deck.2']=['shiplap','#ffffff'];S['deck.5']=['cedar',None];S['patio.0']=S['patio.3']=['shiplap','#ffffff'];S['patio.5']=['cobble',None]
json.dump(dict(nr=[e[0] for e in L[NR0:NR1]],i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_beach.json','w'));print(len(L),len({x[1] for x in L}))
