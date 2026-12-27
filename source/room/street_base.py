# the street itself with its first four houses and the showroom; run by street.py
for h in('vic','craft','villa'):
    d=pickle.load(open(S+f'ext_{h}.pkl','rb'));at(h)
    for p in d['planes']:plane(*p[:9],step=.07)
    for mt,P,N,F,_c in d['trim']:verts(mt,P,N,F,'ext.4' if mt=='ext' else '')
    for g in d['glass']:pane(np.array(g[1],float),None,'pane',.3+.02*(len(g[1])%3)) if g[0]=='q' else wpane(*[int(g[0]),*map(float,g[1:])])
    for w,a,b,lo,hi,z in d['xd']:garage(d,w,a,b,lo,hi,z) if b-a>4 else leaf(w,a,b,lo,hi,z)
    for w,a,b,lo,hi,z in d['xw']:frame(w,a,b,lo,hi,z,.13)
# the beach house from outside: white walls, big black-framed glass, cedar, wide flat roofs
at('beach');T=3.35
def side(w,a,b,at_,holes,key='ext.0',top=T,lo=-.45,o=0):   # a wall running a..b; holes in plan numbers and heights
    ax=w in(0,2);O=(a,top,at_) if ax else (at_,top,a);u=(1,0,0) if ax else (0,0,1);nn=((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w];rect(key,O,u,(0,-1,0),b-a,top-lo,nn,[(x0-a,x1-a,top-y1,top-y0) for x0,x1,y0,y1,*_ in holes])
    q=1 if w>1 else -1;pt=lambda s,y,k:(s,y,at_+q*k) if ax else (at_+q*k,y,s);bar=lambda s,y,W,hh,d,k,m='black':B(m,*((W,hh,d) if ax else (d,hh,W)),pt(s,y,k),div=1.2)
    for x0,x1,y0,y1,n in holes:
        OPN.append((cur[0],w,x0,x1,y0,y1,at_));wpane(w,x0,x1,y0,y1,at_-q*.12)
        for s in np.linspace(x0,x1,n+1):bar(s+(.03 if s==x0 else -.03 if s==x1 else 0),(y0+y1)/2,.06,y1-y0,.16,-.06)
        for y in(y0+.03,y1-.03):bar((x0+x1)/2,y,x1-x0,.06,.16,-.06)
side(0,-8.14,9.14,-5.34,[(-7.6,-4.0,0,2.45,3),(-2.85,2.65,0,2.45,4),(4.6,8.6,1.02,2.45,4)])
side(1,-5.34,4.34,-8.14,[(-4.4,-3.2,.95,2.45,1)]);side(3,-5.34,5.94,9.14,[(-4.4,-1.0,0,2.45,3)])
side(2,-8.14,-2.9,4.34,[(-4.75,-3.55,1.45,2.45,1)],key='ext.1')
side(1,4.34,5.94,-2.9,[]);side(0,9.14,11.34,1.58,[],top=2.98);side(3,1.58,5.94,11.34,[(3.0,4.4,1.75,2.45,1)],top=2.98);side(2,9.14,11.34,5.94,[],top=2.98)   # the mechanical room
side(2,-2.9,9.14,5.94,[(-2.45,-.55,0,2.45,2),(.9,4.2,.45,2.45,4),(5.9,8.2,1.15,2.45,2)])
leaf(1,4.55,5.5,0,2.12,-2.9)
for x0,x1,z0,z1,y,t in((-8.9,9.9,-6.6,4.95,3.35,.26),(-3.5,9.9,4.95,7.3,3.35,.26),(9.14,11.6,1.32,6.2,2.98,.2)):   # roofs
    rect('ext.2',(x0,y+t,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0));rect('ext.4',(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,-1,0))
    for w,o,u,l,nn in((0,(x0,y+t,z0),(1,0,0),x1-x0,(0,0,-1)),(1,(x0,y+t,z0),(0,0,1),z1-z0,(-1,0,0)),(2,(x0,y+t,z1),(1,0,0),x1-x0,(0,0,1)),(3,(x1,y+t,z0),(0,0,1),z1-z0,(1,0,0))):rect('ext.4',o,u,(0,-1,0),l,t,nn)
B('ext',.9,1.1,.7,(6.4,4.0,-2.6),key='ext.0')   # chimney
for x,z in((-3.1,7.0),(9.4,7.0)):B('black',.12,3.8,.12,(x,1.45,z))
rect('patio.5',(-8.1,0,4.34),(1,0,0),(0,0,1),5.2,4.46,(0,1,0))
for a,b,z in((-8.1,-2.9,8.8),):rect('ext.3',(a,0,z),(1,0,0),(0,-1,0),b-a,.45,(0,0,1))
rect('ext.3',(-8.1,0,4.34),(0,0,1),(0,-1,0),4.46,.45,(-1,0,0));rect('ext.3',(-2.9,0,5.94),(0,0,1),(0,-1,0),2.86,.45,(1,0,0))
for i in range(2):B('stonec',1.8,.05,.36,(-5.42,-.15*(i+1)-.025,8.98+.30*i));vic_step(lambda *a:B('stonec',*a),-6.29,-4.55,8.97+.30*i,.32,-.15*(i+1)-.03,-.15*(i+2)-.02,-.48)
rect('deck.5',(-8.1,0,-8.6),(1,0,0),(0,0,1),17.2,3.26,(0,1,0));rect('deck.5',(-8.1,0,-8.6),(1,0,0),(0,-1,0),17.2,.45,(0,0,-1))
for x in(-8.1,9.1):rect('deck.5',(x,0,-8.6),(0,0,1),(0,-1,0),3.26,.45,(np.sign(x),0,0))
for mt,P,N,F in pickle.load(open(S+'ext_beach.pkl','rb'))['rail']:verts(mt,P,N,F,'')
for k in range(5):   # planter and a slatted screen beside the entry
    B('cedarc',.05,2.9,.09,(-2.4+k*.0-.42,1.45,6.15+k*.2))
B('black',5.0,.5,.5,(2.6,-.2,6.35),div=1);[leaves('leafB',loc((x,.22,6.35)),(.42,.30,.3),26,.15,h='') for x in np.arange(.5,5,.6)]
# ---------- the showroom
at('show');W,D,HT=19.5,37.,6.2;SL=(-13.2,0.,13.2)   # half its width, its depth, how high; where the three long skylights are
SKY_=[(x_-1.5,x_+1.5,z_,z_+7.6) for x_ in SL for z_ in(-9.0,-20.6,-32.2)]
for z,nn in((-D,(0,0,-1)),(-D+.2,(0,0,1))):rect('white',(-W,HT,z),(1,0,0),(0,-1,0),2*W,HT,nn,step=.14)
for q in(-1,1):   # side walls, solid behind and glass near the street
    for x_,k_ in((W,1),(W-.2,-1)):rect('white',(q*x_,HT,-D),(0,0,1),(0,-1,0),D-6.,HT,(q*k_,0,0),step=.14)
rect('sfloor',(-W,0.02,-D),(1,0,0),(0,0,1),2*W,D+2,(0,1,0),step=.10);rect('stoneb',(-W-.4,0,2),(1,0,0),(0,0,1),2*W+.8,3.6,(0,1,0))
rect('white',(-W,HT,-D),(1,0,0),(0,0,1),2*W,D+2,(0,-1,0),[(a+W,b+W,c+D,d+D) for a,b,c,d in SKY_],step=.14)
rect('roofw',(-W-1.2,HT+.5,-D-1),(1,0,0),(0,0,1),2*W+2.4,D+5.2,(0,1,0),[(a+W+1.2,b+W+1.2,c+D+1,d+D+1) for a,b,c,d in SKY_],step=.14);rect('cedars',(-W-1.2,HT,2),(1,0,0),(0,0,1),2*W+2.4,2.2,(0,-1,0))
for a,b,c,d in SKY_:   # skylights: deep white sides, thin bars, glass
    for w_,o,u,l,nn in(((0,0,1),(a,HT+.62,c),(1,0,0),b-a,(0,0,1)),((0,0,1),(a,HT+.62,d),(1,0,0),b-a,(0,0,-1)),((0,0,1),(a,HT+.62,c),(0,0,1),d-c,(1,0,0)),((0,0,1),(b,HT+.62,c),(0,0,1),d-c,(-1,0,0))):rect('white',o,u,(0,-1,0),l,.62,nn,step=.14)
    for x_ in(a,b):B('black',.08,.16,d-c+.08,(x_,HT+.58,(c+d)/2))
    for z_ in np.linspace(c,d,6):B('black',b-a,.10,.06,((a+b)/2,HT+.58,z_))
    P_=np.array([[a,HT+.60,c],[a,HT+.60,d],[b,HT+.60,d],[b,HT+.60,c]],float);pane(P_,None,'clearp',.5)
for o,u,l,nn in(((-W-1.2,HT+.5,4.2),(1,0,0),2*W+2.4,(0,0,1)),((-W-1.2,HT+.5,-D-1),(1,0,0),2*W+2.4,(0,0,-1)),((-W-1.2,HT+.5,-D-1),(0,0,1),D+5.2,(-1,0,0)),((W+1.2,HT+.5,-D-1),(0,0,1),D+5.2,(1,0,0))):rect('black',o,u,(0,-1,0),l,.5,nn,step=.14)
rect('white',(-W-1.2,HT,-D-1),(1,0,0),(0,0,1),2*W+2.4,1.,(0,-1,0),step=.14)
for q in(-1,1):rect('white',(min(q*W,q*(W+1.2)),HT,-D),(1,0,0),(0,0,1),1.2,D+2.,(0,-1,0),step=.14)
for x in[-W+k_*(W-1.05)/9 for k_ in range(10)]+[1.05+k_*(W-1.05)/9 for k_ in range(10)]:B('black',.09,HT,.14,(x,HT/2,2))
for y in(.05,2.65,HT-.05):[B('black',W-1.05,.09,.14,(q*(W+1.05)/2,y,2)) for q in(-1,1)] if y<1 else B('black',2*W,.09,.14,(0,y,2))
for q in(-1,1):
    for z in(-6,-4,-2,0,2):B('black',.14,HT,.09,(q*W,HT/2,z))
    for y in(.05,2.65,HT-.05):B('black',.14,.09,8.,(q*W,y,-2))
    wpane(3 if q>0 else 1,-6,2,0,HT,q*W,'clearp');wpane(2,min(q*1.05,q*W),max(q*1.05,q*W),0,HT,2,'clearp')
wpane(2,-1.05,1.05,2.65,HT,2,'clearp')
P=np.array([[-3.6,HT+.65,4.05],[3.6,HT+.65,4.05],[3.6,HT+1.75,4.05],[-3.6,HT+1.75,4.05]]);verts('sign',P,[[0,0,1]]*4,[[0,1,2],[0,2,3]])
# a scale model of every house, each on its own low stand, as wide as a person is tall: walk round them, look over the roofs
SHOPH=['beach','vic','craft','villa','spanish','swah','finca','palaf','castle','paris','tudor','lhouse','kyoto','barca','lodge','chalet','prair','greek','glas','ranch','riad','school','vien','treeh','brown','factory','deco','bauh','sovi','bunkr','prk','grdn','tent','camper','van','hbot','yach','pomo','eigh','splt','shot','seven','cargo','tiny','longh','mobil']
STANDS=[(q*(3.7+4.4*i),z) for z in[-1.7-4.3*k for k in range(8)] for i in range(4) for q in(-1,1)];MSC=3.6   # room for 64
MODELS=[]
def show_(id,x,z,y,s=1,a=0,t=None):p=loc((x,y,z));MODELS.append([id,[round(float(v),3) for v in p],round(float(H['show'][2]*pi/180+a),4),t,0,s])
STANDS=STANDS[:len(SHOPH)]
for h_,(x,z) in zip(SHOPH,STANDS):
    hi=.60;B('white',2.30,hi,2.30,(x,.02+hi/2,z),div=.6);B('black',2.20,.05,2.20,(x,.045,z));B('cedarc',2.40,.04,2.40,(x,.02+hi+.02,z),div=.6);show_('mod_'+h_,x,z,.02+hi+.042,MSC)
# the far end: a counter against cedar boards, with sofas, a rug and coffee
B('cedarc',4.6,1.02,.7,(0,.53,-D+2));B('white',4.8,.05,.85,(0,1.065,-D+2));B('black',4.5,.08,.6,(0,.06,-D+2))
rect('cedars',(-7.2,HT-.02,-D+.235),(1,0,0),(0,-1,0),14.4,HT-.04,(0,0,1),step=.14)
for q in(-1,1):B('black',.05,HT-.04,.05,(q*7.22,HT/2,-D+.225),div=1)
for q in(-1,1):
    show_('pfiddle',q*6.4,-D+1.1,.02,1.5);show_('ppalm',q*18.5,1.0,.02,1.2);show_('ppalm',q*18.4,-D+1.2,.02,1.2)
    show_('sofa',q*4.7,-D+2.6,.02,1,-q*pi/2) if 0 else show_('sofa',q*4.3,-D+1.0,.02,1);show_('ppalm',q*18.5,-18.0,.02,1.1)
show_('pfern',1.7,-D+1.95,1.09,1);show_('rpgb',0,-D+4.6,.022,1)
[show_(i_,x_,-D+.215,2.9,k_) for i_,x_,k_ in(('a_harvest',-10.6,2.4),('a_venice',10.6,2.4),('a_iris8',15.6,1.7),('a_andes',-15.6,1.7))]
for z in[-.9-4.3*k for k in range(8)]:   # rails with small spotlights over each row
    for q in(-1,1):
        B('black',15.6,.05,.055,(q*10.3,HT-.42,z));[B('black',.02,.40,.02,(q*(10.3+w),HT-.21,z)) for w in(-7.2,-2.4,2.4,7.2)]
        for i in range(4):
            x=q*(3.7+4.4*i)
            for w in(-.7,.7):cyl('black',[(x+w,HT-.45,z-.03,.055),(x+w,HT-.67,z-.03,.055)],10);B('lampg',.075,.012,.075,(x+w,HT-.675,z-.03))
for x in(-17.5,-8.8,8.8,17.5):
    for z in(-2.5,-8.,-13.5,-19.,-24.5,-30.,-35.):B('lampg',.9,.05,.9,(x,HT-.06,z)) if abs(abs(x)-13.2)>2.2 else None
for x in(-3.2,3.2):[B('lampg',.9,.05,.9,(x,HT-.06,z)) for z in(-2.5,-11.,-19.5,-28.,-35.)]
# ---------- ground
cur[:]=['',np.eye(3),np.zeros(3)];C=Point(0,CZ).buffer(RR,64);road=unary_union([box(-RW,CZ,RW,65+SH),box(-27,60.5+SH,70,67.5+SH),C])   # the street, and the road it meets at the far end with the showroom across it
island=Point(0,CZ).buffer(3.1,48);road=road.buffer(2.5).buffer(-2.5,quad_segs=16)
curb=road.buffer(.22).difference(road);walkp=road.buffer(3.0).difference(road.buffer(1.45)).intersection(box(-60,-60,60,ZE));pads=[];drives=[]
for h in H:
    at(h);x,z=FRONT[h];p=loc((x,0,z));n=np.array([p[0],p[2]]);f=loc((x,0,z+60));L=LineString([n,(f[0],f[2])]);hit=L.intersection(road.buffer(2.2));e=np.array(min(hit.coords,key=lambda c:np.hypot(*(np.array(c)-n))) if hit.geom_type=='LineString' else (n[0],n[1]));wd=1.0 if h=='beach' else 3.2 if h=='show' else .8
    pads.append(LineString([n-(e-n)/np.linalg.norm(e-n)*.7,e]).buffer(wd,cap_style=2));DOOR[h]=[float(p[0]),float(p[2])];y=dict(beach=5.6,vic=13.6,villa=9.6,craft=7.6,show=7.6)[h];c=loc((0,0,0 if h!='show' else 0));LAB[h]=[float(c[0]),y+GY[h],float(c[2])]
for dh,dx,dz0,dw in(('craft',6.7,14.15,2.5),('vic',-8.75,-1.5,1.6),('beach',-10.35,-1.5,1.6),('villa',-8.85,-1.0,1.6)):   # a driveway for everyone
  at(dh);a=loc((dx,0,dz0));b=loc((dx,0,45));L=LineString([(a[0],a[2]),(b[0],b[2])]);e=L.difference(road);e=list(e.geoms)[0] if e.geom_type!='LineString' else e;drives.append(LineString([e.coords[0],np.array(e.coords[-1])+(np.array(e.coords[-1])-np.array(e.coords[0]))*.02]).buffer(dw,cap_style=2))
for s_ in(-1,1):   # every empty lot has its driveway cut through the curb already
    for z_ in LOTZ:zd=z_+s_*DRV;drives.append(box(min(s_*(RW-.0),s_*(RW+3.05)),zd-1.7,max(s_*(RW-.0),s_*(RW+3.05)),zd+1.7))
cur[:]=['',np.eye(3),np.zeros(3)];curb=curb.difference(unary_union(drives));GR=(-62.02,ZB-.14*658,62.02,ZT+.14*436)
gx=lambda z:-37.4+.9*sin((z-ZB)*2*pi/PIT)+.4*sin((z-ZB)*4*pi/PIT+1);gz=lambda x:-.045*max(0.,-40-x);coast=lambda z:(lambda t:(1-exp(-t/30))*(8*sin(t*.027)+3.2*sin(t*.081+.6)+1.1*sin(t*.23)))(max(0.,-60-z,z-ZE))   # where the lawn ends and the sand begins; how the sand falls away to the water
SOLP=[]
PIER=(-97.,-34.6,5.4,1.0,.30)   # the boardwalk from the beach house: from, to, middle, half width, height
cur[:]=['',np.eye(3),np.zeros(3)]
def sand():
    zs=np.r_[np.linspace(-420,-260,12)[:-1],np.linspace(-260,-66,90)[:-1],np.linspace(-66,ZB,50),*[np.linspace(ZB+i*PIT,ZB+(i+1)*PIT,25)[1:] for i in range(3)],np.linspace(ZT,ZE,26)[1:],np.linspace(ZE,290,70)[1:],np.linspace(290,440,12)[1:]];L=[]
    f=lambda s,z:[gx(z)+(.4 if GR[1]<=z<=GR[3] else 0),-40.,-43.,-46.,-50.,-70.][s]
    for a,b in zip(zs[:-1],zs[1:]):
        for s in range(5):
            q=[(f(s,a),a),(f(s+1,a),a),(f(s+1,b),b),(f(s,b),b)];p=[np.array([x+coast(z),(gz(x) if s_ else -.012),z]) for (x,z),s_ in zip(q,(s,s+1,s+1,s))]
            for t in((0,1,2),(0,2,3)):
                c=np.array([p[i] for i in t]);c=c if np.cross(c[1]-c[0],c[2]-c[0])[1]>0 else c[::-1];L.append(c)
    FLT['sand']=L
WK_STEP=dict(beach=[(-6.32,-4.52,8.8,9.5),(4.6,6.6,-9.3,-8.6)],vic=[(-1.0,1.2,7.4,8.4),(-1.3,1.3,-11.6,-10.6)],craft=[(-2.5,-.3,7.6,8.6),(-.8,1.0,-9.44,-8.5)],villa=[(-.4,1.6,6.7,7.3),(-1.2,1.2,-9.3,-8.7)])
EDGE={}   # a gravel strip where each house meets the lawn
for h,rs_ in dict(beach=[(-8.14,9.14,-8.6,4.4),(-2.9,9.14,4.3,6.0),(9.0,11.4,1.5,6.0),(-8.1,-2.9,4.3,8.8)],vic=[(-6.2,6.2,-5.2,7.45),(-6.65,6.65,-10.7,-5.1)],craft=[(-6.7,3.8,-5.2,7.7),(3.7,9.8,-1.2,5.2),(4.06,9.34,5.1,14.2),(-3.5,3.85,-8.6,-5.1)],villa=[(-6.7,6.7,-8.75,6.7),(3.9,6.7,6.6,7.4)],show=[(-W,W,-D,2.2)]).items():
    x,z,a,_=H[h];R=rot(a);g=unary_union([Polygon([(R@[p,0,q])[[0,2]]+[x,z] for p,q in((x0,z0),(x1,z0),(x1,z1),(x0,z1))]) for x0,x1,z0,z1 in rs_]);EDGE[h]=(g,g.buffer(.42,join_style=2).difference(g.buffer(-.3)))
pv=unary_union([road.buffer(3.0),*pads,*drives]);edge=unary_union([e[1] for e in EDGE.values()]).difference(pv);NOG=unary_union([road.buffer(.25),walkp,*pads,*drives,edge,*[e[0] for e in EDGE.values()]])
exec(compile(open('trail.py').read(),'trail.py','exec'))
flat('bed',edge,.035,.035);LAWN=Polygon([(gx(z),z) for z in np.linspace(GR[1],GR[3],160)]+[(GR[2],GR[3]),(GR[2],GR[1])]);NOG=unary_union([NOG,box(GR[0],GR[1],GR[2],GR[3]).difference(LAWN)]);flat('lawn',LAWN,0);sand();trail_ground();flat('road',road,.03);flat('curb',curb,.12,.12);flat('walk',walkp.difference(unary_union(drives)),.06);flat('walk',unary_union(pads).difference(road.buffer(3.0)),.055)
flat('drive',unary_union(drives),.05);flat('curb',island.difference(island.buffer(-.25)),.14,.14);flat('bed',island.buffer(-.25),.10)
# ---------- trees and planting
tree(0,CZ,9.5,'leafA',1.35);SOL[-1][3]=3.2
[leaves('leafF',(cos(a)*2.1,.28,CZ+sin(a)*2.1),(.42,.26,.42),30,.13,h='') for a in np.arange(0,2*pi,.44)]
yard=[(-8.4,-1.5,6.6,'leafP'),(9.2,-1.6,6.8,'leafP'),*[(q*9.4,z,7.2,k) for z,k in((ZB+.4,'leafP'),(ZB+PIT+.4,'leafA'),(ZB+2*PIT+.4,'leafP'),(ZT+.4,'leafA')) for q in(-1,1)],(-3.5,-47,8.2,'leafA'),(6,-50,8.6,'leafB'),(-14.5,-39,7.4,'leafA'),(14.5,-39,7.2,'leafA'),(-18,-52,9,'leafA'),(18,-53,9.4,'leafA')]
for x,z,hh,l in((-37.6,27,6.2,(-.9,.3)),(-38.6,18.5,7.2,(-1.3,-.2)),(-37.2,-6.4,6.6,(-1.0,.5)),(-39.4,-9.5,7.6,(-1.5,.4)),(-39.0,-37,7.0,(-1.2,-.4)),(-37.4,40,6.8,(-1.0,.2)),(-38.8,52,7.4,(-1.4,-.2)),(-37.6,63,6.4,(-1.0,.4)),(-39.6,77,7.2,(-1.5,.2)),(-38.0,88,6.6,(-1.1,-.3)),(-38.6,101,7.5,(-1.3,.3)),(-38.2,123,6.6,(-1.0,0)),(-39.2,131,7.2,(-1.5,.2)),(-41.0,-44,6.4,(-1.4,.3)),(-33.0,1.2,5.6,(.5,-.4)),(-40.6,33.5,6.6,(-1.6,0))):x=clear_(x,z,2.5,.3);palm(x,z,hh,l,gz(x))
for z in np.arange(-62,ZE,1.15):
    x=gx(z)-rnd.uniform(-.2,2.2)
    if rnd.random()<.62 and not(3.6<z<7.2):tuft(x,z,gz(x),rnd.uniform(.7,1.25))
cur[:]=['',np.eye(3),np.zeros(3)]
for i in range(int((PIER[1]-PIER[0])/.17)):   # the boardwalk and the pier
    x=PIER[0]+.085+.17*i;B('cedarc',.155,.05,PIER[3]*2,(x,PIER[4]-.025,PIER[2]))
for q in(-1,1):B('cedarc',PIER[1]-PIER[0],.16,.09,((PIER[0]+PIER[1])/2,PIER[4]-.13,PIER[2]+q*(PIER[3]-.12)))
for x in np.arange(PIER[0]+.2,PIER[1],2.4):
    for q in(-1,1):t_=x<-44;cyl('palmt',[(x,-3,PIER[2]+q*(PIER[3]+.05),.10),(x,PIER[4]+(.95 if t_ else -.02),PIER[2]+q*(PIER[3]+.05),.10)],9,local=False,h='')
BERTH=dict(D1=(1,-75.30,-73.90),D2=(-1,-72.70,-71.30));GATES={}   # the two berths: which side of the pier, where its rail opens; the gate goes when a boat is there
for q in(-1,1):
    g_=next((a,b) for s_,a,b in BERTH.values() if s_==q);k_=next(k for k in BERTH if BERTH[k][0]==q);z_=PIER[2]+q*(PIER[3]+.05)
    for a,b,h_ in((PIER[0]+.2,g_[0],''),(g_[1],-44.,''),(*g_,'lot'+k_)):
        cur[0]=h_
        for y in(.50,.90):B('cedarc',b-a-(.06 if h_ else 0),.07,.045,((a+b)/2,PIER[4]+y,z_))
        if h_:[B('cedarc',.07,.62,.05,(x,PIER[4]+.62,z_)) for x in(a+.09,b-.09)];B('black',.10,.05,.08,(b-.02,PIER[4]+.72,z_));GATES[k_]=[['r',0,0,0,a,b,z_-.05,z_+.05,-1,1.3]]
        else:SOLP.append(['r',0,0,0,a,b,z_-.05,z_+.05,-1,1.3])
    cur[0]=''
    for x in g_:cyl('palmt',[(x,-3,z_,.10),(x,PIER[4]+.95,z_,.10)],9,local=False,h='')
B('cedarc',.045,.07,PIER[3]*2,(PIER[0]+.2,PIER[4]+.9,PIER[2]));B('cedarc',.045,.07,PIER[3]*2,(PIER[0]+.2,PIER[4]+.5,PIER[2]))
back=[(-17,174,9),(16,175,9.5),(-6,176,10),(6,177,10),(-28,77+SH,8.4),(30,78+SH,9.6),(43,74+SH,9),(-27,152,9.4),(27,153,10),(41,45,9.8),(-28,-50,10),(28,-52,10.5),(42,-43,9.5),(47,-25,10),(43,-6,9),(42,10,10),(41,27,9.6),(-6,-60,9.5),(7,-61,10),(40.5,58,9),(43.5,70,10),(40.8,81,9.2),(43,93,9.8),(40.6,105,9.4),(28,111.5,8.6),(-26,111.5,8.2),(17,111.8,7.8),(47,52,10),(48,84,10),(46.5,112,9.6)]
for x,z,hh,k in yard:tree(clear_(x,z),z,hh,k)
for x,z,hh in back:tree(clear_(x,z,2.4)+rnd.uniform(-1,1),z+rnd.uniform(-1,1),hh,'leafA' if rnd.random()<.7 else 'leafB',1.2)
for h in('beach','vic','craft','villa'):   # low plants all round, clear of steps, paths and doors
    g=EDGE[h][0].buffer(.12,join_style=2).exterior;clear=unary_union([pv.buffer(.25)]+[Polygon([np.array(spot(h,x_,z_))[[0,2]] for x_,z_ in((s[0]-.35,s[2]-.6),(s[1]+.35,s[2]-.6),(s[1]+.35,s[3]+.6),(s[0]-.35,s[3]+.6))]) for s in WK_STEP[h]])
    for i,t in enumerate(np.arange(.3,g.length,.62)):
        p=g.interpolate(t+rnd.uniform(-.12,.12))
        if clear.contains(p) or rnd.random()<.12:continue
        r=rnd.uniform(.17,.30);leaves(('leafB','leafB','leafG','leafF')[int(rnd.integers(4))],(p.x,r*.75,p.y),(r,r*.85,r),18,.12,h='')
bed('vic',2.2,6.4,6.0) if 0 else 0;bed('vic',-6.3,-3.2,9.2);bed('craft',-7.0,-3.2,9.2);bed('villa',-6.6,-3.6,8.3);bed('villa',3.6,6.8,8.4);bed('beach',5.4,9.0,7.9);bed('show',-18.6,-4.2,6.2,.8,('leafB',));bed('show',4.4,18.6,6.2,.8,('leafB',))
cur[:]=['',np.eye(3),np.zeros(3)]
LAMPS=[]
for x,z in((-7.4,70.2+SH),(7.4,70.2+SH),(5.9,ZT+1.45),(-5.9,ZT-14),(5.9,ZB+2*PIT+.8),(-5.9,ZB+PIT+14),(5.9,ZB+PIT+.8),(-5.9,ZB+14),(5.9,ZB+.8),(-5.9,5),(6.9,-3.6),(-11.6,-26.5),(11.6,-26.5)):   # street lamps
    LAMPS.append([x,3.56,z,1.5,1]);    cyl('black',[(x,0,z,.11),(x,.5,z,.10),(x,.55,z,.055),(x,3.3,z,.045)],10,local=False,h='');B('black',.34,.04,.34,(x,3.34,z));B('lampg',.24,.40,.24,(x,3.56,z));B('black',.40,.06,.40,(x,3.79,z));B('black',.2,.10,.2,(x,3.87,z));SOL.append(['c',x,z,.2])
for h,m in(('beach','black'),('vic','mred'),('villa','mterra'),('craft','mgreen')):   # letter boxes by the walk
    at(h);x,z=FRONT[h];p=loc((x+1.7,0,z));f=loc((x+1.7,0,z+60));n=np.array([p[0],p[2]]);L=LineString([n,(f[0],f[2])]).intersection(road.buffer(1.1));c=np.array(L.coords[0]) if L.geom_type=='LineString' else np.array(L.geoms[0].coords[0]);a=H[h][2]*pi/180;cur[:]=['',np.eye(3),np.zeros(3)];B('white',.09,1.05,.09,(c[0],.52,c[1]),ry=a);B(m,.22,.24,.48,(c[0],1.16,c[1]),ry=a);SOL.append(['c',float(c[0]),float(c[1]),.2])
for (x,_,z),a in((spot('show',-4.8,5.4),pi),(spot('show',4.8,5.4),pi)):   # benches
    B('cedarc',1.6,.07,.45,(x,.5,z),ry=a);B('cedarc',1.6,.4,.05,(x-sin(a)*.24,.8,z-cos(a)*.24),ry=a);[B('black',.06,.5,.42,(x+q*.65*cos(a),.25,z-q*.65*sin(a)),ry=a) for q in(-1,1)];SOL.append(['c',x,z,.75])
# what a walker meets, in house terms. body: walls to the sky; low: rails, posts and low walls [x0,x1,z0,z1,from,to]; flat: floors [x0,x1,z0,z1]; step: [x0,x1,z0,z1, height at z0, height at z1]
A=99
WK=dict(
 beach=dict(body=[(-8.14,9.14,-5.34,4.34),(-2.9,9.14,4.3,5.94),(9.1,11.34,1.58,5.94)],flat=[(-8.1,-2.9,4.3,8.82),(-8.1,9.1,-8.62,-5.3)],step=[(-6.32,-4.52,8.8,9.5,0,-.45),(4.6,6.6,-9.3,-8.6,-.45,0)],
  low=[(-8.1,4.6,-8.6,-8.48,0,1.05),(6.6,9.1,-8.6,-8.48,0,1.05),(-8.1,-7.98,-8.6,-5.3,0,1.05),(8.98,9.1,-8.6,-5.3,0,1.05),(-8.1,-7.94,4.3,8.8,0,.47),(-8.1,-6.2,8.64,8.8,0,.47),(-4.65,-2.9,8.64,8.8,0,.47),(-3.06,-2.9,5.98,8.8,0,.47),(.1,5.1,6.1,6.6,-.45,.05),(9.34,9.46,6.94,7.06,-.45,3)],path=[(-5.42,8.3),(-3.75,5.02)]),
 vic=dict(body=[(-6.14,6.14,-5.14,5.14),(-5.34,-2.46,5.1,7.04)],flat=[(-2.46,6.2,5.1,7.42),(-6.6,6.6,-10.62,-5.1)],step=[(-.75,.95,7.40,8.32,0,-.75),(-.95,.95,-11.52,-10.6,-.75,0)],
  low=[(-2.46,-.80,7.18,7.32,0,2.8),(1.0,6.14,7.18,7.32,0,2.8),(5.92,6.06,5.1,7.32,0,2.8),(-6.6,-.82,-10.6,-10.36,0,.5),(.82,6.6,-10.6,-10.36,0,.5),(-6.6,-6.36,-10.6,-5.1,0,.5),(6.36,6.6,-10.6,-5.1,0,.5),(-1.2,-.98,-11.6,-10.6,-.75,-.08),(.98,1.2,-11.6,-10.6,-.75,-.08)],path=[(.1,7.0),(.02,6.3)]),
 craft=dict(body=[(-6.64,3.74,-5.14,5.14),(3.7,9.74,-1.14,5.14)],flat=[(-6.64,.9,5.1,7.64),(-3.42,3.76,-8.52,-5.1),(4.2,9.2,5.0,9.62)],step=[(-2.15,-.65,7.62,8.54,0,-.75),(-.8,1.0,-9.44,-8.5,-.75,0),(4.2,9.2,9.6,14.2,0,-.70)],
  low=[(4.06,4.2,5.1,14.2,-.75,.28),(9.2,9.34,5.1,14.2,-.75,.28),(-6.7,-2.19,7.14,7.7,0,2.6),(-.61,.96,7.14,7.7,0,2.6),(-6.6,-6.44,5.1,7.7,0,2.6),(.70,.88,5.1,7.7,0,2.6),(-2.46,-2.16,7.6,8.65,-.75,-.2),(-.64,-.34,7.6,8.65,-.75,-.2),(-3.4,-.8,-8.48,-8.36,0,1.05),(1.0,3.74,-8.48,-8.36,0,1.05),(-3.4,-3.26,-8.5,-5.1,0,1.05),(3.6,3.74,-8.5,-5.1,0,1.05),(-7.2,-6.5,1.9,3.5,-.75,9)],path=[(-1.4,7.2),(-1.42,6.2)]),
 villa=dict(body=[(-6.64,6.64,-5.14,2.34),(-6.64,-2.76,2.3,6.34),(3.96,6.64,2.3,7.34)],flat=[(-2.76,3.96,2.3,6.74),(-6.66,6.66,-8.74,-5.1)],step=[(-.34,1.54,6.7,7.34,0,-.45),(-1.2,1.2,-9.34,-8.7,-.45,0)],
  low=[(-2.76,-.34,6.5,6.74,0,3),(1.54,3.96,6.5,6.74,0,3)]+[(x-.17,x+.17,-8.70,-8.36,0,3) for x in np.linspace(-6.47,6.47,6)],path=[(.6,6.2),(.65,3.6)]))
FLR=[[0,0,0,PIER[0]+.3,PIER[1],PIER[2]-PIER[3],PIER[2]+PIER[3],PIER[4],PIER[4]]];SOL+=SOLP+[['r',0,0,0,PIER[0],PIER[0]+.3,PIER[2]-1,PIER[2]+1,-1,1.3]]
BACKS=dict(beach=[(5.6,-9.9),(5.6,-7.6),(-.1,-6.1)],vic=[(0,-12.1),(0,-9.8),(0,-6)],craft=[(.1,-10),(.1,-7.8),(.65,-6)],villa=[(0,-9.9),(0,-7.8),(.65,-6)]);ways()
x,z,a,_=H['show'];SOL+=[['r',x,z,a*pi/180,*r] for r in [(-W-.1,-1.05,1.9,2.1),(1.05,W+.1,1.9,2.1),(-W-.2,-W+.1,-D-.1,2.1),(W-.1,W+.2,-D-.1,2.1),(-W-.1,W+.1,-D-.1,-D+.3),(-2.4,2.4,-D+1.55,-D+2.4)]+[(x_-1.18,x_+1.18,z_-1.18,z_+1.18) for x_,z_ in STANDS]+[(q*4.3-1.1,q*4.3+1.1,-D+.4,-D+1.5) for q in(-1,1)]]
FLR.append([x,z,a*pi/180,-W-.4,W+.4,-D,5.55,GY['show'],GY['show']])
DRS['show']=[];PATH['show']=[spot('show',*FRONT['show'],-GY['show'])]
trail_things()
# a post on every empty lot: a place for a house
for i_,z_ in enumerate(LOTZ):
    for s_ in(-1,1):
        cur[:]=[f"lot{'LR'[s_>0]}{i_+1}",np.eye(3),np.zeros(3)];x_=s_*8.6;zz=z_+s_*PTH
        B('white',.10,1.75,.10,(x_,.87,zz-.45));B('white',.08,.08,1.15,(x_,1.62,zz+.05));B('white',.05,.62,.92,(x_,1.18,zz+.08));B('mgreen',.056,.50,.80,(x_,1.18,zz+.08));B('cedarc',.16,.03,.16,(x_,1.76,zz-.45))
cur[:]=['',np.eye(3),np.zeros(3)]
