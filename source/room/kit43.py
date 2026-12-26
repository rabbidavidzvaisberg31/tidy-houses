"""Made for the storybook castle of 1886 (runs in kit2's namespace, after kit42): painted oak with gold lines, birds and lilies on panels, little battlements and towers, stars, crowns, iron and copper. All our own drawing."""
BLU,RD3,GD3,GN3,IV3=(.13,.22,.46),(.46,.12,.12),(.86,.64,.26),(.14,.32,.24),(.93,.87,.74);WN3=(.50,.33,.20);WD3=(.36,.22,.13);IR3=(.085,.080,.080);ST3=(.70,.66,.58);CP3=(.80,.44,.26)
FT3=['#7a2430','#2a437e','#2c5a47','#a6752e','#5b3a66','#d9c9a4'];PT3=['#2a437e','#7a2430','#2c5a47','#d9c69a','#4b3b63'];WT3=['#ffffff','#d2a57a','#8a6248','#5c4436']
def star3(m,x,y,z,r,C=GD3,mat='brass',n=6,k=.44,t=.006,a0=0,**q):upr(m,mat,[((r if i%2==0 else r*k)*np.sin(a0+i*pi/n),(r if i%2==0 else r*k)*np.cos(a0+i*pi/n)) for i in range(2*n)][::-1],z,t,C,.002,c=(x,y,0),**q)
def pnl3(m,p,w,h,x,y,z,**k):quad(m,'pic_'+p,w,h,(x,y+h/2,z),uv=1,**k)   # a painted picture panel, y is the under side
def cren3(m,mat,w,d,x,y,z,C,n=5,h=.05,t=.022,sides=True):   # little battlements round the top of a piece
    e=w/(2*n-1);[bv2(m,mat,e,h,t,x-w/2+e*(2*i+.5),y,z+d/2-t/2,C,r=.003) for i in range(n)]
    if sides:
        q=max(1,int(round((d-e)/(2*e))));f=(d-e)/q if q else d;[bv2(m,mat,t,h,e,x+s*(w/2-t/2),y,z+d/2-e/2-f*i,C,r=.003) for s in(-1,1) for i in range(1,q+1)]
def tw3(m,x,z,r,y0,y1,C=WN3,mat='oak',cone=BLU,h=.16,win=True):   # a small round tower with a pointed cap
    L(m,mat,[(0,y0),(r,y0),(r,y1-.05),(r+.012,y1-.035),(r+.012,y1),(0,y1)],(x,0,z),C,n=20);L(m,'gloss',[(0,y1),(r+.022,y1),(r*.55,y1+h*.45),(.006,y1+h),(0,y1+h)],(x,0,z),cone,n=20);S(m,'brass',.010,(x,y1+h+.006,z),GD3,n=9)
    if win:[bv2(m,'gloss',.016,.042,.004,x,y,z+r-.001,(.95,.78,.36),r=.002) for y in np.arange(y0+.10,y1-.10,.17)]
def fig3(m,p,r,C,mat='oak',n=9,k=4):T(m,mat,p,r,n,C,k=k)
def vel3(m,A,B,C=(1,1,1),mat='velvet',folds=9,amp=.022,nv=10,pinch=None):   # cloth hanging between two curves; pinch: (height share, narrowing)
    nu=folds*8;u=np.linspace(0,1,nu+1);a=np.array([A(t) for t in u],float);b=np.array([B(t) for t in u],float);P=[]
    d=np.gradient(b,axis=0);nn=np.c_[d[:,2],0*u,-d[:,0]];nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
    for v in np.linspace(0,1,nv+1):
        p=a+(b-a)*v
        if pinch:c_=p.mean(0);k=1-pinch[1]*np.exp(-((v-pinch[0])/.13)**2);p=c_+(p-c_)*np.array([k,1,k])
        P.append(p+nn*(amp*(.45+.55*v)*np.sin(u*folds*2*pi))[:,None])
    V=np.concatenate(P);w=nu+1;F=np.array([[[i*w+j,i*w+j+1,(i+1)*w+j+1],[i*w+j,(i+1)*w+j+1,(i+1)*w+j]] for i in range(nv) for j in range(nu)]).reshape(-1,3);N=smooth(V,F);U=np.c_[np.tile(u*2,nv+1),V[:,1]]
    m.add(mat,np.r_[V+N*.002,V-N*.002],np.r_[F,F[:,::-1]+len(V)],np.r_[U,U],C,np.r_[N,-N])
def flm3(m,x,y,z,h=.05,r=.011):L(m,'glow',[(0,0),(r*.8,h*.16),(r,h*.36),(r*.35,h*.78),(0,h)],(x,y,z),(1.,.76,.36),n=9,sm=2)
def cnd3(m,x,y,z,h=.10,r=.012):cyl2(m,'white',r,h,x,y,z,(.95,.90,.78),n=12);flm3(m,x,y+h+.004,z)
def crw3(m,R,y,h,C=GD3,mat='brass',n=8,x=0,z=0,balls=True):   # an open crown standing on y
    k=n*6;a=np.linspace(0,2*pi,k+1);t=(np.arange(k+1)%6)/6.;top=y+h*(.42+.58*np.abs(1-2*t)**1.3);ro=R*(1+.12*(top-y)/h);V=np.r_[np.c_[x+R*np.sin(a),np.full(k+1,y),z+R*np.cos(a)],np.c_[x+ro*np.sin(a),top,z+ro*np.cos(a)]];j=np.arange(k);F=np.r_[np.c_[j,j+1,j+k+2],np.c_[j,j+k+2,j+k+1]];N=np.r_[np.c_[np.sin(a),0*a,np.cos(a)]]*1.;N=np.r_[N,N];U=np.r_[np.c_[a*R,0*a],np.c_[a*R,top-y]]
    m.add(mat,V,F,U,C,N);m.add(mat,V-N*.004,F[:,::-1],U,C,-N);[ring(m,mat,R+.002,.006,(x,y+q,z),C,n=36,q=6) for q in(.004,h*.26)]
    if balls:[S(m,mat,.011,(x+R*1.12*np.sin(i*2*pi/n),y+h+.006,z+R*1.12*np.cos(i*2*pi/n)),C,n=8) for i in range(n)];[S(m,'gloss',.010,(x+(R+.006)*np.sin((i+.5)*2*pi/n),y+h*.14,z+(R+.006)*np.cos((i+.5)*2*pi/n)),((.60,.06,.08),(.08,.18,.52),(.08,.38,.20))[i%3],n=8) for i in range(n)]
def ftr3(m,w,d,h,r=.026,C=WN3,x=0,z=0):[L(m,'oak',[(0,0),(r*.7,0),(r*1.1,.03),(r*.6,.05),(r*1.1,h*.45),(r*.7,h-.05),(r*1.2,h-.03),(r*1.2,h),(0,h)],(x+a*w/2,0,z+b*d/2),C,n=14,sm=2) for a in(-1,1) for b in(-1,1)]
def drg3(m,s=1.,mat='ceramic',C=(.42,.56,.40),B_=(.78,.66,.40),W=(.56,.24,.16),x=0,y=0,z=0):   # a little dragon asleep: chin on its paws, wings folded, tail curled round
    v=lambda a,b,c:(x+a*s,y+b*s,z+c*s);q_=lambda l:[k*s for k in l]
    S(m,mat,.110*s,v(-.02,.078,-.02),C,sy=.72,sx=1.18,n=24);[S(m,mat,.062*s,v(a,.050,b),C,sy=.80,n=16) for a,b in((-.10,.040),(.045,.055),(-.105,-.060))]
    limb(m,mat,[v(.05,.105,-.02),v(.125,.130,.005),v(.155,.110,.060),v(.120,.080,.100)],q_([.125,.090,.078,.072]),None,C,up=(0,1,0),k=6,n=14)
    limb(m,mat,[v(.150,.085,.075),v(.100,.078,.110),v(.050,.060,.128),v(.012,.050,.136)],q_([.060,.094,.066,.050]),q_([.056,.080,.050,.036]),C,up=(0,1,0),k=6,n=14);[S(m,mat,.0085*s,v(.018,.068,.136+q*.013),C,n=8) for q in(-1,1)]
    limb(m,mat,[v(-.09,.055,-.08),v(-.175,.040,-.045),v(-.195,.030,.045),v(-.130,.024,.120),v(-.040,.020,.170),v(.050,.016,.185)],q_([.110,.076,.060,.046,.032,.016]),None,C,up=(0,1,0),k=7,n=12);slab(m,mat,[(x+(.045+a)*s,z+(.186+b)*s) for a,b in((0,-.008),(.028,-.030),(.075,.002),(.026,.028),(0,.008))],y+.008*s,.014*s,B_,.003*s)
    [limb(m,mat,[v(.035,.026,.085+q*.0),v(-.005,.018,.110+q*.022),v(-.030,.016,.124+q*.030)],q_([.050,.036,.030]),None,C,k=4,n=10) for q in(-1,1)]
    for q in(-1,1):
        T(m,mat,[v(.112,.105,.110+q*.026),v(.142,.128,.108+q*.034),v(.172,.134,.104+q*.036)],.0085*s,7,B_,k=4);T(m,'black',[v(.084,.100,.112+q*.034),v(.072,.092,.119+q*.034),v(.060,.090,.124+q*.029)],.0026*s,5,(.05,.05,.05),k=4)
        b=np.array(v(.02,.120,-.02+q*.050));Q=[(0,0),(-.050,.062),(-.130,.050),(-.105,.022),(-.165,.004),(-.112,-.012),(-.130,-.044),(-.055,-.032)];o=M();upr(o,mat,[(a*s,c_*s) for a,c_ in Q][::-1],-.005*s,.010*s,W,.003*s);[limb(o,mat,[(0,0,.004*s),(a*.5*s,c_*.55*s+.004*s,.007*s),(a*s,c_*s,.005*s)],q_([.013,.010,.005]),None,B_,k=3,n=7) for a,c_ in((-.050,.062),(-.130,.050),(-.165,.004),(-.130,-.044))];m.merge(o,tuple(b),rx=-q*.62)
    R_=np.array(curve([v(.150,.158,.030),v(.110,.176,-.005),v(.040,.160,-.020),(v(-.040,.158,-.020)),v(-.100,.120,-.050),v(-.170,.078,-.050),v(-.200,.058,.020),v(-.165,.050,.090),v(-.100,.042,.140)],6));l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R_,axis=0),axis=1))]
    for k in range(13):
        p=np.array([np.interp((k+.5)/13*l[-1],l,R_[:,c]) for c in range(3)]);h=(.034-.0014*k)*s;d=np.array([np.interp(min(1,(k+.6)/13)*l[-1],l,R_[:,c])-np.interp(max(0,(k+.4)/13)*l[-1],l,R_[:,c]) for c in range(3)]);a=np.arctan2(-d[2],d[0]);o=M();upr(o,mat,[(-h*.62,-.012*s),(h*.62,-.012*s),(-h*.15,h)],-.004*s,.008*s,B_,.002*s);m.merge(o,tuple(p),ry=a)
def case3(m,w,h,d,y=.08,C=WN3,top=True):
    bv2(m,'oak',w-.03,y,d-.03,0,0,0,WD3,r=.004);bv2(m,'oak',w,h-y,d-.02,0,y,-.01,C,r=.004,uvrot=False)
    if top:bv2(m,'oak',w+.05,.030,d+.03,0,h,0,C,r=.008);bv2(m,'brass',w+.03,.008,d+.015,0,h-.012,0,GD3,r=.002)
def door3(m,w,h,x,y,z,pic=None,C=BLU,k=0):   # a frame with gold lines round a painted field
    bv2(m,'oak',w,h,.020,x,y,z,WN3,r=.003,uvrot=True);bv2(m,'brass',w-.075,h-.075,.006,x,y+.0375,z+.010,GD3,r=.002)
    if pic:pnl3(m,pic,w-.095,h-.095,x,y+.0475,z+.0145)
    else:bv2(m,'gloss',w-.095,h-.095,.006,x,y+.0475,z+.011,C,r=.002);star3(m,x,y+h/2,z+.014,min(w,h)*.24)
    if k:X=x+k*(w/2-.020);T(m,'brass',[(X,y+h/2-.04,z+.010),(X,y+h/2-.03,z+.034),(X,y+h/2+.03,z+.034),(X,y+h/2+.04,z+.010)],.005,6,GD3,k=3)
# ---------- seats
def csthr():
    m=M();w,d,h=.68,.62,.44;[bv2(m,'oak',.06,h if z>0 else 1.36,.06,s*(w/2-.03),0,z*(d/2-.03),WN3) for s in(-1,1) for z in(-1,1)];[bv2(m,'oak',w-.10,.09,.04,0,h-.10,z*(d/2-.03),WN3) for z in(-1,1)];[bv2(m,'oak',.04,.09,d-.10,s*(w/2-.03),h-.10,0,WN3) for s in(-1,1)];bv2(m,'brass',w-.12,.010,.006,0,h-.055,d/2-.008,GD3,r=.002);[bv2(m,'oak',.05,.04,d-.10,s*(w/2-.03),.10,0,WD3) for s in(-1,1)]
    cush(m,w-.09,d-.07,.09,(0,h+.02,.01),'velvet',rx=0) if 0 else BW(m,'velvet',w-.08,.09,d-.08,(0,h+.025,.005),r=.03,seg=.06,puff=.02)
    for s in(-1,1):bv2(m,'oak',.055,.24,.055,s*(w/2-.03),h,d/2-.03,WN3);bv2(m,'oak',.075,.035,d-.02,s*(w/2-.03),h+.23,.0,WN3,r=.012);S(m,'brass',.034,(s*(w/2-.03),h+.285,d/2-.04),GD3,n=16);S(m,'brass',.030,(s*(w/2-.03),1.385,-d/2+.03),GD3,n=16)
    z=-d/2+.03;bv2(m,'oak',w-.11,.80,.022,0,h+.06,z,WD3);BW(m,'velvet',w-.16,.46,.05,(0,h+.33,z+.030),r=.022,seg=.06,puff=.012);upr(m,'oak',[(-w/2+.05,1.30),(w/2-.05,1.30),(w/2-.05,1.36),(.16,1.42),(0,1.60),(-.16,1.42),(-w/2+.05,1.36)],z-.018,.036,WN3,.006);upr(m,'gloss',[(-w/2+.10,1.04),(w/2-.10,1.04),(w/2-.10,1.34),(0,1.52),(-w/2+.10,1.34)],z+.014,.008,BLU,.002);star3(m,0,1.25,z+.021,.115);[star3(m,s*.17,1.15,z+.021,.035,n=4,k=.36) for s in(-1,1)];[star3(m,s*.17,1.32,z+.021,.028,n=4,k=.36) for s in(-1,1)];S(m,'brass',.030,(0,1.63,z),GD3,n=14);return m
def cssof(w=1.76):   # a settle with three painted panels under a row of battlements
    m=M();d,h=.72,.42;ftr3(m,w-.08,d-.08,h-.08,.028);bv2(m,'oak',w,.09,d,0,h-.10,0,WN3);bv2(m,'brass',w-.06,.010,.006,0,h-.06,d/2-.001,GD3,r=.002);n=2 if w<1.5 else 3;e=(w-.16)/n
    [BW(m,'velvet',e-.006,.13,d-.14,((i-(n-1)/2)*e,h+.055,.035),r=.045,seg=.07,puff=.02) for i in range(n)];[BW(m,'velvet',e-.02,.34,.13,((i-(n-1)/2)*e,h+.29,-d/2+.15),r=.05,seg=.07,puff=.02,rx=-.12) for i in range(n)]
    z=-d/2+.03;bv2(m,'oak',w-.04,.86,.03,0,h,z,WN3,uvrot=False)
    for i in range(n):x=(i-(n-1)/2)*e;bv2(m,'brass',e-.07,.27,.005,x,h+.52,z+.014,GD3,r=.002);bv2(m,'gloss',e-.086,.254,.006,x,h+.528,z+.0155,(BLU,GN3,BLU)[i%3],r=.002);star3(m,x,h+.655,z+.020,.085);[star3(m,x+s*(e*.28),h+.655,z+.020,.034,n=4,k=.36) for s in(-1,1)]
    bv2(m,'oak',w,.04,.06,0,h+.85,z,WN3,r=.006);cren3(m,'oak',w,.05,0,h+.89,z,WN3,n=n*3,h=.06,t=.04,sides=False)
    for s in(-1,1):bv2(m,'oak',.07,.27,.07,s*(w/2-.035),h-.01,d/2-.035,WN3);bv2(m,'oak',.085,.04,d-.02,s*(w/2-.035),h+.25,.0,WN3,r=.012);bv2(m,'oak',.03,.26,d-.10,s*(w/2-.035),h-.01,-.02,WD3);tw3(m,s*(w/2-.02),z,.050,h+.55,h+.98,WN3,h=.17)
    return m
def csarm():   # a round-backed chair of turned spindles
    m=M();R=.36;h=.42;[L(m,'oak',[(0,0),(.022,0),(.030,.06),(.018,.09),(.030,.22),(.022,h-.06),(0,h-.06)],(.27*np.cos(a),0,.27*np.sin(a)),WN3,n=12,sm=2) for a in np.arange(4)*pi/2+pi/4];L(m,'oak',[(0,h-.08),(R-.02,h-.08),(R,h-.06),(R,h-.01),(0,h-.01)],C=WN3,n=44);L(m,'velvet',[(0,h-.01),(R-.05,h-.01),(R-.03,h+.03),(R-.06,h+.075),(R*.5,h+.095),(0,h+.098)],sm=3,n=40)
    A=np.linspace(pi*1.12,pi*-.12,21)*1.;A=np.linspace(-1.25-pi/2+.0,1.25-pi/2,21);f=lambda t,y:(R*.96*np.cos(t),y,R*.96*np.sin(t));limb(m,'oak',[f(t,.80+.02*np.cos(2*(t+pi/2))) for t in A],.075,.05,WN3,up=(0,1,0),k=0,n=10)
    for t in np.linspace(-1.15-pi/2,1.15-pi/2,13):p=f(t,0);L(m,'oak',[(0,h-.02),(.010,h-.02),(.018,h+.08),(.010,h+.12),(.018,h+.20),(.010,h+.35),(0,h+.36)],(p[0],0,p[2]),WD3,n=9,sm=2)
    [S(m,'brass',.030,(f(t,0)[0],.835,f(t,0)[2]),GD3,n=13) for t in(A[0],A[-1])];return m
def csdin():   # a side chair: a pointed back with a star cut in gold
    m=M();w,d,h=.46,.46,.46;ftr3(m,w-.07,d-.07,h-.04,.021);bv2(m,'oak',w-.02,.055,d-.02,0,h-.07,0,WN3);BW(m,'velvet',w-.03,.075,d-.03,(0,h+.018,0),r=.028,seg=.06,puff=.014);z=-d/2+.035
    o=M();[bv2(o,'oak',.040,.58,.036,s*(w/2-.03),0,0,WN3) for s in(-1,1)];upr(o,'oak',[(-w/2+.01,.40),(w/2-.01,.40),(w/2-.01,.48),(0,.68),(-w/2+.01,.48)],-.012,.026,WN3,.005);upr(o,'gloss',[(-w/2+.05,.425),(w/2-.05,.425),(w/2-.05,.465),(0,.635),(-w/2+.05,.465)],.012,.007,BLU,.002);star3(o,0,.505,.018,.062);[bv2(o,'oak',.028,.36,.018,x,.06,0,WD3) for x in(-.10,0,.10)];bv2(o,'oak',w-.05,.05,.026,0,.05,0,WN3,uvrot=False);S(o,'brass',.017,(0,.695,0),GD3,n=11);m.merge(o,(0,h-.06,z),rx=-.10);return m
def csstl():m=M();h=.46;[limb(m,'oak',[(.09*np.cos(a),h-.03,.09*np.sin(a)),(.15*np.cos(a),h*.5,.15*np.sin(a)),(.19*np.cos(a),0,.19*np.sin(a))],[.045,.040,.032],None,WN3,k=4) for a in np.arange(3)*2.094+pi/2];cyl2(m,'oak',.185,.040,0,h-.04,0,WN3,n=36);ring(m,'brass',.186,.005,(0,h-.02,0),GD3);cyl2(m,'gloss',.165,.003,0,h-.0005,0,RD3,n=36);o=M();star3(o,0,0,0,.135,t=.003,n=8);m.merge(o,(0,h+.002,0),rx=-pi/2);return m
def csbnc(w=1.40):m=M();h=.44;d=.40;[bv2(m,'oak',.05,h-.05,d-.05,s*(w/2-.14),0,0,WN3) for s in(-1,1)];[bv2(m,'oak',.08,.05,d+.02,s*(w/2-.14),0,0,WD3) for s in(-1,1)];bv2(m,'oak',w-.24,.10,.026,0,.13,0,WD3,uvrot=False);bv2(m,'oak',w,.05,d,0,h-.05,0,WN3,r=.010);BW(m,'velvet',w-.06,.07,d-.03,(0,h+.034,0),r=.028,seg=.07,puff=.014);[fring2(m,-.17,.17,h+.01,s*(w/2-.02),.07,GD3,12,ax='z') for s in(-1,1)];[star3(m,s*(w/2-.14),.27,.0,.06,t=.004) if 0 else None for s in(-1,1)];return m
def csott():m=M();R,h=.30,.38;L(m,'velvet',[(0,.05),(R-.02,.05),(R,.09),(R,h-.09),(R+.012,h-.05),(R-.04,h-.004),(R*.5,h+.014),(0,h+.016)],sm=3,n=44);[cyl2(m,'oak',.026,.05,.21*np.cos(a),0,.21*np.sin(a),WD3,n=12) for a in np.arange(4)*pi/2+.78];[ring(m,'cord',R+.006,.009,(0,y,0),GD3) for y in(.10,h-.09)];[(T(m,'cord',[(R*1.03*np.cos(a),h-.09,R*1.03*np.sin(a)),(R*1.05*np.cos(a),h-.16,R*1.05*np.sin(a))],.006,6,GD3),L(m,'cord',[(0,0),(.018,0),(.013,.05),(.006,.065),(0,.065)],(R*1.05*np.cos(a),h-.225,R*1.05*np.sin(a)),GD3,n=9)) for a in np.arange(10)*2*pi/10];return m
# ---------- tables
def csrnd(R=.92,h=.75):   # the round table: a painted star of eight points
    m=M();L(m,'oak',[(0,h-.055),(R-.03,h-.055),(R,h-.04),(R,h-.010),(R-.010,h-.003),(0,h-.003)],C=WN3,n=72);ring(m,'brass',R-.055,.0035,(0,h-.002,0),GD3,n=72,q=5);cyl2(m,'gloss',R-.10,.0035,0,h-.0035,0,BLU,n=64)
    for r_,C,t in((R-.13,GD3,.0045),(R-.165,RD3,.0055),(R*.50,IV3,.0065),(R*.42,GN3,.0075)):o=M();star3(o,0,0,0,r_,C,'gloss',8,.60,t,pi/8 if r_>.6 else 0);m.merge(o,(0,h-.003,0),rx=-pi/2)
    cyl2(m,'brass',.085,.003,0,h+.0042,0,GD3,n=30);L(m,'oak',[(0,.06),(.17,.06),(.20,.12),(.10,.18),(.085,.24),(.15,.34),(.15,.44),(.085,.52),(.12,.60),(.30,h-.06),(0,h-.05)],C=WN3,n=30,sm=3);[ring(m,'brass',r,.007,(0,y,0),GD3) for r,y in((.095,.215),(.095,.545))]
    for i in range(4):a=i*pi/2+pi/4;c,s=np.cos(a),np.sin(a);limb(m,'oak',[(.08*c,.20,.08*s),(.28*c,.15,.28*s),(.42*c,.05,.42*s),(.52*c,.045,.52*s)],[.10,.085,.075,.085],[.08,.07,.06,.09],WD3,k=5)
    return m
def cslng(w=2.40,d=.90,h=.76):
    m=M();bv2(m,'oak',w,.055,d,0,h-.055,0,WN3,r=.010,uvrot=False);[bv2(m,'oak',.10,.03,d-.06,s*(w/2-.09),h-.083,0,WD3) for s in(-1,1)];bv2(m,'oak',w-.62,.09,.05,0,.17,0,WD3,uvrot=False)
    for s in(-1,1):x=s*(w/2-.34);bv2(m,'oak',.11,.08,d-.10,x,0,0,WD3,r=.012);bv2(m,'oak',.09,.05,d-.20,x,h-.105,0,WD3);[bv2(m,'oak',.075,h-.18,.075,x,.08,z*.20,WN3) for z in(-1,1)];o=M();bv2(o,'gloss',.33,.34,.030,0,0,0,BLU);star3(o,0,.17,.015,.12);star3(o,0,.17,-.021,.12);m.merge(o,(x,.24,0),ry=pi/2);[tw3(m,x,z*.33,.036,.08,.42,WN3,h=.12,win=False) for z in(-1,1)]
    return m
def cscof(w=1.12,d=.60,h=.42):
    m=M();case3(m,w,h,d,.07);n=3;e=(w-.08)/n;[door3(m,e-.012,h-.13,(i-1)*e,.095,d/2-.012,None,(BLU,RD3,BLU)[i]) for i in range(3)];o=M();[bv2(o,'gloss',d-.13,h-.16,.006,0,0,0,GN3) for _ in(0,)];[m.merge(M().merge(o),(s*(w/2-.002),.11,0),ry=s*pi/2) for s in(-1,1)];[ (lambda q:(star3(q,0,0,0,.10),m.merge(q,(s*(w/2+.001),.24,0),ry=s*pi/2)))(M()) for s in(-1,1)];return m
def cssid(R=.21,h=.58):   # a side table like a little round tower
    m=M();L(m,'oak',[(0,0),(R+.03,0),(R+.03,.03),(R,.06),(R,h-.10),(R+.030,h-.07),(R+.030,h-.03),(0,h-.03)],C=WN3,n=40);[bv2(m,'oak',.055,.045,.024,(R+.018)*np.sin(a),h-.030,(R+.018)*np.cos(a),WN3,ry=a) for a in np.arange(12)*pi/6];cyl2(m,'gloss',R+.004,.004,0,h-.030,0,BLU,n=40);o=M();star3(o,0,0,0,.15,t=.003,n=8);m.merge(o,(0,h-.026,0),rx=-pi/2)
    for a in np.arange(6)*pi/3:
        for y,b in((.32,0),(.14,pi/6)):o=M();upr(o,'gloss',[(-.024,0),(.024,0),(.024,.065),(0,.105),(-.024,.065)],0,.006,(.95,.78,.36),.002);bv2(o,'oak',.062,.012,.018,0,-.014,.002,WD3);m.merge(o,((R-.001)*np.sin(a+b),y,(R-.001)*np.cos(a+b)),ry=a+b)
    ring(m,'brass',R+.004,.006,(0,.275,0),GD3);return m
def csdsk(w=1.36,d=.66,h=.76):
    m=M();bv2(m,'oak',w,.04,d,0,h-.04,0,WN3,r=.008,uvrot=False);bv2(m,'gloss',w-.16,.004,d-.24,0,h-.0015,.05,GN3,r=.002)
    for s in(-1,1):x=s*(w/2-.20);bv2(m,'oak',.36,h-.10,d-.06,x,.06,0,WN3);bv2(m,'oak',.38,.06,d-.04,x,0,0,WD3);[door3(m,.34,.205,x,.075+.212*k,d/2-.040,None,(BLU,RD3,BLU)[k],0) for k in range(3)];tw3(m,s*(w/2-.09),-d/2+.09,.070,h,h+.30,WN3,h=.20)
    bv2(m,'oak',w-.52,.09,.03,0,h-.13,d/2-.05,WN3,uvrot=False);z=-d/2+.09;bv2(m,'oak',w-.30,.22,.14,0,h,z,WN3,uvrot=False);[bv2(m,'gloss',.205,.17,.006,(i-1.5)*.245,h+.028,z+.070,(RD3,BLU,BLU,RD3)[i],r=.002) for i in range(4)];[star3(m,(i-1.5)*.245,h+.113,z+.0755,.045) for i in range(4)];cren3(m,'oak',w-.30,.14,0,h+.22,z,WN3,n=7,h=.04,sides=False);return m
def csvnt(w=1.10,d=.46,h=.75):   # a dressing table; the mirror wears a crown
    m=M();ftr3(m,w-.09,d-.09,h-.15,.024);bv2(m,'oak',w,.14,d,0,h-.17,0,WN3,uvrot=False);bv2(m,'gloss',w+.03,.028,d+.03,0,h-.028,0,IV3,r=.008);[door3(m,w/3-.02,.12,(i-1)*w/3,h-.162,d/2-.008,None,(BLU,RD3,BLU)[i]) for i in range(3)];z=-d/2+.06;[L(m,'oak',[(0,0),(.028,0),(.018,.04),(.022,.30),(.014,.60),(.024,.64),(0,.68)],(s*.33,h,z),WN3,n=12,sm=2) for s in(-1,1)]
    Q=[(-.27,.06),(.27,.06),(.27,.50),(.14,.66),(0,.74),(-.14,.66),(-.27,.50)];o=M();upr(o,'oak',[(a*1.13,b+(.035 if b>.4 else -.035)) for a,b in Q],-.016,.026,WN3,.006);upr(o,'brass',[(a*1.04,b+(.010 if b>.4 else -.010)) for a,b in Q],.009,.006,GD3,.002);flatg(o,Q,.0165);crw3(o,.10,.78,.10,n=6);m.merge(o,(0,h,z+.02),rx=-.05);return m
# ---------- storage
def cstop3(m,w,h,d,n):bv2(m,'oak',w+.06,.035,d+.04,0,h,0,WN3,r=.008);bv2(m,'brass',w+.035,.008,d+.02,0,h-.012,0,GD3,r=.002);cren3(m,'oak',w+.05,d+.03,0,h+.035,0,WN3,n=n,h=.06,t=.026)
def csbks(w=1.10,h=1.98,d=.34):
    m=M();y0=.56;bv2(m,'oak',w-.02,.07,d-.02,0,0,0,WD3);bv2(m,'oak',w,y0-.07,d,0,.07,0,WN3,uvrot=False);[door3(m,w/2-.03,y0-.11,s*w/4,.09,d/2-.004,None,(BLU if s<0 else GN3),-s) for s in(-1,1)];[bv2(m,'oak',.04,h-y0,d-.02,s*(w/2-.02),y0,-.01,WN3) for s in(-1,1)];bv2(m,'oak',w-.06,h-y0,.014,0,y0,-d/2+.01,(.20,.13,.09));n=4;g=(h-y0-.04)/n
    for i in range(n+1):bv2(m,'oak',w-.06,.026,d-.03,0,y0+g*i,-.012,WN3,uvrot=False);i<n and bv2(m,'brass',w-.08,.006,.004,0,y0+g*i+.010,d/2-.026,GD3,r=.001)
    g_=rnd(4);PB=[(.42,.10,.10),(.12,.20,.38),(.14,.30,.20),(.52,.36,.16),(.30,.16,.10),(.80,.70,.50)]
    for i in range(n):
        x=-w/2+.05
        while x<w/2-.10:
            t=g_.uniform(.022,.046);hb=g*g_.uniform(.60,.84);C=PB[g_.randint(6)]
            if g_.rand()>.12 and x+t<w/2-.05:BW(m,'leather',t-.002,hb,.17,(x+t/2,y0+g*i+.026+hb/2,-.02),C,r=.004);[bv2(m,'brass',t-.001,.005,.003,x+t/2,y0+g*i+.026+hb*q,.0655,GD3,r=.001) for q in(.18,.80)]
            x+=t
    [tw3(m,s*(w/2-.0),d/2-.04,.045,h-.42,h+.06,WN3,h=.20) for s in(-1,1)];cstop3(m,w-.10,h,d-.02,7);return m
def cswar(w=1.24,h=2.02,d=.60):   # painted wardrobe: birds and lilies, under a steep little roof
    m=M();case3(m,w,h-.30,d,.10);y=.42;[door3(m,w/2-.012,h-.30-y-.03,s*w/4,y,d/2-.012,'csbrd' if s<0 else 'csllb',BLU,-s) for s in(-1,1)];[door3(m,w/2-.012,.28,s*w/4,.125,d/2-.012,None,(BLU,RD3)[s>0]) for s in(-1,1)];o=M();H=h-.27;R_=[(-d/2-.02,H),(d/2+.02,H),(.05,h+.16),(-.05,h+.16)];upr(o,'gloss',R_,-w/2-.0,w,BLU,.006);m.merge(o,(0,0,0),ry=-pi/2)
    for r in range(5):y_=H+.03+.075*r;q=(d/2+.02)-(d/2-.03)*(y_-H)/(h+.16-H);bv2(m,'brass',w+.004,.005,2*q+.004,0,y_,0,GD3,r=.001) if 0 else None
    bv2(m,'brass',w+.02,.022,.12,0,h+.155,0,GD3,r=.006);[tw3(m,s*(w/2+.0),d/2-.03,.055,.10,h-.18,WN3,h=.30) for s in(-1,1)];[star3(m,(i-1.5)*.26,h-.10,.0,.05,t=.004,rx=0) if 0 else None for i in range(4)];return m
def csdrs(w=1.16,h=.88,d=.48):m=M();case3(m,w,h,d,.09);rows=3;H_=(h-.12)/rows;[door3(m,w/2-.012,H_-.012,s*w/4,.105+j*H_,d/2-.012,None,((BLU,RD3),(RD3,BLU),(BLU,RD3))[j][s>0]) for s in(-1,1) for j in range(rows)];return m
def csnst():m=M();w,h,d=.46,.60,.40;case3(m,w,h,d,.07);door3(m,w-.02,.15,0,.415,d/2-.012,None,RD3);door3(m,w-.02,.32,0,.085,d/2-.012,'csllb',BLU,1);return m
def csche(w=.96,d=.52,h=.60):   # a domed chest bound in iron
    m=M();b=.34;[bv2(m,'oak',w,b/3-.002,d,0,.03+b/3*i,0,(WN3,WD3,WN3)[i],r=.006,uvrot=False) for i in range(3)];[bv2(m,'oak',.10,.03,d+.01,s*(w/2-.12),0,0,WD3) for s in(-1,1)];n=8;r=d/2+.004
    for i in range(n):
        a0,a1=pi*i/n,pi*(i+1)/n;P=[(r*np.cos(a),b+.035+(h-b-.035)*np.sin(a)) for a in(a0,a1)];c=((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2);l=np.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1]);BW(m,'oak',w,l+.004,.026,(0,c[1]-.010*np.sin((a0+a1)/2),c[0]-.012*np.cos((a0+a1)/2)),(WN3,WD3)[i%2],r=.004,rx=-(np.arctan2(P[1][0]-P[0][0],P[1][1]-P[0][1])*-1) if 0 else np.arctan2(P[1][0]-P[0][0],P[1][1]-P[0][1]),uvrot=False)
    for s in(-1,1):o=M();upr(o,'oak',[(-r+.02,b+.03),(r-.02,b+.03)]+[((r-.02)*np.cos(a),b+.03+(h-b-.055)*np.sin(a)) for a in np.linspace(0,pi,13)[1:-1]],-.010,.02,WD3,.003);m.merge(o,(s*(w/2-.012),0,0),ry=pi/2)
    for x in(-w/2+.03,-.20,.20,w/2-.03):
        P=[(x,.03,d/2+.006),(x,b+.03,d/2+.007)]+[(x,b+.035+(h-b-.028)*np.sin(a),(r+.006)*np.cos(a)) for a in np.linspace(.05,pi-.05,13)]+[(x,b+.03,-d/2-.007),(x,.03,-d/2-.006)];limb(m,'black',P,.050,.010,IR3,up=(1,0,0),k=0,n=8);[S(m,'black',.009,(x,y,d/2+.013),IR3,n=7) for y in(.08,.18,.28)]
    bv2(m,'brass',.11,.14,.012,0,b-.07,d/2+.004,GD3,r=.012);cyl2(m,'black',.013,.006,0,b+.005,d/2+.012,IR3,n=12,rx=pi/2);bv2(m,'black',.009,.034,.004,0,b-.045,d/2+.015,IR3);[T(m,'black',[(s*(w/2+.006),b-.05,-.07),(s*(w/2+.045),b-.09,-.05),(s*(w/2+.045),b-.09,.05),(s*(w/2+.006),b-.05,.07)],.009,8,IR3,k=5) for s in(-1,1)];return m
def cscup(w=1.56,h=.94,d=.50):   # sideboard: lilies on the doors, a rail of battlements behind
    m=M();case3(m,w,h,d,.09);e=(w-.03)/4;[door3(m,e-.012,h-.33,(i-1.5)*e,.11,d/2-.012,('csllb','csbrd','csbrd','csllb')[i],BLU,1 if i%2==0 else -1) for i in range(4)];[door3(m,w/2-.012,.17,s*w/4,h-.21,d/2-.012,None,RD3) for s in(-1,1)];z=-d/2+.02;bv2(m,'oak',w,.22,.03,0,h+.03,z,WN3,uvrot=False);[star3(m,(i-3)*.21,h+.13,z+.016,.045) for i in range(7)];cren3(m,'oak',w,.03,0,h+.25,z,WN3,n=9,h=.05,t=.03,sides=False);[tw3(m,s*(w/2-.02),z,.045,h+.03,h+.34,WN3,h=.17) for s in(-1,1)];return m
# ---------- beds
def bdcl3(m,w,l,h,C=(1,1,1),z0=0,mat='velvet',P_=(.95,.93,.88)):   # mattress, cover, pillows
    BW(m,'cotton',w-.02,.22,l-.02,(0,h+.11,z0),P_,r=.05,seg=.12,puff=.006);BW(m,mat,w+.03,.20,l*.70,(0,h+.145,z0+l*.15),C,r=.05,seg=.10,puff=.010,wr=.004);BW(m,'cotton',w+.035,.05,.20,(0,h+.232,z0-l*.19),P_,r=.022,seg=.10,puff=.006);n=2 if w>1.2 else 1;[cush(m,min(.68,w-.12),.17,.42,((i-(n-1)/2)*(w/n),h+.31,z0-l/2+.27),'cotton',C=P_,puff=.05,rx=.18) for i in range(n)]
def csbed(w=1.60,l=2.06):   # drapes fall from a gold crown on the wall
    m=M();h=.34;zb=-l/2;bv2(m,'oak',w+.06,h-.10,l+.02,0,.10,.0,WN3,uvrot=False);ftr3(m,w-.04,l-.10,.12,.036);bdcl3(m,w,l,h,z0=.02);z=zb-.02
    bv2(m,'oak',w+.14,1.12,.05,0,.06,z,WN3,uvrot=False);[pnl3(m,p,.40,.57,x,.62,z+.027) for p,x in(('csllb',-.50),('csbrd',0),('csllb',.50))];[bv2(m,'brass',.42,.59,.004,x,.61,z+.024,GD3,r=.002) for x in(-.50,0,.50)];cren3(m,'oak',w+.14,.05,0,1.18,z,WN3,n=9,h=.06,t=.05,sides=False);[tw3(m,s*(w/2+.07),z+.01,.055,0,1.26,WN3,h=.24) for s in(-1,1)]
    bv2(m,'oak',w+.10,.50,.05,0,.06,l/2+.03,WN3,uvrot=False);[door3(m,w/3-.01,.30,(i-1)*w/3,.16,l/2+.056,None,(BLU,RD3,BLU)[i]) for i in range(3)];[tw3(m,s*(w/2+.05),l/2+.03,.050,0,.60,WN3,h=.17) for s in(-1,1)]
    Y=2.12;cz=zb+.27;a=lambda t:np.array([.24*np.sin(t),Y,cz+.24*np.cos(t)]);cyl2(m,'oak',.25,.05,0,Y-.02,cz,WN3,n=36);crw3(m,.255,Y+.02,.17,n=8,z=cz);bv2(m,'oak',.10,.05,.30,0,Y-.04,zb+.12,WN3)
    for s in(-1,1):
        A=lambda t,s=s:a(s*(.18+(pi-.26)*t));B=lambda t,s=s:np.array([s*(w/2+.11-.05*t),.10,zb+.72-.66*t]);vel3(m,A,B,(1,1,1),folds=7,amp=.024,nv=14,pinch=(.56,.42));p=(np.array(a(s*1.5))*.44+B(.5)*.56);ring(m,'cord',.105,.012,(p[0],p[1],p[2]),GD3,n=20,q=6)
    vel3(m,lambda t:np.array([.16-.32*t,Y,zb+.045]),lambda t:np.array([(w/2+.02)*(1-2*t),1.16,zb+.03]),(.82,.82,.82),folds=9,amp=.012,nv=8);return m
def cstow(w=1.04,l=2.04):   # a child's bed in a small castle
    m=M();SC=(1,1,1);h=.30;wall=.10;X=w/2+wall/2+.02;H_=.62
    bv2(m,'gloss',w+.06,h,l,0,0,0,(.55,.55,.55),uvrot=False);bdcl3(m,w-.04,l-.10,h,(.62,.70,.95),mat='cotton')
    def wl(x0,z0,x1,z1,y1):
        al=abs(x1-x0)>abs(z1-z0);L_=max(abs(x1-x0),abs(z1-z0));c=((x0+x1)/2,(z0+z1)/2);bv2(m,'gloss',L_ if al else wall,y1,wall if al else L_,c[0],0,c[1],SC,r=.008,uvrot=False);n=max(2,round(L_/.24));[bv2(m,'gloss',L_/n*.55 if al else wall,.075,wall if al else L_/n*.55,c[0]+((i-(n-1)/2)*L_/n if al else 0),y1,c[1]+(0 if al else (i-(n-1)/2)*L_/n),SC,r=.008) for i in range(n)]
        for i in range(int(y1/.14)):bv2(m,'gloss',(L_ if al else wall)+.003,.004,(wall if al else L_)+.003,c[0],.14*(i+1)-.02,c[1],(.60,.60,.60),r=.001)
    wl(-X,-l/2,-X,l/2,H_);wl(X,-l/2,X,-.30,H_);wl(X,.42,X,l/2,H_);wl(-X,l/2+.03,X,l/2+.03,H_);wl(-X,-l/2-.03,X,-l/2-.03,1.02)
    for x,z,y1 in((-X,-l/2-.03,1.36),(X,-l/2-.03,1.36),(-X,l/2+.03,.86),(X,l/2+.03,.86)):
        L(m,'gloss',[(0,0),(.165,0),(.165,.03),(.150,.05),(.150,y1-.12),(.178,y1-.07),(.178,y1),(0,y1)],(x,0,z),SC,n=28);L(m,'gloss',[(0,y1),(.200,y1),(.10,y1+.17),(.010,y1+.40),(0,y1+.40)],(x,0,z),RD3,n=28);S(m,'brass',.018,(x,y1+.41,z),GD3,n=10);T(m,'brass',[(x,y1+.40,z),(x,y1+.56,z)],.004,5,GD3);upr(m,'cotton',[(0,0),(.12,-.035),(0,-.07)],z,.004,(.92,.74,.24),.001,c=(x+.003,y1+.55,0))
        for k in range(4):
            a=k*pi/2+.0;[(lambda o:(upr(o,'glow' if 0 else 'gloss',[(-.026,0),(.026,0),(.026,.07),(0,.115),(-.026,.07)],0,.006,(.95,.78,.36),.002),m.merge(o,(x+.1495*np.sin(a),y,z+.1495*np.cos(a)),ry=a)))(M()) for y in np.arange(.36,y1-.20,.36)]
    [bv2(m,'gloss',.22,.13+.13*k,.24,X+.17,0,-.06+.0*k+(.24*(k-.0) if 0 else 0)+(.0),SC) if 0 else None for k in(0,)];[bv2(m,'gloss',.22 if k else .22,.12+.12*k,.42,X+.16+.22*(1-k),0,.06,(.86,.86,.86),r=.008) for k in(0,1)];o=M();upr(o,'gloss',[(-.62,1.04),(.62,1.04),(0,1.04)],0,.01,BLU) if 0 else None
    star3(m,0,.80,-l/2+.022,.13);[star3(m,s*.30,.80,-l/2+.022,.06) for s in(-1,1)];return m
# ---------- lights
def cschd(R=.46,H=1.15,n=12):   # a gold crown full of candles on three chains
    m=M();y=-H;cyl2(m,'black',.06,.025,0,-.025,0,IR3,n=20);T(m,'black',[(0,-.02,0),(0,-.24,0),(0,-.42,0)],.007,6,IR3);ring(m,'black',.04,.007,(0,-.44,0),IR3,rx=pi/2);[T(m,'black',[(0,-.47,0),(R*.5*np.sin(a),(y-.47)/2,R*.5*np.cos(a)),(R*np.sin(a),y+.03,R*np.cos(a))],.005,5,IR3) for a in np.arange(3)*2.094];crw3(m,R,y-.10,.20,n=n)
    for i in range(n):a=(i+.5)*2*pi/n;x,z=(R+.055)*np.sin(a),(R+.055)*np.cos(a);T(m,'brass',[(R*np.sin(a),y-.05,R*np.cos(a)),((R+.04)*np.sin(a),y-.065,(R+.04)*np.cos(a)),(x,y-.03,z)],.007,6,GD3,k=3);L(m,'brass',[(0,0),(.012,0),(.026,.012),(.026,.018),(0,.014)],(x,y-.03,z),GD3,n=14);cnd3(m,x,y-.016,z,.085)
    return m
def cslan(R=.17,drop=.55,hang=True):   # a star of colored glass
    m=M();y=-drop
    if hang:cyl2(m,'black',.05,.022,0,-.022,0,IR3,n=18);T(m,'black',[(0,-.02,0),(0,(y+R)/2,0),(0,y+R*1.0,0)],.005,6,IR3)
    phi=(1+5**.5)/2;V0=np.array([(0,s,t*phi) for s in(-1,1) for t in(-1,1)]+[(s,t*phi,0) for s in(-1,1) for t in(-1,1)]+[(t*phi,0,s) for s in(-1,1) for t in(-1,1)],float);V0/=np.linalg.norm(V0[0]);C8=[(1.,.42,.04),(.72,.05,.03),(.04,.16,.72),(.05,.42,.10)];k=0
    for i in range(12):
        for j in range(i+1,12):
            for l in range(j+1,12):
                a,b,c=V0[i],V0[j],V0[l]
                if max(np.linalg.norm(a-b),np.linalg.norm(b-c),np.linalg.norm(a-c))>1.1:continue
                n_=(a+b+c);n_/=np.linalg.norm(n_);t=n_*R*1.25;P=[a*R*.56,b*R*.56,c*R*.56];col=C8[k%4];k+=1
                for p,q in((0,1),(1,2),(2,0)):
                    T_=np.array([P[p],P[q],t]);nn=np.cross(T_[1]-T_[0],T_[2]-T_[0]);F=np.array([[0,1,2]]);nn=nn/np.linalg.norm(nn)
                    if nn@T_.mean(0)<0:F=F[:,::-1];nn=-nn
                    m.add('glow',T_+[0,y,0],F,T_[:,:2],col,np.tile(nn,(3,1)))
                [T(m,'black',[tuple(p+[0,y,0]),tuple(t+[0,y,0])],.0026,4,IR3) for p in P]
    return m
def cscei():   # the same star, low under a ceiling
    m=M();m.merge(cslan(.15,.20,False),(0,0,0));cyl2(m,'black',.11,.018,0,-.018,0,IR3,n=26);return m
def cssco():   # an iron arm that ends in a leaf holds a lantern
    m=M();bv2(m,'black',.07,.24,.014,0,-.12,.007,IR3,r=.006);star3(m,0,.075,.014,.030);T(m,'black',[(0,.03,.012),(0,.10,.09),(0,.09,.19),(0,.03,.215),(0,.02,.18)],.009,7,IR3,k=6);T(m,'black',[(0,-.08,.012),(0,-.03,.08),(0,.07,.12)],.007,6,IR3,k=5);T(m,'black',[(0,.03,.215),(0,-.02,.215),(0,-.035,.215)],.004,5,IR3);y=-.045
    L(m,'black',[(0,0),(.012,0),(.060,-.05),(.066,-.06),(0,-.06)][::-1],(0,y,.215),IR3,n=6);L(m,'glow',[(0,0),(.040,0),(.056,.13),(0,.13)],(0,y-.19,.215),(1.,.80,.46),n=6);[T(m,'black',[(.0425*np.sin(a),y-.19,.215+.0425*np.cos(a)),(.058*np.sin(a),y-.06,.215+.058*np.cos(a))],.004,4,IR3) for a in np.arange(6)*pi/3];L(m,'black',[(0,-.03),(.014,-.024),(.046,0),(0,0)],(0,y-.19,.215),IR3,n=6);return m
def cstor(h=1.62):   # a standing torch: a flame of glass in an iron basket
    m=M();[limb(m,'black',[(0,.16,0),(.10*np.cos(a),.12,.10*np.sin(a)),(.19*np.cos(a),.02,.19*np.sin(a)),(.23*np.cos(a),.010,.23*np.sin(a))],.022,.014,IR3,k=5) for a in np.arange(3)*2.094+pi/2];T(m,'black',[(0,.12,0),(0,h*.5,0),(0,h-.22,0)],.013,9,IR3);[S(m,'black',.026,(0,y,0),IR3,n=11,sy=.7) for y in(.18,h*.55,h-.24)];ring(m,'black',.085,.008,(0,h-.06,0),IR3);ring(m,'black',.060,.007,(0,h-.16,0),IR3)
    [T(m,'black',[(0,h-.24,0),(.055*np.cos(a),h-.17,.055*np.sin(a)),(.085*np.cos(a),h-.06,.085*np.sin(a)),(.105*np.cos(a),h+.0,.105*np.sin(a)),(.125*np.cos(a),h-.01,.125*np.sin(a))],.006,6,IR3,k=4) for a in np.arange(8)*pi/4]
    for i,(x,z,k) in enumerate(((0,0,1.),(.028,.012,.72),(-.026,.018,.66),(.0,-.030,.70))):L(m,'glow',[(0,0),(.030*k,.03),(.040*k,.09*k),(.018*k,.20*k),(0,.29*k)],(x,h-.17,z),((1.,.62,.20),(1.,.44,.14),(1.,.80,.36),(1.,.50,.16))[i],n=11,sm=3)
    return m
def cstbl():   # a lamp like a small stone tower with lit windows
    m=M();L(m,'stonef' if 0 else 'ceramic',[(0,0),(.095,0),(.095,.015),(.075,.04),(.066,.26),(.084,.29),(.084,.315),(0,.315)],C=ST3,n=30);[bv2(m,'ceramic',.026,.022,.014,.076*np.sin(a),.315,.076*np.cos(a),ST3,ry=a) for a in np.arange(10)*2*pi/10]
    for y,b in((.08,0),(.17,.7)):
        for a in np.arange(4)*pi/2+b:o=M();upr(o,'glow',[(-.012,0),(.012,0),(.012,.032),(0,.052),(-.012,.032)],0,.004,(1.,.78,.36),.001);m.merge(o,((.0725-.03*(y-.04))*np.sin(a),y,(.0725-.03*(y-.04))*np.cos(a)),ry=a)
    cyl2(m,'brass',.010,.06,0,.315,0,GD3,n=10);L(m,'glow',[(0,.36),(.150,.36),(.09,.47),(.010,.62),(0,.62)],C=(1.,.66,.34),n=30);ring(m,'brass',.150,.005,(0,.362,0),GD3);ring(m,'brass',.092,.004,(0,.47,0),GD3);S(m,'brass',.012,(0,.63,0),GD3,n=10);return m
def csfir(w=1.90,H=2.30):   # a tall hooded fireplace: stone, a painted hood full of stars
    m=M();d=.62;sw=.26;h=1.10;bv2(m,'stonef',w+.16,.07,d+.36,0,0,.18,ST3,r=.012,uvrot=False);[bv2(m,'stonef',sw,h-.07,d-.08,s*(w/2-sw/2),.07,-.04,ST3,r=.010) for s in(-1,1)];bv2(m,'black',w-2*sw+.02,h-.05,.03,0,.07,-d/2+.02,(.12,.11,.10))
    for s in(-1,1):x=s*(w/2-sw/2);L(m,'stonef',[(0,.07),(.10,.07),(.10,.12),(.070,.16),(.070,h-.20),(.10,h-.14),(.12,h-.06),(0,h-.06)],(x,0,d/2+.02),ST3,n=18)
    bv2(m,'stonef',w+.12,.17,d+.12,0,h-.06,.06,ST3,r=.012,uvrot=False);[star3(m,(i-3)*.26,h+.025,d/2+.121,.050,GD3) for i in range(7)];bv2(m,'stonef',w+.22,.06,d+.20,0,h+.11,.10,ST3,r=.014,uvrot=False);y=h+.17
    a=np.array([(-w/2,y,d/2+.10),(w/2,y,d/2+.10),(.36,H-.12,.0),(-.36,H-.12,.0)]);bk=np.array([(-w/2,y,-d/2),(w/2,y,-d/2),(.36,H-.12,-d/2),(-.36,H-.12,-d/2)])
    for q in((a[0],a[1],a[2],a[3]),(a[1],bk[1],bk[2],a[2]),(bk[0],a[0],a[3],bk[3])):q=np.array(q);n_=np.cross(q[1]-q[0],q[2]-q[0]);n_/=np.linalg.norm(n_);m.add('gloss',q,np.array([[0,1,2],[0,2,3]]),q[:,:2],BLU,np.tile(n_,(4,1)))
    tl=np.arctan2(a[3][1]-a[0][1],a[0][2]-a[3][2])-pi/2
    for v in(.14,.38,.62,.86):
        X=w/2+(.36-w/2)*v;k=max(1,int((2*X-.16)/.30))
        for i in range(k+1):x=(-X+.10+(2*X-.20)*i/k);o=M();star3(o,0,0,0,.052 if (i%2==0) else .034,GD3,'brass',6 if i%2==0 else 4,.42,.005);m.merge(o,(x,y+(H-.12-y)*v,(d/2+.10)*(1-v)+.004),rx=tl)
    for p,q in((0,3),(1,2),(0,1),(3,2)):T(m,'brass',[tuple(a[p]),tuple((a[p]+a[q])/2),tuple(a[q])],.012,6,GD3)
    bv2(m,'stonef',.80,.12,d/2+.06,0,H-.12,-d/4+.03,ST3,r=.012,uvrot=False);cren3(m,'stonef',.80,d/2+.06,0,H,-d/4+.03,ST3,n=5,h=.07,t=.05)
    g=rnd(2);[m.merge((lambda o:(cyl2(o,'oak',.045,.62,0,-.31,0,(.40,.26,.17),n=11),o)[1])(M()),(x,y_,z),rz=pi/2+q) for x,y_,z,q in((-.05,.17,.02,.05),(.06,.17,-.13,-.04),(0,.25,-.05,.10))];[T(m,'black',[(s*.30,.07,.10),(s*.30,.13,.05),(s*.30,.12,-.20)],.014,7,IR3) for s in(-1,1)];[(T(m,'black',[(s*.30,.07,.12),(s*.30,.24,.12),(s*.30,.36,.12)],.016,8,IR3),S(m,'brass',.034,(s*.30,.385,.12),GD3,n=14)) for s in(-1,1)]
    for i in range(13):x=g.uniform(-.24,.24);k=1-abs(x)*1.6;L(m,'glow',[(0,0),(.034,.05),(.030,.12),(.010,.24*k+.08),(0,.32*k+.10)],(x,.24,g.uniform(-.14,.04)),[(1.,.44,.10),(1.,.64,.20),(1.,.30,.06)][i%3],n=8,sm=2)
    return m
# ---------- on the wall
def csban3(m,w,h,pic):quad(m,'pic_'+pic,w,h,(0,-h/2,.014),uv=1);BW(m,'linen',w,h,.006,(0,-h/2,.0095),(.40,.28,.20),r=.001)
def cstap(pic='cstap',w=1.90,h=1.46):m=M();csban3(m,w,h,pic);T(m,'black',[(-w/2-.09,.035,.03),(0,.035,.03),(w/2+.09,.035,.03)],.012,8,IR3);[L(m,'brass',[(0,-.03),(.018,-.02),(.028,0),(.018,.02),(0,.04)],(s*(w/2+.10),.035,.03),GD3,n=12,rz=-s*pi/2) for s in(-1,1)];n=int(w/.19);[T(m,'cotton',[(x,-.02,.018),(x,.050,.030),(x,-.02,.012)],.012,5,(.55,.18,.16)) for x in np.linspace(-w/2+.05,w/2-.05,n)];[(T(m,'black',[(s*w*.36,.035,.03),(s*w*.36,.045,.0)],.007,5,IR3)) for s in(-1,1)];return m
def csban(C=BLU,W=.52,H=1.40):   # a long banner that ends in two points, a gold crown over a star
    m=M();T(m,'black',[(-W/2-.07,0,.05),(0,0,.05),(W/2+.07,0,.05)],.011,8,IR3);[S(m,'brass',.022,(s*(W/2+.08),0,.05),GD3,n=11) for s in(-1,1)];T(m,'black',[(0,.0,.05),(0,.03,.02),(0,.05,.0)],.008,6,IR3);Q=[(-W/2,0),(W/2,0),(W/2,-H),(W/4,-H+.20),(0,-H),(-W/4,-H+.20),(-W/2,-H)];upr(m,'velvet',Q,.043,.008,(1,1,1),.002);T(m,'cord',[(x,y,.047) for x,y in Q[2:]+[Q[2]]][:-1],.007,5,GD3);[T(m,'cord',[(s*(W/2-.035),-.02,.053),(s*(W/2-.035),-H/2,.053),(s*(W/2-.035),-H+.07,.053)],.005,5,GD3) for s in(-1,1)]
    upr(m,'brass',[(-.13,0),(.13,0),(.165,.15),(.075,.075),(0,.20),(-.075,.075),(-.165,.15)],.052,.006,GD3,.002,c=(0,-.50,0));[S(m,'brass',.017,(x,-.50+y,.056),GD3,n=9) for x,y in((-.17,.165),(0,.215),(.17,.165))];bv2(m,'brass',.26,.022,.006,0,-.545,.055,GD3,r=.002);star3(m,0,-.80,.052,.135);[star3(m,x,y,.052,.045,n=4,k=.36) for x,y in((-.15,-.98),(.15,-.98),(0,-1.08))];return m
def cscrs():   # three painted boards in the shape of old house signs: a tree, a star, a swan
    m=M();E=[(-.17,.20),(.17,.20),(.17,-.02),(.13,-.14),(0,-.24),(-.13,-.14),(-.17,-.02)]
    for i,(x,C,C2) in enumerate(((-.42,GN3,IV3),(0,BLU,GD3),(.42,RD3,IV3))):
        o=M();upr(o,'oak',[(a*1.10,b*1.09) for a,b in E],0,.022,WN3,.005);upr(o,'brass',[(a*1.02,b*1.02) for a,b in E],.020,.005,GD3,.002);upr(o,'gloss',[(a*.95,b*.95) for a,b in E],.024,.005,C,.002);z=.028
        if i==1:star3(o,0,.0,z,.13);S(o,'brass',.026,(0,0,z+.004),IV3,n=12,sy=1)
        elif i==0:upr(o,'gloss',[(-.016,-.14),(.016,-.14),(.012,.02),(-.012,.02)],z,.004,(.55,.36,.20),.001);[S(o,'gloss',.050,(a,b,z-.030),(.50,.66,.34),n=14) for a,b in((-.055,.04),(.055,.04),(0,.10),(-.04,.09),(.04,.09))];[S(o,'gloss',.012,(a,b,z+.020),GD3,n=8) for a,b in((-.06,.05),(.05,.03),(.0,.11),(.035,.10),(-.03,.02))]
        else:upr(o,'gloss',[(.11*np.cos(t),-.075+.055*np.sin(t)) for t in np.linspace(0,2*pi,19)[:-1]],z,.006,C2,.002);limb(o,'gloss',[(.075,-.06,z+.004),(.10,.0,z+.004),(.055,.07,z+.004),(.075,.125,z+.004),(.11,.12,z+.004)],[.05,.036,.026,.028,.026],.008,C2,up=(1,0,0),k=5);upr(o,'gloss',[(.115,.13),(.15,.105),(.112,.102)],z,.006,(.86,.46,.14),.001);[T(o,'brass',[(-.12+.10*k_,-.150,z+.004),(-.07+.10*k_,-.143,z+.004),(-.02+.10*k_,-.150,z+.004)],.004,5,GD3) for k_ in range(2)]
        m.merge(o,(x,0,0))
    return m
def csmir(w=.62,h=1.02):   # a pointed mirror in a stone-colored frame with a crown
    m=M();Q=[(-w/2,-h/2),(w/2,-h/2)]+[(w/2-(w)*(1-np.cos(t)),h/2-w*.80+w*.92*np.sin(t)) for t in np.linspace(0,1.03,6)]+[(-w/2+(w)*(1-np.cos(t)),h/2-w*.80+w*.92*np.sin(t)) for t in np.linspace(1.03,0,6)];Q=[q for i,q in enumerate(Q) if i==0 or np.hypot(q[0]-Q[i-1][0],q[1]-Q[i-1][1])>.004];c=np.array([0,-.02]);upr(m,'oak',[tuple(c+(np.array(q)-c)*1.17) for q in Q],0,.030,WN3,.006);upr(m,'brass',[tuple(c+(np.array(q)-c)*1.05) for q in Q],.029,.006,GD3,.002);flatg(m,Q,.0365);[star3(m,s*(w/2+.025),y,.0302,.026) for s in(-1,1) for y in(-.42,-.14,.14)];o=M();crw3(o,.075,0,.09,n=6,balls=True);m.merge(o,(0,h/2+.09,.06),k=1.);return m
def csclk():   # a tower clock for the wall
    m=M();w=.36;bv2(m,'oak',w,.62,.13,0,-.36,.065,WN3);upr(m,'gloss',[(-w/2-.04,.26),(w/2+.04,.26),(0,.60)],0,.15,RD3,.005);[T(m,'brass',[(s*(w/2+.04),.26,.152),(s*.10,.42,.152),(0,.60,.152)],.007,5,GD3) for s in(-1,1)];S(m,'brass',.022,(0,.62,.08),GD3,n=11);cyl2(m,'brass',.150,.010,0,.08,.133,GD3,n=40,rx=pi/2);cyl2(m,'gloss',.138,.008,0,.08,.140,IV3,n=40,rx=pi/2);cyl2(m,'gloss',.078,.006,0,.08,.145,BLU,n=32,rx=pi/2);star3(m,0,.08,.147,.060)
    for i in range(12):a=i*pi/6;BW(m,'black',.012 if i%3 else .018,.026,.003,(.114*np.sin(a),.08+.114*np.cos(a),.1455),IR3,r=.001,rz=-a)
    for l,a,q in((.07,-1.05,.012),(.105,.9,.008)):BW(m,'black',q,l,.004,(l/2*np.sin(a),.08+l/2*np.cos(a),.156),IR3,r=.001,rz=-a)
    upr(m,'black',[(-.10,-.30),(.10,-.30),(.10,-.14),(0,-.08),(-.10,-.14)],.128,.004,(.05,.045,.04),.001);T(m,'brass',[(0,-.09,.142),(.02,-.17,.142),(.035,-.215,.142)],.004,5,GD3);cyl2(m,'brass',.032,.010,.037,-.235,.142,GD3,n=20,rx=pi/2);bv2(m,'oak',w+.06,.035,.15,0,-.38,.075,WN3,r=.006);[tw3(m,s*(w/2+.0),.10,.030,-.36,.27,WN3,h=.15,win=False) for s in(-1,1)];return m
def csmap(w=1.10,h=.78):m=M();[bv2(m,'oak',w+.09,.045,.028,0,y,.014,WN3,uvrot=False) for y in(-h/2-.045,h/2)];[bv2(m,'oak',.045,h+.02,.028,s*(w/2+.0225),-h/2-.01,.014,WN3) for s in(-1,1)];bv2(m,'card',w+.02,h+.02,.010,0,-h/2-.01,.006,(.80,.70,.50));quad(m,'pic_csmap',w,h,(0,0,.0125),uv=1);[star3(m,a*(w/2+.0225),b*(h/2+.0225),.028,.018) for a in(-1,1) for b in(-1,1)];return m
# ---------- a suit of armor, music
def csarm2():
    m=M();SL_=(.80,.81,.84);SD=(.62,.63,.67);G_=GD3;bv2(m,'oak',.62,.07,.52,0,0,0,WD3,r=.010);bv2(m,'oak',.56,.05,.46,0,.07,0,WN3,r=.008);y=.12
    for s in(-1,1):
        x=s*.115;[BW(m,'steel',.095,.035,.080,(x*1.1,y+.02+.006*k,.045+.045*k),SL_,r=.014) for k in range(3)];S(m,'steel',.040,(x*1.1,y+.028,.17),SL_,sy=.6,n=12);L(m,'steel',[(0,0),(.046,0),(.050,.06),(.062,.22),(.052,.36),(.050,.38),(0,.38)],(x*1.1,y+.05,.0),SL_,n=18,sm=2);S(m,'steel',.066,(x*1.08,y+.46,.012),SL_,n=16);cyl2(m,'steel',.052,.010,x*1.08+s*.052,y+.46,.0,SD,n=14,rz=pi/2) if 0 else None;L(m,'steel',[(0,0),(.062,0),(.076,.12),(.086,.28),(.080,.33),(0,.33)],(x,y+.49,0),SL_,n=18,sm=2);[ring(m,'brass',r,.004,(x*k,y+h,0),G_,n=22,q=5) for r,k,h in((.050,1.1,.10),(.066,1.0,.52),(.054,1.1,.42))]
        S(m,'steel',.095,(s*.235,y+1.27,0),SL_,sy=.80,n=18);[S(m,'steel',.088-.010*k,(s*(.250+.012*k),y+1.215-.045*k,0),SL_,sy=.55,n=16) for k in(1,2)];L(m,'steel',[(0,0),(.044,0),(.052,.10),(.050,.22),(0,.24)],(s*.285,y+.93,.0),SL_,n=16,sm=2,rz=s*.07);S(m,'steel',.055,(s*.292,y+.91,0),SL_,n=14);P=[(s*.295,y+.90,.0),(s*.285,y+.78,.055),(s*.215,y+.70,.150)];limb(m,'steel',P,[.092,.084,.066],None,SL_,k=5,n=12);limb(m,'steel',[(s*.245,y+.735,.115),(s*.205,y+.69,.165),(s*.150,y+.675,.185)],[.088,.080,.060],[.070,.060,.040],SD,k=4,n=12);ring(m,'brass',.046,.004,(s*.250,y+.74,.108),G_,n=18,q=5,rx=.8)
    L(m,'steel',[(0,.80),(.150,.80),(.200,.70),(.215,.70),(.165,.84),(.140,.90),(0,.90)],(0,y,0),SD,n=26);[ring(m,'steel',.196-.018*k,.006,(0,y+.715+.045*k,0),SL_,n=26,q=5) for k in range(4)];o=M();L(o,'steel',[(0,.86),(.135,.86),(.150,.92),(.190,1.08),(.195,1.18),(.150,1.30),(.075,1.35),(0,1.35)],n=30,sm=3,C=SL_);m.merge(o,(0,y,0));[ring(m,'brass',r,.005,(0,y+h,0),G_,n=30,q=5) for r,h in((.138,.868),(.080,1.345))];star3(m,0,y+1.14,.192,.055)
    Y=y+1.36;L(m,'steel',[(0,0),(.070,0),(.075,.02),(.095,.08),(.105,.16),(.098,.24),(.065,.30),(.02,.325),(0,.325)],(0,Y,0),SL_,n=30,sm=3);V=[(-.098,.13),(.098,.13),(.085,.05),(0,.02),(-.085,.05)];limb(m,'steel',[(-.100,Y+.115,.020),(-.070,Y+.105,.095),(0,Y+.100,.135),(.070,Y+.105,.095),(.100,Y+.115,.020)],.125,.012,SD,up=(0,1,0),k=6,n=10);limb(m,'black',[(-.104,Y+.185,.028),(-.070,Y+.188,.090),(0,Y+.190,.112),(.070,Y+.188,.090),(.104,Y+.185,.028)],.014,.012,IR3,up=(0,1,0),k=6,n=8)
    [S(m,'black',.006,(s*(.028+.022*k),Y+.095+.02*j,.134-.010*k-.004*j-.008*(k==1)),IR3,n=6) for s in(-1,1) for k in(0,1) for j in(0,1)];[cyl2(m,'brass',.020,.012,s*.104,Y+.16,.01,G_,n=14,rz=pi/2) for s in(-1,1)]
    for k in range(9):a=k*.0;T(m,'velvet',[(0,Y+.31,-.02),(.004*(k-4),Y+.44+.010*k,-.06-.010*k),(.010*(k-4),Y+.40+.006*k,-.17-.012*k),(.016*(k-4),Y+.24-.010*k,-.21-.008*k)],.014,6,(1,1,1),k=5)
    return m
def cshrp():   # a gilded harp
    m=M();bv2(m,'oak',.34,.05,.62,0,0,0,WN3,r=.016);[S(m,'brass',.030,(a*.13,.02,b*.27),GD3,n=11,sy=.7) for a in(-1,1) for b in(-1,1)];L(m,'brass',[(0,.05),(.050,.05),(.055,.09),(.030,.13),(.034,.60),(.028,1.38),(.050,1.44),(.055,1.50),(0,1.52)],(0,0,.25),GD3,n=22,sm=2);crw3(m,.050,1.50,.075,z=.25,n=6);limb(m,'oak',[(0,.06,.18),(0,.40,-.02),(0,.86,-.20),(0,1.20,-.30)],[.24,.20,.14,.10],[.16,.13,.10,.08],WN3,up=(1,0,0),k=6,n=14);limb(m,'brass',[(0,1.20,-.30),(0,1.36,-.20),(0,1.32,-.04),(0,1.36,.12),(0,1.48,.25)],[.060,.055,.050,.055,.060],[.10,.085,.075,.08,.09],GD3,up=(1,0,0),k=7,n=12);lo=curve([(.06,.12,.19),(.06,.42,.02),(.06,.86,-.16),(.06,1.16,-.26)],8) if 0 else None
    A=np.array(curve([(0,.12,.215),(0,.44,.030),(0,.86,-.140),(0,1.18,-.245)],10));B_=np.array(curve([(0,1.44,.215),(0,1.315,.10),(0,1.285,-.04),(0,1.32,-.17),(0,1.225,-.245)],10));f=lambda P,t:P[min(len(P)-1,int(t*(len(P)-1)))]
    [T(m,'steel',[tuple(f(A,t)),tuple((f(A,t)+f(B_,t))/2),tuple(f(B_,t))],.0013,4,((.90,.88,.82),(.78,.16,.12),(.90,.88,.82),(.90,.88,.82),(.14,.22,.55),(.90,.88,.82),(.90,.88,.82))[i%7]) for i,t in enumerate(np.linspace(.04,.93,28))];[star3(m,.035,y,z,.04) if 0 else None for y,z in((.4,.1),)];return m
def cslut():   # a lute on a stand
    m=M();[T(m,'oak',[(s*.02,.30,-.08),(s*.10,.12,-.05),(s*.16,.0,.10)],.012,7,WD3) for s in(-1,1)];T(m,'oak',[(0,.62,-.10),(0,.30,-.13),(0,0,-.24)],.012,7,WD3);[T(m,'oak',[(s*.10,.14,-.04),(s*.10,.13,.09),(s*.10,.17,.11)],.010,6,WD3) for s in(-1,1)];bv2(m,'oak',.24,.02,.02,0,.13,-.045,WD3);o=M();n=11;a=np.linspace(0,pi,n+1);v=np.linspace(0,1,15);r=.175*np.sin(pi*np.clip(v,0,1)**.62)**.75+.022*v;r[0]=.004
    for i in range(n):
        V=np.array([(r_*np.cos(t),.52*q,-r_*.85*np.sin(t)) for q,r_ in zip(v,r) for t in(a[i],a[i+1])]);F=np.array([[[2*k,2*k+1,2*k+3],[2*k,2*k+3,2*k+2]] for k in range(14)]).reshape(-1,3);c=V.mean(0)*[1,0,1];nn=np.cross(V[F[12,1]]-V[F[12,0]],V[F[12,2]]-V[F[12,0]]);F=F if nn@c>0 else F[:,::-1];o.add('oak',V,F,V[:,:2],(WN3,(.72,.48,.28))[i%2],smooth(V,F))
    upr(o,'oak',[(r_,.52*q) for q,r_ in zip(v,r)]+[(-r_,.52*q) for q,r_ in zip(v[::-1],r[::-1])],0,.005,(.92,.70,.42),.001);cyl2(o,'gloss',.040,.002,0,.30,.0055,(.12,.08,.06),n=28,rx=pi/2);star3(o,0,.30,.0065,.037,n=8,t=.002);ring(o,'oak',.044,.003,(0,.30,.006),WD3,n=28,rx=pi/2);bv2(o,'oak',.13,.014,.012,0,.09,.004,WD3);bv2(o,'oak',.045,.34,.020,0,.47,.004,WD3,r=.004);q=M();bv2(q,'oak',.050,.16,.018,0,0,0,WD3);[cyl2(q,'oak',.006,.085,0,.03+.03*k,0,WN3,n=7,rz=pi/2) if 0 else BW(q,'oak',.095,.010,.010,(0,.03+.03*k,0),WN3,r=.003) for k in range(4)];o.merge(q,(0,.80,.0),rx=-1.15);[T(o,'steel',[(x*1.5,.10,.016),(x,.45,.017),(x*.8,.80,.017)],.0008,4,(.92,.86,.70)) for x in np.linspace(-.016,.016,6)];m.merge(o,(0,.15,.035),rx=-.20);return m
# ---------- kitchen
def csbas(k='d',w=.60):
    m=M();h,d=.91,.62;bv2(m,'oak',w-.02,.09,d-.08,0,0,-.02,(.16,.10,.07));bv2(m,'oak',w,h-.13,d-.02,0,.09,-.01,WN3,uvrot=False);bv2(m,'stone',w,.045,d+.02,0,h-.045,.005,(.62,.60,.56),r=.006);z=d/2-.010
    if k=='d':door3(m,w-.01,.15,0,h-.21,z,None,RD3);[door3(m,w/2-.008,h-.33,s*w/4,.10,z,'csllb',BLU,-s) for s in(-1,1)]
    else:[door3(m,w-.01,(h-.16)/3-.008,0,.10+(h-.16)/3*i,z,None,(BLU,RD3,BLU)[i]) for i in range(3)]
    return m
def cssnk(w=.92):   # a copper sink on painted cupboards
    m=M();h,d=.91,.62;bv2(m,'oak',w-.02,.09,d-.08,0,0,-.02,(.16,.10,.07));bv2(m,'oak',w,.55,d-.02,0,.09,-.01,WN3,uvrot=False);[door3(m,w/2-.008,.53,s*w/4,.10,d/2-.010,'csbrd',BLU,-s) for s in(-1,1)];C=CP3;a=.72;y0=.64
    bv2(m,'copper' if 0 else 'brass',a,.012,.50,0,y0,.045,C);[bv2(m,'brass',.014,h-y0+.005,.52,s*a/2,y0,.05,C,r=.004) for s in(-1,1)];[bv2(m,'brass',a,h-y0+.005,.014,0,y0,z,C,r=.004,uvrot=False) for z in(-.205,.31)];T(m,'brass',[(-a/2,h+.004,.31),(0,h+.004,.31),(a/2,h+.004,.31)],.011,7,C);star3(m,0,.775,.317,.055);[bv2(m,'stone',(w-a)/2-.003,.045,d+.02,s*(a/2+(w-a)/4+.002),h-.045,.005,(.62,.60,.56),r=.005) for s in(-1,1)];bv2(m,'stone',a+.02,.045,.10,0,h-.045,-.262,(.62,.60,.56),r=.004);bv2(m,'oak',.10,.27,d-.02,w/2-.05,.64,-.01,WN3);bv2(m,'oak',.10,.27,d-.02,-w/2+.05,.64,-.01,WN3)
    T(m,'brass',[(0,h,-.262),(0,h+.17,-.262),(0,h+.27,-.22),(0,h+.26,-.13),(0,h+.19,-.10)],.013,9,GD3,k=5);L(m,'brass',[(0,0),(.028,0),(.020,.03),(0,.04)],(0,h,-.262),GD3,n=16);[(cyl2(m,'brass',.013,.05,s*.11,h,-.262,GD3,n=12),BW(m,'brass',.070,.012,.012,(s*.11,h+.055,-.262),GD3,r=.004),BW(m,'brass',.012,.012,.070,(s*.11,h+.055,-.262),GD3,r=.004)) for s in(-1,1)];return m
def csrng(w=1.10):   # an enamel range between two little towers
    m=M();h,d=.91,.66;bv2(m,'black',w-.04,.08,d-.08,0,0,-.02,IR3);bv2(m,'enamel',w,h-.12,d-.04,0,.08,-.02,r=.006,uvrot=False);bv2(m,'black',w+.01,.030,d+.01,0,h-.035,0,(.13,.13,.13),r=.006);[(cyl2(m,'black',.095,.010,x,h-.005,z,(.20,.20,.20),n=26),ring(m,'black',.060,.004,(x,h+.006,z),IR3,n=22,q=5)) for x in(-.34,0,.34) for z in(-.13,.14)]
    for x,e in((-.27,.50),(.27,.50)):bv2(m,'brass',e,.40,.006,x,.20,d/2-.040,GD3,r=.003);bv2(m,'enamel',e-.022,.378,.020,x,.211,d/2-.040,(.92,.92,.92),r=.006,uvrot=False);star3(m,x,.40,d/2-.029,.10);T(m,'brass',[(x-.18,.665,d/2-.04),(x-.18,.665,d/2+.005),(x+.18,.665,d/2+.005),(x+.18,.665,d/2-.04)],.010,7,GD3,k=2)
    bv2(m,'brass',w-.01,.006,.006,0,.715,d/2-.038,GD3);[(cyl2(m,'brass',.022,.030,(i-2.5)*.17,.795,d/2-.026,GD3,n=16,rx=pi/2)) for i in range(6)];bv2(m,'enamel',w,.34,.05,0,h-.005,-d/2+.03,r=.006,uvrot=False);[star3(m,(i-2)*.20,h+.17,-d/2+.056,.050) for i in range(5)];cren3(m,'enamel',w,.05,0,h+.335,-d/2+.03,(1,1,1),n=7,h=.05,t=.05,sides=False);[tw3(m,s*(w/2-.01),-d/2+.06,.055,h-.01,h+.42,(1,1,1),'enamel',RD3,h=.20) for s in(-1,1)];return m
def csupr(w=.80,h=.74):   # wall cupboard with colored panes under a small gable
    m=M();d=.32;[bv2(m,'oak',.018,h,d,s*(w/2-.009),-h/2,d/2,WD3) for s in(-1,1)];[bv2(m,'oak',w-.03,.018,d-.01,0,y-h/2,d/2,WD3,uvrot=False) for y in(0,h*.36,h*.68,h-.018)];bv2(m,'oak',w-.02,h-.01,.010,0,-h/2+.005,.006,WD3)
    [L(m,'gloss',[(0,0),(.030,0),(.062,.006),(.066,.012),(0,.010)],(x,-h/2+.018+y+.012*k,.15),(IV3,BLU)[k%2],n=22) for x,y in((-.2,0),(.2,h*.36-.0)) for k in range(4)];[L(m,'gloss',[(0,0),(.028,0),(.040,.03),(.042,.085),(.038,.085),(0,.03)],(x,-h/2+.018+y,.16),c_,n=16) for x,y,c_ in((.12,0,RD3),(.24,0,GN3),(-.24,h*.36,GD3),(-.12,h*.36,BLU),(.1,h*.68,IV3),(-.1,h*.68,RD3))]
    for s in(-1,1):
        x=s*w/4;e=w/2-.006;z=d+.009;f=.050;[bv2(m,'oak',f,h,.018,x+q*(e/2-f/2),-h/2,z,WN3) for q in(-1,1)];[bv2(m,'oak',e-2*f+.004,f,.018,x,y,z,WN3,uvrot=False) for y in(-h/2,h/2-f)];g=e-2*f;H_=h-2*f;nx,ny=3,6
        for i in range(nx):
            for j in range(ny):bv2(m,'gloss' if i!=1 or j in(0,5) else 'clear',g/nx-.004,H_/ny-.004,.004,x+(i-(nx-1)/2)*g/nx,-h/2+f+H_*j/ny+.002,z,((.86,.56,.14),(.16,.30,.62),(.62,.14,.10),(.18,.46,.26),(.90,.80,.56))[(i*2+j*3)%5] if (i!=1 or j in(0,5)) else (1.,.98,.92),r=.001)
        [bv2(m,'black',.005,H_,.008,x+(i-.5)*g/nx,-h/2+f,z,IR3,r=.001) for i in range(nx-1)];[bv2(m,'black',g,.005,.008,x,-h/2+f+H_*j/ny-.0025,z,IR3,r=.001) for j in range(1,ny)];S(m,'brass',.012,(s*.028,-.05,z+.022),GD3,n=9)
    bv2(m,'oak',w+.05,.030,d+.05,0,h/2,d/2+.015,WN3,r=.006);cren3(m,'oak',w+.04,d+.03,0,h/2+.03,d/2+.015,WN3,n=6,h=.045);return m
def csfrg(w=.84,h=1.86):   # a refrigerator dressed as a painted cupboard
    m=M();d=.68;case3(m,w,h,d,.08,WN3);door3(m,w-.02,1.16,0,.62,d/2-.012,'csbrd',BLU);door3(m,w-.02,.50,0,.10,d/2-.012,None,BLU);[(T(m,'brass',[(w/2-.05,y0,d/2+.006),(w/2-.05,y0+.02,d/2+.045),(w/2-.05,y1-.02,d/2+.045),(w/2-.05,y1,d/2+.006)],.010,8,GD3,k=3)) for y0,y1 in((.86,1.36),(.24,.48))];[bv2(m,'black',.16,.028,.006,-w/2+.09,y,d/2+.0,IR3,r=.004) for y in(.72,1.66,.18,.50)];cren3(m,'oak',w+.05,d+.03,0,h+.03,0,WN3,n=6,h=.055,t=.026);return m
# ---------- bath
def cstub(w=1.72,d=.80,h=.62):   # a copper tub on a stone step
    m=M();bv2(m,'stonef',w+.06,.09,d+.10,0,0,0,ST3,r=.014,uvrot=False);n=44;t=np.linspace(0,2*pi,n+1);c_,s_=np.cos(t),np.sin(t);a,b=w/2-.03,d/2-.03;y=.09;up=lambda q:h+.13*np.abs(np.cos(t))**3 if q else h
    lv=[(.66,y,0,1),(.72,y+.02,0,1),(.84,y+.16,0,1),(.93,y+.34,0,1),(.97,None,0,1),(1.0,None,.012,1),(.955,None,.004,0),(.91,y+.32,0,0),(.82,y+.16,0,0),(.66,y+.06,0,0),(0,y+.05,0,0)];V=[]
    for k,yy,o_,_ in lv:V.extend(np.c_[a*k*c_,(h+.13*np.abs(c_)**3+o_) if yy is None else np.full(n+1,yy),b*k*s_])
    V=np.array(V);q=n+1;F=np.array([[[i*q+j,(i+1)*q+j+1,i*q+j+1],[i*q+j,(i+1)*q+j,(i+1)*q+j+1]] for i in range(len(lv)-1) for j in range(n)]).reshape(-1,3);f=F[n*2+6];F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]*[1,0,1])>0 else F[:,::-1];ko=(np.arange(len(V))<6*q)[F].all(1);[m.add('brass' if o else 'enamel',V,F[ko==o],V[:,[0,1]],CP3 if o else (.95,.93,.88),smooth(V,F)) for o in(True,False)]
    T(m,'brass',[(a*1.0*c,h+.13*abs(c)**3+.010,b*1.0*s) for c,s in zip(c_,s_)],.014,8,CP3);T(m,'brass',[(x*1.0,h*.55+.05,0) for x in()],.01) if 0 else None;[star3(m,x,.36,b*.915*np.sqrt(max(0,1-(x/a/.95)**2))+.006,.055) for x in(-.24,0,.24)]
    T(m,'brass',[(0,h,-b-.02),(0,h+.18,-b-.02),(0,h+.24,-b+.05),(0,h+.19,-b+.12)],.014,9,GD3,k=5);[(cyl2(m,'brass',.016,.06,s*.11,h+.005,-b+.0,GD3,n=12),S(m,'ceramic',.022,(s*.11,h+.08,-b+.0),IV3,n=11)) for s in(-1,1)];bv2(m,'brass',.30,.02,.05,0,h+.0,-b-.005,CP3,r=.006);cyl2(m,'brass',.022,.003,0,y+.052,0,GD3,n=16);return m
def csvan(w=.86):   # washstand: a painted cupboard, a round bowl, a swan for a tap
    m=M();h,d=.82,.50;case3(m,w,h-.03,d,.08,WN3,False);[door3(m,w/2-.008,h-.14,s*w/4,.095,d/2-.012,'csllb',BLU,-s) for s in(-1,1)];bv2(m,'stone',w+.04,.040,d+.03,0,h-.03,0,(.88,.85,.78),r=.008);L(m,'ceramic',[(0,0),(.07,0),(.075,.012),(.150,.060),(.185,.115),(.190,.125),(.182,.126),(.140,.070),(0,.035)],(0,h+.01,.03),IV3,n=40);[ring(m,'gloss',r,.004,(0,h+.01+y,.03),c_,n=36,q=5) for r,y,c_ in((.186,.110,BLU),(.160,.074,GD3))]
    z=-.185;S(m,'brass',.050,(0,h+.05,z),GD3,n=14,sy=.8);limb(m,'brass',[(0,h+.05,z+.02),(0,h+.12,z+.055),(0,h+.20,z+.020),(0,h+.27,z+.045),(0,h+.265,z+.095),(0,h+.235,z+.125)],[.045,.030,.024,.026,.030,.014],None,GD3,k=5);[limb(m,'brass',[(s*.03,h+.06,z+.02),(s*.052,h+.085,z-.03),(s*.03,h+.10,z-.075)],[.03,.05,.012],[.012,.014,.006],GD3,up=(0,1,0),k=4) for s in(-1,1)];[(cyl2(m,'brass',.014,.05,s*.17,h+.01,z,GD3,n=12),star3(m,s*.17,h+.085,z-.004,.030,t=.008)) for s in(-1,1)];return m
def cstoi():   # a wooden seat, a painted tank high on two brackets
    m=M();L(m,'ceramic',[(0,0),(.125,0),(.130,.02),(.100,.10),(.105,.20),(.170,.33),(.185,.375),(0,.375)],(0,0,.08),IV3,n=34,sm=3);[ring(m,'gloss',r,.004,(0,y,.08),BLU,n=30,q=5) for r,y in((.122,.045),(.128,.24))];bv2(m,'ceramic',.18,.34,.22,0,0,-.13,IV3,r=.03);wv=[(.185*np.cos(t),.225*np.sin(t)*(1.0 if np.sin(t)>0 else .8)) for t in np.linspace(0,2*pi,31)[:-1]];slab(m,'oak',[(a,b+.08) for a,b in wv],.372,.022,WN3,.008);slab(m,'oak',[(a*1.01,b*1.01+.08) for a,b in wv],.396,.020,WN3,.008);T(m,'brass',[(0,.36,-.22),(0,.70,-.245),(0,1.34,-.245)],.018,10,GD3);[bv2(m,'black',.022,.14,.15,s*.17,1.22,-.20,IR3) for s in(-1,1)]
    bv2(m,'oak',.50,.30,.20,0,1.36,-.175,WN3,r=.006,uvrot=False);bv2(m,'brass',.44,.24,.005,0,1.39,-.074,GD3);bv2(m,'gloss',.42,.22,.006,0,1.40,-.073,BLU);[star3(m,x,1.51,-.069,r) for x,r in((-.13,.035),(0,.070),(.13,.035))];cren3(m,'oak',.50,.20,0,1.66,-.175,WN3,n=5,h=.045);T(m,'brass',[(.20,1.40,-.07),(.225,1.20,-.05),(.225,.98,-.05)],.0035,5,GD3);L(m,'ceramic',[(0,0),(.012,.01),(.015,.035),(.006,.07),(0,.07)],(.225,.91,-.05),IV3,n=11);return m
# ---------- small things
def csgob():
    m=M()
    for x,z,C in((-.07,.02,GD3),(.07,-.02,GD3)):L(m,'brass',[(0,0),(.036,0),(.036,.006),(.010,.018),(.007,.05),(.016,.062),(.007,.074),(.010,.086),(.034,.105),(.040,.155),(.036,.156),(.030,.112),(0,.10)],(x,0,z),C,n=26);[S(m,'gloss',.0065,(x+.0385*np.sin(a),.130,z+.0385*np.cos(a)),((.55,.06,.08),(.08,.16,.50))[i%2],n=7) for i,a in enumerate(np.arange(6)*pi/3)]
    return m
def cscrw():m=M();BW(m,'velvet',.34,.09,.34,(0,.045,0),r=.040,seg=.05,puff=.03);[L(m,'cord',[(0,0),(.012,0),(.010,.03),(.005,.045),(0,.045)],(a*.165,.02,b*.165),GD3,n=9) for a in(-1,1) for b in(-1,1)];crw3(m,.088,.088,.10);L(m,'velvet',[(0,.10),(.080,.10),(.075,.145),(0,.155)],C=(.62,.62,.62),n=26,sm=2);return m
def csdra():m=M();drg3(m,1.0,'ceramic',(.55,.54,.50),(.66,.63,.56),(.50,.48,.44));return m
def cstoy():m=M();drg3(m,1.9,'teddy',(.36,.62,.40),(.95,.80,.42),(.86,.42,.30));return m
def cshrg():   # an hourglass
    m=M();[cyl2(m,'oak',.060,.014,0,y,0,WN3,n=30) for y in(0,.206)];[T(m,'brass',[(.050*np.cos(a),.012,.050*np.sin(a)),(.050*np.cos(a),.11,.050*np.sin(a)),(.050*np.cos(a),.208,.050*np.sin(a))],.0045,6,GD3) for a in np.arange(3)*2.094];L(m,'clear',[(0,.014),(.030,.016),(.036,.045),(.026,.085),(.004,.110),(.026,.135),(.036,.175),(.030,.204),(0,.206)],C=(.92,.95,.97),n=26,sm=3);L(m,'matte',[(0,.017),(.029,.018),(.030,.030),(0,.062)],C=(.90,.70,.42),n=20);L(m,'matte',[(0,.112),(.018,.132),(.024,.146),(0,.143)],C=(.90,.70,.42),n=20);cyl2(m,'matte',.0010,.05,0,.06,0,(.90,.70,.42),n=5);return m
def csscr():   # rolled maps in a basket
    m=M();g=rnd(5);n=18;[T(m,'cord',[(.115*np.cos(a),0,.115*np.sin(a)),(.135*np.cos(a),.14,.135*np.sin(a)),(.150*np.cos(a),.28,.150*np.sin(a))],.006,5,(.62,.44,.26)) for a in np.arange(n)*2*pi/n];[ring(m,'cord',.115+.035*k/14,.009,(0,.01+.019*k,0),((.70,.50,.30),(.58,.40,.24))[k%2],n=26,q=6) for k in range(15)];cyl2(m,'cord',.115,.01,0,0,0,(.55,.38,.22),n=22)
    for i in range(7):a=i*2.4;r=.03+.012*i;x,z=r*np.cos(a),r*np.sin(a);l=g.uniform(.44,.62);o=M();cyl2(o,'paper',.020,l,0,0,0,((.88,.78,.58),(.93,.86,.70),(.80,.68,.46))[i%3],n=13);cyl2(o,'cotton',.0215,.012,0,l*.62,0,((.55,.12,.12),(.12,.22,.46),(.14,.34,.22))[i%3],n=13);m.merge(o,(x*.8,.015,z*.8),rx=z*1.6,rz=-x*1.6)
    return m
def cskey():   # a ring of big old keys
    m=M();ring(m,'black',.055,.004,(0,.006,-.03),IR3,n=28,q=6)
    for i,(a,l) in enumerate(((-.5,.13),(-.05,.15),(.42,.12))):o=M();T(o,'black' if i!=1 else 'brass',[(0,.007,.02),(0,.007,l*.6),(0,.007,l)],.0045,7,IR3 if i!=1 else GD3);ring(o,'black' if i!=1 else 'brass',.017,.0042,(0,.007,.006),IR3 if i!=1 else GD3,n=18,q=6);[bv2(o,'black' if i!=1 else 'brass',e,.007,.008,e/2,.0035,l-.012*(k+1),IR3 if i!=1 else GD3,r=.001) for k,e in enumerate((.028,.018,.026))];m.merge(o,(.052*np.sin(a),0,-.03+.052*np.cos(a)),ry=a)
    return m
def cstrs():   # a small open box of coins
    m=M();w,d,h=.26,.18,.10;bv2(m,'oak',w,h,.012,0,0,d/2-.006,WN3,uvrot=False);bv2(m,'oak',w,h,.012,0,0,-d/2+.006,WN3,uvrot=False);[bv2(m,'oak',.012,h,d,s*(w/2-.006),0,0,WN3) for s in(-1,1)];bv2(m,'oak',w-.02,.012,d-.02,0,0,0,WD3);g=rnd(3);[bv2(m,'brass',.022,h+.004,d+.006,s*.085,-.001,0,GD3,r=.002) if 0 else [bv2(m,'brass',.020,h,.004,s*.085,0,z*(d/2+.001),GD3,r=.001) for z in(-1,1)] for s in(-1,1)]
    for i in range(120):x,z=g.uniform(-.105,.105),g.uniform(-.065,.065);y=.070+.030*(1-(x/.12)**2-(z/.08)**2)+g.uniform(-.004,.004);cyl2(m,'brass',.013,.0025,x,y,z,(1.,.78,.32),n=10,rx=g.uniform(-.5,.5),rz=g.uniform(-.5,.5))
    [S(m,'gloss',.010,(g.uniform(-.08,.08),.106,g.uniform(-.04,.04)),c_,n=8) for c_ in((.62,.05,.08),(.06,.20,.60),(.06,.42,.22),(.62,.05,.08))];o=M();bv2(o,'oak',w,d,.014,0,0,0,WN3,uvrot=False);star3(o,0,d/2,.007,.05);m.merge(o,(0,h,-d/2+.004),rx=-.35);return m
def csplt():m=M();[L(m,'gloss',[(0,0),(.075,0),(.125,.012),(.132,.018),(0,.010)],(-.09,.010*k,0),IV3,n=36) for k in range(4)];ring(m,'gloss',.112,.0028,(-.09,.044,0),BLU,n=36,q=5);[(lambda o:(star3(o,0,0,0,.045,GD3,'brass',t=.0015),m.merge(o,(-.09,.0412,0),rx=-pi/2)))(M()) for _ in(0,)];[(L(m,'gloss',[(0,0),(.030,0),(.040,.03),(.042,.09),(.038,.09),(.034,.03),(0,.015)],(.09,0,z),c_,n=22),T(m,'gloss',[(.130,.075,z),(.158,.060,z),(.150,.030,z),(.128,.024,z)],.005,6,c_,k=4),ring(m,'brass',.041,.0022,(.09,.082,z),GD3,n=22,q=5)) for z,c_ in((-.06,BLU),(.06,RD3))];return m
def cspie():   # a tall pie with pastry leaves and a star
    m=M();C=(.82,.54,.26);L(m,'bake',[(0,0),(.112,0),(.116,.02),(.114,.075),(.124,.085),(.120,.096),(.08,.108),(0,.114)],C=C,n=40,sm=2);[S(m,'bake',.012,(.120*np.cos(a),.088,.120*np.sin(a)),(.88,.62,.32),n=8) for a in np.arange(26)*2*pi/26];o=M();star3(o,0,0,0,.055,(.90,.66,.36),'bake',6,.5,.008);m.merge(o,(0,.110,0),rx=-pi/2);[S(m,'bake',.016,(.080*np.cos(a),.108,.080*np.sin(a)),(.70,.42,.18),sy=.4,n=9) for a in np.arange(8)*pi/4];cyl2(m,'gloss',.150,.012,0,-.012,0,IV3,n=36);m2=M();m2.merge(m,(0,.012,0));return m2
# ---------- for the garden
def swn3(m,mat,C,x,y,z,s=1.,ry=0):o=M();S(o,mat,.17,(0,.10,0),C,sy=.62,sx=1.35,n=20);limb(o,mat,[(.16,.10,0),(.27,.20,0),(.22,.34,0),(.23,.46,0),(.31,.47,0),(.36,.43,0)],[.13,.075,.055,.060,.065,.030],None,C,up=(0,0,1),k=5,n=12);[limb(o,mat,[(.08,.14,q*.10),(-.10,.19,q*.13),(-.30,.24,q*.08)],[.13,.15,.03],[.03,.035,.02],C,up=(0,1,0),k=5) for q in(-1,1)];m.merge(o,(x,y,z),ry=ry,k=s)
def csfnt():   # a stone fountain; a swan on top pours the water
    m=M();n=8;a=np.arange(n)*2*pi/n+pi/8
    for r0,r1,y0,y1 in((.98,1.06,0,.06),(.90,.98,.06,.40),(.90,1.06,.40,.47)):[(lambda p,q:beam(m,'stonef',(p[0],(y0+y1)/2,p[1]),(q[0],(y0+y1)/2,q[1]),y1-y0,r1-r0+.03,ST3))(((r0+r1)/2*np.cos(t)*1.01,(r0+r1)/2*np.sin(t)*1.01),((r0+r1)/2*np.cos(t+2*pi/n)*1.01,(r0+r1)/2*np.sin(t+2*pi/n)*1.01)) for t in a]
    cyl2(m,'water' if 0 else 'gloss',.92,.01,0,.33,0,(.30,.46,.48),n=8,ry=pi/8) if 0 else slab(m,'gloss',[(.93*np.cos(t),.93*np.sin(t)) for t in a],.32,.02,(.26,.42,.44),.002);L(m,'stonef',[(0,0),(.20,0),(.20,.36),(.12,.44),(.09,.70),(.14,.80),(.42,.92),(.46,.97),(.44,.99),(.36,.95),(0,.93)],C=ST3,n=30,sm=2);cyl2(m,'gloss',.36,.006,0,.955,0,(.30,.46,.48),n=30);L(m,'stonef',[(0,.90),(.10,.90),(.08,1.02),(.13,1.08),(0,1.10)],C=ST3,n=18);swn3(m,'stonef',(.90,.87,.80),-.04,1.06,0,.86);T(m,'clear',[(.27,1.42,0),(.37,1.44,0),(.43,1.28,0),(.44,.97,0)],.010,7,(.86,.94,.98),k=5)
    for t in np.arange(8)*pi/4+.2:T(m,'clear',[(.44*np.cos(t),.985,.44*np.sin(t)),(.51*np.cos(t),.92,.51*np.sin(t)),(.54*np.cos(t),.33,.54*np.sin(t))],.008,6,(.86,.94,.98),k=4)
    [star3(m,.0,.23,.985*np.cos(pi/8)*0+.94,.07,ST3 if 0 else (.80,.76,.68),'stonef') for _ in(0,)];return m
def cswel():   # a wishing well under a shingled roof
    m=M();R=.56;g=rnd(6)
    for j in range(5):
        k=13;[BW(m,'stonef',2*pi*R/k-.012,.125,.16,((R)*np.sin(a),.065+.13*j,(R)*np.cos(a)),tuple(np.array(ST3)*g.uniform(.80,1.14)),r=.022,rs=1,seg=9,ry=a) for a in np.arange(k)*2*pi/k+(j%2)*pi/k]
    ring(m,'stonef',R,.075,(0,.67,0),ST3,n=36,q=8);cyl2(m,'black',R-.08,.01,0,.12,0,(.05,.07,.08),n=24);[bv2(m,'oak',.09,1.62,.09,s*(R+.03),.0,0,WD3) for s in(-1,1)];T(m,'oak',[(-R-.12,1.12,0),(0,1.12,0),(R+.12,1.12,0)],.045,10,WN3);T(m,'black',[(R+.12,1.12,0),(R+.20,1.12,0),(R+.20,.92,0),(R+.32,.92,0)],.012,7,IR3);[ring(m,'cord',.052,.012,(x,1.12,0),(.70,.55,.34),n=16,q=5) if 0 else (lambda o:(ring(o,'cord',.052,.011,(0,0,0),(.70,.55,.34),n=18,q=6),m.merge(o,(x,1.12,0),rz=pi/2)))(M()) for x in np.arange(-.08,.09,.021)];T(m,'cord',[(0,1.07,.04),(0,.98,.05),(0,.90,.05)],.009,6,(.70,.55,.34))
    L(m,'oak',[(0,0),(.075,0),(.098,.17),(.088,.17),(.070,.02),(0,.02)],(0,.68,.05),WN3,n=16);[ring(m,'black',r,.005,(0,.68+y,.05),IR3,n=18,q=5) for r,y in((.081,.03),(.095,.14))];T(m,'black',[(-.095,.84,.05),(-.06,.92,.05),(.06,.92,.05),(.095,.84,.05)],.005,6,IR3,k=4)
    for s in(-1,1):
        for r in range(6):t=(r+.5)/6;[BW(m,'oak',.150,.020,.170,(x+(.075 if r%2 else 0)*0+((r%2)-.5)*.03,1.60+.50*(1-t)+.01,s*(.62*t)),tuple(np.array(((.52,.38,.26),(.44,.31,.21),(.58,.43,.30))[(i+r)%3])),r=.004,rs=1,seg=9,rx=s*.62) for i,x in enumerate(np.linspace(-.68,.68,10))]
    for x in(-.60,.60):upr_=M();upr(upr_,'oak',[(-.50,1.60),(.50,1.60),(0,2.03)],-.015,.03,WD3,.004);m.merge(upr_,(x,0,0),ry=pi/2)
    bv2(m,'oak',1.52,.04,.12,0,2.09,0,WD3,r=.012,uvrot=False);[S(m,'brass',.03,(s*.76,2.14,0),GD3,n=11) for s in(-1,1)];return m
def csgrf():   # a stone dragon asleep on a pillar
    m=M();bv2(m,'stonef',.56,.10,.56,0,0,0,ST3,r=.012);bv2(m,'stonef',.42,.70,.42,0,.10,0,(.78,.74,.66),r=.010);[bv2(m,'stonef',.50,.05,.50,0,y,0,ST3,r=.012) for y in(.16,.72)];bv2(m,'stonef',.60,.08,.60,0,.80,0,ST3,r=.014);star3(m,0,.45,.21,.11,(.82,.78,.70),'stonef',t=.02);drg3(m,1.75,'stonef',(.66,.64,.58),(.76,.72,.64),(.60,.57,.51),y=.88);return m
def cstop():   # a clipped bush: three balls and a crown of leaves, in a stone tub with battlements
    m=M();w=.44;bv2(m,'stonef',w,.36,w,0,0,0,ST3,r=.010);cren3(m,'stonef',w,w,0,.36,0,ST3,n=4,h=.06,t=.05);[bv2(m,'stonef',.05,.06,.05,(i-1.5)*.13,.36,-w/2+.025,ST3) for i in range(4)];bv2(m,'soil',w-.09,.02,w-.09,0,.345,0);T(m,'matte',[(0,.34,0),(0,1.0,0),(0,1.60,0)],.022,8,(.20,.14,.09));g=rnd(7)
    for y,r in((.66,.24),(1.06,.19),(1.38,.14)):
        S(m,'leafm',r*.90,(0,y,0),(.05,.11,.035),n=16);n=int(1500*r)
        for i in range(n):z=1-2*(i+.5)/n;q=np.sqrt(1-z*z);a=i*2.4;d=np.array([q*np.cos(a),z,q*np.sin(a)]);leaf(m,tuple(np.array([0,y,0])+d*r*.90),np.arctan2(d[2],d[0])+g.uniform(-.8,.8),np.arcsin(np.clip(d[1],-1,1))+g.uniform(-.4,.6),.050,.026,[(.09,.20,.05),(.13,.27,.07),(.07,.16,.05)][i%3],.5,'oval',2,ns=2)
    [leaf(m,(.02*np.cos(a),1.49,.02*np.sin(a)),a,1.1,.11,.045,(.12,.26,.07),.5,'oval',4,ns=2) for a in np.arange(9)*2*pi/9];return m
def csflg(h=3.6):   # a tall pole with a long pointed flag
    m=M();cyl2(m,'stonef',.17,.12,0,0,0,ST3,n=24);T(m,'oak',[(0,.10,0),(0,h/2,0),(0,h,0)],.030,10,IV3);[ring(m,'gloss',.031,.012,(0,y,0),BLU,n=16,q=6) for y in np.arange(.5,h,.5)];S(m,'brass',.055,(0,h+.04,0),GD3,n=14);n=22;u=np.linspace(0,1,n);V=[]
    for q in u:hh=.30*(1-q)**.9+.012;yc=h-.34-.10*q-.05*q*q;zz=.10*np.sin(q*7)*q;V+=[(.03+1.25*q,yc+hh,zz),(.03+1.25*q,yc-hh,zz)]
    V=np.array(V);F=np.array([[[2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2]] for i in range(n-1)]).reshape(-1,3);N=smooth(V,F);U=V[:,:2];m.add('cotton',np.r_[V+N*.002,V-N*.002],np.r_[F,F[:,::-1]+len(V)],np.r_[U,U],(1,1,1),np.r_[N,-N]);[star3(m,.27,h-.36,z+.02,.12,t=.004) for z in(0,)];o=M();star3(o,0,0,0,.12,t=.004);m.merge(o,(.27,h-.36,-.0+.012),ry=pi);return m
def csfen(w=1.8,h=.92):   # a low stone wall with battlements
    m=M();g=rnd(3);d=.26;rows=4;H_=(h-.26)/rows
    for j in range(rows):
        x=-w/2;k=0
        while x<w/2-.01:
            e=min(g.uniform(.24,.46),w/2-x);e=w/2-x if w/2-x-e<.14 else e;BW(m,'stonef',e-.010,H_-.010,d*g.uniform(.94,1.03),(x+e/2,H_*(j+.5),0),tuple(np.array(ST3)*g.uniform(.80,1.12)),r=.016,seg=.12);x+=e
    bv2(m,'stonef',w-.02,h-.28,d-.05,0,.0,0,(.42,.40,.36));bv2(m,'stonef',w,.06,d+.08,0,h-.26,0,ST3,r=.012,uvrot=False);[(bv2(m,'stonef',.28,.17,d,(i-1)*w/3,h-.20,0,tuple(np.array(ST3)*(.96+.05*i)),r=.014),bv2(m,'stonef',.33,.035,d+.05,(i-1)*w/3,h-.035,0,ST3,r=.010)) for i in range(3)];return m
def cspls():   # potted lilies
    m=M();L(m,'stonef',[(0,0),(.16,0),(.16,.04),(.08,.08),(.08,.12),(.19,.24),(.24,.40),(.26,.42),(.24,.44),(.21,.42),(0,.40)],C=ST3,n=30,sm=2);cyl2(m,'soil',.21,.01,0,.41,0,n=26);g=rnd(9)
    for i in range(46):a=i*2.4;r=.16*np.sqrt((i+.5)/46);leaf(m,(r*np.cos(a),.41,r*np.sin(a)),a,1.25-r*3,.34+.12*g.rand(),.040,[(.10,.24,.07),(.14,.30,.09),(.08,.19,.06)][i%3],.7,'blade',5,ns=2)
    for i in range(9):
        a=i*2.4;r=.05+.012*i;x,z=r*np.cos(a),r*np.sin(a);y=.92+.10*g.rand()-.02*i;T(m,'leafm',[(x*.5,.41,z*.5),(x*.8,.68,z*.8),(x,y,z)],.006,5,(.16,.32,.10));[leaf(m,(x,y,z),b+a,.75,.11,.045,(.96,.93,.86),1.3,'oval',4,ns=2,mat='petal') for b in np.arange(6)*pi/3];[S(m,'petal',.006,(x+.02*np.cos(b),y+.045,z+.02*np.sin(b)),(.86,.50,.12),n=6) for b in np.arange(4)*pi/2]
    return m
# ---------- doors
def csdor_(o,s,g,c,H):   # thick boards, long iron straps with split ends, an iron ring, a gold star
    k=max(2,round(g/.155));e=g/k;[bv2(o,'gloss',e-.004,H,.044,c-g/2+e*(i+.5),0,0,(1,1,1) if i%2 else (.90,.90,.90),r=.005) for i in range(k)]
    for z in(1,-1):
        for y in(.30,H-.38):X=c-s*g/2;w=g*.80;[(BW(o,'black',w,.050,.007,(X+s*w/2,y,z*.0255),IR3,r=.002)),*[limb(o,'black',[(X+s*(w-.02),y,z*.026),(X+s*(w+.03),y+q*.035,z*.026),(X+s*(w+.01),y+q*.075,z*.026)],[.030,.022,.006],.007,IR3,up=(0,1,0),k=4) for q in(-1,1)],*[S(o,'black',.010,(X+s*w*t,y,z*.029),IR3,n=8) for t in(.10,.36,.62,.88)]]
        q=M();star3(q,0,0,0,min(.13,g*.22),t=.008);o.merge(q,(c,H*.68,z*.023),ry=0 if z>0 else pi);X=c+s*(g/2-.085);cyl2(o,'black',.036,.008,X,1.0,z*.024,IR3,n=20,rx=z*pi/2);q=M();ring(q,'black',.045,.007,(0,0,0),IR3,n=24,q=7,rx=pi/2);o.merge(q,(X,.965,z*.037))
def csdgl_(o,s,g,c,H):   # a frame full of small colored panes, a star in the middle
    f=.085;[bv2(o,'gloss',f,H,.040,c+q*(g/2-f/2),0,0,(1,1,1)) for q in(-1,1)];[bv2(o,'gloss',g-2*f+.004,h_,.040,c,y,0,(1,1,1),uvrot=False) for y,h_ in((0,.24),(H-f,f),(.80,.07))];pp=((.86,.56,.14),(.16,.30,.62),(.62,.14,.10),(.18,.46,.26),(1.,.97,.88))
    bv2(o,'gloss',g-2*f,.565,.022,c,.238,0,(.92,.92,.92),uvrot=True);[ (lambda q:(star3(q,0,0,0,min(.15,g*.24),t=.006),o.merge(q,(c,.52,z*.011),ry=0 if z>0 else pi)))(M()) for z in(1,-1)];y0,y1=.87,H-f;w=g-2*f;nx=max(2,round(w/.15));ny=8;ex,ey=w/nx,(y1-y0)/ny
    for i in range(nx):
        for j in range(ny):ed=i in(0,nx-1) or j in(0,ny-1);pbx(o,'enamel' if ed else 'clear',ex-.004,ey-.004,.005,(c-w/2+ex*(i+.5),y0+ey*(j+.5),0),pp[(i+2*j)%4] if ed else pp[4])
    [bv2(o,'black',.007,y1-y0,.012,c-w/2+ex*i,y0,0,IR3,r=.001) for i in range(1,nx)];[bv2(o,'black',w,.007,.012,c,y0+ey*j-.0035,0,IR3,r=.001) for j in range(1,ny)];X=c+s*(g/2-.045);[(cyl2(o,'brass',.020,.006,X,1.02,z*.022,GD3,n=16,rx=z*pi/2),S(o,'brass',.024,(X,1.02,z*.055),GD3,n=13),cyl2(o,'brass',.007,.03,X,1.02,z*.024,GD3,n=8,rx=z*pi/2)) for z in(1,-1)]
KM43={};DN='Castle';_k='castle painted medieval storybook'
add12(DN,'Seating',[('cs_thr','Throne with a star on its back','king queen chair velvet '+_k,csthr,FT3),('cs_sof','Settle with little battlements','sofa couch velvet gold stars '+_k,cssof,FT3),('cs_lov','Small settle with little battlements','loveseat sofa velvet gold stars '+_k,lambda:cssof(1.24),FT3),('cs_arm','Round-backed spindle chair','armchair velvet '+_k,csarm,FT3),('cs_din','Dining chair with a pointed back','side star velvet '+_k,csdin,FT3),('cs_stl','Three-legged stool with a star','milking '+_k,csstl,WT3),('cs_bnc','Hall bench with a tasseled cushion','velvet '+_k,csbnc,FT3),('cs_ott','Round footstool with tassels','ottoman pouf velvet '+_k,csott,FT3)])
add12(DN,'Tables',[('cs_rnd','Great round table with a star','dining painted knights '+_k,csrnd,WT3),('cs_lng','Banquet table with little towers','dining long trestle '+_k,cslng,WT3),('cs_cof','Low chest table with stars','coffee '+_k,cscof,WT3),('cs_sid','Side table like a tower','end lamp round '+_k,cssid,WT3),('cs_dsk','Desk with two towers','writing study drawers '+_k,csdsk,WT3),('cs_vnt','Dressing table with a crowned mirror','vanity makeup '+_k,csvnt,WT3)])
add12(DN,'Storage',[('cs_bks','Bookcase with two towers','shelves books '+_k,csbks,WT3),('cs_war','Wardrobe of the bird and the lily','closet armoire roof '+_k,cswar,WT3),('cs_drs','Dresser with gold stars','chest of drawers '+_k,csdrs,WT3),('cs_nst','Lily nightstand','bedside table drawer '+_k,csnst,WT3),('cs_che','Treasure chest with iron bands','trunk pirate blanket domed '+_k,csche,WT3),('cs_cup','Sideboard of birds and lilies','buffet cabinet '+_k,cscup,WT3)])
add12(DN,'Beds',[('cs_bed','Bed under a gold crown','queen canopy drapes velvet '+_k,csbed,FT3),('cs_tow',"Child's castle bed",'kids single towers flags steps '+_k,cstow,['#d9d2c4','#c9a9a4','#a9b7c9','#b9c4a8'])])
add12(DN,'Lamps',[('cs_chd','Crown chandelier of twelve candles','ceiling gold '+_k,cschd),('cs_lan','Hanging star of colored glass','lantern pendant ceiling '+_k,cslan),('cs_cei','Low star ceiling light','colored glass flush '+_k,cscei)],'c')
add12(DN,'Lamps',[('cs_sco','Iron arm with a lantern','sconce wall light '+_k,cssco)],'w')
add12(DN,'Lamps',[('cs_tor','Standing torch with a glass flame','floor lamp iron '+_k,cstor),('cs_tbl','Tower lamp with lit windows','table bedside '+_k,cstbl)])
add12(DN,'Heating and cooling',[('cs_fir','Tall fireplace with a hood of stars','wood fire stone mantel '+_k,csfir)])
add12(DN,'Wall art',[('cs_tap','Tapestry of a unicorn in a garden','woven hanging hares orange trees '+_k,cstap),('cs_tdr','Tapestry of a sleeping dragon','woven hanging moon stars '+_k,lambda:cstap('csdrg',1.05,1.36)),('cs_ban','Long banner with a crown','velvet flag hanging '+_k,csban,FT3),('cs_crs','Three painted house signs','tree star swan boards '+_k,cscrs),('cs_mir','Pointed mirror with a crown','looking glass '+_k,csmir,WT3),('cs_clk','Tower wall clock','time pendulum '+_k,csclk,WT3),('cs_map','Map of a make-believe island','picture treasure framed '+_k,csmap,WT3)],'w')
add12(DN,'Art',[('cs_amr','Suit of armor','knight steel plume standing '+_k,csarm2,FT3)])
add12(DN,'Music',[('cs_hrp','Gilded harp','strings instrument '+_k,cshrp),('cs_lut','Lute on a stand','strings instrument guitar '+_k,cslut)])
add12(DN,'Kitchen',[('cs_bas','Painted base cabinet','cupboard counter lily '+_k,csbas,WT3),('cs_bs2','Three drawers with gold stars','base cabinet counter '+_k,lambda:csbas('d3'),WT3),('cs_snk','Copper sink on painted cupboards','faucet counter '+_k,cssnk,WT3),('cs_rng','Enamel range with two towers','stove oven cooker '+_k,csrng,PT3),('cs_frg','Refrigerator in a painted cupboard','fridge freezer bird '+_k,csfrg,WT3)])
add12(DN,'Kitchen',[('cs_upr','Wall cupboard with colored panes','upper cabinet leaded glass '+_k,csupr,WT3)],'w')
add12(DN,'Bathroom',[('cs_tub','Copper tub on a stone step','bath soak '+_k,cstub),('cs_van','Washstand with a swan faucet','vanity sink bowl '+_k,csvan,WT3),('cs_toi','Toilet with a painted tank','high water closet '+_k,cstoi)])
add12(DN,'Little things',[('cs_crw','Crown on a cushion','king queen gold jewels velvet '+_k,cscrw,FT3),('cs_dra','Little stone dragon asleep','statue shelf '+_k,csdra),('cs_toy','Plush dragon','toy stuffed animal kids '+_k,cstoy),('cs_hrg','Hourglass','sand timer '+_k,cshrg),('cs_scr','Basket of rolled maps','scrolls paper '+_k,csscr),('cs_key','Ring of old keys','iron '+_k,cskey),('cs_trs','Small box of coins and jewels','treasure gold '+_k,cstrs)])
add12(DN,'Dishes',[('cs_gob','Two jeweled goblets','cups gold wine '+_k,csgob),('cs_plt','Star plates and two mugs','dishes '+_k,csplt)])
add12(DN,'Food',[('cs_pie','Tall banquet pie','pastry crust '+_k,cspie)])
add12(DN,'Plants',[('cs_lil','White lilies in a stone urn','flowers yard '+_k,cspls)])
add12(DN,'Garden',[('cs_fnt','Swan fountain','water stone yard pool '+_k,csfnt),('cs_wel','Wishing well','water bucket roof stone yard '+_k,cswel),('cs_grf','Stone dragon on a pillar','statue yard gate '+_k,csgrf),('cs_top','Clipped bush in a battlement tub','topiary yard '+_k,cstop),('cs_flg','Flagpole with a long pennant','pole banner yard star '+_k,csflg,FT3)])
add12(DN,'Fences',[('cs_fen','Low stone wall with battlements','yard '+_k,csfen)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drcas'+x_+('_o' if o_ else ''),'Oak board door with iron straps and a star' if not(j_ or o_) else '',_k+' doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),csdor_),WT3+PT3[:3]));KIT2.append(('drcsg'+x_+('_o' if o_ else ''),'Door of colored panes with a star' if not(j_ or o_) else '',_k+' garden doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),csdgl_),WT3+PT3[:3]))
_h=[('velvet','thr sof lov arm din bnc ott bed ban crw amr'),('oak','stl rnd lng cof sid dsk vnt bks war drs nst che cup mir clk map bas bs2 snk frg upr van'),('gloss','tow'),('enamel','rng'),('cotton','flg')]
for _m,_l in _h:KM43.update({'cs_'+i:_m for i in _l.split()})
KM43.update({d_+x_+o_:'gloss' for d_ in('drcas','drcsg') for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(cs_chd=(0,1.5),cs_lan=(0,1.3),cs_cei=(0,1.4),cs_sco=(0,.8),cs_tor=(0,1.3),cs_tbl=(0,.8),cs_fir=(0,1.2))
