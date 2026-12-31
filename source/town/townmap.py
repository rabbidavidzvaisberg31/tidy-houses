"""The plan of the town: four streets that wind along the shore and up the hill, three cross streets, a river from the hills to the sea, and a place for every kind of home.
Everything else (the ground, the bake, the game, the map on the page) reads what this works out."""
import numpy as np; from math import sin,cos,pi,radians,hypot,atan2
from shapely.geometry import LineString,Point,Polygon,box; from shapely.ops import unary_union; from shapely import affinity
RW=3.8; IN=6.83; HW=6.8          # half the road; where a lot begins; road, verge and walk
LEN=dict(M=28.,L=43.,S=36.,R=58.,X=96.,Y=68.,K=96.) # how long a bay is
DEP=dict(M=35.4,L=43.,S=27.,R=38.,X=78.,K=78.,W=66.)
Z0=150.; HALF_=199.; GAP=9.4; RGAP=dict(A=32.,B=23.,C=23.,D=23.); MAR=14.
# street: how much it sways, then two halves of bays; '~' the river passes here, '=' the way to the pier
ST=dict(A=(8.,('M','~','M','M','S'),('L','M','=','M','M')),
        B=(13.,('R','S','L'),('M','~','M','M','M')),
        C=(16.,('L','M','S','M'),('M','L','~','M','M')),
        D=(17.,('S','L','M','M'),('M','M','M','~','L')))
XS=dict(A=11.,B=114.,C=217.,D=317.);PH=dict(A=.35,B=.15,C=-.1,D=-.35);WL_=300.
sway=lambda s,z:ST[s][0]*sin(2*pi*(Z0-z)/WL_+PH[s])
YS=dict(A=(.55,.8,1.1),B=(.8,3.3,4.6),C=(6.6,8.4,11.),D=(11.4,14.6,19.))   # how high at the south, middle and north cross street
NAMES=dict(A='Shore Road',B='River Street',C='Orchard Lane',D='Hill Road',S='South Bridge Way',M='Middle Way',N='North Way',H='Harbor Road',E='Harbor Road',K='Castle Hill')
rd=lambda a:np.array([sin(radians(a)),cos(radians(a))])   # toward the south, for a bay turned by a
def herm(p,q,a,b,n=16,k=1.):
    p,q,a,b=map(np.asarray,(p,q,a,b));l=np.linalg.norm(q-p)*k;t=np.linspace(0,1,n)[:,None];return (2*t**3-3*t**2+1)*p+(t**3-2*t**2+t)*a*l+(-2*t**3+3*t**2)*q+(t**3-t**2)*b*l
bays=[];gaps=[];ends={}   # bays: street, half, i, type, middle, turn; gaps: street, kind, line
for s,(am,*hv) in ST.items():
    x0=XS[s];p=np.array([x0,Z0]);
    for h,items in enumerate(hv):
        B=[(q,0) for q in items if q not in '~='];need=sum(LEN[t] for t,_ in B);kinds=[];it=list(items)
        for a,b in zip(it[:-1],it[1:]):
            if a in '~=':continue
            kinds.append(b if b in '~=' else '')
        g0=[RGAP[s] if k=='~' else 12. if k=='=' else GAP for k in kinds];sp=HALF_-2*MAR-need-sum(g0)
        assert sp>-1,(s,h,sp)
        g0=[g+sp/len(g0) for g in g0]
        zc=p[1]-MAR;T=[]
        for (t,_),g in zip(B,[*g0,0]):T.append((t,round(sway(s,zc-LEN[t]/2),2)));zc-=LEN[t]+g
        B=T;node=p.copy();ends[s,h]=node;q=p+np.array([0,-MAR]);prev=(p,np.array([0,-1.]),'x')
        for i,(t,a) in enumerate(B):
            d=rd(a);st=q;c=st-d*LEN[t]/2;e=st-d*LEN[t]
            gaps.append(dict(st=s,h=h,i=i-1,k=prev[2],L=herm(prev[0],st,prev[1],-d)))
            bays.append(dict(st=s,h=h,i=i,t=t,c=c,a=a,s=st,e=e))
            if i<len(B)-1:
                m=-(rd(a)+rd(B[i+1][1]))/2;m/=np.linalg.norm(m);q=e+m*g0[i];prev=(e,-d,kinds[i])
            else:
                p=np.array([e[0]+(-d[0])*MAR*.5,Z0-(h+1)*HALF_]);gaps.append(dict(st=s,h=h,i=i,k='y',L=herm(e,p,-d,np.array([0,-1.]))));q=p
    ends[s,2]=p
# the shore road goes on to the south, past the club, crosses the harbor road, and ends at the showroom
_p=np.array([XS['A'],Z0]);_c=_p+[0,MAR+34.];_s1=[0,1.];gaps.append(dict(st='A',h=-1,i=-1,k='s',L=herm(_p,_p+[0,MAR],_s1,_s1,8)));bays.insert(0,dict(st='A',h=-1,i=0,t='Y',c=_c,a=0.,s=_c+[0,34.],e=_c-[0,34.]))
ZH=float(_c[1]+34+MAR);SHOWZ=ZH+MAR+25.;gaps.append(dict(st='A',h=-1,i=0,k='u',L=herm(_c+[0,34.],[XS['A'],ZH],_s1,_s1,8)));gaps.append(dict(st='A',h=-1,i=1,k='z',L=herm([XS['A'],ZH],[XS['A'],SHOWZ-7.6],_s1,_s1,10)))
# the harbor road: from the big pier in the sea, past the showroom, and off through the hills to the rest of the world
PIERX=(-134.,-37.);PIERY=.30;ESTX=(134.,);ESTY=(2.2,)   # the very large lots: two by the harbor road, and two for castles on the highest ground at the back, above everything else
KX,KZ=398.,-42.;KY=dict(n=27.6,K1=28.0,K2=28.6);TURNR=8.6
HARB=dict(H1=[(XS['A'],ZH),(PIERX[1]+.4,ZH)],H2=[(XS['A'],ZH),(ESTX[0]-48,ZH)],H3=[(ESTX[0]+48,ZH),(ESTX[0]+66,ZH),(262.,ZH+5),(320.,ZH-9),(378.,ZH-2),(436.,ZH-12),(480.,ZH+2),(512.,ZH+12)])
# the streets as one line each, with their height along the way
ESTB=[dict(st='E',h=0,i=i,t='X',c=np.array([x,ZH]),a=90.,s=np.array([x-48.,ZH]),e=np.array([x+48.,ZH]),y=ESTY[i]) for i,x in enumerate(ESTX)]   # the estates: four very large lots on the road out of town
def ysm(v,t):return v[0]+(v[1]-v[0])*min(1,max(0,t))+(v[2]-v[1])*min(1,max(0,t-1))
for b in bays:t=max(0,(Z0-b['c'][1])/HALF_);b['y']=.72 if b['st']=='B' and b['t']=='R' else round(ysm(YS[b['st']],t),2)   # the long lots for houses wall to wall lie as low as the quays
for g in gaps:
    y=[next((b['y'] for b in bays if b['st']==g['st'] and b['h']==g['h'] and b['i']==j),None) for j in(g['i'],g['i']+1)]
    if g['h']==-1:y=[YS['A'][0]]*2
    if g['k']=='x':y[0]=YS[g['st']][g['h']]
    if g['k']=='y':y[1]=YS[g['st']][g['h']+1]
    g['y']=y
LINKS={}
for n,(k,nm) in enumerate((('S','S'),('M','M'),('N','N'))):
    P=[ends[s,n] for s in 'ABCD'];LINKS[nm]=[]
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])):
        w={'S':(-.10,.10),'M':(.12,-.12),'N':(-.10,.12)}[nm][i%2];LINKS[nm].append(dict(id=nm+str(i+1),L=herm(a,b,[1,w],[1,w*.6],24),y=(YS['ABCD'[i]][n],YS['ABCD'[i+1]][n])))
# the river: from the hills, across the four streets, to the sea; each point: x, z, height of the water
gp=lambda s:next(g for g in gaps if g['st']==s and g['k']=='~');gm=lambda s:gp(s)['L'][len(gp(s)['L'])//2]
def stx(s,z):   # where a street is at z
    P=np.concatenate([np.array([b['s'],b['e']]) for b in bays if b['st']==s]);o=np.argsort(P[:,1]);return float(np.interp(z,P[o,1],P[o,0]))
SHX=-40.   # where the sand begins to fall
# places for homes
lots=[]
def lot(id,b,side,off,t,**k):
    d=rd(b['a']);o=b['c']+d*off;return dict(id=id,st=b['st'],s=side,t=t,x=round(float(o[0]),3),z=round(float(o[1]),3),y=b['y'],a=round(radians(b['a']),5),**k)
bays+=ESTB
KB=[dict(st='K',h=0,i=0,t='K',c=np.array([KX,KZ+62.]),a=0.,s=np.array([KX,KZ+110.]),e=np.array([KX,KZ+14.]),y=KY['K1']),dict(st='K',h=1,i=0,t='K',c=np.array([KX,KZ-62.]),a=0.,s=np.array([KX,KZ-14.]),e=np.array([KX,KZ-110.]),y=KY['K2'])];bays+=KB
KROAD=dict(KW=[(*ends['D',1],),(ends['D',1][0]+20,KZ-2.),(352.,KZ),(376.,KZ),(KX,KZ)],K1=[(KX,KZ),(KX,KZ+122.)],K2=[(KX,KZ),(KX,KZ-122.)]);TURNS=dict(K1=(KX,KZ+122.),K2=(KX,KZ-122.))
for n,b in enumerate(bays):
    k=sum(1 for c in bays[:n] if c['st']==b['st'])+(0 if b['st']=='A' else 1);b['id']=b['st']+str(k)
    for s in(-1,1):
        q='LR'[s>0]
        if b['t'] in 'ML':lots.append(lot(b['id']+q,b,s,0.,b['t']))
        elif b['t']=='S':lots+=[lot(b['id']+q+'ab'[i],b,s,o,'S') for i,o in enumerate((9.,-9.))]
        elif b['t']=='R':lots.append(lot(b['id']+q,b,s,0.,'R',len=56.))
        elif b['t']=='K':
            if s>0:lots.append(lot(b['id']+q,b,s,0.,'K'))
        elif b['t']=='Y':lots+=[lot(b['id']+q+'ab'[i],b,s,o,'M') for i,o in enumerate((17.,-17.))]
        else:lots.append(lot(b['id']+q,b,s,0.,'X'))
lots.append(dict(id='H1L',st='H',s=-1,t='W',x=-26.,z=ZH,y=.42,a=round(pi/2,5)))   # the place by the sea beside the showroom, for the marina
def lrect(l,x0=None,x1=None,hw=None):   # the ground of a lot
    w={'M':13.4,'L':20.9,'S':8.95,'R':28.4,'X':48.,'K':48.,'W':12.3}[l['t']] if hw is None else hw;x0=IN if x0 is None else x0;x1=l.get('dp',DEP[l['t']]) if x1 is None else x1;c,s_=cos(l['a']),sin(l['a'])
    f=lambda x,z:(l['x']+x*c+z*s_,l['z']-x*s_+z*c);return Polygon([f(l['s']*x0,-w),f(l['s']*x1,-w),f(l['s']*x1,w),f(l['s']*x0,w)])
WATER=('A1R','A2R','A3R','A4Ra','A4Rb','A5R','B1L');WY=-.20   # the lots whose back lies on the level reach of the river, where the tide comes in: homes with water of their own stand only there
for l in lots:
    if l['id'] in WATER:l['w']=1
    if l['id']=='A5R':l['dp']=35.4
D_,C_,B_,A_=(gm(s) for s in 'DCBA');C_=C_+np.array([0,-2.]);mid=lambda a,b,z,f=.5:stx(a,z)*(1-f)+stx(b,z)*f
def river():   # it starts from a rough line and is then pushed clear of the lots, round bend by round bend
    K=[(D_[0]+206,D_[1]-70,31.),(D_[0]+92,D_[1]-52,25.),(D_[0]+60,D_[1]-24,21.),(D_[0],D_[1],16.),(mid('C','D',(D_[1]+C_[1])/2),(D_[1]+C_[1])/2,12.),(C_[0],C_[1],8.),(mid('B','C',C_[1],.52),C_[1]-2,6.2),(mid('B','C',(B_[1]+C_[1])/2),(B_[1]+C_[1])/2,4.6),(B_[0],B_[1],1.9),(mid('A','B',B_[1]+40),B_[1]+40,.10),(mid('A','B',Z0-HALF_),Z0-HALF_,-.05),(mid('A','B',A_[1]-40),A_[1]-40,-.16),(A_[0],A_[1],-.25),(-46.,A_[1]+4,-.34),(-66.,A_[1]+4,-.36)]
    K=np.array(K);t=np.r_[0,np.cumsum(np.hypot(*np.diff(K[:,:2],axis=0).T))];n=int(t[-1]/3);u=np.linspace(0,t[-1],n);P=np.c_[np.interp(u,t,K[:,0]),np.interp(u,t,K[:,1])];y=PchipInterpolator(t,K[:,2])
    fix=np.zeros(n,bool);G=unary_union([lrect(l) for l in lots]);pin={}
    for q in(D_,C_,B_,A_):
        i=int(np.argmin(np.hypot(*(P-q).T)));pin[i]=q
    for i in(0,n-1,n-2):pin[i]=P[i].copy()
    from shapely.ops import nearest_points
    for it in range(900):
        Q=P.copy();Q[1:-1]=P[1:-1]*.7+(P[:-2]+P[2:])*.15
        if it<894:
            for i in range(n):
                p=Point(Q[i]);d=G.distance(p);w=WANT(i/n)
                if d<w:
                    c=np.array(nearest_points(G,p)[0].coords[0]);v=Q[i]-c
                    if d<1e-6:e=np.array(G.boundary.interpolate(G.boundary.project(p)).coords[0]);v=e-Q[i];Q[i]+=v*.6
                    else:Q[i]+=v/d*(w-d)*.9
        for i,q in pin.items():Q[i]=Q[i]*.5+q*.5
        P=Q
    H_=y(np.linspace(0,t[-1],n))   # height of the water: down a short run of rapids below the bridge on River Street, then level all the way to the sea
    i0=int(np.argmin(np.hypot(*(P-B_).T)));i1=i0+int(np.argmax(P[i0:,0]<66.));i2=int(np.argmin(np.hypot(*(P-A_).T)))+4;H_[i0:i1+1]=PchipInterpolator([i0-2,i0,i1,i1+1],[H_[i0-2],H_[i0],WY,WY])(np.arange(i0,i1+1));H_[i1:i2]=WY;H_[i2:]=np.interp(-P[i2:,0],[-P[i2,0],44.,60.],[WY,-.35,-.36]);return np.c_[P,H_]
from scipy.interpolate import PchipInterpolator
WANT=lambda f:6.4 if f>.42 else 5.0
def hug(RL):   # below the rapids it keeps close to the backs of the lots on Shore Road
    from scipy.ndimage import maximum_filter1d,gaussian_filter1d
    G=unary_union([lrect(l) for l in lots if l['st']=='A' and l['s']>0]);o=RL.copy()
    def env(z):q=G.intersection(LineString([(0,z),(90,z)]));return 0. if q.is_empty else q.bounds[2]
    zs=np.arange(-112.,84.,1.);e=np.array([env(z) for z in zs]);ok=e>5;e=np.interp(zs,zs[ok],e[ok]);e=gaussian_filter1d(maximum_filter1d(e,9),5.)
    for i,(x,z,y) in enumerate(RL):
        if x<68 and -106<z<90:
            k=min(1,max(0,(z+106)/14))*min(1,max(0,(90-z)/9));k=k*k*(3-2*k);o[i,0]=x*(1-k)+(np.interp(z,zs,e)+6.3)*k
    for _ in range(9):q=o.copy();q[1:-1,:2]=o[1:-1,:2]*.6+(o[:-2,:2]+o[2:,:2])*.2;m=(o[:,0]<72)&(o[:,1]>-108)&(o[:,1]<94)&(o[:,0]>30);o[m]=q[m]
    return o
RL=hug(river())
_s=np.linspace(0,1,len(RL));RWD=2.6+1.3*np.clip(_s*2.2,0,1)+.35*np.clip((66-RL[:,0])/10,0,1)+np.clip((_s-.93)/.07,0,1)*2.8   # half the width
def ribbon(L,w):   # the outline of a band of changing width
    L=np.asarray(L)[:,:2];T=np.gradient(L,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.c_[-T[:,1],T[:,0]];return Polygon(np.r_[L+N*np.asarray(w)[:,None],(L-N*np.asarray(w)[:,None])[::-1]]).buffer(0)
RIBBON=ribbon(RL,RWD)
QW=.35;WZONE={l['id']:lrect(l,6.,l.get('dp',DEP[l['t']])+QW,{'M':13.4,'S':8.95,'L':20.9,'R':28.4}[l['t']]+(1.2 if l['t']!='S' else .05)) for l in lots if l['id'] in WATER}   # a quay wall stands at the back of these lots, right in the water
def basin():
    L={l['id']:l for l in lots};out=[];a,b=L['A1R'],L['B1L']
    ea=np.array(lrect(a,34.,DEP['M']+QW,13.4).exterior.coords)[1:3];eb=np.array(lrect(b,36.,DEP['R']+QW,28.4).exterior.coords)[1:3];ea=ea[np.argsort(ea[:,1])];eb=eb[np.argsort(eb[:,1])];d=eb[1]-eb[0]   # a small harbor between Shore Road and River Street, open to the river
    b0=RL[(RL[:,1]>56)&(RL[:,1]<72)&(RL[:,0]<70)][-1,:2];b1=RL[(RL[:,1]>76)&(RL[:,0]>26)&(RL[:,0]<60)][-1,:2]
    out.append(Polygon([b1,b0,b0+[3.6,0],eb[0]+d*.02,eb[0]+d*.945,ea[1]+[2.,4.5],ea[1],ea[0],ea[0]-[8.,1.2]]))
    for k in WATER:   # and a little bay behind every lot that the river itself does not touch
        if k in('A1R','B1L'):continue
        l=L[k];u=l.get('dp',DEP[l['t']])+QW;out.append(lrect(l,u,u+9.5,{'M':14.2,'S':8.95,'L':21.4}[l['t']]).intersection(RIBBON.buffer(14.)))
    keep=unary_union([lrect(q).buffer(1.5,join_style=2) for q in lots if q['id'] not in WATER]+list(WZONE.values()));kw=unary_union([lrect(L['B4L']).buffer(1.5,join_style=2),*WZONE.values()]);one=lambda U:max(U.geoms,key=lambda q:q.area) if hasattr(U,'geoms') else U
    U=unary_union([RIBBON]+out).difference(keep);U=one(U.buffer(-1.6).buffer(4.).buffer(-2.4)).difference(keep);return one(unary_union([one(U),RIBBON.difference(kw)]).buffer(.6).buffer(-.6)).simplify(.03)
RIVER=basin();BANK=RIVER.buffer(1.5,quad_segs=6).difference(unary_union(list(WZONE.values())))
SHOW=(XS['A'],SHOWZ,180.)   # the showroom: across the south street
if __name__=='__main__':
    import cv2;K=2.6;X0,Y0=-95.,ends['A',2][1]-45;W_,H_=int(480*K),int((SHOWZ+100-Y0)*K);im=np.full((H_,W_,3),(150,190,150),'u1');px=lambda c:((np.asarray(c)[:,:2]-[X0,Y0])*K).round().astype('i4')
    def dr(g,c,e=None):
        for p in(g.geoms if hasattr(g,'geoms') else [g]):cv2.fillPoly(im,[px(p.exterior.coords)]+[px(i.coords) for i in p.interiors],c);e and cv2.polylines(im,[px(p.exterior.coords)],True,e,1,16)
    dr(box(-95,-400,-40,400),(170,215,235));dr(box(-95,-400,-44,400),(200,155,90));dr(BANK,(140,185,200));dr(RIVER,(200,150,80))
    R=unary_union([LineString(g['L']).buffer(RW) for g in gaps]+[LineString([b['s'],b['e']]).buffer(RW) for b in bays]+[LineString(l['L']).buffer(RW) for L in LINKS.values() for l in L]+[LineString(L).buffer(RW) for L in HARB.values()]);R=R.buffer(2).buffer(-2);dr(R,(105,105,105))
    for l in lots:g=lrect(l);dr(g,{'M':(142,208,169),'L':(99,181,127),'S':(168,232,211),'R':(140,185,227),'X':(150,210,120),'K':(120,170,230)}[l['t']],(60,60,60));c=px([g.centroid.coords[0]])[0];cv2.putText(im,l['id'],(c[0]-14,c[1]),0,.42,(0,0,0),1,16);cv2.putText(im,str(l['y']),(c[0]-14,c[1]+15),0,.38,(60,60,60),1,16)
    x,z,_=SHOW;dr(box(x-20,z,x+20,z+90),(190,190,190))
    by=lambda st,sd:unary_union([lrect(l) for l in lots if l['st']==st and l['s']==sd])
    print('between',[(a+b,round(by(a,1).distance(by(b,-1)),1)) for a,b in('AB','BC','CD')],'coast',round(by('A',-1).bounds[0],1))
    hits=[(a['id'],b['id'],round(lrect(a).intersection(lrect(b)).area,1)) for i,a in enumerate(lots) for b in lots[:i] if lrect(a).intersection(lrect(b)).area>.05]
    print('overlap',hits);print('river near lots',[(l['id'],round(lrect(l).distance(RIVER),1)) for l in lots if lrect(l).distance(RIVER)<3]);print('road in lots',[(l['id'],round(lrect(l).distance(R),1)) for l in lots if lrect(l).distance(R)<2.5]);print('lots',len(lots),'x',min(lrect(l).bounds[0] for l in lots),max(lrect(l).bounds[2] for l in lots),'z',ends['A',2],ends['D',2])
    cv2.imwrite('plan.png',im)
