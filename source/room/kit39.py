"""Made for the house of shipping containers, 2012 (runs in kit2's namespace, after kit38): things put together from pallets, steel drums, crates, pipe, tires, bicycle wheels, jars and old boards. All our own; no letters and no makers' marks."""
PN9=(.66,.46,.28);PD9=(.44,.29,.17);BK9=(.06,.06,.065);ST9=(.62,.63,.64);ZN9=(.70,.72,.73);RU9=(.055,.055,.06);RB9=(.44,.24,.14);CU9=(.72,.40,.25);WH9=(.92,.91,.87);DN9=(.24,.35,.52)
OR9=(.80,.29,.12);TQ9=(.10,.44,.47);YL9=(.86,.62,.14);BL9=(.19,.33,.55);GR9=(.42,.55,.24);RD9=(.62,.16,.12);PAL9=[TQ9,(.80,.76,.66),PD9,OR9,(.42,.32,.24),YL9,PN9,BL9,(.86,.84,.77),(.50,.56,.42),RD9]
DR9=['#c8472a','#1f7f86','#e0a52c','#3a5f94','#6f8f48','#ece9e0','#3a3d40','#d98aa0'];FB9=['#7d8791','#2f4a6d','#c8673a','#e2d9c6','#4d6a5c','#3a3d42','#c99a3a'];WD9=['#ffffff','#c9a583','#7d6655','#dfe3e0','#8fb3b5','#5a5552']
bx9=bx4;b9=fb6
def cy9(m,mat,r,h,c,C=(1,1,1),r2=None,n=28,**k):   # a round bar by its middle, whichever way it is turned
    o=M();cy(o,mat,r,h,(0,-h/2,0),C,r2,n);return m.merge(o,c,**k)
def wd9(f,tint=False):   # every board gets pale wood grain that takes its color well; where the paint can be changed, small parts keep their own color
    def g(*a):
        m=f(*a)
        if tint and 'gloss' in m.p:
            l=m.p.pop('gloss');own=[np.asarray(p[3],float).min()<.97 for p in l];m.p['gloss']=[p for p,o in zip(l,own) if not o]
            for p,o in zip(l,own):o and m.p.setdefault('enamel',[]).append((p[0],p[1],p[2],np.asarray(p[3],float)**1.35,p[4]))
        if 'pine' in m.p:m.p.setdefault('grainw',[]).extend((P,F,U,np.clip(np.asarray(C,float)/.80,0,1)**1.2,N) for P,F,U,C,N in m.p.pop('pine'))
        return m
    return g
def slats9(m,w,d,y,n,C=PN9,t=.022,gap=.016,k=1,x=0,z=0,mat='pine'):   # boards side by side; k=1 they run along x; y is the under side
    W=(d if k else w)/n;[b9(m,mat,w if k else W-gap,t,W-gap if k else d,x+(0 if k else -w/2+W*(i+.5)),y,z+(-d/2+W*(i+.5) if k else 0),tuple(c*(1+.10*np.sin(i*2.7+w*9)) for c in C)) for i in range(n)]
def pal9(m,w,d,y,C=PN9,x=0,z=0,n=7):   # a shipping pallet, 14 cm high
    slats9(m,w,d,y+.120,n,C,x=x,z=z);[b9(m,'pine',w-.01,.018,.095,x,y,z+q*(d/2-.0475),C) for q in(-1,0,1)];[b9(m,'pine',.12,.084,.095,x+a*(w/2-.062),y+.018,z+q*(d/2-.0475),tuple(c*.88 for c in C)) for a in(-1,0,1) for q in(-1,0,1)];[b9(m,'pine',.095,.018,d-.01,x+a*(w/2-.0475),y+.102,z,C) for a in(-1,0,1)]
def cst9(m,x,z,r=.045,y=0):   # a caster
    cy9(m,'rubber',r,.026,(x,y+r,z),RU9,rz=pi/2,n=18);[b9(m,'steel',.004,r*1.5,.034,x+s*.017,y+r*.75,z,ST9) for s in(-1,1)];b9(m,'steel',.06,.006,.06,x,y+r*2.22,z,ST9)
def pipe9(m,p,r=.013,mat='black',C=BK9,e=1):   # straight pipe with a fat fitting at every corner and end
    for a,b in zip(p[:-1],p[1:]):T(m,mat,[a,tuple((np.array(a)+b)/2),b],r,9,C)
    for q in p if e else p[1:-1]:S(m,mat,r*1.55,q,C,n=9)
def flg9(m,x,y,z,ax='y',r=.036,C=BK9,mat='black'):cy9(m,mat,r,.008,(x,y,z),C,n=18,**({} if ax=='y' else dict(rx=pi/2) if ax=='z' else dict(rz=pi/2)))
def drum9(m,h=.86,R=.285,y=0,x=0,z=0,mat='gloss',lid=True):   # a steel drum with its two rolled hoops
    p=[(0,0),(R-.01,0),(R+.004,.008),(R,.022)]
    for q in(.33,.66):p+=[(R,h*q-.022),(R+.012,h*q),(R,h*q+.022)]
    p+=[(R,h-.022),(R+.006,h-.006),(R-.006,h)]+([(R-.014,h-.014),(0,h-.014)] if lid else [(R-.012,h-.02),(R-.012,.02),(0,.02)]);L(m,mat,p,(x,y,z),n=40)
def tire9(m,y=0,R=.31,w=.19,r=.175,x=0,z=0,C=RU9,ax=0,mt='rubber'):   # a car tire lying flat, with a tread
    o=M();L(o,mt,[(r,.03),(r+.02,.004),(r+.065,-.004),(R-.03,.006),(R-.006,.030),(R,.052),(R,w-.052),(R-.006,w-.030),(R-.03,w-.006),(r+.065,w+.004),(r+.02,w-.004),(r,w-.03),(r+.012,w-.05),(r+.012,.05),(r,.03)],(0,0,0),C,n=40)
    for i in range(30):
        a=i*2*pi/30
        for k,(yy,s) in enumerate(((w*.32,.4),(w*.68,-.4))):q=M();pbx(q,mt,.044,.052,.008,(0,0,0),tuple(c*(1.5 if mt=='rubber' else .9) for c in C));o.merge(q,((R+.0015)*np.sin(a+k*.1),yy,(R+.0015)*np.cos(a+k*.1)),ry=a+k*.1)
    m.merge(o,(x,y,z)) if not ax else m.merge(o,(x,y,z),rx=pi/2)
def crate9(m,w,h,d,x=0,y=0,z=0,C=PN9,n=3,back=True):   # an open wooden crate lying on its side, open to the front
    t=.012;H=h/n;g=.012
    for s in(-1,1):[b9(m,'pine',w-2*t,t,(d/n)-g,x,y+(h-t if s>0 else 0),z-d/2+d/n*(i+.5),C) for i in range(n)];[b9(m,'pine',t,H-g,d,x+s*(w/2-t/2),y+H*i+g/2,z,tuple(c*.93 for c in C)) for i in range(n)]
    back and [b9(m,'pine',w-.002,H-g,t,x,y+H*i+g/2,z-d/2+t/2,tuple(c*.86 for c in C)) for i in range(n)];[b9(m,'pine',.024,h-2*t,.024,x+a*(w/2-t-.012),y+t,z+q*(d/2-.014),tuple(c*.8 for c in C)) for a in(-1,1) for q in(-1,)]
def wheel9(m,R=.31,C=BK9,sp=28,tire=True):   # a bicycle wheel standing in the xy plane
    ring(m,'steel',R-.022,.0085,(0,0,0),ST9,n=44,q=6,rx=pi/2);tire and ring(m,'rubber',R,.0165,(0,0,0),C,n=44,q=8,rx=pi/2);cy9(m,'steel',.022,.062,(0,0,0),ST9,rx=pi/2,n=14);cy9(m,'steel',.007,.11,(0,0,0),ST9,rx=pi/2,n=8)
    for i in range(sp):a=i*2*pi/sp;b=a+(.62 if (i//2)%2 else -.62);z=.024*(1 if i%2 else -1);T(m,'steel',[(.020*np.cos(b),.020*np.sin(b),z),((R-.026)*np.cos(a)*.5+.01*np.cos(b),(R-.026)*np.sin(a)*.5+.01*np.sin(b),z*.5),((R-.026)*np.cos(a),(R-.026)*np.sin(a),0)],.0013,3,ZN9)
def bul9(m,x,y,z,r=.028,s=1.25):S(m,'glow',r,(x,y,z),(1,.80,.50),sy=s,n=12)
def cdrod(m,x,y0,y1,z=0,C=BK9,r=.0035):T(m,'cord',[(x,y0,z),(x,(y0+y1)/2,z),(x,y1,z)],r,6,C)
def corr9(m,mat,w,h,x,y,z,C=(1,1,1),n=None,a=.012,ax='y'):   # a sheet of corrugated steel facing +z; y is the foot
    n=n or max(3,round(w/.075));k=n*4;X=np.linspace(-w/2,w/2,k+1);Z=a*np.array([(-1,1,1,-1)[i%4] for i in range(k+1)])*.5;V=np.concatenate([np.c_[x+X,np.full(k+1,y+q),z+Z] for q in(0,h)]);j=np.arange(k);F=np.concatenate([np.c_[j,j+1,j+k+2],np.c_[j,j+k+2,j+k+1]]);V2=V[F].reshape(-1,3);nn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);m.add(mat,V2,np.arange(len(V2)).reshape(-1,3),V2[:,:2],C,np.repeat(nn,3,0))
def cbed9(m,w,l,y,C=(1,1,1)):   # mattress, folded cover, pillows
    BW(m,'cotton',w-.04,.20,l-.04,(0,y+.10,0),(.94,.93,.90),r=.05,seg=.10);BW(m,'linen',w+.01,.075,l*.66,(0,y+.205,l*.165),r=.035,seg=.10,puff=.010);BW(m,'cotton',w+.012,.030,.24,(0,y+.246,-l*.13),(.93,.90,.83),r=.014,seg=.10);k=2 if w>1.2 else 1
    for i in range(k):x=(i-(k-1)/2)*w*.46;cush(m,.66,.17,.40,(x,y+.295,-l/2+.27),'cotton',C=(.95,.94,.91),puff=.05,rx=.32);cush(m,.42,.15,.36,(x*.86,y+.335,-l/2+.52),'denim',C=(1,1,1),puff=.045,rx=.62)
# ---------- seats
def cgsof(n=3,arm=(1,1)):   # two pallets high, thick cushions, a third pallet for the back
    w=.72*n;d=.86;m=M();[cst9(m,a*(w/2-.12),b*(d/2-.12)) for a in(-1,1) for b in(-1,1)];pal9(m,w,d,.105);pal9(m,w,d,.249) if 0 else [b9(m,'pine',w-.02,.10,.02,0,.249,b*(d/2-.012),PD9) for b in(-1,1)];slats9(m,w,d,.349,7)
    o=M();slats9(o,w,.50,0,4,PN9);[b9(o,'pine',.095,.04,.50,x,-.04,0,PD9) for x in np.linspace(-w/2+.08,w/2-.08,n+1)];m.merge(o,(0,.62,-d/2+.045),rx=pi/2-.0)
    for i in range(n):x=-w/2+.72*(i+.5);cush(m,.705,.17,d-.13,(x,.455,.055),'linen',puff=.028);cush(m,.69,.42,.17,(x,.715,-d/2+.175),'linen',puff=.05,rx=-.17)
    for s,a in zip((-1,1),arm):a and cush(m,.40,.38,.13,(s*(w/2-.17),.700,.02),'denim',C=(1,1,1),puff=.05,rx=-.15,ry=-s*1.1)
    return m
def cgcor():
    d=.86;m=M();[cst9(m,a*(d/2-.12),b*(d/2-.12)) for a in(-1,1) for b in(-1,1)];pal9(m,d,d,.105);[b9(m,'pine',d-.02,.10,.02,0,.249,b*(d/2-.012),PD9) for b in(-1,1)];slats9(m,d,d,.349,7);o=M();slats9(o,d,.50,0,4,PN9);m.merge(o,(0,.62,-d/2+.045),rx=pi/2);o=M();slats9(o,d-.07,.50,0,4,PN9);m.merge(o,(-d/2+.022,.62,.03),rx=pi/2,ry=pi/2)
    cush(m,d-.06,.17,d-.13,(.02,.455,.055),'linen',puff=.028);cush(m,.76,.42,.17,(.04,.715,-d/2+.175),'linen',puff=.05,rx=-.17);o=M();cush(o,.60,.42,.17,(0,0,0),'linen',puff=.05,rx=-.17);m.merge(o,(-d/2+.165,.715,.11),ry=pi/2);return m
def cgarm():   # an armchair cut from a steel drum, a cushion inside
    m=M();R=.36;k=26;y0,y1=.30,.80;t=np.linspace(0,2*pi,k+1)
    def top(a):f=np.clip((np.cos(a-pi/2)+.30)/.75,0,1);f=f*f*(3-2*f);return y1-(y1-y0-.02)*f
    for q,(r,s) in enumerate(((R,1),(R-.014,-1))):
        V=np.array([(r*np.cos(a),y,r*np.sin(a)) for a in t for y in(.10,.24,.27,top(a))]);V[1::4,[0,2]]*=1.0;j=np.arange(k)*4;F=np.concatenate([np.c_[np.c_[j+i,j+i+1,j+i+5],np.c_[j+i,j+i+5,j+i+4]].reshape(-1,3) for i in range(3)]);F=F if s>0 else F[:,::-1];N=np.array([(s*np.cos(a),0,s*np.sin(a)) for a in t for _ in range(4)]);m.add('gloss',V,F,V[:,:2],N=N)
    T(m,'gloss',[((R-.007)*np.cos(a),top(a),(R-.007)*np.sin(a)) for a in np.linspace(0,2*pi,49)],.013,8);[ring(m,'gloss',R+.002,.011,(0,y,0),n=40,q=6) for y in(.12,.27)];cy9(m,'gloss',R-.01,.02,(0,.11,0),n=36);[cy9(m,'rubber',.032,.10,(.23*a,.05,.23*b),RU9,n=12) for a in(-1,1) for b in(-1,1)]
    a=np.linspace(0,2*pi,41);L(m,'denim',[(0,.0),(R-.03,.0),(R-.018,.05),(R-.03,.115),(R*.6,.145),(0,.150)],(0,.25,0),(1,1,1),n=36);cush(m,.50,.32,.12,(0,.60,-.215),'denim',C=(1,1,1),puff=.045,rx=-.16);return m
def cgtir():   # a tire wound with rope
    m=M();R=.30;h=.36;L(m,'cord',[(0,0),(R-.06,.0),(R-.015,.03),(R,.09),(R,h-.09),(R-.015,h-.03),(R-.05,h-.004),(0,h)],(0,0,0),(.80,.66,.44),n=40)
    for y in np.arange(.045,h-.03,.0245):r=R-.0+(0 if .09<y<h-.09 else -.012);ring(m,'cord',r-.003,.0135,(0,y,0),(.80,.66,.44),n=36,q=6)
    for i in range(11):ring(m,'cord',R-.045-i*.0245,.0135,(0,h-.003,0),(.80,.66,.44),n=36-i*2,q=5)
    return m
def cgdst(k=0):   # half a drum with a padded lid; tall for the counter
    m=M();h=(.40,.66)[k];R=(.20,.185)[k];drum9(m,h,R);L(m,'denim',[(0,0),(R,0),(R+.010,.025),(R-.008,.060),(R*.7,.074),(0,.078)],(0,h-.012,0),(1,1,1),n=32);ring(m,'denim',R*.99,.006,(0,h+.024,0),(.8,.6,.35),n=32,q=5);k and ring(m,'black',R+.045,.010,(0,.24,0),BK9,n=32,q=7);k and [T(m,'black',[(R*np.cos(a),.24,R*np.sin(a)),((R+.02)*np.cos(a),.24,(R+.02)*np.sin(a)),((R+.045)*np.cos(a),.24,(R+.045)*np.sin(a))],.008,6,BK9) for a in np.arange(4)*pi/2+.4];return m
def cgcha():   # dining chair: bent pipe, seat and back of painted boards
    m=M();w,d=.44,.42;[pipe9(m,[(s*w/2,0,d/2),(s*w/2,.43,d/2),(s*w/2,.43,-d/2),(s*(w/2),.86,-d/2-.07)],.012) for s in(-1,1)];[pipe9(m,[(s*w/2,.43,-d/2),(s*w/2,0,-d/2-.03)],.012,e=0) for s in(-1,1)];pipe9(m,[(-w/2,.43,-d/2),(w/2,.43,-d/2)],.011,e=0);pipe9(m,[(-w/2,.43,d/2),(w/2,.43,d/2)],.011,e=0);[pipe9(m,[(-w/2,.17,z),(w/2,.17,z)],.009,e=0) for z in(d/2,)]
    for i in range(5):b9(m,'pine',w+.03,.022,d/5-.006,0,.444,-d/2+d/5*(i+.5)+.01,(WH9,TQ9,YL9,WH9,OR9)[i])
    o=M();[b9(o,'pine',w+.03,.082,.018,0,.0+.09*i,.0,(TQ9,WH9,YL9)[i]) for i in range(3)];m.merge(o,(0,.60,-d/2-.020),rx=-.16);return m
def cgbar():   # bar stool with a tractor seat on a screw
    m=M();[T(m,'black',[(.19*np.cos(a),0,.19*np.sin(a)),(.14*np.cos(a),.30,.14*np.sin(a)),(.05*np.cos(a),.62,.05*np.sin(a))],.012,8,BK9) for a in np.arange(4)*pi/2+pi/4];ring(m,'black',.150,.009,(0,.26,0),BK9,n=32,q=7);cy9(m,'black',.055,.02,(0,.62,0),BK9,n=20);cy9(m,'steel',.016,.13,(0,.66,0),ST9,n=12)
    k=30;V=[(0,.70,0)];q=5
    for j in range(1,q+1):
        for i in range(k):a=i*2*pi/k;r=j/q;rx=.205*(1+.10*np.cos(2*a));rz=.180*(1-.18*np.sin(a)*(1 if np.sin(a)>0 else 0)*np.exp(-(np.cos(a)/.30)**2)*1.2);V.append((rx*r*np.cos(a),.70+.060*r**2.4+(.055*r**3 if np.sin(a)<-.2 else 0)*min(1,(-np.sin(a)-.2)*2)-.0,rz*r*np.sin(a)))
    V=np.array(V);F=[(0,1+(i+1)%k,1+i) for i in range(k)]
    for j in range(q-1):
        for i in range(k):a,b=1+j*k+i,1+j*k+(i+1)%k;F+=[(a,b,b+k),(a,b+k,a+k)]
    F=np.array(F);nn=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])[1];F=F if nn>0 else F[:,::-1];N=smooth(V,F);m.add('gloss',np.r_[V,V-[0,.006,0]],np.r_[F,F[:,::-1]+len(V)],np.r_[V[:,[0,2]],V[:,[0,2]]],N=np.r_[N,-N]);e=V[-k:];T(m,'gloss',[tuple(p-[0,.003,0]) for p in np.r_[e,e[:1]]],.0055,6);return m
def deck9(m,l,w,y,z=0,x=0,C=(1,1,1),up=1):   # a skateboard deck: long, round ends that turn up
    n=26;t=np.linspace(-1,1,n);hw=np.where(np.abs(t)>.80,w/2*np.sqrt(np.clip(1-((np.abs(t)-.80)/.20)**2,0,1)),w/2);hw=np.maximum(hw,.004);yy=y+up*np.where(np.abs(t)>.70,(np.abs(t)-.70)/.30,0)**1.6*.055;X=t*l/2
    for q,(mt,o,s,c) in enumerate((('gloss',0,-1,C),('rubber',.011,1,(.10,.10,.105)))):
        V=np.concatenate([np.c_[x+X,yy+o,z-hw],np.c_[x+X,yy+o,z+hw]]);j=np.arange(n-1);F=np.concatenate([np.c_[j,j+n,j+n+1],np.c_[j,j+n+1,j+1]]);F=F if s>0 else F[:,::-1];m.add(mt,V,F,V[:,[0,2]],c,N=smooth(V,F))
    for s in(-1,1):V=np.concatenate([np.c_[x+X,yy,z+s*hw],np.c_[x+X,yy+.011,z+s*hw]]);j=np.arange(n-1);F=np.concatenate([np.c_[j,j+1,j+n+1],np.c_[j,j+n+1,j+n]]);F=F if s>0 else F[:,::-1];m.add('pine',V,F,V[:,:2],PN9)
def trk9(m,x,y,z,w=.17,C=WH9,s=-1):b9(m,'steel',.08,.012,.055,x,y-.012 if s<0 else y,z,ST9);cy9(m,'steel',.009,w,(x,y+s*.045,z),ST9,rx=pi/2,n=10);b9(m,'steel',.03,.035,.06,x,y-.045 if s<0 else y+.01,z,ST9);[cy9(m,'gloss',.027,.034,(x,y+s*.045,z+q*(w/2+.010)),C,rx=pi/2,n=18) for q in(-1,1)]
def cgskb():   # a bench of three skateboards on pipe legs
    m=M();C=(TQ9,OR9,YL9);[deck9(m,1.12,.17,.435,-.182+.182*i,0,C[i],1) for i in range(3)];[(pipe9(m,[(x,0,-.20),(x,.415,-.20),(x,.415,.20),(x,0,.20)],.014),flg9(m,x,.004,-.20),flg9(m,x,.004,.20)) for x in(-.36,.36)];pipe9(m,[(-.36,.16,0),(.36,.16,0)],.012,e=0);[pipe9(m,[(x,.16,-.20),(x,.16,.20)],.012,e=0) for x in(-.36,.36)];return m
def cgswg():   # a tire swing on two ropes, hangs from the ceiling
    m=M();y=-1.78;tire9(m,y-.0,.32,.19,.18,0,-.095,ax=1);[T(m,'cord',[(s*.02,0,0),(s*.09,-.7,0),(s*.16,y+.285,0)],.012,7,(.78,.64,.42)) for s in(-1,1)];[ring(m,'cord',.055,.013,(s*.165,y+.245,0),(.78,.64,.42),n=18,q=6,rx=0) if 0 else S(m,'cord',.026,(s*.162,y+.300,0),(.78,.64,.42),n=8) for s in(-1,1)];flg9(m,0,-.005,0,r=.05);return m
def cgpil():   # a pillow sewn from old jeans, with a pocket
    m=M();cush(m,.46,.44,.15,(0,.22,0),'denim',C=(1,1,1),puff=.055,rx=-.14);o=M();upr(o,'denim',[(-.085,-.10),(0,-.135),(.085,-.10),(.085,.08),(-.085,.08)],0,.006,(.78,.80,.86),.002);[pbx(o,'cord',.17,.0035,.002,(0,y,.007),(.86,.60,.28)) for y in(.070,.058)];[pbx(o,'brass',.007,.007,.004,(s*.078,.066,.008),CU9) for s in(-1,1)];m.merge(o,(.04,.20,.118),rx=-.14);return m
# ---------- tables
def cgcof():   # coffee table: a pallet with a sheet of thick glass, on casters
    m=M();w,d=1.10,.72;[cst9(m,a*(w/2-.10),b*(d/2-.10),.05) for a in(-1,1) for b in(-1,1)];pal9(m,w,d,.116,PN9,n=6);pal9(m,w,d,.262,PN9,n=6);bx9(m,'clear',w-.03,.010,d-.03,0,.4065,0);return m
def cgdrt():m=M();drum9(m,.50,.23);cy9(m,'pine',.255,.028,(0,.514,0),PN9,n=36);ring(m,'steel',.256,.006,(0,.514,0),ST9,n=36,q=6);return m
def cgdin():   # an old paneled door on two trestles, with a glass top
    m=M();w,d,h=2.02,.84,.76;y=h-.058;bx9(m,'matte',w,.032,d,0,y,0);bx9(m,'matte',.12,.010,d,-w/2+.06,y+.032,0);bx9(m,'matte',.12,.010,d,w/2-.06,y+.032,0);[bx9(m,'matte',w-.24,.010,.11,0,y+.032,z) for z in(-d/2+.055,0,d/2-.055)];bx9(m,'matte',.11,.010,d,.10,y+.0318,0)
    for x,W in((-.415,.90),(.515,.70)):[(b9(m,'matte',W-.05,.006,.25,x,y+.032,z,(.94,.94,.94))) for z in(-.21,.21)]
    [T(m,'brass',[(-w/2+.05,y+.046,z),(-w/2+.09,y+.052,z)],.012,8,(.6,.42,.2)) for z in(.30,)];bx9(m,'clear',w+.01,.010,d+.01,0,h-.010,0);[cy9(m,'rubber',.012,.006,(a*(w/2-.06),h-.013,b*(d/2-.06)),RU9,n=10) for a in(-1,1) for b in(-1,1)]
    for x in(-.66,.66):bx9(m,'pine',.075,.085,d-.10,x,y-.085,0,PN9);[beam(m,'pine',(x+a*.03,y-.055,b*(d/2-.13)),(x+a*.17,0.004,b*(d/2-.10)),.065,.030,PN9) for a in(-1,1) for b in(-1,1)];[b9(m,'pine',.022,.055,d-.24,x+a*.125,.24,0,PD9) for a in(-1,1)]
    return m
def suit9(m,w,h,d,y,C,x=0,z=0,ry=0):   # an old suitcase lying flat, handle to the front
    o=M();BW(o,'leather',w,h,d,(0,h/2,0),C,r=.022,seg=.12);pbx(o,'black',w+.002,.004,d+.002,(0,h*.62,0),BK9);[pbx(o,'leather',.045,h+.004,d+.005,(a*w*.30,h/2,0),tuple(c*.55 for c in C)) for a in(-1,1)];[b9(o,'brass',.05,.045,.010,a*w*.19,h*.62-.022,d/2+.002,(.7,.5,.22)) for a in(-1,1)];T(o,'leather',[(-.06,h*.45,d/2+.002),(-.055,h*.45,d/2+.026),(0,h*.45,d/2+.032),(.055,h*.45,d/2+.026),(.06,h*.45,d/2+.002)],.009,7,tuple(c*.55 for c in C),k=3)
    [S(o,'brass',.017,(a*(w/2-.012),q*(h/2-.014)+h/2,b*(d/2-.012)),(.7,.5,.22),n=8) for a in(-1,1) for b in(-1,1) for q in(-1,1)];m.merge(o,(x,y,z),ry=ry)
def cgsui():m=M();[T(m,'black',[(a*.19,.20,b*.13),(a*.215,.10,b*.15),(a*.24,0,b*.165)],.011,8,BK9) for a in(-1,1) for b in(-1,1)];b9(m,'black',.44,.012,.32,0,.195,0,BK9);suit9(m,.62,.19,.42,.207,(.44,.24,.13));suit9(m,.52,.16,.36,.400,(.20,.36,.36),.01,0,.05);return m
def cgtwr():   # two tires and a round of glass
    m=M();tire9(m,.004,.34,.20,.19);tire9(m,.206,.34,.20,.19,.012,.0);cy9(m,'clear',.43,.012,(0,.416,0),n=48);[cy9(m,'rubber',.014,.006,(.27*np.cos(a),.409,.27*np.sin(a)),RU9,n=10) for a in np.arange(3)*2*pi/3];return m
def cgdsk():   # a desk: a scaffold board across two file cabinets
    m=M();w,d,h=1.50,.62,.75;[(b9(m,'gloss',.40,h-.06,.56,s*.52,.02,0),[(bx9(m,'gloss',.38,.205,.014,s*.52,.035+.215*i,.282),bar(m,s*.52,.175+.215*i,.290,.11,mat='steel'),b9(m,'steel',.07,.028,.003,s*.52,.095+.215*i,.289,ST9)) for i in range(3)]) for s in(-1,1)];slats9(m,w,d,h-.040,3,PN9,.040,.004);[b9(m,'steel',.004,.044,d+.004,s*(w/2+.001),h-.042,0,ST9) for s in(-1,1)];return m
# ---------- storage
def cgcrs(k=0):   # crates stacked up the wall, every other one painted
    m=M();G9=[(.0,.0,0),(.52,.0,3),(1.04,0,1),(0,.38,2),(.52,.38,0),(1.04,.38,4),(.0,.76,5),(.52,.76,1),(1.04,.76,0),(.26,1.14,3),(.78,1.14,2)] if not k else [(0,0,1),(.52,0,0),(0,.38,0),(.52,.38,3)];CC=(PN9,TQ9,(.86,.84,.77),YL9,OR9,PD9);W=1.56 if not k else 1.04
    for x,y,c in G9:crate9(m,.51,.375,.33,x+.26-W/2,y,0,CC[c])
    return m
def cglad():   # an old wooden ladder leaning back, planks across its rungs
    m=M();H=1.92;an=.0;[beam(m,'pine',(s*.30,.0,.17),(s*.24,H,-.13),.028,.062,PD9) for s in(-1,1)];[beam(m,'pine',(s*.30,.0,-.19),(s*.24,H-.02,-.165),.026,.050,PD9) for s in(-1,1)]
    for i,y in enumerate((.26,.64,1.02,1.40,1.76)):zf=.17-.30*y/H;zb=-.19+.025*y/H;w=1.02-.09*i;b9(m,'pine',w,.026,zf-zb+.07,0,y,(zf+zb)/2+.005,PAL9[(i*3+1)%8]);[pbx(m,'steel',.03,.03,.05,(s*(.30-.06*y/H-.03),y-.016,zf-.02),ST9) for s in(-1,1)]
    return m
def cglok(n=3):   # steel lockers
    m=M();w,h,d=.32*n,1.80,.46;b9(m,'gloss',w,h-.10,d-.018,0,.10,-.009);[b9(m,'black',.03,.10,.03,a*(w/2-.02),0,b*(d/2-.03),BK9) for a in(-1,1) for b in(-1,1)]
    for i in range(n):
        x=-w/2+.32*(i+.5);bx9(m,'gloss',.306,h-.122,.016,x,.111,d/2-.008);[b9(m,'black',.17,.006,.002,x,y+q*.022,d/2,BK9) for y in(.24,1.60) for q in range(4)];b9(m,'steel',.035,.12,.010,x+.105,.94,d/2+.001,ST9);b9(m,'black',.018,.05,.012,x+.105,.975,d/2+.004,BK9);b9(m,'steel',.06,.032,.004,x,1.50,d/2,ST9)
    return m
def cgdrd():   # a drum with a door cut in it, bottles inside
    m=M();R,h=.29,.90;k=30;a0=.72;t=np.linspace(pi/2+a0,pi/2+2*pi-a0,k+1)
    for r,s in((R,1),(R-.012,-1)):V=np.array([(r*np.cos(a),y,r*np.sin(a)) for a in t for y in(0,h)]);j=np.arange(k)*2;F=np.r_[np.c_[j,j+1,j+3],np.c_[j,j+3,j+2]];F=F if s>0 else F[:,::-1];m.add('gloss',V,F,V[:,:2],N=np.array([(s*np.cos(a),0,s*np.sin(a)) for a in t for _ in(0,1)]))
    [ring(m,'gloss',R+.002,.010,(0,y,0),n=44,q=6) for y in(.010,h-.004)];[T(m,'gloss',[((R+.002)*np.cos(a),y,(R+.002)*np.sin(a)) for a in t[::2]],.010,6) for y in(h*.34,h*.67)];[cy9(m,'pine',R-.016,.018,(0,y,0),PN9,n=32) for y in(.03,.34,.62)];cy9(m,'pine',R+.022,.030,(0,h+.018,0),PN9,n=40)
    [T(m,'gloss',[(R*np.cos(a),0,R*np.sin(a)),(R*np.cos(a),h/2,R*np.sin(a)),(R*np.cos(a),h,R*np.sin(a))],.009,7) for a in(t[0],t[-1])];g=[(.10,.26,.14),(.38,.22,.10),(.14,.24,.34),(.55,.50,.40),(.30,.10,.08)]
    for i,(x,y,z) in enumerate(((-.13,.039,.05),(-.04,.039,.09),(.06,.039,.05),(.14,.039,.03),(-.10,.349,.08),(.0,.349,.05),(.11,.349,.07))):L(m,'gloss',[(0,0),(.034,0),(.036,.01),(.036,.14),(.014,.185),(.013,.23),(.015,.232),(.015,.245),(0,.245)],(x,y,z),g[i%5],n=14)
    [L(m,'clear',[(0,0),(.026,0),(.034,.10),(.031,.10),(.024,.006),(0,.006)],(x,.629,z),n=14) for x,z in((-.12,.06),(-.03,.10),(.06,.09),(.14,.03))];return m
def cgtch():   # a mechanic's tool chest as a dresser
    m=M();w,d,h=1.02,.46,.92;[cst9(m,a*(w/2-.09),b*(d/2-.08),.05) for a in(-1,1) for b in(-1,1)];b9(m,'gloss',w,h-.145,d-.02,0,.115,-.01);y=.13
    for q,n in((.20,2),(.17,2),(.14,3),(.12,3),(.09,3)):
        W=(w-.03)/n
        for i in range(n):x=-w/2+.015+W*(i+.5);bx9(m,'gloss',W-.012,q-.012,.016,x,y,d/2-.016);b9(m,'steel',W-.05,.018,.012,x,y+q-.034,d/2-.002,ST9)
        y+=q
    bx9(m,'pine',w+.02,.030,d+.01,0,h-.030,0,PN9);[T(m,'steel',[(s*(w/2),.62,-.12),(s*(w/2+.035),.62,-.12),(s*(w/2+.035),.62,.12),(s*(w/2),.62,.12)],.009,7,ST9) for s in(-1,1)];return m
def cgnst():m=M();[cst9(m,a*.17,b*.12,.030) for a in(-1,1) for b in(-1,1)];crate9(m,.44,.24,.34,0,.072,0,TQ9,2);crate9(m,.44,.24,.34,0,.314,0,PN9,2);bx9(m,'pine',.46,.018,.36,0,.554,0,PD9);return m
def cgclo():   # an open closet of pipe and planks
    m=M();w,d,h=1.36,.46,1.94;[(pipe9(m,[(x,.004,z),(x,h,z)],.014),flg9(m,x,.004,z)) for x in(-w/2,.22,w/2) for z in(-d/2+.03,d/2-.03)]
    for x in(-w/2,.22,w/2):[pipe9(m,[(x,y,-d/2+.03),(x,y,d/2-.03)],.012,e=0) for y in(.16,h-.02)];pipe9(m,[(x,1.62,-d/2+.03),(x,1.62,d/2-.03)],.012,e=0) if x<.6 else None
    pipe9(m,[(-w/2,1.62,0),(.22,1.62,0)],.013,e=0);slats9(m,w+.06,d,h-.005,3,PN9,.026,.004);slats9(m,w+.06,d,.175,3,PN9,.026,.004);W=w/2-.22
    for y in(.52,.86,1.20,1.54):slats9(m,W,d-.03,y,2,PN9,.022,.004,x=.22+W/2);[pipe9(m,[(x,y-.012,-d/2+.03),(x,y-.012,d/2-.03)],.010,e=0) for x in(.22,w/2)]
    for i in range(7):   # shirts on wire hangers
        x=-w/2+.10+.105*i;C=(DN9,OR9,WH9,(.32,.36,.30),YL9,(.52,.55,.60),TQ9)[i];o=M();T(o,'steel',[(0,1.632,0),(.0,1.60,.0),(0,1.585,-.17),(0,1.585,.17),(0,1.60,0)][:2],.003,5,ST9) if 0 else None;ring(o,'steel',.018,.0028,(0,1.645,0),ST9,n=14,q=5);T(o,'steel',[(0,1.60,-.0),(0,1.545,-.19)],.003,5,ST9);T(o,'steel',[(0,1.60,.0),(0,1.545,.19)],.003,5,ST9);q=M();upr(q,'cotton',[(-.19,.88),(.19,.88),(.195,1.38),(.28,1.12),(.34,1.15),(.215,1.55),(.07,1.60),(0,1.575),(-.07,1.60),(-.215,1.55),(-.34,1.15),(-.28,1.12),(-.195,1.38)] if 0 else [(-.19,.88),(.19,.88),(.200,1.30),(.215,1.54),(.07,1.60),(0,1.575),(-.07,1.60),(-.215,1.54),(-.200,1.30)],-.020,.040,C,.012);o.merge(q,(0,0,0),ry=pi/2);[o.merge(cyl9((0,1.52,s*.21),(0,1.10,s*.235),.036,C),(0,0,0)) for s in(-1,1)];m.merge(o,(x,0,0),ry=.06*(i%3-1))
    return m
def cyl9(a,b,r,C,mat='cotton'):o=M();T(o,mat,[a,tuple((np.array(a)+b)/2),b],r,9,C);return o
def cgskw():m=M();deck9(m,.82,.20,.125,.112,0,(1,1,1),1);[(pipe9(m,[(x,.105,.0),(x,.105,.19)],.010),flg9(m,x,.105,.004,'z')) for x in(-.24,.24)];return m
def cgpeg():   # a board of holes with tools on it
    m=M();w,h=1.20,.74;bx9(m,'pine',w,h,.016,0,0,.018,(.72,.55,.37));[b9(m,'pine',w,.03,.012,0,y,.006,PD9) for y in(.02,h-.05)];bx9(m,'pine',w+.03,.026,.03,0,-.012,.02,PD9);bx9(m,'pine',w+.03,.026,.03,0,h-.014,.02,PD9)
    [pbx(m,'black',.005,.005,.001,(-w/2+.05+.055*i,.06+.055*j,.0268),(.10,.07,.05)) for i in range(21) for j in range(12)];z=.044
    bx9(m,'pine',.030,.25,.024,-.48,.30,z,RB9);bx9(m,'steel',.12,.036,.032,-.48,.545,z,ST9);S(m,'steel',.021,(-.42,.563,z),ST9,n=10)   # hammer
    Q=[(-.34,.24),(-.27,.24),(-.10,.62),(-.32,.62)];upr(m,'steel',[(-.33,.40),(-.10,.36),(-.10,.385),(-.30,.50)],z-.006,.003,ST9,.0);bx9(m,'pine',.10,.10,.020,-.355,.395,z-.004,RB9)   # saw
    for i in range(5):x=.02+.055*i;hh=.12+.035*i;b9(m,'steel',.012,hh,.007,x,.58-hh,z,ST9);[ring(m,'steel',.013+.001*i,.0045,(x,y,z),ST9,n=14,q=5,rx=pi/2) for y in(.585,.572-hh)]   # wrenches
    for i in range(4):x=.36+.055*i;cy9(m,'gloss',.013,.085,(x,.56,z),(RD9,YL9,TQ9,BK9)[i],n=10);cy9(m,'steel',.004,.11,(x,.47,z),ST9,n=8)   # screwdrivers
    [(T(m,'steel',[(.42+s*.012,.33,z),(.42+s*.018,.25,z),(.42+s*.032,.12,z)],.008,7,ST9),T(m,'rubber',[(.42+s*.018,.25,z),(.42+s*.026,.18,z),(.42+s*.032,.11,z)],.011,7,RD9)) for s in(-1,1)];bx9(m,'steel',.034,.06,.016,.42,.325,z-.004,ST9);cy9(m,'gloss',.045,.028,(.18,.20,z),YL9,rx=pi/2,n=24);cy9(m,'steel',.016,.030,(.18,.20,z+.001),ST9,rx=pi/2,n=14)   # pliers, tape
    b9(m,'pine',.56,.012,.09,-.30,.10,.071,PD9);b9(m,'pine',.56,.04,.010,-.30,.112,.112,PD9);[cy9(m,'clear',.026,.075,(-.52+.075*i,.152,.075),n=14) for i in range(7)];[cy9(m,'steel',.027,.014,(-.52+.075*i,.196,.075),ZN9,n=14) for i in range(7)];[cy9(m,'matte',.022,.035,(-.52+.075*i,.132,.075),(ST9,CU9,(.5,.45,.3))[i%3],n=10) for i in range(7)];return m
def cgdrw():   # three old drawers hung up as shelves
    m=M()
    for x,y,w,h,C in((-.27,.22,.50,.22,TQ9),(.25,.33,.44,.18,YL9),(.10,.0,.58,.20,WH9)):[b9(m,'pine',w,.014,.17,x,y+(h-.014)*q,.085,C) for q in(0,1)];[b9(m,'pine',.014,h-.028,.17,x+s*(w/2-.007),y+.014,.085,C) for s in(-1,1)];b9(m,'pine',w-.028,h-.028,.008,x,y+.014,.004,PN9);S(m,'brass',.014,(x,y+h/2,.175),(.7,.5,.22),n=8) if 0 else None
    return m
# ---------- beds
def cgbed(w=1.60):   # two pallets side by side, a headboard of painted boards
    m=M();l=2.04;[pal9(m,(w+.08)/2-.006,l,0,PN9,s*(w+.08)/4,0,11) for s in(-1,1)];[pal9(m,(w+.08)/2-.006,l,.146,PN9,s*(w+.08)/4,0,11) for s in(-1,1)];cbed9(m,w,l-.04,.290);y=.20;i=0
    while y<1.24:
        a=w+.10;cut=(.36,.62,.48,.30,.70)[i%5]*a;[b9(m,'pine',ww-.004,.118,.022,x,y,-l/2-.014,PAL9[(i*4+j*3)%11]) for j,(ww,x) in enumerate(((cut,-a/2+cut/2),(a-cut,-a/2+cut+(a-cut)/2)))];y+=.121;i+=1
    [b9(m,'pine',.08,1.24,.030,s*(w/2-.10),0,-l/2-.040,PD9) for s in(-1,1)];return m
def cgday():   # a daybed that hangs on ropes from a frame of heavy posts
    m=M();w,d,h=2.10,1.00,2.02;[bx9(m,'pine',.09,h,.09,a*(w/2-.045),0,b*(d/2-.045),PD9) for a in(-1,1) for b in(-1,1)];[bx9(m,'pine',w,.10,.07,0,h-.02,b*(d/2-.045),PD9) for b in(-1,1)];[bx9(m,'pine',.07,.10,d-.02,a*(w/2-.045),h-.12,0,PD9) for a in(-1,1)];W=w-.30;pal9(m,W,d-.18,.24,PN9,n=7);[T(m,'cord',[(a*(W/2-.03),.30,b*(d/2-.13)),(a*(W/2-.02),1.1,b*(d/2-.09)),(a*(W/2-.02),h-.02,b*(d/2-.045))],.012,7,(.80,.66,.44)) for a in(-1,1) for b in(-1,1)];[S(m,'cord',.026,(a*(W/2-.03),.262,b*(d/2-.13)),(.80,.66,.44),n=8) for a in(-1,1) for b in(-1,1)]
    cush(m,W-.06,.17,d-.24,(0,.465,0),'linen',puff=.028);[cush(m,.50,.40,.15,(x,.72,-d/2+.22),q,C=(1,1,1),puff=.05,rx=-.18) for x,q in((-.58,'linen'),(0,'denim'),(.58,'linen'))];return m
# ---------- heat
def cgstv():   # a stove made from a drum lying on its side
    m=M();R=.27;l=.80;o=M();L(o,'black',[(0,0),(R-.02,0),(R,.015),(R,l*.33-.02),(R+.010,l*.33),(R,l*.33+.02),(R,l*.67-.02),(R+.010,l*.67),(R,l*.67+.02),(R,l-.015),(R-.02,l),(0,l)],(0,0,0),BK9,n=36);m.merge(o,(0,.56,-l/2),rx=pi/2);z=l/2
    bx9(m,'black',.30,.30,.030,0,.42,z+.012,(.09,.09,.095));b9(m,'glow',.215,.18,.002,0,.49,z+.0275,(.95,.42,.12));[pbx(m,'black',.012,.20,.012,(x,.58,z+.034),BK9) for x in(-.055,.0,.055)];flames0(m,0,.495,z+.031,.17) if 0 else None;[cy9(m,'black',.012,.05,(-.165,y,z+.018),BK9,n=8) for y in(.47,.66)];T(m,'steel',[(.13,.56,z+.03),(.13,.56,z+.065),(.21,.56,z+.070)],.008,7,ST9);cy9(m,'steel',.030,.014,(0,.40,z+.018),ST9,rx=pi/2,n=16) if 0 else None
    for q in(-.26,.26):[beam(m,'black',(s*.17,.36,q),(s*.27,.006,q),.040,.040,BK9) for s in(-1,1)];b9(m,'black',.34,.04,.04,0,.32,q,BK9)
    bx9(m,'black',.44,.016,.46,0,.836,-.0,(.09,.09,.095));[b9(m,'black',.02,.05,.44,s*.13,.79,0,BK9) for s in(-1,1)];cy9(m,'black',.082,.03,(0,.83,-.31),BK9,n=22);cy9(m,'black',.075,1.62,(0,1.64,-.31),(.07,.07,.075),n=22);[cy9(m,'black',.080,.02,(0,y,-.31),BK9,n=22) for y in(1.25,2.0)];bx9(m,'steel',.92,.012,1.02,0,0,.02,ZN9);return m
# ---------- lamps
def jar9(m,x,y,z=0,r=.045,h=.13,lit=True):   # a glass jar hanging by its zinc lid; y is the top
    L(m,'steel',[(0,0),(r*.80,0),(r*.82,-.018),(r*.78,-.022),(0,-.022)][::-1],(x,y,z),ZN9,n=18);L(m,'clear',[(0,-h),(r*.92,-h),(r,-h+.012),(r,-.045),(r*.78,-.022)],(x,y,z),n=18);lit and bul9(m,x,y-.072,z,.022);cy9(m,'steel',.012,.03,(x,y-.036,z),ST9,n=10)
def cgjar(n=5):   # jars on cords from a pipe or an old board
    m=M();w=.26*(n-1)+.16;b9(m,'pine',w,.035,.15,0,-.035,0,PD9)
    for i in range(n):x=(i-(n-1)/2)*.26;y=-.42-.13*((i*2)%3)/1.0;cdrod(m,x,-.03,y+.01);jar9(m,x,y)
    return m
def cgbtl():   # colored bottles round an iron hoop
    m=M();R=.30;[ring(m,'black',r,.009,(0,y,0),BK9,n=40,q=6) for r,y in((R,-.62),(R*.55,-.40))];[T(m,'black',[(0,-.12,0),(R*.5*np.cos(a),-.40,R*.5*np.sin(a)),(R*np.cos(a),-.62,R*np.sin(a))],.004,5,BK9) for a in np.arange(4)*pi/2];cy9(m,'black',.05,.02,(0,-.012,0),BK9,n=20);T(m,'black',[(0,0,0),(0,-.06,0),(0,-.13,0)],.007,6,BK9)
    G9=((.16,.36,.18),(.46,.26,.10),(.18,.32,.44),(.62,.60,.52))
    for r,y,n in((R,-.62,9),(R*.55,-.40,5)):
        for i in range(n):a=i*2*pi/n+(.3 if n==5 else 0);x,z=r*np.cos(a),r*np.sin(a);L(m,'clear',[(.034,-.27),(.036,-.26),(.036,-.12),(.014,-.065),(.013,-.02),(.016,-.018),(.016,-.006),(0,-.004)],(x,y,z),tuple(min(1,c*2.0) for c in G9[i%4]),n=12);bul9(m,x,y-.20,z,.018,1.5)
    return m
def cgwhl():   # a bicycle wheel hung flat, bulbs on its rim
    m=M();o=M();wheel9(o,.33,sp=24,tire=False);m.merge(o,(0,-.62,0),rx=pi/2);[T(m,'black',[(0,-.10,0),(.15*np.cos(a),-.36,.15*np.sin(a)),(.305*np.cos(a),-.62,.305*np.sin(a))],.0025,4,BK9) for a in np.arange(3)*2*pi/3];cy9(m,'black',.05,.02,(0,-.012,0),BK9,n=20);T(m,'black',[(0,0,0),(0,-.05,0),(0,-.11,0)],.006,6,BK9)
    for i in range(8):a=i*pi/4+.2;x,z=.308*np.cos(a),.308*np.sin(a);cy9(m,'brass',.013,.045,(x,-.650,z),(.7,.5,.22),n=10);bul9(m,x,-.705,z,.027)
    return m
def cgcol():   # a colander turned over, light through its holes
    m=M();R=.17;L(m,'gloss',[(0,-.30),(.05,-.30),(.055,-.312),(.10,-.325),(.145,-.37),(R,-.44),(R+.018,-.446),(R+.018,-.452),(R-.004,-.450),(.140,-.376),(.095,-.333),(0,-.318)][::-1],n=36);[pbx(m,'glow',.008,.008,.008,((q+.0015)*np.cos(a),y,(q+.0015)*np.sin(a)),(1,.80,.50)) for q,y,n in((.112,-.334,12),(.136,-.361,16),(.155,-.392,18)) for a in np.arange(n)*2*pi/n];cdrod(m,0,0,-.30);cy9(m,'black',.045,.02,(0,-.012,0),BK9,n=20);bul9(m,0,-.395,0,.036,1.2);[T(m,'gloss',[(s*(R+.010),-.448,-.035),(s*(R+.045),-.448,-.02),(s*(R+.045),-.448,.02),(s*(R+.010),-.448,.035)],.006,6) for s in(-1,1)];return m
def cgcei():   # two jars in a crate end, close to the ceiling
    m=M();b9(m,'pine',.42,.03,.20,0,-.03,0,PD9);[jar9(m,x,-.03,0,.050,.14) for x in(-.11,.11)];return m
def cghed():   # an old headlamp on a pipe
    m=M();flg9(m,0,0,.004,'z',.045);pipe9(m,[(0,0,.0),(0,0,.12),(0,.07,.12)],.011);o=M();L(o,'gloss',[(0,-.105),(.03,-.10),(.07,-.06),(.092,0),(.098,.012),(.092,.022)],(0,0,0),n=30);ring(o,'steel',.093,.008,(0,.022,0),ST9,n=32,q=7);L(o,'glow',[(.088,.022),(.055,.036),(0,.042)],(0,0,0),(1,.88,.66),n=26);m.merge(o,(0,.15,.13),rx=pi/2+.30);return m
def cgtri():   # a tripod with a film-light head
    m=M();[(T(m,'pine',[(.30*np.cos(a),0,.30*np.sin(a)),(.17*np.cos(a),.62,.17*np.sin(a)),(.04*np.cos(a),1.22,.04*np.sin(a))],.016,8,PN9),cy9(m,'steel',.020,.03,(.172*np.cos(a),.60,.172*np.sin(a)),ST9,n=10)) for a in np.arange(3)*2*pi/3+pi/2];cy9(m,'black',.055,.05,(0,1.24,0),BK9,n=20);T(m,'black',[(-.16,1.44,0),(-.16,1.32,0),(0,1.29,0),(.16,1.32,0),(.16,1.44,0)],.010,7,BK9,k=5);o=M();L(o,'gloss',[(0,-.17),(.06,-.17),(.09,-.14),(.10,-.02),(.145,.06),(.150,.13),(.140,.13),(.133,.065),(.09,0)],n=32);L(o,'glow',[(.090,.02),(.05,.045),(0,.05)],(0,0,0),(1,.86,.62),n=22);[ring(o,'gloss',.099,.005,(0,y,0),n=28,q=5) for y in(-.12,-.09,-.06)];m.merge(o,(0,1.45,0),rx=pi/2+.12);return m
def cgtbx():   # a lamp on an old toolbox, shade of woven wire and cloth
    m=M();BW(m,'gloss',.26,.12,.14,(0,.06,0),r=.008,seg=.2);o=M();upr(o,'gloss',[(-.07,0),(.07,0),(.035,.045),(-.035,.045)],-.13,.26,(1,1,1),.003);m.merge(o,(0,.12,0),ry=pi/2);T(m,'steel',[(-.06,.165,0),(-.055,.195,0),(.055,.195,0),(.06,.165,0)],.006,6,ST9);[b9(m,'steel',.026,.036,.008,x,.095,.072,ST9) for x in(-.07,.07)];pipe9(m,[(0,.165,-.02),(0,.40,-.02)],.009);L(m,'linen',[(.071,.64),(.131,.42),(.135,.42),(.075,.64)],(0,0,-.02),(.92,.86,.72),n=32);[ring(m,'black',r,.003,(0,y,-.02),BK9,n=32,q=5) for r,y in((.135,.42),(.075,.64))];bul9(m,0,.49,-.02,.034);return m
def cgbot():   # one green bottle with a bulb and a small shade
    m=M();L(m,'clear',[(0,0),(.075,0),(.085,.012),(.088,.10),(.080,.17),(.03,.24),(.024,.32),(.029,.325),(.029,.340),(0,.340)],(0,0,0),(.45,.80,.55),n=30);cy9(m,'brass',.017,.04,(0,.36,0),(.7,.5,.22),n=14);bul9(m,0,.425,0,.038);L(m,'gloss',[(.028,.514),(.112,.446),(.115,.45),(.030,.52)],n=30);T(m,'brass',[(-.026,.375,0),(-.050,.44,0),(-.028,.515,0)],.0025,5,(.7,.5,.22));T(m,'brass',[(.026,.375,0),(.050,.44,0),(.028,.515,0)],.0025,5,(.7,.5,.22));return m
def cgstr(w=3.0,n=12):   # a string of bulbs in two swags, for a wall or between posts
    m=M();q=lambda t:-.30*np.abs(np.sin(2*pi*t)) ;p=[(-w/2+w*t,q(t),.035) for t in np.linspace(0,1,33)];T(m,'cord',p,.0045,5,BK9);[cy9(m,'black',.012,.04,(x,0,.018),BK9,rx=pi/2,n=10) for x in(-w/2,0,w/2)]
    for i in range(n):t=(i+.5)/n;x,y=-w/2+w*t,q(t);cy9(m,'black',.013,.035,(x,y-.018,.035),BK9,n=9);bul9(m,x,y-.062,.035,.024,1.15)
    return m
# ---------- walls
def cgclk():   # a clock in a bicycle wheel, no numbers, only hands
    m=M();o=M();wheel9(o,.31);m.merge(o,(0,0,.035));cy9(m,'gloss',.075,.012,(0,0,.075),rx=pi/2,n=32)
    for a,l,w in((.95,.135,.013),(2.35,.215,.009)):h=M();pbx(h,'black',l,w,.003,(l/2-.02,0,0),BK9);m.merge(h,(0,0,.086+l*.01),rz=a)
    cy9(m,'brass',.012,.014,(0,0,.091),(.7,.5,.22),rx=pi/2,n=14)
    for i in range(12):a=i*pi/6;h=M();pbx(h,'gloss',.050 if i%3==0 else .026,.012,.003,(.262,0,0),(1,1,1));m.merge(h,(0,0,.050),rz=a)
    return m
def cgmir():   # a mirror in a tire
    m=M();tire9(m,0,.36,.10,.255,0,0,ax=1);a=np.linspace(0,2*pi,41)[:-1];flatg(m,[(.275*np.cos(t),.275*np.sin(t)) for t in a],.052);ring(m,'steel',.262,.006,(0,0,.060),ST9,n=44,q=6,rx=pi/2);[T(m,'cord',[(s*.20,.30,.05),(s*.10,.45,.03),(0,.56,.012)],.009,6,(.80,.66,.44)) for s in(-1,1)];cy9(m,'black',.018,.04,(0,.565,.02),BK9,rx=pi/2,n=12);return m
def cgsun():   # a sun of old boards, each a different length
    m=M();n=32
    for i in range(n):a=i*2*pi/n;l=(.34,.26,.42,.29)[i%4];o=M();pbx(o,'pine',l,.050 if i%2 else .062,.014+.004*(i%2),(.13+l/2,0,0),PAL9[(i*7)%11]);m.merge(o,(0,0,.012+.004*(i%2)),rz=a)
    cy9(m,'gloss',.155,.020,(0,0,.030),YL9,rx=pi/2,n=36);ring(m,'steel',.155,.008,(0,0,.040),ST9,n=36,q=6,rx=pi/2);return m
def cghub():   # three wheel covers
    m=M()
    for x,y,r,k,C in((-.27,.0,.20,10,ZN9),(.14,.14,.175,6,ST9),(.17,-.21,.15,14,ZN9)):o=M();L(o,'steel',[(r,0),(r+.004,.012),(r-.015,.022),(r*.72,.012),(r*.66,.028),(r*.30,.040),(r*.26,.055),(0,.060)],n=40,C=C);[(lambda a:S(o,'black',r*.055,(r*.80*np.cos(a),.016,r*.80*np.sin(a)),BK9,n=7))(i*2*pi/k) for i in range(k)];m.merge(o,(x,y,.004),rx=pi/2)
    return m
def cgplk():   # a landscape made of colored boards: hills, sea and sun
    m=M();w,h=1.10,.66;n=11;g=rnd(4);bk=[(.86,.70,.42),(.88,.62,.34),(.84,.50,.30),(.70,.42,.38)]
    for i in range(n):
        y=-h/2+h/n*i;t=(i+.5)/n;X=-w/2
        while X<w/2-.01:
            l=min(g.uniform(.16,.42),w/2-X);x=X+l/2;hl=.52+.16*np.sin(x*5+.6);h2=.34+.10*np.sin(x*4-1.2);C=(TQ9 if t<.16 else (.12,.34,.40)) if t<h2-.10 else (.30,.40,.24) if t<h2+.03 else (.40,.42,.40) if t<hl else bk[min(3,int((t-.4)*6))];pbx(m,'pine',l-.003,h/n-.002,.014+.005*g.rand(),(X+l/2,y+h/n/2,.020),tuple(c*g.uniform(.88,1.12) for c in C));X+=l
    cy9(m,'gloss',.075,.010,(.24,.165,.036),YL9,rx=pi/2,n=30);[b9(m,'pine',w+.05,.028,.045,0,s*(h/2+.012)-.014,.022,PD9) for s in(-1,1)];[b9(m,'pine',.028,h+.02,.045,s*(w/2+.012),-h/2-.01,.022,PD9) for s in(-1,1)];return m
def cgrcd():   # six old records
    m=M()
    for i in range(6):x,y=(i%3-1)*.315,(.5-i//3)*.315;cy9(m,'gloss',.150,.003,(x,y,.012),(.035,.035,.04),rx=pi/2,n=44);[ring(m,'gloss',r,.0011,(x,y,.0135),(.09,.09,.095),n=28,q=3,rx=pi/2) for r in(.085,.120)];cy9(m,'matte',.050,.004,(x,y,.0125),(OR9,TQ9,YL9,RD9,GR9,BL9)[i],rx=pi/2,n=28);cy9(m,'black',.004,.005,(x,y,.013),(.9,.9,.9),rx=pi/2,n=8)
    return m
# ---------- kitchen
def cgbas(k=0,w=.80):   # base cabinet: steel box, corrugated doors, plank top
    m=M();d,h=.60,.90;b9(m,'black',w-.04,.09,d-.08,0,0,-.03,BK9);b9(m,'black',w,h-.13,d-.03,0,.09,-.015,(.09,.09,.095));z=d/2-.012
    if k:[(bx9(m,'gloss',w-.014,q-.010,.018,0,y,z-.006),bar(m,0,y+q-.045,z+.004,w*.42,mat='steel')) for y,q in((.10,.29),(.39,.24),(.63,.215))]
    else:
        for s in(-1,1):W=w/2-.008;x=s*w/4;corr9(m,'gloss',W-.05,.71,x,.120,z);[b9(m,'gloss',.028,h-.15,.024,x+a*(W/2-.014),.10,z-.004) for a in(-1,1)];[b9(m,'gloss',W-.05,.028,.024,x,y,z-.004) for y in(.10,h-.078)];bar(m,x-s*(W/2-.05),.60,z+.010,.14,vert=True,mat='steel')
    bx9(m,'pine',w,.040,d+.02,0,h-.040,.005,PN9);return m
def cgsnk():   # a washtub set in planks for a sink
    m=M();w,d,h=1.00,.60,.90;[pipe9(m,[(a*(w/2-.05),.004,b*(d/2-.06)),(a*(w/2-.05),h-.05,b*(d/2-.06))],.015) for a in(-1,1) for b in(-1,1)];slats9(m,w-.06,d-.08,.20,4,PN9);[pipe9(m,[(a*(w/2-.05),.19,-d/2+.06),(a*(w/2-.05),.19,d/2-.06)],.012,e=0) for a in(-1,1)]
    [b9(m,'pine',(w-.56)/2,.045,d,s*(w/2-(w-.56)/4),h-.045,0,PN9) for s in(-1,1)];[b9(m,'pine',.56,.045,.075,0,h-.045,q*(d/2-.0375),PN9) for q in(-1,1)];o=M();L(o,'steel',[(.20,-.17),(.235,-.05),(.262,.012),(.270,.020),(.262,.026),(.250,.010),(.222,-.055),(.190,-.160),(0,-.160)][::1],n=40,C=ZN9);L(o,'steel',[(0,-.172),(.20,-.172),(.235,-.05),(.262,.012)],n=40,C=ZN9);cy9(o,'black',.022,.004,(0,-.157,0),BK9,n=16);m.merge(o,(0,h,0))
    pipe9(m,[(-.05,h,-.255),(-.05,h+.26,-.255),(-.05,h+.26,-.10),(-.05,h+.20,-.10)],.012,'brass',CU9);[pipe9(m,[(x,h,-.255),(x,h+.06,-.255)],.010,'brass',CU9) for x in(-.17,.07)];[(ring(m,'gloss',.024,.005,(x,h+.075,-.255),RD9 if x<0 else BL9,n=16,q=6),pbx(m,'gloss',.044,.004,.006,(x,h+.075,-.255),RD9 if x<0 else BL9)) for x in(-.17,.07)];T(m,'black',[(0,h-.17,0),(0,.50,0),(0,.44,-.08),(0,.50,-.16),(0,.50,-.27)],.020,8,BK9,k=5)
    cy9(m,'steel',.105,.24,(-.30,.345,.0),ZN9,r2=.13,n=26);[ring(m,'steel',r,.006,(-.30,y,0),ZN9,n=26,q=5) for r,y in((.130,.465),)];crate9(m,.36,.24,.34,.22,.224,0,PN9,2);return m
def cgrng():   # a plain two-oven range in bright enamel
    m=M();w,d,h=.76,.64,.90;b9(m,'gloss',w,h-.12,d-.03,0,.08,-.015);[cy9(m,'black',.025,.08,(a*(w/2-.06),.04,b*(d/2-.08)),BK9,n=12) for a in(-1,1) for b in(-1,1)];bx9(m,'gloss',w-.02,.40,.022,0,.28,d/2-.024);b9(m,'black',w-.22,.21,.003,0,.35,d/2-.0125,(.05,.05,.055));bar(m,0,.635,d/2-.013,w*.66,mat='steel',o=.045,r=.009);bx9(m,'gloss',w-.02,.15,.022,0,.105,d/2-.024);bar(m,0,.215,d/2-.013,w*.40,mat='steel',o=.035,r=.008);b9(m,'black',w-.01,.105,.018,0,.715,d/2-.022,BK9)
    for i in range(5):x=(i-2)*.135;cy9(m,'steel',.024,.030,(x,.768,d/2+.002),ST9,rx=pi/2,n=18);pbx(m,'gloss',.005,.036,.006,(x,.768,d/2+.019),RD9)
    b9(m,'black',w,.024,d,0,h-.040,0,(.08,.08,.085))
    for x in(-.18,.18):
        for z in(-.15,.14):cy9(m,'black',.050,.014,(x,h-.010,z),(.16,.16,.165),n=20);ring(m,'black',.070,.006,(x,h-.008,z),BK9,n=22,q=5);[b9(m,'black',.24 if k else .012,.012,.012 if k else .24,x,h+.004,z,BK9) for k in(0,1)]
    b9(m,'gloss',w,.12,.03,0,h-.016,-d/2+.015);return m
def cgfri():   # a round-shouldered refrigerator painted in three bands
    m=M();w,d,h=.72,.66,1.72;BW(m,'gloss',w,h-.06,d-.06,(0,(h-.06)/2+.06,-.03),r=.055,seg=.12);b9(m,'black',w-.06,.06,d-.12,0,0,-.03,BK9)
    for y,hh in((.075,1.14),(1.225,.485)):BW(m,'gloss',w-.006,hh,.055,(0,y+hh/2,d/2-.032),r=.026,seg=.12)
    [pbx(m,'gloss',w-.05,.075,.002,(0,y,d/2-.0035),C) for y,C in((.78,WH9),(.70,YL9),(.62,TQ9))];[(T(m,'steel',[(-w/2+.085,y-l/2,d/2-.006),(-w/2+.085,y-l/2,d/2+.038),(-w/2+.085,y,d/2+.044),(-w/2+.085,y+l/2,d/2+.038),(-w/2+.085,y+l/2,d/2-.006)],.011,8,ST9)) for y,l in((1.03,.26),(1.42,.18))]
    for x,y,C,k in((.12,1.50,OR9,0),(.20,1.43,TQ9,0),(.06,1.38,YL9,0),(.17,1.02,RD9,0)):cy9(m,'gloss',.017,.008,(x,y,d/2),C,rx=pi/2,n=14)
    pbx(m,'paper',.11,.14,.0012,(.17,.955,d/2-.002),(.95,.94,.90));[pbx(m,'gloss',.05-.012*i,.004,.0016,(.165,.985-.022*i,d/2-.002),(TQ9,OR9,GR9)[i]) for i in range(3)];return m
def cgupr():   # two crates on the wall and a rail with cups
    m=M();[crate9(m,.46,.34,.30,x,.14,.15,C,2) for x,C in((-.235,PN9),(.235,TQ9))];pipe9(m,[(-.44,.10,.02),(-.44,.10,.14),(.44,.10,.14),(.44,.10,.02)],.009);[flg9(m,x,.10,.004,'z',.028) for x in(-.44,.44)]
    for i in range(5):x=-.32+.16*i;T(m,'steel',[(x,.112,.14),(x,.085,.148),(x,.070,.14)],.003,5,ST9);o=M();L(o,'gloss',[(0,0),(.034,0),(.038,.006),(.038,.076),(.040,.080),(.036,.080),(.034,.008),(0,.006)],n=18,C=(WH9,OR9,TQ9,YL9,WH9)[i]);T(o,'gloss',[(.037,.064,0),(.062,.058,0),(.062,.026,0),(.037,.018,0)],.004,6,(WH9,OR9,TQ9,YL9,WH9)[i],k=3);m.merge(o,(x-.0,.010,.14),rz=pi/2-.25) if 0 else m.merge(o,(x+.018,.012,.140),rz=.55)
    return m
def cgisl():   # kitchen island: a tool chest on wheels, a thick board on top, towel rail
    m=M();w,d,h=1.16,.62,.92;[cst9(m,a*(w/2-.10),b*(d/2-.09),.055) for a in(-1,1) for b in(-1,1)];b9(m,'gloss',w-.06,h-.18,d-.08,0,.126,0)
    for z in(1,-1):
        o=M();y=.14
        for q,n in((.24,2),(.19,2),(.15,3),(.13,3)):
            W=(w-.09)/n
            for i in range(n):x=-(w-.09)/2+W*(i+.5);bx9(o,'gloss',W-.012,q-.012,.016,x,y,d/2-.036);b9(o,'steel',W-.06,.018,.012,x,y+q-.034,d/2-.022,ST9)
            y+=q
        m.merge(o,(0,0,0),ry=0 if z>0 else pi)
    slats9(m,w+.02,d+.04,h-.055,5,PN9,.055,.0015);T(m,'steel',[(w/2-.03,h-.12,-.20),(w/2+.045,h-.12,-.20),(w/2+.045,h-.12,.20),(w/2-.03,h-.12,.20)],.009,7,ST9);b9(m,'cotton',.006,.34,.24,w/2+.056,h-.45,.02,(.90,.88,.80));[b9(m,'cotton',.007,.012,.242,w/2+.056,y,.02,OR9) for y in(.50,.53)];return m
def cghod():   # a hood made from a turned-over tub, steel duct above
    m=M();L(m,'steel',[(0,.30),(.19,.29),(.300,.05),(.312,0),(.325,0),(.325,.04),(.31,.06),(.20,.30),(.12,.34)],(0,0,.33),ZN9,n=40);ring(m,'gloss',.327,.012,(0,.02,.33),n=40,q=7);cy9(m,'steel',.090,.62,(0,.64,.33),ZN9,n=26);[ring(m,'steel',.091,.005,(0,y,.33),ST9,n=26,q=5) for y in(.40,.56,.72,.88)];b9(m,'black',.05,.05,.24,0,.20,.12,BK9) if 0 else [T(m,'black',[(s*.10,.24,0),(s*.10,.24,.12)],.010,6,BK9) for s in(-1,1)];[bul9(m,x,.05,.33,.024,1) for x in(-.12,.12)];return m
# ---------- things to eat and drink
def cgavo():   # toast with avocado, an egg, seeds
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.125,.014),(.128,.018),(.120,.018),(.075,.006),(0,.006)],n=36,C=WH9);g=rnd(3)
    for k,(x,z,r) in enumerate(((-.045,-.008,.25),(.050,.012,-.18))):
        o=M();t=np.linspace(0,2*pi,17)[:-1];slab(o,'bake' if 0 else 'matte',[(.042*np.cos(a)*(1+.06*np.cos(2*a)),.058*np.sin(a)*(1+.10*(np.sin(a)<-.3))) for a in t],.008,.014,(.66,.42,.20),.004);slab(o,'matte',[(.036*np.cos(a),.051*np.sin(a)) for a in t],.0215,.005,(.46,.60,.20),.003)
        [S(o,'matte',.008,(.026*np.cos(a)*g.rand(),.026,.038*np.sin(a)*g.uniform(.3,1)),(.52,.66,.26),sy=.4,n=6) for a in t[::2]]
        if k:S(o,'gloss',.027,(0,.027,.0),(.95,.94,.90),sy=.28,sx=1.05,n=14);S(o,'gloss',.012,(.002,.033,.0),(.94,.60,.10),sy=.55,n=10)
        else:[S(o,'gloss',.0085,(-.012+.022*(i%2),.030,-.026+.018*i),(.78,.12,.07),sy=.7,n=8) for i in range(4)]
        [pbx(o,'matte',.0025,.0016,.0035,(g.uniform(-.026,.026),.0282,g.uniform(-.04,.04)),(.12,.10,.08) if i%2 else (.86,.78,.6)) for i in range(16)];m.merge(o,(x,0,z),ry=r)
    [leaf(m,(.0,.012,.085),a,.5,.035,.016,(.16,.36,.10),.3,'oval',2,ns=2) for a in(.2,1.0,2.0,2.8)];return m
def cgtac():   # three tacos in a folded steel rack
    m=M();[beam(m,'steel',(-.12+.06*i+.004,.0 if i%2==0 else .045,0),(-.06+.06*i-.004,.045 if i%2==0 else 0,0),.10,.002,ZN9) for i in range(0)];b9(m,'pine',.30,.014,.15,0,0,0,PD9);g=rnd(8)
    for i in range(3):
        o=M();t=np.linspace(0,pi,11);Q=[(.062*np.cos(a),.060*np.sin(a)) for a in t]
        for s in(-1,1):q=M();upr(q,'matte',Q[::-1] if 0 else Q,-.0012,.0026,(.88,.68,.36),.0);o.merge(q,(0,0,s*.010),rx=s*.22)
        for j in range(26):a=g.uniform(.15,pi-.15);r=g.uniform(.052,.070);C=((.42,.24,.12),(.36,.56,.18),(.80,.18,.10),(.94,.90,.76),(.52,.20,.42))[j%5];pbx(o,'matte',g.uniform(.008,.016),g.uniform(.006,.010),g.uniform(.008,.016),(r*np.cos(a),r*np.sin(a),g.uniform(-.014,.014)),C)
        m.merge(o,((i-1)*.052,.016,0),ry=pi/2)
    [S(m,'matte',.014,(.122,.020,z),(.50,.68,.20),sy=.8,n=9) for z in(-.03,.02)];return m
def cgpou():   # coffee dripping through a paper cone into a glass jug
    m=M();b9(m,'pine',.17,.018,.15,0,0,0,PN9);[pipe9(m,[(s*.072,.018,-.055),(s*.072,.27,-.055)],.006,'brass',CU9) for s in(-1,1)];b9(m,'pine',.17,.014,.15,0,.262,-.0,PN9) if 0 else [b9(m,'pine',.17,.014,.040,0,.262,z,PN9) for z in(-.055,.055)];[b9(m,'pine',.040,.014,.070,x,.262,0,PN9) for x in(-.065,.065)]
    L(m,'ceramic',[(.014,.235),(.030,.262),(.058,.325),(.062,.327),(.060,.331),(.054,.326),(.026,.262)],n=28,C=WH9);L(m,'paper',[(.020,.262),(.060,.345),(.058,.345),(.018,.262)],n=24,C=(.90,.85,.74));cy9(m,'matte',.050,.004,(0,.322,0),(.20,.11,.06),n=22);L(m,'clear',[(0,.018),(.052,.018),(.060,.028),(.056,.085),(.034,.135),(.040,.160),(.037,.160),(.031,.134)],n=28);L(m,'gloss',[(0,.021),(.050,.021),(.056,.030),(.055,.066),(0,.066)],n=24,C=(.12,.055,.025));T(m,'clear',[(.050,.10,0),(.088,.105,0),(.086,.06,0),(.058,.045,0)],.005,6,k=3);T(m,'gloss',[(0,.235,0),(0,.15,0),(0,.066,0)],.0012,4,(.16,.08,.04));return m
def cgsmo():   # a purple smoothie bowl with rows of fruit and seeds
    m=M();L(m,'pine',[(0,0),(.035,0),(.070,.030),(.080,.058),(.077,.060),(.066,.034),(0,.012)],n=32,C=(.52,.34,.20));cy9(m,'gloss',.072,.006,(0,.049,0),(.42,.14,.34),n=30);g=rnd(5)
    [(cy9(m,'matte',.013,.005,(-.040+.021*i,.056,-.030+.004*abs(i-2)),(.94,.86,.60),n=12,rx=.25)) for i in range(5)];[S(m,'gloss',.0075,(-.044+.0145*i,.056,.002),(.18,.20,.42),n=7) for i in range(7)];[S(m,'matte',.0095,(-.036+.018*i,.056,.024),(.80,.12,.12),n=7) for i in range(5)];[pbx(m,'matte',.006,.003,.004,(g.uniform(-.03,.03),.0535,g.uniform(.038,.050)),(.86,.66,.36)) for _ in range(22)];[leaf(m,(.0,.054,-.008),a,.6,.022,.012,(.20,.46,.16),.3,'oval',2,ns=2) for a in(.4,2.4)];return m
def cgmug():   # four enamel mugs with dark rims
    m=M()
    for i,(x,z,a) in enumerate(((-.075,-.045,2.4),(.060,-.055,.6),(-.05,.060,3.4),(.070,.050,-.4))):o=M();C=(1,1,1) if i%2==0 else WH9;L(o,'gloss' if i%2==0 else 'enamel',[(0,0),(.038,0),(.042,.005),(.042,.076),(.040,.076),(.039,.006),(0,.006)],n=24,C=C);ring(o,'gloss',.0415,.0022,(0,.077,0),(.06,.08,.14),n=24,q=5);T(o,'gloss' if i%2==0 else 'enamel',[(.041,.062,0),(.070,.058,0),(.070,.024,0),(.041,.016,0)],.0045,6,C,k=3);m.merge(o,(x,0,z),ry=a)
    return m
def cglem():   # three jars of lemonade with straws
    m=M()
    for i,(x,z) in enumerate(((-.075,.01),(.010,-.045),(.075,.025))):
        L(m,'clear',[(0,0),(.034,0),(.038,.006),(.038,.094),(.031,.108),(.032,.126),(.030,.126),(.029,.108)],(x,0,z),n=22);cy9(m,'gloss',.0345,.076,(x,.044,z),((.96,.86,.44),(.94,.52,.42),(.96,.86,.44))[i],n=20);T(m,'paper',[(x-.012,.02,z),(x+.004,.09,z),(x+.022,.175,z)],.0032,6,(OR9,TQ9,RD9)[i]);cy9(m,'matte',.018,.004,(x+.030,.124,z),(.95,.80,.20),rz=pi/2-.1,n=16);[leaf(m,(x-.01,.100,z),a,.9,.030,.014,(.18,.44,.14),.4,'oval',2,ns=2) for a in(1.5,2.9,4.2)]
    return m
# ---------- bath
def cgtub():   # a steel stock tank as a bath
    m=M();w,d,h=1.56,.72,.60;n=40
    def ov(t,k):a=abs(np.cos(t))**.62*np.sign(np.cos(t));b=abs(np.sin(t))**.86*np.sign(np.sin(t));return a*(w/2-k),b*(d/2-k)
    A=np.linspace(0,2*pi,n+1);pr=[(0,.02),(0,.18),(-.014,.20),(0,.22),(0,.38),(-.014,.40),(0,.42),(0,h-.02),(-.012,h),(.010,h+.006),(.018,h-.01),(.018,.05)];V=np.array([(*ov(t,k),y) for k,y in pr for t in A])[:,[0,2,1]];F=[]
    for r in range(len(pr)-1):
        for j in range(n):a=r*(n+1)+j;b=a+1;F+=[(a,b,b+n+1),(a,b+n+1,a+n+1)]
    F=np.array(F);c=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if (c*V[F[0,0]]*[1,0,1]).sum()>0 else F[:,::-1];m.add('gloss',V,F,V[:,[0,1]],N=smooth(V,F));o=[ov(t,.016) for t in A[:-1]];slab(m,'steel',o,.04,.010,ZN9,.001);slab(m,'water' if 0 else 'gloss',[ov(t,.020) for t in A[:-1]],.40,.004,(.62,.78,.80),.0);[(b9(m,'pine',.10,.03,d-.10,x,0,0,PD9)) for x in(-.5,.5)]
    b9(m,'pine',.17,.020,d+.08,.16,h+.008,0,PN9);cush(m,.10,.035,.12,(.16,h+.046,.10),'cotton',C=WH9,puff=.008);cy9(m,'gloss',.022,.06,(.16,h+.058,-.12),OR9,n=14);x=-w/2-.06;[pipe9(m,[(x,.0,z),(x,.86,z)],.011,'brass',CU9) for z in(-.07,.07)];pipe9(m,[(x,.80,-.10),(x,.80,.10)],.011,'brass',CU9);pipe9(m,[(x,.80,0),(x+.20,.80,0),(x+.20,.73,0)],.011,'brass',CU9);[(ring(m,'gloss',.022,.005,(x,.885,z),RD9 if z<0 else BL9,n=14,q=6),pbx(m,'gloss',.004,.005,.042,(x,.885,z),RD9 if z<0 else BL9)) for z in(-.07,.07)];return m
def cgvan():   # a drum with a bowl on top for a washstand
    m=M();h=.80;R=.27;drum9(m,h,R);cy9(m,'pine',R+.030,.028,(0,h+.010,0),PN9,n=40);L(m,'steel',[(0,0),(.07,0),(.15,.055),(.175,.105),(.180,.108),(.172,.110),(.145,.062),(.065,.010),(0,.010)],(.0,h+.024,.045),ZN9,n=36);pipe9(m,[(0,h+.02,-.215),(0,h+.25,-.215),(0,h+.25,-.03),(0,h+.21,-.03)],.010,'brass',CU9);[(pipe9(m,[(s*.07,h+.02,-.215),(s*.07,h+.07,-.215)],.008,'brass',CU9),ring(m,'gloss',.019,.0045,(s*.07,h+.080,-.215),RD9 if s<0 else BL9,n=14,q=5),pbx(m,'gloss',.036,.004,.005,(s*.07,h+.080,-.215),RD9 if s<0 else BL9)) for s in(-1,1)];o=M();bx9(o,'black',.30,.34,.004,0,.28,0,BK9);[b9(o,'black',.022,.05,.014,-.145,y,.002,ST9) for y in(.30,.54)];S(o,'steel',.013,(.115,.45,.012),ST9,n=9);m.merge(o,(0,0,R+.004)) if 0 else None;pbx(m,'steel',.045,.012,.012,(0,.45,R+.010),ST9);T(m,'steel',[(-.07,.60,R+.004),(-.07,.60,R+.04),(.07,.60,R+.04),(.07,.60,R+.004)],.007,7,ST9);b9(m,'cotton',.12,.22,.006,0,.39,R+.048,WH9);return m
def cgtoi():   # white toilet, its tank boxed in old boards
    m=M();C=(.95,.95,.93);BW(m,'ceramic',.24,.37,.42,(0,.185,-.03),C,r=.06,seg=.08);t=np.linspace(0,2*pi,33)[:-1];Q=lambda a,b:[(a*np.cos(q),.055+b*np.sin(q)) for q in t];slab(m,'ceramic',Q(.185,.235),.31,.085,C,.03);slab(m,'gloss',Q(.186,.238),.397,.014,C,.006);slab(m,'pine',Q(.184,.236),.413,.018,PN9,.007);[b9(m,'pine',.42,.094,.20,0,.40+.097*i,-.265,PAL9[(0,8,5,3)[i]]) for i in range(4)];b9(m,'pine',.45,.022,.23,0,.788,-.262,PD9);cy9(m,'steel',.024,.012,(0,.814,-.262),ST9,n=18);b9(m,'ceramic',.20,.20,.16,0,.20,-.27,C);return m
def cgshw():   # shower lined with corrugated steel, a wide rose on copper pipe
    m=M();w,d,h=.96,.92,2.08;bx9(m,'matte',w,.07,d,0,0,0,(.52,.51,.49));slats9(m,w-.16,d-.16,.070,7,PN9,.018,.014);corr9(m,'gloss',w,h-.07,0,.07,-d/2+.026,n=13,a=.018);o=M();corr9(o,'gloss',d-.04,h-.07,0,.07,0,n=12,a=.018);m.merge(o,(-w/2+.026,0,.0),ry=pi/2);[b9(m,'black',.03,h-.05,.03,x,.06,z,BK9) for x,z in((-w/2+.015,-d/2+.015),(w/2-.015,-d/2+.015),(-w/2+.015,d/2-.015),(w/2-.015,d/2-.015))];[b9(m,'black',w,.03,.03,0,h,z,BK9) for z in(-d/2+.015,d/2-.015)];[b9(m,'black',.03,.03,d-.06,s*(w/2-.015),h,0,BK9) for s in(-1,1)];b9(m,'black',w-.0,h-.07,.010,0,.07,-d/2+.006,(.3,.3,.3));b9(m,'black',.010,h-.07,d-.03,-w/2+.006,.07,0,(.3,.3,.3))
    z=-d/2+.075;pipe9(m,[(0,1.02,z),(0,1.90,z),(0,1.90,z+.26),(0,1.86,z+.26)],.011,'brass',CU9);cy9(m,'brass',.11,.016,(0,1.85,z+.26),CU9,n=30);pipe9(m,[(-.09,1.02,z),(.09,1.02,z)],.012,'brass',CU9);[(ring(m,'gloss',.026,.006,(s*.10,1.02,z+.03),RD9 if s<0 else BL9,n=16,q=6,rx=pi/2),pbx(m,'gloss',.048,.006,.006,(s*.10,1.02,z+.03),RD9 if s<0 else BL9)) for s in(-1,1)];pbx(m,'clear',.010,h-.10,d-.08,(w/2-.015,h/2+.02,0),(1,1,1));return m
def cgtwl():   # a short ladder for towels
    m=M();H=1.62;o=M();[b9(o,'pine',.045,H,.030,s*.22,0,0,PD9) for s in(-1,1)];[cy9(o,'pine',.014,.42,(0,y,0),PN9,rz=pi/2,n=12) for y in(.24,.54,.84,1.14,1.44)]
    for y,l,C in((1.44,.52,WH9),(.84,.40,OR9)):[BW(o,'terry',.33,l*q,.016,(0,y+.012-l*q/2,z),C,r=.006,seg=.12) for z,q in((.022,1),(-.022,.8))];BW(o,'terry',.33,.018,.060,(0,y+.018,0),C,r=.008,seg=.12)
    m.merge(o,(0,.0,.13),rx=-.155);return m
# ---------- outside
def veg9(m,x,y,z,k,g):   # a small plant for a bed: lettuce, herb, flower, strawberry
    n=(9,16,8,9)[k];C=((.40,.58,.18),(.16,.36,.12),(.20,.42,.14),(.18,.40,.12))[k]
    for i in range(n):a=i*2.4;leaf(m,(x,y,z),a,g.uniform(.5,1.2),(.11,.085,.09,.10)[k],(.085,.030,.030,.055)[k],tuple(c*g.uniform(.8,1.2) for c in C),(.9,.3,.5,.9)[k],'oval',3 if k==0 else 2,ns=2)
    if k==2:[S(m,'matte',.017,(x+.05*np.cos(a),y+.085+.02*(i%2),z+.05*np.sin(a)),(OR9,YL9,(.86,.30,.40))[i%3],sy=.6,n=7) for i,a in enumerate(np.arange(5)*2*pi/5)]
    if k==3:[S(m,'gloss',.011,(x+.075*np.cos(a),y+.012,z+.075*np.sin(a)+.01),(.80,.10,.08),sy=1.25,n=7) for a in(.5,1.7,2.6)]
def cgpgr():   # a pallet hung up as a garden
    m=M();w,h=1.00,1.10;g=rnd(2);[b9(m,'pine',.045,h,.09,x,0,.045,PD9) for x in(-w/2+.03,0,w/2-.03)];n=8;[b9(m,'pine',w,h/n-.040,.018,0,h/n*i+.02,.099,tuple(c*(1+.1*np.sin(i*3)) for c in PN9)) for i in range(n) if i%2==0];b9(m,'black',w-.02,h-.02,.006,0,.01,.003,(.10,.09,.08))
    for r,y in enumerate((.115,.39,.665,.94)):b9(m,'soil',w-.06,.01,.08,0,y,.048,(.20,.13,.08));[veg9(m,-w/2+.10+.115*i,y+.005,.062+.022*(i%2),(i*3+r)%4,g) for i in range(8)]
    return m
def cgpla():   # three painted tires stacked, flowers on top
    m=M();[tire9(m,.004+.194*i,(.32,.30,.27)[i],.19,.16,C=C,mt='gloss') for i,C in enumerate((TQ9,(.86,.84,.77),OR9))];cy9(m,'soil',.19,.02,(0,.545,0),(.20,.13,.08),n=26);g=rnd(6);[veg9(m,.10*np.cos(a),.555,.10*np.sin(a),2 if i%2 else 1,g) for i,a in enumerate(np.arange(6)*pi/3)];veg9(m,0,.56,0,2,g);[leaf(m,(.13*np.cos(a),.56,.13*np.sin(a)),a,.4,.26,.045,(.24,.46,.20),1.9,'lance',4,ns=2) for a in np.arange(9)*2*pi/9+.2];return m
def cgpol():   # a round stock tank as a plunge pool, a wooden step
    m=M();R=1.10;h=.62;pr=[(0,.0),(R-.02,0),(R,.02),(R,.19),(R+.014,.205),(R,.22),(R,.39),(R+.014,.405),(R,.42),(R,h-.02),(R+.016,h-.005),(R+.010,h+.012),(R-.010,h+.010),(R-.014,h-.02),(R-.014,.02),(0,.02)];L(m,'gloss',pr,n=64);cy9(m,'gloss',R-.016,.004,(0,h-.075,0),(.30,.62,.66),n=60);[bx9(m,'pine',.62-.0*i,.20*(i+1),.24,0,0,R+.40-.24*i-.0,PN9) for i in range(2)]
    ring(m,'gloss',.24,.075,(-.42,h-.050,-.25),YL9,n=32,q=12);[(lambda a:pbx(m,'gloss',.10,.012,.155,(-.42+.24*np.cos(a),h+.022,-.25+.24*np.sin(a)),WH9))(a) for a in()];b9(m,'cotton',.34,.04,.10,R*.0+.62,h+.014,R*.86,OR9) if 0 else None;return m
def cgfpt():   # the drum of a washing machine as a fire basket
    m=M();R=.245;h=.40;y=.14;k=20;L(m,'steel',[(0,y),(R-.01,y),(R,y+.012),(R,y+h),(R+.008,y+h+.008),(R-.008,y+h+.008),(R-.012,y+h),(R-.012,y+.02),(0,y+.02)],n=36,C=(.46,.44,.42));[pbx(m,'glow',.012,.012,.012,((R-.003)*np.cos(a+(j%2)*pi/k),y+.06+.055*j,(R-.003)*np.sin(a+(j%2)*pi/k)),(.95,.45,.12)) for j in range(6) for a in np.arange(k)*2*pi/k];[T(m,'black',[(.21*np.cos(a),y+.02,.21*np.sin(a)),(.23*np.cos(a),.06,.23*np.sin(a)),(.27*np.cos(a),0,.27*np.sin(a))],.012,7,BK9) for a in np.arange(3)*2*pi/3]
    for i in range(5):a=i*1.26;T(m,'matte',[(.15*np.cos(a),y+h*.55,.15*np.sin(a)),(0,y+h*.75,0),(-.14*np.cos(a),y+h*.98,-.14*np.sin(a))],.026,7,(.20,.13,.09))
    [flames0(m,0,y+h*.72,z,.30) for z in(-.03,.05)];return m
def cglou():   # a low garden chair of pallet boards
    m=M();w=.70
    for s in(-1,1):beam(m,'pine',(s*(w/2-.03),.34,.40),(s*(w/2-.03),.03,-.46),.030,.085,PD9);b9(m,'pine',.030,.52,.085,s*(w/2+.002),0,.34,PD9);b9(m,'pine',.030,.52,.085,s*(w/2+.002),0,-.16,PD9);b9(m,'pine',.12,.022,.74,s*(w/2+.02),.52,.06,PN9)
    o=M();slats9(o,w-.06,.58,0,6,PN9,.020,.010);m.merge(o,(0,.245,.155),rx=-.335);o=M();[b9(o,'pine',.092,(.70,.78,.82,.82,.78,.70)[i],.020,(i-2.5)*.104,0,0,PAL9[(6,0,6,8,6,3)[i]]) for i in range(6)];[b9(o,'pine',w-.08,.05,.024,0,y,-.021,PD9) for y in(.12,.50)];m.merge(o,(0,.13,-.145),rx=-.42);return m
def cgrnb():   # a rain barrel on blocks with a brass tap
    m=M();[b9(m,'concr',.19,.19,.40,x,0,0,(.62,.61,.58)) for x in(-.16,.16)];b9(m,'pine',.56,.03,.56,0,.19,0,PD9);drum9(m,.88,.285,.22,mat='gloss');cy9(m,'black',.09,.006,(0,1.09,0),BK9,n=24);T(m,'steel',[(-.12,1.09,-.10),(-.12,1.30,-.16),(-.12,1.42,-.24)],.032,10,ZN9,k=3);pipe9(m,[(0,.34,.28),(0,.34,.36),(0,.31,.36)],.011,'brass',(.7,.5,.22));pbx(m,'brass',.05,.006,.010,(0,.372,.33),(.7,.5,.22));cy9(m,'brass',.006,.03,(0,.356,.33),(.7,.5,.22),n=8);return m
def cgbxp():   # raised bed of corrugated steel, full of vegetables
    m=M();w,d,h=1.50,.70,.46;[m.merge((lambda o:(corr9(o,'gloss',W,h-.03,0,0,0,a=.018),o)[1])(M()),p,ry=a) for W,p,a in((w-.05,(0,0,d/2-.02),0),(w-.05,(0,0,-d/2+.02),pi),(d-.05,(w/2-.02,0,0),pi/2),(d-.05,(-w/2+.02,0,0),-pi/2))];[bx9(m,'pine',.07,h-.01,.07,a*(w/2-.03),0,b*(d/2-.03),PD9) for a in(-1,1) for b in(-1,1)];[b9(m,'pine',w+.05,.028,.095,0,h-.028,b*(d/2-.02),PN9) for b in(-1,1)];[b9(m,'pine',.095,.028,d-.13,a*(w/2-.02),h-.028,0,PN9) for a in(-1,1)];b9(m,'soil',w-.08,.01,d-.08,0,h-.075,0,(.20,.13,.08));g=rnd(11);[veg9(m,-w/2+.17+.232*i,h-.065,-.20+.20*j,(0,3,1)[j] if i%2 else (0,2,1)[j],g) for i in range(6) for j in range(3)];return m
def cgfen():   # fence panel of boards in every color
    m=M();w,h=1.80,1.50;x=-w/2;g=rnd(9);i=0
    while x<w/2-.02:b=min(g.uniform(.085,.15),w/2-x);b9(m,'pine',b-.010,h*g.uniform(.86,1.0),.020,x+b/2,.05,.012,PAL9[(i*4)%11]);x+=b;i+=1
    [b9(m,'pine',w,.075,.032,0,y,-.014,PD9) for y in(.28,1.10)];[bx9(m,'pine',.08,h+.02,.08,s*(w/2-.04),0,-.070,PD9) for s in(-1,1)];return m
# ---------- small things
def cgrob():   # a robot of cans, bolts and a funnel
    m=M();cy9(m,'steel',.050,.11,(0,.175,0),ZN9,n=26);[ring(m,'steel',.0505,.0022,(0,y,0),ST9,n=26,q=5) for y in(.135,.155,.175,.195,.215)];cy9(m,'gloss',.036,.062,(0,.268,0),n=24);[(cy9(m,'brass',.010,.010,(s*.015,.276,.035),(.7,.5,.22),rx=pi/2,n=12),cy9(m,'black',.005,.004,(s*.015,.276,.041),BK9,rx=pi/2,n=8)) for s in(-1,1)];pbx(m,'steel',.026,.005,.004,(0,.254,.036),ST9);L(m,'steel',[(.036,.299),(.010,.330),(.007,.352),(0,.352)],n=20,C=ZN9);S(m,'gloss',.009,(0,.356,0),RD9,n=9)
    for s in(-1,1):cy9(m,'steel',.016,.075,(s*.026,.080,0),ST9,n=12);bx9(m,'black',.034,.018,.060,s*.027,.024-.024,.010,BK9);cy9(m,'black',.010,.03,(s*.026,.030,0),BK9,n=8);T(m,'steel',[(s*.050,.205,0),(s*.082,.195,.005),(s*.088,.150,.018)],.0075,7,ST9);[T(m,'steel',[(s*.088,.150,.018),(s*(.088+q*.012),.134,.022),(s*(.088+q*.006),.120,.024)],.0038,5,ST9) for q in(-1,1)];S(m,'brass',.013,(s*.052,.205,0),(.7,.5,.22),n=9)
    cy9(m,'gloss',.012,.004,(.018,.19,.050),RD9,rx=pi/2,n=12);cy9(m,'gloss',.008,.004,(-.015,.185,.050),YL9,rx=pi/2,n=12);return m
def cgbir():   # a birdhouse of old boards with a bottle-cap roof
    m=M();w=.16;[b9(m,'pine',w,.045,.012,0,.05+.047*i,.068,PAL9[(0,8,3,5)[i]]) for i in range(4)];b9(m,'pine',w-.01,.19,.120,0,.05,0,PN9);b9(m,'pine',w+.03,.014,.20,0,.036,.01,PD9);cy9(m,'black',.020,.002,(0,.175,.0755),(.03,.025,.02),rx=pi/2,n=20);cy9(m,'pine',.004,.05,(0,.130,.092),PD9,rx=pi/2,n=8);o=M();upr(o,'pine',[(-.078,0),(.078,0),(0,.075)],-.066,.140,TQ9,.002);m.merge(o,(0,.238,0));[beam(m,'steel',(0,.322,0) if 0 else (s*.001,.322,.005),(s*.118,.222,.005),.21,.004,ZN9) for s in(-1,1)] if 0 else None
    for s in(-1,1):o=M();pbx(o,'pine',.142,.008,.20,(s*.068,0,0),PD9);[cy9(o,'gloss',.017,.004,(s*(.022+.034*i),.006+.002*(i%2),-.080+.032*j),PAL9[(i*3+j*2)%11],n=10) for i in range(4) for j in range(6)];m.merge(o,(0,.322,.005),rz=-s*.765)
    cy9(m,'steel',.010,.036,(0,.018,0),ST9,n=8) if 0 else None;return m
def cgcan():   # paint cans, brushes in one of them
    m=M()
    for x,z,C,h in((-.09,0,TQ9,.13),(.07,.03,YL9,.13),(.0,-.115,OR9,.10)):cy9(m,'steel',.060,h,(x,h/2,z),ZN9,n=26);cy9(m,'gloss',.0608,h*.62,(x,h*.48,z),C,n=26);ring(m,'steel',.058,.004,(x,h,z),ST9,n=26,q=5);cy9(m,'gloss',.054,.002,(x,h+.0008,z),C if h<.12 else (.12,.12,.12),n=22);T(m,'steel',[(x-.061,h*.8,z),(x-.03,h*.45,z+.064),(x+.03,h*.45,z+.064),(x+.061,h*.8,z)],.0018,4,ST9,k=4)
    for i,(a,b) in enumerate(((.2,.16),(2.2,.22),(4.2,.18))):o=M();cy9(o,'pine',.0055,.14,(0,.07,0),(PN9,RD9,PN9)[i],n=8);b9(o,'steel',.026,.026,.010,0,.14,0,ST9);b9(o,'matte',.026,.040,.009,0,.166,0,(.80,.70,.52));m.merge(o,(-.09+.022*np.cos(a),.06,.022*np.sin(a)),rz=-b*np.cos(a),rx=b*np.sin(a))
    return m
def cgbks():   # a slatted crate of records for the floor
    m=M();w,d,h=.40,.34,.30;[b9(m,'pine',w,.075,.012,0,.008+.095*i,s*(d/2-.006),PN9) for i in range(3) for s in(-1,1)];[b9(m,'pine',.012,h-.01,d-.024,s*(w/2-.006),.004,0,PD9) for s in(-1,1)];b9(m,'pine',w-.03,.012,d-.03,0,0,0,PD9);n=22
    for i in range(n):o=M();pbx(o,'paper',.315,.315,.0045,(0,.1575,0),PAL9[(i*5)%11]);i==n-1 and (pbx(o,'paper',.24,.24,.0006,(0,.1575,.0026),WH9),cy9(o,'paper',.075,.0008,(0,.1575,.0033),OR9,rx=pi/2,n=24),pbx(o,'paper',.24,.03,.0008,(0,.07,.0033),TQ9));m.merge(o,(0,.014,-d/2+.040+(d-.075)*i/n),rx=-.10-.07*i/n)
    return m
def cgbik():   # a bicycle hung up on the wall
    m=M();Rw=.31;C=(1,1,1);z=.13;bb=(-.02,.0);hr=(-.43,.02);hf=(.55,.02);st=(-.16,.50);hd=(.36,.46);h2=(.40,.34)
    for x,y in(hr,hf):o=M();wheel9(o,Rw,sp=20);m.merge(o,(x,y,z))
    P=lambda q,dz=0:(q[0],q[1],z+dz)
    for a,b,r in((bb,st,.014),(bb,h2,.016),(st,hd,.013),(hd,h2,.018)):T(m,'gloss',[P(a),P(tuple((np.array(a)+b)/2)),P(b)],r,9,C)
    for s in(-1,1):[T(m,'gloss',[P(a,s*.012),P(tuple((np.array(a)+hr)/2),s*.035),P(hr,s*.050)],.008,7,C) for a in(bb,(-.13,.42))];T(m,'gloss',[P(h2,s*.02),P((.45,.18),s*.042),P(hf,s*.050)],.009,7,C)
    T(m,'steel',[P(st),P((-.175,.545)),P((-.19,.60))],.012,8,ST9);L_=[(-.31,.0),(-.29,.055),(-.20,.050),(-.08,.012),(-.07,0),(-.08,-.012),(-.20,-.050),(-.29,-.055)];slab(m,'leather',[(a,b) for a,b in L_],0,.032,RB9,.010) if 0 else None;o=M();slab(o,'leather',L_,0,.034,RB9,.012);m.merge(o,(0,.60,z));T(m,'steel',[P(hd),P((.345,.52)),P((.40,.545))],.011,8,ST9);T(m,'steel',[(.42,.555,z-.115),(.40,.547,z-.06),(.40,.545,z),(.40,.547,z+.06),(.42,.555,z+.20)][:0]or[(.36,.565,z-.12),(.40,.555,z-.06),(.40,.545,z),(.40,.555,z+.06),(.36,.565,z+.12)],.010,8,ST9,k=4);[T(m,'rubber',[(.375,.561,z+s*.10),(.345,.568,z+s*.125)],.014,8,RU9) for s in(-1,1)]
    cy9(m,'steel',.085,.004,(bb[0],bb[1],z+.035),ST9,rx=pi/2,n=30);cy9(m,'steel',.035,.006,(hr[0],hr[1],z+.035),ST9,rx=pi/2,n=16);[T(m,'black',[(bb[0],s*.084,z+.035),((bb[0]+hr[0])/2,s*.060+.01,z+.035),(hr[0],hr[1]+s*.035,z+.035)],.003,4,BK9) for s in(-1,1)];[(T(m,'steel',[(bb[0],0,z+s*.045),(bb[0]+s*.08,-s*.07,z+s*.052),(bb[0]+s*.12,-s*.11,z+s*.058)],.008,7,ST9),b9(m,'rubber',.085,.018,.055,bb[0]+s*.12,-s*.11-.009,z+s*.090,RU9)) for s in(-1,1)]
    [(b9(m,'pine',.07,.10,.018,x,.40,.009,PD9),T(m,'black',[(x,.44,.01),(x,.44,z+.03),(x,.475,z+.045)],.009,7,BK9)) for x in(-.05,.20)];return m
def cgdor(n=0,op=False):   # a steel door with a round window and heavy hinges
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.044
    def lf(o,s):
        c=s*w/2;g=w-.004;R=min(.135,g*.28);y0=1.50;a=np.linspace(0,2*pi,33)
        for z in(-1,1):   # the sheet with a round hole: four pieces about the window
            q=M();k=32;th=np.linspace(0,2*pi,k+1)[:-1];b=y0-R-.07;tp=y0+R+.07;pbx(q,'gloss',g,b,.002,(0,b/2,t/2-.001),(1,1,1));pbx(q,'gloss',g,H-tp,.002,(0,(H+tp)/2,t/2-.001),(1,1,1));hw=g/2;hh=R+.07;O_=np.array([(x_,y_) for x_,y_ in [(np.cos(u),np.sin(u)) for u in th]]);sc=1/np.maximum(np.abs(O_[:,0])/hw,np.abs(O_[:,1])/hh);co=[(np.arctan2(hh,hw)),pi-np.arctan2(hh,hw),pi+np.arctan2(hh,hw),2*pi-np.arctan2(hh,hw)];th=np.sort(np.r_[th,co]);O_=np.c_[np.cos(th),np.sin(th)];sc=1/np.maximum(np.abs(O_[:,0])/hw,np.abs(O_[:,1])/hh);k=len(th);V=np.r_[np.c_[O_*sc[:,None]+[0,y0],np.full(k,t/2)],np.c_[O_*(R+.038)+[0,y0],np.full(k,t/2)],np.c_[O_*R+[0,y0],np.full(k,t/2)]];j=np.arange(k);j2=(j+1)%k;F=np.r_[np.c_[j,j2,j2+k],np.c_[j,j2+k,j+k],np.c_[j+k,j2+k,j2+2*k],np.c_[j+k,j2+2*k,j+2*k]];q.add('gloss',V,F,V[:,:2],N=np.tile((0,0,1.),(3*k,1)))
            ring(q,'steel',R+.008,.012,(0,y0,t/2+.002),ST9,n=36,q=7,rx=pi/2);[S(q,'steel',.006,((R+.010)*np.cos(u),y0+(R+.010)*np.sin(u),t/2+.012),ZN9,n=6) for u in np.arange(8)*pi/4+pi/8]
            for y,hh in((.30,.36),(.76,.36)):bx9(q,'gloss',g-.18,hh,.010,0,y,t/2-.002)
            pbx(q,'steel',g-.04,.20,.003,(0,.13,t/2+.001),(.52,.53,.54));o.merge(q,(c,0,0),ry=0 if z>0 else pi)
        cy9(o,'clear',R+.004,.008,(c,y0,0),rx=pi/2,n=30);L(q:=M(),'gloss',[(R,-t/2),(R,t/2)][::-1],n=32);o.merge(q,(c,y0,0),rx=pi/2);[pbx(o,'gloss',.002,H,t,(c+e*(g/2-.001),H/2,0),(1,1,1)) for e in(-1,1)];pbx(o,'gloss',g,.002,t,(c,H-.001,0),(1,1,1))
        [(b9(o,'steel',.10,.030,.006,s*.054,y,z*(t/2+.002),ST9)) for y in(.28,1.10,1.88) for z in(-1,1)];hx=c+s*(w/2-.065);[(b9(o,'black',.034,.20,.006,hx,.94,z*(t/2+.003),BK9),T(o,'steel',[(hx,1.04,z*(t/2+.004)),(hx,1.04,z*(t/2+.048)),(hx-s*.105,1.04,z*(t/2+.050))],.009,8,ST9)) for z in(-1,1)]
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.062)[i%2])
        lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
KM39={};DN='Upcycled';_t=' container house reused recycled'
def a9(g,rows,kind='f'):add12(DN,g,[(r[0],r[1],r[2]+_t,wd9(r[3],len(r)>4),*r[4:]) for r in rows],kind)
a9('Seating',[('cg_sof','Pallet sofa on wheels','couch three seat cushions denim',cgsof,FB9),('cg_lov','Pallet loveseat on wheels','two seat sofa cushions denim',lambda:cgsof(2),FB9),('cg_cor','Corner for the pallet sofa','sectional cushions',cgcor,FB9),('cg_arm','Armchair cut from a steel drum','barrel easy chair denim cushion',cgarm,DR9),('cg_tir','Ottoman of a tire and rope','pouf footstool jute round',cgtir),('cg_dst','Drum stool with a denim seat','barrel low round',cgdst,DR9),('cg_dsh','Tall drum stool with a denim seat','barrel bar counter round',lambda:cgdst(1),DR9),('cg_cha','Chair of pipe and painted boards','dining stripes',cgcha),('cg_bar','Bar stool with a tractor seat','counter steel',cgbar,DR9),('cg_skb','Bench of three skateboards','seat pipe hall',cgskb)])
a9('Seating',[('cg_swg','Tire swing on ropes','hanging play porch',cgswg)],'c')
a9('Soft things',[('cg_pil','Pillow sewn from old jeans','cushion denim pocket',cgpil,['#5d7a9c','#8fa9c2','#33425a','#c9d3da'])])
a9('Tables',[('cg_cof','Pallet coffee table with a glass top','low wheels',cgcof),('cg_drt','Side table on half a drum','barrel end table round',cgdrt,DR9),('cg_din','Dining table made from an old door','trestles glass top',cgdin,['#8fb3b5','#ece9e0','#c8673a','#e0b45a','#7d8791','#c9a583']),('cg_sui','Side table of two suitcases','end table travel leather',cgsui),('cg_twr','Two tires with a glass top','coffee table round low',cgtwr),('cg_dsk','Desk on two file cabinets','drawers scaffold board study',cgdsk,DR9)])
a9('Storage',[('cg_crs','Wall of stacked crates','bookcase shelves cubbies wood',cgcrs),('cg_cr4','Four stacked crates','low bookcase shelves cubbies wood',lambda:cgcrs(1)),('cg_lad','Ladder with shelves','bookcase plant stand planks',cglad),('cg_lok','Three school lockers','steel cabinet closet hall',cglok,DR9),('cg_lk1','One school locker','steel cabinet closet hall',lambda:cglok(1),DR9),('cg_drd','Bottle cabinet in a drum','barrel bar glasses',cgdrd,DR9),('cg_tch','Tool chest dresser','drawers steel wheels bedroom',cgtch,DR9),('cg_nst','Nightstand of two crates','bedside wheels',cgnst),('cg_clo','Open closet of pipe and planks','wardrobe clothes rack shirts shelves',cgclo),('cg_rec','Crate of records','vinyl albums music',cgbks)])
a9('Storage',[('cg_skw','Skateboard shelf','deck pipe brackets',cgskw,DR9),('cg_peg','Tool wall','pegboard hammer saw wrenches workshop garage',cgpeg),('cg_drw','Three old drawers as shelves','box shelf painted',cgdrw)],'w')
a9('Beds',[('cg_bed','Pallet bed with a board headboard','queen low platform painted planks',cgbed,FB9),('cg_bd2','Single pallet bed','twin low platform painted planks',lambda:cgbed(.98),FB9),('cg_day','Swinging daybed on ropes','hanging porch swing pallet',cgday,FB9)])
a9('Heating and cooling',[('cg_stv','Wood stove made from a drum','barrel fireplace flue',cgstv)])
a9('Lamps',[('cg_jar','Five jars on a board','pendant ceiling glass kitchen island',cgjar),('cg_jr3','Three jars on a board','pendant ceiling glass',lambda:cgjar(3)),('cg_btl','Chandelier of colored bottles','pendant ceiling glass green blue amber',cgbtl),('cg_whl','Bicycle wheel chandelier','pendant ceiling spokes bulbs',cgwhl),('cg_col','Colander pendant','ceiling kitchen enamel',cgcol,DR9),('cg_cei','Two jars close to the ceiling','flush mount hall bath',cgcei)],'c')
a9('Lamps',[('cg_hed','Headlamp on a pipe','sconce car light',cghed,DR9),('cg_str','String of bulbs','festoon party patio deck',cgstr)],'w')
a9('Lamps',[('cg_tri','Tripod floor lamp','film stage light standing',cgtri,DR9),('cg_tbx','Toolbox lamp','table desk bedside',cgtbx,DR9),('cg_bot','Green bottle lamp','table bedside glass',cgbot,DR9)])
a9('Wall art',[('cg_clk','Bicycle wheel clock','spokes hands',cgclk,DR9),('cg_mir','Mirror in a tire','looking glass round rope',cgmir),('cg_sun','Sunburst of old boards','starburst wood painted',cgsun),('cg_hub','Three wheel covers','hubcaps steel car',cghub),('cg_plk','Hills and sea in colored boards','landscape wood mosaic sun',cgplk),('cg_rcd','Six records','vinyl music',cgrcd)],'w')
a9('Kitchen',[('cg_bas','Cabinet with corrugated doors','base cupboard plank counter',cgbas,DR9),('cg_bs2','Steel drawers with a plank top','base cabinet counter',lambda:cgbas(1),DR9),('cg_snk','Washtub sink in a plank counter','basin copper tap pipe legs',cgsnk),('cg_rng','Bright enamel range','stove oven cooker gas',cgrng,DR9),('cg_fri','Refrigerator with painted stripes','fridge round corners magnets',cgfri,DR9),('cg_isl','Tool chest island','counter drawers wheels towel rail',cgisl,DR9)])
a9('Kitchen',[('cg_upr','Two crates with a cup rail','upper shelf mugs hooks',cgupr),('cg_hod','Washtub range hood','vent duct zinc',cghod,DR9)],'w')
a9('Food',[('cg_avo','Avocado toast','egg tomatoes breakfast brunch',cgavo),('cg_tac','Three tacos','lime lunch dinner',cgtac),('cg_smo','Smoothie bowl','berries banana granola breakfast',cgsmo),('cg_lem','Lemonade in jars','drinks straws mint',cglem)])
a9('Dishes',[('cg_mug','Four enamel mugs','cups camping coffee',cgmug,DR9),('cg_pou','Pour-over coffee stand','dripper jug copper wood',cgpou)])
a9('Bathroom',[('cg_tub','Stock tank bathtub','steel trough copper tap',cgtub,['#c4c8ca','#1f7f86','#c8472a','#e0a52c','#ece9e0','#3a3d40']),('cg_van','Washstand on a drum','sink vanity basin barrel copper tap',cgvan,DR9),('cg_toi','Toilet with a painted board tank','water closet',cgtoi),('cg_shw','Corrugated steel shower','copper pipe rose slatted floor',cgshw,['#c4c8ca','#1f7f86','#c8472a','#e0a52c','#ece9e0','#3a3d40']),('cg_twl','Ladder with towels','rack bath leaning',cgtwl)])
a9('Garden',[('cg_pla','Planter of three painted tires','flowers stacked',cgpla),('cg_pol','Stock tank pool','plunge swim ring round steel summer',cgpol,['#c4c8ca','#1f7f86','#ece9e0','#c8472a']),('cg_fpt','Fire basket from a washing machine','fire pit drum flames patio',cgfpt),('cg_lou','Low chair of pallet boards','garden lounge deck patio',cglou),('cg_rnb','Rain barrel with a tap','drum water downspout',cgrnb,DR9),('cg_bxp','Raised bed of corrugated steel','vegetables lettuce strawberries planter',cgbxp,['#c4c8ca','#1f7f86','#c8472a','#8a5a3a']),('cg_bir','Birdhouse with a bottle-cap roof','bird box painted',cgbir)])
a9('Garden',[('cg_pgr','Hanging pallet garden','herbs flowers strawberries vertical planter',cgpgr)],'w')
a9('Fences',[('cg_fen','Fence panel of painted boards','colors privacy',cgfen)])
a9('Little things',[('cg_rob','Robot made of cans','sculpture funnel bolts',cgrob,DR9),('cg_can','Paint cans and brushes','art studio workshop',cgcan)])
a9('Outdoor sports',[('cg_bik','Bicycle on wall hooks','bike hanging hall storage',cgbik,DR9)],'w')
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drcn'+x_+('_o' if o_ else ''),'Steel door with a round window' if not(j_ or o_) else '','porthole container house industrial doorway door' if not(j_ or o_) else '','d','Doors',OO(cgdor,j_,bool(o_)),DR9))
for _m,_l in(('linen','sof lov cor bed bd2 day'),('denim','pil'),('matte','din')):KM39.update({'cg_'+i:_m for i in _l.split()})
KM39.update({'cg_'+i:'gloss' for i in 'arm dst dsh bar drt dsk lok lk1 drd tch skw col hed tri tbx bot clk bas bs2 rng fri isl hod mug tub van shw pol rnb bxp rob bik'.split()});KM39.update({'drcn'+x_+o_:'gloss' for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(cg_jar=(0,2.0),cg_jr3=(0,1.6),cg_btl=(0,2.0),cg_whl=(0,2.0),cg_col=(0,1.4),cg_cei=(0,1.4),cg_hed=(0,.8),cg_str=(0,.9),cg_tri=(0,1.1),cg_tbx=(0,.8),cg_bot=(0,.7),cg_stv=(0,.5),cg_fpt=(0,.7))
