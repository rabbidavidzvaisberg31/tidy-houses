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
        if kind!='raw':continue
        _,_,x0,x1,z0,z1,*_=P['rooms'][r];t=Y[r]+HH[r];m=g((r,4),'pine');W=wells(P,r);along=x1-x0<=z1-z0   # joists run the short way
        a0,a1,b0,b1=(z0,z1,x0,x1) if along else (x0,x1,z0,z1);bx=lambda w,h,u0,u1,c,y:vic.bx(m,'pine',*((u1-u0,h,w) if along else (w,h,u1-u0)),((u0+u1)/2,y,c) if along else (c,y,(u0+u1)/2),r=.002,seg=.5)
        for c in np.arange(a0+.2,a1-.05,.406):
            runs=[(b0,b1)]
            for w in W:
                wa,wb,ca,cb=(w[2],w[3],w[0],w[1]) if along else (w[0],w[1],w[2],w[3])
                if wa-.03<c<wb+.03:runs=[(u,v) for s,e in runs for u,v in((s,ca-.05),(cb+.05,e)) if v-u>.1]
            for u,v in runs:bx(.04,.19,u,v,c,t-.095)
