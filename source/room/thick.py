"""How thick the outside walls of each house are. The houses are drawn with a wall of 14 cm; here the outside of a stone, brick or earth house moves outward as a whole,
so that the rooms, and everything in them, stay where they are. Used by house.py (shell, trim, doorways), startfile() (what stands on porches) and street.py (what blocks the way)."""
import numpy as np
BASE=.14
# whole thickness in meters
T=dict(singa=.30,sanaa=.60,gonda=.70,haban=.56,baire=.44,lagos=.44,telav=.26,scot=.70,thai=.14,sydn=.30,hanoi=.24,andal=.46,gyre=.30,gyrea=.30,gyreb=.30,gyrec=.30,djen=.50,pueb=.70,oasis=.50,cairo=.50,jord=.60,levan=.50,tokyo=.26,hoop=.30,hoopa=.30,hoopb=.30,hoopc=.30,havel=.60,persi=.55,tashk=.50,himal=.46,colon=.34,recre=.28,libr=.42,pent=.36,penta=.36,pentb=.36,pentc=.36,pentd=.36,cotta=.60,villa=.50,brown=.36,paris=.50,dutch=.36,school=.46,factory=.50,vien=.55,venez=.46,neocl=.40,montr=.36,cresc=.42,riad=.50,jer=.70,swah=.50,
 bavar=.46,bauh=.30,sovi=.32,lodge=.30,octa=.40,castle=.80,lhouse=.60,chato=.80,bohem=.90,earth=.28)
PARTY={'singa','haban','baire','beij','hanok','sydn','hanoi','pueb','djen','andal','brown','paris','dutch','vien','venez','cresc','riad','swah','montr','sovi','barca','jer','sanfr','factory','havel','tashk','persi','cairo','oasis'}   # stand wall to wall with their neighbors: the walls between them keep their place
THINR={'octa':('cup',),'lhouse':('lamp',)}   # light lookouts on top: wood, iron and glass, as thin as ever
TOWER={'lhouse'}   # only the round tower is masonry, the keeper's house beside it is a light frame
OWN={'lagos','telav','gyre','gyrea','gyreb','gyrec','jord','levan','hoop','hoopa','hoopb','hoopc','himal','octa','pent','penta','pentb','pentc','pentd'}   # drawn with its thick walls in its own file
PORCH={'himal'}   # of these, the ones whose porches still move out by themselves
STOOP={'bohem':('porch',-2.5,2.5,16.14,17.70)}   # a landing in front of a gateway: the gateway grows narrower, the landing moves out with the front
COURT={'singa','haban','baire','sydn','djen','pueb','andal','riad','jer','swah','havel','tashk','persi','cairo','oasis'}   # houses round a court: only the walls to the street and the back grow, the court keeps its size
THATCH={'cotta':('trenc','pine')}
MANSARD={'paris'}   # steep attic roofs move out whole, with their dormers
MAPONLY=dict(nasr=.44,barca=.60,deco=.26,mill=.60,bunkr=.60,glas=.24,calco=.22,spanish=.24,greek=.18,tudor=.20,finca=.22,kyoto=.14,dacha=.20,torf=1.0,svalb=.24,stak=.22)   # only drawn so on the floor map: earth all round, or a light wall that is right as it is
def total(nm):return T.get(nm,MAPONLY.get(nm,.16))
def comps(P,F):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    _,w=np.unique(np.round(P*5000).astype(int),axis=0,return_inverse=True);w=w.ravel();J=np.asarray(F).reshape(-1,3);J=w[J];k=w.max()+1
    return cc(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(k,k)),False)[1][w]
class Thick:
    def __init__(s,nm,Hs):
        s.nm=nm;s.d=max(0.,T.get(nm,BASE)-BASE);s.H=Hs['H'];s.R=[tuple(r) for r in Hs['rooms']];s.out=Hs.get('out',{});s.on=s.d>.02;s.party=nm in PARTY;s.y=[r[8] if len(r)>8 else 0. for r in s.R];s.h=[r[9] if len(r)>9 else s.H for r in s.R];s.rnd=Hs.get('round',{});s.tw=Hs.get('thin',());s.still=Hs.get('still')   # still(lo,hi): parts of the outside drawn where they belong already
        s.thin={i for i,r in enumerate(s.R) if r[0] in THINR.get(nm,())};ins=[i for i in range(len(s.R)) if i not in s.out];s.ins=ins;s.ytop=min(s.y[i] for i in s.thin) if s.thin else None;s.xm=(min(s.R[i][2] for i in ins),max(s.R[i][3] for i in ins));s.W=[];s.s={};s.new=list(s.R);s.zm=(min(s.R[i][4] for i in ins),max(s.R[i][5] for i in ins)) if s.nm in COURT else None
        if s.on:
            for k in s.out:
                if s.nm not in TOWER and (s.nm not in OWN or s.nm in PORCH) and k not in Hs.get('fix',()):s._outdoor(k)
            K=[k for k in s.out if k in s.s]
            for a in K:   # two courts that moved into one another: the paving of the one that moved ends where the other begins
                for b in K:
                    A,B=s.new[a],s.new[b]
                    if a==b or abs(s.y[a]-s.y[b])>.05:continue
                    o=[min(A[i+1],B[i+1])-max(A[i],B[i]) for i in(2,4)]
                    if min(o)<.01:continue
                    j=int(o[1]<o[0])
                    if not s.s[a][0][j]:continue
                    r=list(A);i=2+2*j
                    if r[i]+r[i+1]>B[i]+B[i+1]:r[i]=B[i+1]
                    else:r[i+1]=B[i]
                    s.new[a]=tuple(r)
            if s.nm in STOOP:   # counted as one more porch, after all the rooms
                q=STOOP[s.nm];k=next(i for i in s.out if s.R[i][0]==q[0]);a=list(s.new[k]);a[5]+=s.d;s.new[k]=tuple(a);s.s[len(s.R)]=([0.,s.d],{'z'});s.R=s.R+[('stoop','',*q[1:],0,0,s.y[k],1.2)];s.y=s.y+[s.y[k]];s.h=s.h+[1.2]
    def _outdoor(s,k):   # a porch moves out with the wall it stands against; a court between walls grows smaller
        A=s.R[k];side=set()
        if s.zm:
            r=list(A);v=[0.,0.];d=s.d;lo,hi=s.zm
            if A[4]>hi-.3:v[1]=d
            elif A[5]<lo+.3:v[1]=-d
            else:r[4]-=d*(A[4]<lo+.35);r[5]+=d*(A[5]>hi-.35)
            r[4]+=v[1];r[5]+=v[1];s.s[k]=(v,side);s.new[k]=tuple(r);return
        for i in s.ins:
            B=s.R[i]
            if not(s.y[i]-1.3<s.y[k]<s.y[i]+s.h[i]-.5):continue
            ox=min(A[3],B[3])-max(A[2],B[2]);oz=min(A[5],B[5])-max(A[4],B[4])
            for q,g,o in(('z',A[4]-B[5],ox),('Z',B[4]-A[5],ox),('x',A[2]-B[3],oz),('X',B[2]-A[3],oz)):
                if -.05<g<.3 and o>.3:side.add(q)
        r=list(A);d=s.d;v=[0.,0.]
        for ax,(lo,hi),(a,b) in((0,'xX',(2,3)),(1,'zZ',(4,5))):
            l,h=lo in side,hi in side
            if l and h:r[a]+=d;r[b]-=d
            elif l or h:v[ax]=d if l else -d;r[a]+=v[ax];r[b]+=v[ax]
        s.s[k]=(v,side);s.new[k]=tuple(r)
    def side(s,SIDE):   # the outside of a bent wall, straight away where it belongs
        def f(r,w,out=0.):
            q=SIDE(r,w,out)
            if s.on and out>.05 and r not in s.thin:q0=q.Q;q=SIDE(r,w,out+s.d);q.q0=q0
            return q
        return f
    def stairs(s,L):   # flights that begin or end on a porch move with it
        if not s.on:return L
        o=[]
        for q in L:
            k=q['a'] if q['a'] in s.s else q['b'] if q['b'] in s.s else None
            if k is not None and s.s[k][0]!=[0.,0.]:
                dx,dz=s.s[k][0];q=dict(q)
                for n in('x0','x1','cx'):
                    if n in q:q[n]+=dx
                for n in('z0','z1','cz'):
                    if n in q:q[n]+=dz
                if 'well' in q:a,b,c,d=q['well'][:4];q['well']=(a+dx,b+dx,c+dz,d+dz,*q['well'][4:])
            o.append(q)
        return o
    def sides(s,i):   # the walls round a room, for the floor map: thickness on each side
        if i in s.out:return [BASE]*4
        A=s.R[i];t=total(s.nm);cel=s.y[i]<-1.2 and s.nm not in('yach','sailb','hbot');o=[]
        for w in range(4):
            lo,hi=(A[2],A[3]) if w in(0,2) else (A[4],A[5]);f=(A[4],A[2],A[5],A[3])[w];g=1 if w>1 else -1;v=BASE
            for u in np.linspace(lo+.05,hi-.05,9):
                x,z=(u,f+g*.3) if w in(0,2) else (f+g*.3,u)
                if any(j!=i and abs(s.y[j]-s.y[i])<.6 and s.R[j][2]-.15<x<s.R[j][3]+.15 and s.R[j][4]-.15<z<s.R[j][5]+.15 for j in s.ins):continue
                if s.zm and w in(0,2) or s.zm and not(abs(f-s.xm[0])<.05 or abs(f-s.xm[1])<.05):v=max(v,min(t,.34))
                v=max(v,(BASE+(s.at(w,u,s.y[i]+1.2,f+g*BASE) if i not in s.rnd else s.d) if s.on else t),max(.30,t) if cel else 0)
                if s.party and w in(1,3) and s.on and not cel:v=max(v,round(min(.32,.7*t),2))   # half of the wall it shares with the neighbor
            o.append(BASE if (i,w) in s.tw else v)   # a wooden gable among walls of turf
        return o
    # ---- the outside walls as drawn
    def _in(s,x,z,y,tol=0.):return any(s.R[i][2]-tol<x<s.R[i][3]+tol and s.R[i][4]-tol<z<s.R[i][5]+tol and s.y[i]-.4<y<s.y[i]+s.h[i]+.25 for i in s.ins)
    def _top(s,x,z,y):return max([s.y[i]+s.h[i] for i in s.ins if s.R[i][2]<x<s.R[i][3] and s.R[i][4]<z<s.R[i][5] and s.y[i]<y]+[-99.])
    def turrets(s):   # thin round turrets on a corner: each moves in one piece
        s.T=[]
        if s.nm=='castle':
            import castle
            for cx,cz,r,y0,y1,h in castle.TUR:s.T.append([cx,cz,r+.42,y0-1.1,y1+(h+3. if h else 1.6),[0.,0.]])
    def turret(s,lo,hi):
        for q in getattr(s,'T',()):
            if lo[0]>q[0]-q[2] and hi[0]<q[0]+q[2]+(.6 if lo[1]>q[4]-2. else 0) and lo[2]>q[1]-q[2] and hi[2]<q[1]+q[2] and lo[1]>q[3] and hi[1]<q[4]:return q[5]
        return None
    def walls(s,PL):
        s.turrets()
        s._walls(PL)
        for q in s.T:
            d=s.off(np.array([(q[0]+a,y,q[1]+b) for a in(-.5,0,.5) for b in(-.5,0,.5) for y in np.linspace(q[3]+1.3,q[4]-3.2,7)]),flat=True,hug=False,reach=1.4);q[5]=[float(d[:,a][np.argmax(np.abs(d[:,a]))]) for a in(0,1)]
    def _walls(s,PL):
        for i_,p in enumerate(PL):
            if p[1] not in(20,21,23):continue
            if s.T and not(len(p)>11 and p[11]):
                X=np.array(p[2],float);X=np.array([X,X+np.array(p[3],float)*p[5],X+np.array(p[4],float)*p[6]])
                if s.turret(X.min(0),X.max(0)) is not None:continue
            o,u,v,n=(np.array(q,float) for q in(p[2],p[3],p[4],p[7]));hh=p[6]
            if len(p)>11 and p[11] and not hasattr(p[11][0],'q0'):continue
            if len(p)>11 and p[11]:
                Q=np.asarray(getattr(p[11][0],'q0',p[11][0].Q))[:,1:3];r=p[0];k=s.rnd.get(r,{}) if isinstance(s.rnd,dict) else {};kd=k.get('kind','round');A=s.R[r];M=None
                if isinstance(kd,(tuple,list)):
                    if kd[0]=='pie':M,ap=np.array(kd[1:3],float),float(kd[3])
                    elif kd[0]=='cut' and s.nm=='octa':M,ap=np.zeros(2),max(abs(s.R[i][3]) for i in s.ins if abs(s.y[i]-s.y[r])<.5)
                elif len(Q)>5:   # where the bent stretch has its middle
                    B=np.asarray(getattr(p[11][0],'q0',p[11][0].Q));m=(np.abs(B[:,3:5]).max(1)<.9995);m=m if m.sum()>3 else np.ones(len(B),bool);C=B[m][:,1:3];v=np.linalg.lstsq(np.c_[2*C,np.ones(len(C))],(C**2).sum(1),rcond=None)[0];M=v[:2];ap=(v[2]+M@M)**.5-BASE
                s.W.append(dict(k='c',Q=Q,y0=o[1]-hh,y1=o[1],d=s.d,r=r,M=M,ap=ap+BASE if M is not None else 0.));continue
            ax=0 if abs(n[0])>.9 else 1 if abs(n[2])>.9 else None
            if ax is None or abs(v[1]+1)>.01:continue
            sg=np.sign(n[0] if ax==0 else n[2]);at=o[0] if ax==0 else o[2];o_=at;at=sg*min(sg*at,sg*(at+u[2*ax]*p[5]));a0=o[2] if ax==0 else o[0];us=u[2] if ax==0 else u[0];a,b=sorted((a0,a0+us*p[5]));m=(a+b)/2;ym=o[1]-hh/2;ok=False
            if s.party and ax==0 and (abs(at-(s.xm[0]-BASE))<.35 and sg<0 or abs(at-(s.xm[1]+BASE))<.35 and sg>0):continue
            if s.zm and (ax==0 or abs(at-(s.zm[0]-BASE))>.4 and abs(at-(s.zm[1]+BASE))>.4):continue
            if s.nm in TOWER or s.nm in OWN:continue
            for f in(.5,.12,.88,.3,.7):   # an outer wall has a room behind it and none before it
                m=a+(b-a)*f;i=at-sg*.40;j=at+sg*.30;P=lambda c:(c,m) if ax==0 else (m,c)
                inn=s._in(*P(i),ym) or s._top(*P(i),ym)>s._top(*P(j),ym)+.5 or ym<0 and s._in(*P(i),1.);ou=s._in(*P(j),ym,-.02)
                if inn and not ou:ok=True;break
            if ok:s.W.append(dict(i=i_,k='a',ax=ax,sg=sg,at=at,o=o_,a=a,b=b,y0=o[1]-hh,y1=o[1],d=s.d))
    def nearw(s,lo,hi):   # the walls that can reach into this box
        k=(len(s.W),sum(w['k']=='c' for w in s.W))
        if getattr(s,'_wk',None)!=k:
            s._wk=k;B=[]
            for w in s.W:
                if w['k']=='c':q=w['Q'];a,b=q.min(0)-3.2,q.max(0)+3.2;B.append((a[0],w['y0']-.7,a[1],b[0],w['y1']+1.3,b[1]))
                else:
                    r=max(3.2,w.get('in',0.)+.1);u=(w['at']-r,w['at']+r);v=(w['a']-1.4,w['b']+1.4);x,z=(u,v) if w['ax']==0 else (v,u);B.append((x[0],w['y0']-.7,z[0],x[1],w['y1']+1.3,z[1]))
            s._wb=np.array(B).reshape(-1,6)
        B=s._wb;return np.nonzero(((B[:,:3]<=hi)&(B[:,3:]>=lo)).all(1))[0]
    def off(s,P,ramp=False,hug=True,reach=.95,soft=False,flat=False):   # how far each spot of the outside moves: x and z apart
        P=np.asarray(P,float).reshape(-1,3);n=len(P);opp=np.zeros((n,2,2));best=np.full((n,2),9e9);A=np.zeros((n,2));al=np.zeros((n,2),bool);cm=np.zeros((n,2),bool);cw=np.full(n,-1);R=3.
        for wi in (range(len(s.W)) if soft or not n else s.nearw(P.min(0),P.max(0))):
            w=s.W[wi]
            if flat and w['k']=='c':continue
            y=(P[:,1]>w['y0']-.6)&(P[:,1]<w['y1']+(9. if soft else 1.2 if ramp else .7))
            if soft and w['k']=='a':R=max(1.,abs(w['at']))
            if w['k']=='c':
                q=w['Q'];M=q.mean(0);bd=np.full(n,9e9);nn=np.zeros((n,2));so=np.zeros(n)
                for a,b in zip(q[:-1],q[1:]):
                    e=b-a;l=e@e
                    if l<1e-9:continue
                    t=((P[:,[0,2]]-a)@e)/l;ends=(t<-.02)|(t>1.02);t=np.clip(t,0,1);v=P[:,[0,2]]-a-t[:,None]*e;dist=np.hypot(*v.T);nv=np.array([e[1],-e[0]])/l**.5;nv=nv if nv@(a-M)>0 else -nv
                    m=dist<bd;bd[m]=dist[m];nn[m]=nv;so[m]=(v@nv)[m]
                m=y&(bd<reach)&(so>-.2)
                if s.nm in TOWER:m&=~((P[:,0]<3.43)&(np.abs(P[:,2]-(M if w['M'] is None else w['M'])[1])>1.3))   # the house's own wall beside the tower stays put
                for k in(0,1):
                    g=m&(bd<best[:,k]);best[g,k]=bd[g];A[g,k]=nn[g,k]*w['d'];cm[g,k]=True;cw[g]=wi
                continue
            ax=w['ax'];o=(P[:,0 if ax==0 else 2]-w['at'])*w['sg'];c=P[:,2 if ax==0 else 0];lo=.65 if not ramp else 1.2;m=y&(c>w['a']-lo)&(c<w['b']+lo)&(o<reach)&(o>(-R if ramp else -w.get('in',.2)));f=np.clip(1+np.minimum(o,0)/R,0,1) if ramp else np.ones(n)
            ab=np.abs(o)+np.maximum(0,np.maximum(w['a']-c,c-w['b']))*.01;
            if ramp:q=m&(np.abs(opp[:,ax,int(w['sg']>0)])<f*w['d']);opp[q,ax,int(w['sg']>0)]=(w['sg']*w['d']*f)[q]
            g=m&(ab<best[:,ax]-1e-6);best[g,ax]=ab[g];A[g,ax]=(w['sg']*w['d']*f)[g];cm[g,ax]=False;cw[g]=-1;al[g,ax]=((c>w['a']+.17)&(c<w['b']-.17))[g]
        if hug and not ramp:   # what lies flat on one wall, away from its ends, does not follow another wall that meets it further on
            for ax in(0,1):
                q=al[:,ax]&(best[:,ax]<best[:,1-ax]);A[q,1-ax]=0
        if ramp:
            for ax in(0,1):
                q=(np.abs(opp[:,ax]).max(1)<s.d*.999)&(best[:,ax]<9e8)&~(np.abs(A[:,ax])>=s.d*.999)&~cm[:,ax];A[q,ax]=opp[q,ax].sum(1)
        s.cw=cw;return A
    def ring(s,P,y0=None):   # a thing on a round or eight-sided wall stretches evenly from the middle of its tower; None: it is on no such wall
        if not any(w['k']=='c' for w in s.W):return None
        P=np.asarray(P,float);lo,hi=P[:,[0,2]].min(0),P[:,[0,2]].max(0)
        if not any(w['k']=='c' and w['M'] is not None and np.hypot(*(np.clip(w['M'],lo,hi)-w['M']))<w['ap']+2. for w in s.W) and (s.ytop is None or P[:,1].min()<=s.ytop-.3):return None
        if s.ytop is not None and P[:,1].min()>s.ytop-.3:return np.zeros((len(P),2))
        for w in s.W:
            if w['k']=='c' and w['M'] is not None and s.nm!='octa' and P[:,1].max()>max(q['y1'] for q in s.W if q['k']=='c' and q['M'] is not None and np.abs(q['M']-w['M']).max()<.1)+.02 and np.hypot(*(P[:,[0,2]]-w['M']).T).max()<w['ap']+.75 and P[:,1].min()>w['y0']-.3:return (P[:,[0,2]]-w['M'])*w['d']/w['ap']
        s.off(P,hug=False);g=s.cw[s.cw>=0]
        if len(g)<.55*len(P):return None
        w=s.W[int(np.bincount(g).argmax())]
        if w['M'] is None or np.hypot(*(P[:,[0,2]]-w['M']).T).max()>w['ap']*(1.09 if s.nm=='octa' else 1.)+1.7:return None
        return (P[:,[0,2]]-w['M'])*w['d']/w['ap']
    def zone(s,lo,hi):   # which porch, balcony or stoop a piece belongs to
        if s.nm in PORCH:return None   # already drawn in its place
        c=(lo+hi)/2;b=None
        for k,(v,side) in s.s.items():
            r=s.R[k]
            if r[0]=='stoop' and c[2]<r[4]+.35:continue   # the stones round the gate stay with the wall
            x0,x1,z0,z1=r[2]-.4,r[3]+.4,r[4]-.4,r[5]+.4;low=s.y[k]<1.
            if v[0]>0:x1+=2.6*low;x0+=.38
            if v[0]<0:x0-=2.6*low;x1-=.38
            if v[1]>0:z1+=2.6*low;z0+=.38
            if v[1]<0:z0-=2.6*low;z1-=.38
            if v==[0.,0.]:continue
            if x0<c[0]<x1 and z0<c[2]<z1 and (low or c[1]>s.y[k]-1.6) and c[1]<s.y[k]+min(s.h[k],3.6)+.9:
                a=(r[3]-r[2])*(r[5]-r[4])
                if b is None or a<b[0]:b=(a,k)
        return None if b is None else b[1]
    def hugs(s,lo,hi):   # a thin thing flat against the wall
        c=np.array([(lo+hi)/2]);return any(w['k']=='a' and w['y0']-.3<c[0,1]<w['y1']+.5 and w['a']-.3<c[0,2 if w['ax']==0 else 0]<w['b']+.3 and max((lo[0 if w['ax']==0 else 2]-w['at'])*w['sg'],(hi[0 if w['ax']==0 else 2]-w['at'])*w['sg'])<.36 and min((lo[0 if w['ax']==0 else 2]-w['at'])*w['sg'],(hi[0 if w['ax']==0 else 2]-w['at'])*w['sg'])>-.45 for w in s.W)
    def corners(s,X):   # the corners of a roof face; those in one line keep in line
        if s.C:
            for g in s.C:
                if len(g[0])==len(X) and np.abs(g[0]-X).max()<.02:return g[1].copy()
        D=s.ring(X)
        if D is not None:return D
        if not (np.abs(s.off(X,hug=False,flat=True))>1e-6).any():return np.zeros((len(X),2))
        D=s.off(X,ramp=True,flat=True);E=D.copy()
        for i in range(len(X)):
            for a in(0,1):
                q=(np.abs(X[:,2*a]-X[i,2*a])<.06)&(np.abs(X[:,1]-X[i,1])<.06);v=D[q,a];E[i,a]=v[np.argmax(np.abs(v))]
        for g in s.C:   # the edge it shares with a steep attic roof
            for i in range(len(X)):
                k=np.nonzero(np.abs(g[0]-X[i]).max(1)<.05)[0]
                if len(k):E[i]=g[1][k[0]]
        return E
    def steep(s,PL):
        s.C=[]
        if s.nm not in MANSARD:return
        L=[]
        for p in PL:
            if p[1]!=22 or len(p)>11 and p[11] or abs(p[7][1])>.6:continue
            o,u,v,n=(np.array(q,float) for q in(p[2],p[3],p[4],p[7]));X=np.array([o+u*a+v*b for a,b in (p[10] if len(p)>10 and p[10] else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])])]);D=s.corners(X)
            if np.ptp(X[:,1])<1.2 or not np.abs(D).any():continue
            a=0 if abs(n[0])>abs(n[2]) else 1;q=D[:,a];D[:,a]=q[np.argmax(np.abs(q))];L.append((X,D));t=X[:,2*(1-a)]
            s.W.append(dict(k='a',ax=a,sg=np.sign(n[2*a]),at=float((X[:,2*a]*np.sign(n[2*a])).max()*np.sign(n[2*a])),a=t.min(),b=t.max(),y0=X[:,1].min()+.7,y1=X[:,1].max()-.5,d=s.d,**{'in':float(np.ptp(X[:,2*a]))+.3}))
        s.C=L
    def tops(s,A,B):   # no wall may stick out through the roof it carries
        def roof(L):
            o=[]
            for p in L:
                if p[1]!=22 or len(p)>11 and p[11] or abs(p[7][1])<.2:continue
                q=[np.array(k,float) for k in(p[2],p[3],p[4],p[7])];X=np.array([q[0]+q[1]*a+q[2]*b for a,b in (p[10] if len(p)>10 and p[10] else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])])]);o.append((X[:,[0,2]],q[0],q[3]))
            return o
        import cv2
        def h(L,x,z,y):   # the lowest roof near this height
            b=None
            for X,o,n in L:
                if cv2.pointPolygonTest(X.astype('f4').reshape(-1,1,2),(float(x),float(z)),True)<-.03:continue
                t=o[1]-((x-o[0])*n[0]+(z-o[2])*n[2])/n[1]
                if abs(t-y)<.6 and (b is None or t<b):b=t
            return b
        RA,RB=roof(A),roof(B);C=[];K=[]
        for p,q in zip(A,B):
            if p[1] not in(20,21,23) or len(p)>11 and p[11] or abs(p[4][1]+1)>.01:C.append(q);continue
            n=np.array(p[7],float);f=lambda P,a,b:np.array(P[2],float)+np.array(P[3],float)*a+np.array(P[4],float)*b
            pa=p[10] if len(p)>10 and p[10] else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])];pb=q[10] if len(q)>10 and q[10] else [(0,0),(q[5],0),(q[5],q[6]),(0,q[6])];e=[]
            for (a,b),(a2,b2) in zip(pa,pb):
                X=f(p,a,b);Y=f(q,a2,b2);ha=h(RA,X[0],X[2],X[1]);hb=h(RB,Y[0],Y[2],Y[1]);e.append(max(0.,Y[1]-hb+.012) if ha is not None and hb is not None and X[1]<ha+.012 and Y[1]>hb-.012 else 0.)
            if max(e)<1e-6:C.append(q);continue
            q=list(q);K.append((np.array(p[7],float),float(np.array(p[7],float)@np.array(p[2],float)),p[2][1],max(e)))
            if len(q)>10 and q[10]:q[10]=[(a,b+k) for (a,b),k in zip(q[10],e)]
            else:k=max(e);q[2]=(q[2][0],q[2][1]-k,q[2][2]);q[6]-=k;q[9]=[(a,b,max(0.,c-k),d-k) for a,b,c,d in q[9]]
            C.append(tuple(q))
        for i,(p,q) in enumerate(zip(A,C)):   # a gable on top of a wall that was cut reaches down to it
            if p[1] in(20,21,23) and len(q)>10 and q[10] and not(len(p)>11 and p[11]):
                b0=max(b for a,b in q[10]);y0=p[2][1]-max(b for a,b in p[10])
                for n,c,y,k in K:
                    if abs(y-y0)<.02 and n@np.array(p[7],float)>.99 and abs(n@np.array(p[2],float)-c)<.03:q=list(q);q[10]=[(a,b+k+.004 if b>b0-.02 else b) for a,b in q[10]];C[i]=tuple(q);break
        return C
    def flats(s,PL):   # flat roofs of straight pieces: only the edges over a wall move out, seams between the pieces stay
        s.L={};s.FL={};L=[]
        for i,p in enumerate(PL):
            if p[1]<20 or len(p)>11 and p[11] or p[7][1]<.99 or len(p)>10 and p[10] or p[9] or p[2][1]<2.2:continue
            o,u,v=(np.array(q,float) for q in(p[2],p[3],p[4]));X=np.array([o,o+u*p[5],o+v*p[6],o+u*p[5]+v*p[6]])
            if max(abs(u[0]*u[2]),abs(v[0]*v[2]))>1e-6:continue
            L.append((i,X.min(0),X.max(0)))
        for i,lo,hi in L:
            if s.zone(lo,hi) is not None:continue
            E=[[0.,0.],[0.,0.]]
            for a in(0,1):
                b=2*(1-a);g=np.linspace(lo[b]+.05,hi[b]-.05,24)
                for k,sg in((0,-1),(1,1)):
                    e=(lo,hi)[k][2*a];free=np.ones(24,bool)
                    for j,l2,h2 in L:
                        if j!=i and abs(l2[1]-lo[1])<.06 and l2[2*a]<e+sg*.12<h2[2*a]:free&=~((g>l2[b])&(g<h2[b]))
                    if free.sum()<2:continue
                    for w in s.W:
                        if w['k']=='a' and w['ax']==a and w['sg']==sg and abs(w['at']-e)<.45 and w['y0']<lo[1]<w['y1']+.6 and ((g>w['a'])&(g<w['b'])&free).any():E[a][k]=sg*w['d']
            s.L[i]=E;s.FL[i]=(lo,hi)
    def onflat(s,lo,hi):   # stands on a flat roof, away from its edges (a dome, a tank, a stair house)
        for i,(l,h) in getattr(s,'FL',{}).items():
            if lo[1]>l[1]-.6 and lo[1]<l[1]+.4 and hi[1]>l[1]+.3 and lo[0]>l[0]+.12 and hi[0]<h[0]-.12 and lo[2]>l[2]+.12 and hi[2]<h[2]-.12:return True
        return False
    def roofs(s,PL):   # how each face of the roof stretches, for the boards, ribs and caps that lie on it
        s.F=[]
        for p in PL:
            if p[1]!=22 or len(p)>11 and p[11]:continue
            o,u,v,n=(np.array(q,float) for q in(p[2],p[3],p[4],p[7]));X=np.array([o+u*a+v*b for a,b in (p[10] if len(p)>10 and p[10] else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])])]);lo,hi=X.min(0),X.max(0)
            z=s.zone(lo,hi)
            if z is not None:D=np.tile(s.s[z][0],(len(X),1))
            else:D=s.corners(X)
            T=[(0,i,i+1) for i in range(1,len(X)-1)];T=[(X[list(q)][:,[0,2]],D[list(q)]) for q in T];T=[(np.linalg.inv(np.c_[a,np.ones(3)].T),d) for a,d in T if abs(np.linalg.det(np.c_[a,np.ones(3)]))>1e-4];s.F.append((o,n,lo-.45,hi+.45,T))
    one=False
    def onroof(s,P,steep=False,one=False):   # displacement of spots on a roof face, and which spots these are
        b=np.full(len(P),.42);D=np.zeros((len(P),2));s.sd=np.full(len(P),9.)
        for o,n,lo,hi,T in s.F:
            if steep and abs(n[1])>.99:continue
            q=np.abs((P-o)@n);m=np.nonzero((q<b)&((P>=lo)&(P<=hi)).all(1))[0]
            if not len(m) or not T:continue
            L=[(np.c_[P[m][:,[0,2]],np.ones(len(m))]@I.T,d) for I,d in T];w=np.stack([-l.min(1) for l,_ in L]);k=w.argmin(0);w=w.min(0);g=w<.12;b[m[g]]=q[m[g]];s.sd[m[g]]=((P[m[g]]-o)@n)
            for i,(l,d) in enumerate(L):a=g&(k==i);D[m[a]]=l[a]@d
        if one and not s.one and (b<.42).mean()>.6:   # a board or underside that lies along one face all the way goes with that face alone
            q0=s.sd;F=s.F;s.one=True
            for f in F:
                s.F=[f];d,m=s.onroof(P,steep)
                if m.all() and np.ptp(s.sd)<.12:s.F=F;s.one=False;return d,m
            s.F=F;s.one=False;s.sd=q0
        return D,b<.42
    def slant(s,g,y,a,l):   # does a long board climb, or climb and fall again like the edge of a gable?
        k=np.clip(((g-a)/l*5).astype(int),0,4);m=[y[k==i].mean() for i in range(5) if (k==i).any()];return max(m)-min(m)>.2
    def soft(s,P,F):   # thatch: one soft skin that stretches evenly from the ridge to the eaves
        P=np.array(P,float)
        if not len(P):return P
        c=comps(P,F);D=s.off(P,ramp=True,soft=True)
        for i in np.unique(c):
            j=np.nonzero(c==i)[0];z=s.zone(P[j].min(0),P[j].max(0))
            if z is not None:D[j]=s.s[z][0]
            elif np.ptp(P[j],0).max()<4.:
                q=s.off(P[j])
                for a in(0,1):D[j,a]=q[np.argmax(np.abs(q[:,a])),a]
        P[:,0]+=D[:,0];P[:,2]+=D[:,1];return P
    def move(s,P,F):   # a part of the outside, piece by piece
        P=np.array(P,float)
        if not len(P):return P
        c=comps(P,F);k=c.max()+1;lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,c,P);np.maximum.at(hi,c,P);S1=s.off(P);S2=None;used=np.unique(c);order=np.argsort(c,kind='stable');cs=np.searchsorted(c[order],np.arange(k+1));mv={};small=[]
        for i in used:
            if s.still and s.still(lo[i],hi[i]):continue
            j=order[cs[i]:cs[i+1]];z=s.zone(lo[i],hi[i]);e=hi[i]-lo[i]
            v=s.turret(lo[i],hi[i]) if s.T else None
            if v is not None:P[j,0]+=v[0];P[j,2]+=v[1];continue
            D=s.ring(P[j]) if z is None or s.ytop is not None and lo[i,1]>s.ytop-.3 else None
            if D is not None:P[j,0]+=D[:,0];P[j,2]+=D[:,1];continue
            if e[0]>.5 and e[2]>.5 and s.onflat(lo[i],hi[i]):continue
            if z is not None and not s.hugs(lo[i],hi[i]):P[j,0]+=s.s[z][0][0];P[j,2]+=s.s[z][0][1];continue
            big=(e[0]>1.6,e[2]>1.6) if e[1]<2.2*max(e[0],e[2]) or max(e[0],e[2])>3. else (False,False)
            if all(big):
                if S2 is None:S2=s.off(P,ramp=True)
                q=s.off(P[j],ramp=False,hug=False)
                D,m=s.onroof(P[j],one=True) if e[1]>.12 else (0,np.zeros(1,bool))
                if m.mean()>.6:d=np.where(m[:,None],D,S2[j]);P[j,0]+=d[:,0];P[j,2]+=d[:,1]
                elif (np.abs(q)>1e-6).any():P[j,0]+=S2[j,0];P[j,2]+=S2[j,1]
                continue
            if any(big):   # boards, edges and undersides of the roof go with the roof, and so does a beam right under it
                D,m=s.onroof(P[j],one=True);q=s.sd[m]
                if m.mean()>.85 and np.ptp(q)<.3 and (e[1]>.25 or np.abs(q).min()<.12):
                    if S2 is None and not m.all():S2=s.off(P,ramp=True)
                    d=D if m.all() else np.where(m[:,None],D,S2[j]);P[j,0]+=d[:,0];P[j,2]+=d[:,1];continue
            if not any(big):small.append((i,j,z));continue
            for ax,b in((0,big[0]),(1,big[1])):
                v=S1[j,ax]
                if b:
                    sl=e[1]>.25 and s.slant(P[j,2*ax],P[j,1],lo[i,2*ax],e[2*ax])
                    if sl and np.abs(v).max()>1e-6 and S2 is None:S2=s.off(P,ramp=True)
                    P[j,2*ax]+=S2[j,ax] if sl and np.abs(v).max()>1e-6 else v   # long slanting boards follow the slope
                elif np.abs(v).max()>1e-6:P[j,2*ax]+=v[np.argmax(np.abs(v))]
        for i,j,z in small:
            e=hi[i]-lo[i]
            if s.F and e[1]>.2 and any(e[2*a]>.3 and s.slant(P[j,2*a],P[j,1],lo[i,2*a],e[2*a]) for a in(0,1)):   # rafter ends, strips of roof between dormers
                D,m=s.onroof(P[j])
                if m.all() and np.ptp(s.sd)<.25:P[j,0]+=D[:,0];P[j,2]+=D[:,1];continue
            v=np.array([S1[j,ax][np.argmax(np.abs(S1[j,ax]))] for ax in(0,1)]);cc=(lo[i]+hi[i])/2;e=hi[i]-lo[i]
            for q in s.G:   # rings and caps go with the chimney they sit on
                if np.hypot(cc[0]-q[0],cc[2]-q[2])<.22+.25*max(q[5],q[6]) and q[1]-.3<cc[1]<q[3]+.6 and max(e[0],e[2])<max(2.2,1.2*max(q[5],q[6])):v=q[4];break
            else:
                if s.F and not np.abs(v).any() and cc[1]>2.:   # ribs, tiles and vents on a roof
                    D,m=s.onroof(cc[None],True)
                    if m[0]:v=D[0]
            P[j,0]+=v[0];P[j,2]+=v[1]
        return P
    def towers(s,parts):   # chimneys and posts: tall, narrow things that stand up past the roof or outside the walls
        G0=s.G;s.G=[]
        for P,F in parts:
            P=np.asarray(P,float)
            if not len(P):continue
            c=comps(P,F);k=c.max()+1;lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,c,P);np.maximum.at(hi,c,P);S1=s.off(P)
            for i in np.unique(c):
                e=hi[i]-lo[i]
                if e[1]>2. and .2<max(e[0],e[2])<max(1.6,min(3.,e[1]/2.2)) and min(e[0],e[2])>.2:
                    q=S1[c==i];m=(lo[i]+hi[i])/2;z=s.zone(lo[i],hi[i])
                    if z is None or s.hugs(lo[i],hi[i]):s.G.append((m[0],lo[i][1],m[2],hi[i][1],[q[:,a][np.argmax(np.abs(q[:,a]))] for a in(0,1)],e[0],e[2]))
        s.G=G0+s.G;s.G.sort(key=lambda q:-(q[3]-q[1]))
    def stacks(s,PL):   # chimneys and the like made of flat faces: they move as one
        s.K={};L=[]
        for i,p in enumerate(PL):
            if p[1] not in(20,21,23) or len(p)>11 and p[11]:continue
            o,u,v=(np.array(q,float) for q in(p[2],p[3],p[4]));X=np.array([o,o+u*p[5],o+v*p[6],o+u*p[5]+v*p[6]])
            if abs(v[1]+1)>.01 or p[5]>2.4 or p[6]<.5:continue
            L.append((i,X.min(0),X.max(0)))
        G=[]
        for i,lo,hi in L:
            t=[g for g in G if (g[1]<hi+.03).all() and (g[2]>lo-.03).all()];n=[[i],lo,hi]
            for g in t:n=[n[0]+g[0],np.minimum(n[1],g[1]),np.maximum(n[2],g[2])];G.remove(g)
            G.append(n)
        for I,lo,hi in G:
            e=hi-lo
            if len(I)<3 or max(e[0],e[2])>2.4 or min(e[0],e[2])<.15:continue
            if s._in((lo[0]+hi[0])/2,(lo[2]+hi[2])/2,(lo[1]+hi[1])/2,-.1):continue
            y=np.arange(lo[1],hi[1]+.4,.4);Q=np.array([(x,q,z) for q in y for x in(lo[0],hi[0],(lo[0]+hi[0])/2) for z in(lo[2],hi[2],(lo[2]+hi[2])/2)]);d=s.off(Q);v=[d[:,a][np.argmax(np.abs(d[:,a]))] for a in(0,1)]
            for i in I:s.K[i]=v
            s.G.append(((lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2,hi[1],v,e[0],e[2]))
        s.W0=s.W;s.W=[w for w in s.W if w.get('i') not in s.K]
    def plane(s,p,i=-1):   # a flat face of the outside: walls and roofs
        if len(p)>11 and p[11]:return p   # bent ones are drawn anew
        if s.T:
            X=np.array([np.array(p[2],float)+np.array(p[3],float)*a+np.array(p[4],float)*b for a,b in ((p[10] if len(p)>10 and p[10] else None) or [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])])]);v=s.turret(X.min(0),X.max(0))
            if v is not None:q=list(p);q[2]=(p[2][0]+v[0],p[2][1],p[2][2]+v[1]);return tuple(q)
        if i in s.K:q=list(p);q[2]=(p[2][0]+s.K[i][0],p[2][1],p[2][2]+s.K[i][1]);return tuple(q)
        if i in s.L:
            o,u,v=(np.array(q,float) for q in(p[2],p[3],p[4]));Y=[]
            for c in(o,o+u*p[5],o+v*p[6]):
                c=c.copy();q=np.array([o,o+u*p[5]+v*p[6]])
                for a in(0,1):c[2*a]+=s.L[i][a][1 if c[2*a]>q[:,2*a].mean() else 0]
                Y.append(c)
            q=list(p);q[2]=tuple(Y[0]);q[5]=float(np.linalg.norm(Y[1]-Y[0]));q[6]=float(np.linalg.norm(Y[2]-Y[0]));return tuple(q)
        o,u,v,n=(np.array(q,float) for q in(p[2],p[3],p[4],p[7]));sw,sh=p[5],p[6];poly=p[10] if len(p)>10 else None
        if p[1]!=22 and abs(v[1]+1)<.01:
            ax=0 if abs(n[0])>.9 else 1 if abs(n[2])>.9 else None
            if ax is None:return p
            for k,(m,_) in s.s.items():   # the low walls that carry a porch go with it
                a=s.R[k];E=np.array([o,o+u*sw])
                if m!=[0.,0.] and o[1]<s.y[k]+.06 and s.y[k]<1. and (E[:,0]>a[2]-.16).all() and (E[:,0]<a[3]+.16).all() and (E[:,2]>a[4]-.16).all() and (E[:,2]<a[5]+.16).all() and not(m[ax] and abs(o[2*ax]-(a[2+2*ax] if m[ax]>0 else a[3+2*ax]))<.2):q=list(p);q[2]=(p[2][0]+m[0],p[2][1],p[2][2]+m[1]);s.moved=getattr(s,'moved',0)+1;return tuple(q)
            C=np.array([o,o+u*sw])+v*min(sh/2,1.2);d=s.off(np.r_[C,[C.mean(0)]]);t=1-ax;us=u[2*t];N=0.
            if poly and sh>1.4:   # a gable: its foot stands on the walls round the corner
                C2=np.array([o,o+u*sw])+v*(sh-.05);d2=s.off(np.r_[C2,[C2.mean(0)]]);d=np.where(np.abs(d2)>np.abs(d),d2,d)
            for w in s.W:
                if w['k']=='a' and w['ax']==ax and abs(w.get('o',w['at'])-o[2*ax])<.02 and w['sg']*n[2*ax]>0 and w['a']-.01<C.mean(0)[2*t]<w['b']+.01 and abs(w['y1']-o[1])<.02:N=w['sg']*w['d']
            a0,a1=d[0,t]*us,d[1,t]*us   # how much farther the wall begins and ends, along itself
            if N==0:
                q=d[2,ax]
                if q==0 and abs(a0)+abs(a1)<1e-9:return p
                N=q if abs(q)>0 and all(abs(d[i,ax]-q)<1e-6 for i in range(3)) else 0.
            for w in s.W:
                if w['k']=='c' and w['M'] is not None and s.nm!='octa' and w['y0']<o[1]-.1 and w['y1']>o[1]-sh+.1:
                    for e in(0,1):
                        X=(o+u*(a1+sw if e else a0))[[0,2]].copy();X[ax]+=N;r0=w['ap']+w['d'];l=np.hypot(*(X-w['M']))
                        if r0-.02<l<r0+1.6:
                            for k in np.arange(.02,1.3,.02):
                                Y=X.copy();Y[t]+=us*(k if e else -k)
                                if np.hypot(*(Y-w['M']))<r0-.03:
                                    if e:a1+=k
                                    else:a0-=k
                                    break
            o2=o+u*a0;o2[2*ax]+=N;w2=sw+a1-a0;h=[(a-a0,b-a0,c,e) for a,b,c,e in p[9]];q=list(p);q[2]=tuple(o2);q[5]=w2;q[9]=h
            if poly:
                X=np.array([o+u*a+v*b for a,b in poly]);g=s.off(X,ramp=True)[:,t]*us;q[10]=[(0. if a<1e-6 else w2 if a>sw-1e-6 else float(a+g[i]-a0),b) for i,(a,b) in enumerate(poly)]
            return tuple(q)
        uv=poly or [(0,0),(sw,0),(sw,sh),(0,sh)];X=np.array([o+u*a+v*b for a,b in uv]);lo,hi=X.min(0),X.max(0);z=s.zone(lo,hi)
        if z is not None:Y=X+[s.s[z][0][0],0,s.s[z][0][1]]
        else:
            d=s.corners(X)
            if not np.abs(d).any():return p
            Y=X.copy();Y[:,0]+=d[:,0];Y[:,2]+=d[:,1]
        N=sum(np.cross(Y[i]-Y[0],Y[i+1]-Y[0]) for i in range(1,len(Y)-1));N/=np.linalg.norm(N);N=N if N@n>0 else -N;U=u-N*(u@N);U/=np.linalg.norm(U);V=np.cross(N,U);V=V if V@v>0 else -V;c=Y.mean(0);a=(Y-c)@U;b=(Y-c)@V;s.bent=max(getattr(s,'bent',0),float(np.abs((Y-c)@N).max()));O=c+U*a.min()+V*b.min();q=list(p);q[2]=tuple(O);q[3]=tuple(U);q[4]=tuple(V);q[5]=float(np.ptp(a));q[6]=float(np.ptp(b));q[7]=tuple(N);pl=[(float(x),float(y)) for x,y in zip(a-a.min(),b-b.min())]
        rect=not poly and max(min(abs(x),abs(x-q[5]))+min(abs(y),abs(y-q[6])) for x,y in pl)<.002
        if not rect:
            while len(q)<11:q.append(None)
            q[10]=pl
        return tuple(q)
    def at(s,w,m,y,a):   # an opening in the wall on side w (0 z-lo, 1 x-lo, 2 z-hi, 3 x-hi), its middle, height and face: how much deeper it is
        P=np.array([[a,y,m] if w in(1,3) else [m,y,a]],float);d=abs(float(s.off(P)[0][0 if w in(1,3) else 1]))
        if s.nm in OWN:return s.d
        if s.on:   # a porch, loggia or court that has the house wall as its own side
            i=(5,3,4,2)[w];p,q=(4,5) if w in(1,3) else (2,3)
            for k in s.out:
                A,B=s.R[k],s.new[k]
                if abs(A[i]-a)<.2 and A[p]-.05<m<A[q]+.05 and s.y[k]-.35<y<s.y[k]+s.h[k]+.3:d=max(d,abs(B[i]-A[i]))
            if d<.01:   # a front that steps or slants: the wall may stand a little farther out
                ax=0 if w in(1,3) else 1;sg=-1 if w<2 else 1
                for q in getattr(s,'W0',s.W):
                    if q['k']=='a' and q['ax']==ax and q['sg']==sg and q['a']-.05<m<q['b']+.05 and q['y0']-.1<y<q['y1']+.1 and -.05<(q['at']-a)*sg<.75:d=q['d']
        return d
    def box(s,b):   # what blocks the way: x0,x1,z0,z1(,y0,y1)
        x0,x1,z0,z1=b[:4];lo=np.array((x0,0.,z0));hi=np.array((x1,1.,z1));z=s.zone(lo,hi)
        if z is not None:dx,dz=s.s[z][0];return (x0+dx,x1+dx,z0+dz,z1+dz,*b[4:])
        d=s.off([[x0,1.,(z0+z1)/2],[x1,1.,(z0+z1)/2],[(x0+x1)/2,1.,z0],[(x0+x1)/2,1.,z1]]);return (x0+d[0,0],x1+d[1,0],z0+d[2,1],z1+d[3,1],*b[4:])
    def spot(s,x,z):   # the end of the front walk
        b=s.box((x-.05,x+.05,z-.05,z+.05));return (x,(b[2]+b[3])/2)
    def lamp(s,x,y,z):
        c=np.array((x,y,z),float);k=s.zone(c-.05,c+.05);d=s.off([c])[0]
        if k is not None and not np.abs(d).any():d=s.s[k][0]
        return (x+float(d[0]),y,z+float(d[1]))
    def yard(s,VT,n0,SOL,s0,H,gy):   # plants, tubs and trellises set against the walls (kept in world coordinates)
        X,Z,a=H[0],H[1],H[2]*np.pi/180;c,q=np.cos(a),np.sin(a);loc=lambda x,z:((x-X)*c-(z-Z)*q,(x-X)*q+(z-Z)*c);n=0
        def go(lo,hi):
            m=(lo+hi)/2;m[1]=np.clip(m[1],.4,None);d=s.off([m],reach=1.15)[0]
            if not np.abs(d).any():
                k=s.zone(m-.02,m+.02)
                if k is None:return None
                d=s.s[k][0]
            return d[0]*c+d[1]*q,-d[0]*q+d[1]*c   # back into the world
        for k,L in VT.items():
            for i in range(n0.get(k,0),len(L)):
                P=np.asarray(L[i][0],float)
                if not len(P) or P[:,1].max()<.13 or max(np.ptp(P[:,0]),np.ptp(P[:,2]))>3.2:continue
                x,z=loc(P[:,0],P[:,2]);Q=np.c_[x,P[:,1]-gy,z];d=go(Q.min(0),Q.max(0))
                if d is None:continue
                P=P.copy();P[:,0]+=d[0];P[:,2]+=d[1];L[i]=(P,*L[i][1:]);n+=1
        for i in range(s0,len(SOL)):
            q_=SOL[i]
            if q_[0]!='c':continue
            x,z=loc(q_[1],q_[2]);m=np.array((x,.5,z));d=go(m-.05,m+.05)
            if d is not None:SOL[i]=['c',float(q_[1]+d[0]),float(q_[2]+d[1]),*q_[3:]]
        print('moved out with the walls:',n)
    def table(s):   # for the page: what was put on porches and against the outside before the walls grew
        z=[];f=lambda v:round(float(v),3)
        for k,(v,side) in s.s.items():
            r=list(s.R[k]);tx=s.d if {'x','X'}<=side else 0;tz=s.d if {'z','Z'}<=side else 0
            if s.nm in STOOP and r[0]==STOOP[s.nm][0]:r[5]=STOOP[s.nm][3]-.14   # its landing is counted by itself
            if v!=[0.,0.] or tx or tz:z.append([f(r[2]-.12),f(r[3]+.12),f(r[4]-.12),f(r[5]+.12),f(s.y[k]-.3),f(s.y[k]+min(s.h[k]+.3,4.)),f(v[0]),f(v[1]),f(tx),f(tz)])
        w=[[q['ax'],int(q['sg']),f(q['at']),f(q['a']),f(q['b']),f(q['d'])] for q in s.W if q['k']=='a' and q['y0']<1. and q['y1']>.5]
        return dict(z=z,w=w)
def tables(hs):
    import json,pickle,os
    for h in hs:
        p=f'/tmp/claude-0/s/865137171667/scratchpad/ext_{h}.pkl';k=pickle.load(open(p,'rb')).get('tk');f=f'site/start_{h}.json';d=json.load(open(f))
        if k is None or not k.on:d.pop('tk',None)
        else:
            d['tk']=k.table()
            for q in d['tk']['z']:q[0]=round(q[0]+.012,3);q[1]=round(q[1]-.012,3);q[2]=round(q[2]+.012,3);q[3]=round(q[3]-.012,3)   # a door in the wall itself stays in it
        json.dump(d,open(f,'w'));print(h,'zones',len(d.get('tk',{}).get('z',[])),'walls',len(d.get('tk',{}).get('w',[])))
if __name__=='__main__':
    import sys,thick;thick.tables(sys.argv[1:])
