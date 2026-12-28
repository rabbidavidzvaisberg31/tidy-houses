"""For camping in style: canvas doors that tie back, a curtain for a doorway, a bed under cotton drapes, strings of bulbs, lanterns, a sheepskin, small flags (kit2's namespace, after kit76). Our own designs."""
K78=len(KIT12);PO8=(.80,.60,.40);CV8=(.93,.90,.84);_k8='glamping safari bell tent canvas camping'
def _fold8(m,mat,C,top,bot,y0,y1,z=0.,amp=.03,n=9,q=26,cut=None,th=.004,waist=None,ph=0.,k_=5):   # cloth hanging in folds: top, bot = (from, to) across; waist = (height, from, to) where a cord draws it together
    P=[]
    for i in range(q):
        v=i/(q-1);y=y1+(y0-y1)*v;a,b=[top[k]+(bot[k]-top[k])*v for k in(0,1)]
        if waist:
            u=(y-waist[0]);w=np.exp(-(u/(.30 if u>0 else .26))**2);a,b=a+(waist[1]-a)*w,b+(waist[2]-b)*w
        P.append([(a+(b-a)*s,y+(cut(s)*v if cut else 0),z+amp*np.sin(2*pi*n*s+ph+.5*np.sin(3*v))*(.55+.45*v)) for s in np.linspace(0,1,n*k_+1)])
    sheet7(m,mat,np.array(P),C,th)
def cdoor8(n,op,mat='canvas'):   # two flaps of canvas in a rope-bound opening; open: drawn aside and tied
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=mat=='linen';z=.010
    if L_:T(m,'oak',[(-W/2-.05,H-.055,.05),(W/2+.05,H-.055,.05)],.014,10,PO8);[S(m,'oak',.026,(s*(W/2+.055),H-.055,.05),PO8,n=12) for s in(-1,1)];z=.05
    top=H-.012 if not L_ else H-.055
    for s in(-1,1):
        if op:
            a=W/2-(.13 if n==0 else .19 if n==1 else .30);_fold8(m,mat,(1,1,1),(s*(W/2-.004),s*(a-.05)),(s*(W/2-.004),s*(a-.02)),.03,top,z,.026 if not L_ else .022,4 if n==0 else 5+2*n,30,waist=(1.02,s*(W/2-.012),s*(W/2-.085-.02*n)))
            for e in(-1,1):T(m,'cord',[(s*(W/2+.004),1.05,z+e*.030),(s*(W/2-.05),1.015,z+e*.042),(s*(W/2-.098-.02*n),1.02,z+e*.012)],.0075,6,RP1,k=4)
            T(m,'cord',[(s*(W/2-.098-.02*n),1.02,z+.012),(s*(W/2-.10-.02*n),1.02,z-.012)],.0075,6,RP1);T(m,'cord',[(s*(W/2-.05),1.015,z+.044),(s*(W/2-.058),.90,z+.050),(s*(W/2-.050),.82,z+.050)],.006,6,RP1,k=3);S(m,'cord',.013,(s*(W/2-.050),.815,z+.050),RP1,n=8)
        else:
            _fold8(m,mat,(1,1,1),(s*(W/2-.004),s*(-.03 if s>0 else .0)),(s*(W/2-.004),s*(-.03 if s>0 else .0)),.012,top,z+(.008 if s>0 else -.008),.006 if not L_ else .018,3+2*n if not L_ else 7+4*n,22,ph=1. if s>0 else 0.)
    if not op and not L_:   # wooden toggles through loops of cord, both sides
        for y in(.34,.78,1.22,1.66):
            for e in(1,-1):cX(m,'oak',.010,.075,-.005,y,z+e*.030,PO8,n=9);T(m,'cord',[(-.075,y,z+e*.020),(-.03,y+.014,z+e*.032),(.012,y,z+e*.036),(-.03,y-.014,z+e*.032),(-.075,y,z+e*.020)],.004,5,RP1,k=3)
        T(m,'cord',[(-.03,.02,z+.018),(-.03,H-.02,z+.018)],.004,4,RP1)
    if not L_:   # the opening is bound with a rolled hem and rope
        for e in(-1,1):T(m,'cord',[(-W/2+.002,.01,e*.030),(-W/2+.002,H-.006,e*.030),(W/2-.002,H-.006,e*.030),(W/2-.002,.01,e*.030)],.0085,6,RP1)
    return m
def bed8(w=1.60,l=2.05,H=2.12):   # a low bed among four poles, cotton drapes tied to each
    m=M();h=.30;pts=[(s*(w/2+.06),t*(l/2+.05)) for s in(-1,1) for t in(-1,1)]
    for x,z in pts:limb(m,'oak',[(x,0,z),(x+.006,H*.5,z),(x,H,z)],[.056,.050,.046],None,PO8,k=4,n=10);[lash1(m,(x,y,z),(0,1,0),.026,4,.010) for y in(h-.04,H-.06)]
    for t in(-1,1):limb(m,'oak',[(-w/2-.17,H-.06,t*(l/2+.05)+.0),(w/2+.17,H-.06,t*(l/2+.05))],.042,None,PO8,k=0,n=9);limb(m,'oak',[(-w/2-.10,h-.04,t*(l/2+.05)),(w/2+.10,h-.04,t*(l/2+.05))],.055,None,PO8,k=0,n=9)
    for s in(-1,1):limb(m,'oak',[(s*(w/2+.06),H-.10,-l/2-.17),(s*(w/2+.06),H-.10,l/2+.17)],.042,None,PO8,k=0,n=9);limb(m,'oak',[(s*(w/2+.06),h-.08,-l/2-.05),(s*(w/2+.06),h-.08,l/2+.05)],.055,None,PO8,k=0,n=9)
    for z in np.linspace(-l/2+.1,l/2-.1,7):BW(m,'oak',w+.05,.02,.11,(0,h-.035,z),PO8,r=.004)
    # the drapes: a slack roof, a gathered back, four bunches tied at the corners
    u,v=np.linspace(0,1,17),np.linspace(0,1,9);sheet7(m,'linen',np.array([[(-(w/2+.10)+(w+.20)*b,H-.03-.13*np.sin(pi*a*2)**2-.03*np.sin(pi*b),-(l/2+.08)+(l+.16)*a) for b in v] for a in u]),(.97,.955,.92),.003)
    _fold8(m,'linen',(.97,.955,.92),(-w/2-.02,w/2+.02),(-w/2-.02,w/2+.02),.06,H-.07,-l/2-.05,.022,13,9,k_=4)
    for x,z in pts:
        s=1 if x>0 else -1;t=1 if z>0 else -1;o=M();_fold8(o,'linen',(.97,.955,.92),(-.02,.24 if t>0 else .20),(-.02,.17),.05,H-.10,0,.024,4,18,waist=(.98,-.03,.045),k_=4);T(o,'cord',[(-.045,.98,.0),(0,.98,.038),(.055,.98,.0),(0,.98,-.038),(-.045,.98,.0)],.007,6,RP1,k=4)
        m.merge(o,(x-s*0.0,0,z),ry=(pi/2 if t>0 else -pi/2))
    # mattress, linen, a woven throw, pillows
    BW(m,'linen',w-.02,.20,l-.04,(0,h+.075,0),(.93,.91,.86),r=.045,seg=.1);BW(m,'linen',w+.02,.075,l*.74,(0,h+.185,l*.125),(.95,.93,.88),r=.035,seg=.07,puff=.018);BW(m,'knit',w+.04,.03,.62,(0,h+.225,l/2-.40),(.72,.44,.28),r=.014,seg=.06,puff=.006)
    for k in range(27):x=-(w/2+.0)+(w)*k/26;T(m,'cord',[(x,h+.22,l/2-.09),(x+.004,h+.205,l/2-.035)],.0035,4,(.80,.52,.34))
    for x in(-w*.25,w*.25):o=M();BW(o,'linen',.68,.17,.44,(0,0,0),(.98,.97,.94),r=.08,seg=.05,puff=.03);m.merge(o,(x,h+.30,-l/2+.27),rx=.50)
    for x,C in((-w*.20,(.55,.60,.44)),(w*.20,(.78,.52,.30))):o=M();BW(o,'cotton',.46,.13,.40,(0,0,0),C,r=.06,seg=.05,puff=.03);m.merge(o,(x,h+.35,-l/2+.52),rx=.95)
    return m
def _bulb8(m,x,y,z,k=1.):cY(m,'black',.011*k,.032*k,x,y-.034*k,z,DK6,n=8);S(m,'glow',.023*k,(x,y-.056*k,z),(1.,.80,.50),sy=1.3,n=9)
def lit8(W=3.4,c=False):   # bulbs on a cord in three swags
    m=M();y0=0. if c else .14;P=[]
    for k in range(3):P+=[(-W/2+W*(k+t)/3,y0-.02-.24*4*t*(1-t),0 if c else .03) for t in np.linspace(0,1,10)[:-1]]
    P.append((W/2,y0-.02,0 if c else .03));T(m,'black',P,.0045,5,DK6)
    for k in range(4):x=-W/2+W*k/3;(T(m,'brass',[(x,0,0),(x,-.028,0)],.004,5,BS6) if c else (cZ(m,'brass',.010,.036,x,y0-.012,.002,BS6,n=9),S(m,'brass',.014,(x,y0-.012,.04),BS6,n=9)))
    for i in range(1,len(P)-1,2):_bulb8(m,*P[i])
    return m
def bunt8(W=2.8,n=11):   # small pointed flags of printed cotton on a cord
    m=M();f=lambda t:(-W/2+W*t,.13-.20*4*t*(1-t),.016);T(m,'cord',[f(t) for t in np.linspace(0,1,17)],.005,5,RP1);CC=((.78,.40,.26),(.93,.90,.82),(.52,.58,.42),(.88,.68,.34),(.93,.90,.82),(.38,.50,.56))
    for i in range(n):
        a,b=np.array(f((i+.12)/n)),np.array(f((i+.88)/n));c=(a+b)/2-np.array([0,.22,0]);g=np.linspace(0,1,7);P=np.array([[tuple((a+(b-a)*(.5+(s-.5)*(1-.96*v)))*(1-v)+(c+(b-a)*(s-.5)*.04)*v+np.array([0,0,.010*np.sin(v*3+i)])) for s in np.linspace(0,1,5)] for v in g]);sheet7(m,'cotton',P,CC[i%6],.003)
    [cZ(m,'brass',.009,.02,s*W/2,.13,.0,BS6,n=8) for s in(-1,1)];return m
def lan8():   # three brass and glass lanterns of different heights, candles lit
    m=M()
    for x,z,h,r in((-.15,-.05,.46,.085),(.13,-.09,.34,.075),(.02,.14,.24,.068)):
        y=.018;[b8(m,'brass',2*r,.014,2*r,x,q,z,BS6,r=.003) for q in(.010,h-.075)];cY(m,'brass',.010,.012,x,0,z,BS6,n=8)
        for a in(-1,1):
            for b in(-1,1):cY(m,'brass',.0045,h-.088,x+a*(r-.007),.012,z+b*(r-.007),BS6,n=6)
        for a,b in((0,1),(0,-1),(1,0),(-1,0)):b8(m,'clear',2*r-.018 if a==0 else .002,h-.095,2*r-.018 if b==0 else .002,x+a*(r-.007),h/2-.032,z+b*(r-.007),(1,1,1),r=.0005);T(m,'brass',[(x+a*(r-.006)-b*(r-.01),.03,z+b*(r-.006)-a*(r-.01)),(x+a*(r-.006)+b*(r-.01),h-.085,z+b*(r-.006)+a*(r-.01))],.0022,4,BS6)
        L(m,'brass',[(0,h-.068),(r*1.02,h-.068),(r*.62,h-.040),(r*.30,h-.026),(r*.26,h-.010),(0,h-.006)],(x,0,z),BS6,n=4 if 0 else 16);ring(m,'brass',.030,.0032,(x,h+.022,z),BS6,n=18,rx=pi/2,q=5)
        ch=(h-.10)*.52;cY(m,'gloss',.024,ch,x,.018,z,(.95,.91,.80),n=14);S(m,'glow',.0085,(x,.018+ch+.014,z),(1.,.72,.34),sy=1.9,n=8)
    return m
def skin8():   # a sheepskin, thick and curly at the edge
    m=M();g=rnd(784);n=40;A=np.linspace(0,2*pi,n+1)[:-1];rx,rz=.36,.56;R=[1+.10*np.cos(2*a)+.13*np.cos(4*a+.3)+.05*np.sin(3*a)+.025*g.rand() for a in A];P=[]
    for i in range(n+1):
        a=A[i%n];P.append([(rx*R[i%n]*np.cos(a)*q,.001+.040*(1-q**6)+.006*np.sin(9*a+q*14)*(q<.98)*min(1,q*3),rz*R[i%n]*np.sin(a)*q) for q in(1.,.97,.88,.70,.48,.24,.001)])
    sheet7(m,'teddy',np.array(P),(.96,.93,.86),.003);return m
_s='Camping'
for _d,_n,_w,_m in(('drcnv','Canvas tent door','flap tie back toggles '+_k8,'canvas'),('drlin','Linen curtain for a doorway','drape rod soft closet boho '+_k8,'linen')):
    for j_,x_ in enumerate(('','w','q')):
        for o_ in(0,1):KIT2.append((_d+x_+('_o' if o_ else ''),_n if not(j_ or o_) else '',_w+' doorway door' if not(j_ or o_) else '','d','Doors',OO(cdoor8,j_,bool(o_),_m),['#f4ecd8','#d9c8a0','#a9a883','#7c7c54','#6f7a68','#b98a68','#a4442f','#5b6470']))
add12(_s,'Beds',[('tn_bed','Bed among four poles with cotton drapes','queen canopy '+_k8,bed8)])
add12(_s,'Lamps',[('tn_lan','Three brass candle lanterns','floor table '+_k8,lan8)])
add12(_s,'Lamps',[('tn_lit','String of bulbs in three swags','fairy festoon lights wall '+_k8,lit8)],'w')
add12(_s,'Lamps',[('tn_lic','String of bulbs for a ceiling','fairy festoon lights pole ridge '+_k8,lambda:lit8(3.4,True))],'c')
add12(_s,'Soft things',[('tn_skn','Sheepskin','rug throw floor cozy '+_k8,skin8)])
add12(_s,'Wall things' if 0 else 'Soft things',[('tn_bun','Little flags on a cord','bunting pennants garland party '+_k8,bunt8)],'w')
LAMP.update(tn_lan=(0,.16),tn_lit=(.15,-.12),tn_lic=(0,-.35))
KM78={};KIT2+=KIT12[K78:]
