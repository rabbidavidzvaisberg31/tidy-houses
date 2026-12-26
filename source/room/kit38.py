"""Made for the Moroccan courtyard house of the 1880s (runs in kit2's namespace, after kit37): cedar cut with stars, painted panels, pierced brass and colored glass, tile mosaic, leather, glazed clay. All our own drawing, no writing and nothing religious."""
CD8=(.46,.265,.14);CL8=(.62,.40,.23);PL8=(.90,.86,.78);BG8=(.80,.58,.26);TE8=(.10,.36,.33);IN8=(.13,.23,.43);SA8=(.82,.52,.16);RU8=(.56,.19,.13);WH8=(.90,.87,.79);CY8=(.72,.40,.25);BK8=(.07,.065,.06);SI8=(.80,.80,.79)
WC8=['#ffffff','#7d5a44','#3a2a24','#d8b48a','#6f9a8c'];TX8=['#b5523a','#2f5d5a','#c8893a','#2f4570','#7a2f4a','#e2d4b6','#6a7a4a'];TL8=['#ffffff','#9fc6d6','#e6c28a','#c9a3a0'];LE8=['#b5673a','#7d3a2a','#d8b27a','#f0e8d8','#3a3a3c','#2f6b6a','#c9524a']
bx8=bx4;C8=(TE8,IN8,SA8,RU8,WH8)
def sp8(r,k=.64,n=8,a0=0):return [(r*(1 if i%2==0 else k)*np.cos(a0+i*pi/n),r*(1 if i%2==0 else k)*np.sin(a0+i*pi/n)) for i in range(2*n)]
def fan8(m,mat,c,P,C,ax='z'):   # a flat star or shape about a middle; ax: the way it faces
    x,y,z=c;P=np.asarray(P,float);k=len(P);V=np.zeros((k+1,3));V[1:,0]=P[:,0];V[1:,1 if ax=='z' else 2]=P[:,1];F=np.array([[0,i+1,(i+1)%k+1] for i in range(k)]);F=F if ax=='z' else F[:,::-1];m.add(mat,V+[x,y,z],F,V[:,:2] if ax=='z' else V[:,[0,2]],C,np.tile((0,0,1.) if ax=='z' else (0,1.,0),(k+1,1)))
def st8(m,x,y,z,r,C,mat='gloss',k=.64,n=8,ax='z',a0=0):fan8(m,mat,(x,y,z),sp8(r,k,n,a0),C,ax)
def ro8(m,x,y,z,r,a=TE8,b=SA8,c=WH8,mat='gloss',ax='z'):   # a painted star in three colors
    d=(0,0,.0009) if ax=='z' else (0,.0009,0)
    for i,(q,C,k) in enumerate(((1,a,.70),(.70,c,.60),(.42,b,.60))):st8(m,x+d[0]*i,y+d[1]*i,z+d[2]*i,r*q,C,mat,k,8,ax)
def hs8(w,h,n=14,k=1.06):   # the outline of a horseshoe arch, its foot at 0
    r=w/2*k;yc=h-r;a0=np.arccos(min(1,(w/2)/r));t=np.linspace(-a0,pi+a0,n);return [(-w/2,0),(w/2,0)]+[(r*np.cos(a),yc+r*np.sin(a)) for a in t]
def ar8(m,mat,w,h,x,y,z,C,t=.004):upr(m,mat,np.array([(x+a,y+b) for a,b in hs8(w,h)]),z-t/2,t,C,.0)
def al8(m,mat,w,h,x,y,z,C,r=.006,q=6):p=hs8(w,h,18);T(m,mat,[(x+a,y+b,z) for a,b in [p[1]]+p[2:]+[p[0]]],r,q,C)
def bn8(m,w,x,y,z,s=.05,a=TE8,b=SA8,mat='gloss'):   # a painted band of small stars between two lines
    n=max(1,round(w/(s*1.25)));pbx(m,mat,w,s*1.1,.0012,(x,y,z),IN8);[pbx(m,mat,w,s*.10,.0016,(x,y+q*s*.60,z),SA8) for q in(-1,1)];[(st8(m,x-w/2+w*(i+.5)/n,y,z+.0012,s*.46,(WH8,b)[i%2],mat),st8(m,x-w/2+w*(i+.5)/n,y,z+.0020,s*.22,a if i%2 else RU8,mat)) for i in range(n)]
def la8(m,w,h,x,y,z,C=CD8,s=.055,t=.016,mat='walnut'):   # turned screen work: a fine grid with a bead at each crossing; y is the foot
    n=max(2,round(w/s));k=max(2,round(h/s));[pbx(m,mat,.007,h,t*.6,(x-w/2+w*i/n,y+h/2,z),C) for i in range(n+1)];[pbx(m,mat,w,.007,t*.6,(x,y+h*j/k,z),C) for j in range(k+1)]
    for i in range(n+1):
        for j in range(k+1):S(m,mat,s*.24,(x-w/2+w*i/n,y+h*j/k,z),C,n=5)
def pn8(m,w,h,x,y,z,C=CD8,mat='walnut',star=True,kn=0):   # a door or drawer: frame, arched painted panel; y is the foot
    bx8(m,mat,w-.006,h-.006,.020,x,y+.003,z,C);i=min(.045,w*.13,h*.16)
    if h>w*.95:
        ar8(m,'gloss',w-2*i,h-2*i,x,y+i,z+.0120,TE8);al8(m,'gloss',w-2*i,h-2*i,x,y+i,z+.013,SA8,.0035,5);r=min(w*.24,h*.18);star and ro8(m,x,y+h*.52,z+.0146,r,IN8,RU8);star and h>w*1.6 and [ro8(m,x,y+h*q,z+.0146,r*.55,RU8,IN8,SA8) for q in(.24,.78)]
    else:bn8(m,w-2*i,x,y+h/2,z+.0110,min(h*.40,.07))
    if kn:kx=x+kn*(w/2-i*.45);cy(m,'brass',.018,.004,(kx,y+h*.5,z+.012),BG8,rx=pi/2,n=16);ring(m,'brass',.018,.0028,(kx,y+h*.5-.018,z+.018),BG8,n=16,q=5,rx=pi/2)
    elif h<=w*1.15:S(m,'brass',.011,(x,y+h/2,z+.022),BG8,n=10)
def lg8(m,x,z,h,r=.026,y=0,C=CD8,mat='walnut'):L(m,mat,[(0,0),(r*.8,0),(r*.9,.05*h),(r*.55,.12*h),(r*.75,.30*h),(r*1.05,.52*h),(r*.70,.72*h),(r*.55,.78*h),(r*1.0,.86*h),(r*1.0,h),(0,h)],(x,y,z),C,n=12)
def tray8(m,R,y,C=BG8,mat='brass'):   # a beaten brass tray, stars and rings cut in
    L(m,mat,[(0,0),(R-.012,0),(R,.022),(R+.006,.026),(R,.029),(R-.018,.008),(0,.008)],(0,y,0),C,n=48);D_=tuple(c*.55 for c in C);[ring(m,mat,R*q,.0016,(0,y+.0088,0),D_,n=44,q=4) for q in(.90,.62,.30)];[st8(m,R*.76*np.cos(a),y+.0092,R*.76*np.sin(a),R*.085,D_,mat,.5,8,'y') for a in np.arange(12)*pi/6];st8(m,0,y+.0092,0,R*.24,D_,mat,.55,12,'y');st8(m,0,y+.0100,0,R*.13,C,mat,.5,8,'y')
# ---------- seats
def riban(n=3,back=True):   # long low banquette, thick mattress, a row of cushions
    w=.74*n;d=.78;m=M();bx8(m,'walnut',w,.05,d,0,.0,0,CD8);bx8(m,'walnut',w,.16,d,0,.05,0,CD8);k=max(2,round(w/.24));[ar8(m,'gloss',w/k*.62,.115,-w/2+w*(i+.5)/k,.070,d/2+.002,(TE8,IN8)[i%2]) for i in range(k)];bx8(m,'walnut',w+.02,.022,d+.02,0,.205,0,CD8);cush(m,w-.01,.20,d-.02,(0,.325,0),'linen',puff=.025)
    for i in range(n):
        x=-w/2+w*(i+.5)/n;cush(m,.70,.42,.17,(x,.62,-d/2+.11),'linen',C=(.93,.90,.84) if i%2 else (1,1,1),puff=.055,rx=-.16);o=M();ro8(o,0,0,0,.13,SA8,RU8,WH8,'cotton');m.merge(o,(x,.625,-d/2+.232),rx=-.16)
    for s in(-1,1):o=M();cush(o,.42,.40,.14,(0,0,0),'linen',C=(.80,.62,.42),puff=.055);m.merge(o,(s*(w/2-.17),.60,.06),ry=-s*1.15,rx=-.12)
    return m
def ricor():   # the corner piece for two banquettes
    m=M();w=.78;bx8(m,'walnut',w,.21,w,0,0,0,CD8);bx8(m,'walnut',w+.02,.022,w+.02,0,.205,0,CD8);cush(m,w-.02,.20,w-.02,(0,.325,0),'linen',puff=.025);cush(m,.72,.42,.17,(0,.62,-w/2+.11),'linen',puff=.055,rx=-.16);o=M();cush(o,.55,.42,.17,(0,0,0),'linen',puff=.055,rx=-.16);m.merge(o,(-w/2+.11,.62,.10),ry=pi/2);return m
def riarm():   # carved armchair, a pierced arch in the back
    m=M();w,d=.66,.62;[lg8(m,s*(w/2-.04),z,.38,.030) for s in(-1,1) for z in(d/2-.04,-d/2+.05)];bx8(m,'walnut',w,.075,d,0,.33,0,CD8);bn8(m,w-.06,0,.368,d/2+.0008,.045);cush(m,w-.08,.12,d-.08,(0,.45,.01),'linen',puff=.035)
    for s in(-1,1):bx8(m,'walnut',.045,1.02,.045,s*(w/2-.024),.38,-d/2+.035,CD8);S(m,'walnut',.030,(s*(w/2-.024),1.425,-d/2+.035),CD8,n=12);bx8(m,'walnut',.055,.030,d-.02,s*(w/2-.026),.66,.005,CD8,r=.01);la8(m,.001,.001,9,9,9) if 0 else None;[bx8(m,'walnut',.016,.27,.016,s*(w/2-.026),.395,z,CD8) for z in np.linspace(-d/2+.12,d/2-.12,6)];lg8(m,s*(w/2-.03),d/2-.05,.28,.022,.395)
    z=-d/2+.035;bx8(m,'walnut',w-.09,.09,.032,0,1.30,z,CD8);bn8(m,w-.12,0,1.345,z+.0172,.052);bx8(m,'walnut',w-.09,.05,.030,0,.52,z,CD8);la8(m,w-.10,.20,0,1.10,z,CL8,.050);ar8(m,'linen',w-.12,.52,0,.565,z+.002,(1,1,1),.030);al8(m,'walnut',w-.12,.53,0,.56,z+.018,CD8,.012,7);return m
def richa():   # dining chair with a star in the back
    m=M();w,d=.46,.45;[lg8(m,s*(w/2-.03),d/2-.03,.43,.022) for s in(-1,1)];[T(m,'walnut',[(s*(w/2-.03),0,-d/2-.01),(s*(w/2-.03),.44,-d/2+.03),(s*(w/2-.03),.98,-d/2-.03)],.018,8,CD8,k=4) for s in(-1,1)];bx8(m,'walnut',w,.05,d,0,.42,0,CD8);cush(m,w-.04,.05,d-.05,(0,.490,.01),'linen',puff=.018)
    o=M();bx8(o,'walnut',w-.07,.055,.024,0,.47,0,CD8);bx8(o,'walnut',w-.07,.040,.022,0,.14,0,CD8);la8(o,w-.12,.29,0,.18,0,CL8,.048,.014);[st8(o,0,.325,s*.012,.095,TE8,a0=0) if s>0 else None for s in(1,)];ro8(o,0,.325,.0130,.10);m.merge(o,(0,.44,-d/2+.025),rx=-.10);[bx8(m,'walnut',w-.08,.020,.020,0,y,d/2-.03,CD8) for y in(.16,)];return m
def ripuf(k=0):   # stitched leather pouf
    m=M();R,h=(.29,.32) if not k else (.24,.26);L(m,'leather',[(0,.0),(R*.72,.0),(R*.95,h*.18),(R,h*.5),(R*.93,h*.82),(R*.66,h),(0,h*1.03)],(0,0,0),(1,1,1),n=48,sm=2);n=12
    for i in range(n):
        a=i*2*pi/n;T(m,'cord',[(R*q*np.cos(a),y,R*q*np.sin(a)) for q,y in((.70,h*.012+.001),(.960,h*.20),(1.008,h*.5),(.942,h*.82),(.67,h*1.012))],.0028,5,(.92,.84,.66),k=5)
    for q,y in((.67,h*1.010),(.36,h*1.026)):ring(m,'cord',R*q,.003,(0,y,0),(.92,.84,.66),n=44,q=5)
    for i in range(n):a=(i+.5)*2*pi/n;st8(m,R*.51*np.cos(a),h*1.030,R*.51*np.sin(a),R*.10,(.92,.84,.66),'cord',.45,8,'y')
    st8(m,0,h*1.036,0,R*.32,(.92,.84,.66),'cord',.45,12,'y');st8(m,0,h*1.039,0,R*.17,(.55,.36,.24),'leather',.5,8,'y');return m
def ristl():   # eight-sided stool with inlay of light wood and shell
    m=M();h=.46;R=.21;a=np.arange(8)*pi/4+pi/8;P=lambda r:np.array([(r*np.cos(t),r*np.sin(t)) for t in a]);slab(m,'walnut',P(R+.02),h-.026,.026,CD8,.004);slab(m,'walnut',P(R-.004),h-.12,.095,CD8,.003);w=2*(R-.004)*np.sin(pi/8);ro8(m,0,h+.0006,0,R*.80,IV8,TE8,CD8,'gloss','y');[st8(m,(R*.93)*np.cos(t),h+.0008,(R*.93)*np.sin(t),.016,IV8,'gloss',.6,4,'y') for t in a]
    for i in range(8):
        t=i*pi/4;o=M();r=(R-.004)*np.cos(pi/8);[bx8(o,'walnut',.034,h-.11,.018,s*(w/2-.017),0,0,CD8) for s in(-1,1)];q=hs8(w-.05,h-.16,12);xs=np.array(q[2:]);
        for u,v in zip(xs[:-1],xs[1:]):upr(o,'walnut',np.array([v,u,(u[0],h-.10),(v[0],h-.10)]) if u[0]>v[0] else np.array([u,v,(v[0],h-.10),(u[0],h-.10)]),-.007,.014,CD8,.0) if min(u[1],v[1])>(h-.16)*.55 else None
        [st8(o,(j-1)*w*.29,h-.072,.0105,.017,IV8,'gloss',.55) for j in range(3)];[pbx(o,'gloss',.012,.012,.001,(s*(w/2-.017),y,.0096),IV8) for s in(-1,1) for y in(.05,.13,.21)];m.merge(o,(r*np.sin(t),0,r*np.cos(t)),ry=t)
    return m
IV8=(.92,.88,.78)
# ---------- tables
def ritra(k=0):   # brass tray on folding turned legs
    m=M();R,h=(.40,.46) if not k else (.29,.52);tray8(m,R,h)
    for i in range(3):a=i*pi/3;c,s=np.cos(a),np.sin(a);[T(m,'walnut',[(q*R*.72*c,0,q*R*.72*s),(q*R*.30*c,h*.33,q*R*.30*s),(-q*R*.30*c,h*.67,-q*R*.30*s),(-q*R*.72*c,h,-q*R*.72*s)],.013,8,CD8) for q in(1,-1)][:0];T(m,'walnut',[(R*.74*c,0,R*.74*s),(-R*.74*c,h,-R*.74*s)],.013,8,CD8);T(m,'walnut',[(-R*.74*c,0,-R*.74*s),(R*.74*c,h,R*.74*s)],.013,8,CD8)
    [S(m,'walnut',.022,(R*.74*np.cos(a),h*.0+.016,R*.74*np.sin(a)),CD8,n=10) for a in np.arange(6)*pi/3];S(m,'brass',.024,(0,h*.5,0),BG8,n=12);return m
def ritea():   # low tea table: painted star top, arched sides
    m=M();w,h=1.05,.40;bx8(m,'walnut',w,.030,w*.66,0,h-.030,0,CD8,r=.006);d=w*.66;pbx(m,'gloss',w-.08,.0016,d-.08,(0,h+.0004,0),IN8);pbx(m,'gloss',w-.12,.0016,d-.12,(0,h+.0012,0),TE8);ro8(m,0,h+.0022,0,.25,SA8,IN8,WH8,'gloss','y');[ro8(m,x,h+.0022,z,.075,RU8,SA8,WH8,'gloss','y') for x in(-.40,.40) for z in(-.20,.20)]
    [st8(m,x,h+.0022,z,.040,SA8,'gloss',.5,8,'y') for x,z in((-.40,0),(.40,0))]
    for s in(-1,1):
        bx8(m,'walnut',w-.06,.075,.022,0,h-.105,s*(d/2-.035),CD8);bx8(m,'walnut',.022,.075,d-.09,s*(w/2-.035),h-.105,0,CD8);o=M();bn8(o,w-.12,0,h-.068,0,.045);m.merge(o,(0,0,s*(d/2-.0235)),ry=0 if s>0 else pi);[bx8(m,'walnut',.055,h-.03,.055,s*(w/2-.045),0,z*(d/2-.045),CD8) for z in(-1,1)]
        for x in(-.24,.0,.24):pbx(m,'walnut',.022,h-.12,.018,(x,(h-.12)/2,s*(d/2-.035)),CD8) if 0 else None
    return m
def ridin(w=1.90,d=.98):   # dining table of cedar, a tile mosaic down the middle
    m=M();h=.76;bx8(m,'walnut',w,.040,d,0,h-.040,0,CD8,r=.008);pbx(m,'gloss',w-.30,.002,.36,(0,h+.0005,0),WH8);pbx(m,'gloss',w-.33,.002,.33,(0,h+.0013,0),IN8);n=9;W_=w-.36
    for i in range(n):x=-W_/2+W_*(i+.5)/n;ro8(m,x,h+.0026,0,.080,(SA8,TE8)[i%2],RU8,WH8,'gloss','y');[st8(m,x+W_/n/2*(1 if i<n-1 else 0),h+.0026,z,.030,(WH8,SA8)[i%2],'gloss',.5,8,'y') for z in(-.115,.115)]
    for s in(-1,1):bx8(m,'walnut',w-.16,.10,.024,0,h-.14,s*(d/2-.075),CD8);bx8(m,'walnut',.024,.10,d-.18,s*(w/2-.09),h-.14,0,CD8);o=M();bn8(o,w-.26,0,h-.09,0,.050);m.merge(o,(0,0,s*(d/2-.0622)),ry=0 if s>0 else pi);[lg8(m,s*(w/2-.09),z*(d/2-.075),h-.04,.045) for z in(-1,1)]
    return m
def risid(w=.46):m=M();h=.60;bx8(m,'walnut',w,.024,w,0,h-.024,0,CD8,r=.004);ro8(m,0,h+.0006,0,w*.36,TE8,RU8,WH8,'gloss','y');[lg8(m,a*(w/2-.035),b*(w/2-.035),h-.024,.020) for a in(-1,1) for b in(-1,1)];[bx8(m,'walnut',w-.07,.045,.014,0,h-.07,s*(w/2-.035),CD8) for s in(-1,1)];[bx8(m,'walnut',.014,.045,w-.07,s*(w/2-.035),h-.07,0,CD8) for s in(-1,1)];bx8(m,'walnut',w-.06,.016,w-.06,0,.16,0,CD8);return m
def rides():   # writing desk with small drawers under a pierced rail
    m=M();w,d,h=1.28,.62,.76;bx8(m,'walnut',w,.030,d,0,h-.030,0,CD8,r=.006);bx8(m,'leather',w-.20,.003,d-.24,0,h,.05,(.36,.20,.12));[pn8(m,w/3-.03,.12,x,h-.155,d/2-.040) for x in(-w/3+.01,0,w/3-.01)];bx8(m,'walnut',w-.06,.13,d-.09,0,h-.16,-.0,CD8);[lg8(m,a*(w/2-.05),b*(d/2-.05),h-.16,.030) for a in(-1,1) for b in(-1,1)]
    z=-d/2+.10;[bx8(m,'walnut',.016,.24,.18,x,h,z,CD8) for x in np.linspace(-w/2+.02,w/2-.02,6)];[bx8(m,'walnut',w-.02,.016,.19,0,h+y,z,CD8) for y in(.0,.115,.235)];[(bx8(m,'walnut',(w-.04)/5-.022,.095,.014,-w/2+.02+(w-.04)*(i+.5)/5,h+.020,z+.085,CL8),S(m,'brass',.008,(-w/2+.02+(w-.04)*(i+.5)/5,h+.067,z+.098),BG8,n=8)) for i in range(5)];la8(m,w-.06,.07,0,h+.255,z-.08,CL8,.040);return m
# ---------- cases
def riarc():   # painted armoire with pointed crest
    m=M();w,d,h=1.24,.52,1.95;bx8(m,'walnut',w,h-.18,d,0,.12,0,CD8);bx8(m,'walnut',w+.03,.05,d+.03,0,.08,0,CD8);[bx8(m,'walnut',.075,.09,.075,a*(w/2-.04),0,b*(d/2-.04),CD8) for a in(-1,1) for b in(-1,1)];[pn8(m,w/2-.03,1.38,s*w/4,.40,d/2+.002,kn=-s) for s in(-1,1)];[pn8(m,w/2-.03,.22,s*w/4,.15,d/2+.002) for s in(-1,1)];bx8(m,'walnut',w+.05,.045,d+.04,0,h-.06,.01,CD8);bn8(m,w,0,h-.10,d/2+.0008,.050) if 0 else None
    o=.0;[bx8(m,'walnut',.12,q,.03,x,h-.015,d/2-.02,CD8) for x in np.linspace(-w/2+.07,w/2-.07,7) for q in(.05,)];[bx8(m,'walnut',.07,.045,.03,x,h+.035,d/2-.02,CD8) for x in np.linspace(-w/2+.07,w/2-.07,7)];[bx8(m,'walnut',.03,.04,.03,x,h+.080,d/2-.02,CD8) for x in np.linspace(-w/2+.07,w/2-.07,7)]
    for s in(-1,1):o=M();pn8(o,d-.05,1.62,0,.15,0,star=True);m.merge(o,(s*(w/2-.006),0,0),ry=s*pi/2)
    return m
def riche():   # painted chest on low feet, rounded lid
    m=M();w,d=1.12,.50;h=.42;bx8(m,'walnut',w,h,d,0,.07,0,CD8);[bx8(m,'walnut',.10,.07,.08,a*(w/2-.06),0,b*(d/2-.05),CD8) for a in(-1,1) for b in(-1,1)];t=np.linspace(0,pi,13);Q=np.array([(d/2*np.cos(a),.17*np.sin(a)) for a in t]);o=M();upr(o,'walnut',Q,-w/2-.01,w+.02,CD8,.004);m.merge(o,(0,h+.078,0),ry=pi/2)
    [pn8(m,w/3-.03,h-.05,x,.095,d/2+.002) if 0 else (bx8(m,'walnut',w/3-.04,h-.06,.016,x,.10,d/2+.002,CD8),ar8(m,'gloss',w/3-.10,h-.12,x,.13,d/2+.0115,TE8),al8(m,'gloss',w/3-.10,h-.12,x,.13,d/2+.0125,SA8,.0035,5),ro8(m,x,.13+(h-.12)*.52,d/2+.0142,.085,IN8,RU8)) for x in(-w/3+.01,0,w/3-.01)]
    for x in(-w*.30,w*.30):T(m,'brass',[(x,h+.078+.176*np.sin(a),(d/2+.006)*np.cos(a)) for a in np.linspace(-.0,pi,13)],.007,6,BG8);[S(m,'brass',.012,(x,h+.078+.180*np.sin(a),(d/2+.010)*np.cos(a)),BG8,n=8) for a in(.4,1.0,1.57)]
    bx8(m,'brass',.09,.13,.008,0,h-.02,d/2+.018,BG8);S(m,'brass',.014,(0,h+.02,d/2+.026),BG8,n=10);return m
def ribuf():   # sideboard: three arched doors, tile top and tile back
    m=M();w,d=1.62,.48;h=.88;bx8(m,'walnut',w,h-.14,d,0,.10,0,CD8);[bx8(m,'walnut',.08,.10,.08,a*(w/2-.05),0,b*(d/2-.05),CD8) for a in(-1,1) for b in(-1,1)];[pn8(m,w/3-.02,.17,x,h-.215,d/2+.002) for x in(-w/3,0,w/3)];[pn8(m,w/3-.02,.53,x,.125,d/2+.002,kn=k) for x,k in((-w/3,1),(0,1),(w/3,-1))];bx8(m,'walnut',w+.04,.040,d+.03,0,h-.040,0,CD8,r=.005);pbx(m,'gloss',w-.02,.003,d-.03,(0,h+.001,0),WH8)
    n=12;[ro8(m,-w/2+w*(i+.5)/n,h+.0032,z,.052,(TE8,IN8)[(i+j)%2],RU8,WH8,'gloss','y') for i in range(n) for j,z in enumerate((-.13,.0,.13))];return m
def ribks():   # open bookcase with horseshoe arches
    m=M();w,d,h=1.24,.36,2.12;[bx8(m,'walnut',.032,h,d,x,0,0,CD8) for x in(-w/2+.016,0,w/2-.016)];bx8(m,'walnut',w-.03,h,.014,0,0,-d/2+.007,CL8);[bx8(m,'walnut',w-.04,.022,d-.03,0,y,0,CD8) for y in(.06,.44,.82,1.20,1.58)];bx8(m,'walnut',w+.05,.06,d+.04,0,h-.02,.01,CD8);bx8(m,'walnut',w,.06,d,0,0,0,CD8)
    for s in(-1,1):
        W=w/2-.045;x=s*w/4;q=np.array(hs8(W,.50,16)[2:])+[0,1.50];top=h-.02
        for u,v in zip(q[:-1],q[1:]):u[0]>v[0] and min(u[1],v[1])>1.66 and upr(m,'walnut',np.array([(x+v[0],v[1]),(x+u[0],u[1]),(x+u[0],top),(x+v[0],top)]),d/2-.022,.022,CD8,.0)
        [bx8(m,'walnut',.03,.42,.022,x+e*(W/2-.004),1.66,d/2-.011,CD8) for e in(-1,1)];[ro8(m,x+e*W*.38,h-.085,d/2+.0008,.045) for e in(-1,1)]
    return m
def rinst():m=M();w,d,h=.46,.38,.62;bx8(m,'walnut',w,h-.10,d,0,.07,0,CD8);[bx8(m,'walnut',.05,.07,.05,a*(w/2-.03),0,b*(d/2-.03),CD8) for a in(-1,1) for b in(-1,1)];pn8(m,w-.03,.36,0,.09,d/2+.002,kn=1) if 0 else (bx8(m,'walnut',w-.03,.36,.018,0,.085,d/2+.002,CD8),ar8(m,'gloss',w-.14,.31,0,.11,d/2+.0125,TE8),al8(m,'gloss',w-.14,.31,0,.11,d/2+.0135,SA8,.0035,5),ro8(m,0,.26,d/2+.0152,.09,IN8,RU8),S(m,'brass',.011,(w/2-.045,.27,d/2+.020),BG8,n=10));pn8(m,w-.03,.115,0,.45,d/2+.002);bx8(m,'walnut',w+.03,.026,d+.03,0,h-.026,0,CD8,r=.004);return m
def ridrs():   # chest of drawers with an arched mirror
    m=M();w,d,h=1.14,.48,.84;bx8(m,'walnut',w,h-.10,d,0,.07,0,CD8);[bx8(m,'walnut',.07,.07,.07,a*(w/2-.04),0,b*(d/2-.04),CD8) for a in(-1,1) for b in(-1,1)];[pn8(m,w/2-.02,.215,s*w/4,.09+.23*j,d/2+.002) for s in(-1,1) for j in range(3)];bx8(m,'walnut',w+.03,.028,d+.03,0,h-.028,0,CD8,r=.005);z=-d/2+.03;ar8(m,'walnut',.74,.98,0,h,z,CD8,.030);ar8(m,'gloss',.68,.92,0,h+.03,z+.0165,IN8,.002);ar8(m,'mirror',.52,.78,0,h+.07,z+.0195,(1,1,1),.004);al8(m,'brass',.52,.78,0,h+.07,z+.022,BG8,.005,6)
    q=np.array(hs8(.60,.85,24)[2:])+[0,h+.05];[ro8(m,p[0],p[1],z+.0182,.030,SA8,RU8) for p in q[1:-1:2]];return m
def riscr(n=3):   # folding screen, turned grille above painted panels
    m=M();w,h=.52,1.78
    for i in range(n):
        o=M();[bx8(o,'walnut',.040,h,.026,s*(w/2-.020),0,0,CD8) for s in(-1,1)];[bx8(o,'walnut',w-.07,.05,.024,0,y,0,CD8) for y in(.05,.62,h-.07)];la8(o,w-.09,.95,0,.70,0,CL8,.050);bx8(o,'walnut',w-.07,.53,.012,0,.095,0,CD8)
        for s in(1,-1):q=M();ar8(q,'gloss',w-.14,.46,0,.125,.0070,TE8,.002);ro8(q,0,.36,.0085,.11,IN8,RU8);o.merge(q,(0,0,0),ry=0 if s>0 else pi)
        a=.42*(1 if i%2==0 else -1);m.merge(o,((i-(n-1)/2)*w*np.cos(.42),0,0),ry=a)
    return m
def rishl():   # painted wall shelf with three arches and pegs
    m=M();w,d,h=.92,.19,.42;bx8(m,'walnut',w,.022,d,0,h-.022,0,CD8,r=.004);bx8(m,'walnut',w,h-.02,.014,0,0,-d/2+.007,CD8);[bx8(m,'walnut',.020,h-.12,d-.03,x,.10,-.01,CD8) for x in(-w/2+.01,-w/6,w/6,w/2-.01)];bx8(m,'walnut',w,.018,d-.02,0,.10,-.01,CD8);[(ar8(m,'gloss',w/3-.06,.26,x,.125,-d/2+.016,TE8,.002),ro8(m,x,.245,-d/2+.018,.055,SA8,RU8)) for x in(-w/3,0,w/3)];bn8(m,w-.03,0,.050,-d/2+.0150,.045);[(T(m,'walnut',[(x,.045,-d/2+.012),(x,.055,-d/2+.075)],.008,7,CD8),S(m,'walnut',.013,(x,.056,-d/2+.080),CD8,n=8)) for x in(-.34,-.115,.115,.34)];return m
# ---------- beds
def ribed(w=1.60):   # an arched painted headboard, striped blanket
    m=M();l=2.02;hb=M();ar8(hb,'walnut',w+.10,1.62,0,0,0,CD8,.045);ar8(hb,'gloss',w-.08,1.50,0,.03,.0235,IN8,.002);ar8(hb,'gloss',w-.28,1.36,0,.03,.0250,TE8,.002);al8(hb,'gloss',w-.28,1.36,0,.03,.0265,SA8,.006,5);q=np.array(hs8(w-.18,1.43,30)[2:]);[ro8(hb,p[0],p[1],.0262,.045,SA8,RU8) for p in q[1:-1:2] if p[1]>.62];ro8(hb,0,1.0,.0272,.24,SA8,IN8);[ro8(hb,s*w*.27,.92,.0272,.09,RU8,SA8) for s in(-1,1)] if w>1.2 else None;m.merge(hb,(0,0,-l/2-.02))
    bx8(m,'walnut',w,.12,l,0,.18,0,CD8);[lg8(m,s*(w/2-.06),z*(l/2-.06),.18,.04) for s in(-1,1) for z in(-1,1)];[(lambda o:(bn8(o,l-.10,0,0,0,.06),m.merge(o,(s*(w/2+.0008),.24,0),ry=s*pi/2)))(M()) for s in(-1,1)];o=M();bn8(o,w-.10,0,0,0,.06);m.merge(o,(0,.24,l/2+.0008))
    cush(m,w-.04,.20,l-.05,(0,.395,0),'cotton',C=(.95,.93,.88),puff=.02);cush(m,w+.03,.09,l*.66,(0,.475,l*.155),'linen',puff=.018);[cush(m,.66 if w>1.2 else .62,.14,.42,(x,.565,-l/2+.27),'cotton',C=(.96,.94,.90),puff=.05,rx=-.20) for x in((-.38,.38) if w>1.2 else (0,))]
    for i,(z,C) in enumerate(((.50,SA8),(.56,WH8),(.62,RU8),(.70,WH8),(.76,SA8))):cush(m,w+.045,.012,.045,(0,.532,z),'cotton',C=C,puff=.004)
    [cush(m,.40,.12,.26,(x,.625,-l/2+.52),'linen',C=(.80,.60,.40),puff=.04,rx=-.35) for x in((-.24,.24) if w>1.2 else (0,))];return m
def riday():   # daybed in an alcove frame with curtains
    m=M();w,d,h=2.05,.98,2.06;[bx8(m,'walnut',.07,h,.07,a*(w/2-.035),0,b*(d/2-.035),CD8) for a in(-1,1) for b in(-1,1)];bx8(m,'walnut',w,.16,d,0,.16,0,CD8);[bx8(m,'walnut',w,.14,.04,0,h-.14,s*(d/2-.03),CD8) for s in(-1,1)];[bx8(m,'walnut',.04,.14,d-.08,s*(w/2-.03),h-.14,0,CD8) for s in(-1,1)];bn8(m,w-.10,0,h-.07,d/2-.0092,.075);cush(m,w-.14,.19,d-.08,(0,.41,0),'linen',puff=.025);la8(m,w-.15,.55,0,.42,-d/2+.035,CL8,.060)
    W=w-.15;yb=h-.14
    q=np.array(hs8(W,.80,26)[2:])+[0,yb-.82]
    for u,v in zip(q[:-1],q[1:]):u[0]>v[0] and min(u[1],v[1])>yb-.55 and upr(m,'walnut',np.array([(v[0],v[1]),(u[0],u[1]),(u[0],yb+.005),(v[0],yb+.005)]),d/2-.045,.030,CD8,.0)
    [cush(m,.46,.42,.15,(x,.70,-d/2+.16),'linen',C=(.84,.66,.46) if i%2 else (1,1,1),puff=.055,rx=-.18) for i,x in enumerate((-.70,-.23,.23,.70))]
    for s in(-1,1):
        n=9;P=[(s*(w/2-.10-.05*(k%2)),0,0) for k in range(n)];yy=np.linspace(.22,h-.15,8);V=[];g=.30
        for y in yy:
            t=(y-.22)/(h-.37);sp=.10+.13*abs(t-.42)**.8*2
            for k in range(n):u=k/(n-1);V.append((s*(w/2-.085-.018*(k%2)),y,d/2-.10-u*sp*1.9))
        V=np.array(V);F=np.array([f for a in range(7) for b in range(n-1) for f in([a*n+b,a*n+b+1,(a+1)*n+b+1],[a*n+b,(a+1)*n+b+1,(a+1)*n+b])]);N=smooth(V,F);[m.add('cotton',V-e*N*.002,F if e>0 else F[:,::-1],V[:,:2],(.94,.90,.82),N*e) for e in(1,-1)];T(m,'cord',[(s*(w/2-.03),.98,d/2-.08),(s*(w/2-.12),.95,d/2-.20),(s*(w/2-.03),.98,d/2-.40)],.010,6,SA8,k=5)
    return m
def ripil(k=0):   # floor cushion or throw pillow
    m=M();w=.62 if not k else .44;cush(m,w,.17 if not k else .14,w,(0,.095 if not k else .08,0),'linen',puff=.055);o=M();h=max(p[0][:,1].max() for p in m.p['linen'])-.016;ro8(o,0,h+.018,0,w*.27,SA8,RU8,WH8,'cotton','y');m.merge(o,(0,0,0));[(S(m,'cord',.016,(a*w*.47,.09,b*w*.47),SA8,n=8),T(m,'cord',[(a*w*.48,.085,b*w*.48),(a*w*.53,.03,b*w*.53)],.008,6,SA8)) for a in(-1,1) for b in(-1,1)];return m
# ---------- fire and heat
def rifir():   # plaster fireplace with a horseshoe opening and a tile surround
    m=M();w,d,h=1.36,.40,1.30;W=.66;H=.72;C=PL8;[bx8(m,'matte',(w-W)/2,h-.05,d,s*(w+W)/4,0,0,C) for s in(-1,1)];q=np.array(hs8(W,H,22,1.04)[2:])
    for u,v in zip(q[:-1],q[1:]):u[0]>v[0] and upr(m,'matte',np.array([(v[0],v[1]),(u[0],u[1]),(u[0],h-.05),(v[0],h-.05)]),-d/2+.02,d-.02,C,.0) if min(u[1],v[1])>H*.42 else None
    bx8(m,'black',W+.04,H+.02,.02,0,0,-d/2+.02,BK8);bx8(m,'matte',w+.08,.05,d+.05,0,h-.05,.0,C,r=.008);z=d/2+.0025
    for s in(-1,1):
        x=s*(w/2-.085);pbx(m,'gloss',.13,h-.12,.003,(x,(h-.12)/2+.02,z),WH8);n=8;[ro8(m,x,.02+(h-.12)*(i+.5)/n,z+.0018,.058,(TE8,IN8,RU8)[i%3],SA8) for i in range(n)]
    pbx(m,'gloss',w-.32,.15,.003,(0,h-.155,z),WH8);[ro8(m,-(w-.32)/2+(w-.32)*(i+.5)/7,h-.155,z+.0018,.064,(IN8,TE8,RU8)[i%3],SA8) for i in range(7)];al8(m,'gloss',W+.05,H+.03,0,0,d/2+.002,TE8,.016,7)
    bx8(m,'stone' if 'stone' in globals() else 'matte',W+.20,.035,.30,0,0,d/2+.13,(.62,.36,.24));[T(m,'oak',[(-.20+.03*i,.075+.05*(i>1),-.06+.07*(i%2)),(.20-.02*i,.085+.05*(i>1),-.02+.05*(i%2))],.032,9,(.36,.23,.14)) for i in range(4)];[bx8(m,'black',.015,.05,.22,x,0,-.02,BK8) for x in(-.16,.16)];flames0(m,0,.16,-.02,.24);return m
def ribra():   # a brass brazier with a pierced lid for coals
    m=M();L(m,'brass',[(0,.0),(.15,.0),(.16,.02),(.06,.06),(.05,.14),(.12,.20),(.21,.27),(.225,.30),(.20,.30),(0,.24)],(0,0,0),BG8,n=36);[S(m,'glow' if i%3==0 else 'black',.028,(.12*np.cos(i*2.4)*np.sqrt(i/16),.285,.12*np.sin(i*2.4)*np.sqrt(i/16)),(1,.40,.12) if i%3==0 else BK8,n=6) for i in range(16)];n=16
    for i in range(n):a=i*2*pi/n;T(m,'brass',[(.205*np.cos(a),.30,.205*np.sin(a)),(.19*np.cos(a+.10),.38,.19*np.sin(a+.10)),(.10*np.cos(a+.2),.47,.10*np.sin(a+.2)),(.02*np.cos(a+.2),.50,.02*np.sin(a+.2))],.005,5,BG8,k=4);T(m,'brass',[(.205*np.cos(a),.30,.205*np.sin(a)),(.19*np.cos(a-.10),.38,.19*np.sin(a-.10)),(.10*np.cos(a-.2),.47,.10*np.sin(a-.2))],.005,5,BG8,k=4)
    ring(m,'brass',.207,.007,(0,.303,0),BG8,n=36);L(m,'brass',[(0,0),(.03,0),(.012,.03),(.022,.05),(.004,.085),(0,.085)],(0,.495,0),BG8,n=14);return m
# ---------- lamps
def cg8(m,R,H,y,n=8,rows=3,C=BG8):   # a pierced brass body with colored panes: straight sides that swell in the middle
    pr=[(R*.55,0),(R,H*.32),(R,H*.68),(R*.50,H)];K=((.86,.62,.22),(.70,.22,.14),(.16,.46,.42),(.20,.32,.62),(.90,.82,.62))
    for i in range(n):
        a,b=i*2*pi/n,(i+1)*2*pi/n
        for j in range(3):
            (r0,y0),(r1,y1)=pr[j],pr[j+1];P=np.array([(r0*np.cos(b),y+y0,r0*np.sin(b)),(r0*np.cos(a),y+y0,r0*np.sin(a)),(r1*np.cos(a),y+y1,r1*np.sin(a)),(r1*np.cos(b),y+y1,r1*np.sin(b))]);nn=np.cross(P[1]-P[0],P[2]-P[0]);nn/=np.linalg.norm(nn);o=P.mean(0)-[0,y+H/2,0];nn=nn if nn@o>0 else -nn;F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(P[1]-P[0],P[2]-P[0])@nn>0 else F[:,::-1];m.add('shade',P*[1,1,1]*1.,F,np.zeros((4,2)),K[(i+j*2)%5],np.tile(nn,(4,1)));T(m,'brass',[tuple(P[1]),tuple(P[2])],.0055,5,C);T(m,'brass',[tuple(P[2]),tuple(P[3])],.0055,5,C);j==0 and T(m,'brass',[tuple(P[0]),tuple(P[1])],.0055,5,C)
            c=P.mean(0)+nn*.004;u=(P[0]-P[1])/np.linalg.norm(P[0]-P[1]);v=np.cross(nn,u);r=min(np.linalg.norm(P[0]-P[1]),np.linalg.norm(P[2]-P[3]),abs(y1-y0))*.40;Q=np.array([c]+[c+u*p+v*q for p,q in sp8(r,.55)]);k=16;Q2=np.array([c+u*p+v*q for p,q in sp8(r*.62,.55)]);V=np.r_[Q[1:],Q2];F2=np.array([f for e in range(k) for f in([e,(e+1)%k,k+(e+1)%k],[e,k+(e+1)%k,k+e])]);F2=F2 if np.cross(V[F2[0][1]]-V[F2[0][0]],V[F2[0][2]]-V[F2[0][0]])@nn>0 else F2[:,::-1];m.add('brass',V,F2,np.zeros((len(V),2)),C,np.tile(nn,(len(V),1)))
def rilan(k=0):   # hanging lantern of colored glass and brass
    m=M();R,H,D_=(.20,.46,1.10) if not k else (.13,.30,.70);y=.10;cg8(m,R,H,y);L(m,'brass',[(0,0),(.012,.0),(.03,.03),(.018,.05),(R*.55,.10),(0,.10)],(0,y-.098,0),BG8,n=20);L(m,'brass',[(R*.52,0),(R*.62,.01),(R*.45,.05),(R*.40,.09),(R*.16,.14),(.012,.17),(0,.17)],(0,y+H,0),BG8,n=24);n=int((D_-(y+H+.17))/.035)
    [ring(m,'brass',.014,.003,(0,y+H+.185+.035*i,0),BG8,n=8,rx=pi/2 if i%2 else 0,q=4) if i%2 else T(m,'brass',[(0,y+H+.165+.035*i,0),(0,y+H+.205+.035*i,0)],.0035,5,BG8) for i in range(n)];cy(m,'brass',.055,.016,(0,D_-.016,0),BG8,n=20);S(m,'glow',R*.22,(0,y+H*.5,0),(1,.80,.45),n=10);return m
def richd():   # a wide brass wheel of small lamps for the court or the salon
    m=M();D_=1.05;[T(m,'brass',[(.44*np.cos(a),.20,.44*np.sin(a)),(.03*np.cos(a),D_-.30,.03*np.sin(a))],.004,5,BG8) for a in np.arange(6)*pi/3];T(m,'brass',[(0,D_-.30,0),(0,D_-.01,0)],.006,6,BG8);cy(m,'brass',.065,.016,(0,D_-.016,0),BG8,n=22);S(m,'brass',.030,(0,D_-.30,0),BG8,n=12)
    [ring(m,'brass',.44,.008,(0,y,0),BG8,n=44,q=6) for y in(.13,.21)];n=24
    for i in range(n):a=i*2*pi/n;o=M();st8(o,0,0,0,.036,BG8,'brass',.5);st8(o,0,0,-.0,.036,BG8,'brass',.5);m.merge(o,(.441*np.cos(a),.17,.441*np.sin(a)),ry=pi/2-a);o=M();st8(o,0,0,0,.036,BG8,'brass',.5);m.merge(o,(.439*np.cos(a),.17,.439*np.sin(a)),ry=-pi/2-a)
    for i in range(12):
        a=i*pi/6;c,s=.44*np.cos(a),.44*np.sin(a);L(m,'shade',[(.0,0),(.022,.004),(.036,.030),(.034,.060),(.026,.075),(.030,.095),(.028,.095),(.024,.075),(.0,.075)],(c,.225,s),((.80,.30,.18),(.20,.50,.46),(.90,.70,.30))[i%3],n=14,fl=False);T(m,'glow',[(c,.30,s),(c,.335,s)],.006,6,(1,.80,.45))
    L(m,'brass',[(0,0),(.02,.01),(.05,.05),(.02,.08),(.012,.13),(0,.13)],(0,.0,0),BG8,n=16);[T(m,'brass',[(.43*np.cos(a),.13,.43*np.sin(a)),(.22*np.cos(a),.05,.22*np.sin(a)),(.03*np.cos(a),.05,.03*np.sin(a))],.005,6,BG8,k=4) for a in np.arange(6)*pi/3+pi/6];return m
def ricei():m=M();cy(m,'brass',.17,.012,(0,.118,0),BG8,n=32);L(m,'shade',[(0,0),(.08,.012),(.135,.055),(.150,.110),(.142,.110),(.125,.060),(.075,.020),(0,.008)],(0,0,0),(.98,.84,.56),n=28,fl=False);[T(m,'brass',[(.0,-.002,0),(.082*np.cos(a),.010,.082*np.sin(a)),(.138*np.cos(a),.054,.138*np.sin(a)),(.153*np.cos(a),.115,.153*np.sin(a))],.004,5,BG8,k=4) for a in np.arange(8)*pi/4];[ring(m,'brass',r,.004,(0,y,0),BG8,n=32,q=5) for r,y in((.083,.010),(.139,.054),(.154,.112))];S(m,'brass',.016,(0,-.008,0),BG8,n=10);return m
def risco():   # wall lantern
    m=M();bx8(m,'brass',.09,.24,.010,0,.12,.005,BG8);st8(m,0,.24,.0106,.040,(.45,.30,.12),'brass',.5);T(m,'brass',[(0,.30,.01),(0,.36,.07),(0,.34,.135),(0,.30,.135)],.007,7,BG8,k=4);o=M();cg8(o,.075,.19,0,6);L(o,'brass',[(.040,0),(.048,.008),(.020,.045),(.005,.075),(0,.075)],(0,.19,0),BG8,n=14);L(o,'brass',[(0,0),(.012,.01),(.041,.03),(0,.03)],(0,-.029,0),BG8,n=14);S(o,'glow',.020,(0,.09,0),(1,.80,.45),n=8);m.merge(o,(0,.030,.135));return m
def ritbl():   # table lamp: a pierced brass dome over a small light
    m=M();L(m,'brass',[(0,0),(.085,0),(.09,.012),(.045,.03),(.022,.06),(.018,.12),(.032,.15),(.018,.18),(0,.18)],(0,0,0),BG8,n=26);o=M();cg8(o,.125,.22,0,8);L(o,'brass',[(.062,0),(.070,.008),(.030,.04),(.006,.075),(0,.075)],(0,.22,0),BG8,n=18);S(o,'glow',.030,(0,.11,0),(1,.80,.45),n=10);m.merge(o,(0,.175,0));return m
def riflo(k=0):   # floor lantern with a ring to carry it by
    m=M();R,H=(.19,.50) if not k else (.12,.30);[S(m,'brass',R*.12,(R*.55*np.cos(a),R*.10,R*.55*np.sin(a)),BG8,n=8) for a in np.arange(4)*pi/2+pi/4];cy(m,'brass',R*.70,.016,(0,R*.18,0),BG8,n=28);cg8(m,R,H,R*.18+.012);y=R*.18+.012+H;L(m,'brass',[(R*.52,0),(R*.64,.012),(R*.42,R*.35),(R*.36,R*.50),(R*.10,R*.85),(0,R*.85)],(0,y,0),BG8,n=24);ring(m,'brass',R*.26,.005,(0,y+R*1.08,0),BG8,n=20,rx=pi/2,q=6);S(m,'glow',R*.18,(0,y-H*.5,0),(1,.78,.42),n=10);cy(m,'cotton',R*.16,H*.30,(0,R*.18+.02,0),(.94,.90,.80),n=14);return m
def ricnd():   # three tea-light glasses in brass holders
    m=M()
    for x,z,h,C in((-.09,.02,.10,(.80,.26,.16)),(.02,-.05,.14,(.18,.46,.52)),(.09,.05,.08,(.88,.62,.22))):L(m,'brass',[(0,0),(.034,0),(.036,.008),(.012,.018),(.010,h-.03),(.030,h-.008),(.032,h),(0,h)],(x,0,z),BG8,n=18);L(m,'shade',[(0,0),(.024,.002),(.036,.03),(.034,.065),(.032,.065),(.033,.03),(0,.006)],(x,h,z),C,n=18,fl=False);S(m,'glow',.010,(x,h+.035,z),(1,.80,.45),sy=1.6,n=8)
    return m
# ---------- on the walls
def rimir():   # tall arched mirror in a painted frame
    m=M();w,h=.72,1.30;ar8(m,'walnut',w,h,0,0,.015,CD8,.030);ar8(m,'gloss',w-.05,h-.05,0,.025,.0310,IN8,.002);q=np.array(hs8(w-.13,h-.13,26)[2:])+[0,.06];ar8(m,'mirror',w-.22,h-.22,0,.11,.0335,(1,1,1),.004);al8(m,'brass',w-.22,h-.22,0,.11,.036,BG8,.005,6);[ro8(m,p[0],p[1],.0324,.038,SA8,RU8) for p in q[1:-1:2]];[ro8(m,s*(w-.13)/2,y,.0324,.038,SA8,RU8) for s in(-1,1) for y in np.arange(.16,h*.55,.105)];[ro8(m,x,.068,.0324,.034,TE8,SA8) for x in(-.19,-.095,0,.095,.19)];return m
def ristm():   # star-shaped brass mirror
    m=M();P=np.array(sp8(.36,.765,8,0));upr(m,'brass',P,.0,.022,BG8,.003);upr(m,'brass',P*.90,.022,.006,tuple(c*.7 for c in BG8),.0);upr(m,'mirror',P*.68,.028,.004,(1,1,1),.0);p=[(a*.69,b*.69,.033) for a,b in P];T(m,'brass',p+[p[0]],.006,6,BG8);[st8(m,.285*np.cos(a),.285*np.sin(a),.0290,.026,(.45,.30,.12),'brass',.5) for a in np.arange(16)*pi/8+pi/16];o=M();o.merge(m,(0,.36,0));return o
def ripan(k=0):   # a framed panel of cut tile: a great star
    m=M();w=.86;[bx8(m,'walnut',w,.05,.035,0,y,.0175,CD8) for y in(0,w-.05)];[bx8(m,'walnut',.05,w-.10,.035,s*(w/2-.025),.05,.0175,CD8) for s in(-1,1)];z=.021;cy_=w/2;pbx(m,'gloss',w-.09,w-.09,.014,(0,cy_,.012),(WH8,TE8)[k]);R=(w-.12)/2;K=(TE8,SA8,IN8,RU8) if not k else (WH8,SA8,RU8,IN8);P=lambda r,a:(r*np.cos(a),r*np.sin(a))
    def poly(p,C):p=np.array(p,float);c=p.mean(0);fan8(m,'gloss',(c[0],cy_+c[1],z),p-c,C)
    for i in range(16):
        a=i*pi/8;b=pi/16;poly([P(R*.30,a),P(R*.40,a+b*.8),P(R*.56,a),P(R*.40,a-b*.8)][::1],K[i%2]);poly([P(R*.45,a+b*.55),P(R*.60,a+b*.15),P(R*.80,a+b),P(R*.60,a+2*b-b*.15),P(R*.45,a+2*b-b*.55)],K[2+i%2]);poly([P(R*.62,a-b*.1),P(R*.84,a+b*.75),P(R*.97,a),P(R*.84,a-b*.75)],K[(i+1)%2])
    ro8(m,0,cy_,z+.0004,R*.28,K[2],K[1],K[0] if k else WH8);[ro8(m,s*(R-.045),cy_+t*(R-.045),z,.050,K[3],K[1],(WH8,TE8)[k]) for s in(-1,1) for t in(-1,1)];return m
def ripla():   # five painted plates in a cluster
    m=M()
    for i,(x,y,r) in enumerate(((0,.30,.17),(-.30,.36,.12),(.30,.38,.125),(-.20,.10,.10),(.22,.10,.11))):
        a,b=((IN8,WH8),(TE8,WH8),(SA8,IN8),(RU8,WH8),(IN8,SA8))[i];o=M();L(o,'ceramic',[(0,0),(r*.55,0),(r*.62,.008),(r,.024),(r,.028),(r*.60,.014),(0,.012)],(0,0,0),(.93,.90,.82),n=40);ring(o,'ceramic',r*.95,.0045,(0,.0262,0),a,n=40,q=5);[st8(o,r*.78*np.cos(t),.0216,r*.78*np.sin(t),r*.095,a,'ceramic',.5,8,'y') for t in np.arange(12)*pi/6];ro8(o,0,.0150,0,r*.50,a,b if b!=WH8 else SA8,(.93,.90,.82),'ceramic','y');m.merge(o,(x,y+.12,.004),rx=pi/2)
    return m
def riwov():   # a woven hanging on a rod, bands of spice colors
    m=M();w,h=.92,1.30;T(m,'walnut',[(-w/2-.08,h,.02),(w/2+.08,h,.02)],.012,8,CD8);[S(m,'walnut',.020,(s*(w/2+.09),h,.02),CD8,n=10) for s in(-1,1)];y=h;B_=((RU8,.10),(WH8,.03),(SA8,.08),(TE8,.05),(WH8,.03),(RU8,.12),(SA8,.04),(IN8,.09),(WH8,.03),(SA8,.08),(TE8,.05),(WH8,.03),(RU8,.12),(SA8,.05),(IN8,.08),(WH8,.03),(RU8,.10))
    for i,(C,t) in enumerate(B_):
        pbx(m,'cotton',w,t+.0005,.010,(0,y-t/2,.022),C)
        if t>=.08:n=11;[fan8(m,'cotton',(-w/2+w*(j+.5)/n,y-t/2,.0278),[(t*.40,0),(0,t*.34),(-t*.40,0),(0,-t*.34)],WH8 if C!=SA8 else RU8) for j in range(n)]
        elif t==.05:n=23;[fan8(m,'cotton',(-w/2+w*(j+.5)/n,y-t/2,.0278),[(.017,-t*.34),(0,t*.34),(-.017,-t*.34)],SA8) for j in range(n)]
        y-=t
    [T(m,'cord',[(-w/2+.02+(w-.04)*j/30,y+.005,.022),(-w/2+.02+(w-.04)*j/30,y-.10,.024)],.005,5,WH8) for j in range(31)];o=M();o.merge(m,(0,.12,0));return o
# ---------- kitchen
def tl8(m,w,h,x,y,z,s=.10):   # a field of glazed tile, green and white by turns, a star here and there
    n,k=max(1,round(w/s)),max(1,round(h/s));pbx(m,'gloss',w,h,.004,(x,y+h/2,z),(.80,.77,.69));[pbx(m,'gloss',w/n-.004,h/k-.004,.004,(x-w/2+w*(i+.5)/n,y+h*(j+.5)/k,z+.0014),(WH8,TE8)[(i+j)%2]) for i in range(n) for j in range(k)];[st8(m,x-w/2+w*(i+.5)/n,y+h*(j+.5)/k,z+.0040,s*.34,SA8 if (i+2*j)%4 else IN8) for i in range(n) for j in range(k) if (i+j)%2==0]
def rirng():   # range built into tiled masonry, brass rail
    m=M();w,d,h=1.20,.66,.90;bx8(m,'matte',w,h-.04,d-.02,0,0,-.01,PL8);bx8(m,'matte',w+.02,.045,d+.02,0,h-.045,0,(.62,.36,.24),r=.008);tl8(m,w-.02,.12,0,.70,d/2-.018);[tl8(m,.16,.66,s*(w/2-.09),.02,d/2-.018,.08) for s in(-1,1)];bx8(m,'black',.76,.50,.020,0,.14,d/2-.012,BK8);ar8(m,'clear',.52,.34,0,.21,d/2+.0005,(.5,.4,.3),.004);al8(m,'brass',.54,.36,0,.20,d/2+.002,BG8,.007,6);T(m,'brass',[(-.33,.60,d/2+.030),(.33,.60,d/2+.030)],.009,8,BG8);[T(m,'brass',[(s*.31,.60,d/2),(s*.31,.60,d/2+.030)],.007,6,BG8) for s in(-1,1)]
    bx8(m,'black',.86,.010,.50,0,h,0,BK8)
    for x in(-.24,.24):
        for z in(-.125,.125):cy(m,'brass',.045,.012,(x,h+.010,z),BG8,n=20);[T(m,'black',[(x-.10*c,h+.030,z-.10*s),(x+.10*c,h+.030,z+.10*s)],.006,5,BK8) for c,s in((1,0),(0,1))];ring(m,'black',.10,.006,(x,h+.030,z),BK8,n=24,q=5)
    [(cy(m,'brass',.022,.024,(x,.76,d/2-.004),BG8,rx=pi/2,n=16),pbx(m,'black',.004,.018,.002,(x,.768,d/2+.021),BK8)) for x in(-.36,-.18,0,.18,.36)];return m
def rihod():   # plaster hood with a tiled band
    m=M();w,d=1.24,.60;P=[(w/2,d/2,0),(w/2,d/2,.16),(w*.36,d*.30,.42),(w*.26,d*.20,.95)]
    bx8(m,'matte',w,.16,d,0,0,0,PL8,r=.006);tl8(m,w-.04,.10,0,.03,d/2+.0015,.10)
    a=(w/2-.02,d/2-.02,.16);
    for (x0,z0,y0),(x1,z1,y1) in(((w/2-.02,d-.02,.16),(w*.34,d*.62,.44)),((w*.34,d*.62,.44),(w*.24,d*.44,1.00))):
        zb=-d/2;q=lambda x,z,y:(x,y,zb+z)
        for p in([q(-x0,z0,y0),q(x0,z0,y0),q(x1,z1,y1),q(-x1,z1,y1)],[q(x0,z0,y0),q(x0,0,y0),q(x1,0,y1),q(x1,z1,y1)],[q(-x0,0,y0),q(-x0,z0,y0),q(-x1,z1,y1),q(-x1,0,y1)]):p=np.array(p,float);nn=np.cross(p[1]-p[0],p[2]-p[0]);nn/=np.linalg.norm(nn);m.add('matte',p,np.array([[0,1,2],[0,2,3]]),np.zeros((4,2)),PL8,np.tile(nn,(4,1)))
    bx8(m,'black',w-.10,.006,d-.10,0,-.004,0,BK8);bx8(m,'walnut',w+.04,.030,d+.03,0,.155,.005,CD8);bx8(m,'matte',w*.48,.010,d*.44,0,.992,-d/2+d*.22,PL8);return m
def rifrg():   # refrigerator behind carved cedar doors
    m=M();w,d,h=.86,.66,1.92;bx8(m,'walnut',w,h,d,0,0,0,CD8);[pn8(m,w/2-.012,1.12,s*(w/4),.72,d/2+.002,kn=0) for s in(-1,1)];pn8(m,w-.02,.56,0,.10,d/2+.002) if 0 else (bx8(m,'walnut',w-.02,.58,.020,0,.10,d/2+.002,CD8),[ar8(m,'gloss',w/3-.06,.46,x,.15,d/2+.0135,TE8) for x in(-w/3+.02,0,w/3-.02)],[ro8(m,x,.37,d/2+.0162,.085,IN8,RU8) for x in(-w/3+.02,0,w/3-.02)]);[T(m,'brass',[(s*.035,1.10,d/2+.012),(s*.035,1.12,d/2+.055),(s*.035,1.46,d/2+.055),(s*.035,1.48,d/2+.012)],.009,8,BG8) for s in(-1,1)];T(m,'brass',[(-.26,.63,d/2+.012),(-.25,.63,d/2+.050),(.25,.63,d/2+.050),(.26,.63,d/2+.012)],.009,8,BG8);bx8(m,'walnut',w+.04,.04,d+.03,0,h-.02,.005,CD8);bx8(m,'black',w-.06,.07,.004,0,.015,d/2+.002,BK8);return m
def ribas(k=0):   # base cabinet, tiled counter
    m=M();w,d,h=.90,.60,.88;bx8(m,'walnut',w,h-.13,d-.04,0,.09,-.02,CD8);bx8(m,'walnut',w-.02,.09,d-.10,0,0,-.03,CD8);z=d/2-.030
    if k:[pn8(m,w-.03,.235,0,.105+.245*j,z) for j in range(3)]
    else:[pn8(m,w/2-.02,.52,s*w/4,.105,z,kn=-s) for s in(-1,1)];[pn8(m,w/2-.02,.185,s*w/4,.64,z) for s in(-1,1)]
    bx8(m,'matte',w+.02,.040,d+.01,0,h-.040,0,PL8,r=.004);n=9;pbx(m,'gloss',w+.018,.002,d+.006,(0,h+.0004,0),(.80,.77,.69));[pbx(m,'gloss',w/n-.004,.003,d/6-.004,(-w/2+w*(i+.5)/n,h+.0012,-d/2+d*(j+.5)/6),(WH8,TE8)[(i+j)%2]) for i in range(n) for j in range(6)];pbx(m,'gloss',w+.018,.030,.002,(0,h-.020,d/2+.006),TE8);return m
def riupr():   # wall cupboard with a turned grille in its doors
    m=M();w,d,h=.90,.34,.80;[bx8(m,'walnut',.022,h,d,s*(w/2-.011),0,0,CD8) for s in(-1,1)];[bx8(m,'walnut',w-.03,.020,d-.02,0,y,-.005,CD8) for y in(0,.27,.53,h-.02)];bx8(m,'walnut',w-.03,h,.010,0,0,-d/2+.005,CD8)
    for s in(-1,1):x=s*(w/4-.002);W=w/2-.01;[bx8(m,'walnut',.045,h-.02,.020,x+q*(W/2-.022),.01,d/2+.006,CD8) for q in(-1,1)];[bx8(m,'walnut',W-.08,.055,.020,x,y,d/2+.006,CD8) for y in(.01,h-.065)];la8(m,W-.09,h-.13,x,.065,d/2+.006,CL8,.052,.014);S(m,'brass',.011,(x-s*(W/2-.022),.36,d/2+.026),BG8,n=10)
    bx8(m,'walnut',w+.05,.035,d+.04,0,h,.01,CD8,r=.005);n=7;[(bx8(m,'walnut',.09,.035,.022,-w/2+w*(i+.5)/n,h+.035,d/2,CD8),bx8(m,'walnut',.05,.035,.022,-w/2+w*(i+.5)/n,h+.070,d/2,CD8)) for i in range(n)];return m
def riisl():m=M();w,d,h=1.40,.78,.90;bx8(m,'walnut',w-.08,h-.14,d-.08,0,.09,0,CD8);bx8(m,'walnut',w-.10,.09,d-.12,0,0,0,CD8);[(lambda o:([pn8(o,(w-.10)/3-.01,h-.17,x,.105,0,kn=1 if i<2 else -1) for i,x in enumerate((-(w-.10)/3,0,(w-.10)/3))],m.merge(o,(0,0,s*(d/2-.035)),ry=0 if s>0 else pi)))(M()) for s in(-1,1)];[(lambda o:(pn8(o,d-.14,h-.17,0,.105,0),m.merge(o,(s*(w/2-.035),0,0),ry=s*pi/2)))(M()) for s in(-1,1)];bx8(m,'matte',w+.02,.045,d+.02,0,h-.045,0,PL8,r=.004);pbx(m,'gloss',w,.002,d,(0,h+.0004,0),WH8);[ro8(m,-w/2+w*(i+.5)/9,h+.0018,-d/2+d*(j+.5)/5,.070,(IN8,TE8,RU8)[(i+j)%3],SA8,WH8,'gloss','y') for i in range(9) for j in range(5)];return m
def risin():   # carved stone trough sink on a tiled stand
    m=M();w,d,h=1.00,.58,.88;C=(.80,.76,.68);bx8(m,'matte',w-.04,h-.24,d-.04,0,0,0,PL8);tl8(m,w-.06,h-.28,0,.02,d/2-.018,.12);[bx8(m,'marbt',w,.23,.05,0,h-.23,s*(d/2-.025),C,r=.008) for s in(-1,1)];[bx8(m,'marbt',.05,.23,d-.10,s*(w/2-.025),h-.23,0,C,r=.008) for s in(-1,1)];bx8(m,'marbt',w-.08,.03,d-.08,0,h-.21,0,C);cy(m,'brass',.024,.006,(0,h-.180,0),BG8,n=16);n=9;[st8(m,-w/2+w*(i+.5)/n,h-.115,d/2+.0012,.038,(.58,.54,.46),'marbt',.55) for i in range(n)]
    bx8(m,'matte',w,.42,.04,0,h,-d/2+.02,PL8);tl8(m,w-.02,.38,0,h+.01,-d/2+.0415,.12);T(m,'brass',[(0,h+.22,-d/2+.04),(0,h+.22,-d/2+.16),(0,h+.17,-d/2+.21),(0,h+.12,-d/2+.215)],.012,9,BG8,k=4);[(T(m,'brass',[(x,h+.22,-d/2+.04),(x,h+.22,-d/2+.09)],.010,8,BG8),[T(m,'brass',[(x-.026*c,h+.22-.026*s,-d/2+.092),(x+.026*c,h+.22+.026*s,-d/2+.092)],.005,6,BG8) for c,s in((1,0),(0,1))]) for x in(-.12,.12)];return m
def ritaj(k=0):   # tagine: a tall cone lid on a shallow dish
    m=M();C=(CY8,(.16,.40,.52))[k];L(m,'ceramic',[(0,0),(.10,0),(.15,.02),(.168,.055),(.160,.055),(.14,.03),(0,.02)],(0,0,0),C,n=40);L(m,'ceramic',[(.156,.0),(.150,.018),(.105,.085),(.045,.170),(.026,.205),(.034,.225),(.032,.245),(.0,.252)],(0,.052,0),C,n=40)
    for y,r,D_ in((.018,.152,WH8),(.055,.1275,(SA8,WH8)[k])):ring(m,'ceramic',r,.0035,(0,.052+y,0),D_,n=40,q=5)
    for i in range(10):a=i*pi/5;o=M();fan8(o,'ceramic',(0,0,0),[(.016,0),(0,.026),(-.016,0),(0,-.026)],(WH8,SA8)[i%2]);t=np.arctan2(.045,.067);m.merge(o,(.131*np.cos(a)+.0,.090+.0,.131*np.sin(a)),ry=pi/2-a,rx=-t) if 0 else S(m,'ceramic',.0085,(.140*np.cos(a),.052+.036,.140*np.sin(a)),(WH8,SA8)[i%2],n=7)
    return m
def ritst():   # mint tea: a silver pot, six small glasses on a tray
    m=M();tray8(m,.21,0,SI8,'alu');o=M();L(o,'alu',[(0,0),(.035,0),(.040,.008),(.030,.018),(.062,.045),(.070,.075),(.055,.110),(.034,.130),(.038,.136),(0,.140)],(0,0,0),SI8,n=30);L(o,'alu',[(.037,0),(.030,.015),(.018,.040),(.008,.055),(.013,.066),(.004,.085),(0,.085)],(0,.137,0),SI8,n=22);T(o,'alu',[(.060,.05,0),(.105,.065,0),(.115,.11,0),(.150,.145,0)],.010,9,SI8,k=5);T(o,'alu',[(-.050,.115,0),(-.095,.125,0),(-.110,.085,0),(-.085,.045,0),(-.064,.050,0)],.007,8,SI8,k=5);m.merge(o,(-.03,.010,-.03))
    for i in range(6):a=-.5+i*.68;x,z=.145*np.cos(a),.145*np.sin(a);L(m,'clear',[(0,0),(.020,0),(.021,.004),(.019,.025),(.026,.070),(.0245,.070),(.0175,.025),(0,.005)],(x,.010,z),(((.75,.90,.85),(.92,.75,.70),(.80,.85,.95))[i%3]),n=18,fl=False);cy(m,'gloss',.0215,.036,(x,.016,z),(.66,.46,.12),n=14);ring(m,'brass',.0225,.0016,(x,.055,z),BG8,n=18,q=4);[leaf(m,(x,.055,z),b,.9,.028,.016,(.20,.46,.16),.2,'oval',2,ns=1) for b in(i,i+2.2)]
    return m
def ricou():   # couscous steamer of clay and a mound on a plate
    m=M();L(m,'ceramic',[(0,0),(.15,0),(.19,.02),(.205,.045),(.198,.045),(.17,.025),(0,.018)],(0,0,0),(.24,.42,.52),n=40);g=rnd(5);L(m,'matte',[(0,.022),(.155,.022),(.150,.035),(.10,.075),(.045,.110),(0,.120)],(0,0,0),(.88,.70,.36),n=34)
    for i in range(420):r=.150*np.sqrt(g.rand());a=g.rand()*2*pi;y=.118-(r/.150)**1.5*.080;S(m,'matte',.0036,(r*np.cos(a),y,r*np.sin(a)),(.93,.76,.42) if g.rand()<.7 else (.80,.60,.28),n=4)
    for i in range(7):a=i*2*pi/7;C=((.86,.44,.12),(.45,.55,.20),(.92,.72,.30))[i%3];T(m,'gloss',[(.045*np.cos(a),.122,.045*np.sin(a)),(.090*np.cos(a),.096,.090*np.sin(a)),(.128*np.cos(a),.066,.128*np.sin(a))],.0125,8,C,k=4)
    for i in range(16):a=g.rand()*2*pi;r=.03+.10*g.rand();S(m,'gloss',.009,(r*np.cos(a),.128-(r/.150)**1.5*.080,r*np.sin(a)),(.86,.68,.40) if i%3 else (.34,.18,.10),n=7)
    return m
def risug():   # crescent almond pastries and stuffed dates
    m=M();L(m,'ceramic',[(0,0),(.05,0),(.045,.02),(.02,.04),(.02,.06),(.07,.075),(.145,.082),(.148,.090),(0,.088)],(0,0,0),(.90,.86,.76),n=36);ring(m,'ceramic',.140,.003,(0,.0895,0),IN8,n=36,q=5);g=rnd(3)
    for i,(x,z,y,r) in enumerate(((-.07,.03,0,.2),(0,.06,0,1.4),(.07,.03,0,2.6),(.06,-.05,0,3.9),(-.03,-.07,0,5.2),(0,0,0,.8),(-.03,.02,.024,2.0),(.035,-.01,.024,4.4))):c,s=np.cos(r),np.sin(r);T(m,'bake',[(x+c*a-s*b,.102+y,z+s*a+c*b) for a,b in((-.028,.018),(-.020,-.002),(0,-.010),(.020,-.002),(.028,.018))],.0115,8,(.90,.76,.54),k=6);S(m,'bake',.0125,(x+.010*s,.104+y,z-.010*c),(.95,.86,.70),n=7)
    for i in range(6):a=i*pi/3+.3;S(m,'gloss',.012,(.118*np.cos(a),.098,.118*np.sin(a)),(.30,.14,.07),sx=1.5,sy=.8,n=9);S(m,'matte',.007,(.118*np.cos(a),.106,.118*np.sin(a)),((.50,.62,.30),(.92,.80,.62))[i%2],n=7)
    return m
def rispc():   # five bowls of spice in tall cones
    m=M()
    for i,(x,z) in enumerate(((-.17,.05),(0,.09),(.17,.05),(-.09,-.09),(.09,-.09))):C=((.80,.36,.08),(.86,.62,.10),(.52,.10,.08),(.36,.20,.10),(.50,.52,.20))[i];L(m,'ceramic',[(0,0),(.035,0),(.075,.04),(.078,.052),(.072,.052),(0,.03)],(x,0,z),((.18,.40,.48),(.88,.84,.74))[i%2],n=26);L(m,'matte',[(0,.048),(.069,.050),(.010,.142),(0,.150)],(x,0,z),C,n=26)
    return m
# ---------- bath
def ritub():   # a deep tub of polished plaster with a tile rim
    m=M();w,d,h=1.72,.84,.62;a=np.linspace(0,2*pi,45)[:-1];sq=lambda v,p:np.sign(v)*abs(v)**p;O=np.array([(w/2*sq(np.cos(t),.62),d/2*sq(np.sin(t),.62)) for t in a]);k=len(a);ii=np.arange(k);jj=(ii+1)%k
    def strip(A,ya,B_,yb,mat,C):P=np.r_[np.c_[A[:,0],np.full(k,ya),A[:,1]],np.c_[B_[:,0],np.full(k,yb),B_[:,1]]];F=np.r_[np.c_[ii,k+ii,k+jj],np.c_[ii,k+jj,jj]];return m.add(mat,P,F,P[:,[0,2]],C,smooth(P,F))
    PC=(.76,.46,.33);strip(O*.97,0,O,h-.06,'matte',PC);strip(O,h-.06,O,h,'gloss',TE8);strip(O,h,O*.86,h,'gloss',WH8);strip(O*.86,h,O*.80,.16,'matte',PC);strip(O*.80,.16,O*.02,.12,'matte',PC)
    n=22;L_=np.linspace(0,2*pi,n+1)[:-1];[ro8(m,w/2*.93*sq(np.cos(t),.62),h+.0016,d/2*.93*sq(np.sin(t),.62),.026,(IN8,TE8)[i%2],SA8,WH8,'gloss','y') for i,t in enumerate(L_)];m.add('clear',np.array([(0,.44,0)]+[(p[0]*.835,.44,p[1]*.835) for p in O]),np.array([[0,(i+1)%k+1,i+1] for i in range(k)]),np.zeros((k+1,2)),(.60,.82,.84),np.tile((0,1.,0),(k+1,1)));z=-d/2+.05
    T(m,'brass',[(0,h,z),(0,h+.16,z),(0,h+.20,z+.06),(0,h+.15,z+.14)],.014,9,BG8,k=4);[(cy(m,'brass',.016,.05,(x,h,z),BG8,n=12),[T(m,'brass',[(x-.028*c,h+.055,z-.028*s),(x+.028*c,h+.055,z+.028*s)],.005,6,BG8) for c,s in((1,0),(0,1))]) for x in(-.12,.12)];return m
def riwsh():   # washstand: a beaten brass bowl on a painted cabinet
    m=M();w,d,h=.92,.52,.82;bx8(m,'walnut',w,h-.14,d,0,.10,0,CD8);[bx8(m,'walnut',.06,.10,.06,a*(w/2-.03),0,b*(d/2-.03),CD8) for a in(-1,1) for b in(-1,1)];[pn8(m,w/2-.02,h-.20,s*w/4,.12,d/2+.002,kn=-s) for s in(-1,1)];bx8(m,'matte',w+.03,.040,d+.03,0,h-.040,0,PL8,r=.005);pbx(m,'gloss',w+.02,.002,d+.02,(0,h+.0004,0),WH8);[ro8(m,-w/2+w*(i+.5)/8,h+.0018,z,.048,(TE8,IN8)[i%2],RU8,WH8,'gloss','y') for i in range(8) for z in(-.20,.20)];L(m,'brass',[(0,0),(.09,0),(.17,.055),(.21,.125),(.215,.130),(.205,.130),(.160,.060),(.085,.012),(0,.010)],(0,h,.02),BG8,n=40);g=rnd(4);[S(m,'brass',.010,(.193*np.cos(a),h+.092+.012*(i%2),.02+.193*np.sin(a)),BG8,n=6) for i,a in enumerate(np.arange(26)*2*pi/26)]
    T(m,'brass',[(0,h,-d/2+.06),(0,h+.24,-d/2+.06),(0,h+.29,-d/2+.12),(0,h+.24,-d/2+.19)],.012,9,BG8,k=4);[(cy(m,'brass',.015,.05,(x,h,-d/2+.06),BG8,n=12),S(m,'brass',.018,(x,h+.06,-d/2+.06),BG8,n=10)) for x in(-.13,.13)];return m
def ritoi():   # toilet with a painted bowl and cedar seat
    m=M();C=(.93,.91,.86);L(m,'ceramic',[(0,0),(.13,0),(.135,.03),(.10,.08),(.105,.20),(.165,.33),(.185,.385),(.150,.385),(.10,.26),(0,.22)],(0,0,.05),C,n=36);bx8(m,'ceramic',.20,.36,.24,0,0,-.14,C,r=.03);bx8(m,'ceramic',.40,.36,.18,0,.40,-.21,C,r=.02);bx8(m,'walnut',.43,.026,.21,0,.76,-.21,CD8,r=.006);a=np.linspace(0,2*pi,33);T(m,'walnut',[(.168*np.cos(t),.400,.05+.205*np.sin(t)) for t in a],.026,8,CD8);S(m,'brass',.018,(0,.795,-.21),BG8,n=12);bn8(m,.34,0,.58,-.1185,.055,mat='ceramic');[ro8(m,s*.12,.70,-.1188,.030,TE8,SA8) for s in(-1,0,1)];bx8(m,'ceramic',.30,.02,.10,0,.375,-.13,C);return m
def rishw():   # shower: tiled wall and floor, brass rose, clear screen
    m=M();w,d,h=.98,.94,2.10;bx8(m,'matte',w,.07,d,0,0,0,PL8);pbx(m,'gloss',w-.10,.004,d-.10,(0,.071,0),(.80,.77,.69));n=7;[pbx(m,'gloss',(w-.12)/n-.005,.005,(d-.12)/n-.005,(-(w-.12)/2+(w-.12)*(i+.5)/n,.0725,-(d-.12)/2+(d-.12)*(j+.5)/n),(TE8,WH8)[(i+j)%2]) for i in range(n) for j in range(n)];cy(m,'brass',.045,.004,(0,.075,0),BG8,n=18);bx8(m,'matte',w,h-.07,.05,0,.07,-d/2+.025,PL8);tl8(m,w-.02,h-.10,0,.09,-d/2+.0525,.14)
    z=-d/2+.06;T(m,'brass',[(0,1.10,z),(0,1.95,z),(0,2.02,z+.08),(0,2.02,z+.24)],.011,8,BG8,k=4);cy(m,'brass',.10,.014,(0,1.995,z+.26),BG8,n=28);cy(m,'brass',.05,.02,(0,1.10,z+.005),BG8,rx=pi/2,n=20);S(m,'brass',.02,(0,1.10,z+.04),BG8,n=10);pbx(m,'clear',.010,h-.12,d-.08,(w/2-.02,(h-.12)/2+.08,0),(1,1,1));T(m,'brass',[(w/2-.02,h-.03,-d/2+.03),(w/2-.02,h-.03,d/2-.03)],.010,7,BG8);T(m,'brass',[(w/2-.02,.07,d/2-.03),(w/2-.02,h-.03,d/2-.03)],.010,7,BG8);return m
def ristn():   # a low bathing stool, copper bucket and brass dipping bowl
    m=M();bx8(m,'oak',.34,.028,.26,0,.20,0,CL8,r=.006);[bx8(m,'oak',.028,.20,.24,s*.13,0,0,CL8) for s in(-1,1)];o=M();L(o,'brass',[(0,0),(.10,0),(.125,.20),(.130,.205),(.120,.205),(.095,.01),(0,.01)],(0,0,0),CO6,n=28);T(o,'brass',[(-.125,.195,0),(-.09,.29,0),(0,.33,0),(.09,.29,0),(.125,.195,0)],.006,6,BG8,k=5);m.merge(o,(.34,0,.02));L(m,'brass',[(0,0),(.04,0),(.085,.035),(.090,.055),(.084,.055),(.04,.008),(0,.008)],(.05,.228,.0),BG8,n=26);cush(m,.15,.03,.10,(-.08,.245,0),'cotton',C=(.92,.88,.78),puff=.008);return m
# ---------- little things
def rijar(k=0):   # a tall oil jar
    m=M();s=(1.,.62)[k];C=((.70,.42,.28),(.14,.38,.36))[k];L(m,('matte','ceramic')[k],[(0,0),(.12,0),(.13,.02),(.20,.16),(.265,.40),(.255,.60),(.17,.76),(.095,.83),(.09,.90),(.125,.935),(.120,.945),(.075,.92),(0,.90)],(0,0,0),C,n=44,**dict()) if s==1 else L(m,'ceramic',[(a*s,b*s) for a,b in[(0,0),(.12,0),(.13,.02),(.20,.16),(.255,.40),(.245,.58),(.16,.74),(.085,.82),(.08,.92),(.115,.965),(.110,.975),(.065,.94),(0,.90)]],(0,0,0),C,n=44)
    for q in(-1,1):T(m,('matte','ceramic')[k],[(q*.085*s,.90*s,0),(q*.21*s,.86*s,0),(q*.245*s,.72*s,0),(q*.195*s,.70*s,0)],.017*s,8,C,k=5)
    [ring(m,('matte','ceramic')[k],r*s,.005*s,(0,y*s,0),((.55,.30,.19),SA8)[k],n=44,q=5) for r,y in((.2635,.43),(.2655,.37),(.214,.70))] if not k else [ring(m,'ceramic',r*s,.006*s,(0,y*s,0),SA8,n=44,q=5) for r,y in((.254,.40),(.250,.50),(.148,.76))];return m
def rilut():   # a lute with a round back, five pairs of strings, a carved rose
    m=M();W=(.70,.42,.22);o=M();n=26;t=np.linspace(0,1,n);r=lambda u:.185*np.sin(pi*np.clip(u,0,1)**1.45)**.62;Y=lambda u:.50*(1-u)
    P=[(-r(u),Y(u)) for u in t]+[(r(u),Y(u)) for u in t[::-1][1:-1]];upr(o,'oak',np.array(P[::-1]) if 0 else np.array(P),.0,.006,(.84,.64,.38),.0)
    V=[];A=np.linspace(0,pi,15)
    for u in t:[V.append((-r(u)*np.cos(a),Y(u),-.17*np.sin(a)*(r(u)/.185))) for a in A]
    V=np.array(V);k=15;F=np.array([f for i in range(n-1) for j in range(k-1) for f in([i*k+j,(i+1)*k+j,(i+1)*k+j+1],[i*k+j,(i+1)*k+j+1,i*k+j+1])]);N=smooth(V,F);q=1 if (N*(V-V.mean(0))).sum()>0 else -1;F=F if q>0 else F[:,::-1];o.add('oak',V,F,V[:,:2],W,N*q);[T(o,'walnut',[tuple(V[i*k+j]*[1.004,1,1.006]) for i in range(1,n-1,2)],.0022,4,CD8) for j in range(1,k-1)]
    bx8(o,'walnut',.040,.26,.026,0,.47,-.012,BK8);h=M();bx8(h,'walnut',.040,.19,.022,0,0,0,CD8);[T(h,'walnut',[(s*.020,.03+.028*i,0),(s*.055,.03+.028*i,0)],.0045,6,BK8) for s in(-1,1) for i in range(5)];o.merge(h,(0,.725,-.012),rx=-1.15)
    st8(o,0,.29,.0068,.050,(.20,.11,.06),'walnut',.6,12);st8(o,0,.29,.0074,.034,(.84,.64,.38),'oak',.45,8);[st8(o,s*.075,.20,.0068,.022,(.20,.11,.06),'walnut',.6,8) for s in(-1,1)];bx8(o,'walnut',.11,.018,.012,0,.075,.012,CD8);[T(o,'cotton',[(-.030+.0135*i+e*.0022,.085,.021),(-.014+.0066*i+e*.0012,.735,.008)],.0007,3,(.92,.90,.82)) for i in range(5) for e in(-1,1)];b=M();b.merge(o,(0,.02,.05),rx=-.24);bx8(b,'walnut',.20,.022,.22,0,0,0,CD8);[bx8(b,'walnut',.022,.14,.022,s*.07,.0,.085,CD8) for s in(-1,1)];return b
def ridrm():   # a goblet drum and a frame drum
    m=M();L(m,'ceramic',[(0,0),(.085,0),(.088,.02),(.055,.14),(.052,.20),(.110,.30),(.120,.365),(.118,.375),(0,.375)],(0,0,0),(.18,.42,.52),n=36);cy(m,'linen',.116,.004,(0,.374,0),(.93,.86,.70),n=32);ring(m,'cord',.119,.006,(0,.362,0),(.90,.84,.66),n=32,q=5);[ro8(m,0,0,9,.001) if 0 else S(m,'ceramic',.010,(.107*np.cos(a),.285,.107*np.sin(a)),(SA8,WH8)[i%2],n=7) for i,a in enumerate(np.arange(14)*2*pi/14)];o=M();ring(o,'oak',.15,.020,(0,0,0),CL8,n=36,q=8);cy(o,'linen',.148,.003,(0,.018,0),(.93,.86,.70),n=36);st8(o,0,.0216,0,.075,RU8,'linen',.55,8,'y');m.merge(o,(.20,.150,-.02),rz=-1.28);return m
def rislp():   # soft pointed slippers, yellow leather
    m=M()
    for s,r in((-1,.10),(1,-.06)):
        o=M();Q=np.array([(-.036,-.115),(-.043,-.02),(-.045,.05),(-.026,.11),(0,.148),(.026,.11),(.045,.05),(.043,-.02),(.036,-.115),(0,-.130)]);slab(o,'leather',Q,0,.010,(.42,.24,.13),.002);V=[]
        n=11;zs=np.linspace(-.01,.150,8)
        for z in zs:
            u=(z+.01)/.16;w=.045*(1-u**2.6)+.002;h=.050*(1-u**1.7)+.012
            for a in np.linspace(0,pi,n):V.append((w*np.cos(a),.010+h*np.sin(a),z))
        V=np.array(V);F=np.array([f for i in range(7) for j in range(n-1) for f in([i*n+j,i*n+j+1,(i+1)*n+j+1],[i*n+j,(i+1)*n+j+1,(i+1)*n+j])]);N=smooth(V,F);q=1 if (N*(V-[0,.01,.07])).sum()>0 else -1;F=F if q>0 else F[:,::-1];o.add('leather',V,F,V[:,:2],(.90,.66,.18),N*q);o.add('leather',V*[.97,.97,1],F[:,::-1],V[:,:2],(.55,.36,.12),-N*q);pbx(o,'leather',.076,.003,.10,(0,.0115,-.06),(.80,.58,.20));T(o,'cord',[(.045,.012,-.01),(.032,.050,-.012),(0,.063,-.012),(-.032,.050,-.012),(-.045,.012,-.01)],.0022,4,(.96,.88,.62),k=4);m.merge(o,(s*.062,0,0),ry=r)
    return m
def ribox():   # inlaid keepsake box
    m=M();w,d,h=.26,.17,.10;bx8(m,'walnut',w,h,d,0,.008,0,CD8);[S(m,'brass',.010,(a*(w/2-.02),.008,b*(d/2-.02)),BG8,n=8) for a in(-1,1) for b in(-1,1)];bx8(m,'walnut',w+.012,.022,d+.012,0,h+.004,0,CD8,r=.004);ro8(m,0,h+.0268,0,.055,IV8,TE8,CD8,'gloss','y');[ro8(m,s*.090,h+.0268,0,.028,IV8,RU8,CD8,'gloss','y') for s in(-1,1)];[st8(m,-w/2+w*(i+.5)/7,.05,d/2+.0008,.014,IV8,'gloss',.55) for i in range(7)];bx8(m,'brass',.030,.034,.004,0,h-.022,d/2+.006,BG8);return m
def ribwl():   # three nested painted bowls
    m=M()
    for x,z,r,C,D_ in((-.12,0,.12,(.93,.90,.82),IN8),(.10,.05,.085,(.16,.40,.38),SA8),(.09,-.11,.065,(.84,.58,.22),IN8)):
        L(m,'ceramic',[(0,0),(r*.40,0),(r*.42,r*.10),(r*.80,r*.42),(r,r*.72),(r*.965,r*.73),(r*.76,r*.46),(r*.35,r*.16),(0,r*.14)],(x,0,z),C,n=36);ring(m,'ceramic',r*.985,r*.022,(x,r*.725,z),D_,n=36,q=5);[S(m,'ceramic',r*.055,(x+r*.905*np.cos(a),r*.56,z+r*.905*np.sin(a)),D_,n=6) for a in np.arange(14)*2*pi/14]
    return m
def ribsk():   # flat woven baskets with pointed lids
    m=M()
    for x,z,r,k in((-.12,0,.15,0),(.17,.06,.105,1)):
        C=(.80,.62,.36);[ring(m,'rattan',r*(.86+.14*np.sin(i/6*pi*.8)),r*.075,(x,r*.075+i*r*.135,z),C if i%3 else ((.62,.18,.14),(.16,.38,.36))[k],n=30,q=6) for i in range(6)];cy(m,'rattan',r*.84,.01,(x,0,z),C,n=26);y=r*.86;[ring(m,'rattan',r*(1.0-.130*i),r*.075,(x,y+i*r*.125,z),C if i%3!=1 else ((.62,.18,.14),(.16,.38,.36))[k],n=30,q=6) for i in range(8)];S(m,'rattan',r*.12,(x,y+r*1.05,z),C,n=10)
    return m
# ---------- outside
def ribig(k=0):   # orange or olive tree in a glazed pot
    m=M();C=(.14,.36,.42) if not k else (.70,.42,.28);L(m,'ceramic' if not k else 'matte',[(0,0),(.15,0),(.16,.02),(.225,.22),(.250,.36),(.265,.38),(.262,.41),(.235,.41),(.225,.36),(0,.35)],(0,0,0),C,n=40);cy(m,'matte',.228,.01,(0,.352,0),(.18,.11,.07),n=30);not k and [ro8(m,9,9,9,.01) if 0 else S(m,'ceramic',.013,(.243*np.cos(a),.29,.243*np.sin(a)),(SA8,WH8)[i%2],n=7) for i,a in enumerate(np.arange(20)*pi/10)];g=rnd(9+k);T(m,'matte',[(0,.34,0),(.02,.70,.01),(-.01,1.10,0),(0,1.30,0)],.024 if not k else .032,8,(.34,.24,.16),k=5);R=.40;cy_=1.62
    for i in range(9):a=i*2.4;e=g.uniform(-.1,.9);T(m,'matte',[(0,1.12+.03*i,0),(R*.5*np.cos(a),1.35+.3*e,R*.5*np.sin(a)),(R*.85*np.cos(a),cy_+.35*(e-.3),R*.85*np.sin(a))],.008,5,(.34,.26,.17),k=3)
    for i in range(330 if not k else 420):
        a=g.uniform(0,2*pi);v=g.uniform(-1,1);r=R*(.62+.40*g.rand());s_=np.sqrt(1-v*v);p=(r*s_*np.cos(a),cy_+r*v*.92,r*s_*np.sin(a));q=g.uniform(.75,1.15);leaf(m,p,a+g.uniform(-.8,.8),g.uniform(-.3,.8),.085 if not k else .080,.042 if not k else .024,((.10*q,.27*q,.09*q) if not k else (.34*q,.40*q,.28*q)),.25,'oval',2,ns=1)
    for i in range(15 if not k else 26):a=g.uniform(0,2*pi);v=g.uniform(-.7,.7);s_=np.sqrt(1-v*v);S(m,'gloss' if k else 'matte',.036 if not k else .011,(R*.98*s_*np.cos(a),cy_+R*v*.90,R*.98*s_*np.sin(a)),(.92,.45,.07) if not k else (.16,.17,.10),n=9 if not k else 6)
    return m
def ritbt(k=0):   # iron table with a round of cut tile
    m=M();R,h=.40,.74;cy(m,'black',R+.012,.026,(0,h-.028,0),BK8,n=44);cy(m,'gloss',R,.004,(0,h-.003,0),WH8,n=44);y=h+.0018
    for i in range(16):
        a=i*pi/8;b=pi/16;P=lambda r,t:(r*np.cos(t),r*np.sin(t))
        for p,C in(([P(R*.22,a),P(R*.34,a+b*.8),P(R*.52,a),P(R*.34,a-b*.8)],(TE8,SA8)[i%2]),([P(R*.50,a+b*.35),P(R*.72,a+b*1.0-b*.75),P(R*.84,a+b),P(R*.72,a+b*1.75),P(R*.50,a+b*1.65)],(IN8,RU8)[i%2]),([P(R*.80,a-b*.55),P(R*.80,a+b*.55),P(R*.95,a+b*.70),P(R*.95,a-b*.70)],(TE8,SA8)[(i+1)%2])):p=np.array(p);c=p.mean(0);fan8(m,'gloss',(c[0],y,c[1]),p-c,C,'y')
    ro8(m,0,y+.0004,0,R*.21,IN8,SA8,WH8,'gloss','y')
    for i in range(3):a=i*2*pi/3;c,s=np.cos(a),np.sin(a);T(m,'black',[(R*.80*c,h-.028,R*.80*s),(R*.30*c,h*.55,R*.30*s),(R*.30*c,h*.35,R*.30*s),(R*.82*c,.0,R*.82*s)],.011,7,BK8,k=5)
    ring(m,'black',R*.27,.008,(0,h*.45,0),BK8,n=26,q=6);return m
def richr():   # iron garden chair, tile seat, scrolls in the back
    m=M();R=.21;cy(m,'black',R+.010,.018,(0,.430,0),BK8,n=32);cy(m,'gloss',R,.004,(0,.447,0),WH8,n=32);ro8(m,0,.4518,0,R*.88,TE8,RU8,WH8,'gloss','y');[st8(m,R*.88*np.cos(a),.4518,R*.88*np.sin(a),.020,SA8,'gloss',.5,8,'y') for a in np.arange(8)*pi/4+pi/8]
    for s in(-1,1):T(m,'black',[(s*.13,.435,.15),(s*.16,.20,.18),(s*.19,0,.21)],.010,7,BK8,k=3);T(m,'black',[(s*.19,0,-.23),(s*.15,.43,-.17),(s*.17,.70,-.20),(s*.11,.88,-.225),(0,.93,-.23)],.010,7,BK8,k=5);T(m,'black',[(s*.02,.47,-.175),(s*.09,.60,-.185),(s*.085,.72,-.20),(s*.03,.72,-.20),(s*.03,.65,-.195)],.006,6,BK8,k=5)
    ring(m,'black',.045,.006,(0,.82,-.213),BK8,n=20,rx=pi/2,q=5);ring(m,'black',.15,.006,(0,.20,0),BK8,n=26,q=5);return m
def rifnt():   # a small standing fountain with a tiled basin
    m=M();P=np.array(sp8(.42,.765,8,pi/8));slab(m,'matte',P,0,.30,PL8,.008);slab(m,'gloss',P*1.03,.30,.030,TE8,.004);slab(m,'gloss',P*.84,.326,.006,(.18,.48,.52),.0);k=16
    for i in range(k):
        a,b=P[i],P[(i+1)%k];c=(a+b)/2;d_=b-a;nn=np.array([d_[1],-d_[0]]);nn=nn/np.linalg.norm(nn);nn=nn if nn@c>0 else -nn;o=M();ro8(o,0,0,0,.070,(IN8,TE8,RU8)[i%3],SA8);m.merge(o,(c[0]+nn[0]*.002,.16,c[1]+nn[1]*.002),ry=np.arctan2(nn[0],nn[1]))
    L(m,'marbt',[(0,.33),(.10,.33),(.06,.40),(.045,.60),(.07,.68),(.22,.76),(.25,.81),(.235,.81),(.18,.77),(0,.75)],(0,0,0),(.92,.89,.82),n=36);cy(m,'gloss',.205,.004,(0,.785,0),(.22,.54,.56),n=30);L(m,'marbt',[(0,.75),(.03,.75),(.025,.84),(.04,.88),(.012,.92),(0,.92)],(0,0,0),(.92,.89,.82),n=16);[T(m,'clear',[(.012*np.cos(a),.92,.012*np.sin(a)),(.07*np.cos(a),.96,.07*np.sin(a)),(.13*np.cos(a),.90,.13*np.sin(a)),(.16*np.cos(a),.79,.16*np.sin(a))],.004,5,(.85,.95,1),k=4) for a in np.arange(8)*pi/4];return m
def rigrl(w=1.4):   # panel of turned screen work for a garden or a balcony
    m=M();h=1.05;[bx8(m,'walnut',.06,h,.06,s*(w/2-.03),0,0,CD8) for s in(-1,1)];[S(m,'walnut',.034,(s*(w/2-.03),h+.025,0),CD8,n=10) for s in(-1,1)];[bx8(m,'walnut',w-.10,.05,.04,0,y,0,CD8) for y in(.06,.36,h-.07)];la8(m,w-.13,.55,0,.42,0,CL8,.075,.022);la8(m,w-.13,.24,0,.115,0,CL8,.12,.022);return m
def riawn():   # a tent-like shade on four poles, striped
    m=M();w,d,h=2.6,2.2,2.25;C=(.80,.44,.20);[(T(m,'oak',[(a*w/2,0,b*d/2),(a*w/2,h,b*d/2)],.026,8,CD8),S(m,'brass',.036,(a*w/2,h+.03,b*d/2),BG8,n=10)) for a in(-1,1) for b in(-1,1)];n=20;k=12
    zz=lambda u,v:h-.02-.16*(1-(2*u-1)**2)*(.6+.4*(1-(2*v-1)**2))-.05*(1-(2*v-1)**2)
    for i in range(n):
        V=np.array([(-w/2+w*(i+e)/n,zz((i+e)/n,v),-d/2+d*v) for v in np.linspace(0,1,k) for e in(0,1)]);F=np.array([f for j in range(k-1) for f in([2*j,2*j+2,2*j+3],[2*j,2*j+3,2*j+1])]);N=smooth(V,F);N=N if N[:,1].mean()>0 else -N;c=(C,WH8)[i%2];F=F if np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])[1]>0 else F[:,::-1];m.add('cotton',V,F,V[:,[0,2]],c,N);m.add('cotton',V-[0,.004,0],F[:,::-1],V[:,[0,2]],c,-N)
        for s in(0,1):x0,x1=-w/2+w*i/n,-w/2+w*(i+1)/n;y0,y1=zz(i/n,s),zz((i+1)/n,s);z=-d/2+d*s;P=np.array([(x0,y0,z),(x1,y1,z),(x1,y1-.10,z),((x0+x1)/2,(y0+y1)/2-.17,z),(x0,y0-.10,z)]);F=np.array([[0,3,1],[0,4,3],[1,3,2]]);[m.add('cotton',P+[0,0,e*.001],F if e>0 else F[:,::-1],P[:,:2],c,np.tile((0,0,e*1.),(5,1))) for e in(1,-1)]
    return m
# ---------- doors: cedar boards with rows of brass studs and a painted arch
def ridor(n=0,op=False):
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.046
    def lf(o,s):
        c=s*w/2;fb6(o,'walnut',w-.004,H,t-.006,c,0,0,CD8)
        for z in(-1,1):
            q=M();g=w-.004;[fb6(q,'walnut',.075,H,.008,e*(g/2-.0375),0,t/2,CD8) for e in(-1,1)];[fb6(q,'walnut',g-.15,hh,.008,0,y,t/2,CD8) for y,hh in((0,.12),(.62,.09),(H-.10,.10))];ar8(q,'gloss',g-.17,H-.88,0,.735,t/2+.0086,TE8,.004);al8(q,'gloss',g-.17,H-.88,0,.735,t/2+.0092,SA8,.0045,5);R=min(.15,g*.24);ro8(q,0,1.36,t/2+.0100,R,IN8,RU8);[ro8(q,0,y,t/2+.0100,R*.50,RU8,SA8) for y in(1.36-R*1.75,1.36+R*1.75)];pbx(q,'gloss',g-.18,.44,.003,(0,.37,t/2),IN8);ro8(q,0,.37,t/2+.0024,min(.15,g*.26),SA8,TE8)
            for y in(.06,.665,H-.05):[S(q,'brass',.0105,(-g/2+.045+(g-.09)*i/max(2,round(g/.12)),y,t/2+.005),BG8,n=8) for i in range(max(2,round(g/.12))+1)]
            o.merge(q,(c,0,0),ry=0 if z>0 else pi)
        [(cy(o,'brass',.030,.006,(c+s*(w/2-.0535),1.03,z*(t/2+.004)),BG8,rx=z*pi/2,n=18),ring(o,'brass',.034,.0048,(c+s*(w/2-.0535),.998,z*(t/2+.014)),BG8,n=22,rx=pi/2,q=6)) for z in(-1,1)]
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.062)[i%2])   # each pair folds back against its own side
        lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
KM38={};DN='Moroccan'
add12(DN,'Seating',[('ri_ban','Long banquette with cushions','sofa couch low salon star cedar riad courtyard',riban,TX8),('ri_bn2','Short banquette with cushions','loveseat sofa low salon cedar riad courtyard',lambda:riban(2),TX8),('ri_cor','Corner for two banquettes','sofa sectional low salon riad courtyard',ricor,TX8),('ri_arm','Carved armchair with a grille back','easy chair arch cedar riad courtyard',riarm,TX8),('ri_cha','Cedar chair with a painted star','dining chair grille riad courtyard',richa,TX8),('ri_puf','Stitched leather pouf','ottoman footstool round star riad courtyard',ripuf,LE8),('ri_pf2','Small leather pouf','ottoman footstool round star riad courtyard',lambda:ripuf(1),LE8),('ri_stl','Eight-sided stool with inlay','small side table arches shell riad courtyard',ristl,WC8),('ri_pil','Floor cushion with tassels','big pillow star riad courtyard',ripil,TX8),('ri_pl2','Small star pillow','cushion tassels riad courtyard',lambda:ripil(1),TX8)])
add12(DN,'Tables',[('ri_tra','Brass tray table','round folding legs tea riad courtyard',ritra),('ri_tr2','Small brass tray table','round side folding legs riad courtyard',lambda:ritra(1)),('ri_tea','Low painted tea table','coffee table stars riad courtyard',ritea,WC8),('ri_din','Cedar dining table with tile stars','mosaic inlay riad courtyard',ridin,WC8),('ri_sid','Small painted side table','lamp table star riad courtyard',risid,WC8),('ri_des','Cedar writing desk','drawers pierced rail study riad courtyard',rides,WC8)])
add12(DN,'Storage',[('ri_arc','Painted armoire with stepped crest','wardrobe closet cabinet arches stars riad courtyard',riarc,WC8),('ri_che','Painted chest with a round lid','trunk blanket brass bands riad courtyard',riche,WC8),('ri_buf','Sideboard with a tile top','buffet dining arches riad courtyard',ribuf,WC8),('ri_bks','Bookcase with horseshoe arches','open shelves library riad courtyard',ribks,WC8),('ri_nst','Painted nightstand','bedside arch star riad courtyard',rinst,WC8),('ri_drs','Dresser with an arched mirror','chest of drawers bedroom riad courtyard',ridrs,WC8),('ri_scr','Folding screen of turned wood','room divider lattice grille riad courtyard',riscr,WC8),('ri_bsk','Two baskets with pointed lids','woven bread storage riad courtyard',ribsk)])
add12(DN,'Storage',[('ri_shl','Painted wall shelf with arches and pegs','hooks spice rack riad courtyard',rishl,WC8)],'w')
add12(DN,'Beds',[('ri_bed','Bed with an arched painted headboard','queen stars stripes riad courtyard',ribed,TX8),('ri_bd2','Single bed with an arched headboard','twin stars stripes riad courtyard',lambda:ribed(.96),TX8),('ri_day','Daybed in a carved arch','alcove canopy curtains nook riad courtyard',riday,TX8)])
add12(DN,'Heating and cooling',[('ri_fir','Plaster fireplace with a horseshoe arch','hearth fire tile stars riad courtyard',rifir),('ri_bra','Brass brazier with a pierced lid','coals heater riad courtyard',ribra)])
add12(DN,'Lamps',[('ri_lan','Hanging lantern of colored glass','pendant ceiling brass star riad courtyard',rilan),('ri_ln2','Small hanging lantern','pendant ceiling brass colored glass riad courtyard',lambda:rilan(1)),('ri_chd','Brass wheel of twelve lamps','chandelier ceiling salon riad courtyard',richd),('ri_cei','Low brass ceiling light','flush mount amber glass riad courtyard',ricei)],'c')
add12(DN,'Lamps',[('ri_sco','Star lantern on a wall bracket','sconce brass colored glass riad courtyard',risco)],'w')
add12(DN,'Lamps',[('ri_tbl','Brass table lamp of colored glass','bedside star riad courtyard',ritbl),('ri_flo','Tall floor lantern','brass colored glass candle riad courtyard',riflo),('ri_fl2','Small floor lantern','brass colored glass candle riad courtyard',lambda:riflo(1)),('ri_cnd','Three tea lights in colored glass','candle holders brass riad courtyard',ricnd)])
add12(DN,'Wall art',[('ri_mir','Arched mirror in a painted frame','looking glass stars riad courtyard',rimir,WC8),('ri_stm','Brass star mirror','looking glass eight points riad courtyard',ristm),('ri_pan','Framed panel of cut tile','mosaic great star riad courtyard',ripan),('ri_pn2','Framed panel of cut tile, green','mosaic great star riad courtyard',lambda:ripan(1)),('ri_pla','Five painted plates','plates ceramic cluster riad courtyard',ripla),('ri_wov','Woven hanging in spice colors','textile wool fringe riad courtyard',riwov)],'w')
add12(DN,'Kitchen',[('ri_rng','Range set in tile','stove oven cooker brass riad courtyard',rirng),('ri_fri','Refrigerator behind cedar doors','fridge arches painted riad courtyard',rifrg,WC8),('ri_bs1','Kitchen cabinet with a tile counter','base cupboard stars riad courtyard',ribas,WC8),('ri_bs2','Kitchen drawers with a tile counter','base cabinet stars riad courtyard',lambda:ribas(1),WC8),('ri_isl','Kitchen island with a star tile top','counter arches riad courtyard',riisl,WC8),('ri_snk','Carved stone sink with a tile back','kitchen basin brass tap riad courtyard',risin)])
add12(DN,'Kitchen',[('ri_hod','Plaster range hood with tile','vent chimney riad courtyard',rihod),('ri_upr','Wall cupboard with grille doors','upper cabinet dishes riad courtyard',riupr,WC8)],'w')
add12(DN,'Dishes',[('ri_taj','Clay tagine','cooking pot cone lid stew moroccan',ritaj),('ri_ta2','Blue tagine','cooking pot cone lid stew moroccan',lambda:ritaj(1)),('ri_tst','Mint tea on a silver tray','teapot glasses moroccan',ritst),('ri_bwl','Three painted bowls','ceramic serving moroccan',ribwl)])
add12(DN,'Food',[('ri_cou','Couscous with vegetables','steamed grain platter chickpeas pumpkin moroccan',ricou),('ri_sug','Almond crescents and stuffed dates','cookies pastry sweets moroccan',risug),('ri_spc','Five bowls of spices','paprika turmeric cumin market moroccan',rispc)])
add12(DN,'Bathroom',[('ri_tub','Polished plaster tub with a tile rim','bathtub riad courtyard',ritub),('ri_wsh','Washstand with a beaten brass bowl','sink vanity stars riad courtyard',riwsh,WC8),('ri_toi','Toilet with a painted tank','water closet cedar seat riad courtyard',ritoi),('ri_shw','Shower with green and white tile','brass rose riad courtyard',rishw),('ri_stn','Bathing stool, copper bucket and bowl','steam bath soap riad courtyard',ristn)])
add12(DN,'Little things',[('ri_jar','Tall clay oil jar','urn olive pot riad courtyard',rijar),('ri_ja2','Green glazed jar','vase pot riad courtyard',lambda:rijar(1)),('ri_slp','Soft pointed slippers','yellow leather shoes moroccan',rislp,LE8),('ri_box','Inlaid keepsake box','jewelry stars shell riad courtyard',ribox,WC8)])
add12(DN,'Garden',[('ri_org','Orange tree in a glazed pot','citrus plant courtyard riad',ribig),('ri_olv','Olive tree in a clay pot','plant courtyard riad',lambda:ribig(1)),('ri_btb','Iron table with a cut tile top','bistro mosaic patio round riad courtyard',ritbt),('ri_bch','Iron chair with a tile seat','bistro mosaic patio riad courtyard',richr),('ri_fnt','Star fountain with a marble bowl','water basin tile courtyard riad',rifnt),('ri_awn','Striped sun shade on four poles','canopy tent terrace roof riad courtyard',riawn)])
add12(DN,'Fences',[('ri_grl','Panel of turned screen work','lattice balcony privacy riad courtyard',rigrl,WC8)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drria'+x_+('_o' if o_ else ''),'Cedar door with brass studs and a painted arch' if not(j_ or o_) else '','moroccan star courtyard riad doorway door' if not(j_ or o_) else '','d','Doors',OO(ridor,j_,bool(o_)),WC8))
_h=[('linen','ban bn2 cor arm cha pil pl2 bed bd2 day'),('leather','puf pf2 slp'),('walnut','stl tea din sid des arc che buf bks nst drs scr shl mir fri bs1 bs2 isl upr wsh box grl')]
for _m,_l in _h:KM38.update({'ri_'+i:_m for i in _l.split()})
KM38.update({'drria'+x_+o_:'walnut' for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(ri_lan=(0,1.8),ri_ln2=(0,1.2),ri_chd=(0,2.2),ri_cei=(0,1.5),ri_sco=(0,.8),ri_tbl=(0,.8),ri_flo=(0,.8),ri_fl2=(0,.5),ri_cnd=(0,.35),ri_fir=(0,.7))
add12(DN,'Music',[('ri_lut','Lute on a stand','stringed instrument music moroccan',rilut),('ri_drm','Goblet drum and frame drum','percussion music moroccan',ridrm)])
