"""Made for the Barcelona apartment house (runs in kit2's namespace, after kit26): wood that grows like stems, iron ribbons, colored glass, broken tile. All our own drawing."""
WAL=(.66,.42,.27);WAR=(.80,.55,.36);IR7=(.07,.072,.078);BR7=(.78,.58,.30);GLS=[(.92,.62,.24),(.88,.44,.20),(.36,.56,.38),(.28,.52,.56),(.90,.82,.60),(.72,.30,.26)]
FB7=['#5f7a6c','#8a3f3a','#c39a4a','#2f4a5c','#d9cdb6','#7a5a78','#b9694f'];WD7=['#ffffff','#d9b48a','#8a5f45','#4a3a34'];TL7=['#ffffff','#7fa3a8','#d8b46a','#b8664a','#6f8a6a','#33475c'];EN7=['#5f7a6c','#d9d2bf','#2f4a5c','#8a3f3a','#c39a4a','#3a3a3c']
def limb(m,mat,p,w,d=None,C=(1,1,1),up=(0,0,1),k=7,n=10,sq=2.6,loop=False,cap=True):   # a bent stem, w wide and d deep (numbers, or lists along the way)
    p=np.array(p,float);p=(np.concatenate([p,p[:1]]) if loop else p);p=curve(p,k) if k else p;N=len(p);t=np.gradient(p,axis=0)
    if loop:t[0]=t[-1]=p[1]-p[-2]
    t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12;f=lambda v:np.interp(np.linspace(0,1,N),np.linspace(0,1,len(np.atleast_1d(v))),np.atleast_1d(v)) if np.ndim(v) else np.full(N,float(v));w=f(w);d=f(w if d is None else d);u=np.array(up,float);s=np.cross(t,u);s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9;b=np.cross(s,t);a=np.linspace(0,2*pi,n+1);c_,s_=np.cos(a),np.sin(a);r=1/(np.abs(c_)**sq+np.abs(s_)**sq)**(1/sq)
    P=p[:,None]+s[:,None]*(w/2)[:,None,None]*(r*c_)[None,:,None]+b[:,None]*(d/2)[:,None,None]*(r*s_)[None,:,None];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];U=np.stack(np.broadcast_arrays(a[None]/(2*pi)*(w.mean()+d.mean())*2,l[:,None]),-1).reshape(-1,2);i=np.arange(N*(n+1)).reshape(N,n+1);A,B_,Q,D=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,B_,Q],np.c_[A,Q,D]]);V=P.reshape(-1,3)
    if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F].mean(1)-p[np.minimum(F[:,0]//(n+1),N-1)]).sum()<0:F=F[:,::-1]
    m.add(mat,V,F,U,C)
    if cap and not loop:
        for e,sg in((0,-1),(N-1,1)):
            q=P[e,:-1];o=p[e]+t[e]*sg*min(w[e],d[e])*.18;V=np.concatenate([q,o[None]]);j=np.arange(n);F=np.c_[j,(j+1)%n,np.full(n,n)];nn=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@t[e]*sg
            m.add(mat,V,F if nn>0 else F[:,::-1],V[:,:2],C)
    return m
def wavy(rx,rz,f=(),n=72,e=2.4):   # an outline: a rounded box with swells in it, f is (how many, how deep, where)
    a=np.linspace(0,2*pi,n+1)[:-1];c,s=np.cos(a),np.sin(a);r=1/(np.abs(c)**e+np.abs(s)**e)**(1/e);r=r*(1+sum(k*np.cos(q*a+h) for q,k,h in f)) if f else r;return np.stack([rx*r*c,rz*r*s],1)
def slab(m,mat,Q,y,t,C=(1,1,1),r=.010,uvrot=False):   # an outline given thickness, its edges eased; lies flat, y is the under side
    Q=np.array(Q,float);n=len(Q);c=Q.mean(0);ln=np.linalg.norm(Q-c,axis=1,keepdims=True);R=[(r,y),(r*.3,y+r*.3),(0,y+min(r,t/2)),(0,y+t-min(r,t/2)),(r*.3,y+t-r*.3),(r,y+t)];V=[];F=[]
    for i,yy in R:q=Q-(Q-c)/ln*i;V.append(np.c_[q[:,0],np.full(n,yy),q[:,1]])
    k=len(R);V+=[V[0].copy(),V[k-1].copy(),[[c[0],y,c[1]]],[[c[0],y+t,c[1]]]];V=np.concatenate(V);j=np.arange(n);j2=(j+1)%n
    for a in range(k-1):F+=[np.c_[a*n+j,(a+1)*n+j2,a*n+j2],np.c_[a*n+j,(a+1)*n+j,(a+1)*n+j2]]
    F+=[np.c_[k*n+j,k*n+j2,np.full(n,(k+2)*n)],np.c_[(k+1)*n+j2,(k+1)*n+j,np.full(n,(k+2)*n+1)]];F=np.concatenate(F);nn=np.cross(V[F[-1,1]]-V[F[-1,0]],V[F[-1,2]]-V[F[-1,0]])[1];F=F if nn>0 else F[:,::-1]
    U=V[:,[0,2]] if not uvrot else V[:,[2,0]];U=U+V[:,[1]]*.7;e=F[(F<k*n).all(1)];N=np.zeros_like(V);N[:k*n]=smooth(V[:k*n],e);N[k*n:(k+1)*n]=N[-2]=[0,-1,0];N[(k+1)*n:(k+2)*n]=N[-1]=[0,1,0];return m.add(mat,V,F,U*1.,C,N)   # the flat faces stay flat, the edge rounds
def upr(m,mat,Q,z,t,C=(1,1,1),r=.008,uvrot=False,c=(0,0,0),**k):   # the same, standing up: the outline is (x,y)
    Q=np.array(Q,float);o=M();slab(o,mat,np.c_[Q[:,0],-Q[:,1]],0,t,C,r,uvrot);return m.merge(o,(c[0],c[1],z+c[2]),rx=pi/2,**k)
mir=lambda p:[(-x,*q) for x,*q in p]
def leg7(m,x,z,h,out=.05,w=.05,C=WAL,mat='oak'):   # a leg like a stem: thick knee, slim ankle, a foot that turns out
    a,b=np.sign(x),np.sign(z);limb(m,mat,[(x,h,z),(x+a*out*.35,h*.80,z+b*out*.35),(x-a*out*.10,h*.42,z-b*out*.10),(x,h*.12,z),(x+a*out*.75,.008,z+b*out*.75)],[w*1.25,w*1.15,w*.72,w*.56,w*.85],None,C,up=(.7,0,.7) if a*b<0 else (.7,0,-.7),k=6)
def whp(m,mat,p,w,C,d=None,**k):return limb(m,mat,p,[w*.35,w,w*1.1,w*.7,w*.25],d,C,**k)   # a whip line, fading at both ends
def gls(m,p,z,C,t=.005,mat='gloss'):upr(m,mat,p,z,t,C,.0015)
def flatg(m,Q,z,mat='mirror'):   # looking glass: one flat face
    Q=np.array(Q,float);n=len(Q);c=Q.mean(0);V=np.r_[np.c_[Q,np.full(n,z)],[[*c,z]]];j=np.arange(n);F=np.c_[j,(j+1)%n,np.full(n,n)];F=F if np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])[2]>0 else F[:,::-1];lo,hi=Q.min(0),Q.max(0);m.add(mat,V,F,V[:,:2] if mat=='mirror' else np.stack([(V[:,0]-lo[0])/(hi[0]-lo[0]),1-(V[:,1]-lo[1])/(hi[1]-lo[1])],1),N=np.tile((0,0,1.),(n+1,1)))
# ---------- seats
def bcsof(w=1.75,n=2):   # a settee whose back rises and falls like a wave
    m=M();D=.78;h=.40;X=w/2
    for s in(-1,1):leg7(m,s*(X-.06),D/2-.06,h-.03,.05,.055);leg7(m,s*(X-.08),-D/2+.07,h-.03,.04,.05);limb(m,'oak',[(s*(X-.04),h-.02,D/2-.06),(s*(X+.02),h+.13,D/2-.05),(s*(X+.0),h+.235,D/2-.14),(s*(X-.02),h+.225,-.02),(s*(X-.04),h+.33,-D/2+.10)],[.06,.045,.07,.055,.05],[.05,.045,.045,.045,.05],WAL,up=(1,0,0),k=8)
    for z in(D/2-.05,-D/2+.08):limb(m,'oak',[(-X+.06,h-.05,z),(-X*.5,h-.085,z+.012*np.sign(z)),(0,h-.055,z+.02*np.sign(z)),(X*.5,h-.085,z+.012*np.sign(z)),(X-.06,h-.05,z)],[.075,.055,.085,.055,.075],.04,WAL,up=(0,0,1),k=8)
    for s in(-1,1):limb(m,'oak',[(s*(X-.06),h-.05,D/2-.06),(s*(X-.05),h-.06,-D/2+.08)],.07,.035,WAL,up=(1,0,0),k=4)
    top=[(-X+.03,h+.05),(-X+.0,h+.38),(-X*.62,h+.60),(-X*.2,h+.52),(X*.22,h+.66),(X*.66,h+.55),(X-.0,h+.36),(X-.03,h+.05)];zz=lambda y:-D/2+.10-(y-h)*.22
    limb(m,'oak',[(x,y,zz(y)) for x,y in top],[.05,.055,.06,.085,.095,.06,.055,.05],.042,WAL,up=(0,0,1),k=9);Q=curve([(x*.955,y-.035) for x,y in top],8)
    P,F,U=grid2(Q,h+.03,zz);m.add('velvet',P,F,U,(1,1,1))
    cush(m,w-.13,.13,D-.16,(0,h+.03,.02),'velvet',puff=.022)
    [whp(m,'oak',[(s*(X-.12),h+.02,zz(h+.02)+.055),(s*X*.70,h+.26,zz(h+.26)+.058),(s*X*.42,h+.36,zz(h+.36)+.058),(s*X*.30,h+.25,zz(h+.25)+.058),(s*X*.40,h+.19,zz(h+.19)+.056)],.020,WAR,.014,k=8) for s in(-1,1)];return m
def grid2(Q,y0,zz):   # an upholstered back below a curved top rail: soft on the front, plain behind
    nx=len(Q);ny=9;P=[];n=nx*ny
    for sd,b in((1,.055),(-1,-.012)):
        for j in range(ny):
            t=j/(ny-1);y=y0+(Q[:,1]-y0)*t;e=np.sin(pi*np.linspace(0,1,nx))**.35*np.sin(pi*t)**.5;P.append(np.c_[Q[:,0],y,[zz(v)+sd*.004+b*k for v,k in zip(y,e)]])
    P=np.concatenate(P);i=np.arange(n).reshape(ny,nx);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[a,b,c],np.c_[a,c,d]]);F=np.concatenate([F,F[:,::-1]+n]);return P,F,P[:,:2]*1.
def bcarm():return bcsof(.78,1)
def bcdin():   # dining chair: the back is two leaves around a drop of light
    m=M();h=.455;Q=wavy(.225,.205,((1,.05,-pi/2),),64,2.7);slab(m,'oak',Q,h-.045,.030,WAL,.010);slab(m,'leather',Q*.90,h-.018,.034,(1,1,1),.018)
    for s in(-1,1):
        leg7(m,s*.170,.150,h-.03,.035,.036);limb(m,'oak',[(s*.175,.006,-.245),(s*.150,.22,-.185),(s*.165,h-.02,-.180),(s*.205,.70,-.215),(s*.150,.93,-.262),(0,1.005,-.280)],[.034,.030,.040,.030,.034,.050],[.034,.030,.036,.026,.024,.024],WAL,up=(0,.2,1),k=8)
        limb(m,'oak',[(s*.022,h-.01,-.178),(s*.045,.60,-.198),(s*.105,.74,-.222),(s*.060,.90,-.252),(0,.985,-.272)],[.030,.022,.030,.022,.020],[.022,.018,.018,.018,.018],WAL,up=(0,.2,1),k=8);whp(m,'oak',[(s*.160,.54,-.196),(s*.115,.60,-.205),(s*.100,.70,-.216)],.016,WAL,.014,k=6)
    limb(m,'oak',[(-.158,.20,.145),(-.05,.235,.02),(-.150,.20,-.180)],.018,None,WAL,up=(0,1,0),k=7);limb(m,'oak',[(.158,.20,.145),(.05,.235,.02),(.150,.20,-.180)],.018,None,WAL,up=(0,1,0),k=7);limb(m,'oak',[(-.055,.232,.02),(.055,.232,.02)],.018,None,WAL,up=(0,1,0),k=3);return m
def bcstl(h=.66):   # a stool on three stems that wind once round each other
    m=M();slab(m,'oak',wavy(.175,.160,((3,.05,0),)),h-.034,.034,WAL,.012)
    for i in range(3):a=i*2.0944+pi/6;limb(m,'oak',[(r*np.cos(a+b),y,r*np.sin(a+b)) for r,y,b in((.125,h-.03,0),(.085,h*.74,.35),(.046,h*.50,.95),(.090,h*.25,1.55),(.185,.008,1.85))],[.044,.032,.030,.030,.040],None,WAL,up=(np.cos(a),.1,np.sin(a)),k=8)
    ring(m,'brass',.062,.006,(0,h*.50,0),BR7,n=36);return m
def bcbnc():   # crescent bench of broken tile, its back curling over like a breaker
    m=M();n=40;A=np.linspace(-1.02,1.02,n);R=1.75;pr=[(.10,0),(.12,.10),(.24,.17),(.30,.30),(.33,.395),(.30,.425),(.05,.405),(-.14,.42),(-.205,.52),(-.235,.72),(-.31,.845),(-.40,.85),(-.43,.79),(-.385,.62),(-.37,.35),(-.36,0)];pr=curve(pr,3);k=len(pr);P=np.array([[(R-q)*np.sin(a)*1.0,y+(.045*np.sin(a*7.5) if y>.6 else 0),R-(R-q)*np.cos(a)-.10] for a in A for q,y in pr]);
    i=np.arange(n*k).reshape(n,k);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[a,b,c],np.c_[a,c,d]]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))];U=np.stack(np.broadcast_arrays(A[:,None]*R,l[None]),-1).reshape(-1,2);cc=np.array([0,.3,R-.10]);V=P[F];nn=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);top=V.mean(1)[:,1]>.38
    if nn[(V.mean(1)[:,1]>.38)&(V.mean(1)[:,1]<.43),1].sum()<0:F=F[:,::-1]
    m.add('trencc',P,F,U)
    for e in(0,n-1):   # the two ends
        q=P[e*k:(e+1)*k];r_=R+.27;o=np.array([r_*np.sin(A[e]),.38,R-r_*np.cos(A[e])-.10]);V=np.concatenate([q,o[None]]);j=np.arange(k);F=np.c_[j,(j+1)%k,np.full(k,k)];sg=-1 if e==0 else 1;nn=np.array([np.cos(A[e]),0,np.sin(A[e])])*sg;w=np.einsum('ij,j->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),nn);F=F if w.sum()>0 else F[:,::-1];m.add('trencw',V,F,V[:,[2,1]],(1,1,1),np.tile(nn,(len(V),1)))
    return m
# ---------- tables
def tab7(w,d,h=.75,t=.034,legs=4,C=WAL):
    m=M();slab(m,'oak',wavy(w/2,d/2,((2,.02,0),(4,.012,0)),96,3.0),h-t,t,C,.014,True);X,Z=w/2*.70,d/2*.62
    for a in(-1,1):
        for b in(-1,1):limb(m,'oak',[(a*(X+.035),h-t+.004,b*(Z+.01)),(a*(X-.02),h*.80,b*(Z-.02)),(a*(X-.09),h*.48,b*(Z-.09)),(a*(X-.03),h*.16,b*(Z-.02)),(a*(X+.09),.008,b*(Z+.06))],[.105,.062,.044,.042,.060],None,C,up=(b,0,-a),k=8);limb(m,'oak',[(a*(X-.05),h*.70,b*(Z-.05)),(a*(X-.16),h*.88,b*(Z*.45)),(a*(X-.22),h-t+.002,0)],[.030,.026,.030],None,C,up=(b,0,-a),k=7)
    limb(m,'oak',[(-X+.08,h*.42,-Z+.10),(-X*.45,h*.36,0),(0,h*.33,0),(X*.45,h*.36,0),(X-.08,h*.42,Z-.10)],.034,None,C,up=(0,1,0),k=8);limb(m,'oak',[(-X+.08,h*.42,Z-.10),(-X*.45,h*.36,0),(0,h*.33,0),(X*.45,h*.36,0),(X-.08,h*.42,-Z+.10)],.034,None,C,up=(0,1,0),k=8);return m
def bctab():return tab7(2.05,1.02)
def bctb4():return tab7(1.05,.95)
def bccof():   # a pebble of a top on three stems
    m=M();h=.43;slab(m,'oak',wavy(.62,.36,((2,.10,.9),(3,.05,.4)),96,2.1),h-.032,.032,WAL,.013,True)
    for x,z in((-.36,-.12),(.34,-.17),(.06,.20)):limb(m,'oak',[(x*.62,h-.03,z*.55),(x*.95,h*.72,z*.95),(x*.80,h*.34,z*.82),(x*1.15,.008,z*1.25)],[.085,.050,.036,.054],None,WAL,up=(-z,0,x),k=8)
    limb(m,'oak',[(x*.84,h*.38,z*.86) for x,z in((-.36,-.12),(.34,-.17),(.06,.20))],.022,None,WAL,up=(0,1,0),k=8,loop=True);return m
def bcsid(h=.58,r=.24):
    m=M();slab(m,'oak',wavy(r,r,((4,.07,0),),80,2.),h-.026,.026,WAL,.010);slab(m,'oak',wavy(r*.62,r*.62,((4,.07,0),),60,2.),h*.34,.016,WAL,.006)
    for i in range(4):a=i*pi/2+pi/4;limb(m,'oak',[(q*np.cos(a),y,q*np.sin(a)) for q,y in((r*.78,h-.024),(r*.56,h*.72),(r*.50,h*.42),(r*.92,.008))],[.040,.026,.024,.034],None,WAL,up=(-np.sin(a),0,np.cos(a)),k=7)
    return m
def bcdsk():   # lady's desk: a kneehole between drawers, a low gallery of pigeonholes behind
    m=M();w,d,h=1.28,.66,.755;slab(m,'oak',wavy(w/2,d/2,((2,.015,0),),96,4.),h-.030,.030,WAL,.012,True);slab(m,'leather',wavy(w/2-.10,d/2-.10,(),72,5.),h-.002,.004,(1,1,1),.0015)
    for s in(-1,1):
        [limb(m,'oak',[(s*(w/2-.09),h-.03,q*(d/2-.08)),(s*(w/2-.06),h*.62,q*(d/2-.06)),(s*(w/2-.10),h*.28,q*(d/2-.09)),(s*(w/2-.04),.008,q*(d/2-.04))],[.060,.046,.034,.048],None,WAL,up=(q,0,-s),k=8) for q in(-1,1)]
        BW(m,'oak',.31,.17,d-.13,(s*(w/2-.235),h-.115,-.005),WAL,r=.012);Q=wavy(.140,.066,(),40,3.);upr(m,'oak',Q,d/2-.072,.014,WAR,.006,True,(s*(w/2-.235),h-.115,0));whp(m,'brass',[(s*(w/2-.235)-.055,h-.108,d/2-.050),(s*(w/2-.235),h-.124,d/2-.038),(s*(w/2-.235)+.055,h-.108,d/2-.050)],.012,BR7,k=6);limb(m,'oak',[(s*(w/2-.39),h-.19,d/2-.09),(s*(w/2-.50),h-.075,d/2-.09),(s*.03,h-.045,d/2-.09)],[.030,.030,.045],.022,WAL,up=(0,0,1),k=8)
    y=h;zb=-d/2+.115;BW(m,'oak',1.0,.016,.18,(0,y+.225,zb),WAL,r=.005,uvrot=True);[BW(m,'oak',.014,.215,.17,(x,y+.112,zb),WAL,r=.004) for x in(-.49,-.25,.25,.49)];BW(m,'oak',.98,.215,.010,(0,y+.112,zb-.085),tuple(np.array(WAL)*.85),r=.003);BW(m,'oak',.23,.010,.165,(-.37,y+.115,zb),WAL,r=.003);BW(m,'oak',.23,.010,.165,(.37,y+.115,zb),WAL,r=.003)
    limb(m,'oak',[(-.51,y+.23,zb-.08),(-.36,y+.285,zb-.08),(-.12,y+.262,zb-.08),(.12,y+.330,zb-.08),(.36,y+.278,zb-.08),(.51,y+.23,zb-.08)],[.018,.030,.036,.060,.034,.018],.020,WAL,up=(0,0,1),k=8);return m
def bccon():   # hall table grown out of the wall like a bracket
    m=M();h=.86;slab(m,'oak',[(x,z) for x,z in curve([(-.52,-.17),(-.50,.02),(-.26,.13),(0,.19),(.26,.13),(.50,.02),(.52,-.17)],9)],h-.030,.030,WAL,.012,True)
    for s in(-1,1):limb(m,'oak',[(s*.42,h-.02,-.02),(s*.40,h*.72,.02),(s*.24,h*.42,-.05),(s*.20,h*.16,-.09),(s*.30,.008,-.02)],[.080,.048,.034,.034,.050],None,WAL,up=(0,.2,1),k=9);whp(m,'oak',[(s*.24,h*.42,-.05),(s*.08,h*.58,-.02),(s*.06,h*.80,.04),(s*.22,h-.03,.05)],.028,WAL,k=8);limb(m,'oak',[(s*.46,h-.02,-.14),(s*.44,h*.4,-.15),(s*.46,.008,-.14)],.030,None,WAL,up=(0,0,1),k=6)
    limb(m,'oak',[(-.21,h*.18,-.09),(0,h*.24,-.06),(.21,h*.18,-.09)],.026,None,WAL,up=(0,1,0),k=7);return m
# ---------- cupboards
def arct(w,h0,h1,n=9,sk=.12):   # a top line that swells off center
    return curve([(-w/2,h0),(-w*.36,h0+(h1-h0)*.55),(-w*sk,h1),(w*.18,h0+(h1-h0)*.62),(w*.36,h0+(h1-h0)*.34),(w/2,h0)],n)
def pnl7(m,x,y,w,h,z,C=WAR,glass=0):   # a door panel framed by two stems that lean together
    q=.5
    if glass:gls(m,wavy(w/2-.012,h/2-.012,(),44,5.)+[x,y],z-.004,(.52,.62,.58),.004,'clear')
    else:upr(m,'oak',wavy(w/2-.020,h/2-.020,((2,.012,pi),),60,4.),z,.010,C,.005,False,(x,y,0))
    for s in(-1,1):limb(m,'oak',[(x+s*(w/2-.012),y-h/2+.02,z+.010),(x+s*(w/2-.040),y-h*.18,z+.012),(x+s*(w/2-.012),y+h*.16,z+.012),(x+s*(w*.20),y+h/2-.040,z+.012),(x-s*w*.06,y+h/2-.018,z+.010)],[.016,.020,.024,.020,.010],.014,WAL,up=(0,0,1),k=8)
def bcshl(w=1.05,h=2.05):   # open bookcase, the top like a hill
    m=M();D=.34;T_=arct(w,h-.24,h);Q=np.r_[[(w/2,.10)],[(-w/2,.10)],T_];upr(m,'oak',Q,-D/2,.014,tuple(np.array(WAL)*.85),.003);[BW(m,'oak',.026,h-.24,D-.03,(s*(w/2-.013),(h-.24)/2,0),WAL,r=.006) for s in(-1,1)];[BW(m,'oak',w-.05,.024,D-.05,(0,y,0),WAL,r=.005,uvrot=True) for y in(.13,.52,.91,1.30,1.69)]
    for s in(-1,1):limb(m,'oak',[(s*(w/2+.02),.008,D/2-.0),(s*(w/2-.012),.16,D/2-.02),(s*(w/2-.020),h*.45,D/2-.02),(s*(w/2-.010),h-.24,D/2-.02)],[.066,.044,.034,.044],.036,WAL,up=(0,0,1),k=8)
    limb(m,'oak',[(x,y,D/2-.02) for x,y in arct(w,h-.24,h,1)],[.044,.055,.085,.055,.044,.044],.036,WAL,up=(0,0,1),k=9)
    for s in(-1,1):whp(m,'oak',[(s*(w/2-.03),h-.44,D/2-.02),(s*(w/2-.10),h-.28,D/2-.02),(s*(w*.24),h-.21,D/2-.02),(s*w*.17,h-.30,D/2-.02)],.022,WAL,.018,k=8)
    o=M();n=len(T_);P=np.concatenate([np.c_[T_,np.full(n,-D/2)],np.c_[T_,np.full(n,D/2-.03)]]);i=np.arange(n-1);F=np.concatenate([np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]]);F=np.concatenate([F,F[:,::-1]]);m.add('oak',P,F,P[:,[0,2]],WAL,flat(P,F) if 0 else None);limb(m,'oak',[(-w/2+.02,.08,D/2-.03),(0,.045,D/2-.02),(w/2-.02,.08,D/2-.03)],[.05,.07,.05],.024,WAL,up=(0,0,1),k=7);return m
def body7(m,w,h,d,y0,C=WAL):   # a case with soft corners
    slab(m,'oak',wavy(w/2,d/2,(),64,9.),y0,h,C,.010);return m
def bcbuf():   # sideboard
    m=M();w,d,h=1.70,.50,.94;body7(m,w-.04,h-.22,d-.04,.19);slab(m,'oak',wavy(w/2+.02,d/2+.01,((2,.01,0),),96,6.),h-.030,.030,WAL,.012,True)
    for a in(-1,1):
        for b in(-1,1):leg7(m,a*(w/2-.07),b*(d/2-.05),.20,.05,.060)
    z=d/2-.028;[pnl7(m,s*.555,.52,.50,.60,z) for s in(-1,1)]
    for i in range(3):y=.33+.20*i;upr(m,'oak',wavy(.265,.085,(),48,4.),z,.012,WAR,.006,True,(0,y,0));whp(m,'brass',[(-.07,y+.006,z+.016),(0,y-.014,z+.032),(.07,y+.006,z+.016)],.013,BR7,k=6)
    for s in(-1,1):whp(m,'brass',[(s*.345,.45,z+.014),(s*.325,.53,z+.034),(s*.345,.61,z+.014)],.013,BR7,up=(1,0,0),k=6)
    limb(m,'oak',[(-w/2+.10,.19,z-.01),(-.40,.155,z),(0,.195,z),(.40,.155,z),(w/2-.10,.19,z-.01)],[.05,.035,.060,.035,.05],.026,WAL,up=(0,0,1),k=8);return m
def bcdrs(w=1.18,n=3,h=.90,d=.50):   # dresser with a front that swells
    m=M();Q=[(x,z) for x,z in curve([(-w/2,-d/2),(-w/2,d/2-.10),(-w*.30,d/2-.03),(0,d/2),(w*.30,d/2-.03),(w/2,d/2-.10),(w/2,-d/2)],9)];slab(m,'oak',np.array(Q)*.965,.17,h-.20,WAL,.010);slab(m,'oak',np.array(Q)*1.02,h-.028,.028,WAL,.011,True);k=(h-.23)/n
    f=lambda x:np.interp(x,[-w/2,-w*.30,0,w*.30,w/2],[d/2-.10,d/2-.03,d/2,d/2-.03,d/2-.10])*.965
    for i in range(n):
        y=.19+k*(i+.5);u=np.linspace(-1,1,21);X=u*(w/2-.075);P=[];ny=5
        for j in range(ny):t=j/(ny-1)*2-1;P.append(np.c_[X*(1-.02*t*t),y+t*(k/2-.012)*(1-.10*np.abs(u)**4),f(X)+.013*(1-np.abs(t)**6)*(1-np.abs(u)**14)-.001])
        P=np.concatenate(P);I=np.arange(ny*21).reshape(ny,21);a,b,c,e=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel();m.add('oak',P,np.concatenate([np.c_[a,b,c],np.c_[a,c,e]]),P[:,[1,0]],WAR)
        for s in((-1,1) if w>.7 else (0,)):x=s*w*.26;whp(m,'brass',[(x-.055,y+.008,f(x)+.013),(x,y-.013,f(x)+.034),(x+.055,y+.008,f(x)+.013)],.013,BR7,k=6)
    for a in(-1,1):leg7(m,a*(w/2-.06),d/2-.13,.19,.05,.056);leg7(m,a*(w/2-.06),-d/2+.05,.19,.03,.050)
    limb(m,'oak',[(-w/2+.05,.185,d/2-.135),(-w*.26,.145,d/2-.06),(0,.180,d/2-.022),(w*.26,.145,d/2-.06),(w/2-.05,.185,d/2-.135)],[.045,.03,.05,.03,.045],.022,WAL,up=(0,0,1),k=8);return m
def bcnig():return bcdrs(.50,2,.60,.40)
def bcwar():   # wardrobe: two leaning doors, one with a looking glass
    m=M();w,d,h=1.25,.60,2.20;T_=arct(w-.04,h-.22,h-.02);Q=np.r_[[(w/2-.02,.12)],[(-w/2+.02,.12)],T_];upr(m,'oak',Q,-d/2,d-.03,WAL,.010);limb(m,'oak',[(x,y,d/2-.03) for x,y in arct(w,h-.22,h,1)],[.055,.065,.10,.065,.055,.055],.055,WAL,up=(0,0,1),k=9);z=d/2-.034
    for s in(-1,1):limb(m,'oak',[(s*(w/2+.02),.008,d/2-.03),(s*(w/2-.02),.18,d/2-.035),(s*(w/2-.03),1.0,d/2-.035),(s*(w/2-.005),h-.22,d/2-.035)],[.080,.056,.042,.055],.050,WAL,up=(0,0,1),k=8);leg7(m,s*(w/2-.06),-d/2+.05,.14,.03,.055);pnl7(m,s*.285,1.05,.52,1.72,z)
    o=wavy(.165,.60,((1,.05,pi/2),),64,2.8);flatg(m,o+[-.285,1.12],z+.016);q=o[::8]+[-.285,1.12];limb(m,'oak',[(x,y,z+.014) for x,y in q],.022,.018,WAR,up=(0,0,1),k=6,loop=True)
    whp(m,'brass',[(.045,.98,z+.014),(.030,1.07,z+.040),(.045,1.16,z+.014)],.015,BR7,up=(1,0,0),k=6);whp(m,'brass',[(-.045,.98,z+.014),(-.030,1.07,z+.040),(-.045,1.16,z+.014)],.015,BR7,up=(1,0,0),k=6);limb(m,'oak',[(-w/2+.05,.12,z),(0,.075,z+.01),(w/2-.05,.12,z)],[.06,.08,.06],.030,WAL,up=(0,0,1),k=7);return m
def bcvit(o_=1):   # glass-front cabinet for china
    m=M();w,d,h=.92,.38,1.86;[BW(m,'oak',.026,h-.40,d-.04,(s*(w/2-.02),(h-.40)/2+.20,0),WAL,r=.006) for s in(-1,1)];T_=arct(w-.03,h-.22,h-.02,8,.0);upr(m,'oak',np.r_[[(w/2-.02,.18)],[(-w/2+.02,.18)],T_],-d/2,.014,tuple(np.array(WAL)*.85),.003);BW(m,'oak',w-.05,.05,d-.03,(0,.205,0),WAL,r=.008);[BW(m,'oak',w-.06,.020,d-.06,(0,y,0),WAL,r=.004,uvrot=True) for y in(.62,1.02,1.42)]
    limb(m,'oak',[(x,y,d/2-.02) for x,y in arct(w,h-.22,h,1,.0)],[.045,.055,.085,.055,.045,.045],.040,WAL,up=(0,0,1),k=9);n=len(T_);P=np.concatenate([np.c_[T_,np.full(n,-d/2)],np.c_[T_,np.full(n,d/2-.03)]]);i=np.arange(n-1);F=np.concatenate([np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]]);m.add('oak',P,np.concatenate([F,F[:,::-1]]),P[:,[0,2]],WAL)
    for a in(-1,1):limb(m,'oak',[(a*(w/2+.02),.008,d/2),(a*(w/2-.02),.22,d/2-.02),(a*(w/2-.025),h*.5,d/2-.02),(a*(w/2-.005),h-.22,d/2-.02)],[.064,.044,.034,.045],.038,WAL,up=(0,0,1),k=8);limb(m,'oak',[(a*(w/2+.0),.008,-d/2+.02),(a*(w/2-.02),.22,-d/2+.02)],[.05,.04],None,WAL,up=(0,0,1),k=5)
    for s in(-1,1):   # its doors stand open
        o=M();dw=w/2-.03;dh=h-.52;limb(o,'oak',[(.012,-dh/2,0),(.012,dh/2,0)],.024,.020,WAL,up=(0,0,1),k=2);limb(o,'oak',[(dw-.012,-dh/2,0),(dw-.03,0,0),(dw-.012,dh/2,0)],[.026,.022,.026],.020,WAL,up=(0,0,1),k=8);[limb(o,'oak',[(.0,y,0),(dw/2,y+.018*q,0),(dw,y,0)],[.03,.045,.03],.020,WAL,up=(0,0,1),k=6) for y,q in((-dh/2+.015,1),(dh/2-.015,-1))];whp(o,'oak',[(.02,-dh*.30,0),(dw*.55,-dh*.12,0),(dw*.60,dh*.16,0),(.10,dh*.42,0)],.018,WAL,.014,k=8);BW(o,'clear',dw-.03,dh-.03,.003,(dw/2,0,0));gls(o,[(dw*.62+.045*np.cos(a),dh*.36+.075*np.sin(a)) for a in np.linspace(0,2*pi,25)[:-1]],-.003,GLS[0],.006);S(o,'brass',.010,(dw-.02,0,.014),BR7,n=12)
        m.merge(o,(s*(w/2-.02),h/2+.02,d/2-.005),ry=(-1.95 if s<0 else pi+1.95) if o_ else 0 if s<0 else pi)
    return m
def bcbed(w=1.60,l=2.05):   # the head of the bed is two leaves folding over each other
    m=M()
    for z,h,sg in((-l/2,1.32,1),(l/2,.74,-1)):
        T_=curve([(-w/2-.02,h*.42),(-w/2,h*.70),(-w*.30,h*.95),(0,h),(w*.30,h*.95),(w/2,h*.70),(w/2+.02,h*.42)],8);upr(m,'oak',np.r_[T_,[(w/2,.24),(-w/2,.24)]]*[.985,.985],z-.014,.028,WAL,.008);limb(m,'oak',[(-w/2-.05,.008,z),(-w/2-.01,.22,z),(-w/2-.02,h*.45,z),(-w/2,h*.70,z),(-w*.30,h*.95,z),(0,h+.012,z),(w*.30,h*.95,z),(w/2,h*.70,z),(w/2+.02,h*.45,z),(w/2+.01,.22,z),(w/2+.05,.008,z)],[.085,.060,.050,.050,.060,.10,.060,.050,.050,.060,.085],.055,WAL,up=(0,0,1),k=8)
        for s in(-1,1):
            for q in((1,) if h>1 else (1,)):Z=z+q*sg*.018;upr(m,'oak',[(s*(w*.21+x),h*.60+y) for x,y in wavy(w*.17,h*.20,((1,.12,.6),(2,.05,0)),48,2.2)][::s],Z-.004 if sg>0 else Z-.006,.010,WAR,.004);whp(m,'oak',[(s*w*.03,h*.36,Z),(s*w*.10,h*.62,Z),(s*w*.27,h*.84,Z),(s*w*.40,h*.68,Z),(s*w*.34,h*.52,Z)],.030,WAL,.026,k=9)
    for s in(-1,1):limb(m,'oak',[(s*(w/2-.0),.31,-l/2),(s*(w/2+.005),.275,0),(s*(w/2-.0),.31,l/2)],[.17,.12,.17],.034,WAL,up=(1,0,0),k=8)
    BW(m,'white',w-.07,.20,l-.09,(0,.46,0),r=.05,rs=4);cush(m,w+.02,.10,l*.70,(0,.565,l*.125),'velvet',puff=.014);cush(m,w-.01,.05,.24,(0,.622,-l*.20),'cotton',puff=.010);[m.merge(pil(.62,.16,3+i),(s*.38,.62,-l/2+.28)) for i,s in enumerate((-1,1))];return m
# ---------- lamps
def petal7(m,n,r0,r1,y0,y1,C,bow=.25,sc=0,t0=0,mat='glow',lead=True):   # a bell of leaded glass panes (y0: top)
    for i in range(n):
        a0=t0+i*2*pi/n;c=C[i%len(C)];nu,nv=5,9;u,v,F=grid(nu,nv);k=u*2-1;r=r0+(r1-r0)*(v**.8)+bow*(r1-r0)*np.sin(pi*v)*.6;a=a0+k*pi/n*.955;y=y0+(y1-y0)*v-sc*(1-k*k)*v**4;P=np.stack([r*np.cos(a),y,r*np.sin(a)],1);U=np.stack([u,v],1)*.1;nn=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])@P[F[0,0]]
        F=F if nn>0 else F[:,::-1];m.add(mat,np.concatenate([P,P*[.994,1,.994]]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([U,U]),tuple(np.array(c)*1.05))
        if lead:v=np.linspace(0,1,11);r=r0+(r1-r0)*(v**.8)+bow*(r1-r0)*np.sin(pi*v)*.6+.001;a=a0+pi/n;tube(m,'black',np.c_[r*np.cos(a),y0+(y1-y0)*v,r*np.sin(a)],.0032,5,(.12,.10,.08))
def bccha(drop=.62):   # a flower of colored glass hung from three bent stems
    m=M();L(m,'brass',[(0,-.045),(.02,-.045),(.05,-.028),(.075,-.008),(.078,0),(0,0)],C=BR7,n=36);y=-drop
    for i in range(3):a=i*2.0944;c,s=np.cos(a),np.sin(a);limb(m,'brass',[(.030*c,-.02,.030*s),(.06*np.cos(a+.5),y*.45,.06*np.sin(a+.5)),(.20*np.cos(a+.15),y*.80,.20*np.sin(a+.15)),(.285*c,y+.005,.285*s)],[.016,.013,.015,.020],None,BR7,up=(-s,0,c),k=9)
    petal7(m,12,.07,.30,y+.13,y,[GLS[4],GLS[0],GLS[4],GLS[1]],.35,.0);petal7(m,12,.30,.315,y,y-.075,[GLS[3],GLS[2],GLS[3],GLS[0]],.10,.030);ring(m,'black',.302,.005,(0,y,0),(.12,.10,.08),n=60);ring(m,'black',.072,.005,(0,y+.13,0),(.12,.10,.08),n=30);L(m,'brass',[(0,.12),(.07,.128),(.05,.15),(.012,.19),(0,.20)],(0,y,0),BR7,30)
    for i in range(12):a=i*2*pi/12+pi/12;tube(m,'brass',[(.312*np.cos(a),y-.06,.312*np.sin(a)),(.312*np.cos(a),y-.115,.312*np.sin(a))],.0016,5,BR7);S(m,'gloss',.009,(.312*np.cos(a),y-.122,.312*np.sin(a)),GLS[(i*2)%4],n=9,sy=1.4)
    return m
def tul7(o,s=1.,C=GLS[4]):   # one hanging tulip of milk glass
    L(o,'brass',[(0,0),(.018*s,0),(.024*s,-.02*s),(.030*s,-.034*s)][::-1],C=BR7,n=22);petal7(o,6,.026*s,.068*s,-.03*s,-.150*s,[C],.75,.018*s,lead=False)
def bcpen(drop=.70):   # three tulips on one bending stalk
    m=M();L(m,'brass',[(0,-.035),(.03,-.030),(.055,-.010),(.058,0),(0,0)],C=BR7,n=30);limb(m,'brass',[(0,0,0),(.02,-drop*.35,.01),(-.012,-drop*.62,0)],[.013,.012,.020],None,BR7,up=(0,0,1),k=9)
    for i,(R,h) in enumerate(((.16,.0),(.19,-.05),(.15,.05))):a=i*2.0944+.4;c,s=np.cos(a),np.sin(a);y=-drop*.62;limb(m,'brass',[(-.012,y+.03,0),(R*.45*c,y+.075+h,R*.45*s),(R*.95*c,y+.045+h,R*.95*s),(R*c,y-.03+h,R*s)],[.018,.012,.011,.013],None,BR7,up=(-s,0,c),k=8);o=M();tul7(o,1.05,(GLS[4],(.94,.70,.48),(.80,.86,.70))[i]);m.merge(o,(R*c,y-.025+h,R*s));leaf(m,(-.012+.02*c,y+.03,.02*s),a+.9,.9,.13,.05,(.30,.34,.20),1.4,'lance',mat='brass')
    return m
def bcflu():   # a shallow shell of glass against the ceiling
    m=M();L(m,'brass',[(0,-.022),(.19,-.022),(.205,-.012),(.205,0),(0,0)],C=BR7,n=52);petal7(m,10,.198,.02,-.018,-.125,[GLS[4],(.90,.88,.76),GLS[2],(.90,.88,.76),GLS[0]],-.55);ring(m,'black',.199,.005,(0,-.020,0),(.12,.10,.08),n=52);S(m,'brass',.020,(0,-.128,0),BR7,n=16);return m
def bcscn():   # a lily leaning out from the wall
    m=M();upr(m,'brass',wavy(.042,.115,((1,.15,-pi/2),),40,2.2),0,.014,BR7,.006);limb(m,'brass',[(0,-.09,.012),(.0,-.11,.07),(.012,-.01,.135),(0,.105,.150),(0,.120,.205),(0,.075,.225)],[.024,.014,.012,.012,.012,.014],None,BR7,up=(1,0,0),k=9);o=M();tul7(o,1.0,(.95,.80,.62));m.merge(o,(0,.080,.226),rx=-.12);leaf(m,(0,-.08,.02),pi/2+.7,1.1,.17,.055,(.30,.34,.20),1.3,'lance',mat='brass');leaf(m,(0,-.08,.02),pi/2-.8,.8,.14,.05,(.30,.34,.20),1.5,'lance',mat='brass');return m
def bctlp():   # table lamp: a mushroom of leaded glass on a root of bronze
    m=M();C=(.40,.30,.18)
    for i in range(5):a=i*2*pi/5;limb(m,'brass',[(q*np.cos(a+b),y,q*np.sin(a+b)) for q,y,b in((.105,.006,.35),(.060,.018,.2),(.020,.07,0),(.014,.20,.5),(.024,.315,1.0))],[.016,.024,.020,.013,.016],None,C,up=(np.cos(a),0,np.sin(a)),k=7)
    cy(m,'brass',.022,.04,(0,.305,0),C,n=20);petal7(m,14,.035,.185,.455,.335,[GLS[3],(.44,.66,.64),GLS[2],(.60,.74,.58)],.45);petal7(m,14,.186,.190,.335,.300,[GLS[0],GLS[1],GLS[0],GLS[5]],.1,.012);ring(m,'black',.187,.0042,(0,.335,0),(.12,.10,.08),n=52);L(m,'brass',[(0,.45),(.036,.452),(.028,.470),(.010,.490),(0,.496)],C=C,n=24);bulb(m,(0,.375,0),.028);return m
def bcflo():   # a standing lamp, a reed bowing under its flower
    m=M();C=(.40,.30,.18)
    for i in range(3):a=i*2.0944+.5;limb(m,'brass',[(.205*np.cos(a),.008,.205*np.sin(a)),(.10*np.cos(a+.2),.045,.10*np.sin(a+.2)),(.016*np.cos(a+.5),.16,.016*np.sin(a+.5)),(.010*np.cos(a+2),.8,.010*np.sin(a+2))],[.028,.022,.018,.012],None,C,up=(-np.sin(a),0,np.cos(a)),k=8)
    limb(m,'brass',[(0,.7,0),(.0,1.15,0),(.015,1.48,0),(.10,1.66,0),(.225,1.655,0),(.265,1.575,0)],[.022,.018,.015,.014,.013,.016],None,C,up=(0,0,1),k=9);o=M();petal7(o,8,.03,.150,.0,-.165,[GLS[4],(.94,.72,.40)],.65,.030);L(o,'brass',[(0,-.006),(.034,-.004),(.026,.014),(.010,.030),(0,.032)],C=C,n=24);bulb(o,(0,-.075,0),.028);m.merge(o,(.268,1.575,0),rz=.12);leaf(m,(0,.80,0),pi*.9,1.25,.34,.075,(.30,.32,.18),1.0,'lance',mat='brass');leaf(m,(0,.62,0),-.3,1.3,.38,.08,(.30,.32,.18),1.0,'lance',mat='brass');return m
def bclan(drop=.55):   # iron lantern for a stair hall
    m=M();cy(m,'black',.055,.016,(0,-.016,0),IR7,n=28);tube(m,'black',[(0,-.01,0),(0,-drop,0)],.006,8,IR7);y=-drop
    for i in range(6):a=i*pi/3;c,s=np.cos(a),np.sin(a);limb(m,'black',[(.012*c,y+.02,.012*s),(.075*c,y+.03,.075*s),(.128*c,y-.06,.128*s),(.112*c,y-.22,.112*s),(.050*c,y-.33,.050*s),(.0,y-.36,0)],[.008,.012,.012,.012,.010,.008],None,IR7,up=(-s,0,c),k=8);whp(m,'black',[(.075*c,y+.03,.075*s),(.135*c,y+.055,.135*s),(.160*c,y+.015,.160*s),(.138*c,y-.0,.138*s)],.009,IR7,up=(-s,0,c),k=7)
    petal7(m,6,.055,.045,y-.005,y-.30,[(.95,.80,.50),(.93,.88,.70)],-6.8,0,pi/6,lead=False);ring(m,'black',.124,.006,(0,y-.07,0),IR7,n=44);return m
# ---------- for the wall
def bcmir(w=.72,h=1.05):   # looking glass in a frame that grows
    m=M();O_=wavy(w/2-.05,h/2-.06,((1,.05,-.9),(3,.02,.5)),96,2.5);flatg(m,O_,.012);upr(m,'oak',O_*1.03,.0,.010,WAL,.003);p=O_[::8];W=[.040,.050,.060,.045,.036,.034,.040,.055,.070,.050,.040,.036,.040];limb(m,'oak',[(x*1.02,y*1.02,.020) for x,y in p],W,.034,WAL,up=(0,0,1),k=7,loop=True)
    whp(m,'oak',[(-w*.44,-h*.14,.024),(-w*.52,-h*.36,.026),(-w*.30,-h*.52,.026),(-w*.06,-h*.46,.026),(-w*.10,-h*.40,.026)],.030,WAL,.024,k=9);whp(m,'oak',[(w*.44,h*.10,.024),(w*.54,h*.33,.026),(w*.30,h*.53,.026),(w*.02,h*.49,.026),(w*.08,h*.42,.026)],.034,WAL,.024,k=9);return m
def bcclk():   # wall clock like a drop of water
    m=M();Q=curve([(0,.36),(.075,.22),(.185,.05),(.165,-.14),(0,-.235),(-.165,-.14),(-.185,.05),(-.075,.22),(0,.36)],8)[:-1];upr(m,'oak',Q,0,.055,WAL,.018);ring(m,'brass',.128,.007,(0,-.045,.058),BR7,rx=pi/2,n=48);cy(m,'paper',.126,.004,(0,-.045,.055),(1.0,.97,.88),n=48,rx=pi/2)
    for i in range(12):t=i*pi/6;o=M();upr(o,'black',wavy(.0045 if i%3 else .0075,.012 if i%3 else .017,(),12,2.),0,.002,(.10,.08,.06),.0005);m.merge(o,(np.sin(t)*.103,-.045+np.cos(t)*.103,.059),rz=-t)
    for l,t,w in((.062,-1.05,.010),(.096,.95,.007)):o=M();limb(o,'black',[(0,-.012,0),(.004,l*.5,0),(0,l,0)],[w*.7,w,.002],.002,(.10,.08,.06),up=(0,0,1),k=4,n=6);m.merge(o,(0,-.045,.063),rz=-t)
    cy(m,'brass',.008,.008,(0,-.045,.060),BR7,n=14,rx=pi/2);[whp(m,'brass',[(s*.02,.29,.056),(s*.055,.19,.058),(s*.030,.135,.058),(s*.012,.165,.058)],.011,BR7,.008,k=8) for s in(-1,1)];return m
def bchok(w=1.05):   # coat pegs on a branch
    m=M();limb(m,'oak',[(-w/2,-.02,.018),(-w*.28,.035,.020),(0,-.012,.020),(w*.28,.040,.020),(w/2,.0,.018)],[.030,.065,.050,.070,.028],.030,WAL,up=(0,0,1),k=9)
    for i in range(5):x=(i-2)*w*.205;y=(-.005,.03,-.012,.035,.015)[i];limb(m,'brass',[(x,y+.01,.030),(x+.004,y-.03,.075),(x,y-.012,.112),(x-.002,y+.040,.120)],[.018,.012,.011,.015],None,BR7,up=(1,0,0),k=8);S(m,'brass',.012,(x-.002,y+.046,.120),BR7,n=14);limb(m,'brass',[(x,y-.005,.030),(x,y-.075,.045),(x,y-.080,.075),(x,y-.050,.085)],[.016,.011,.010,.012],None,BR7,up=(1,0,0),k=8)
    return m
def bctil(w=.62,h=.92):   # a picture of tiles: water plants under a low sun
    m=M();BW(m,'oak',w+.05,h+.05,.018,(0,0,.009),WAL,r=.008);quad(m,'pic_reeds',w,h,(0,0,.0195),uv=1);n=(4,6);[BW(m,'paper',.0022,h,.001,(-w/2+w*i/n[0],0,.0198),(.55,.52,.46),r=.0003) for i in range(1,n[0])];[BW(m,'paper',w,.0022,.001,(0,-h/2+h*i/n[1],.0198),(.55,.52,.46),r=.0003) for i in range(1,n[1])];limb(m,'oak',[(-w/2-.02,-h/2-.02,.02),(-w/2-.02,h/2-.05,.02),(-w/2+.08,h/2+.035,.02),(w/2-.08,h/2+.02,.02),(w/2+.02,h/2-.09,.02),(w/2+.02,-h/2-.02,.02)],[.05,.036,.05,.05,.036,.05],.028,WAL,up=(0,0,1),k=9);BW(m,'oak',w+.09,.040,.030,(0,-h/2-.022,.016),WAL,r=.010,uvrot=True);return m
def bcwsh(w=1.0):   # shelf on two leaning brackets
    m=M();D=.24
    for y in(0,-.32):slab(m,'oak',np.r_[[(-w/2,0)],curve([(-w/2,D*.75),(-w*.2,D),(w*.2,D*.94),(w/2,D*.72)],8),[(w/2,0)]][::-1],y-.024,.024,WAL,.006,True)
    for s in(-1,1):x=s*(w/2-.12);limb(m,'oak',[(x,.05,.014),(x,-.18,.014),(x,-.46,.014)],[.036,.030,.020],.028,WAL,up=(0,0,1),k=6);[limb(m,'oak',[(x,y-.13,.016),(x,y-.10,.075),(x,y-.022,.175)],[.026,.024,.022],.022,WAL,up=(1,0,0),k=7) for y in(0,-.32)]
    return m
# ---------- standing things
def bcscr():   # folding screen: three leaves of colored glass and linen
    m=M();lw,h=.56,1.75
    for i in range(3):
        o=M();[limb(o,'oak',[(s*(lw/2-.016),.008,0),(s*(lw/2-.020),h*.5,0),(s*(lw/2-.016),h-.16+(.05 if (i+s)%2 else 0),0)],[.036,.030,.036],.028,WAL,up=(0,0,1),k=5) for s in(-1,1)];ya,yb=[h-.16+(.05 if (i+s)%2 else 0) for s in(-1,1)];limb(o,'oak',[(-lw/2+.016,ya,0),(-lw*.20,h-.02,0),(lw*.14,h-.0,0),(lw/2-.016,yb,0)],[.036,.045,.055,.036],.028,WAL,up=(0,0,1),k=9);limb(o,'oak',[(-lw/2+.02,.16,0),(0,.125,0),(lw/2-.02,.16,0)],[.05,.04,.05],.024,WAL,up=(0,0,1),k=6);limb(o,'oak',[(-lw/2+.02,h*.62,0),(0,h*.58,0),(lw/2-.02,h*.62,0)],.026,.022,WAL,up=(0,0,1),k=6)
        BW(o,'linen',lw-.05,h*.62-.17,.005,(0,(h*.62+.16)/2-.012,0),(1,1,1));Q=curve([(-lw/2+.03,h*.62),(-lw/2+.03,ya),(-lw*.20,h-.035),(lw*.14,h-.02),(lw/2-.03,yb),(lw/2-.03,h*.62),(0,h*.59)],5);gls(o,Q[::-1],-.003,(.80,.78,.60),.005,'gloss')
        for j,(x,y,q) in enumerate(((-.10,h*.74,.075),(.09,h*.80,.090),(.0,h*.90,.060))):
            for k in range(5):a=k*2*pi/5+j;P=[(x+q*(.52+.0)*np.cos(a)+q*.42*(np.cos(b)*np.cos(a)-.55*np.sin(b)*np.sin(a)),y+q*.52*np.sin(a)+q*.42*(np.cos(b)*np.sin(a)+.55*np.sin(b)*np.cos(a))) for b in np.linspace(0,2*pi,15)[:-1]];gls(o,P,-.005,GLS[(5,1,0)[j]],.010)
            gls(o,[(x+q*.16*np.cos(b),y+q*.16*np.sin(b)) for b in np.linspace(0,2*pi,13)[:-1]],-.0065,GLS[0],.013)
        a=(.42,-.42,.42)[i];x0=(-lw*.915,0,lw*.915)[i];m.merge(o,(x0,0,0),ry=a)
    return m
def bcumb():m=M();cy(m,'black',.115,.018,(0,0,0),IR7,n=32);[limb(m,'black',[(q*np.cos(a+b),y,q*np.sin(a+b)) for q,y,b in((.105,.015,0),(.085,.20,.35),(.105,.40,.7),(.130,.56,.9))],[.012,.010,.010,.012],None,IR7,up=(np.cos(a),0,np.sin(a)),k=7) for a in np.arange(8)*pi/4];ring(m,'black',.130,.008,(0,.56,0),IR7,n=44);ring(m,'black',.088,.005,(0,.22,0),IR7,n=36);return m
def bcpla():   # plant stand, a tall tripod of stems
    m=M();h=.92;slab(m,'oak',wavy(.15,.15,((3,.06,0),),60,2.),h-.024,.024,WAL,.009)
    for i in range(3):a=i*2.0944;limb(m,'oak',[(q*np.cos(a+b),y,q*np.sin(a+b)) for q,y,b in((.115,h-.022,0),(.05,h*.72,.3),(.030,h*.42,.7),(.075,h*.16,1.0),(.175,.008,1.1))],[.036,.026,.024,.026,.036],None,WAL,up=(np.cos(a),0,np.sin(a)),k=8)
    return m
# ---------- kitchen and bath
def bcbas(w=.60,k='door'):   # painted cupboard, stone top, a panel of tile
    m=M();h=.90;D=.58;z=D/2-.022;body=(h-.36 if k=='sink' else h-.14);BW(m,'oak',w-.02,.10,D-.10,(0,.05,-.02),tuple(np.array(WAL)*.6));BW(m,'enamel',w,body,D-.05,(0,body/2+.10,-.025),r=.003);C=(.92,.88,.80);sw=w-.16
    if k!='sink':BW(m,'marbt',w,.036,D+.02,(0,h-.018,0),C,r=.010)
    if k=='draw':
        H=h-.16
        for f,o in((.40,0),(.33,.40),(.27,.73)):y=.115+H*(o+f/2);upr(m,'enamel',wavy(w/2-.010,H*f/2-.006,(),44,9.),z,.018,(1,1,1),.007,False,(0,y,0));whp(m,'brass',[(-.075,y+.012,z+.018),(0,y-.010,z+.042),(.075,y+.012,z+.018)],.015,BR7,k=7)
    else:
        n=2 if w>.5 else 1;q=w/n;hh=h-.18
        for i in range(n):
            x=(i-(n-1)/2)*q;s=1 if i==0 else -1;y=h/2+.028;upr(m,'enamel',wavy(q/2-.005,hh/2,(),44,12.),z,.018,(1,1,1),.007,False,(x,y,0));P=wavy(q/2-.055,hh/2-.075,((1,.05,-pi/2),),44,3.2);upr(m,'trencc' if k!='sink' else 'enamel',P,z+.016,.004,(1,1,1) if k!='sink' else (.86,.86,.86),.0015,False,(x,y,0));limb(m,'enamel',[(x+a*1.03,y+b*1.02,z+.019) for a,b in P[::6]],.018,.014,(1,1,1),up=(0,0,1),k=6,loop=True);whp(m,'brass',[(x+s*(q/2-.030),y+.10,z+.018),(x+s*(q/2-.022),y+.15,z+.040),(x+s*(q/2-.030),y+.20,z+.018)],.014,BR7,up=(1,0,0),k=6)
    if k=='sink':
        [BW(m,'enamel',.02,.26,D-.05,(s*(w/2-.01),h-.16,-.025),r=.003) for s in(-1,1)];BW(m,'enamel',w,.26,.02,(0,h-.16,-D/2+.01),r=.003);[BW(m,'marbt',.08,.036,D+.02,(s*(w/2-.04),h-.018,0),C,r=.006) for s in(-1,1)];BW(m,'marbt',sw,.036,.12,(0,h-.018,-D/2+.05),C,r=.004);BW(m,'marbt',sw,.036,.06,(0,h-.018,D/2-.02),C,r=.004)
        for p in((sw,.22,.018,0,-D/2+.118),(sw,.22,.018,0,D/2-.058),(.018,.22,D-.17,-sw/2+.009,.03),(.018,.22,D-.17,sw/2-.009,.03)):BW(m,'ceramic',*p[:3],(p[3],h-.12,p[4]),r=.004)
        BW(m,'ceramic',sw,.018,D-.17,(0,h-.225,.03),r=.003);z0=-D/2+.055;cy(m,'brass',.026,.02,(0,h,z0),BR7,n=20);limb(m,'brass',[(0,h+.01,z0),(.0,h+.15,z0-.005),(0,h+.30,z0+.03),(0,h+.33,z0+.12),(0,h+.24,z0+.175)],[.030,.018,.018,.018,.022],None,BR7,up=(1,0,0),k=9);[(limb(m,'brass',[(0,h+.05,z0),(s*.05,h+.055,z0),(s*.085,h+.085,z0+.005)],[.016,.014,.018],None,BR7,up=(0,0,1),k=6)) for s in(-1,1)]
    return m
def bcisl():   # a work table for the middle of the kitchen: tiled shelf, marble top
    m=M();w,d,h=1.45,.72,.92;slab(m,'marbt',wavy(w/2,d/2,((2,.015,0),),96,4.),h-.040,.040,(.92,.88,.80),.014);slab(m,'oak',wavy(w/2-.10,d/2-.09,(),72,5.),.24,.026,WAL,.008,True);slab(m,'oak',wavy(w/2-.08,d/2-.08,(),72,6.),h-.17,.13,WAL,.008)
    [limb(m,'oak',[(a*(w/2-.10),h-.045,b*(d/2-.09)),(a*(w/2-.06),h*.66,b*(d/2-.055)),(a*(w/2-.12),h*.32,b*(d/2-.10)),(a*(w/2-.04),.008,b*(d/2-.03))],[.085,.060,.044,.062],None,WAL,up=(b,0,-a),k=8) for a in(-1,1) for b in(-1,1)]
    for b in(-1,1):
        for s in(-1,1):upr(m,'oak',wavy(.24,.046,(),40,3.6),d/2-.082,.014,WAR,.006,True,(s*.29,h-.108,0)) if b>0 else 0
    [whp(m,'brass',[(x-.055,h-.102,d/2-.062),(x,h-.118,d/2-.042),(x+.055,h-.102,d/2-.062)],.013,BR7,k=6) for x in(-.29,.29)];return m
def bcvan(w=.86):   # washstand with a shell basin and a tile splash
    m=M();h=.84;d=.52;slab(m,'marbt',wavy(w/2,d/2,((2,.02,0),),80,4.),h-.034,.034,(.92,.88,.80),.012);up_=np.r_[[(w/2-.02,0)],[(-w/2+.02,0)],arct(w-.04,.20,.36,7,.0)];upr(m,'trencc',up_*[1,1],-d/2+.0,.022,(1,1,1),.004,False,(0,h,0));limb(m,'oak',[(x,y+h,-d/2+.012) for x,y in arct(w-.02,.20,.37,1,.0)],[.02,.028,.040,.028,.022,.02],.034,WAL,up=(0,0,1),k=8);limb(m,'oak',[(-w/2+.012,h,-d/2+.012),(-w/2+.010,h+.21,-d/2+.012)],.022,.034,WAL,up=(0,0,1),k=3);limb(m,'oak',[(w/2-.012,h,-d/2+.012),(w/2-.010,h+.21,-d/2+.012)],.022,.034,WAL,up=(0,0,1),k=3)
    n=60;a=np.linspace(0,2*pi,n+1);k=np.array([(0,.004),(.45,.006),(.78,.028),(.94,.072),(1.02,.090),(1.07,.088),(1.06,.076),(.98,.040),(.80,.0)]);P=[];rx,rz=.215,.165
    for r,y in k:sc=1+.045*np.cos(12*a)*min(1,r*r);P.append(np.c_[rx*r*sc*np.cos(a),h+.0+y+0*a,rz*r*sc*np.sin(a)+.02])
    P=np.concatenate(P);i=np.arange(len(k)*(n+1)).reshape(len(k),n+1);A,B_,Q,D_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,Q,B_],np.c_[A,D_,Q]]);nn=np.cross(P[F[n//2,1]]-P[F[n//2,0]],P[F[n//2,2]]-P[F[n//2,0]]);V=P[F[:2*n]];ny=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0])[:,1].sum();F=F if ny>0 else F[:,::-1];m.add('ceramic',P,F,P[:,[0,2]],(1.05,1.05,1.03));cy(m,'brass',.018,.004,(0,h+.006,.02),BR7,n=18)
    limb(m,'brass',[(0,h,-d/2+.075),(0,h+.10,-d/2+.07),(0,h+.165,-d/2+.11),(0,h+.145,-d/2+.185)],[.028,.018,.018,.020],None,BR7,up=(1,0,0),k=8);[limb(m,'brass',[(s*.11,h,-d/2+.075),(s*.11,h+.045,-d/2+.075),(s*.145,h+.060,-d/2+.085)],[.026,.015,.018],None,BR7,up=(0,0,1),k=6) for s in(-1,1)]
    slab(m,'oak',wavy(w/2-.05,d/2-.05,(),64,6.),h-.17,.14,WAL,.010);upr(m,'oak',wavy(w/2-.14,.050,(),44,3.4),d/2-.056,.012,WAR,.005,True,(0,h-.10,0));whp(m,'brass',[(-.06,h-.094,d/2-.040),(0,h-.110,d/2-.020),(.06,h-.094,d/2-.040)],.013,BR7,k=6);slab(m,'oak',wavy(w/2-.12,d/2-.11,(),64,4.),.20,.020,WAL,.007,True)
    [limb(m,'oak',[(a_*(w/2-.08),h-.04,b*(d/2-.08)),(a_*(w/2-.05),h*.62,b*(d/2-.05)),(a_*(w/2-.10),h*.26,b*(d/2-.10)),(a_*(w/2-.04),.008,b*(d/2-.04))],[.060,.046,.034,.046],None,WAL,up=(b,0,-a_),k=8) for a_ in(-1,1) for b in(-1,1)];return m
# ---------- small things
def bcvas(h=.30):   # a vase with a wave for a lip, shot with color
    m=M();n=48;a=np.linspace(0,2*pi,n+1);pr=curve([(.036,0),(.058,h*.16),(.066,h*.36),(.034,h*.68),(.026,h*.82),(.062,h)],7);k=len(pr);P=[];C=[]
    for j,(r,y) in enumerate(pr):t=j/(k-1);w=t**6;P.append(np.c_[r*(1+.16*w*np.cos(5*a))*np.cos(a),y+.018*w*np.sin(5*a+.6),r*(1+.16*w*np.cos(5*a))*np.sin(a)]);q=.5+.5*np.sin(a*5+t*9+2.2*np.sin(t*7));C.append(np.array([.10,.34,.36])*(1-q[:,None])*(1.3-t)+np.array([.62,.46,.16])*q[:,None]*(.45+.8*t)+[.03,.03,.10*t])
    P=np.concatenate(P);C=np.concatenate(C);i=np.arange(k*(n+1)).reshape(k,n+1);A,B_,Q,D_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,Q,B_],np.c_[A,D_,Q]]);V=P[F];nn=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);F=F if (nn*V.mean(1)*[1,0,1]).sum()>0 else F[:,::-1];m.add('gloss',np.concatenate([P,P*[.94,1,.94]]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([P[:,:2]]*2),np.concatenate([C,C*.6]));cy(m,'gloss',.036,.006,(0,0,0),(.06,.20,.22),n=30);return m
def bcva2():m=M();L(m,'ceramic',[(0,0),(.050,0),(.085,.05),(.095,.12),(.055,.22),(.040,.30),(.060,.355),(.045,.40),(.036,.43),(.044,.452),(.034,.452),(0,.43)],n=44,sm=6);[limb(m,'ceramic',[(.085*np.cos(a),.17,.085*np.sin(a)),(.125*np.cos(a),.27,.125*np.sin(a)),(.090*np.cos(a),.37,.090*np.sin(a)),(.040*np.cos(a),.385,.040*np.sin(a))],[.016,.013,.013,.018],None,(1,1,1),up=(-np.sin(a),0,np.cos(a)),k=7) for a in(0,pi)];return m
def bcmcl():   # mantel clock, a wave about to break
    m=M();Q=curve([(-.20,0),(-.175,.10),(-.10,.24),(.03,.315),(.13,.27),(.12,.215),(.115,.13),(.20,0)],8);upr(m,'oak',Q[::-1],-.055,.11,WAL,.016);cy(m,'paper',.070,.004,(-.005,.150,.055),(1.0,.97,.88),n=40,rx=pi/2);ring(m,'brass',.072,.006,(-.005,.150,.057),BR7,rx=pi/2,n=40);[S(m,'black',.004 if i%3 else .006,(-.005+.056*np.sin(i*pi/6),.150+.056*np.cos(i*pi/6),.060),(.1,.08,.06),n=8) for i in range(12)]
    for l,t,w in((.034,-1.0,.007),(.050,1.2,.005)):o=M();limb(o,'black',[(0,-.008,0),(0,l,0)],[w,.002],.002,(.1,.08,.06),up=(0,0,1),k=3,n=6);m.merge(o,(-.005,.150,.0615),rz=-t)
    whp(m,'brass',[(-.17,.04,.058),(-.105,.16,.060),(.02,.262,.060),(.095,.245,.060),(.075,.215,.060)],.013,BR7,.008,k=9);BW(m,'oak',.44,.020,.14,(0,.010,0),tuple(np.array(WAL)*.8),r=.008,uvrot=True);return m
def bcbwl():m=M();L(m,'trencc',[(0,.0),(.055,.0),(.07,.012),(.13,.052),(.165,.098),(.160,.102),(.12,.060),(.06,.026),(0,.020)],n=48,sm=4);return m
def bcfrm(w=.17,h=.22):m=M();O_=wavy(w/2-.02,h/2-.02,(),60,2.6);flatg(m,O_,.001,'pic_reeds');limb(m,'brass',[(x*1.06,y*1.05,.0) for x,y in O_[::6]],[.016,.022,.026,.018,.015,.018,.028,.020,.015,.016,.016],.014,BR7,up=(0,0,1),k=6,loop=True);o=M();o.merge(m,(0,h/2+.004,.02),rx=-.20);BW(o,'oak',.03,h*.6,.006,(0,h*.29,-.035),WAL,r=.002,rx=.22);return o
def bcsnl():   # a snail of broken tile for the garden
    m=M();SG=(.60,.74,.58);limb(m,'trencw',[(-.42,.018,0),(-.22,.040,.0),(.04,.055,0),(.24,.065,0),(.35,.14,0),(.385,.225,0)],[.04,.20,.27,.24,.18,.15],[.03,.07,.10,.12,.15,.15],SG,up=(0,1,0),k=8,n=18,sq=2.);S(m,'trencw',.098,(.405,.265,0),SG,n=26,sy=.92);T(m,'black',[(.470,.235,-.055),(.497,.222,0),(.470,.235,.055)],.006,6,IR7,k=5);[(limb(m,'black',[(.41,.33,s*.040),(.430,.42,s*.075),(.455,.475,s*.105)],[.014,.010,.010],None,IR7,up=(0,0,1),k=5),S(m,'gloss',.024,(.457,.487,s*.107),(.80,.55,.12),n=12)) for s in(-1,1)]
    t=np.linspace(0,1,64);a=t*2*pi*2.35+.6;r=.185*(1-t)**1.15+.004;c=(-.045,.275);p=np.c_[c[0]-r*np.cos(a),c[1]-r*np.sin(a)*1.0,.0*t];W=.215*(1-t)**1.05+.022;limb(m,'trencc',p,list(W*.90),list(W*1.05+.03*t),(1,1,1),up=(0,0,1),k=0,n=18,sq=2.);return m
# ---------- roof and garden
def chim(k=0):   # chimneys to walk among, no two alike
    m=M();n=40;a=np.linspace(0,2*pi,n+1)
    P=((( .30,0),(.31,.10),(.24,.18),(.20,.60),(.17,1.15),(.19,1.42),(.30,1.55),(.34,1.72),(.27,1.98),(.12,2.18),(.05,2.30),(.0,2.34)),((.34,0),(.34,.12),(.22,.22),(.17,.80),(.155,1.30),(.24,1.44),(.25,1.52),(.17,1.62),(.21,1.76),(.17,1.92),(.09,2.02),(.0,2.06)),((.26,0),(.27,.08),(.19,.16),(.15,.62),(.14,.95),(.27,1.02),(.38,1.10),(.36,1.20),(.22,1.38),(.09,1.52),(.0,1.56)))[k];pr=curve(P,5);N=len(pr);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))];top=(1.42,1.30,.95)[k];V=[]
    for r,y in pr:tw=(1.5,-2.6,.0)[k]*y;f=(5,7,9)[k];g=(.085,.060,.05)[k]*np.clip((y-.15)/.2,0,1);V.append(np.c_[r*(1+g*np.cos(f*a+tw))*np.cos(a),y+0*a,r*(1+g*np.cos(f*a+tw))*np.sin(a)])
    V=np.concatenate(V);V[:,0]+=.05*np.sin(V[:,1]*1.6)*(1,-1,.6)[k];i=np.arange(N*(n+1)).reshape(N,n+1);U=np.stack(np.broadcast_arrays(a[None]*.24,l[:,None]),-1).reshape(-1,2);s=int(np.argmin(np.abs(pr[:,1]-top)))
    for lo,hi,mt in((0,s,'trencw'),(s,N-1,'trencc')):
        j=i[lo:hi+1];A,B_,Q,D_=j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel();F=np.concatenate([np.c_[A,Q,B_],np.c_[A,D_,Q]]);W=V[F];nn=np.cross(W[:,1]-W[:,0],W[:,2]-W[:,0]);F=F if (nn*W.mean(1)*[1,0,1]).sum()>0 else F[:,::-1];I=np.unique(F);r_=np.zeros(len(V),int);r_[I]=np.arange(len(I));m.add(mt,V[I],r_[F],U[I])
    for q in range(7):b=q*2*pi/7+.4;r=np.interp(top-.13,pr[:,1],pr[:,0]) if pr[0,1]<pr[-1,1] else .2;x0=.05*np.sin((top-.13)*1.6)*(1,-1,.6)[k];o=M();upr(o,'black',wavy(.017,.050,(),20,2.2),-.02,.026+(.085,.060,.05)[k]*r,IR7,.004);m.merge(o,(x0+r*np.cos(b),top-.13,r*np.sin(b)),ry=pi/2-b)
    return m
def bcpln():   # tiled bowl on a foot with a small palm
    m=M();L(m,'trencc',[(0,0),(.17,0),(.18,.04),(.09,.10),(.08,.20),(.18,.28),(.30,.40),(.34,.52),(.33,.55),(.29,.54),(.25,.46),(0,.44)],n=48,sm=4);cy(m,'soil',.27,.02,(0,.47,0),n=36);g=rnd(5)
    for i in range(13):a=i*2.399;leaf(m,(.03*np.cos(a),.48,.03*np.sin(a)),a,1.35-.55*(i/13),.62+.22*g.rand(),.11,G[i%4],1.25,'blade',9,.35)
    return m
def bcfnt():   # wall-less fountain: three shells of tile, one above the other
    m=M();L(m,'trencw',[(0,0),(.62,0),(.66,.06),(.64,.26),(.70,.34),(.68,.38),(.60,.36),(.56,.22),(0,.20)],n=64,sm=4);cy(m,'gloss',.585,.004,(0,.30,0),(.10,.26,.30),n=56);L(m,'trencc',[(0,.18),(.16,.18),(.12,.34),(.07,.60),(.10,.72),(.30,.80),(.34,.86),(.31,.87),(.10,.80),(.05,.88),(.045,1.05),(.16,1.12),(.18,1.17),(.15,1.175),(.04,1.12),(.0,1.24)],n=56,sm=4);cy(m,'gloss',.27,.004,(0,.838,0),(.10,.26,.30),n=44)
    for i in range(9):a=i*2*pi/9;T(m,'clear',[(.33*np.cos(a),.862,.33*np.sin(a)),(.42*np.cos(a),.80,.42*np.sin(a)),(.47*np.cos(a),.56,.47*np.sin(a)),(.48*np.cos(a),.30,.48*np.sin(a))],.005,6,(.8,.9,.95),k=6)
    return m
def bcgtb():m=M();h=.74;slab(m,'trencc',wavy(.36,.36,((5,.03,0),),80,2.),h-.024,.024,(1,1,1),.008);limb(m,'black',[(.36*(1+.03*np.cos(5*a))*np.cos(a),h-.012,.36*(1+.03*np.cos(5*a))*np.sin(a)) for a in np.linspace(0,2*pi,31)[:-1]],.012,.030,IR7,up=(0,1,0),k=3,loop=True);[limb(m,'black',[(q*np.cos(a+b),y,q*np.sin(a+b)) for q,y,b in((.30,h-.03,0),(.12,h*.72,.2),(.045,h*.46,.6),(.14,h*.18,.9),(.30,.008,1.0))],[.020,.016,.016,.016,.022],None,IR7,up=(-np.sin(a+.4),0,np.cos(a+.4)),k=8) for a in np.arange(3)*2.0944];return m
def bcgch():   # iron garden chair, bent from one ribbon
    m=M();h=.45;slab(m,'black',wavy(.205,.195,(),50,2.6),h-.012,.012,IR7,.004);O_=[(.235,.44),(.235,.62),(.150,.86),(0,.92),(-.150,.86),(-.235,.62),(-.235,.44)];limb(m,'black',[(x,y,-.175-(y-.44)*.16) for x,y in O_],.024,.012,IR7,up=(0,0,1),k=8)
    for s in(-1,1):whp(m,'black',[(s*.03,.45,-.178),(s*.13,.60,-.200),(s*.10,.78,-.228),(s*.0,.74,-.222),(s*.03,.66,-.210)],.018,IR7,.008,k=9);limb(m,'black',[(s*.16,h-.01,.15),(s*.20,h*.55,.185),(s*.185,.008,.215)],.018,None,IR7,up=(0,0,1),k=6);limb(m,'black',[(s*.17,h-.01,-.15),(s*.20,h*.55,-.185),(s*.20,.008,-.235)],.018,None,IR7,up=(0,0,1),k=6);limb(m,'black',[(s*.205,h+.10,-.19),(s*.26,h+.21,-.05),(s*.25,h+.20,.11),(s*.20,h+.08,.17),(s*.17,h-.01,.15)],.022,.012,IR7,up=(1,0,0),k=8)
    return m
def bcprg(w=2.6,d=2.0,h=2.45):   # iron arbor with a vine over it
    m=M();g=rnd(9)
    for z in(-d/2,0,d/2):limb(m,'black',[(-w/2-.05,.0,z),(-w/2,.9,z),(-w/2+.06,1.7,z),(-w*.28,h-.10,z),(0,h,z),(w*.28,h-.10,z),(w/2-.06,1.7,z),(w/2,.9,z),(w/2+.05,.0,z)],[.050,.036,.034,.034,.040,.034,.034,.036,.050],None,IR7,up=(0,0,1),k=8)
    for x,y in((-w*.42,1.98),(-w*.24,h-.07),(0,h+.01),(w*.24,h-.07),(w*.42,1.98)):limb(m,'black',[(x,y,-d/2-.12),(x,y+.02,0),(x,y,d/2+.12)],.020,None,IR7,up=(0,1,0),k=5)
    for s in(-1,1):
        for z in(-d/2,0):whp(m,'black',[(s*(w/2-.0),1.05,z+.03),(s*(w/2-.02),1.40,z+d*.16),(s*(w/2-.05),1.55,z+d*.34),(s*(w/2-.05),1.35,z+d*.38),(s*(w/2-.02),1.30,z+d*.28)],.018,IR7,.010,up=(1,0,0),k=8)
    for q in range(3):
        z0=(-.8,.1,.85)[q]*d/2;sd=(-1,1,-1)[q];p=curve([(sd*(w/2+.02),.0,z0),(sd*(w/2+.05),1.0,z0+.05),(sd*(w/2-.10),1.8,z0-.05),(sd*w*.22,h+.02,z0+.10),(-sd*w*.10,h+.06,z0-.15),(-sd*w*.36,h-.10,z0+.10)],10);tube(m,'soil',p,.013,6,(.55,.42,.30))
        for i in range(8,len(p)):
            for _ in range(4):a=g.rand()*6.28;leaf(m,p[i]+g.normal(0,.05,3)+[0,.02,0],a,.5-g.rand()*.9,.13+.05*g.rand(),.11,G[g.randint(4)],.9,'heart',4,.2,ns=2)
            if i%4==0 and i>22:
                for _ in range(7):e=p[i]+g.normal(0,.045,3)+[0,-.02,0];leaf(m,e,g.rand()*6.28,.2,.050,.045,(.62,.16,.42),.6,'oval',3,.2,ns=2)
    return m
DN='Art Nouveau'
add12(DN,'Seating',[('bc_sof','Wave-back settee','sofa couch two seat velvet carved wood living salon',bcsof,FB7),('bc_arm','Wave-back armchair','chair velvet carved wood living salon',bcarm,FB7),('bc_din','Leaf-back dining chair','seat carved wood leather kitchen',bcdin,FB7),('bc_stl','Twined stool','counter bar kitchen seat carved wood',bcstl,WD7)])
add12(DN,'Garden',[('bc_bnc','Crescent bench of broken tile','mosaic seat patio roof terrace garden outdoors',bcbnc),('bc_ch1','Mosaic chimney, seed pod','rooftop chimney pot roof terrace broken tile',O(chim,k=0)),('bc_ch2','Mosaic chimney, twisted','rooftop chimney pot roof terrace broken tile',O(chim,k=1)),('bc_ch3','Mosaic chimney, mushroom','rooftop chimney pot roof terrace broken tile',O(chim,k=2)),('bc_pln','Mosaic urn with a palm','planter pot plant patio roof terrace outdoors',bcpln),('bc_fnt','Mosaic fountain','water tiers patio garden roof terrace outdoors',bcfnt),('bc_gtb','Mosaic café table','round iron patio roof terrace balcony outdoors',bcgtb),('bc_gch','Ribbon iron garden chair','seat patio roof terrace balcony outdoors',bcgch),('bc_prg','Iron arbor with bougainvillea','pergola shade vine patio garden roof terrace outdoors',bcprg),('bc_snl','Mosaic snail','sculpture statue garden broken tile outdoors kids',bcsnl)])
add12(DN,'Tables',[('bc_tab','Stem-leg dining table','long carved wood kitchen',bctab,WD7),('bc_tb4','Small stem-leg table','dining kitchen breakfast carved wood',bctb4,WD7),('bc_cof','Pebble coffee table','living salon carved wood',bccof,WD7),('bc_sid','Clover side table','end table lamp living bedroom carved wood',bcsid,WD7),('bc_dsk','Lady’s writing desk','office study drawers pigeonholes leather top carved wood',bcdsk,WD7),('bc_con','Bracket hall table','console entry hallway carved wood',bccon,WD7),('bc_pla','Tall plant stand','pedestal carved wood hallway living',bcpla,WD7)])
add12(DN,'Storage',[('bc_shl','Hilltop bookcase','shelves books living study carved wood',bcshl,WD7),('bc_buf','Flowing sideboard','buffet credenza dining dishes drawers cabinet carved wood',bcbuf,WD7),('bc_vit','Glass-door china cabinet','display curio dishes dining stained glass carved wood',lambda:bcvit(0),WD7),('bc_war','Wardrobe with a looking glass','armoire closet clothes bedroom mirror carved wood',bcwar,WD7),('bc_drs','Swell-front dresser','chest of drawers bedroom carved wood',bcdrs,WD7),('bc_nig','Swell-front nightstand','bedside table drawers bedroom carved wood',bcnig,WD7),('bc_umb','Twisted iron umbrella stand','entry hallway holder',bcumb),('bc_scr','Folding screen with glass flowers','room divider bedroom dressing stained glass carved wood',bcscr,['#e9e2d0','#5f7a6c','#8a3f3a','#c39a4a','#2f4a5c'])])
add12(DN,'Storage',[('bc_hok','Coat pegs on a branch','hooks rack hallway entry carved wood brass',bchok,WD7),('bc_wsh','Shelf on leaning brackets','wall shelf two planks kitchen living carved wood',bcwsh,WD7)],'w')
add12(DN,'Beds',[('bc_bed','Folded-leaf bed','queen bedroom sleep carved wood velvet',bcbed,FB7)])
add12(DN,'Lamps',[('bc_cha','Glass flower chandelier','light ceiling stained glass brass dining salon',bccha),('bc_pen','Three tulips on a stalk','light ceiling pendant milk glass brass bedroom kitchen',bcpen),('bc_flu','Glass shell, close to the ceiling','light ceiling stained glass brass bathroom hallway',bcflu),('bc_lan','Iron stair lantern','light ceiling hallway entry lobby',bclan)],'c')
add12(DN,'Lamps',[('bc_scn','Leaning lily sconce','wall light milk glass brass bathroom hallway bedroom',bcscn)],'w')
add12(DN,'Lamps',[('bc_tlp','Mushroom glass lamp','table light stained glass bronze bedroom living',bctlp),('bc_flo','Bowing reed floor lamp','light stained glass bronze living study',bcflo)])
add12(DN,'Wall art',[('bc_mir','Growing-frame mirror','looking glass carved wood hallway bedroom bathroom',bcmir,WD7),('bc_til','Tile picture, reeds at sundown','ceramic panel water plants kitchen hallway bathroom',bctil)],'w')
add12(DN,'Little things',[('bc_clk','Water-drop wall clock','hallway kitchen living carved wood brass',bcclk,WD7)],'w')
add12(DN,'Little things',[('bc_vas','Shimmering vase with a wavy lip','glass living mantel shelf',bcvas),('bc_va2','Two-handled gourd vase','ceramic living mantel shelf',bcva2,['#5f7a6c','#2f4a5c','#8a3f3a','#c39a4a','#d9cdb6']),('bc_mcl','Breaking-wave mantel clock','shelf desk carved wood brass',bcmcl,WD7),('bc_bwl','Mosaic bowl','fruit dish kitchen dining broken tile',bcbwl),('bc_frm','Small brass picture frame','portrait shelf desk bedroom',bcfrm)])
add12(DN,'Kitchen',[('bc_bas','Mosaic-door base cabinet','counter marble top kitchen painted',bcbas,EN7),('bc_drw','Painted drawer cabinet, marble top','counter drawers kitchen',O(bcbas,w=.50,k='draw'),EN7),('bc_snk','Marble-top sink','basin counter tap kitchen painted',O(bcbas,w=.90,k='sink'),EN7),('bc_isl','Marble work table','island counter kitchen carved wood shelf',bcisl,WD7)])
add12(DN,'Bathroom',[('bc_van','Shell-basin washstand','sink vanity marble mosaic bathroom carved wood',bcvan,WD7)])
KM27={i:'velvet' for i in 'bc_sof bc_arm bc_bed'.split()};KM27.update({i:'oak' for i in 'bc_stl bc_tab bc_tb4 bc_cof bc_sid bc_dsk bc_con bc_pla bc_shl bc_buf bc_vit bc_war bc_drs bc_nig bc_hok bc_wsh bc_mir bc_clk bc_mcl bc_isl bc_van'.split()});KM27.update({i:'enamel' for i in 'bc_bas bc_drw bc_snk'.split()});KM27.update(bc_din='leather',bc_scr='linen',bc_va2='ceramic')
LAMP.update(bc_cha=(2,2.2),bc_pen=(2,1.7),bc_flu=(2,1.6),bc_lan=(2,1.4),bc_scn=(1,.9),bc_tlp=(0,.8),bc_flo=(1,1.4))

import opener;opener.OWN['bc_vit']=bcvit
