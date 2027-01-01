"""Round and many-sided rooms. Everything of such a room is first built against the four straight sides of the square around it;
this bends it into place. A side is a chain of stations: [c, x, z, nx, nz, l] with c the place along the straight side, (x, z) where that is on the
real wall, n pointing into the room and l the length walked along the wall. Windows and doors stand in short flat stretches of their own width."""
import numpy as np
from math import pi,sin,cos,asin,hypot,atan2
DIR=((0,-1),(-1,0),(0,1),(1,0));ALO=((1,0),(0,1),(1,0),(0,1))
CAS=.13   # flat wall left on either side of an opening, for its casing
def stations(R,w,ops,out=0.,flat=.58,kind='round',step=6.):   # R: a row of rooms; ops: (from, to, wall left on either side) of the openings; out: how far outside the room's face
    x0,x1,z0,z1=R[2:6];C=np.array([(x0+x1)/2,(z0+z1)/2]);lo,hi=(x0,x1) if w in(0,2) else (z0,z1);half=(hi-lo)/2;mid=(lo+hi)/2;d,e=np.array(DIR[w],float),np.array(ALO[w],float);Q=[]
    def add(c,p,n):Q.append([c,*p,*(np.asarray(n)/np.linalg.norm(n))])
    if isinstance(kind,(tuple,list)) and kind[0]=='cut':   # ('cut', {corner: d}): corners (0 x0z0, 1 x1z0, 2 x1z1, 3 x0z1) cut off at 45 degrees; the slanting piece belongs to side 0 or 2, so windows fit in it
        K_=kind[1];V=[];I={}
        for i,(x,z,e1,e2) in enumerate(((x0,z0,(0,1),(1,0)),(x1,z0,(-1,0),(0,1)),(x1,z1,(0,-1),(-1,0)),(x0,z1,(1,0),(0,-1)))):
            t=K_.get(i,0);I[i]=(len(V),len(V)+(t>0));V+=[(x+e1[0]*t,z+e1[1]*t),(x+e2[0]*t,z+e2[1]*t)] if t else [(x,z)]
        V=[np.array(v,float) for v in V];m_=len(V);nn=[]
        for i in range(m_):t=V[(i+1)%m_]-V[i];t/=hypot(*t);nn.append(np.array([t[1],-t[0]]))
        o=[V[i]+(nn[i-1]+nn[i])/(1+nn[i-1]@nn[i])*out for i in range(m_)];cot=[float(np.sqrt((1-nn[i-1]@nn[i])/(1+nn[i-1]@nn[i]))) for i in range(m_)]
        i,j={0:(0,1),2:(3,2),1:(0,3),3:(1,2)}[w];(ia,ib),(ja,jb)=I[i],I[j];n=-np.array(DIR[w],float);di,dj=K_.get(i,0),K_.get(j,0);R_=[]
        if w in(0,2):
            e0,k0=(ia,ib) if w==0 else (ib,ia);e1,k1=(jb,ja) if w==0 else (ja,jb)   # the far end of the slanting piece, and where it meets the straight one
            if di:q=-nn[ia];R_+=[[lo,*o[e0],*q],[lo+di,*o[k0],*q]]
            R_+=[[lo+di,*o[k0],*n],[hi-dj,*o[k1],*n]]
            if dj:q=-nn[ja];R_+=[[hi-dj,*o[k1],*q],[hi,*o[e1],*q]]
        else:
            e0=ia if w==1 else ib;e1=jb if w==1 else ja
            R_=([[lo,*o[e0],*n]] if di else [])+[[lo+di,*o[e0],*n],[hi-dj,*o[e1],*n]]+([[hi,*o[e1],*n]] if dj else [])
        Q=np.array(R_);l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(Q[:,1]),np.diff(Q[:,2])))]);m=np.zeros(len(Q));m[0],m[-1]=cot[e0],cot[e1];return np.c_[Q,l,m]
    if isinstance(kind,(tuple,list)) and kind[0]=='pie':   # ('pie', cx, cz, r): a piece of a round floor, cut out by straight walls; a side whose line only touches the circle (r from the middle) is all bend
        cx,cz,r=kind[1:];Rc=hypot(r,flat);C=np.array([cx,cz],float);ds=[cz-z0,cx-x0,z1-cz,x1-cx];nb=((1,3),(0,2),(1,3),(0,2))[w];bend_=lambda k:ds[k]>=r-.01;D3=lambda k:np.array(DIR[k],float)
        def meet(k,sd,o):   # where the straight line of side k crosses the circle, on the side sd
            dk=ds[k]+o;q=D3(k)*dk+D3(sd)*np.sqrt((Rc+o)**2-dk*dk);return C+q
        ci=int(w in(1,3))   # which coordinate runs along this side
        def tilt(k,p,o):   # how far a molding's corner lies from the turn, where straight side k meets the bend at p
            a=-D3(k);b=-(p-C)/hypot(*(p-C));c_=float(a@b);return float(np.sqrt(max(0,(1-c_)/(1+c_))))
        if not bend_(w):
            v=C+D3(w)*(ds[w]+out);e0,e1=[],[]
            for j,(k,E) in enumerate(zip(nb,(e0,e1))):
                line=C[ci]+(-1,1)[j]*(ds[k]+out)
                p=v.copy();p[ci]=line;corner=hypot(*(p-C))<Rc+out-1e-4
                if corner:E+=[p,1.]
                else:p=meet(w,k,out);E+=[p,tilt(w,p,out)]
            n=-D3(w);Q=[[lo,*e0[0],*n]];a_=float(meet(w,nb[0],0.)[ci]);b_=float(meet(w,nb[1],0.)[ci])
            if a_>lo+1e-4:Q.append([a_,*e0[0],*n])
            if b_<hi-1e-4:Q.append([b_,*e1[0],*n])
            Q.append([hi,*e1[0],*n]);m0,m1=e0[1],e1[1]
        else:
            Q=[];tt=lambda p:float(atan2((p-C)@e,(p-C)@d))   # the angle from the middle of this side
            def ends(o):
                q=[]
                for j,k in enumerate(nb):q.append((-1,1)[j]*pi/4 if bend_(k) else tt(meet(k,w,o)))
                return q
            t0,t1=ends(0.);u0,u1=ends(out);m0,m1=[0. if bend_(k) else tilt(k,meet(k,w,out),out) for k in nb];pos=lambda t,q:C+(d*cos(t)+e*sin(t))*q
            def arc(a,b,c0,c1,ra,rb):
                n=max(1,int(np.ceil((b-a)*180/pi/step)))
                for i in range(n+1):f=i/n;t=a+(b-a)*f;add(c0+(c1-c0)*f,pos(t,ra+(rb-ra)*f),-(d*cos(t)+e*sin(t)))
            T=u0;c_=lo;r_=Rc+out
            for a,b,cas in sorted(ops):
                c=(a+b)/2;h=(b-a)/2+cas;t=t0+(c-lo)/(hi-lo)*(t1-t0);D=np.sqrt(Rc*Rc-h*h);g=asin(h/Rc)
                assert t-g>=t0-1e-6 and t+g<=t1+1e-6 and c-h>=c_-1e-6 and c+h<=hi+1e-6,('no room for the opening',R[0],w,(a,b),round(t-g-t0,3),round(t1-t-g,3))
                n=d*cos(t)+e*sin(t);tg=-d*sin(t)+e*cos(t);p=C+n*(D+out);A,B=p-tg*h,p+tg*h;ro=hypot(D+out,h);go=atan2(h,D+out);arc(T,t-go,c_,c-h,r_,ro);add(c-h,A,-n);add(c+h,B,-n);T=t+go;c_=c+h;r_=ro
            arc(T,u1,c_,hi,r_,Rc+out)
        Q=np.array(Q);l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(Q[:,1]),np.diff(Q[:,2])))]);m=np.zeros(len(Q));m[0],m[-1]=m0,m1;return np.c_[Q,l,m]
    if isinstance(kind,(tuple,list)):   # ('bay', d): a bay window; its front (side 2) is shorter by d at either end, so its cheeks slant
        c_=kind[1];V=[np.array(v,float) for v in((x0,z0),(x1,z0),(x1-c_,z1),(x0+c_,z1))];nn=[]
        for i in range(4):t=V[(i+1)%4]-V[i];t/=hypot(*t);nn.append(np.array([t[1],-t[0]]))   # away from the room
        o=[V[i]+(nn[i-1]+nn[i])/(1+nn[i-1]@nn[i])*out for i in range(4)];cot=[]
        for i in range(4):co=-(nn[i-1]@nn[i]);cot.append(np.sqrt((1+co)/(1-co)))   # how far along the wall a corner of a trim lies from the turn, for each unit it stands off
        i,j,k={0:(0,1,0),1:(0,3,3),2:(3,2,2),3:(1,2,1)}[w];n=-nn[k];R_=[[lo,*o[i],*n]]+([[lo+c_,*o[i],*n],[hi-c_,*o[j],*n]] if w==2 else [])+[[hi,*o[j],*n]]
        Q=np.array(R_);l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(Q[:,1]),np.diff(Q[:,2])))]);m=np.zeros(len(Q));m[0],m[-1]=cot[i],cot[j];return np.c_[Q,l,m]
    if kind=='oct':   # eight straight sides; the slanting ones belong half to either neighbor
        k=half*(np.sqrt(2)-1);m=half*np.sqrt(2)/2;h=half+out;ko=h*(np.sqrt(2)-1);v=lambda s,o:C+d*(half*np.sqrt(2)/2+o*np.sqrt(2)/2)*1.+e*s*(half*np.sqrt(2)/2+o*np.sqrt(2)/2)
        for s in(-1,1):
            a=[(mid+s*half,v(s,out),-(d+s*e)),(mid+s*k,C+d*h+e*s*ko,-(d+s*e)),(mid+s*k,C+d*h+e*s*ko,-d)]
            for q in(a if s<0 else a[::-1]):add(*q)
    else:
        Rc=hypot(half,flat);ang=lambda t:-(d*cos(t)+e*sin(t));pos=lambda t,r:C+(d*cos(t)+e*sin(t))*r
        F=[]
        for a,b,cas in sorted(ops):
            c=(a+b)/2;h=(b-a)/2+cas;t=(c-mid)/half*pi/4;t=0. if abs(t)<.004 else t;D=np.sqrt(Rc*Rc-h*h);g=asin(h/Rc);F.append((t,g,D,h,c))
        T=-pi/4;c_=lo;r_=Rc+out
        def arc(t0,t1,c0,c1,ra,rb):
            n=max(1,int(np.ceil((t1-t0)*180/pi/step)))
            for i in range(n+1):f=i/n;t=t0+(t1-t0)*f;add(c0+(c1-c0)*f,pos(t,ra+(rb-ra)*f),ang(t))
        for t,g,D,h,c in F:
            assert t-g>=T-1e-6 and t+g<=pi/4+1e-6 and c-h>=c_-1e-6,('openings too close on a round wall',R[0],w,ops,round(t-g-T,3))
            n=d*cos(t)+e*sin(t);tg=-d*sin(t)+e*cos(t);p=C+n*(D+out);A,B=p-tg*h,p+tg*h;ro=hypot(D+out,h)
            go=atan2(h,D+out);arc(T,t-go,c_,c-h,r_,ro);add(c-h,A,-n);add(c+h,B,-n);T=t+go;c_=c+h;r_=ro
        arc(T,pi/4,c_,hi,r_,Rc+out)
    Q=np.array(Q);l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(Q[:,1]),np.diff(Q[:,2])))]);return np.c_[Q,l]
def pie_c(R,w,kind,flat,deg):   # the straight place of the spot that lies at an angle (from +x towards +z) on a bent side of such a room
    d,e=np.array(DIR[w],float),np.array(ALO[w],float);Q=stations(R,w,[],0.,flat,kind);C=np.array(kind[1:3],float);tt=lambda p:atan2((p-C)@e,(p-C)@d);a,b=tt(Q[0,1:3]),tt(Q[-1,1:3]);v=np.array([cos(deg*pi/180),sin(deg*pi/180)]);t=atan2(v@e,v@d);return float(Q[0,0]+(t-a)/(b-a)*(Q[-1,0]-Q[0,0]))
class Side:
    def __init__(s,Q):s.Q=np.asarray(Q,float);s.L=s.Q[-1,5];s.mit=(s.Q[0,6],s.Q[-1,6]) if s.Q.shape[1]>6 else None
    def _i(s,col,v):   # which stretch, and how far along it
        k=s.Q[:,col];i=np.clip(np.searchsorted(k,v,'right')-1,0,len(k)-2);w=k[i+1]-k[i]
        i=np.where((w<1e-9)&(i>0),i-1,i);w=k[i+1]-k[i];return i,np.clip((v-k[i])/np.maximum(w,1e-9),0,1)
    def at(s,v,col=5):   # place and direction of the wall at a length (5) or a straight place (0)
        v=np.atleast_1d(np.asarray(v,float));i,f=s._i(col,v);a,b=s.Q[i],s.Q[i+1];p=a[:,1:3]+(b[:,1:3]-a[:,1:3])*f[:,None];n=a[:,3:5]+(b[:,3:5]-a[:,3:5])*f[:,None];return p,n/np.linalg.norm(n,axis=1,keepdims=True)
    def len(s,c):i,f=s._i(0,np.atleast_1d(np.asarray(c,float)));return s.Q[i,5]+(s.Q[i+1,5]-s.Q[i,5])*f
    def cs(s):return sorted({round(float(c),5) for c in s.Q[1:-1,0]})
    def near(s,P,far=False):   # length along the wall of the spot nearest to each point (n,2)
        A=s.Q[:-1,1:3];D=s.Q[1:,1:3]-A;L2=(D**2).sum(1);best=np.full(len(P),9e9);r=np.zeros(len(P))
        for i in range(len(A)):
            if L2[i]<1e-12:continue
            f=np.clip(((P-A[i])@D[i])/L2[i],0,1);q=((P-A[i]-f[:,None]*D[i])**2).sum(1);m=q<best;best[m]=q[m];r[m]=s.Q[i,5]+f[m]*(s.Q[i+1,5]-s.Q[i,5])
        return r
def bend(P,N,side,w,base,sg):   # corners built against the straight side w (standing at base, room on the side sg), moved to the real wall
    al=w in(0,2);c=P[:,0] if al else P[:,2];o=((P[:,2] if al else P[:,0])-base)*sg;e=np.array(ALO[w],float);d=-np.array(DIR[w],float)
    lo,hi=side.Q[0,0],side.Q[-1,0];p,n=side.at(np.clip(c,lo,hi),0);t=np.stack([n[:,1],-n[:,0]],1);t*=np.sign(t@e)[:,None];p=p+n*o[:,None]+t*(c-np.clip(c,lo,hi))[:,None]
    if side.mit:   # the ends of a molding meet in the corner, whatever its angle
        for q,k,sg_ in((0,side.mit[0],1),(-1,side.mit[1],-1)):
            r=(c-side.Q[q,0])*sg_;f=np.clip(1-np.abs(r-o)/.03,0,1)*(o>1e-4)*(o<.3);p0=side.Q[q,1:3];h=((p-n*o[:,None]-p0)*t).sum(1)*sg_;p=p+t*(sg_*f*(o*k-h))[:,None]
    nc=N[:,0] if al else N[:,2];no=(N[:,2] if al else N[:,0])*sg;q=t*nc[:,None]+n*no[:,None];return np.stack([p[:,0],P[:,1],p[:,1]],1),np.stack([q[:,0],N[:,1],q[:,1]],1)
def slice_(V,ax,cs):   # triangles (m,3,k) cut at each of the places cs along an axis
    out=[]
    for t in V:
        lo,hi=t[:,ax].min(),t[:,ax].max();todo=[t]
        for c in cs:
            if c<=lo+1e-5 or c>=hi-1e-5:continue
            nx=[]
            for u in todo:
                d=u[:,ax]-c
                if (d>=-1e-6).all() or (d<=1e-6).all():nx.append(u);continue
                a=[];b=[]
                for i in range(3):
                    p,q,x,y=u[i],u[(i+1)%3],d[i],d[(i+1)%3]
                    if x>=0:a.append(p)
                    if x<=0:b.append(p)
                    if x*y<0:m=p+(q-p)*(x/(x-y));a.append(m);b.append(m)
                for g in(a,b):nx+=[np.array([g[0],g[i],g[i+1]]) for i in range(1,len(g)-1)]
            todo=nx
        out+=todo
    return np.array(out)
def bend_part(t,side,w,base,sg):   # a finished part of the trim: cut where the wall turns, then bent; runs of window leaves are kept
    P,N,F=(np.asarray(t[k],float) for k in('P','N','F'));F=F.astype(int);C=None if t.get('C') is None else np.asarray(t['C'],float);ax=0 if w in(0,2) else 2;runs=[[-1,0,len(P)]]
    if t.get('lf'):b=t['lf'][0][1];runs=[[-1,0,b]]+[list(q) for q in t['lf']]
    oP,oN,oC,oF,lf,o=[],[],[],[],[],0;cs=side.cs()
    for j,a,b in runs:
        f=F[(F[:,0]>=a)&(F[:,0]<b)]
        if not len(f):continue
        V=np.concatenate([P,N]+([C] if C is not None else []),1)[f];V=slice_(V,ax,cs) if j<0 else V
        # which side of a turn a corner on it belongs to: look a hair towards the middle of its triangle
        v=V.reshape(-1,V.shape[2]);m=np.repeat(V[:,:,ax].mean(1),3);q=v.copy();q[:,ax]+=np.sign(m-v[:,ax])*1e-6;p,n=bend(q[:,:3],v[:,3:6],side,w,base,sg);k,ix=np.unique(np.round(np.c_[p,n,v[:,6:]],5),axis=0,return_inverse=True);ix=ix.ravel()
        nn=k[:,3:6];oP.append(k[:,:3]);oN.append(nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9));oC.append(k[:,6:]);oF.append(ix.reshape(-1,3)+o)
        if j>=0:lf.append([j,o,o+len(k)])
        o+=len(k)
    return dict(P=np.concatenate(oP),N=np.concatenate(oN),F=np.concatenate(oF),**({'C':np.concatenate(oC)} if C is not None else {}),**({'lf':lf} if lf else {}))
def bend_leaf(q,side,w,base,sg,c):   # how a window leaf moves, turned with the flat stretch it stands in
    v=lambda a:bend(np.array([[c,0,base]] if w in(0,2) else [[base,0,c]],float),np.array([a],float),side,w,base,sg)[1][0].round(5).tolist();q=dict(q)
    if 'g' in q:q['p']=bend(np.array([q['p']],float),np.zeros((1,3)),side,w,base,sg)[0][0].round(5).tolist();q['a']=v(q['a'])
    else:q['d'],q['s']=v(q['d']),v(q['s'])
    return q
def run(L):   # the lengths of sides 0..3 -> for each: where it starts on the way all round the room, which way it runs, and how long the whole way is
    t=float(sum(L));return {0:(0.,1,t),3:(float(L[0]),1,t),2:(float(L[0]+L[3]+L[2]),-1,t),1:(t,-1,t)}
def ring(S):   # the sides 0..3 of a room as one closed line, corner after corner
    a=[S[0].Q[:,1:3],S[3].Q[:,1:3],S[2].Q[::-1,1:3],S[1].Q[::-1,1:3]];P=[]
    for q in np.concatenate(a):
        if not P or hypot(*(q-P[-1]))>1e-4:P.append(q)
    if hypot(*(P[0]-P[-1]))<1e-4:P.pop()
    return np.array(P)
def fill(outer,holes=()):   # triangles of a flat shape with openings
    from shapely.geometry import Polygon
    import shapely
    g=Polygon(outer,[]).buffer(0)
    for h in holes:g=g.difference(Polygon(h))
    P=[];F=[]
    for t in shapely.constrained_delaunay_triangles(g).geoms:b=len(P);P+=list(t.exterior.coords)[:3];F.append([b,b+1,b+2])
    P,ix=np.unique(np.round(np.array(P),6),axis=0,return_inverse=True);return P,ix.ravel()[np.array(F)]
circ=lambda x,z,r,n=40:[(x+r*cos(k*2*pi/n),z+r*sin(k*2*pi/n)) for k in range(n)] if n!=8 else [(x+r/cos(pi/8)*cos(k*pi/4+pi/8),z+r/cos(pi/8)*sin(k*pi/4+pi/8)) for k in range(8)]   # n=8: an eight-sided one, r to the middle of its sides

NW=((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))
class Tower:   # the outside of round rooms, for a house's planes()
    def __init__(s,PL,Hs,SIDE,doors,Y0,EXT):s.PL,s.Hs,s.SIDE,s.doors,s.Y0,s.r=PL,Hs,SIDE,doors,Y0,EXT
    def ops(s,r,w):return [(a,b,s.Y0[r]+lo,s.Y0[r]+hi) for q,k,a,b,lo,hi,n in s.Hs['win'] if (q,k)==(r,w)]+[(d['p'],d['q'],s.Y0[d['a']],s.Y0[d['a']]+d['h']) for d in s.doors if (d['a'],d['wa'])==(r,w) or (d['b'],d['wb'])==(r,w)]
    def wall(s,r,mat,y0,y1,col=(.8,.8,.8),sides=(0,1,2,3),out=.14):
        rn=run([s.SIDE(r,k,out).L for k in range(4)])
        for w in sides:
            sd=s.SIDE(r,w,out);p=sd.at([0,sd.L])[0];ch=(p[1]-p[0])/hypot(*(p[1]-p[0]));y1_,y0_=y1+.004,y0-.004;hs=[(float(sd.len(a)[0]),float(sd.len(b)[0]),y1_-hi,y1_-lo) for a,b,lo,hi in s.ops(r,w) if lo<y1 and hi>y0]
            hs=s.inrooms(sd,y0_,y1_,hs)
            s.PL.append((s.r,20+mat,(p[0][0],y1_,p[0][1]),(ch[0],0,ch[1]),(0,-1,0),sd.L,y1_-y0_,NW[w],col,hs,None,(sd,-1,rn[w])))
    def inrooms(s,sd,y0,y1,hs):   # no outside wall where it would stand inside an ordinary room (PLAN['clip'])
        P=s.Hs
        if not P.get('clip'):return hs
        l=np.linspace(0,sd.L,max(8,int(sd.L/.03)));q=np.asarray(sd.at(l)[0])
        for k,r in enumerate(P['rooms']):
            if k in P['out'] or k in P['round']:continue
            f=r[8] if len(r)>8 else 0;lo,hi=max(y0,f-.13),min(y1,f+(r[9] if len(r)>9 else P['H'])+.13);m=(q[:,0]>r[2]-.02)&(q[:,0]<r[3]+.02)&(q[:,1]>r[4]-.02)&(q[:,1]<r[5]+.02)
            if hi-lo<.05 or m.sum()<2:continue
            a,b=float(l[m][0]),float(l[m][-1]);hs=[h for h in hs if h[1]<=a or h[0]>=b or y1-h[2]<=lo or y1-h[3]>=hi]+[(a,b,y1-hi,y1-lo)]
        return hs
    def cone(s,cx,cz,r,y,sl,n=16,cut=None):   # a pointed roof over it: eaves at height y; cut (nx,nz,c,top): what lies at nx*x+nz*z>c below this height stands in a room and is left out
        k=r*sl
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;A=np.array([cx+r*cos(a),y,cz+r*sin(a)]);B=np.array([cx+r*cos(b),y,cz+r*sin(b)]);T=np.array([cx,y+k,cz]);u=(B-A);L=np.linalg.norm(u);u/=L;dn=(A+B)/2-T;d=np.linalg.norm(dn);nn=np.cross(u,dn/d);nn=nn if nn[1]>0 else -nn;o=T-u*L/2
            row=lambda p:s.PL.append((s.r,22,tuple(o),tuple(u),tuple(dn/d),L,d,tuple(nn),(.3,.3,.3),[],p))
            if cut is None:row([(0,d),(L,d),(L/2,0)]);continue
            def half(P,f):   # the part of an outline where f>=0
                R=[]
                for p,q in zip(P,P[1:]+P[:1]):
                    a_,b_=f(p),f(q)
                    if a_>=0:R.append(p)
                    if a_*b_<0:t=a_/(a_-b_);R.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
                return R
            W=lambda p:o+u*p[0]+dn/d*p[1];F=[(0,d),(L,d),(L/2,0)];up=half(F,lambda p:W(p)[1]-cut[3]);lo=half(half(F,lambda p:cut[3]-W(p)[1]),lambda p:cut[2]-cut[0]*W(p)[0]-cut[1]*W(p)[2])
            [row(p) for p in(up,lo) if len(p)>2]

def along(P,F,sd,sg,rn=None):   # for the corners of a bent wall (four to a piece, two triangles each): the way they face and how far along the wall they lie
    if len(F)*2==len(P):m=np.concatenate([np.repeat(sd.near(P[F[i:i+2]].reshape(-1,3).mean(0)[None][:,[0,2]]),4) for i in range(0,len(F),2)])
    else:m=np.zeros(len(P));k=sd.near(P[F].mean(1)[:,[0,2]]);[m.__setitem__(F[:,j],k) for j in range(3)]   # cut to a slanting ceiling: any number of corners
    l=sd.near(P[:,[0,2]]);n=sd.at(l+np.sign(m-l)*2e-4)[1]*sg;return np.stack([n[:,0],0*l,n[:,1]],1),l
