"""Furnishes the desert ranch -> site/start_ranch.json (things then settle onto whatever is under them; settled heights come from settle_ranch below)"""
import json,math
from math import pi
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    q=[0,math.sin(math.radians(yaw)/2),0,math.cos(math.radians(yaw)/2)];L.append([len(L)+1,id,t,[x,y,z],math.radians(yaw),q,p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
HS={e['id']:e['hs'] for e in json.load(open('site/catalog.json')) if 'hs' in e}
def hung(h,px,id,t,py=1.7125):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);w=e[4]+math.pi/2;x,y,z=HS[id];X,Y,Z=x,-z,y;C_,S_=math.cos(w),math.sin(w)
    a(id,e[3][0]+px*c-(X*C_+Z*S_),e[3][2]-px*s-(-X*S_+Z*C_),py-Y,t=t,p=h);k=math.sqrt(.5);L[-1][4]=e[4];L[-1][5]=[k*math.cos(w/2),k*math.sin(w/2),-k*math.sin(w/2),k*math.cos(w/2)]
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
TQ='#5f9a9b';CO='#d8784f';MU='#d9a441';CR='#e9e0cc';OL='#7d8a5a';PT='#9cc7c0'
# living and dining: the sofa faces the cone fireplace; the table stands by the glass, near the kitchen
a('rugg4',-1.55,.55,yaw=90,t=None);s=a('dsofa',.05,.55,yaw=E,t=TQ);a('dlnch',-2.0,2.35,yaw=165,t=MU);a('dlnch',-2.35,-1.15,yaw=20,t=MU);c=a('dcoff',-1.35,.55,yaw=W);on(c,-.18,.39,.0,'dbowl',t=TQ);on(c,.26,.39,-.02,'books',20)
a('dfire',-3.05,2.9,yaw=125,t=CO);a('dcone',.15,-.85);d=a('dside',.12,1.95);on(d,0,.50,0,'dtlam',t=CO)
h=a('dhifi',-1.3,3.32,yaw=D);on(h,.42,.75,0,'v5');a('recds',-.35,3.35,yaw=D);a('drays',-1.35,3.6,1.55,D,wl=2)
t=a('dtabl',1.75,-3.0,yaw=0);[a('ddinc',x,z,yaw=y,t=CO) for x,z,y in((1.3,-2.38,D),(2.2,-2.38,D),(1.3,-3.62,N),(2.2,-3.62,N))];on(t,0,.745,0,'bowl');on(t,.05,.80,.02,'lemon');on(t,-.05,.80,-.03,'lemon',50);a('dpend',1.45,-3.0,2.6,t=TQ);a('dpend',2.05,-3.0,2.6,t=CO)
k=a('dcred',3.12,.55,yaw=E);on(k,-.55,.70,0,'dtlam',t=TQ);on(k,.2,.70,.0,'v2',t=CO);on(k,.62,.70,.02,'v5');a('art0',3.4,.55,1.62,E,wl=3)
a('dplc',-3.1,-4.0,t=CR);a('dpla',3.0,-4.05,t=CO);a('dplp',3.0,2.0,t=TQ);a('pillin',.02,1.15,.45,-80,MU);a('pillin',.02,-.05,.45,-100,CO);a('sputnik',-1.3,.55,2.6);a('dmat',2.68,3.2)
# kitchen: along the two outside walls, a small round table by the door
F='#9cc7c0'
a('dfrid',3.95,-4.03,t=F)
for id,x in(('kbase2',4.82),('ksink',5.72)):a(id,x,-4.08,t='#f1efe6')
a('kdish',6.47,-4.05,t='#f1efe6');a('kdraw',6.89,-3.42,yaw=E,t='#f1efe6');r=a('drang',6.86,-2.72,yaw=E,t=F);a('kdraw',6.89,-2.02,yaw=E,t='#f1efe6');a('kbase2',6.89,-1.25,yaw=E,t='#f1efe6')
a('kup2',4.82,-4.4,1.5 if 0 else 1.85,N,'#f1efe6',0) if 0 else None;a('hoodu',7.2,-2.72,1.62,E,wl=3) if 0 else None
on(r,-.19,.905,-.12,'pot',t=CO);on(r,.19,.905,.16,'kettle');a('toast',4.62,-4.1,.92,0);a('coffm',5.0,-4.15,.92);a('standm',6.85,-1.15,.92,E,t=F);a('caniset',6.9,-3.4,.92,E);a('psucc',5.72,-4.27,.92) if 0 else None;a('board',6.85,-1.55,.92,E)
q=a('bistro',4.55,-1.65);[a('dstoo',4.55+.62*math.sin(w),-1.65+.62*math.cos(w),yaw=math.degrees(w)+180,t=CO) for w in(-1.2,.9,2.9)];on(q,0,.74,0,'bowls',t=TQ)
a('dclok',3.52,-2.6,1.75,W,wl=1);a('flush',5.4,-2.4,2.6);a('rugs1',5.7,-3.2,t=None)
# hall
a('dside',-4.95,2.1);a('dplp',-4.92,-2.1,t=MU) if 0 else None;a('dbull',-3.72,-.95,1.65,E,'#e9e0cc',wl=3);a('dbull',-3.72,.95,1.65,E,'#e9e0cc',wl=3);a('a_rocky' if 0 else 'frame_hills',-5.18,-1.35,1.55,W,wl=1);a('flush',-4.45,0,2.6);a('wphone',-5.18,1.15,1.4,W,wl=1) if 0 else a('phone',-4.95,2.1,.51)
# main bedroom: the bed stands under the high window
b=a('dbedd',-8.5,-3.02,yaw=W,t=CO)
for z in(-4.18,-1.70):n=a('dnigh',-9.36,z,yaw=W);on(n,0,.545,0,'dtlam',t=TQ)
a('rugr4',-7.6,-3.0,t='#e9e0cc');a('ddres',-6.55,-1.36,yaw=D);e=len(L);on(e,-.4,.8,0,'photof');on(e,.35,.8,.02,'jewel');a('mirr',-6.55,-1.1,1.55,D,wl=2);a('dbuck',-5.95,-3.85,yaw=-35,t=MU);a('dplc',-5.65,-1.55,t=TQ) if 0 else None;a('fan3',-7.45,-2.75,2.6);a('dplp',-9.25,-4.1,t=TQ) if 0 else None;a('throw',-7.55,-3.02,.55,90,TQ)
# closets
c=a('closet',-3.98,-3.46,yaw=E,t='#f4f2ec')
for x,i,t in((-.78,'hsund',MU),(-.67,'hgown',TQ),(-.56,'hskir',CO),(-.45,'hblaz','#a98d6c'),(-.34,'hshirt','#f4f2ec'),(.45,'hjean','#6f8fb3'),(.56,'hdenj','#8fa9c4'),(.67,'hknit',OL)):hung(c,x,i,t,1.71)
on(c,-.1,.43,0,'tees');on(c,0,.77,0,'sweat',t=CO);on(c,0,1.11,0,'jeans');on(c,-.55,1.85,0,'cbinl');on(c,.55,.09,0,'suitcase');on(c,-.6,.09,0,'boots');a('flush',-4.60,-3.46,2.6);a('hamper',-5.0,-2.85) if 0 else None
a('rail',-3.98,3.05,yaw=E);a('steelsh',-4.45,3.4,yaw=D) if 0 else None;a('sneak',-3.98,2.85,yaw=E);a('flush',-4.45,3.05,2.6)
# main bathroom, hall bathroom
v=a('vanity',-8.55,.68,yaw=D,t='#7f4f33');a('mirw',-8.55,1.0,1.55,D,wl=2);on(v,-.42,.86,0,'pump',t=TQ);on(v,.42,.86,0,'towelr',t=CO);a('shower',-9.06,-.44,yaw=W) if 0 else a('shower',-8.02,.46,yaw=E) if 0 else None;a('toilet',-9.25,-.05,yaw=W);a('tp',-9.52,-.62,.7,W) if 0 else None;a('dplp',-7.85,-.70,t=TQ) if 0 else a('pcact',-7.75,.72);a('towbar',-7.5,.1,1.25,E,wl=3);a('flush',-8.55,0,2.6);a('rugr1',-8.5,.02,t=CO)
u=a('tub',-6.9,.03,yaw=W);v=a('psink' if 0 else 'vanity',-5.62,-.33+.72 if 0 else .33,yaw=E,t='#7f4f33') if 0 else a('toilet',-6.0,.62,yaw=D);a('mbasn' if 0 else 'cbvan' if 0 else 'vanity',-5.63+.0,-.12+.9 if 0 else -.4,yaw=E,t='#7f4f33') if 0 else None;a('towelr',-6.4,.75) if 0 else None;a('flush',-6.35,0,2.6);a('rugr1',-6.1,-.1,t=TQ);a('towbar',-6.35,-.98,1.25,N,wl=0)
# bedroom two: a teen's room
b=a('bedt',-9.0,2.42,yaw=W,t=TQ) if 0 else a('bedt',-8.45,2.95,yaw=W,t=MU);n=a('dnigh',-9.36,1.9,yaw=W);on(n,0,.545,0,'dtlam',t=CO);k=a('ddesk',-6.45,1.45,yaw=N);on(k,-.2,.76,0,'lap');on(k,.42,.76,-.08,'pens');a('dbuck',-6.5,2.12,yaw=D,t=CO);a('dtall',-7.72,1.38,yaw=N);a('boom',-7.72,1.4,1.19);a('rugsun',-7.0,2.6);a('uke',-5.7,3.35,yaw=20) if 0 else a('grandl' if 0 else 'uke',-9.4,1.42,yaw=70);a('flush',-7.45,2.4,2.6);a('art1',-7.55,1.12,1.75,N,wl=0) if 0 else a('art2',-6.45,1.12,1.6,N,wl=0);a('fball',-6.95,3.3)
# laundry
a('washer',5.86,3.26,yaw=D);a('dryer',6.50,3.26,yaw=D);a('kbase2',6.88,2.15,yaw=E,t=F);a('deterg',6.9,2.0,.92,E);a('towel',6.88,2.3,.92,E);a('lbask',6.86,1.2,.87,E) if 0 else a('hamper',6.93,-.02);a('pshelf',5.64,2.38,yaw=W);[a('cbinl',5.64,2.10+.55*i,.52,W) for i in(0,1)];[a('pcrate',5.64,2.10+.55*i,.13,W) for i in(0,1)];a('flush',6.3,1.6,2.6)
# mechanical room
f=a('furn',3.98,.25,yaw=N);a('wheat1',4.72,.10,yaw=N);a('wsoft',3.76,2.2,yaw=W);a('epanl',3.52,1.3,1.45,W,wl=1);a('usink',4.4,3.25,yaw=D);a('ductr',4.4,.95,2.6);L[-1][4]=0;a('cage',4.4,2.2,2.6);a('smokd',4.8,1.5,2.6);a('exting',5.1,3.3,yaw=E);a('toolb',3.8,3.25,yaw=30);a('broom',5.15,2.6,yaw=E)
NR0=len(L)
# entry, patio, carport
a('dlawn',3.55,4.15,yaw=E,t=CO);a('dpla',4.1,4.75,t=TQ);a('dmat',2.68,4.15)
p=a('odine',5.0,-6.1,yaw=0);[a('dlawn',x,z,yaw=y,t=t) for x,z,y,t in((4.3,-5.15 if 0 else -5.2,D,PT),(5.7,-5.2,D,CO),(4.3,-7.05,N,CO),(5.7,-7.05,N,PT))];on(p,0,.74,0,'dbowl',t=CR);on(p,.5,.74,.05,'glass');on(p,-.5,.74,-.1,'glass')
a('gfirb',-1.7,-6.3);[a('dlawn',-1.7+1.25*math.sin(w),-6.3+1.12*math.cos(w),yaw=math.degrees(w)+180,t=t) for w,t in((-1.5,'#e6c36a'),(1.5,PT),(.0,CO))];a('dplc',-3.35,-5.0,t=CR);a('dplp',6.95,-4.95,t=CO);a('grill',2.6,-4.95);a('slounge',2.9,-7.0,yaw=W,t=TQ) if 0 else None;a('swamp',7.0,-7.35) if 0 else None;a('strings',5.0,-4.55,2.3,D if 0 else D,wl=2)
a('steels3' if 0 else 'bikek',10.45,-3.6,yaw=E);a('firwd',7.75,-3.2,yaw=W) if 0 else None;a('toolb',7.75,-4.1);a('cooler',7.75,-3.5,yaw=W,t=CO)
NR1=len(L)
for r in L:
    if r[1] in('cage','dtlam','dcone','dpend') or r[1]=='flush' and r[3][0]<-3.7 and not(-8.7<r[3][0]<-7.3 and r[3][2]!=0) :r.append(1)   # lamps on in the rooms without a window
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,t='#7f4f33'):a(id,x,z,yaw=H9[w],wl=w,t=t)
dr('drfla',2.675,3.6,2,CO);dr('drfla',-5.24,-1.775,3) if 0 else dr('drfla',-5.24,-1.775,1);dr('drfla',-5.24,1.725,1);dr('drfla',-5.24,.0,1);dr('drfla',-8.525,-1.04,2);dr('drlou',-3.65 if 0 else -5.24,-3.65,3);dr('drlou',-5.24,3.02,3);dr('drfla',6.225,-.34,2);dr('drfla',5.36,1.425,3);dr('drgla',7.2,1.05,3)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
FL=dict(living='terrazd' if 0 else 'cork',kitchen='check',hall='cork',bed='cork',closet='cork',mbath='penny',bath='penny',two='cork',closet2='cork',laundry='check',mech='concr')
for r,f in FL.items():S[r+'.5']=[f,None];S[r+'.4']=['paint','#f7f3ea']
for r in('living','hall','closet','closet2'):P(r,'#f3ecdd')
S['living.1']=['slatw',None];S['living.3']=['paint','#5f9a9b'];S['living.4']=['cedar',None];P('kitchen','#f1e6cf');S['kitchen.0']=['square','#9cc7c0'];S['kitchen.3']=['square','#9cc7c0'];P('bed','#e9dcc3');S['bed.1']=['paint','#c9764f'];P('mbath',['stack','#9cc7c0']);P('bath',['stack','#e7a98c']);P('two','#efe3c6');S['two.1']=['paint','#d9a441'];P('laundry','#f1ead9');P('mech','#e6e1d5')
S['porch.5']=['slate' if 0 else 'polconc',None];S['patio.5']=['polconc','#e2cdb2'];S['carport.5']=['polconc',None];[S.__setitem__(r+'.4',['cedar',None]) for r in('porch','patio','carport')]
S['ext.0']=['stucco','#efe6d6'];S['ext.1']=['stonef',None];S['ext.2']=['fscale' if 0 else 'concr','#d8cfc0'];S['ext.3']=['stucco','#c7b49a'];S['ext.4']=['paint','#8a5236'];S['ext.6']=['concr',None]
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_ranch.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
