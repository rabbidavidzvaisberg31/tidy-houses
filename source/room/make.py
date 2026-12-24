"""Modern furniture modelled here and dressed in photographed materials. Metres, front faces +Z, origin at bottom centre."""
import numpy as np
from math import pi
def grid(nu,nv):
    i=np.arange(nu*(nv+1)+nu+nv+1); u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1)); a=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1)
    q=np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:],a[1:,:-1]],-1).reshape(-1,4); return u.ravel(),v.ravel(),np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
class M:
    def __init__(s): s.p={}
    def add(s,mat,P,F,U,C=(1,1,1),N=None):
        P=np.asarray(P,float);C=np.broadcast_to(np.asarray(C,float),P.shape); s.p.setdefault(mat,[]).append((P,F,np.asarray(U,float),C,N)); return s
    def merge(s,o,t=(0,0,0),ry=0,k=1,rx=0,rz=0):
        c,n=np.cos(ry),np.sin(ry);R=np.array([[c,0,n],[0,1,0],[-n,0,c]]);c,n=np.cos(rx),np.sin(rx);R=R@np.array([[1,0,0],[0,c,-n],[0,n,c]]);c,n=np.cos(rz),np.sin(rz);R=R@np.array([[c,-n,0],[n,c,0],[0,0,1]])
        for m,l in o.p.items():
            for P,F,U,C,N in l: s.p.setdefault(m,[]).append((P*k@R.T+np.array(t),F,U,C,None if N is None else N@R.T))
        return s
    def parts(s):
        out=[]
        for m,l in s.p.items():
            o=0;A=[[],[],[],[],[]]
            for P,F,U,C,N in l:
                if N is None: N=smooth(P,F)
                for a,b in zip(A,(P,N,U,C,F+o)):a.append(b)
                o+=len(P)
            out.append(dict(mat=m,**{k:np.concatenate(a) for k,a in zip('PNUCF',A)}))
        return out
def smooth(P,F):
    k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].ravel(); n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); A=np.zeros((k.max()+1,3))
    for i in range(3): np.add.at(A,k[F[:,i]],n)
    N=A[k]; return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
AX=[((1,0,0),(0,1,0),(0,0,1)),((-1,0,0),(0,1,0),(0,0,-1)),((0,0,-1),(0,1,0),(1,0,0)),((0,0,1),(0,1,0),(-1,0,0)),((1,0,0),(0,0,-1),(0,1,0)),((1,0,0),(0,0,1),(0,-1,0))]
def box(w,h,d,r=.006,seg=.12,puff=0,wr=0,seed=0,uvrot=False,rs=3):
    """rounded box; puff bulges it like a cushion, wr adds soft wrinkles. Centre at origin."""
    H=np.array([w,h,d])/2; r=min(r,H.min()*.98); Ps=[];Fs=[];Us=[];o=0
    for a,b,n in AX:
        a,b,n=map(np.array,(a,b,n)); la,lb=np.abs(a)@H,np.abs(b)@H
        def line(l):
            m=max(1,int(np.ceil((2*l-2*r)/seg))) if l>r else 1; t=np.linspace(0,pi/4,rs+1); e=r*np.tan(t)[::-1]; return np.unique(np.round(np.concatenate([-l+r-e,np.linspace(-l+r,l-r,m+1),l-r+e]),6))
        A,B=np.meshgrid(line(la),line(lb)); s=A.shape; Q=A.reshape(-1,1)*a+B.reshape(-1,1)*b+n*(np.abs(n)@H); c=np.clip(Q,-(H-r),H-r); v=Q-c; v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-12; P=c+v*r
        g=np.arange(s[0]*s[1]).reshape(s); q=np.stack([g[:-1,:-1],g[:-1,1:],g[1:,1:],g[1:,:-1]],-1).reshape(-1,4); Fs.append(np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])+o); o+=len(P)
        U=np.stack([A.ravel(),B.ravel()],1)+np.array([.37,.61])*len(Ps)+seed*.173; Us.append(U[:,::-1] if uvrot else U); Ps.append(P)
    P=np.concatenate(Ps);F=np.concatenate(Fs);U=np.concatenate(Us)
    if puff:
        q=P/H; f=lambda x:1-np.abs(x)**2.6
        P=P+np.stack([np.sign(q[:,0])*np.abs(q[:,0])**3*f(q[:,1])*f(q[:,2])*.35,q[:,1]*f(q[:,0])*f(q[:,2]),np.sign(q[:,2])*np.abs(q[:,2])**3*f(q[:,1])*f(q[:,0])*.35],1)*puff
    if wr:
        rg=np.random.RandomState(seed)
        for k in range(7):
            d_=rg.randn(3);d_/=np.linalg.norm(d_);fr=rg.uniform(5,22); P=P+smooth(P,F)*(np.sin(P@d_*fr+rg.rand()*6+1.2*np.sin(P@rg.randn(3)*5))*wr*4/fr)[:,None]
    return P,F,U
def B(m,mat,w,h,d,c,C=(1,1,1),ry=0,rx=0,rz=0,**k):
    P,F,U=box(w,h,d,**k);t=M().add(mat,P,F,U,C);return m.merge(t,c,ry,1,rx,rz)
def lathe(prof,n=40,smoothn=True):
    pr=np.array(prof,float);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]);u,v,F=grid(n,len(pr)-1);i=np.round(v*(len(pr)-1)).astype(int);a=u*2*pi;R=pr[i,0]
    return np.stack([R*np.sin(a),pr[i,1],R*np.cos(a)],1),F,np.stack([u*2*pi*max(pr[:,0]),L[i]],1)
def curve(pts,n=8):
    p=np.array(pts,float);q=np.concatenate([[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]);o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            o.append(.5*(2*q[i]+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    return np.array(o+[p[-1]])
def cyl(m,mat,r,h,c,r2=None,n=28,C=(1,1,1),bev=.003,**k):
    r2=r if r2 is None else r2;P,F,U=lathe([(0,0),(r-bev,0),(r-bev,0),(r,bev),(r,bev),(r2,h-bev),(r2,h-bev),(r2-bev,h),(r2-bev,h),(0,h)],n);return m.merge(M().add(mat,P,F,U,C,flat(P,F)),c,**k)
def flat(P,F,ang=.6):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); A=np.zeros_like(P)
    for i in range(3): np.add.at(A,F[:,i],n)
    k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].ravel(); A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-12; o=np.argsort(k)
    S=smooth(P,F); return np.where((np.sum(A*S,1)>np.cos(ang))[:,None],S,A)
def tube(m,mat,pts,r,n=12,C=(1,1,1),c=(0,0,0)):
    p=np.array(pts,float);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);up=np.eye(3)[np.argmin(np.abs(t).max(0))];x=np.cross(up,t);x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(t,x);u,v,F=grid(n,len(p)-1);i=np.round(v*(len(p)-1)).astype(int);a=u*2*pi
    return m.merge(M().add(mat,p[i]+r*(np.cos(a)[:,None]*x[i]+np.sin(a)[:,None]*y[i]),F,np.stack([u*.2,v*2],1),C),c)
# ---------- pieces. 'fab' is the recolourable material
def sofa(w=2.2,n=3,fab='linen',chaise=False):
    m=M();d=.95;a=.17;iw=w-2*a
    B(m,fab,w,.2,d-.04,(0,.23,0),r=.03,seg=.1);B(m,fab,w,.52,.2,(0,.42,-d/2+.1),r=.055,seg=.1,puff=.012,wr=.003)
    for s in(-1,1):B(m,fab,a,.42,d,(s*(w/2-a/2),.38,0),r=.05,seg=.1,puff=.014,wr=.003,seed=s+2)
    cw=iw/n
    for i in range(n):
        x=-iw/2+cw*(i+.5);B(m,fab,cw-.008,.17,.76,(x,.405,.085),r=.05,seg=.06,puff=.028,wr=.006,seed=i+5);B(m,fab,cw-.02,.42,.2,(x,.66,-.235),rx=-.2,r=.075,seg=.05,puff=.055,wr=.011,seed=i+11)
    if chaise:
        x=iw/2-cw/2;B(m,fab,cw+a,.2,.72,(x+a/2,.23,.8),r=.03,seg=.1);B(m,fab,cw+a-.01,.17,.72,(x+a/2,.405,.82),r=.05,seg=.06,puff=.028,wr=.006,seed=31)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'walnut',.018,.13,(x*(w/2-.1),0,z*(d/2-.1)),r2=.026)
    if chaise:cyl(m,'walnut',.018,.13,(w/2-.1,0,1.08),r2=.026)
    return m
def armchair(fab='teddy'):
    m=M();n=22;P,F,U=box(.86,.5,.8,r=.13,seg=.05)
    B(m,fab,.84,.3,.8,(0,.27,0),r=.12,seg=.05,puff=.01);B(m,fab,.84,.5,.22,(0,.52,-.29),r=.108,seg=.05,puff=.03,wr=.004)
    for s in(-1,1):B(m,fab,.18,.36,.74,(s*.33,.45,.0),r=.088,seg=.05,puff=.012,wr=.004,seed=s+3)
    B(m,fab,.5,.16,.62,(0,.46,.09),r=.07,seg=.04,puff=.04,wr=.005,seed=6)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'oak',.016,.13,(x*.3,0,z*.28),r2=.022)
    return m
def pouf():
    m=M();P,F,U=lathe(curve([(0,0),(.2,.0),(.27,.05),(.29,.18),(.27,.31),(.2,.375),(0,.39)],8),48);return m.add('teddy',P,F,U)
def pillow(fab='linen',s=.46,sh=None,seed=0):
    h=sh or s;u,v,F=grid(30,30);x,y=u*2-1,v*2-1;e=lambda t:np.clip(1-np.abs(t)**2.2,0,1);th=.085*(e(x)*e(y))**.42;pin=1-.05*(1-np.abs(y)**2)*np.abs(x)**6;pin2=1-.05*(1-np.abs(x)**2)*np.abs(y)**6;rg=np.random.RandomState(seed);w=sum(np.sin(x*rg.uniform(-7,7)+y*rg.uniform(-7,7)+rg.rand()*6) for _ in range(5))*.0035*e(x)*e(y);X=x*s/2*pin;Y=y*h/2*pin2
    a=np.stack([X,Y,th+w],1);b=np.stack([X,Y,-th+w*.7],1);U=np.stack([X,Y],1);m=M();m.add(fab,np.concatenate([a,b]),np.concatenate([F,F[:,::-1]+len(a)]),np.concatenate([U,U+.4]));o=M();return o.merge(m,(0,h/2-.012,0),rx=-.18)
def bed(w=1.6,l=2.05):
    m=M();B(m,'velvet',w+.1,1.1,.1,(0,.55,-l/2-.04),r=.045,seg=.08,puff=.004)
    for i in range(6):B(m,'velvet',(w+.06)/6-.004,.62,.07,(-(w+.06)/2+(i+.5)*(w+.06)/6,.76,-l/2+.02),r=.03,seg=.05,puff=.02,wr=.002,seed=i)
    B(m,'velvet',w+.06,.26,l,(0,.23,.02),r=.03,seg=.12);B(m,'cotton',w,.24,l-.04,(0,.44,.02),(.95,.95,.94),r=.06,seg=.1,puff=.01)
    nu,nv=90,90;u,v,F=grid(nu,nv);W=w+.5;x=(u-.5)*W;hw=w/2+.012;t=np.clip((np.abs(x)-hw+.05)/.05,0,None);L=1.5;z0=l/2+.03;zz=(v)*(L+.26);over=np.clip(zz-L,0,None)
    X=np.where(np.abs(x)<hw,x,np.sign(x)*(hw+.02+.02*np.sin(zz*13+x*2)*np.clip((np.abs(x)-hw)/.12,0,1)));dy=np.clip(np.abs(x)-hw,0,None);Z=z0-L+np.minimum(zz,L)+np.where(over>0,.02+.018*np.sin(x*12)*np.clip(over/.12,0,1),0)
    rg=np.random.RandomState(4);n=sum(np.sin(x*rg.uniform(-9,9)+zz*rg.uniform(-9,9)+rg.rand()*6+1.5*np.sin(zz*rg.uniform(2,5)+x*3)) for _ in range(8))*.0055;ins=np.clip((hw-np.abs(x))/.1,0,1)*np.clip((L-zz)/.1,0,1)
    Y=.605+n*(.35+.65*ins)-dy-over+.02*ins+.03*np.exp(-((zz-.02)/.05)**2);m.add('linen',np.stack([X,Y,Z],1),F[:,::-1],np.stack([x,zz],1))
    B(m,'linen',w+.03,.035,.42,(0,.645,z0-L+.2),(1.06,1.06,1.05),r=.017,seg=.05,puff=.006,wr=.006)
    for s in(-1,1):m.merge(pil(.68,.44,s+2),(s*w/4,.63,-l/2+.27),rx=-.95)
    return m
def pil(s,h,seed):
    a=pillow('cotton',s,h,seed);m=M();m.merge(a,(0,-h/2,0));return m
def throw():
    m=M()
    for i in range(3):B(m,'knit',.44-.006*i,.034,.32-.008*i,(0,.018+.032*i,0),r=.0165,seg=.03,puff=.006,wr=.006,seed=i)
    return m
def rug(w,d,mat,round_=False):
    m=M()
    if round_:P,F,U=lathe([(0,0),(w/2,0),(w/2,.004),(w/2-.004,.013),(w/2-.02,.016),(w/4,.016),(0,.016)],72);U=P[:,[0,2]];return m.add(mat,P,F,U)
    return B(m,mat,w,.014,d,(0,.007,0),r=.006,seg=.25)
def curtains(w=1.0,h=2.45,mat='linen'):
    m=M()
    u,v,F=grid(150,24);rg=np.random.RandomState(2);x=(u-.5)*w;ph=u*2*pi*w*9;amp=.035*(.55+.45*v)*(1+.25*np.sin(u*17));z=.09+amp*np.sin(ph+.5*np.sin(u*23)*v+.4*v*np.sin(u*9));P=np.stack([x+.012*np.cos(ph)*(.4+v),h*(1-v),z],1);U=np.stack([u*w*1.7,v*h],1)
    m.add(mat,np.concatenate([P,P+[0,0,-.003]]),np.concatenate([F[:,::-1],F+len(P)]),np.concatenate([U,U]))
    tube(m,'black',[(-w/2-.1,h+.012,.09),(0,h+.012,.09),(w/2+.1,h+.012,.09)],.011)
    for s in(-1,1):
        cyl(m,'black',.02,.03,(s*(w/2+.1)-.015,h+.012,.09),rz=-pi/2);tube(m,'black',[(s*(w/2+.03),h+.012,0),(s*(w/2+.03),h+.012,.05),(s*(w/2+.03),h+.012,.09)],.007)
    return m
def shelfunit(w,h,d,cols,rows,mat='white',t=.022,back=True,legs=0):
    m=M();y0=legs
    for x in np.linspace(-w/2+t/2,w/2-t/2,cols+1):B(m,mat,t,h,d,(x,y0+h/2,0),r=.0015,seg=.09,uvrot=False)
    for y in np.linspace(t/2,h-t/2,rows+1):B(m,mat,w-t,t,d-.002,(0,y0+y,0),r=.0015,seg=.09,uvrot=True)
    if back:B(m,mat,w-.004,h-.004,.008,(0,y0+h/2,-d/2+.006),r=.001,seg=.09)
    if legs:
        for x in(-1,1):
            for z in(-1,1):cyl(m,'black',.01,legs,(x*(w/2-.08),0,z*(d/2-.07)),r2=.013)
    return m
def drawers(w,h,d,cols,rows,mat='white',legs=.12,knob='brass'):
    m=M();t=.02;B(m,mat,w,h,d-.02,(0,legs+h/2,-.01),r=.002,seg=.1,uvrot=True)
    dw,dh=(w-t)/cols,(h-t)/rows
    for i in range(cols):
        for j in range(rows):
            x=-w/2+t/2+dw*(i+.5);y=legs+t/2+dh*(j+.5);B(m,mat,dw-.006,dh-.006,.02,(x,y,d/2-.005),r=.002,seg=.1,uvrot=True)
            tube(m,knob,curve([(x-.055,y+dh*.2,d/2+.004),(x-.053,y+dh*.2,d/2+.026),(x+.053,y+dh*.2,d/2+.026),(x+.055,y+dh*.2,d/2+.004)],5),.0045,8)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'oak',.012,legs,(x*(w/2-.06),0,z*(d/2-.06)),r2=.02)
    return m
def desk():
    m=M();B(m,'oak',1.3,.028,.62,(0,.736,0),r=.004,seg=.12,uvrot=True);B(m,'white',.38,.13,.52,(.42,.657,-.02),r=.002)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'black',.011,.722,(x*.58,0,z*.25),r2=.016)
    tube(m,'black',[(-.58,.2,-.25),(0,.2,-.25),(.58,.2,-.25)],.008);cyl(m,'brass',.011,.02,(.42,.657,.24),rx=pi/2);return m
def coffee():
    m=M();P,F,U=lathe([(0,0),(.44,0),(.45,.006),(.45,.024),(.444,.03),(0,.03)],64);m.merge(M().add('oak',P,F,P[:,[2,0]],(1,1,1),flat(P,F)),(0,.36,0))
    for k in range(3):a=k*2*pi/3;tube(m,'oak',[(.36*np.cos(a),0,.36*np.sin(a)),(.32*np.cos(a),.18,.32*np.sin(a)),(.28*np.cos(a),.365,.28*np.sin(a))],.02,14)
    return m
def sidetable():
    m=M();P,F,U=lathe([(0,0),(.21,0),(.215,.004),(.215,.014),(.212,.018),(0,.018)],56);m.merge(M().add('stone',P,F,P[:,[0,2]],(1,1,1),flat(P,F)),(0,.5,0));cyl(m,'black',.011,.5,(0,0,0));cyl(m,'black',.15,.012,(0,0,0),n=48);return m
def wallshelf(w=1.0,mat='oak'):
    m=M();B(m,mat,w,.035,.22,(0,0,.11),r=.002,seg=.1,uvrot=True);return m
def shade(m,r1,r2,h,y,x=0,z=0):
    P,F,U=lathe([(r1,0),(r2,h)],48);p2,f2,u2=lathe([(r1-.004,0),(r2-.004,h)],48);m.merge(M().add('shade',P,F,U).add('shade',p2,f2[:,::-1],u2),(x,y,z))
    for r,yy in((r1,0),(r2,h)):
        a=np.linspace(0,2*pi,49);tube(m,'shade',np.stack([r*np.cos(a),0*a,r*np.sin(a)],1),.0035,8,c=(x,y+yy,z))
def floorlamp():
    m=M();cyl(m,'black',.14,.018,(0,0,0),n=48);cyl(m,'black',.009,1.42,(0,.01,0));shade(m,.21,.165,.27,1.24);return m
def arclamp():
    m=M();cyl(m,'stone',.15,.07,(0,0,0),n=48);tube(m,'brass',curve([(0,.06,0),(0,.8,0),(.06,1.45,0),(.4,1.86,0),(.8,1.8,0),(.95,1.62,0)],10),.011)
    P,F,U=lathe(curve([(.012,.17),(.05,.165),(.12,.12),(.16,.04),(.17,0)],6)[::-1],40);m.merge(M().add('brass',P,F,U).add('white',P*[.98,.98,.98],F[:,::-1],U),(.95,1.45,0));P,F,U=lathe(curve([(0,-.045),(.032,-.032),(.045,0),(.032,.032),(0,.045)],4),20);m.merge(M().add('glow',P,F,U),(.95,1.49,0));return m
def tablelamp():
    m=M();P,F,U=lathe(curve([(0,0),(.055,.0),(.075,.02),(.09,.08),(.075,.15),(.03,.2),(.014,.215),(.012,.23)],6),40);m.add('ceramic',P,F,U);cyl(m,'brass',.006,.09,(0,.22,0));shade(m,.15,.115,.17,.27);return m
def pendant():
    m=M();cyl(m,'black',.05,.02,(0,-.02,0));cyl(m,'black',.003,.6,(0,-.6,0));P,F,U=lathe(curve([(.03,.0),(.05,-.02),(.13,-.09),(.2,-.17),(.23,-.26)],8)[::-1],48);m.merge(M().add('rattan',P,F,U*[1,1]).add('rattan',P*.985,F[:,::-1],U),(0,-.58,0));P,F,U=lathe(curve([(0,-.045),(.032,-.032),(.045,0),(.032,.032),(0,.045)],4),20);m.merge(M().add('glow',P,F,U),(0,-.74,0));return m
def fullmirror():
    m=M();h,w=1.65,.55
    for s in(-1,1):B(m,'oak',.03,h,.03,(s*(w/2),h/2,0),r=.004,seg=.2);B(m,'oak',w,.03,.03,(0,h/2+s*(h/2-.015),0),r=.004,seg=.2,uvrot=True)
    B(m,'mirror',w-.03,h-.05,.012,(0,h/2,0),r=.001,seg=1);o=M().merge(m,(0,0,.0),rx=-.1);return o
def roundmirror():
    m=M();P,F,U=lathe([(0,0),(.36,0),(.375,.0),(.375,.022),(.36,.022),(.36,.014),(0,.014)],72);N=flat(P,F);inner=(np.linalg.norm(P[F].mean(1)[:,[0,2]],axis=1)<.36)&(P[F].mean(1)[:,1]>.013);a=M().add('black',P,F[~inner],U,(1,1,1),N).add('mirror',P,F[inner],U,(1,1,1),N);return m.merge(a,rx=pi/2)
def frame(w,h,pic,fr='oak',mat_=.06):
    m=M();t=.022
    for s in(-1,1):B(m,fr,t,h,.026,(s*(w/2-t/2),0,.013),r=.002,seg=.3);B(m,fr,w-2*t,t,.026,(0,s*(h/2-t/2),.013),r=.002,seg=.3,uvrot=True)
    u,v,F=grid(1,1);W,H=w-2*t,h-2*t;Q=lambda W,H,z:np.stack([(u-.5)*W,(.5-v)*H,0*u+z],1);m.add('paper',Q(W,H,.008),F[:,::-1],np.stack([u*W,v*H],1),(.96,.955,.94));m.add(pic,Q(W-2*mat_,H-2*mat_,.0095),F[:,::-1],np.stack([u,v],1));return m
BK=[(.83,.79,.70),(.20,.27,.36),(.72,.35,.24),(.31,.40,.33),(.90,.88,.84),(.12,.13,.15),(.62,.52,.38),(.53,.60,.66),(.76,.63,.60),(.40,.19,.20),(.86,.72,.42)]
def book(m,w,h,t,c,C,**k):  # spine faces +Z, stands on y
    a=M();B(a,'card',t,h,.003,(0,h/2,w/2),C,r=.0012,seg=1)
    for s in(-1,1):B(a,'card',.003,h,w,(s*(t/2-.0015),h/2,0),C,r=.0012,seg=1)
    B(a,'paper',t-.005,h-.008,w-.006,(0,h/2,-.002),(.93,.90,.83),r=.001,seg=1);return m.merge(a,c,**k)
def booksrow(n=9,seed=1):
    m=M();r=np.random.RandomState(seed);x=0
    for i in range(n):
        t=r.uniform(.016,.042);h=r.uniform(.19,.265);w=r.uniform(.14,.18);book(m,w,h,t,(x+t/2,0,.09-w/2),BK[(i*4+seed*3)%len(BK)]);x+=t+.001
    return M().merge(m,(-x/2,0,0))
def bookstack(n=4,seed=2):
    m=M();r=np.random.RandomState(seed);y=0
    for i in range(n):
        t=r.uniform(.018,.036);book(m,.17-.008*i,.245-.01*i,t,(.12,y+t/2,0),BK[(i*3+seed)%len(BK)],rz=pi/2);y+=t
    o=M()
    return o.merge(m,(0,0,0),ry=.12)
def tv():
    m=M();B(m,'gloss',1.24,.71,.03,(0,.44,0),(.02,.02,.022),r=.004,seg=.4);u,v,F=grid(1,1);m.add('pic_sea',np.stack([(u-.5)*1.22,.44+(.5-v)*.69,0*u+.0157],1),F[:,::-1],np.stack([u,v],1))
    for s in(-1,1):B(m,'black',.02,.09,.22,(s*.4,.045,0),r=.004)
    return m
def laptop():
    m=M();B(m,'alu',.31,.012,.22,(0,.007,0),r=.004,seg=.2);B(m,'black',.27,.002,.1,(0,.0132,-.03),r=.0008);B(m,'alu',.09,.001,.06,(0,.0135,.07),(.9,.9,.9),r=.0004);a=M();B(a,'alu',.31,.21,.006,(0,.105,0),r=.003,seg=.2);u,v,F=grid(1,1);a.add('pic_hills',np.stack([(u-.5)*.296,.105+(.5-v)*.19,0*u+.0034],1),F[:,::-1],np.stack([u,v],1));return m.merge(a,(0,.012,-.108),rx=-.3)
def candle():
    m=M();P,F,U=lathe([(0,0),(.036,0),(.04,.004),(.04,.085),(.037,.085),(.037,.068),(0,.066)],40);m.add('ceramic',P,F,U,(1,1,1),flat(P,F));cyl(m,'black',.0012,.012,(0,.066,0),n=8,bev=.0003);return m
def mug():
    m=M();P,F,U=lathe([(0,0),(.034,0),(.04,.005),(.041,.09),(.0395,.092),(.038,.09),(.037,.008),(0,.006)],40);m.add('ceramic',P,F,U,(1,1,1),flat(P,F));tube(m,'ceramic',curve([(.039,.072,0),(.062,.074,0),(.07,.05,0),(.06,.024,0),(.039,.02,0)],6),.0052,10);return m
def bin_(fab='linen'):
    m=M();w,h,d,t=.33,.28,.33,.01;B(m,fab,w,.012,d,(0,.006,0),r=.004)
    for s in(-1,1):B(m,fab,t,h,d,(s*(w/2-t/2),h/2,0),r=.004,seg=.05,wr=.002);B(m,fab,w,h,t,(0,h/2,s*(d/2-t/2)),r=.004,seg=.05,wr=.002,seed=2)
    tube(m,'oak',[(-.05,.2,d/2+.012),(0,.2,d/2+.014),(.05,.2,d/2+.012)],.006);return m
def basket():
    m=M();P,F,U=lathe(curve([(0,0),(.14,0),(.17,.02),(.2,.14),(.19,.3)],8),48);m.add('jute',P,F,U).add('jute',P*[.96,1,.96]+[0,.008,0],F[:,::-1],U);a=np.linspace(0,2*pi,49);tube(m,'jute',np.stack([.187*np.cos(a),0*a+.302,.187*np.sin(a)],1),.009);return m
def pot(r=.12,h=.2,mat='ceramic'):
    m=M();P,F,U=lathe([(0,0),(r*.72,0),(r*.76,.006),(r,h-.004),(r-.003,h),(r-.01,h),(r-.012,h*.9),(0,h*.9)],44);k=np.linalg.norm(P[F].mean(1)[:,[0,2]],axis=1)<r-.011;k&=P[F].mean(1)[:,1]>h*.8;N=flat(P,F);return m.add(mat,P,F[~k],U,(1,1,1),N).add('soil',P,F[k],P[:,[0,2]],(1,1,1),N)
def rail():
    m=M()
    for s in(-1,1):tube(m,'black',[(s*.55,.02,-.2),(s*.55,.02,0),(s*.55,.02,.2)],.011);tube(m,'black',[(s*.55,.02,0),(s*.55,.8,0),(s*.55,1.55,0)],.011)
    tube(m,'black',[(-.56,1.55,0),(0,1.55,0),(.56,1.55,0)],.011);B(m,'oak',1.08,.02,.36,(0,.11,0),r=.003,uvrot=True);cs=[(.93,.92,.89),(.55,.62,.68),(.80,.66,.62),(.24,.27,.32),(.70,.68,.60),(.42,.46,.38),(.88,.80,.68)]
    for i,c in enumerate(cs):
        x=-.4+i*.13;u,v,F=grid(26,20);w=.2+.03*v;L=.62+.1*((i*5)%3);sh=.09*np.abs(u*2-1)**1.6*(1-v)**3;z=(u-.5)*2*w;th=(.022+.02*v*(1+.4*np.sin(u*31+i)))*np.sqrt(np.clip(1-(u*2-1)**4,0,1));P=lambda s:np.stack([x+s*th+.012*np.sin(u*9+i)*v,1.46-v*L-sh,z],1);A,D=P(1),P(-1);U=np.stack([z,v*L],1);m.add('cotton',np.concatenate([A,D]),np.concatenate([F,F[:,::-1]+len(A)]),np.concatenate([U,U]),c);tube(m,'oak',curve([(x,1.40,-.19),(x,1.47,0),(x,1.40,.19)],6),.005,8);tube(m,'brass',curve([(x,1.47,0),(x,1.54,0),(x,1.566,.0),(x,1.565,-.016)],4),.0018,6)
    return m
# ---------- organizers and everyday stuff
def cbin(w=.38,h=.18,d=.26,mat='clear',lid=False,handles=True):
    m=M();t=.004;B(m,mat,w-.03,t,d-.03,(0,t/2,0),r=.0015,seg=.2)
    for s in(-1,1):B(m,mat,w-.02,h,t,(0,h/2,s*(d/2-.01)),r=.0015,seg=.2,rx=s*.045);B(m,mat,t,h,d-.02,(s*(w/2-.01),h/2,0),r=.0015,seg=.2,rz=-s*.045)
    for s in(-1,1):B(m,mat,w+.01,.008,.012,(0,h,s*(d/2)),r=.0035,seg=.2);B(m,mat,.012,.008,d+.01,(s*(w/2),h,0),r=.0035,seg=.2)
    if handles:
        for s in(-1,1):B(m,mat,.014,.02,.1,(s*(w/2+.007),h-.016,0),r=.004)
    if lid:B(m,'white' if mat=='clear' else mat,w+.02,.014,d+.02,(0,h+.01,0),r=.005,seg=.2);B(m,'white',w-.08,.008,d-.08,(0,h+.018,0),r=.003,seg=.2)
    return m
def jar(r=.05,h=.16,fill=None,lidm='oak',C=(1,1,1)):
    m=M();P,F,U=lathe([(0,0),(r-.006,0),(r-.001,.004),(r,.01),(r,h-.02),(r-.006,h-.008),(r-.007,h)],40);m.add('clear',P,F,U)
    if fill:P,F,U=lathe([(0,.004),(r-.006,.005),(r-.004,.012),(r-.004,h*.72),(r-.012,h*.75),(0,h*.76)],36);m.add(fill,P,F,U,C)
    cyl(m,lidm,r-.002,.022,(0,h-.002,0),n=40);return m
def wire(w=.36,h=.18,d=.26):
    m=M()
    def ring(y,k,r=.0022):
        a,b=w/2*k,d/2*k
        for p in([(-a,y,-b),(0,y,-b),(a,y,-b)],[(-a,y,b),(0,y,b),(a,y,b)],[(-a,y,-b),(-a,y,0),(-a,y,b)],[(a,y,-b),(a,y,0),(a,y,b)]):tube(m,'black',p,r,6)
    for i in range(5):ring(.004+i*(h-.004)/4,.92+.02*i,.0036 if i==4 else .002)
    for x in np.linspace(-.92,.92,12):tube(m,'black',[(x*w/2*1.08,h,-d/2),(x*w/2,.004,-d/2*.92),(x*w/2,.004,0),(x*w/2,.004,d/2*.92),(x*w/2*1.08,h,d/2)],.0016,6)
    for z in np.linspace(-.8,.8,8):
        for s in(-1,1):tube(m,'black',[(s*w/2,h,z*d/2*1.08),(s*w/2*.96,h/2,z*d/2*1.04),(s*w/2*.92,.004,z*d/2)],.0016,6)
    return m
def tray(cols=(3,2),w=.36,d=.28,h=.055,mat='bamboo'):
    m=M();t=.008;B(m,mat,w,.005,d,(0,.0025,0),r=.001,seg=.1)
    for s in(-1,1):B(m,mat,w,h,t,(0,h/2,s*(d/2-t/2)),r=.0015,uvrot=True);B(m,mat,t,h,d-2*t,(s*(w/2-t/2),h/2,0),r=.0015)
    for i in range(1,cols[0]):B(m,mat,t*.7,h-.006,d-2*t,(-w/2+w*i/cols[0],h/2-.003,0),r=.001)
    for i in range(1,cols[1]):B(m,mat,w/cols[0]-t,h-.006,t*.7,(-w/2+w/cols[0]/2,h/2-.003,-d/2+d*i/cols[1]),r=.001,uvrot=True)
    return m
def hook1(m,x,y,z=0,k='brass'):
    cyl(m,k,.013,.008,(x,y,z),rx=pi/2,n=20);tube(m,k,curve([(x,y,z),(x,y-.004,z+.03),(x,y+.004,z+.052),(x,y+.026,z+.06)],6),.0042,10);P,F,U=lathe(curve([(0,-.008),(.006,-.006),(.008,0),(.006,.006),(0,.008)],3),14);m.merge(M().add(k,P,F,U),(x,y+.028,z+.061))
def hookrail(n=5,w=.7):
    m=M();B(m,'oak',w,.09,.018,(0,0,.009),r=.004,uvrot=True)
    for i in range(n):hook1(m,-w/2+w*(i+.5)/n,0,.018,'black')
    return m
def hook():
    m=M();hook1(m,0,0,0);return m
def pegboard():
    m=M();B(m,'white',.9,.6,.012,(0,0,.016),r=.002,seg=.2);B(m,'oak',.6,.012,.1,(-.1,-.14,.07),r=.002,uvrot=True);B(m,'oak',.6,.03,.006,(-.1,-.125,.118),r=.002,uvrot=True)
    for i in range(17):
        for j in range(11):cyl(m,'black',.0035,.0006,(-.4+i*.05,-.25+j*.05,.0218),rx=pi/2,n=8,bev=.0001)
    for x in(-.35,-.25,-.15,.25,.35):hook1(m,x,.15,.022,'black')
    for x in(-.35,.15):tube(m,'black',[(x,-.14,.022),(x,-.15,.07),(x,-.15,.12)],.004,8)
    return m
def shoerack():
    m=M();w,d=.78,.3
    for s in(-1,1):
        for z in(-1,1):B(m,'bamboo',.022,.5,.022,(s*(w/2-.011),.25,z*(d/2-.011)),r=.003)
        for y in(.09,.29,.489):B(m,'bamboo',.018,.022,d-.04,(s*(w/2-.011),y,0),r=.002)
    for y in(.1,.3,.495):
        for z in np.linspace(-d/2+.02,d/2-.02,7):B(m,'bamboo',w-.03,.01,.026,(0,y,z),r=.002,uvrot=True)
    return m
def riser():
    m=M();B(m,'bamboo',.42,.012,.2,(0,.144,0),r=.002,uvrot=True)
    for s in(-1,1):B(m,'bamboo',.012,.138,.2,(s*.2,.069,0),r=.002)
    return m
def magfile(mat='white'):
    m=M();t=.003;w,h,d=.085,.3,.24;B(m,mat,w,t,d,(0,t/2,0),r=.001);B(m,mat,w,h,t,(0,h/2,-d/2),r=.001);B(m,mat,w,.11,t,(0,.055,d/2),r=.001)
    for s in(-1,1):
        P=np.array([[0,0,-d/2],[0,0,d/2],[0,.11,d/2],[0,h,-.02],[0,h,-d/2]]);F=np.array([[0,1,2],[0,2,3],[0,3,4]]);V=np.concatenate([P+[s*w/2,0,0],P+[s*(w/2-t),0,0]]);G=np.concatenate([F[:,::-1],F+5]);m.add(mat,V,G,V[:,[2,1]]);m.add(mat,V.copy(),G[:,::-1],V[:,[2,1]])
    return m
def cup():
    m=M();P,F,U=lathe([(0,0),(.038,0),(.04,.003),(.04,.1),(.037,.1),(.037,.006),(0,.005)],36);m.add('ceramic',P,F,U,(1,1,1),flat(P,F));return m
def pencils():
    m=cup();r=np.random.RandomState(1);cs=[(.86,.62,.14),(.2,.3,.45),(.7,.22,.18),(.15,.15,.16),(.35,.5,.38),(.86,.62,.14),(.8,.8,.78)]
    for i,c in enumerate(cs):
        a=i*2*pi/7;b=a+.5;p=np.array([.022*np.cos(a),.008,.022*np.sin(a)]);q=np.array([-.03*np.cos(b)*-1.1,.15+.03*r.rand(),.033*np.sin(b)]);t=np.linspace(0,1,3)[:,None];tube(m,'card',p+(q-p)*t,.0038,6,c);e=q+(q-p)/np.linalg.norm(q-p)*.012;tube(m,'bamboo',np.array([q,(q+e)/2,e]),.0025,6)
    return m
def folded(n=1,cs=((1,1,1),),mat='cotton',w=.26,d=.32,t=.026):
    m=M()
    for i in range(n):
        c=cs[i%len(cs)];y=i*(t+.002);B(m,mat,w-.004*(i%2),t*.52,d,(0,y+t*.27,0),c,r=t*.25,seg=.03,puff=.003,wr=.007,seed=i);B(m,mat,w-.008,t*.52,d-.006,(.002,y+t*.74,-.002),c,r=t*.25,seg=.03,puff=.003,wr=.007,seed=i+9)
    return m
def towels(roll=False,n=3):
    m=M()
    if not roll:return folded(n,[(1,1,1)],'terry',.3,.4,.045)
    for i in range(3):
        x,y=((-.058,.055),(.058,.055),(0,.152))[i];P,F,U=lathe([(0,-.17),(.045,-.17),(.055,-.16),(.055,.16),(.045,.17),(0,.17)],30);m.merge(M().add('terry',P,F,U),(x,y,0),rx=pi/2)
        a=np.linspace(0,5*pi,60);rr=.048*(1-a/(5*pi)*.85);tube(m,'terry',np.stack([x+rr*np.cos(a),y+rr*np.sin(a),0*a+.17],1),.004,6)
    return m
def tote():
    m=M();u,v,F=grid(28,28);w,h=.36,.38;x=(u*2-1);e=np.clip(1-np.abs(x)**3,0,1);th=.012+.05*e*np.sin(np.clip(v*1.1,0,1)*pi)**.7;wv=.006*np.sin(x*5+v*7)+.004*np.sin(x*11-v*4);A=np.stack([x*w/2*(1-.04*np.sin(v*pi)),h*(1-v)-.0,th+wv],1);D=A*[1,1,-1]+[0,0,2*0];U=np.stack([x*w/2,v*h],1);m.add('canvas',np.concatenate([A,D]),np.concatenate([F[:,::-1],F+len(A)]),np.concatenate([U,U]))
    for s in(-1,1):tube(m,'canvas',curve([(-.09,h-.06,s*.028),(-.085,h+.05,s*.016),(-.035,h+.2,.0+s*.004),(.035,h+.2,s*.004),(.085,h+.05,s*.016),(.09,h-.06,s*.028)],7),.009,8)
    return m
def coat():
    m=M();u,v,F=grid(44,30);a=u*2*pi;L=.95;w=(.07+.20*np.clip(v/.16,0,1)**.6*(1-.12*np.clip((v-.2),0,1))+.035*v);dp=(.045+.045*np.clip(v/.2,0,1));f=1+.10*v*np.sin(a*7+.8*np.sin(v*5));m.add('wool',np.stack([w*np.sin(a)*f,-v*L,dp*np.cos(a)*f+.085],1),F[:,::-1],np.stack([u*1.3,v*L],1))
    for s in(-1,1):
        p=curve([(s*.18,-.1,.08),(s*.27,-.25,.085),(s*.3,-.48,.1),(s*.295,-.68,.115)],7);tube(m,'wool',p,.055,18)
    tube(m,'wool',curve([(-.07,-.01,.06),(-.05,.02,.1),(0,-.03,.15),(.05,.02,.1),(.07,-.01,.06),(0,.02,.03),(-.07,-.01,.06)],6),.018,10)
    for i in range(4):cyl(m,'black',.011,.004,(.02,-.28-i*.13,.182+.012*i),rx=pi/2,n=16,bev=.001)
    return m
def headphones():
    m=M();tube(m,'black',curve([(-.085,.09,0),(-.08,.15,0),(-.04,.195,0),(.04,.195,0),(.08,.15,0),(.085,.09,0)],8),.008,12)
    for s in(-1,1):
        P,F,U=lathe(curve([(0,-.014),(.03,-.014),(.04,-.006),(.04,.008),(.03,.016),(0,.017)],5),32);m.merge(M().add('black',P,F,U),(s*.082,.055,0),rz=-s*pi/2,k=1.1);P,F,U=lathe(curve([(.02,0),(.03,-.008),(.042,0),(.03,.012),(.02,0)],5),28);m.merge(M().add('leather',P,F,U),(s*.066,.055,0),rz=-s*pi/2)
    return m
def bottle(C=(1,1,1)):
    m=M();P,F,U=lathe(curve([(0,0),(.033,0),(.036,.006),(.036,.17),(.03,.195),(.02,.205),(.019,.215)],5),36);m.add('enamel',P,F,U,C);cyl(m,'black',.022,.035,(0,.212,0),n=28);tube(m,'black',curve([(-.014,.245,0),(-.01,.268,0),(.01,.268,0),(.014,.245,0)],5),.004,8);return m
def pumpb():
    m=M();P,F,U=lathe(curve([(0,0),(.032,0),(.035,.005),(.035,.13),(.03,.145),(.014,.15),(.013,.16)],5),32);m.add('enamel',P,F,U);cyl(m,'black',.015,.018,(0,.158,0));cyl(m,'black',.004,.03,(0,.174,0),n=12);tube(m,'black',[(-.006,.206,0),(.015,.206,0),(.04,.2,0)],.005,10);return m
def notebooks():
    m=M()
    for i,c in enumerate([(.22,.33,.36),(.82,.72,.6),(.55,.3,.27)]):book(m,.145,.21-.004*i,.013,(.1,.007+i*.0135,0),c,rz=pi/2)
    return m
def giftbox(w=.3,h=.14,d=.22):
    m=M();B(m,'card',w,h,d,(0,h/2,0),r=.002,seg=.2);B(m,'card',w+.008,.045,d+.008,(0,h-.018,0),(.97,.97,.97),r=.002,seg=.2);B(m,'brass',.05,.022,.002,(0,h*.42,d/2+.001),r=.0006);return m
def cards():
    m=M()
    for i in range(3):B(m,'card',.07,.018,.1,(-.08+i*.08,.009,0),[(.75,.2,.2),(.16,.27,.45),(.9,.88,.82)][i],r=.002)
    return m
