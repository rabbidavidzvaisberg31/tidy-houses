"""Winding stairs. A flight is dict(a, b, cx, cz, r0, r1, a0, sw, s, n, mt, frame, ...): rooms below and above, the pole's place, the inner and outer
radius of the treads, the angle where it starts and how far it turns (degrees, measured from +x towards +z), s which way round it climbs, n treads.
What is left of the circle past the last tread is a landing, level with the floor above."""
import numpy as np,make as K,vic
from math import pi,cos,sin,radians
def plan(a,b,cx,cz,r1,a0,s=1,sw=300.,n=14,r0=.045,**k):
    a0=radians(a0);sw=radians(sw);e=r1+.03;return dict(a=a,b=b,cx=cx,cz=cz,r0=r0,r1=r1,a0=a0,sw=sw,s=s,n=n,ax=2,x0=cx-e,x1=cx+e,z0=cz-e,z1=cz+e,well=[cx-e,cx+e,cz-e,cz+e],**k)
def void(a,b,cx,cz,r,**k):   # a round opening with a railing and no stairs: r0 lies beyond r1, so nobody finds a step there
    return dict(a=a,b=b,cx=cx,cz=cz,r0=99.,r1=r-.03,a0=0.,sw=2*pi,s=1,n=0,ax=2,x0=cx-r,x1=cx+r,z0=cz-r,z1=cz+r,well=[cx-r,cx+r,cz-r,cz+r],void=1,**k)
def round_rail(b,fr,cx,cz,R,yb,k=None):   # a railing all the way round
    k=k or round(2*pi*R/.115)
    for i in range(k):c=2*pi*i/k;e=i%8==0;vic.bx(b,fr,.030 if e else .013,.96,.030 if e else .013,(cx+R*cos(c),yb+.48,cz+R*sin(c)),ry=-c)
    for y,r in((.97,.026),(.10,.010)):tube(b,fr,[(cx+R*cos(c),yb+y,cz+R*sin(c)) for c in np.linspace(0,2*pi,65)],r,8)
def shaft(g,q,y0,y1,top):   # the elevator's frame around the glass, on one floor; its doorway faces the landing
    cx,cz,r0,a0,sw,s=(q[k] for k in('cx','cz','r0','a0','sw','s'));m=g(q['b'],'steel');R=r0-.02;am=a0+s*(sw+2*pi)/2;hw=.44/R;at=lambda a,y:(cx+R*cos(a),y,cz+R*sin(a))
    for y,h in((y0+.03,.06),(y1-.05,.10)):
        for i in range(36):
            u=2*pi*i/36;v=2*pi*(i+1)/36;mid=(u+v)/2
            if y<y0+.1 and abs((mid-am+pi)%(2*pi)-pi)<hw:continue
            wedge(m,'steel',cx,cz,R-.03,R+.02,u,v,y-h/2,y+h/2,1)
    n=9
    for i in range(n+1):c=am+hw+(2*pi-2*hw)*i/n;vic.bx(m,'steel',.045,y1-y0,.05,at(c,(y0+y1)/2),ry=-c)
    for i in range(12):u=am-hw+2*hw*i/12;wedge(m,'steel',cx,cz,R-.03,R+.03,u,u+2*hw/12,y0+2.10,y0+2.20,1)   # over the doorway
    c=am+hw+.10;p=at(c,y0+1.08);o=(cx+(R+.03)*cos(c),y0+1.08,cz+(R+.03)*sin(c));vic.bx(g(q['b'],'black'),'black',.02,.20,.09,o,ry=-c);b=g(q['b'],'brass');vic_ball(b,'brass',(cx+(R+.045)*cos(c),y0+1.12,cz+(R+.045)*sin(c)),.016);vic_ball(b,'brass',(cx+(R+.045)*cos(c),y0+1.05,cz+(R+.045)*sin(c)),.016)
def wedge(m,mat,cx,cz,r0,r1,a,b,y0,y1,k=4):   # a slice of a ring, from height y0 to y1
    a,b=min(a,b),max(a,b);t=np.linspace(a,b,k+1);p=lambda r,y:np.stack([cx+r*np.cos(t),np.full(k+1,y),cz+r*np.sin(t)],1);P=[];N=[];F=[]
    def strip(A,B,n):
        i=len(P);P.extend(A);P.extend(B);N.extend(n);N.extend(n);w=len(A);g=np.cross(A[1]-A[0],B[0]-A[0]);f=g@np.asarray(n[0])>0
        for j in range(w-1):q=[[i+j,i+j+1,i+w+j+1],[i+j,i+w+j+1,i+w+j]];F.extend(q if f else [c[::-1] for c in q])
    U=[(0,1.,0)]*(k+1);D=[(0,-1.,0)]*(k+1);O=np.stack([np.cos(t),0*t,np.sin(t)],1);strip(p(r0,y1),p(r1,y1),U);strip(p(r0,y0),p(r1,y0),D);strip(p(r1,y0),p(r1,y1),O)
    if r0>.08:strip(p(r0,y0),p(r0,y1),-O)
    for q,sg in((0,-1),(-1,1)):c=t[q];nn=np.array([-sin(c),0,cos(c)])*sg;A=np.array([p(r0,y0)[q],p(r1,y0)[q]]);B=np.array([p(r0,y1)[q],p(r1,y1)[q]]);strip(A,B,[nn,nn])
    m.add(mat,np.array(P),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
def tube(m,mat,P,r,n=7):P=np.asarray(P,float);K.tube(m,mat,P,r,n)
_BL=[(0,0),(.038,0),(.038,.05),(.020,.075),(.022,.13),(.044,.30),(.045,.38),(.028,.56),(.020,.80),(.036,.88),(.036,.94),(0,.94)]
def baluster(m,mat,p,h,k=1.):P,F,U=K.lathe([(r*k,y*h/.94) for r,y in _BL],8);m.add(mat,P+np.array(p),F,U)
def band(m,mat,cx,cz,r0,r1,u,lo,hi):   # a curved wall between two heights that change along the way: u angles, lo and hi one height each
    u,lo,hi=(np.asarray(v,float) for v in(u,lo,hi));n=len(u);e=lambda r,y:np.stack([cx+r*np.cos(u),y,cz+r*np.sin(u)],1);O=np.stack([np.cos(u),0*u,np.sin(u)],1);P=[];N=[];F=[]
    def strip(A,B,nn):
        i=len(P);P.extend(A);P.extend(B);N.extend(nn);N.extend(nn);f=np.cross(A[1]-A[0],B[0]-A[0])@nn[0]>0
        for j in range(n-1):q=[[i+j,i+j+1,i+n+j+1],[i+j,i+n+j+1,i+n+j]];F.extend(q if f else [c[::-1] for c in q])
    def flat(y,r,up):
        d=np.gradient(y,u)[:,None]/r;t=np.stack([-np.sin(u),0*u,np.cos(u)],1);nn=np.array([0,1.,0])-d*t;return nn/np.linalg.norm(nn,axis=1,keepdims=True)*up
    strip(e(r1,lo),e(r1,hi),O);strip(e(r0,lo),e(r0,hi),-O);strip(e(r0,hi),e(r1,hi),flat(hi,r1,1));strip(e(r0,lo),e(r1,lo),flat(lo,r1,-1))
    for k,s in((0,-1),(n-1,1)):
        s*=np.sign(u[-1]-u[0]);nn=np.array([-np.sin(u[k]),0,np.cos(u[k])])*s;A=[e(r0,lo)[k],e(r1,lo)[k],e(r1,hi)[k],e(r0,hi)[k]];i=len(P);P.extend(A);N.extend([nn]*4);f=np.cross(A[1]-A[0],A[2]-A[0])@nn>0;F.extend([[i,i+1,i+2],[i,i+2,i+3]] if f else [[i,i+2,i+1],[i,i+3,i+2]])
    m.add(mat,np.array(P),np.array(F),np.zeros((len(P),2)),N=np.array(N))
def ribbon(g,q,ya,yb,hi,on):   # a stair cast in one piece: a curved white parapet on its outer side, a smooth underside, wooden treads round a slim post
    cx,cz,r0,r1,a0,sw,s,n=(q[k] for k in('cx','cz','r0','r1','a0','sw','s','n'));fr,mt,hr=q['frame'],q['mt'],q['hr'];ri=(yb-ya)/(n+1);A=lambda u:a0+s*u*sw/n;y_=lambda u:ya+ri*(u+.5);f=g(q['a'],fr);b=g(q['b'],fr);t=g(q['a'],mt);T,HR=.055,q.get('Hr',1.02);R=r1+.006;end=a0+s*2*pi
    K.cyl(f,fr,r0,yb-ya+(0 if on else 1.12),(cx,ya,cz),n=20)
    if not on:K.cyl(g(q['b'],hr),hr,r0+.012,.035,(cx,yb+1.10,cz),n=20)
    for k in range(n):y=ya+ri*(k+1);wedge(t,mt,cx,cz,r0-.005,r1,A(k)-s*.03,A(k+1),y-.035,y);wedge(f,fr,cx,cz,r0-.005,r1,A(k)+s*.012,A(k)+s*.030,y-ri-(0 if k else 0),y-.034,3)
    u=np.linspace(.0,n,n*2+1);lo=np.maximum(y_(u)-ri*.5-.17,ya);band(f,fr,cx,cz,r0,R,A(u),np.maximum(y_(u)-ri*.5-.17,ya+.001),np.maximum(y_(u)-ri*.5-.03,ya+.004))   # the smooth underside
    v=np.linspace(-.12,n,n*2+1);top=np.minimum(y_(v)+ri*.5+HR,9e9);band(f,fr,cx,cz,R,R+T,A(v),np.maximum(y_(v)-ri*.5-.17,ya),top)
    w=np.linspace(-.20,n+.02,n*2+3);band(g(q['a'],hr),hr,cx,cz,R-.018,R+T+.018,A(w),y_(w)+ri*.5+HR,y_(w)+ri*.5+HR+.035)
    wedge(g(q['b'],mt),mt,cx,cz,r0-.005,r1+.032,A(n)-s*.03,end,yb-.05,yb-.001,8);wedge(f,fr,cx,cz,r0-.005,r1+.03,A(n)-s*.01,end,yb-.17,yb-.051,8)
    if not on:   # nothing goes on up from here: a low wall straight across the end of the landing
        c=end-s*.022;d=np.array([cos(c),0,sin(c)]);L=R+T-r0;p=np.array([cx,yb+.55,cz])+d*(r0+L/2);vic.bx(b,fr,L,1.10,T,tuple(p),ry=-c,r=.004,seg=.5);p[1]=yb+1.118;vic.bx(g(q['b'],hr),hr,L,.035,T+.036,tuple(p),ry=-c,r=.004,seg=.5)
    c=np.linspace(a0+s*.0,a0+s*(sw-.0),46);band(b,fr,cx,cz,R+.028,R+.028+T,c,0*c+yb-.02,0*c+yb+1.10);band(g(q['b'],hr),hr,cx,cz,R+.010,R+.046+T,c,0*c+yb+1.10,0*c+yb+1.135)
    ring(g((q['a'],4),'white'),'white',cx,cz,r1+.03,hi-.003,yb-.004)
def draw(g,q,ya,yb,hi,on=False):   # g(room, material); hi: the ceiling below; on: another flight goes on up from this landing
    if q.get('void'):round_rail(g(q['b'],q['frame']),q['frame'],q['cx'],q['cz'],q['r1']+.09,yb);ring(g((q['a'],4),'white'),'white',q['cx'],q['cz'],q['r1']+.03,hi-.003,yb-.004);return
    if q.get('rib'):return ribbon(g,q,ya,yb,hi,on)
    cx,cz,r0,r1,a0,sw,s,n=(q[k] for k in('cx','cz','r0','r1','a0','sw','s','n'));LF=q.get('lift');fr=q.get('frame','black');mt=q.get('mt','oak');ri=(yb-ya)/(n+1);da=sw/n;A=lambda k:a0+s*k*da;at=lambda r,a,y:(cx+r*cos(a),y,cz+r*sin(a))
    f=g(q['a'],fr);t=g(q['a'],mt);b=g(q['b'],fr);end=a0+s*2*pi
    DB=q.get('dbl')   # one of two flights that wind round each other: 1 also draws what they share
    EY=q.get('eye')   # a wide open middle with a rail of its own, instead of a pole
    if DB or EY:pass
    elif not LF:K.cyl(f,fr,r0,yb-ya+(0 if on else 1.02),(cx,ya,cz),n=16);on or vic_ball(b,fr,(cx,yb+1.04,cz))
    else:
        shaft(g,q,yb,q['top'],0)
        if q['low']:shaft(g,dict(q,b=q['a']),ya,yb,0)
    BA=q.get('bal')
    for k in range(n):
        y=ya+ri*(k+1);wedge(t,mt,cx,cz,r0-.005,r1,A(k)-s*.035,A(k+1),y-(.115 if BA and '#' in mt else .034),y);c=A(k)+s*.05   # a tread, and the bracket under its front edge
        LF or DB or EY or K.cyl(f,fr,r0+.012,.05,(cx,y-.084,cz),n=14);vic.bx(f,fr,r1-r0-.02,.030,.020,at((r0+r1)/2,c,y-.049),ry=-c)
    wedge(g(q['b'],mt),mt,cx,cz,r0-.005,r1+.032,A(n)-s*.035,end,yb-.05,yb-.001,8);rm,rl=((r0+r1)/2,r1-r0-.02) if LF or DB or EY else (r1/2,r1);vic.bx(f,fr,rl,.045,.025,at(rm,A(n)+s*.03,yb-.073),ry=-A(n)-s*.03);vic.bx(f,fr,rl,.045,.025,at(rm,end-s*.03,yb-.073),ry=-end+s*.03)
    # spindles, two to a tread, under a rail that winds along
    H=.90;BA=q.get('bal');R=r1-.028;y_=lambda u:ya+ri*(u+.5)   # u: treads from the start; the slope of the rail
    top=n+.02
    for k in range(n):
        for d in(.22,.72):
            u=k+d;y=ya+ri*(k+1)
            if BA:baluster(f,fr,at(R-.02,A(u),y),y_(u)+H+ri*.5-y-.02)
            else:vic.bx(f,fr,.013,y_(u)+H+ri*.5-y,.013,at(R,A(u),(y+y_(u)+H+ri*.5)/2),ry=-A(u))
    U=np.linspace(.1,n,max(12,int(n*2.2)));hr=q.get('hr',fr);tube(g(q['a'],hr),hr,[at(R,A(u),y_(u)+H+ri*.5) for u in U],.046 if BA else .019,8);BA or tube(f,fr,[at(R,A(u),y_(u)+ri*.5+.45) for u in U],.008,6)
    for u,room in((.1,'a'),(n,'b')):
        m=g(q[room],fr);y=ya if room=='a' else yb;h=y_(u)+H+ri*.5-y;p=at(R,A(u),y);K.cyl(m,fr,.055 if BA else .022,h+.06 if BA else h+.03,p,n=12);vic_ball(m,fr,(p[0],y+h+(.13 if BA else .055),p[2]),.08 if BA else .032)
    if EY:   # the same rail along the inner side, and round the inner edge of the landing
        Q=r0+.045;m=g(q['a'],hr);tube(m,hr,[at(Q,A(u),y_(u)+H+ri*.5) for u in U],.046 if BA else .019,8);BA or tube(f,fr,[at(Q,A(u),y_(u)+ri*.5+.45) for u in U],.008,6)
        for k in range(n):y=ya+ri*(k+1);u=k+.5;h=y_(u)+H+ri*.5-y-.02;baluster(f,fr,at(Q,A(u),y),h) if BA else vic.bx(f,fr,.013,h,.013,at(Q,A(u),y+h/2),ry=-A(u))
        c0,c1=A(n),end-s*.02;k=max(2,round(abs(c1-c0)*Q/(.16 if BA else .11)))
        for i in range(k+1):c=c0+(c1-c0)*i/k;baluster(b,fr,at(Q,c,yb),.93) if BA else vic.bx(b,fr,.013,.96,.013,at(Q,c,yb+.48),ry=-c)
        for y,r in(((.95,.050),(.02,.055)) if BA else((.94,.020),(.10,.010))):tube(b,fr,[at(Q,c,yb+y) for c in np.linspace(c0,c1,14)],r,8)
        p=at(Q,A(.1),ya);K.cyl(f,fr,.055 if BA else .022,H+ri+.02,p,n=12);vic_ball(f,fr,(p[0],ya+H+ri+.08,p[2]),.08 if BA else .032)
    # round the opening upstairs, but for where you step off
    if not on and yb-ya>1:   # nothing goes on up from here: a rail straight across the end of the landing
        c=end-s*.02;ra=r0+(.06 if DB or EY else .02);n2=max(2,round((r1-ra)/(.20 if BA else .115)))
        for i in range(n2):
            r=ra+(r1-ra)*(i+.5)/n2
            if BA:baluster(b,fr,at(r,c,yb),.93)
            else:vic.bx(b,fr,.013,.96,.013,at(r,c,yb+.48),ry=-c)
        for y,r in(((.95,.050),(.02,.055)) if BA else((.94,.020),(.10,.010))):tube(b,fr,[at(ra,c,yb+y),at((ra+r1)/2,c,yb+y),at(r1+.06,c,yb+y)],r,8)
    if DB==2:return
    R=r1+.075;w=[(a0+s*.03,a0+s*(sw-.02))]   # the landing's share of the circle
    if DB:lan=2*pi-sw;w=[(a0+s*.03,a0+s*(pi-lan-.02)),(a0+s*(pi+.03),a0+s*(sw-.02))]
    for w0,w1 in w:
        k=max(3,round(abs(w1-w0)*R/(.20 if BA else .115)))
        for i in range(k+1):
            c=w0+(w1-w0)*i/k;e=i in(0,k)
            if BA:K.cyl(b,fr,.055,1.0,at(R,c,yb),n=12) if e else baluster(b,fr,at(R,c,yb),.93)
            else:vic.bx(b,fr,.030 if e else .013,.96,.030 if e else .013,at(R,c,yb+.48),ry=-c)
            if e:vic_ball(b,fr,at(R,c,yb+(1.07 if BA else .985)),.08 if BA else .032)
        for y,r in(((.95,.050),(.02,.055)) if BA else((.94,.020),(.10,.010))):tube(b,fr,[at(R,c,yb+y) for c in np.linspace(w0,w1,40)],r,8)
    ring(g((q['a'],4),'white'),'white',cx,cz,r1+.03,hi-.003,yb-.004)   # the edge of the floor
def ring(m,mat,cx,cz,r,y0,y1,n=48):   # a round well seen from inside
    t=np.linspace(0,2*pi,n+1);c,s=np.cos(t),np.sin(t);P=np.r_[np.stack([cx+r*c,0*t+y0,cz+r*s],1),np.stack([cx+r*c,0*t+y1,cz+r*s],1)];N=np.tile(np.stack([-c,0*t,-s],1),(2,1));i=np.arange(n)[:,None];F=np.r_[i+[0,1,n+2],i+[0,n+2,n+1]];k=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])@N[0]
    m.add(mat,P,F if k>0 else F[:,::-1],np.zeros((len(P),2)),N=N)
def vic_ball(m,mat,c,r=.045):P,F,U=K.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],12);m.add(mat,P+np.array(c),F,U)
