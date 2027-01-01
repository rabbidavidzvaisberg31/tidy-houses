"""Basements and cellars given to houses that were first drawn without one. cellar() adds the rooms, the doors between them and the stair, and gives the old furnace room upstairs a new use.
rooms: (id, name, x0, x1, z0, z1, floor colour, yaw, kind); kind 'fin' = finished like the rest of the house, 'raw' = open joists, 'plain' = no skirting, 'vault' = a barrel vault of brick or stone."""
import numpy as np,vic,make as K
Y0,H0=-2.70,2.35
CO,ST,WD,TL=(.45,.44,.42),(.48,.46,.42),(.42,.32,.22),(.55,.54,.50)
def cellar(P,rooms,doors,stair,old=None,y=Y0,h=H0):
    k=len(P['rooms']);kinds=P.setdefault('under',{})
    for i,q in enumerate(rooms):P['rooms'].append((*q[:8],y,h));kinds[k+i]=q[8]
    P['doors']+=[(k+a,k+b,*r) for a,b,*r in doors];P['stairs'].append({**stair,'a':k,'b':stair['b']})
    if old:
        i=[r[0] for r in P['rooms'][:k]].index(old[0]);r=P['rooms'][i];P['rooms'][i]=(old[1],old[2],*r[2:])
def below(b,x0,x1,z0,**k):   # the usual flight: under the one going up, its head at the back
    return {**dict(b=b,x0=x0,x1=x1,z0=z0,z1=z0+3.55,ax=1,s=-1,n=13,well=[x0,x1,z0,z0+3.05]),**k}
def quiet(P):return {i:() for i,k in P.get('under',{}).items() if k!='fin'}   # rooms without skirting, cornice or picture rail
def wells(P,i):return [q['well'] for q in P['stairs'] if q['a']==i and 'well' in q and 'cx' not in q]
def draw(P,g,Y,HH):
    for r,kind in P.get('under',{}).items():
        if kind=='vault':_vault(P,r,g((r,4),'white'),g((r,4),P.get('foot','brickt')),Y[r],HH[r],P.get('foot','brickt'))
        if kind=='conc':_beams(P,r,g((r,4),'concr'),Y[r],HH[r])
        if kind!='raw':continue
        _,_,x0,x1,z0,z1,*_=P['rooms'][r];t=Y[r]+HH[r];m=g((r,4),'pine');W=wells(P,r);along=x1-x0<=z1-z0   # joists run the short way
        a0,a1,b0,b1=(z0,z1,x0,x1) if along else (x0,x1,z0,z1);bx=lambda w,h,u0,u1,c,y:vic.bx(m,'pine',*((u1-u0,h,w) if along else (w,h,u1-u0)),((u0+u1)/2,y,c) if along else (c,y,(u0+u1)/2),r=.002,seg=.5)
        for c in np.arange(a0+.2,a1-.05,.406):
            runs=[(b0,b1)]
            for w in W:
                wa,wb,ca,cb=(w[2],w[3],w[0],w[1]) if along else (w[0],w[1],w[2],w[3])
                if wa-.03<c<wb+.03:runs=[(u,v) for s,e in runs for u,v in((s,ca-.05),(cb+.05,e)) if v-u>.1]
            for u,v in runs:bx(.04,.19,u,v,c,t-.095)

def _beams(P,r,m,y,h):   # a fireproof floor from below: concrete beams the short way across; they stop short of a stair
    _,_,x0,x1,z0,z1,*_=P['rooms'][r];al=x1-x0<=z1-z0;a0,a1,b0,b1=(z0,z1,x0,x1) if al else (x0,x1,z0,z1);n=max(1,round((a1-a0)/1.85));l=(a1-a0)/n;w_=.24;d=.21
    for i in range(1,n) if n>1 else ():
        c=a0+l*i;run=[(b0,b1)]
        for w in wells(P,r):
            wa,wb,ca,cb=(w[2],w[3],w[0],w[1]) if al else (w[0],w[1],w[2],w[3])
            if wa-w_/2-.02<c<wb+w_/2+.02:run=[(u,v) for s,e in run for u,v in((s,ca-.03),(cb+.03,e)) if v-u>.25]
        for u,v in run:
            vic.bx(m,'concr',*((v-u,d,w_) if al else (w_,d,v-u)),((u+v)/2,y+h-d/2+.002,c) if al else (c,y+h-d/2+.002,(u+v)/2),r=.010,seg=.5)
def _vault(P,r,m,b,y,h,ft='brickt'):   # low plastered vaults side by side, a brick arch-foot between them; they stop short of a stair
    _,_,x0,x1,z0,z1,*_=P['rooms'][r]
    for w in wells(P,r):
        if w[0]-x0>x1-w[1]:x1=min(x1,w[0]-.16)
        else:x0=max(x0,w[1]+.16)
    n=max(1,round((z1-z0)/2.1));l=(z1-z0)/n;t=np.linspace(0,1,15);k=13;R=.36
    for i in range(n):
        a=z0+l*i;Z=a+l*t;H=y+h-.012-R*(2*t-1)**2;Xs=np.array([x0,x1]);V=np.array([(x,q,z) for x in Xs for z,q in zip(Z,H)]);F=[];s=len(t);N=np.array([(0,-1,-(4*R*(2*u-1))/l) for u in t]);N/=np.linalg.norm(N,axis=1)[:,None]
        for j in range(s-1):
            for f in((j,j+1,s+j+1),(j,s+j+1,s+j)):
                p=V[list(f)];F.append(f if np.cross(p[1]-p[0],p[2]-p[0])[1]<0 else f[::-1])
        nx=max(1,round((x1-x0)/.8));X=np.linspace(x0,x1,nx+1);V=np.array([(x,q,z) for x in X for z,q in zip(Z,H)]);F=np.array([[c+s*q for c in f] for q in range(nx) for f in F]);m.add('white',V,F,V[:,[0,2]],N=np.tile(N,(nx+1,1)))
        for x,sg in((x0,-1),(x1,1)):   # the ends, closed
            if (sg<0 and x0>P['rooms'][r][2]+.01) or (sg>0 and x1<P['rooms'][r][3]-.01):
                V=np.array([(x,q,z) for z,q in zip(Z,H)]+[(x,y+h,z) for z in Z]);f=[]
                for j in range(s-1):
                    for e in((j,j+1,s+j+1),(j,s+j+1,s+j)):p=V[list(e)];f.append(e if np.cross(p[1]-p[0],p[2]-p[0])[0]*sg>0 else e[::-1])
                m.add('white',V,np.array(f),V[:,[2,1]],N=np.tile((sg*1.,0,0),(2*s,1)))
    for i in range(n+1):
        z=z0+l*i;d=.24;c=min(max(z,z0+d/4),z1-d/4) if i in(0,n) else z;vic.bx(b,ft,x1-x0,.10,d if 0<i<n else d/2,((x0+x1)/2,y+h-R-.045,c),r=.004,seg=.6)
