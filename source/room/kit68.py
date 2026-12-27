"""For the park and the community garden: play things, picnic things, beds of vegetables, tools, a farm stand (kit2's namespace, after kit67). Our own designs."""
K68=len(KIT12);CD8,CD8b=(.84,.74,.62),(.72,.62,.50);SL8=(.44,.45,.47);SO8=(.22,.15,.10);GR8,GL8,GD8=(.16,.36,.08),(.30,.52,.14),(.08,.22,.06)
RED8,BLU8,YEL8,GRN8=(.74,.16,.12),(.12,.34,.62),(.95,.70,.14),(.18,.48,.28)
def b8(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):   # a box with its edges planed off: 44 triangles, light enough for a phone
    c=min(max(r,.0012),.022,w*.3,h*.3,d*.3);H=np.array((w,h,d))/2;V=[];N=[];U=[];F=[]
    def face(P,n):
        P=np.array(P);n=np.array(n,float);n/=np.linalg.norm(n);b=len(V);q=np.cross(P[1]-P[0],P[2]-P[0]);P=P if q@n>0 else P[::-1];a=int(np.argmax(abs(n)));uv=P[:,[2,1]] if a==0 else P[:,[0,2]] if a==1 else P[:,[0,1]]
        if (a!=1 and h>max(w,d)) is False and a==1 and d>w or (a==0 and d<h) or (a==2 and w<h):uv=uv[:,::-1]
        V.extend(P+np.array((x,y,z)));N.extend([n]*len(P));U.extend(uv+np.array((x+z,y))*.7);F.extend([[b,b+i,b+i+1] for i in range(1,len(P)-1)])
    for a in range(3):
        i,j=(a+1)%3,(a+2)%3
        for s in(-1,1):
            P=[]
            for e,f in((-1,-1),(1,-1),(1,1),(-1,1)):v=np.zeros(3);v[a]=s*H[a];v[i]=e*(H[i]-c);v[j]=f*(H[j]-c);P.append(v)
            n=np.zeros(3);n[a]=s;face(P,n)
            for t in(-1,1):   # the edge between side a and side i, along j
                P=[]
                for q,f in((0,-1),(0,1),(1,1),(1,-1)):v=np.zeros(3);v[a]=s*(H[a]-(c if q else 0));v[i]=t*(H[i]-(0 if q else c));v[j]=f*(H[j]-c);P.append(v)
                n=np.zeros(3);n[a]=s;n[i]=t;face(P,n)
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1):
                g=np.array((sx,sy,sz));P=[]
                for a in range(3):v=g*(H-c);v[a]=g[a]*H[a];P.append(v)
                face(P,g)
    return m.add(mat,np.array(V),np.array(F),np.array(U),C,np.array(N))
def rod8(m,mat,r,h,x,y,z,C=(1,1,1),n=7):   # a rod pointing at you: sides and one end, nothing behind
    t=np.linspace(0,2*pi,n+1);c,s=np.cos(t),np.sin(t);V=np.concatenate([np.c_[x+r*c,y+r*s,np.full(n+1,z-h/2)],np.c_[x+r*c,y+r*s,np.full(n+1,z+h/2)],np.c_[x+r*c,y+r*s,np.full(n+1,z+h/2)]]);N=np.concatenate([np.c_[c,s,0*c]]*2+[np.c_[0*c,0*c,0*c+1]]);k=n+1;F=[f for i in range(n) for f in([i,i+1,k+i+1],[i,k+i+1,k+i])]+[[2*k,2*k+i,2*k+i+1] for i in range(1,n-1)];return m.add(mat,V,np.array(F),V[:,:2],C,N)
def dot8(m,mat,r,x,y,z,C=(1,1,1),n=7):   # a flat round facing you
    t=np.linspace(0,2*pi,n+1)[:-1];V=np.c_[x+r*np.cos(t),y+r*np.sin(t),np.full(n,z)];return m.add(mat,V,np.array([[0,i,i+1] for i in range(1,n-1)]),V[:,:2],C,np.tile((0,0,1.),(n,1)))
def lf8(m,b,yaw,el,ln,w,C,droop=.8,sh='oval',nt=5,fold=.25,roll=0,mat='leafm',tip=None,ns=2):return leaf(m,b,yaw,el,ln,w,C,droop,sh,min(nt,2 if ln<.08 else 3 if ln<.3 else 6),fold,roll,mat,tip,2)
def _bed8(m,w=1.8,d=.9,h=.36,x=0,z=0,C=CD8,mat='pine'):   # boards, corner posts, a cap to sit on, dark soil
    n=2 if h<.45 else 3 if h<.65 else 4;e=h/n
    for i in range(n):
        for s in(-1,1):b8(m,mat,w,e-.004,.036,x,e*(i+.5),z+s*(d/2-.018),C if i%2 else CD8b,r=.004);b8(m,mat,.036,e-.004,d-.074,x+s*(w/2-.018),e*(i+.5),z,C if i%2 else CD8b,r=.004)
    for a in(-1,1):
        for b in(-1,1):b8(m,mat,.07,h-.01,.07,x+a*(w/2-.070),h/2,z+b*(d/2-.070),CD8b,r=.004)
    for s in(-1,1):b8(m,mat,w+.05,.028,.10,x,h+.010,z+s*(d/2-.03),C,r=.006);b8(m,mat,.10,.028,d-.16,x+s*(w/2-.03),h+.010,z,C,r=.006)
    b8(m,'soil',w-.08,.05,d-.08,x,h-.065,z,SO8,r=.012);g=rnd(int(w*100+d*10))
    for i in range(int(9*w*d)):S(m,'soil',g.uniform(.008,.020),(x+g.uniform(-w/2+.08,w/2-.08),h-.040,z+g.uniform(-d/2+.08,d/2-.08)),SO8,.6,n=5)
def _lett8(m,x,y,z,k=1.0,C=GL8,g=None,n=13):   # a loose head of leaves
    g=g or rnd(3)
    for i in range(n):q=i/n;lf8(m,(x,y-.01,z),i*2.4+g.uniform(-.2,.2),1.35-1.0*q,k*(.09+.09*q),k*(.07+.06*q),tuple(c*g.uniform(.85,1.15)*(1.25-.35*q) for c in C),.9*q+.2,'oval',5,-.22,ns=4)
def _cabb8(m,x,y,z,k=1.0,C=(.42,.58,.36),g=None):
    S(m,'leafm',.075*k,(x,y+.07*k,z),(.46,.58,.30),.9,n=12);_lett8(m,x,y,z,1.45*k,C,g,13)
def _carr8(m,x,y,z,g,C=(.90,.42,.08)):   # a carrot's shoulder and its feathers
    cy(m,'enamel',.013,.020,(x,y-.010,z),C,.009,n=10)
    for i in range(4):
        a=i*2.4+g.uniform(-.4,.4);l=g.uniform(.17,.27);dx,dz=np.cos(a),np.sin(a);P=[(x+dx*l*.45*t**1.6,y+l*(t-.18*t*t),z+dz*l*.45*t**1.6) for t in(0,.5,1)];T(m,'leafm',P,.0022,3,GR8)
        for j in range(3):t=.40+.25*j;q=np.interp(t,(0,.5,1),[p[0] for p in P]),np.interp(t,(0,.5,1),[p[1] for p in P]),np.interp(t,(0,.5,1),[p[2] for p in P]);lf8(m,q,a+(-1)**j*1.0,.5,.085-.015*j,.032,(.24,.46,.12),.5,'oval',3,.1,ns=2)
def _onion8(m,x,y,z,g):
    S(m,'gloss',.022,(x,y+.004,z),(.80,.55,.30),.85,n=10)
    for i in range(4):a=i*1.6;l=g.uniform(.22,.32);T(m,'leafm',[(x,y+.015,z),(x+.02*np.cos(a),y+l*.6,z+.02*np.sin(a)),(x+.09*np.cos(a),y+l,z+.09*np.sin(a))],.0055,3,(.26,.46,.20))
def _toma8(m,x,y,z,g,h=1.15,cage=1,C=(.80,.12,.06)):
    if cage:
        for i in range(4):
            r=.12+.035*i;yy=y+.18+.27*i;ring(m,'steel',r,.0028,(x,yy,z),CH7,n=14,q=3)
        for a in(0,2.09,4.19):T(m,'steel',[(x+.11*np.cos(a),y-.04,z+.11*np.sin(a)),(x+.225*np.cos(a),y+.99,z+.225*np.sin(a))],.0028,5,CH7)
    T(m,'leafm',[(x,y-.02,z),(x+.03,y+h*.35,z+.01),(x-.02,y+h*.7,z),(x+.02,y+h,z)],.009,6,(.20,.32,.10),k=2)
    for i in range(15):
        q=i/15;a=i*2.4;yy=y+.10+(h-.12)*q;l=.20-.07*q
        lf8(m,(x,yy,z),a,.55,l,l*.62,G[i%4] if i%3 else GR8,1.2,'fiddle',5,.2,ns=3)
    for i in range(9):
        a=i*2.4+.8;yy=y+.18+.09*i;rr=.075+.02*(i%3);ripe=i<6;S(m,'enamel',.026+.005*(i%3),(x+rr*np.cos(a),yy,z+rr*np.sin(a)),C if ripe else (.52,.62,.16),.88,n=8);T(m,'leafm',[(x,yy+.05,z),(x+rr*.7*np.cos(a),yy+.05,z+rr*.7*np.sin(a)),(x+rr*np.cos(a),yy+.024,z+rr*np.sin(a))],.0025,4,GR8)
def _pump8(m,x,y,z,r=.16,C=(.88,.42,.08),sy=.74,ry=0):   # ribs all round, a bent stem
    n=30;lv=np.linspace(0,pi,9);V=[];cl=[]
    for a in lv:
        for j in range(n+1):
            t=2*pi*j/n;rib=1-.075*abs(np.cos(t*5))**4;rr=r*rib*np.sin(a)**.85;V.append((rr*np.cos(t+ry)+x,y+r*sy*(1+np.cos(a)*(1-.20*np.exp(-(np.sin(a)/.35)**2))),rr*np.sin(t+ry)+z));cl.append([c*(.82+.18*rib*(1 if abs(np.cos(t*5))<.9 else .72)) for c in C])
    F=[];q=n+1
    for i in range(len(lv)-1):
        for j in range(n):F+=[[i*q+j,i*q+j+1,(i+1)*q+j+1],[i*q+j,(i+1)*q+j+1,(i+1)*q+j]]
    V=np.array(V);F=np.array(F);ce=np.array((x,y+r*sy,z));k=F[len(F)//2];nn=np.cross(V[k[1]]-V[k[0]],V[k[2]]-V[k[0]]);F=F if nn@(V[k[0]]-ce)>0 else F[:,::-1];m.add('enamel',V,F,V[:,[0,1]],np.array(cl),smooth(V,F));yt=y+2*r*sy*.90
    T(m,'bark',[(x,yt-.02,z),(x,yt+r*.18,z),(x+r*.22*np.cos(ry),yt+r*.36,z+r*.22*np.sin(ry))],[r*.13,r*.10,r*.12] if 0 else r*.105,7,(.42,.46,.22),k=2)
def _corn8(m,x,y,z,h,g):
    T(m,'leafm',[(x,y-.02,z),(x+.01,y+h*.5,z),(x,y+h,z)],.014,7,(.36,.50,.18))
    for i in range(9):
        q=i/9;a=(i%2)*pi+g.uniform(-.5,.5);lf8(m,(x,y+h*(.10+.78*q),z),a,1.05,.62-.22*q,.075,(.24+.05*g.rand(),.46,.13),1.9,'oval',7,.25,ns=3)
    for i in range(7):a=i*.9;T(m,'leafm',[(x,y+h-.02,z),(x+.04*np.cos(a),y+h+.13,z+.04*np.sin(a)),(x+.12*np.cos(a),y+h+.19,z+.12*np.sin(a))],.004,4,(.80,.66,.34),k=2)
    for e,a in((.46,.3),(.58,3.4)):
        c=(x+.045*np.cos(a),y+h*e,z+.045*np.sin(a));o=M();L(o,'leafm',[(0,0),(.022,.01),(.030,.07),(.026,.15),(.010,.20),(0,.205)],C=(.46,.60,.24),n=10);[T(o,'leafm',[(0,.195,0),(.012*np.cos(b),.225,.012*np.sin(b)),(.03*np.cos(b),.215,.03*np.sin(b))],.002,3,(.62,.34,.16)) for b in(0,1.6,3.1,4.7)];m.merge(o,c,-a,rz=-.30)
def _vine8(m,P,g,step=.12,lf=.11,C=GR8,r=.006,up=0):   # a runner with broad leaves standing off it
    P=np.array(P,float);T(m,'leafm',[tuple(p) for p in P],r,5,(.26,.40,.14),k=3);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=max(2,int(d[-1]/step))
    for i in range(n):
        s=d[-1]*(i+.5)/n;p=[np.interp(s,d,P[:,k]) for k in range(3)];a=g.uniform(0,2*pi);h=g.uniform(.05,.12)*(1 if not up else .3);lf8(m,(p[0]+.02*np.cos(a),p[1]+h,p[2]+.02*np.sin(a)),a,.35,lf*g.uniform(.8,1.25),lf*g.uniform(.95,1.2),tuple(c*g.uniform(.8,1.3) for c in C),.8,'oval',4,.12,ns=4);T(m,'leafm',[(p[0],p[1],p[2]),(p[0]+.02*np.cos(a),p[1]+h,p[2]+.02*np.sin(a))],.0025,4,(.30,.44,.16))
def _straw8(m,x,y,z,g,k=1.):
    for i in range(6):a=i*2.4;l=.10*k;p=(x+.03*k*np.cos(a),y+.05*k+.012*(i%3),z+.03*k*np.sin(a));T(m,'leafm',[(x,y,z),p],.002,3,GR8);[lf8(m,p,a+e,.35,l*.78,l*.72,(.13+.05*g.rand(),.34,.09),.7,'oval',4,.15,ns=3) for e in(-.6,.6)]
    for i in range(3):a=i*2.1+g.uniform(0,.5);L(m,'enamel',[(0,0),(.013,.014),(.012,.026),(0,.031)],(x+.085*k*np.cos(a),y+.004,z+.085*k*np.sin(a)),(.80,.06,.05),n=6)
    a=g.uniform(0,6);lf8(m,(x+.05*k*np.cos(a),y+.095*k,z+.05*k*np.sin(a)),a,.1,.02,.02,(.96,.95,.92),0,'oval',2,0,ns=2,mat='petal')
def gdroot():   # rows of carrots, onions and beets
    m=M();h=.36;_bed8(m);g=rnd(4);y=h-.038
    for r,z in enumerate((-.28,-.10,.10,.28)):
        n=(11,9,9,10)[r]
        for i in range(n):
            x=-.76+1.52*(i+.5)/n+g.uniform(-.012,.012)
            if r in(0,3):_carr8(m,x,y,z+g.uniform(-.01,.01),g,((.90,.42,.08),(.62,.16,.34))[r==3 and i%3==0])
            elif r==1:_onion8(m,x,y,z,g)
            else:
                S(m,'enamel',.024,(x,y+.004,z),(.44,.05,.16),.8,n=10);[lf8(m,(x,y+.02,z),k*2.4,1.15-.09*k,.15+.01*k,.055,(.16,.34,.10),.7,'oval',4,.2,ns=3) for k in range(5)];[T(m,'leafm',[(x,y+.01,z),(x+.03*np.cos(k*2.4),y+.075,z+.03*np.sin(k*2.4))],.003,4,(.58,.08,.20)) for k in range(5)]
    return m
def gdsal():   # lettuces green and red, cabbages, kale
    m=M();h=.36;_bed8(m);g=rnd(7);y=h-.038
    for i in range(6):
        x=-.72+.288*i;_lett8(m,x,y,.25,1.25,(GL8,(.42,.16,.14),(.52,.62,.22))[i%3],g)
        if i%2==0:_cabb8(m,x+.14,y,-.03,1.15,((.40,.56,.36),(.40,.24,.42))[i==2],g)
        for k in range(11):lf8(m,(x,y+.015*k,-.28),k*2.4,1.05-.05*k,.20-.006*k,.075,(.14,.30+.02*(k%3),.16),.8,'fiddle',5,.35,ns=4)
        T(m,'leafm',[(x,y,-.28),(x,y+.18,-.28)],.011,6,(.40,.52,.28))
    return m
def gdtom():   # tomatoes in cages, basil in front, marigolds between
    m=M();h=.36;_bed8(m);g=rnd(9);y=h-.038
    for i in range(4):_toma8(m,-.63+.42*i,y,-.12,g,1.10,1,((.80,.12,.06),(.92,.56,.08))[i==2])
    for i in range(7):
        x=-.75+.25*i
        if i%2:
            for k in range(8):lf8(m,(x,y+.05+.012*k,.27),k*2.4,.6,.06,.05,(.10,.26,.06),.7,'fiddle',3,.2,ns=3)
            for k in range(4):a=k*1.57+.4;p=(x+.05*np.cos(a),y+.14+.012*k,.27+.05*np.sin(a));[lf8(m,p,j*.785,.45,.024,.017,(.95,.50 if j%2 else .62,.06),.5,'oval',2,0,ns=2,mat='petal') for j in range(8)];S(m,'petal',.008,(p[0],p[1]+.004,p[2]),(.80,.36,.04),.7,n=6)
        else:
            for k in range(16):lf8(m,(x+.01*np.cos(k),y+.02+.011*k,.27+.01*np.sin(k)),k*2.4,.7,.070,.055,(.18,.44,.10),.8,'oval',4,.25,ns=3)
    return m
def gdsis():   # corn, beans up the stalks, squash round their feet
    m=M();h=.24;_bed8(m,1.8,1.2,h);g=rnd(12);y=h-.038
    for i in range(3):
        for j in range(2):
            x,z=-.52+.52*i,-.24+.48*j;hh=g.uniform(1.75,2.0);_corn8(m,x,y,z,hh,g);P=[(x+.028*np.cos(t),y+.06*t,z+.028*np.sin(t)) for t in np.linspace(0,19,28)];T(m,'leafm',P,.004,4,(.22,.42,.12))
            for k in range(9):p=P[3*k];[lf8(m,p,3*k*.7+e,.3,.07,.055,(.18,.42,.12),.6,'oval',3,.1,ns=3) for e in(-.7,0,.7)]
            for k in range(3):p=P[9+6*k];T(m,'leafm',[p,(p[0]+.03,p[1]-.03,p[2]+.02),(p[0]+.035,p[1]-.13,p[2]+.02)],.0048,5,(.34,.56,.18),k=2)
    _vine8(m,[(-.80,y+.01,.05),(-.40,y+.02,.02),(0,y+.02,-.06),(.40,y+.02,.04),(.80,y+.02,0)],g,.11,.16);_vine8(m,[(-.78,y+.01,.46),(-.2,y+.02,.44),(.3,y+.02,.48),(.80,y+.02,.44)],g,.12,.15);_vine8(m,[(-.78,y+.01,-.46),(-.2,y+.02,-.45),(.78,y+.02,-.46)],g,.13,.15)
    for x,z,r,C in((-.26,.02,.075,(.90,.62,.16)),(.28,-.02,.085,(.30,.42,.14)),(.05,.46,.07,(.90,.62,.16)),(-.62,.40,.06,(.30,.42,.14))):_pump8(m,x,y,z,r,C,.72,x*5)
    return m
def gdpum():   # a patch of pumpkins on a mound
    m=M();g=rnd(21);n=30;V=[(0,.12,0)]
    for q,yy in((.35,.115),(.65,.09),(.88,.045),(1.0,0)):V+=[(1.15*q*np.cos(2*pi*i/n)*(1+.04*np.sin(i*2.1)),yy,.85*q*np.sin(2*pi*i/n)*(1+.05*np.cos(i*1.7))) for i in range(n)]
    F=[[0,1+(i+1)%n,1+i] for i in range(n)]
    for k in range(3):F+=sum([[[1+k*n+i,1+k*n+(i+1)%n,1+(k+1)*n+(i+1)%n],[1+k*n+i,1+(k+1)*n+(i+1)%n,1+(k+1)*n+i]] for i in range(n)],[])
    V=np.array(V);F=np.array(F);m.add('soil',V,F,V[:,[0,2]],SO8,smooth(V,F));top=lambda x,z:float(np.interp(np.hypot(x/1.15,z/.85),(0,.35,.65,.88,1),(.12,.115,.09,.045,0)))
    for A in([(-.05,0),(-.4,.15),(-.75,.05),(-1.0,-.12)],[(0,.05),(.3,.3),(.7,.28),(1.0,.1)],[(.05,0),(.35,-.25),(.65,-.45),(.3,-.70)],[(-.05,-.05),(-.3,-.35),(-.65,-.45)],[(0,.08),(-.15,.42),(-.5,.60),(.1,.72)]):_vine8(m,[(x,top(x,z)+.015,z) for x,z in A],g,.10,.19)
    for x,z,r,C in((-.55,-.12,.17,(.88,.42,.08)),(.52,.02,.20,(.90,.45,.09)),(.12,.42,.14,(.88,.40,.08)),(.38,-.52,.13,(.86,.80,.66)),(-.38,-.50,.12,(.90,.48,.10)),(-.28,.38,.095,(.42,.50,.16))):_pump8(m,x,top(x,z)-.015,z,r,C,.72,x*7)
    return m
def gdherb():   # a spiral of stones, dry and warm at the top, damp at the foot
    m=M();g=rnd(31);N=34
    for i in range(N):
        t=i/N;a=t*2*pi*1.72;R=.80-.52*t;top=.16+.50*t;x,z=R*np.cos(a),R*np.sin(a);nl=max(1,round(top/.10))
        for k in range(nl):S(m,'stonef',.084*g.uniform(.9,1.12),(x+g.uniform(-.012,.012),.05+k*.095,z+g.uniform(-.012,.012)),tuple(g.uniform(.62,.86)*c for c in(.62,.58,.52)),.66,n=5)
    for i in range(26):
        t=i/26;a=t*2*pi*1.72+.0;R=.80-.52*t-.13;y=.10+.46*t;S(m,'soil',.15,(R*np.cos(a),y-.075,R*np.sin(a)),SO8,.62,n=5)
    cy(m,'soil',.18,.56,(0,0,0),SO8,.14,n=16)
    for i,t in enumerate(np.linspace(.03,.99,13)):
        a=t*2*pi*1.72;R=.80-.52*t-.13;x,y,z=R*np.cos(a),.115+.46*t,R*np.sin(a);k=i%5
        if k==0:[T(m,'leafm',[(x,y,z),(x+.02*np.cos(j),y+.12,z+.02*np.sin(j)),(x+.06*np.cos(j),y+.20,z+.06*np.sin(j))],.0028,4,(.24,.46,.14)) for j in range(9)]   # chives
        elif k==1:
            for j in range(5):b=j*2.4;P=[(x,y,z),(x+.03*np.cos(b),y+.13,z+.03*np.sin(b)),(x+.05*np.cos(b),y+.24,z+.05*np.sin(b))];T(m,'leafm',P,.003,3,(.36,.44,.30));L(m,'petal',[(0,.14),(.011,.16),(.009,.22),(0,.27)],(x+.045*np.cos(b),y,z+.045*np.sin(b)),(.44,.32,.68),n=5)
        elif k==2:[lf8(m,(x+.03*np.cos(j),y+.01*j,z+.03*np.sin(j)),j*2.4,.6,.075,.05,(.16,.40,.10),.8,'oval',4,.2,ns=3) for j in range(16)]
        elif k==3:
            for j in range(8):b=j*2.4;P=[(x,y,z),(x+.02*np.cos(b),y+.10,z+.02*np.sin(b)),(x+.05*np.cos(b),y+.22,z+.05*np.sin(b))];T(m,'leafm',P,.0032,3,(.34,.30,.20));[lf8(m,(x+(.02+.03*q)*np.cos(b),y+.06+.15*q,z+(.02+.03*q)*np.sin(b)),b+c,.8,.036,.006,(.30,.42,.28),.2,'oval',2,0,ns=2) for q in(.2,.6,1) for c in(0,3)]
        else:[lf8(m,(x+.04*np.cos(j*1.9),y+.012*(j%6),z+.04*np.sin(j*1.9)),j*2.4,.8,.055,.032,(.52,.60,.50),.5,'oval',3,.2,ns=3) for j in range(16)]
    return m
def gdstr():   # three trays of strawberries, one above the other
    m=M();g=rnd(41)
    for w,h0,h in((1.10,0,.26),(.76,.24,.24),(.42,.46,.24)):
        for i in range(2):
            for s in(-1,1):b8(m,'pine',w,h/2-.004,.028,0,h0+h*(i+.5)/2,s*(w/2-.014),CD8 if i else CD8b,r=.004);b8(m,'pine',.028,h/2-.004,w-.058,s*(w/2-.014),h0+h*(i+.5)/2,0,CD8 if i else CD8b,r=.004)
        b8(m,'soil',w-.06,.03,w-.06,0,h0+h-.04,0,SO8,r=.01)
    for w,wi,y in((1.10,.76,.235),(.76,.42,.455)):
        R=(w+wi)/4;n=5 if w>1 else 3
        for s in(-1,1):
            for i in range(n):q=(-1+2*i/n)*R;_straw8(m,q,y,s*R,g,.9);_straw8(m,s*R,y,q+2*R/n if s<0 else q,g,.9)
    [_straw8(m,x,.675,z,g,.95) for x in(-.09,.09) for z in(-.09,.09)];return m
def gdhib():   # a bed on legs: garden standing up or sitting in a wheelchair
    m=M();w,d,h=1.60,.62,.84
    for a in(-1,1):
        for b in(-1,1):b8(m,'pine',.075,h-.03,.075,a*(w/2-.05),(h-.03)/2,b*(d/2-.05),CD8b,r=.006)
        b8(m,'pine',.05,.06,d-.16,a*(w/2-.05),.52,0,CD8b,r=.004)
    for i in range(2):
        for s in(-1,1):b8(m,'pine',w,.112,.030,0,.60+.115*i,s*(d/2-.0),CD8 if i else CD8b,r=.004);b8(m,'pine',.030,.112,d-.03,s*(w/2-.0),.60+.115*i,0,CD8 if i else CD8b,r=.004)
    for s in(-1,1):b8(m,'pine',w+.10,.026,.085,0,.785,s*(d/2+.005),CD8,r=.006);b8(m,'pine',.085,.026,d-.075,s*(w/2+.005),.785,0,CD8,r=.006)
    b8(m,'pine',w-.03,.03,d-.03,0,.545,0,CD8b);b8(m,'soil',w-.05,.05,d-.05,0,.725,0,SO8,r=.01);g=rnd(51);y=.748
    for i in range(5):x=-.62+.31*i;_lett8(m,x,y,.13,.85,(GL8,(.42,.16,.14))[i%2],g,12);[_carr8(m,x+e,y,-.16,g) for e in(-.08,.04)]
    cX(m,'steel',.010,.5,.35,.70,d/2+.05,CH7,n=10);[cZ(m,'steel',.007,.04,x,.70,d/2+.012,CH7,n=8) for x in(.14,.56)]
    for x,k in((.22,0),(.46,1)):   # a hand fork and a trowel on the rail
        o=M();cY(o,'oak',.013,.12,0,-.13,0,(.72,.30,.18),n=10);cY(o,'steel',.005,.06,0,-.19,0,SL8,n=8)
        if k:upr(o,'steel',np.array([(-.03,-.19),(.03,-.19),(.032,-.27),(0,-.33),(-.032,-.27)]),0,.003,SL8,.0008)
        else:b8(o,'steel',.066,.012,.006,0,-.195,0,SL8);[b8(o,'steel',.009,.11,.004,e,-.25,0,SL8,r=.001) for e in(-.028,0,.028)]
        ring(o,'jute',.012,.002,(0,.0,0),(.8,.7,.5),n=14,rx=pi/2,q=5);m.merge(o,(x,.71,d/2+.055))
    return m
def gdtee():   # six poles tied at the top, beans climbing up them: a hiding place by August
    m=M();g=rnd(61);H=2.15;ring(m,'jute',.05,.012,(0,H-.12,0),(.75,.64,.44),n=16);ring(m,'jute',.05,.012,(0,H-.145,0),(.75,.64,.44),n=16);ring(m,'soil',.62,.055,(0,.0,0),SO8,n=34)
    for i in range(7):
        a=2*pi*i/8+pi/2+pi/8+.0;q=np.array((np.cos(a),0,np.sin(a)));T(m,'bamboo',[tuple(q*.62),tuple(q*.03+np.array((0,H-.13,0))),tuple(-q*.045+np.array((0,H+.09,0)))],.012,7,(.86,.74,.50))
        P=[];n=26
        for k in range(n):t=k/(n-1)*.93;b=k*1.25;c=q*(.62*(1-t)+.03*t);P.append((c[0]+.03*np.cos(b),t*(H-.1)+.02,c[2]+.03*np.sin(b)))
        T(m,'leafm',P,.0045,4,(.26,.44,.14))
        for k in range(1,n):
            for e in(0,):lf8(m,P[k],k*1.9+e,.25,g.uniform(.12,.17),g.uniform(.11,.14),(.13+.06*g.rand(),.36+.08*g.rand(),.09),.8,'oval',4,.12,ns=3)
            if k%4==1:p=P[k];[T(m,'leafm',[(p[0]+e,p[1],p[2]),(p[0]+e+.01,p[1]-.13,p[2]+.02)],.0052,5,(.34,.56,.18)) for e in(0,.03)]
            if k%5==0:[S(m,'petal',.012,(P[k][0]+.02*e,P[k][1]+.045,P[k][2]+.03*np.sign(P[k][2]+.01)),(.86,.16,.10),1,n=5) for e in(-1,1)]
    return m
def gdcld():   # a low box with a sloping glass lid, propped open with a stick
    m=M();w,d=1.20,.80;hb,hf=.44,.26;b8(m,'pine',w,hb,.03,0,hb/2,-d/2+.015,CD8b,r=.004);b8(m,'pine',w,hf,.03,0,hf/2,d/2-.015,CD8b,r=.004)
    for s in(-1,1):o=M();upr(o,'pine',np.array([(-d/2+.03,0),(d/2-.03,0),(d/2-.03,hb-.01),(-d/2+.03,hf+.01)]),0,.03,CD8b,.002);m.merge(o,(s*(w/2-.015)-.015,0,0),pi/2)
    b8(m,'soil',w-.07,.06,d-.07,0,.10,0,SO8,r=.01);g=rnd(71);[_lett8(m,x,.125,z,.62,(GL8,(.42,.16,.14))[(i+j)%2],g,9) for i,x in enumerate((-.42,-.14,.14,.42)) for j,z in enumerate((-.18,.12))]
    o=M();l=np.hypot(d,hb-hf)+.05
    for s in(-1,1):b8(o,'pine',.055,.035,l,s*(w/2-.027),0,l/2,CD8,r=.004);b8(o,'pine',w-.11,.035,.055,0,0,l/2+s*(l/2-.028),CD8,r=.004)
    b8(o,'pine',.03,.03,l-.11,0,0,l/2,CD8,r=.003);b8(o,'clear',w-.10,.006,l-.10,0,.004,l/2,(.94,.98,.97),r=.001);m.merge(o,(0,hb+.02,-d/2),rx=-.28);T(m,'oak',[(w/2-.06,hf,d/2-.02),(w/2-.06,hf+.36,d/2-.045)],.010,6,CD8b);return m
def _pot8(m,x,y,z,r=.055,h=.10,C=(.76,.40,.25),pl=0,g=None):
    L(m,'terra' if 0 else 'ceramic',[(0,0),(r*.68,0),(r*.92,h*.74),(r*1.06,h*.74),(r*1.06,h),(r*.92,h),(r*.86,h*.82),(0,h*.82)],(x,y,z),C,n=20)
    if pl:cy(m,'soil',r*.86,.004,(x,y+h*.82,z),SO8,n=16);[lf8(m,(x,y+h*.8+.01*k,z),k*2.4,.8,.075,.045,(.20,.46,.13),.7,'oval',4,.2,ns=3) for k in range(8)]
def gdpot():   # a bench to stand at: a slatted shelf below, hooks and a small shelf above, a tub of soil let into the top
    m=M();w,d,h=1.30,.58,.90
    for a in(-1,1):b8(m,'pine',.065,h-.03,.065,a*(w/2-.04),(h-.03)/2,d/2-.045,CD8b,r=.005);b8(m,'pine',.065,1.62,.045,a*(w/2-.04),.81,-d/2+.03,CD8b,r=.005);b8(m,'pine',.03,.07,d-.10,a*(w/2-.04),h-.07,0,CD8b);b8(m,'pine',.03,.05,d-.10,a*(w/2-.04),.22,0,CD8b)
    for z in(d/2-.045,-d/2+.045):b8(m,'pine',w-.14,.07,.03,0,h-.07,z,CD8b)
    n=5
    for i in range(n):b8(m,'pine',w+.06,.028,d/n-.006,0,h-.014,-d/2+d/n*(i+.5),CD8 if i%2 else CD8b,r=.005);b8(m,'pine',w-.02,.020,d/n-.03,0,.255,-d/2+d/n*(i+.5),CD8b,r=.004)
    for y in(1.05,1.17,1.29,1.41,1.53):b8(m,'pine',w-.14,.10,.018,0,y,-d/2+.032,CD8 if int(y*100)%8 else CD8b,r=.004)
    b8(m,'pine',w+.04,.024,.17,0,1.632,-d/2+.075,CD8,r=.005);g=rnd(81);[_pot8(m,x,1.645,-d/2+.08,.05,.09,((.76,.40,.25),(.80,.47,.30))[i%2],1,g) for i,x in enumerate((-.50,-.34,.30,.46))]
    for x,k in((-.42,0),(-.26,1),(-.10,2)):   # tools on hooks
        T(m,'steel',[(x,1.44,-d/2+.04),(x,1.44,-d/2+.07),(x,1.46,-d/2+.075)],.003,5,CH7);o=M();cY(o,'oak',.013,.13,0,-.14,0,((.72,.30,.18),(.30,.46,.30),(.72,.30,.18))[k],n=10);cY(o,'steel',.005,.05,0,-.19,0,SL8,n=8)
        if k==1:b8(o,'steel',.07,.012,.006,0,-.195,0,SL8);[b8(o,'steel',.009,.10,.004,e,-.245,0,SL8,r=.001) for e in(-.030,0,.030)]
        else:upr(o,'steel',np.array([(-.032+.012*(k==2),-.19),(.032-.012*(k==2),-.19),(.034-.012*(k==2),-.28),(0,-.33),(-.034+.012*(k==2),-.28)]),0,.003,SL8,.0008)
        m.merge(o,(x,1.45,-d/2+.066))
    b8(m,'enamel',.40,.02,.30,.38,h+.006,.05,GRN8,r=.008);b8(m,'soil',.36,.03,.26,.38,h+.018,.05,SO8,r=.01);S(m,'soil',.10,(.42,h+.02,.02),SO8,.6,n=14);[_pot8(m,x,h,z,.055,.10,(.76,.40,.25),k,g) for x,z,k in((-.52,.10,1),(-.36,.14,1),(-.46,-.06,0))]
    for i in range(4):_pot8(m,-.12,h+.028*i,.08,.06,.11)
    b8(m,'jute',.42,.30,.26,-.35,.415,0,(.78,.66,.46),r=.10);b8(m,'enamel',.30,.24,.30,.10,.385,0,(.62,.66,.66),r=.03);[_pot8(m,.44,.265+.035*i,.0,.09,.16) for i in range(3)];return m
def gdcmp():   # three bays: fresh, half done, ready to use
    m=M();w,d,h=2.55,.90,.90;n=3;e=w/n;g=rnd(91)
    for i in range(n+1):
        x=-w/2+e*i
        for z in(-d/2,d/2):b8(m,'pine',.08,h,.08,x,h/2,z,CD8b,r=.005)
        for k in range(6):b8(m,'pine',.024,.115,d-.09,x,.08+.145*k,0,CD8 if k%2 else CD8b,r=.004)
    for k in range(6):b8(m,'pine',w-.02,.115,.024,0,.08+.145*k,-d/2+.0,CD8 if k%2 else CD8b,r=.004)
    for i,q in enumerate((4,3,2)):
        for k in range(q):b8(m,'pine',e-.09,.115,.024,-w/2+e*(i+.5),.08+.145*k,d/2-.0,CD8 if k%2 else CD8b,r=.004)
    for i,(hh,C) in enumerate(((.62,(.36,.30,.14)),(.46,(.30,.20,.12)),(.30,SO8))):
        x0=-w/2+e*i+.05;N=9;P=[[(x0+(e-.10)*u,hh+(.07*np.sin(pi*u)*np.sin(pi*v))+g.uniform(-.012,.012),-d/2+.03+(d-.06)*v) for v in np.linspace(0,1,7)] for u in np.linspace(0,1,N)];sheet7(m,'soil',P,C,.004)
        if i==0:
            for k in range(70):a=g.uniform(0,6.28);lf8(m,(x0+g.uniform(.05,e-.15),hh+.03+g.uniform(0,.05),g.uniform(-.36,.36)),a,g.uniform(-.1,.4),g.uniform(.05,.11),.05,((.62,.42,.14),(.30,.46,.12),(.50,.28,.10),(.40,.50,.16))[k%4],.4,'oval',3,.1,ns=3)
            for k in range(9):S(m,'enamel',.018,(x0+g.uniform(.1,e-.2),hh+.07,g.uniform(-.3,.3)),((.94,.90,.84),(.88,.46,.10),(.72,.10,.08))[k%3],.5,n=8)
        elif i==1:
            for k in range(34):lf8(m,(x0+g.uniform(.05,e-.15),hh+.03+g.uniform(0,.03),g.uniform(-.36,.36)),g.uniform(0,6),.1,.06,.035,((.36,.24,.12),(.28,.18,.10))[k%2],.3,'oval',2,.1,ns=2)
    T(m,'oak',[(w/2-.40,.38,.10),(w/2-.18,1.28,.42)],.014,8,CD8b);b8(m,'oak',.09,.02,.022,w/2-.175,1.295,.43,CD8b);return m
def gdtls():   # long tools in a rack: spade, fork, rake, hoe, broom
    m=M();w=1.10;b8(m,'pine',w,.05,.34,0,.045,0,CD8b,r=.006);b8(m,'pine',w,.09,.03,0,.95,-.13,CD8,r=.006);b8(m,'pine',w,.03,.18,0,.99,-.05,CD8,r=.005)
    for a in(-1,1):b8(m,'pine',.06,1.04,.05,a*(w/2-.03),.52,-.14,CD8b,r=.005);b8(m,'pine',.05,.05,.34,a*(w/2-.03),.09,0,CD8b)
    for i,x in enumerate((-.42,-.21,0,.21,.42)):
        z=-.02;H_=1.42 if i>1 else 1.20;cY(m,'oak',.0145,H_-.24,x,.30,z,(.86,.66,.42),n=10)
        if i<2:   # D handles, square blade and tines
            T(m,'oak',[(x,1.26,z),(x-.05,1.33,z),(x-.05,1.38,z),(x+.05,1.38,z),(x+.05,1.33,z),(x,1.26,z)],.011,7,(.62,.20,.14));cY(m,'steel',.019,.18,x,.30,z,SL8,n=10)
            if i==0:slab_=np.array([(-.085,.31),(.085,.31),(.08,.09),(0,.075),(-.08,.09)]);upr(m,'steel',slab_+np.array((x,0)),z,.005,SL8,.001)
            else:b8(m,'steel',.17,.018,.016,x,.305,z,SL8);[T(m,'steel',[(x+e,.30,z),(x+e,.085,z+.01)],.0055,6,SL8) for e in(-.075,-.025,.025,.075)]
        elif i==2:cY(m,'steel',.017,.10,x,.22,z,SL8,n=10);b8(m,'steel',.36,.022,.014,x,.20,z+.01,SL8);[T(m,'steel',[(x-.17+.034*k,.20,z+.01),(x-.17+.034*k,.125,z+.03)],.004,5,SL8) for k in range(11)]
        elif i==3:T(m,'steel',[(x,.32,z),(x,.20,z),(x,.14,z+.05)],.008,7,SL8,k=2);b8(m,'steel',.16,.10,.005,x,.12,z+.065,SL8,r=.001)
        else:
            b8(m,'oak',.30,.045,.05,x-.0,.30,z,(.62,.20,.14),r=.01);g=rnd(5);[T(m,'jute',[(x-.135+.0135*k,.29,z+e),(x-.16+.0160*k,.085,z+e*1.6)],.0055,4,(.82,.68,.40)) for k in range(21) for e in(-.014,.014)]
    return m
def gdscw():   # a scarecrow with a sack for a head and a straw hat, no face to be afraid of
    m=M();T(m,'bark',[(0,0,0),(0,1.55,0)],.025,8,(.62,.48,.32));cX(m,'bark',.020,1.35,0,1.28,0,(.62,.48,.32),n=8);C=(.62,.20,.16)
    L(m,'plaid',[(.0,.80),(.17,.80),(.165,.95),(.15,1.18),(.13,1.32),(.06,1.38),(0,1.38)],C=(.92,.62,.52),n=22,sm=2)
    for s in(-1,1):
        T(m,'plaid',[(s*.08,1.29,0),(s*.32,1.29,.005),(s*.54,1.27,.01)],.055,10,(.92,.62,.52),k=2);g=rnd(5+s)
        for k in range(16):a=k*.8;T(m,'jute',[(s*.52,1.275,.01),(s*.60,1.27+.03*np.sin(a),.01+.03*np.cos(a)),(s*.68,1.25+.06*np.sin(a),.01+.06*np.cos(a))],.004,4,(.90,.76,.40))
        T(m,'denim',[(s*.075,.86,0),(s*.095,.55,.01),(s*.11,.26,.0)],.068,10,(.42,.54,.72),k=2)
        for k in range(16):a=k*.8;T(m,'jute',[(s*.11,.27,0),(s*.11+.035*np.cos(a),.20,.035*np.sin(a)),(s*.11+.07*np.cos(a),.12,.07*np.sin(a))],.004,4,(.90,.76,.40))
        b8(m,'denim',.035,.012,.012,s*.075,1.03,.155,(.36,.48,.66)),T(m,'denim',[(s*.075,1.02,.158),(s*.072,1.16,.142),(s*.066,1.30,.105),(s*.06,1.37,.02),(s*.066,1.30,-.105),(s*.075,1.02,-.158)],.012,6,(.36,.48,.66),k=3)
    L(m,'denim',[(0,.72),(.12,.73),(.165,.80),(.178,.88),(.174,1.02),(.168,1.03),(0,1.03)],C=(.42,.54,.72),n=24);S(m,'jute',.115,(0,1.50,0),(.86,.72,.50),1.12,n=20);ring(m,'jute',.052,.012,(0,1.385,0),(.62,.44,.24),n=18)
    [S(m,'black',.012,(s*.040,1.525,.107),DK7,1,n=8) for s in(-1,1)];T(m,'black',[(-.045,1.465,.108),(0,1.448,.116),(.045,1.465,.108)],.003,5,(.40,.24,.14),k=2)
    L(m,'jute',[(.27,1.565),(.28,1.572),(.13,1.605),(.115,1.70),(.06,1.735),(0,1.74),(0,1.725),(.10,1.68),(.115,1.59),(.27,1.560)],C=(.88,.72,.40),n=30);ring(m,'cotton',.121,.012,(0,1.625,0),C,n=26);return m
def gdhot():   # rooms for insects: canes, drilled logs, cones, bricks
    m=M();w,d,h=.90,.24,1.30
    for a in(-1,1):b8(m,'pine',.045,h,d,a*(w/2-.022),h/2,0,CD8b,r=.004)
    for y in(.12,.50,.88,1.26):b8(m,'pine',w-.09,.03,d,0,y,0,CD8b,r=.004)
    b8(m,'pine',.03,1.14,d,.02,.69,0,CD8b,r=.004);b8(m,'pine',w-.09,1.14,.012,0,.69,-d/2+.006,CD8b)
    for s in(-1,1):o=M();b8(o,'shakes' if 0 else 'pine',.62,.026,d+.16,.27*s,0,0,(.52,.44,.36),r=.004);m.merge(o,(s*.015,1.47,.02),rz=-s*.42)
    o=M();upr(o,'pine',np.array([(-w/2,0),(w/2,0),(0,.195)]),-.01,.02,CD8,.002);m.merge(o,(0,1.275,0));g=rnd(3);X=((-.40,.005),(.035,.405))
    def cells(k,y0,f):
        x0,x1=X[k];f(x0+.004,x1-.004,y0+.137,y0+.480)
    def canes(x0,x1,a,b,r=.020,C=(.86,.72,.46)):
        for j in range(int((b-a)/(r*1.75))):
            for i in range(int((x1-x0)/(2*r))):x=x0+r+(j%2)*r+i*2*r;y=a+r+j*r*1.75;(x<x1-r*.9 and y<b-r) and (rod8(m,'bamboo',r*.96,.17,x,y,0,tuple(c*g.uniform(.8,1.1) for c in C)),dot8(m,'black',r*.55,x,y,.0858,(.08,.05,.03),6))
    def logs(x0,x1,a,b):
        for x,y,r in((x0+.095,a+.095,.092),(x1-.088,a+.082,.080),(x0+.11,a+.265,.076),(x1-.105,a+.245,.085)):rod8(m,'bark',r,.17,x,y,0,(.56,.42,.30),n=16);dot8(m,'pine',r*.90,x,y,.0862,(.90,.72,.50),16);[dot8(m,'black',.0075,x+r*q*np.cos(t),y+r*q*np.sin(t),.0874,(.08,.05,.03),6) for q,N in((.0,1),(.38,5),(.70,9)) for t in np.linspace(0,2*pi,N+1)[:-1]]
    def cones(x0,x1,a,b):
        for j in range(4):
            for i in range(5):
                c=(x0+.042+i*.078+(j%2)*.02,a+.040+j*.074,.02);S(m,'bark',.034,c,(.46,.30,.18),1,n=8);[lf8(m,(c[0]+.010*np.cos(t),c[1]+.010*np.sin(t)-.0,c[2]+.030-.004*(k//6)),t if 0 else -t,.5,.032,.028,(.58,.40,.24),.2,'oval',2,0,ns=2,mat='bark') for k,t in enumerate(np.arange(0,11,1.3))]
    def bricks(x0,x1,a,b):
        for j in range(3):b8(m,'ceramic',x1-x0-.02,.095,.16,(x0+x1)/2,a+.05+j*.105,0,(.72,.36,.24),r=.004);[dot8(m,'black',.019,x,a+.05+j*.105+e,.0808,(.10,.05,.03),8) for x in np.linspace(x0+.05,x1-.05,6) for e in(-.022,.022)]
    cells(0,0,bricks);cells(1,0,logs);cells(0,.38,canes);cells(1,.38,cones);cells(0,.76,logs);cells(1,.76,lambda *q:canes(*q,r=.014,C=(.76,.60,.36)));return m
def gdpmp():   # an iron hand pump on a stone, a bucket under the spout
    m=M();b8(m,'stonef',.70,.12,.60,0,.06,0,(.78,.75,.70),r=.03);I=(.10,.26,.20);L(m,'enamel',[(0,.12),(.11,.12),(.11,.15),(.055,.17),(.050,.62),(.085,.66),(.085,.98),(.10,.99),(.10,1.02),(.05,1.05),(.02,1.10),(0,1.10)],(0,0,-.12),I,n=26);T(m,'enamel',[(0,.78,-.05),(0,.79,.08),(0,.75,.15),(0,.67,.165)],.030,12,I,k=3);ring(m,'enamel',.030,.007,(0,.67,.165),I,n=18)
    T(m,'enamel',[(0,1.08,-.12),(0,1.18,-.12)],.012,8,(.6,.6,.6));T(m,'enamel',[(0,1.18,-.10),(0,1.20,-.24),(0,1.12,-.44),(0,.74,-.56),(0,.62,-.56)],.015,9,I,k=4);T(m,'enamel',[(0,1.02,-.20),(0,1.20,-.24)],.012,8,I);S(m,'enamel',.022,(0,.61,-.56),I,n=12)
    L(m,'steel',[(0,.125),(.105,.125),(.140,.38),(.146,.385),(.140,.39),(.133,.385),(.100,.14),(0,.14)],(0,0,.165),(.76,.78,.80),n=30);cy(m,'water',.128,.003,(0,.335,.165),(.55,.68,.72),n=26);T(m,'steel',[(-.14,.38,.165),(-.12,.46,.235),(0,.50,.262),(.12,.46,.235),(.14,.38,.165)],.004,6,SL8,k=4);return m
def gdcrt():   # a two-wheeled cart with the day's picking
    m=M();w,l=.62,1.05;y0=.42
    for i in range(5):b8(m,'pine',w,.02,l/5-.004,0,y0,-l/2+l/5*(i+.5),CD8,r=.003)
    for s in(-1,1):b8(m,'pine',.022,.15,l,s*(w/2-.01),y0+.085,0,GRN8,r=.004);b8(m,'pine',w-.04,.15,.022,0,y0+.085,s*(l/2-.01),GRN8,r=.004)
    for s in(-1,1):
        o=M();ring(o,'rubber',.285,.022,(0,0,0),DK7,n=36);ring(o,'enamel',.262,.010,(0,0,0),RED8,n=36);[T(o,'enamel',[(0,0,0),(.26*np.cos(a),0,.26*np.sin(a))],.007,6,RED8) for a in np.linspace(0,2*pi,11)[:-1]];cy(o,'steel',.032,.06,(0,-.03,0),SL8,n=14);m.merge(o,(s*(w/2+.055),.307,.05),rz=pi/2)
        T(m,'oak',[(s*.24,y0-.03,-l/2+.1),(s*.24,y0-.03,l/2),(s*.22,y0+.22,l/2+.46)],.016,8,CD8b);T(m,'steel',[(s*.2,y0-.02,l/2-.12),(s*.2,.0,l/2-.06)],.011,8,SL8)
    cX(m,'steel',.012,w+.12,0,.307,.05,SL8);cX(m,'oak',.016,.46,0,y0+.22,l/2+.46,CD8b);g=rnd(17);y=y0+.030
    _pump8(m,-.13,y,-.30,.135,(.88,.42,.08),.74,.4);_pump8(m,.15,y,-.32,.105,(.86,.80,.66),.72,1.9)
    for k in range(9):o=M();L(o,'enamel',[(0,0),(.006,.02),(.016,.10),(.019,.15),(.012,.165),(0,.168)],C=(.90,.42,.08),n=9);[T(o,'leafm',[(0,.165,0),(.02*np.cos(q),.26,.02*np.sin(q)),(.05*np.cos(q),.32,.05*np.sin(q))],.0035,4,GR8) for q in range(5)];m.merge(o,(-.22+.040*(k%4),y+.03+.026*(k//4),.10+.01*(k%3)),g.uniform(-.15,.15),rx=pi/2-.05,rz=0)
    for k in range(13):S(m,'enamel',.032+.004*(k%3),(.07+.068*(k%4),y+.036+.050*(k//8),-.05+.070*(k//4%2 if k>=8 else k//4)),((.80,.12,.06),(.80,.12,.06),(.92,.56,.08))[k%3],.9,n=12)
    for k in range(5):o=M();L(o,'gloss',[(0,0),(.022,.012),(.026,.10),(.020,.19),(.010,.215),(0,.217)],C=(.14,.30,.08),n=12,sm=2);m.merge(o,(.04+.055*k,y+.03,.26),g.uniform(-.2,.2),rx=pi/2)
    _lett8(m,-.16,y+.07,.40,.8,GL8,g,12);_lett8(m,.10,y+.06,.42,.8,(.42,.16,.14),g,12);return m
def gdsta():   # a stand with a striped awning and slanting crates
    m=M();w,d=1.90,.95;H=2.15
    for a in(-1,1):b8(m,'enamel',.06,H,.06,a*(w/2-.03),H/2,-d/2+.03,WH7);b8(m,'enamel',.06,H-.30,.06,a*(w/2-.03),(H-.30)/2,d/2-.03,WH7);b8(m,'enamel',.04,.07,d-.10,a*(w/2-.03),.40,0,WH7);b8(m,'enamel',.04,.07,d-.10,a*(w/2-.03),.86,-.10,WH7)
    for z,y in((-d/2+.03,H-.04),(d/2-.03,H-.34)):b8(m,'enamel',w,.06,.05,0,y,z,WH7)
    P=16;yb,yf=H+.03,H-.38;zb,zf=-d/2-.05,d/2+.25
    for i in range(P):
        x0,x1=-w/2-.10+(w+.20)*i/P,-w/2-.10+(w+.20)*(i+1)/P;C=((.95,.94,.90),(.16,.44,.30))[i%2];sheet7(m,'canvas',[[(x,yb+(yf-yb)*v-.03*np.sin(pi*v),zb+(zf-zb)*v) for v in(0,.33,.66,1)] for x in(x0,x1)],C,.004);sheet7(m,'canvas',[[(x,yf,zf),(x,yf-(.10 if e else .15),zf+.012),] for x,e in((x0,1),((x0+x1)/2,0),(x1,1))],C,.004)
    b8(m,'pine',w-.08,.03,d-.50,0,.90,-.22,CD8,r=.004);[b8(m,'enamel',w-.10,.09,.018,0,.10+.10*k,d/2-.03,(WH7,(.16,.44,.30))[k%2],r=.003) for k in range(4)];g=rnd(23)
    def crate(x,y,z,W,D,t,fill):
        o=M();b8(o,'pine',W,.012,D,0,.006,0,CD8b);[b8(o,'pine',W,.05,.012,0,.035+.058*k,s*(D/2-.006),CD8,r=.002) for k in range(2) for s in(-1,1)];[b8(o,'pine',.014,.115,D-.024,s*(W/2-.007),.06,0,CD8b,r=.002) for s in(-1,1)];fill(o,W,D);m.merge(o,(x,y,z),rx=t)
    def balls(r,C,sy=.95):
        def f(o,W,D):
            nx,nz=int((W-.04)/(2*r)),int((D-.04)/(2*r))
            for i in range(nx):
                for j in range(nz):S(o,'enamel',r*g.uniform(.92,1.05),(-W/2+.02+r+i*(W-.04-2*r)/max(1,nx-1),.085+g.uniform(0,.012),-D/2+.02+r+j*(D-.04-2*r)/max(1,nz-1)),tuple(c*g.uniform(.88,1.1) for c in C[(i*3+j)%len(C)]),sy,n=7)
        return f
    def lets(C):return lambda o,W,D:[_lett8(o,-W/2+.09+i*(W-.18)/2,.05,-D/2+.09+j*(D-.18),.72,C[(i+j)%len(C)],g,10) for i in range(3) for j in range(2)]
    def rods(o,W,D):
        for i in range(8):q=M();L(q,'enamel',[(0,0),(.007,.03),(.018,.17),(.020,.21),(0,.225)],C=(.90,.42,.08),n=8);[T(q,'leafm',[(0,.215,0),(.02*np.cos(e),.27,.02*np.sin(e)),(.04*np.cos(e),.31,.04*np.sin(e))],.004,4,GR8) for e in(0,2,4)];o.merge(q,(-W/2+.05+i*(W-.10)/7,.085+.02*(i%2),D/2-.03),rx=-pi/2+.04)
    e=(w-.14)/4
    for i,f in enumerate((balls(.036,[(.80,.12,.06),(.86,.20,.08)]),lets([GL8,(.42,.16,.14)]),rods,balls(.040,[(.62,.70,.20),(.84,.24,.12)]))):crate(-w/2+.07+e*(i+.5),.50,.26,e-.02,.40,.36,f)
    b8(m,'enamel',w-.10,.04,.04,0,.44,.44,WH7);b8(m,'enamel',w-.10,.04,.04,0,.60,.10,WH7)
    for i,f in enumerate((balls(.030,[(.44,.05,.16)]),balls(.034,[(.90,.62,.16),(.92,.70,.20)]))):crate(-.62+.44*i,.915,-.22,.40,.34,.12,f)
    _pump8(m,.30,.915,-.24,.12,(.88,.42,.08),.74);_pump8(m,.55,.915,-.22,.09,(.42,.50,.16),.74)
    b8(m,'steel',.18,.05,.16,.78,.94,-.24,SL8,r=.01);T(m,'steel',[(.78,.96,-.24),(.78,1.10,-.24)],.010,8,SL8);cy(m,'steel',.105,.012,(.78,1.10,-.24),CH7,n=26);cZ(m,'white',.045,.01,.78,1.02,-.165,WH7,n=22) if 0 else None
    b8(m,'black',.40,.26,.018,.35,1.62,-d/2+.08,(.12,.14,.13),r=.004);T(m,'white',[(.24,1.62,-d/2+.091),(.30,1.56,-d/2+.091),(.45,1.70,-d/2+.091)],.006,5,WH7);return m
def gdsee():   # little drawers of seed to take from and give back to
    m=M();w,d,h=.84,.34,1.30;b8(m,'oak',w,h-.22,d,0,.22+(h-.22)/2,0,(.70,.50,.32),r=.006);b8(m,'oak',w+.05,.03,d+.04,0,h+.012,.01,(.62,.42,.26),r=.006);[b8(m,'oak',.05,.24,.05,a*(w/2-.03),.12,b*(d/2-.03),(.62,.42,.26)) for a in(-1,1) for b in(-1,1)]
    C=((.86,.40,.10),(.80,.12,.06),(.30,.52,.14),(.95,.76,.20),(.44,.05,.16),(.62,.44,.70))
    for r in range(8):
        for c in range(5):
            x=-w/2+.09+.165*c;y=.30+.122*r;b8(m,'oak',.155,.112,.016,x,y,d/2+.006,(.78,.58,.38),r=.004);b8(m,'paper',.080,.045,.003,x,y+.022,d/2+.0155,(.97,.95,.88),r=.001);S(m,'enamel',.011,(x,y+.022,d/2+.017),C[(r*2+c*3)%6],1,n=8);S(m,'brass',.009,(x,y-.030,d/2+.022),(.86,.70,.36),n=8)
    o=M();b8(o,'pine',.30,.02,.20,0,.01,0,CD8);[b8(o,'pine',.30,.05,.008,0,.03,s*.096,CD8) for s in(-1,1)];g=rnd(3);[b8(o,'paper',.070,.100,.003,-.11+.022*k,.075,g.uniform(-.02,.02),(.97,.95,.88),r=.001) for k in range(11)];[S(o,'petal',.016,(-.11+.022*10,.085,.006),C[1],1,n=8)];m.merge(o,(-.20,h+.028,.02));_pot8(m,.24,h+.028,0,.06,.11,pl=1);return m
def gdesp():   # a pear tree trained flat on wires
    m=M();g=rnd(37);w=2.2
    for a in(-1,1):b8(m,'pine',.09,1.85,.09,a*w/2,.925,-.03,CD8b,r=.008);b8(m,'pine',.12,.03,.12,a*w/2,1.86,-.03,CD8,r=.006)
    Y=(.55,1.0,1.45);[cX(m,'steel',.0022,w,0,y,-.03,CH7,n=5) for y in(.50,.95,1.40)];T(m,'bark',[(0,0,0),(.01,.6,0),(-.01,1.1,0),(0,1.46,0)],.030,9,(.58,.48,.38),k=2)
    for y in Y:
        for s in(-1,1):
            T(m,'bark',[(0,y-.10,0),(s*.16,y-.01,0),(s*.6,y,0),(s*.98,y+.02,0)],.016,7,(.58,.48,.38),k=3)
            for i in range(9):
                x=s*(.12+.098*i);T(m,'bark',[(x,y,0),(x,y+.07,.01)],.005,5,(.50,.40,.30))
                for k in range(5):lf8(m,(x+.02*(k%3-1),y+.075-.028*k*(i%3!=1 or k<3),.012),k*2.4+i,.45,.105,.066,(.16+.06*g.rand(),.36+.07*g.rand(),.09),.7,'oval',4,.15,ns=3)
                if i%3==1:L(m,'enamel',[(0,0),(.022,.004),(.034,.026),(.030,.048),(.016,.070),(.010,.082),(0,.085)],(x+.02,y-.105,.035),(.74,.72,.24) if i%2 else (.80,.62,.24),n=14,sm=2);T(m,'bark',[(x,y,.02),(x+.02,y-.022,.035)],.0022,4,(.4,.3,.2))
    return m
# --- the park
def _spr8(m,h=.34,r=.075):   # a big coil on a plate
    cy(m,'steel',.17,.012,(0,0,0),SL8,n=24);T(m,'enamel',[(r*np.cos(t),.02+h*t/(2*pi*5),r*np.sin(t)) for t in np.linspace(0,2*pi*5,90)],.013,7,DK7);cy(m,'steel',.10,.014,(0,h+.02,0),SL8,n=20)
def pkspr(k=0):   # a ladybug, a fish, on a spring
    m=M();_spr8(m);C=(RED8,BLU8)[k];y=.37
    if k==0:Q=[(.42*np.cos(t)*(1 if np.cos(t)<0 else 1.05),y+.30*max(-.12,np.sin(t))+.05) for t in np.linspace(0,2*pi,41)[:-1]]
    else:Q=[(.36,y+.20),(.28,y+.32),(.10,y+.40),(-.12,y+.36),(-.28,y+.24),(-.46,y+.38),(-.44,y+.18),(-.46,y+.0),(-.28,y+.10),(-.12,y+.0),(.12,y-.01),(.30,y+.08)];Q=[tuple(p) for p in curve([(a,b,0) for a,b in Q+Q[:1]],4)[:-1,:2]]
    for s in(-1,1):fan7(m,'plas',np.array(Q),s*.115,.028,C)
    if k==0:
        for s in(-1,1):
            for x,yy,r in((-.20,.20,.045),(-.05,.25,.050),(.10,.18,.042),(-.10,.11,.040)):cZ(m,'plas',r,.006,x,y+yy-.02,s*.115+(.030 if s>0 else -.002),DK7,n=18)
            cZ(m,'plas',.105,.008,.37,y+.14,s*.115+(.029 if s>0 else -.001),DK7,n=22);cZ(m,'white',.024,.004,.40,y+.17,s*.115+(.0345 if s>0 else -.005),WH7,n=14)
    else:
        for s in(-1,1):cZ(m,'white',.042,.006,.20,y+.24,s*.115+(.030 if s>0 else -.002),WH7,n=18);cZ(m,'black',.020,.004,.21,y+.24,s*.115+(.0345 if s>0 else -.005),DK7,n=14);[b8(m,'plas',.022,.20,.006,-.02-.10*j,y+.20,s*.115+(.031 if s>0 else -.003),YEL8,r=.003) for j in range(3)]
    b8(m,'plas',.34,.035,.26,-.06,y+.21 if k else y+.26,.014,YEL8 if k==0 else (.95,.46,.12),r=.014);cZ(m,'steel',.013,.40,.17,y+(.36 if k==0 else .40),.014,CH7);[cZ(m,'rubber',.018,.10,.17,y+(.36 if k==0 else .40),.014+s*.16,DK7,n=12) for s in(-1,1)];cZ(m,'steel',.013,.42,.06,y+.03,.014,CH7);b8(m,'steel',.20,.05,.20,0,y+.02,.014,SL8);return m
def pksaw():   # a seesaw with four seats, tires let into the ground under the ends
    m=M();L_=3.0;T(m,'enamel',[(0,.0,-.24),(0,.50,-.02),(0,.50,.02),(0,.0,.24)],.034,10,SL8,k=2);cZ(m,'steel',.045,.22,0,.52,0,CH7,n=18);o=M();b8(o,'enamel',L_,.075,.075,0,0,0,GRN8,r=.016)
    for s in(-1,1):
        for x in(1.38,.92):b8(o,'plas',.26,.035,.25,s*x,.055,0,YEL8,r=.014);T(o,'steel',[(s*(x-.19),.04,-.13),(s*(x-.19),.27,-.13),(s*(x-.19),.27,.13),(s*(x-.19),.04,.13)],.012,8,CH7,k=3);[cX(o,'steel',.011,.02,0,0,0,CH7)] if 0 else None
        ring(m,'rubber',.16,.055,(s*1.40,.03,0),DK7,n=26,rx=pi/2)
    m.merge(o,(0,.57,0),rz=.255);return m
def pkmgr():   # a turning platform with rails to hold
    m=M();R=1.05;cy(m,'steel',.16,.10,(0,0,0),SL8,n=22);cy(m,'enamel',R,.05,(0,.12,0),RED8,n=56);cy(m,'chkpl' if 0 else 'steel',R-.05,.006,(0,.171,0),(.62,.64,.66),n=56);ring(m,'enamel',R,.026,(0,.145,0),YEL8,n=60)
    cy(m,'enamel',.05,.72,(0,.17,0),YEL8,n=20);S(m,'enamel',.065,(0,.90,0),RED8,n=16)
    for i in range(6):a=i*pi/3;c,s=np.cos(a),np.sin(a);T(m,'enamel',[(c*.05,.80,s*.05),(c*.45,.84,s*.45),(c*.86,.80,s*.86),(c*.93,.55,s*.93),(c*.93,.17,s*.93)],.018,9,(YEL8,BLU8)[i%2],k=4);T(m,'enamel',[(c*.05,.48,s*.05),(c*.93,.48,s*.93)],.013,8,(YEL8,BLU8)[i%2])
    for i in range(3):a=i*2*pi/3+pi/6;o=M();b8(o,'steel',.70,.0025,.05,.55,0,0,(.50,.52,.54),r=.001);m.merge(o,(0,.178,0),a)
    return m
def pkply():   # two towers with roofs, a bridge, a slide, a net and a pole
    m=M();PO=.09;Hf=1.25;W=1.15;pc=(.34,.42,.30)
    def tower(x,C,ht=2.75):
        for a in(-1,1):
            for b in(-1,1):b8(m,'pine',PO,ht,PO,x+a*(W/2-PO/2),ht/2,b*(W/2-PO/2),CD8b,r=.010)
        for i in range(8):b8(m,'pine',W,.035,W/8-.006,x,Hf-.018,-W/2+W/8*(i+.5),CD8,r=.004)
        for s in(-1,1):b8(m,'pine',W-.18,.12,.04,x,Hf-.10,s*(W/2-.03),CD8b)
        ya,yt=ht-.02,ht+.62;e=W/2+.16
        for i in range(4):
            q=M();Q=np.array([(-e,0),(e,0),(0,np.hypot(e,yt-ya))]);upr(q,'enamel',Q,0,.024,C,.003);t=np.arctan2(e,yt-ya);r=M();r.merge(q,(0,0,0),rx=-t);m.merge(r,(x+e*np.sin(i*pi/2),ya,e*np.cos(i*pi/2)),i*pi/2)
        S(m,'enamel',.05,(x,yt+.02,0),YEL8,n=12)
    def guard(x,z,al,w):   # upright bars, close together
        g=lambda u,y,ww,h,t,mat,C:b8(m,mat,ww if al else t,h,t if al else ww,x+(u if al else 0),y,z+(0 if al else u),C,r=.006)
        g(0,Hf+.82,w,.05,.05,'pine',CD8b);g(0,Hf+.09,w,.05,.05,'pine',CD8b);n=int(w/.105)
        for i in range(n):g(-w/2+w*(i+.5)/n,Hf+.455,.03,.70,.03,'pine',CD8)
    xa,xb=-1.55,1.55;tower(xa,(.20,.46,.32));tower(xb,(.76,.30,.16));wi=W-.18
    guard(xa,-W/2+.045,1,wi);guard(xb,-W/2+.045,1,wi);guard(xb+W/2-.045,0,0,wi)
    # bridge of planks with chains, side nets
    n=13
    for i in range(n):t=(i+.5)/n;x=xa+W/2+(xb-xa-W)*t;b8(m,'pine',(xb-xa-W)/n-.012,.035,.80,x,Hf-.02-.10*np.sin(pi*t),0,CD8 if i%2 else CD8b,r=.004)
    for s in(-1,1):
        P=[(xa+W/2+(xb-xa-W)*t,Hf+.80-.14*np.sin(pi*t),s*.42) for t in np.linspace(0,1,9)];T(m,'jute',P,.016,7,(.84,.74,.54))
        for i in range(17):t=(i+.5)/17;x=xa+W/2+(xb-xa-W)*t;T(m,'jute',[(x,Hf-.02-.10*np.sin(pi*t),s*.40),(x,Hf+.80-.14*np.sin(pi*t),s*.42)],.007,5,(.84,.74,.54))
    # slide in front of the left tower: a bright trough with raised edges
    n=22;t=np.linspace(0,1,n);zz=W/2-.02+2.35*t;yy=Hf*(1-t)**1.0;yy=np.where(t<.08,Hf,np.where(t>.86,.20,Hf-(Hf-.20)*((t-.08)/.78)));yy=np.convolve(np.pad(yy,2,mode='edge'),np.ones(5)/5,'valid');pr=[(-.29,.20),(-.27,.21),(-.25,.05),(-.18,0),(.18,0),(.25,.05),(.27,.21),(.29,.20)]
    sheet7(m,'plas',[[(xa+a,yy[i]+b,zz[i]) for i in range(n)] for a,b in pr],YEL8,.022);[T(m,'steel',[(xa+s*.2,0,z),(xa+s*.2,float(np.interp(z,zz,yy)),z)],.02,8,SL8) for s in(-1,1) for z in(1.75,)];b8(m,'pine',.06,.80,.06,xa-.32,Hf+.42,W/2-.05,CD8b);b8(m,'pine',.06,.80,.06,xa+.32,Hf+.42,W/2-.05,CD8b);cX(m,'steel',.018,.62,xa,Hf+.84,W/2-.05,CH7)
    # ladder on the left side, rope net in front of the right tower, a pole
    for i in range(5):cZ(m,'steel',.018,.70,xa-W/2-.02-.055*(4-i),.24*(i+1)-.02,0,CH7,n=10)
    for s in(-1,1):T(m,'steel',[(xa-W/2-.32,0,s*.35),(xa-W/2-.02,Hf,s*.35),(xa-W/2-.02,Hf+.80,s*.35)],.020,8,CH7)
    zt,zb=W/2-.02,W/2+.95
    for i in range(6):x=xb-.45+.18*i;T(m,'jute',[(x,Hf,zt),(x,.02,zb)],.013,6,(.20,.34,.56))
    for j in range(1,6):q=j/6;T(m,'jute',[(xb-.45,Hf*(1-q),zt+(zb-zt)*q),(xb+.45,Hf*(1-q),zt+(zb-zt)*q)],.013,6,(.20,.34,.56))
    b8(m,'pine',1.0,.08,.08,xb,.03,zb,CD8b);return m
def pkpyr():   # ropes from a mast: a pyramid to climb
    m=M();H=2.9;R=1.75;cy(m,'steel',.055,H,(0,0,0),SL8,.045,n=18);S(m,'enamel',.09,(0,H+.03,0),RED8,n=16);n=8;C=(.72,.14,.12);an=[2*pi*i/n for i in range(n)];P=lambda a,q:(R*(1-q)*np.cos(a)+.05*q*np.cos(a),H*q-.10*np.sin(pi*q)+.05,R*(1-q)*np.sin(a)+.05*q*np.sin(a))
    for a in an:T(m,'jute',[P(a,q) for q in(0,.25,.5,.75,.98)],.013,5,C);cy(m,'conc',.10,.05,(R*np.cos(a),0,R*np.sin(a)),(.8,.8,.78),n=14)
    for q in(.11,.23,.35,.47,.59,.71,.83):
        for i in range(n):a,b=an[i],an[(i+1)%n];p0,p1=np.array(P(a,q)),np.array(P(b,q));mid=(p0+p1)/2-np.array((0,.03*(1-q),0));T(m,'jute',[tuple(p0),tuple(mid),tuple(p1)],.010,4,C);S(m,'plas',.024,tuple(p0),DK7,n=5);(q<.6) and T(m,'jute',[tuple(mid),P((a+(b if b>a else b+2*pi))/2,q+.12) if 0 else tuple((np.array(P(a,q+.12))+np.array(P(b,q+.12)))/2-np.array((0,.03*(.88-q),0)))],.009,3,C)
    return m
def pkspl():   # a round splash pad: jets from the floor, a ring to run through
    m=M();R=1.9;cy(m,'conc',R,.035,(0,0,0),(.70,.80,.84),n=40);cy(m,'conc',R*.62,.004,(0,.035,0),(.40,.64,.74),n=34);cy(m,'conc',R*.30,.004,(0,.0385,0),(.86,.88,.86),n=36);cy(m,'water',R*.94,.002,(0,.0435,0),(.72,.86,.92),n=34)
    for i in range(6):
        a=i*pi/3+.3;x,z=1.2*np.cos(a),1.2*np.sin(a);cy(m,'steel',.055,.010,(x,.044,z),CH7,n=16);h=.95 if i%2 else .60
        for k in range(5):b=k*1.26;T(m,'clear',[(x,.05,z),(x+.035*np.cos(b),h*.8,z+.035*np.sin(b)),(x+.09*np.cos(b),h,z+.09*np.sin(b)),(x+.15*np.cos(b),h*.72,z+.15*np.sin(b))],.0060,3,(.90,.96,1),k=2)
        cy(m,'white',.13,.002,(x,.047,z),(.96,.98,1),n=14)
    T(m,'enamel',[(1.0*np.cos(t),.04+1.95*np.sin(t)**.9 if np.sin(t)>0 else .04,-.2) for t in np.linspace(.0,pi,22)],.05,9,YEL8)
    for i in range(11):t=.55+2.04*i/10;x,y=1.0*np.cos(t),.04+1.95*np.sin(t)**.9;[T(m,'clear',[(x,y-.04,-.2),(x*.93,y-.35,-.2+e*.10),(x*.90,.06,-.2+e*.28)],.0045,3,(.90,.96,1)) for e in(-1,0,1)]
    return m
def pkfnt():   # drinking fountain at two heights, and a bowl for dogs
    m=M();C=GRN8;b8(m,'enamel',.24,.92,.22,0,.46,-.05,C,r=.05);b8(m,'enamel',.20,.70,.20,.36,.35,-.05,C,r=.05);b8(m,'enamel',.30,.08,.14,.20,.60,-.05,C,r=.03)
    for x,h in((0,.92),(.36,.70)):_basin7(m,'steel',CH7,.165,.150,x,.03,h+.03,.07,e=2.3,rim=.03);cy(m,'steel',.165,.03,(x,h-.0,.03),CH7,.17,n=30) if 0 else None;T(m,'steel',[(x-.09,h+.03,-.04),(x-.09,h+.075,-.04),(x-.075,h+.085,-.02)],.009,7,CH7,k=2);T(m,'clear',[(x-.072,h+.09,-.018),(x-.03,h+.135,.02),(x+.02,h+.03,.045)],.0045,5,(.9,.96,1),k=3);cZ(m,'steel',.020,.012,x,h-.07,.062,CH7,n=16)
    L(m,'steel',[(0,.03),(.10,.03),(.125,.075),(.130,.075),(.110,.02),(.12,0),(0,0)],(0,0,.24),CH7,n=30);cy(m,'water',.11,.002,(0,.058,.24),(.6,.72,.76),n=22);return m
def pkmap():   # a little roofed board with a drawn map of paths and pond
    m=M();w=1.30
    for a in(-1,1):b8(m,'pine',.10,2.05,.10,a*w/2,1.025,0,CD8b,r=.010)
    b8(m,'pine',w-.10,.86,.03,0,1.35,0,CD8,r=.004);b8(m,'paper',w-.24,.72,.006,0,1.35,.019,(.86,.90,.72),r=.002);z=.0235
    fan7(m,'paper',np.array([(.12+.17*np.cos(t)*(1+.2*np.sin(2*t)),1.30+.11*np.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]]),z,.002,(.36,.62,.76))
    T(m,'paper',[(-.50,1.06,z),(-.36,1.22,z),(-.18,1.20,z),(-.06,1.42,z),(.14,1.50,z),(.40,1.44,z),(.48,1.24,z)],.008,5,(.80,.62,.40),k=4);T(m,'paper',[(-.18,1.20,z),(.02,1.10,z),(.26,1.12,z),(.48,1.24,z)],.006,5,(.80,.62,.40),k=3)
    for x,y in((-.42,1.52),(-.34,1.60),(-.28,1.50),(-.46,1.62),(.44,1.60),(.36,1.62),(-.44,1.36),(.40,1.10),(-.02,1.62)):cZ(m,'paper',.026,.002,x,y,z,(.24,.48,.24),n=10)
    [b8(m,'paper',.07,.05,.002,x,y,z,C) for x,y,C in((-.20,1.36,(.72,.30,.20)),(.30,1.55,(.92,.70,.24)))];cZ(m,'enamel',.013,.004,-.50,1.06,z,RED8,n=12)
    for s in(-1,1):o=M();b8(o,'pine',w+.36,.03,.34,0,0,s*.155,(.50,.40,.30),r=.004);m.merge(o,(0,2.17,0),rx=s*.42)
    b8(m,'pine',.08,.10,.32,-w/2,2.06,0,CD8b);b8(m,'pine',.08,.10,.32,w/2,2.06,0,CD8b);return m
def pkbin():   # two bins side by side under small roofs
    m=M()
    for x,C in((-.34,(.24,.36,.28)),(.34,(.16,.36,.60))):
        for i in range(20):a=2*pi*i/20;b8(m,'enamel',.045,.80,.012,x+.255*np.cos(a),.46,.255*np.sin(a),C,r=.003) if i%5==0 else T(m,'enamel',[(x+.255*np.cos(a),.06,.255*np.sin(a)),(x+.255*np.cos(a),.84,.255*np.sin(a))],.011,6,C)
        [ring(m,'enamel',.255,.014,(x,y,0),C,n=36) for y in(.07,.45,.85)];cy(m,'plas',.225,.70,(x,.07,0),DK7,.235,n=26);T(m,'enamel',[(x-.25,.85,0),(x-.25,1.06,0)],.012,7,C);T(m,'enamel',[(x+.25,.85,0),(x+.25,1.06,0)],.012,7,C);L(m,'enamel',[(0,1.20),(.12,1.17),(.24,1.10),(.285,1.05),(.28,1.04),(0,1.10)],(x,0,0),C,n=32)
    return m
def pkrck():   # a wave of steel pipe with a bicycle leaning in it
    m=M();P=[(-.95,0,0)]
    for i in range(3):x=-.95+.64*i;P+=[(x,.70,0),(x+.08,.84,0),(x+.24,.84,0),(x+.32,.70,0),(x+.32,.28,0),(x+.40,.14,0),(x+.56,.14,0),(x+.64,.28,0)]
    P=P[:-4]+[(-.95+.64*2+.32,0,0)];T(m,'steel',P,.027,12,CH7,k=5);[cy(m,'steel',.06,.008,(x,0,0),SL8,n=16) for x in(-.95,.65)];return m
def pkdog():   # hoop, weaving poles and a small ramp for dogs
    m=M();ring(m,'plas',.30,.045,(-1.15,.72,0),RED8,n=34,rx=pi/2,q=9);[b8(m,'pine',.05,1.20,.05,-1.15+s*.44,.60,0,WH7) for s in(-1,1)];b8(m,'pine',.93,.05,.05,-1.15,1.20,0,WH7);[b8(m,'pine',.06,.05,.62,-1.15+s*.44,.025,0,WH7) for s in(-1,1)];[T(m,'jute',[(-1.15+s*.42,1.0,0),(-1.15+s*.24,.90,0)],.007,5,(.85,.75,.55)) for s in(-1,1)]
    b8(m,'enamel',1.9,.012,.06,.55,.006,.55,SL8)
    for i in range(6):x=-.32+.35*i;[cY(m,'plas',.017,.17,x,.01+.17*k,.55,(WH7,BLU8)[k%2],n=10) for k in range(6)]
    for s in(-1,1):o=M();b8(o,'pine',1.05,.035,.42,s*.50,0,0,YEL8 if s>0 else BLU8,r=.004);[b8(o,'pine',.02,.014,.42,s*(.18+.16*k),.022,0,WH7) for k in range(6)];m.merge(o,(.60,.58,-.45),rz=-s*.58)
    b8(m,'pine',.06,.50,.40,.60,.26,-.45,WH7,r=.004);return m
def pkchs():   # a stone table with a board let into it, four stools
    m=M();L(m,'conc',[(0,0),(.30,0),(.28,.05),(.13,.10),(.11,.62),(.20,.68),(0,.68)],C=(.86,.85,.82),n=30);b8(m,'conc',.95,.07,.95,0,.715,0,(.88,.87,.84),r=.02)
    for i in range(8):
        for j in range(8):b8(m,'stonef',.068,.004,.068,-.245+.07*i,.752,-.245+.07*j,((.92,.90,.84),(.20,.21,.22))[(i+j)%2],r=.0008)
    for a in range(4):L(m,'conc',[(0,0),(.17,0),(.13,.06),(.13,.36),(.185,.41),(.185,.45),(.175,.46),(0,.46)],(.80*np.sin(a*pi/2),0,.80*np.cos(a*pi/2)),(.84,.83,.80),n=26)
    pw=[(0,0),(.021,0),(.022,.008),(.012,.018),(.009,.036),(.013,.040),(.006,.043),(.013,.052),(.010,.062),(0,.066)];kg=[(0,0),(.025,0),(.026,.010),(.014,.022),(.011,.060),(.018,.066),(.012,.070),(.017,.092),(.006,.096),(.005,.110),(0,.112)]
    for i,(x,z,c,k) in enumerate(((0,6,0,0),(1,6,0,0),(2,6,0,0),(4,4,0,0),(5,6,0,0),(6,6,0,0),(7,6,0,0),(4,7,0,1),(3,7,0,1),(5,5,0,0),(0,1,1,0),(1,1,1,0),(2,2,1,0),(4,3,1,0),(5,1,1,0),(6,1,1,0),(7,1,1,0),(4,0,1,1),(3,0,1,1),(2,0,1,0))):L(m,'gloss',kg if k else pw,(-.245+.07*x,.754,-.245+.07*z),((.94,.90,.80),(.14,.11,.10))[c],n=14)
    return m
def pkduk():   # a pair of ducks and five ducklings, for the edge of the pond
    m=M()
    def duck(x,z,k,ry,hd,bd,bl,ringc=None):
        o=M();S(o,'matte',.12,(0,.125,0),bd,.78,n=12,sx=1.55);S(o,'matte',.075,(.11,.155,0),(bl if ringc else bd),1.0,n=9)
        lf8(o,(-.13,.15,0),pi,.45,.12,.09,tuple(c*.8 for c in bd),-.3,'oval',4,.2,ns=4,mat='matte')
        for s in(-1,1):q=M();S(q,'matte',.095,(0,0,0),tuple(c*.86 for c in bd),.55,n=9,sx=1.35);o.merge(q,(-.03,.155,s*.055),rx=s*.55);T(o,'enamel',[(.01,.05,s*.045),(.015,.012,s*.045)],.008,6,(.90,.48,.10));b8(o,'enamel',.075,.008,.050,.035,.005,s*.047,(.90,.48,.10),r=.003)
        T(o,'matte',[(.12,.17,0),(.155,.25,0),(.165,.30,0)],.036,7,ringc or hd,k=2);T(o,'matte',[(.155,.262,0),(.163,.29,0)],.037,7,hd);S(o,'matte',.052,(.178,.325,0),hd,.92,n=10,sx=1.12)
        b8(o,'enamel',.072,.016,.040,.245,.312,0,(.88,.62,.14),r=.007);[S(o,'black',.0075,(.200,.340,s*.041),DK7,n=8) for s in(-1,1)];m.merge(o,(x,0,z),ry,k)
    duck(-.10,-.12,1.0,-.2,(.05,.26,.16),(.66,.63,.58),(.34,.20,.13),(.94,.93,.90));duck(-.12,.24,.94,.15,(.52,.40,.27),(.56,.43,.30),(.56,.43,.30))
    for i in range(5):a=.30+.15*i;S_=.40;duck(.30+.17*i,.20-.07*i+.05*(i%2),S_,.25+.1*(i%3),(.90,.76,.28),(.86,.72,.30),(.86,.72,.30))
    return m
def pkben():   # curved slats on cast sides
    m=M();w=1.75;C=(.18,.24,.20)
    pr=[(.23,.40),(.20,.435),(.10,.425),(0,.415),(-.10,.42),(-.17,.45),(-.205,.52),(-.225,.60),(-.245,.68),(-.265,.76),(-.29,.83)]
    for i,(z,y) in enumerate(pr):a=np.arctan2(pr[min(i+1,10)][1]-pr[max(i-1,0)][1],pr[max(i-1,0)][0]-pr[min(i+1,10)][0]);o=M();b8(o,'oak',w,.024,.068,0,0,0,(.66,.42,.25) if i%2 else (.70,.46,.28),r=.008);m.merge(o,(0,y,z),rx=a if 0 else -(-a))
    for s in(-1,0,1):
        x=s*(w/2-.13);limb7=[(x,.0,.24),(x,.20,.20),(x,.39,.20)];T(m,'enamel',limb7,.020,8,C,k=2);T(m,'enamel',[(x,0,-.30),(x,.20,-.20),(x,.39,-.15),(x,.60,-.25),(x,.83,-.315)],.020,8,C,k=3);T(m,'enamel',[(x,.39,.20),(x,.395,0),(x,.40,-.15)],.016,8,C,k=2);T(m,'enamel',[(x,.20,.20),(x,.27,0),(x,.20,-.20)],.012,7,C,k=2)
        if s:T(m,'enamel',[(x,.39,.21),(x,.58,.24),(x,.645,.16),(x,.63,-.05),(x,.62,-.24)],.016,8,C,k=4);ring(m,'enamel',.055,.009,(x,.53,.10),C,n=18,rx=0) if 0 else None
    return m
_p='park playground public yard';_q='community garden vegetables grow yard'
add12('Park','Play',[('pk_ply','Climbing towers with a bridge and slide','playground net ladder '+_p,pkply),('pk_pyr','Rope climbing pyramid','net mast '+_p,pkpyr),('pk_mgr','Merry-go-round','spinner carousel '+_p,pkmgr),('pk_saw','Seesaw with four seats','teeter totter '+_p,pksaw),('pk_sp1','Ladybug on a spring','rider rocker '+_p,pkspr),('pk_sp2','Fish on a spring','rider rocker '+_p,lambda:pkspr(1)),('pk_spl','Splash pad','water jets sprinkler summer '+_p,pkspl)])
add12('Park','Garden',[('pk_ben','Park bench with curved slats','seat iron '+_p,pkben),('pk_fnt','Drinking fountain with a dog bowl','water bubbler '+_p,pkfnt),('pk_map','Map board with a small roof','sign notice trail '+_p,pkmap),('pk_bin','Litter and recycling bins','trash garbage can '+_p,pkbin),('pk_rck','Bike rack like a wave','bicycle stand '+_p,pkrck),('pk_dog','Agility course for dogs','hoop ramp weave poles '+_p,pkdog),('pk_chs','Stone chess table with stools','game board checkers '+_p,pkchs),('pk_duk','Ducks and ducklings','birds pond '+_p,pkduk)])
add12('Community garden','Garden',[('gd_rot','Bed of carrots, onions and beets','raised root '+_q,gdroot),('gd_sal','Bed of lettuce, cabbage and kale','raised salad '+_q,gdsal),('gd_tom','Bed of tomatoes, basil and marigolds','raised cages '+_q,gdtom),('gd_sis','Corn, beans and squash together','raised bed three '+_q,gdsis),('gd_pum','Pumpkin patch','squash vines fall '+_q,gdpum),('gd_hrb','Herb spiral of stones','chives lavender rosemary mint sage '+_q,gdherb),('gd_str','Strawberry tower','planter berries tiers '+_q,gdstr),('gd_hib','Raised bed at table height','wheelchair accessible standing '+_q,gdhib),('gd_tee','Bean tent on poles','runner beans hideout '+_q,gdtee),('gd_cld','Cold frame with a glass lid','seedlings mini greenhouse '+_q,gdcld),('gd_esp','Pear tree trained flat on wires','espalier fruit '+_q,gdesp),('gd_cmp','Three-bay compost bin','soil scraps leaves '+_q,gdcmp),('gd_scw','Scarecrow','straw hat '+_q,gdscw),('gd_hot','Insect hotel','bees bugs pollinators '+_q,gdhot),('gd_pmp','Iron hand pump with a bucket','water well '+_q,gdpmp),('gd_crt','Harvest cart','wagon produce '+_q,gdcrt),('gd_sta','Farm stand with an awning','market produce crates '+_q,gdsta)])
add12('Community garden','Tools',[('gd_pot','Potting bench','pots soil trowel '+_q,gdpot),('gd_tls','Rack of long garden tools','spade fork rake hoe broom '+_q,gdtls)])
add12('Community garden','Storage',[('gd_see','Seed library with little drawers','cabinet packets '+_q,gdsee)])
KM68={};KIT2+=KIT12[K68:]
