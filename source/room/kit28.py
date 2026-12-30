"""Made for the streamlined house of 1937 (runs in kit2's namespace, after kit27): waterfall fronts in burl, black lacquer bands, chrome tube, channels, steps and round corners. All our own drawing."""
BUR=(.64,.40,.24);MPL=(.90,.70,.47);LAQ=(.035,.036,.042);CHR=(.86,.87,.88);JAD=(.42,.64,.52)
FB8=['#2f6f6b','#d9d2c1','#c9694f','#26344a','#8fae9b','#7d2f3a','#d9a94f'];WD8=['#ffffff','#e8c9a0','#7a5440','#3a2f2b'];EN8=['#efe9da','#8fae9b','#c9694f','#e2c56a','#7fa3b0','#2b2d31','#c23a30'];BK8=['#d9c9a0','#8fae9b','#c23a30','#efe9da','#2f6f6b','#5a3a28']
from basin import bowl,cut,ring_
def rr8(w,d,r,s=(1,1,1,1),k=7):   # an outline with chosen round corners: back left, back right, front right, front left
    o=[]
    for (x,z,a0),q in zip(((-w/2,-d/2,pi),(w/2,-d/2,1.5*pi),(w/2,d/2,0),(-w/2,d/2,pi/2)),s):
        if not q:o.append((x,z));continue
        cx,cz=x-np.sign(x)*r*q,z-np.sign(z)*r*q;o+=[(cx+r*q*np.cos(a),cz+r*q*np.sin(a)) for a in np.linspace(a0,a0+pi/2,k)]
    return np.array(o)
def case8(m,w,d,y0,y1,mat='oak',C=BUR,r=.09,rad=.006,n=3):   # a body with round front corners, its long sides cut up so light can fall across them
    slab(m,mat,rr8(w,d,r,(0,0,1,1)),y0,y1-y0,C,rad,True);return m
def band8(m,w,d,y,h=.02,r=.09,mat='gloss',C=LAQ,o=.004):slab(m,mat,rr8(w+2*o,d+2*o,r+o,(0,0,1,1)),y,h,C,.002)
def pull8(m,x,y,z,w=.14):BW(m,'steel',w,.012,.012,(x,y,z+.018),CHR,r=.005);[BW(m,'steel',.012,.012,.018,(x+s*w*.40,y,z+.009),CHR,r=.002) for s in(-1,1)]
def tub8(m,p,r=.0125,mat='steel',C=CHR,k=7):T(m,mat,p,r,10,C,k=k)
def disk8(m,mat,r,t,c,C,n=48,rx=0,**k):o=M();cy(o,mat,r,t,(0,0,0),C,n=n);return m.merge(o,c,rx=rx,**k)
def chan8(m,w,h,y,z,n,mat='velvet',t=.075,arch=0,C=(1,1,1),ry=0,x0=0):   # an upholstered back of upright channels
    o=M();k=w/n
    for i in range(n):
        x=(i-(n-1)/2)*k;hh=h-arch*(2*x/w)**2;a=np.linspace(-pi/2,pi/2,7);pr=[(k*.5*np.cos(b)*1.0,b) for b in a];ys=np.r_[0,np.linspace(.02,hh-.05,5),hh-.05+.05*np.sin(np.linspace(.35,pi/2,4))];f=np.r_[np.ones(6),np.cos(np.linspace(.35,pi/2-.05,4))];u=np.linspace(0,pi,9);P=np.array([[x+k*.5*np.cos(v)*(.25+.75*g if j>5 else 1),y_,t*np.sin(v)**.8*g] for j,(y_,g) in enumerate(zip(ys,f)) for v in u]);N_=len(ys);q=np.arange(N_*9).reshape(N_,9);a_,b_,c_,d_=q[:-1,:-1].ravel(),q[:-1,1:].ravel(),q[1:,1:].ravel(),q[1:,:-1].ravel();F=np.r_[np.c_[a_,c_,b_],np.c_[a_,d_,c_]];e=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F if e[:,2].sum()>0 else F[:,::-1];o.add(mat,P,F,P[:,:2],C)
        r_=min(.045,k*.45);tp=hh-.004;upr(o,mat,np.array([(x-k/2,0),(x+k/2,0),(x+k/2,tp-r_),*[(x+k/2-r_+r_*np.cos(b),tp-r_+r_*np.sin(b)) for b in np.linspace(.3,pi/2,4)],*[(x-k/2+r_-r_*np.cos(b),tp-r_+r_*np.sin(b)) for b in np.linspace(pi/2,.3,4)],(x-k/2,tp-r_)]),-.036,.038,C,.004)   # its own back: the channels are hollow behind
    m.merge(o,(x0,y,z),ry=ry)
# ---------- seats
def desof(w=2.05,n=3):   # rolled round arms wrapped in steps, a channelled back that rises in the middle
    m=M();D=.90;h=.41;aw=.24
    slab(m,'gloss',rr8(w-.10,D-.10,.16),.0,.07,LAQ,.004);slab(m,'velvet',rr8(w,D-.02,.12,(1,1,1,1)),.07,.20,(1,1,1),.02)
    for s in(-1,1):
        x=s*(w/2-aw/2);slab(m,'velvet',rr8(aw,D,.11)+[x,0],.10,.50,(1,1,1),.045)
        for i in range(3):BW(m,'velvet',aw+.012,.010,D-.10,(x,.22+.10*i,0),(.55,.55,.55),r=.004)
        slab(m,'gloss',rr8(aw-.08,D-.16,.07)+[x,0],.602,.022,LAQ,.006)
    B(m,'velvet',w-.12,.50,.12,(0,.38,-D/2+.07),r=.05,seg=.09);B(m,'velvet',w-2*aw+.01,.66,.08,(0,.52,-D/2+.09),r=.035,seg=.09);chan8(m,w-2*aw+.02,.52,.42,-D/2+.12,max(5,round((w-2*aw)/.115)),arch=.07)
    k=(w-2*aw)/n;[cush(m,k-.006,.17,D-.20,((i-(n-1)/2)*k,h-.05,.09),'velvet',puff=.03) for i in range(n)];return m
def dearm():return desof(.92,1)
def decha():   # lounge chair slung in one bent loop of chrome tube
    m=M()
    for s in(-1,1):tub8(m,[(s*.30,.013,-.30),(s*.30,.013,.0),(s*.30,.013,.32),(s*.30,.06,.40),(s*.30,.30,.41),(s*.30,.50,.37),(s*.30,.565,.25),(s*.30,.56,-.05),(s*.30,.55,-.30)],.014);BW(m,'gloss',.055,.026,.34,(s*.30,.585,.08),LAQ,r=.012);tub8(m,[(s*.30,.55,-.30),(s*.275,.72,-.36)],.012,k=0)
    for p in([(-.30,.013,-.30),(0,.013,-.30),(.30,.013,-.30)],[(-.30,.30,.41),(0,.30,.41),(.30,.30,.41)],[(-.275,.72,-.36),(0,.72,-.36),(.275,.72,-.36)]):tub8(m,p,.012,k=0)
    cush(m,.56,.13,.62,(0,.37,.06),'leather',puff=.02,rx=.10);o=M();cush(o,.56,.56,.12,(0,.28,0),'leather',puff=.02);m.merge(o,(0,.36,-.24),rx=-.28);[BW(m,'leather',.565,.012,.012,(0,.52+.13*i,-.205-.037*i),(.6,.6,.6),r=.004) for i in range(3)];return m
def dedin():   # dining chair: fan of three steps in the back, black legs
    m=M();h=.46
    for s in(-1,1):
        for z in(-1,1):limb(m,'gloss',[(s*.19,h-.05,z*.18),(s*.195,.2,z*.185),(s*.20,.004,z*(.19 if z>0 else .215))],[.040,.032,.024],None,LAQ,up=(0,0,1),k=3,sq=6)
    slab(m,'oak',rr8(.46,.45,.09),h-.055,.045,BUR,.008);slab(m,'velvet',rr8(.43,.42,.08),h-.012,.05,(1,1,1),.022)
    for w,t,C,mat,z in((.44,.30,BUR,'oak',0),(.33,.385,LAQ,'gloss',.012),(.22,.47,(1,1,1),'velvet',.024)):
        o=M();q=np.array([(-w/2,0),(w/2,0),*[(w/2*np.cos(a),t-.11*w/.44+.11*w/.44*np.sin(a)) for a in np.linspace(0,pi,15)]]);upr(o,mat,q,0,.022 if mat!='velvet' else .036,C,.006);m.merge(o,(0,h-.01,-.215+z),rx=-.13)
    return m
def destl(h=.74):   # bar stool: chrome drum rings, a round leather seat
    m=M();L(m,'steel',[(0,0),(.20,0),(.20,.012),(.17,.03),(.06,.05),(.032,.09),(.030,h-.12),(.06,h-.10),(0,h-.10)],n=40,C=CHR,sm=0);ring(m,'steel',.165,.011,(0,.27,0),CHR,n=44);[tub8(m,[(.03*np.cos(a),.27,.03*np.sin(a)),(.165*np.cos(a),.27,.165*np.sin(a))],.007,k=0) for a in np.arange(3)*2.094]
    cy(m,'steel',.180,.05,(0,h-.10,0),CHR,n=48);[ring(m,'gloss',.181,.004,(0,h-.087+.022*i,0),LAQ,n=48,q=5) for i in(0,1)];L(m,'leather',[(0,h-.05),(.182,h-.05),(.190,h-.03),(.186,h-.005),(.15,h+.012),(0,h+.016)],n=48,sm=3);return m
def depou():   # round pouffe with a skirt of channels
    m=M();n=22;R=.27;slab(m,'gloss',wavy(R-.02,R-.02,(),48,2.),0,.05,LAQ,.004);a=np.linspace(0,2*pi,n*6+1)[:-1];slab(m,'velvet',np.stack([R*(1+.045*np.abs(np.sin(a*n/2)))*np.cos(a),R*(1+.045*np.abs(np.sin(a*n/2)))*np.sin(a)],1),.05,.30,(1,1,1),.02);L(m,'velvet',[(0,.34),(R*.98,.34),(R*1.0,.365),(R*.9,.40),(R*.5,.42),(0,.425)],n=44,sm=3);S(m,'velvet',.016,(0,.425,0),(.6,.6,.6),sy=.5);return m
def dediv():   # chaise with one curled end
    m=M();w,D=1.72,.74;slab(m,'gloss',rr8(w-.12,D-.10,.14),0,.08,LAQ,.004);slab(m,'velvet',rr8(w,D,.16),.08,.20,(1,1,1),.03);cush(m,w-.30,.16,D-.06,(.12,.355,0),'velvet',puff=.03);P=curve([(-w/2+.26,.28),(-w/2+.20,.48),(-w/2+.06,.66),(-w/2-.05,.70),(-w/2-.09,.62),(-w/2-.02,.50),(-w/2+.0,.28)],6);upr(m,'velvet',P,-D/2+.02,D-.04,(1,1,1),.03)
    for i in range(3):BW(m,'gloss',.006,.012,D-.33,(-w/2-.002,.13+.05*i,0),LAQ,r=.002)
    o=M();cy(o,'velvet',.085,D-.14,(0,-(D-.14)/2,0),n=28);m.merge(o,(-w/2+.33,.52,0),rx=pi/2);return m
# ---------- tables
def dedt(w=2.0,d=1.0,h=.75):   # dining table on two fluted drums, joined by a black plinth
    m=M();slab(m,'oak',rr8(w,d,.24),h-.034,.034,BUR,.008,True);slab(m,'gloss',rr8(w-.10,d-.10,.20),h-.060,.026,LAQ,.003)
    for s in(-1,1):
        x=s*(w/2-.42) if w>1.2 else 0
        if w<=1.2 and s>0:break
        a=np.linspace(0,2*pi,97)[:-1];r=.17*(1+.045*np.cos(a*16));slab(m,'oak',np.stack([x+r*np.cos(a)*.8,r*np.sin(a)*1.35],1),.10,h-.16,BUR,.003);slab(m,'gloss',wavy(.17,.27,(),40,2.4)+[x,0],.05,.05,LAQ,.004)
    slab(m,'gloss',rr8(w-.44 if w>1.2 else .62,.62,.12),0,.05,LAQ,.008);return m
def dedt4():return dedt(1.05,1.05)
def decof():   # round cocktail table: black glass on chrome hoops
    m=M();h=.42;L(m,'gloss',[(0,h-.016),(.43,h-.016),(.435,h-.008),(.43,h),(0,h)],C=LAQ,n=64);ring(m,'steel',.436,.011,(0,h-.010,0),CHR,n=64);slab(m,'gloss',wavy(.31,.31,(),60,2.),.12,.014,LAQ,.004);ring(m,'steel',.312,.009,(0,.127,0),CHR,n=56)
    for i in range(3):a=i*2.0944+.5;c,s=np.cos(a),np.sin(a);tub8(m,[(.36*c,h-.02,.36*s),(.36*c,.22,.36*s),(.33*c,.05,.33*s),(.26*c,.014,.26*s),(.10*c,.014,.10*s),(0,.014,0)],.0125,k=6)
    return m
def desid():   # side table of three round shelves, each set off from the last
    m=M()
    for i,(y,x) in enumerate(((.02,0),(.28,.05),(.54,0))):slab(m,'oak',wavy(.24,.24,(),56,2.)+[x,0],y,.026,BUR,.006);slab(m,'gloss',wavy(.243,.243,(),56,2.)+[x,0],y+.008,.008,LAQ,.001)
    for z in(-.06,0,.06):tub8(m,[(-.17,.02,z),(-.17,.55,z)],.009,k=0)
    return m
def denes():   # nest of two half-round tables
    m=M()
    for w,h,z in((.62,.52,0),(.46,.43,.05)):
        q=np.array([(-w/2,-.17),(w/2,-.17),*[(w/2*np.cos(a),-.17+.10+.30*np.sin(a)*w/.62) for a in np.linspace(0,pi,19)]])+[0,z];slab(m,'oak',q,h-.024,.024,BUR,.006,True);[BW(m,'oak',.024,h-.024,.17,(s*(w/2-.03),(h-.024)/2,z-.082),BUR,r=.006) for s in(-1,1)];BW(m,'gloss',w-.07,.03,.03,(0,.03,z-.14),LAQ,r=.006)
    return m
def dedsk():   # desk: one end a stack of drawers with a round front, the other a black fin
    m=M();w,d,h=1.45,.70,.755;slab(m,'oak',rr8(w,d,.20),h-.036,.036,BUR,.008,True);slab(m,'leather',rr8(w-.24,d-.20,.10),h-.002,.004,(.10,.22,.20),.001);o=M();case8(o,.44,d-.06,.06,h-.036,r=.17)
    for i in range(3):y=.17+.19*i;band8(o,.44,d-.06,y+.085,.010,.17);pull8(o,-.02,y,(d-.06)/2,.17)
    band8(o,.42,d-.08,0,.06,.16);m.merge(o,(w/2-.26,0,0));slab(m,'gloss',wavy(.045,d/2-.05,(),44,4.)+[-w/2+.14,0],0,h-.036,LAQ,.006);BW(m,'oak',w-.62,.34,.022,(-.16,h-.21,-d/2+.10),BUR,r=.004,uvrot=True);[BW(m,'steel',w-.62,.010,.010,(-.16,h-.16-.06*i,-d/2+.114),CHR,r=.004) for i in range(3)];return m
def decon():   # hall table: a half circle on a sunburst
    m=M();h=.82;R=.50;q=lambda r:np.array([(-r,0),(r,0),*[(r*np.cos(a),r*.72*np.sin(a)) for a in np.linspace(0,pi,25)[1:-1]]])+[0,-.18];slab(m,'oak',q(R),h-.03,.03,BUR,.008,True);slab(m,'gloss',q(R*.90),h-.06,.03,LAQ,.003);slab(m,'gloss',q(R*.62),0,.05,LAQ,.006)
    for i in range(7):a=pi*(i+.5)/7;c,s=np.cos(a),np.sin(a);limb(m,'oak' if i%2==0 else 'gloss',[(.24*c,.04,-.16+.17*s),(.30*c,.42,-.16+.21*s),(.42*c,h-.05,-.16+.29*s)],[.05,.05,.075],.022,BUR if i%2==0 else LAQ,up=(c,0,s),k=3,sq=6)
    return m
# ---------- cupboards
def wfall(w,h,d,n,cols=1,legs=.08,C=BUR,hd=None):   # chest with a waterfall front: the top rolls over into the face
    m=M();r=.16;y0=legs;P=[(-d/2,y0),(d/2,y0),*[(d/2-r+r*np.cos(a),h-r+r*np.sin(a)) for a in np.linspace(0,pi/2,9)],(-d/2,h)];o=M();upr(o,'oak',np.array(P),-w/2,w,C,.004);m.merge(o,(0,0,0),ry=pi/2 if 0 else -pi/2 if 0 else 0) if 0 else side8(m,P,w,C);slab(m,'gloss',rr8(w-.06,d-.06,.05),0,y0,LAQ,.004);H_=h-r*.9-y0
    for i in range(n):
        y=y0+(i+.5)*(h-.06-y0)/n;zf=d/2 if y<h-r else d/2-r+np.sqrt(max(r*r-(y-h+r)**2,0))
        if i:yy=y0+i*(h-.06-y0)/n;BW(m,'gloss',w+.002,.007,.014,(0,yy,(d/2 if yy<h-r else d/2-r+np.sqrt(max(r*r-(yy-h+r)**2,0)))-.004),LAQ,r=.001)
        for j in range(cols):x=(j-(cols-1)/2)*w/cols;pull8(m,x,y,zf,.20 if cols==1 else .16);disk8(m,'plas',.018,.006,(x,y,zf+.022),(.92,.86,.68),n=20,rx=pi/2)
    if cols>1:BW(m,'gloss',.007,h-r-y0,.010,(0,(h-r+y0)/2,d/2-.002),LAQ,r=.001)
    for s in(-1,1):side8(m,P,.016,LAQ,'gloss',s*(w/2-.05),.003)
    return m
def side8(m,P,w,C,mat='oak',x=0,o=0):   # a profile seen from the side, drawn out along x
    P=np.array(P,float);c=P.mean(0);P=c+(P-c)*(1+o/np.abs(P-c).max(0)*1.0) if o else P;n=len(P);ns=max(2,int(w/.11)+1);X=np.linspace(-w/2,w/2,ns)+x;l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[P,P[:1]],axis=0),axis=1))];Q=np.r_[P,P[:1]];V=np.array([(xx,q[1],q[0]) for q in Q for xx in X]);U=np.array([(xx,a) for a in l for xx in X])[:,::-1];i=np.arange((n+1)*ns).reshape(n+1,ns);a,b,c_,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.r_[np.c_[a,b,c_],np.c_[a,c_,d]];cc=np.array([x,c[1],c[0]]);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=F if ((V[F].mean(1)-cc)*e).sum()>0 else F[:,::-1];m.add(mat,V,F,U,C,flat(V,F))
    for s in(-1,1):V=np.array([(x+s*w/2,q[1],q[0]) for q in P]+[(x+s*w/2,c[1],c[0])]);j=np.arange(n);F=np.c_[j,(j+1)%n,np.full(n,n)];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,0].sum()*s;m.add(mat,V,F if e>0 else F[:,::-1],V[:,[2,1]],C,np.tile((float(s),0,0),(n+1,1)))
def dedrs():return wfall(1.25,.86,.50,3,2)
def detal():return wfall(.78,1.22,.48,5)
def denig():return wfall(.50,.58,.40,2)
def deves(w=.62,R=.36):   # vanity: two low stacks and a full round mirror between them
    m=M();W=1.36;d=.44
    for s in(-1,1):
        o=M();case8(o,.42,d,.07,.60,r=.16);band8(o,.40,d-.02,0,.07,.15);[ (band8(o,.42,d,.07+.177*i,.008,.16),) for i in(1,2)];[pull8(o,0,.158+.177*i,d/2,.15) for i in range(3)];band8(o,.42,d,.60,.022,.16,o=.008);m.merge(o,(s*(W/2-.21),0,0))
    slab(m,'gloss',rr8(W-.80,d-.10,.02)+[0,-.03],.34,.026,LAQ,.004);disk8(m,'steel',.475,.022,(0,.90,-d/2+.03),CHR,n=72,rx=pi/2);a=np.linspace(0,2*pi,73)[:-1];o=M();flatg(o,np.stack([.462*np.cos(a),.462*np.sin(a)],1),0);m.merge(o,(0,.90,-d/2+.0535));BW(m,'gloss',.30,.40,.03,(0,.40,-d/2+.03),LAQ,r=.004);return m
def debuf():   # sideboard: round ends, a stepped middle, chrome lines across the doors
    m=M();w,d,h=1.75,.48,.90;case8(m,w,d,.08,h-.06,r=.22);slab(m,'gloss',rr8(w-.08,d-.05,.20,(0,0,1,1)),0,.08,LAQ,.004);slab(m,'gloss',rr8(w+.02,d+.01,.23,(0,0,1,1)),h-.06,.022,LAQ,.004);slab(m,'oak',rr8(.86,d+.05,.05,(0,0,1,1))+[0,.025],.08,h-.10,BUR,.004);slab(m,'gloss',rr8(.90,d+.07,.05,(0,0,1,1))+[0,.025],h-.038,.038,LAQ,.006)
    [BW(m,'steel',.84,.010,.012,(0,.26+.10*i,d/2+.052),CHR,r=.004) for i in range(5)];BW(m,'gloss',.007,h-.14,.012,(0,.47,d/2+.047),LAQ,r=.001);[disk8(m,'steel',.045,.014,(s*.075,.46,d/2+.056),CHR,n=30,rx=pi/2) for s in(-1,1)];[pull8(m,s*.60,.55,d/2,.12) for s in(-1,1)];[BW(m,'gloss',.006,h-.16,.008,(s*.445,.47,d/2-.0),LAQ,r=.001) for s in(-1,1)];return m
def debar():   # cocktail cabinet: a half drum with its door rolled open on mirrored shelves
    m=M();R=.44;h=1.28;n=33;A=np.linspace(0,pi,n);hd=lambda r:np.array([(-r,0),(r,0),*[(r*np.cos(a),r*.92*np.sin(a)) for a in A[1:-1]]])+[0,-.21]
    slab(m,'gloss',hd(R-.04),0,.07,LAQ,.004);slab(m,'oak',hd(R),.07,.50,BUR,.006);[slab(m,'steel',hd(R+.006),.15+.12*i,.010,CHR,.002) for i in range(4)];slab(m,'gloss',hd(R+.012),.57,.026,LAQ,.004);slab(m,'gloss',hd(R+.012),h-.05,.05,LAQ,.008);slab(m,'oak',hd(R-.06),h,.035,BUR,.006);slab(m,'gloss',hd(R-.05),.86,.010,LAQ,.003)
    BW(m,'mirror',2*R-.05,.66,.006,(0,.91,-.198),r=.001);BW(m,'oak',2*R,.68,.014,(0,.91,-.210),BUR,r=.002)
    for s in(-1,1):   # the open leaves
        a=np.linspace(0,1.02,12);x,z=R*np.cos(a)*s,R*.92*np.sin(a)-.21;limb_=[]
        for i in range(11):BW(m,'oak',.052,.64,.020,((x[i]+x[i+1])/2,.91,(z[i]+z[i+1])/2),BUR,r=.004,ry=-s*((a[i]+a[i+1])/2-pi/2)*1.0,uvrot=False)
    BW(m,'glow',.50,.012,.012,(0,h-.065,-.185),(.9,.9,.9),r=.004);return m
def deshl():   # bookcase that steps up like a skyline
    m=M();D=.32
    for x,w,h in((-.44,.30,1.10),(0,.58,1.85),(.44,.30,1.45)):
        [BW(m,'oak',.026,h-.06,D,(x+s*(w/2-.013),.06+(h-.06)/2,0),BUR,r=.004) for s in(-1,1)];BW(m,'gloss',w+.008,.03,D+.012,(x,h,0),LAQ,r=.004);BW(m,'oak',w-.03,h-.08,.010,(x,.06+(h-.08)/2,-D/2+.006),tuple(np.array(BUR)*.8),r=.001);[BW(m,'oak',w-.05,.022,D-.02,(x,y,.004),BUR,r=.003,uvrot=True) for y in np.arange(.11,h-.12,.365)]
    BW(m,'gloss',1.12,.07,D-.05,(0,.035,-.01),LAQ,r=.004);return m
def dewar():   # wardrobe with round shoulders, a long mirror in the middle door
    m=M();w,d,h=1.45,.58,1.96;case8(m,w,d,.08,h-.05,r=.20);band8(m,w-.06,d-.04,0,.08,.18);band8(m,w,d,h-.05,.05,.20,o=.01);z=d/2;[BW(m,'gloss',.008,h-.16,.008,(s*.26,h/2+.02,z),LAQ,r=.001) for s in(-1,1)];o=M();q=np.array([(-.19,.24),(.19,.24),*[(.19*np.cos(a),1.62+.19*np.sin(a)) for a in np.linspace(0,pi,19)]]);upr(m,'steel',q*[1.05,1.0]+[0,0],z-.002,.010,CHR,.002);flatg(m,q,z+.0085);[(BW(m,'steel',.016,.42,.016,(s*.31,1.0,z+.022),CHR,r=.006),[BW(m,'steel',.012,.012,.02,(s*.31,1.0+q_*.18,z+.01),CHR,r=.002) for q_ in(-1,1)]) for s in(-1,1)];return m
def deshf():   # wall shelf: two planks with rolled ends on chrome tube
    m=M()
    for y,w in((0,1.0),(-.34,.80)):slab(m,'oak',rr8(w,.24,.10,(0,0,1,1))+[0,.12],y-.026,.026,BUR,.005,True);tub8(m,[(-w/2+.02,y+.05,.02),(-w/2+.03,y+.05,.20),(-w/2+.10,y+.05,.225),(0,y+.05,.228),(w/2-.10,y+.05,.225),(w/2-.03,y+.05,.20),(w/2-.02,y+.05,.02)],.006,k=5)
    [tub8(m,[(s*.34,.05,.012),(s*.34,-.40,.012)],.010,k=0) for s in(-1,1)];return m
def dehok():   # coat rail with ball ends
    m=M();BW(m,'gloss',.82,.085,.016,(0,0,.009),LAQ,r=.006);[BW(m,'steel',.80,.006,.006,(0,y,.019),CHR,r=.002) for y in(-.026,.026)]
    for i in range(5):x=(i-2)*.17;tub8(m,[(x,0,.015),(x,-.02,.06),(x,.01,.09)],.007,k=5);S(m,'steel',.017,(x,.018,.092),CHR,n=14)
    return m
def descr():   # folding screen: a rising sun across three leaves
    m=M();h=1.72;w=.52
    for i in range(3):
        o=M();BW(o,'gloss',w,h,.026,(0,h/2+.02,0),LAQ,r=.004)
        for s in(-1,1):
            for k in range(-1,8):
                a=pi*(k+.5)/7;cx=-(i-1)*w;r1=1.45;x0,y0=cx+.30*np.cos(a),.42+.30*np.sin(a);
                p=[(cx+r*np.cos(b),.42+r*np.sin(b)) for r,b in((.32,a-.085),(1.55,a-.085),(1.55,a+.085),(.32,a+.085))];q=clip8(p,-w/2+.018,w/2-.018,.10,h-.03)
                if len(q)>2 and 0<=k<7:upr(o,'enamel',np.array(q),.0132 if s>0 else -.0162,.003,(1,1,1) if k%2==0 else (.80,.62,.30),.0004)
            q=clip8([(-(i-1)*w+.27*np.cos(a),.42+.27*np.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]],-w/2+.018,w/2-.018,.10,h-.03)
            if len(q)>2:upr(o,'enamel',np.array(q),.0132 if s>0 else -.0162,.003,(.80,.62,.30),.0004)
        m.merge(o,((i-1)*w*.94,0,(.0,.11,.0)[i]-.05),ry=(.42,0,-.42)[i] if 0 else (-.40,0,.40)[i] if 0 else (.22,0,-.22)[i])
    return m
def clip8(P,x0,x1,y0,y1):   # cuts an outline to a rectangle
    P=[tuple(p) for p in P]
    for ax,v,s in((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)):
        o=[]
        for a,b in zip(P,P[1:]+P[:1]):
            ia,ib=(a[ax]-v)*s>=0,(b[ax]-v)*s>=0
            if ia:o.append(a)
            if ia!=ib:t=(v-a[ax])/(b[ax]-a[ax]);o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
        P=o
        if not P:break
    return P
def debed():   # bed with a scalloped headboard and round black ends
    m=M();W,D=1.62,2.10;z0=-D/2
    slab(m,'oak',rr8(W,D-.10,.12,(0,0,1,1))+[0,.03],.12,.16,BUR,.008,True);slab(m,'gloss',rr8(W-.16,D-.30,.10),0,.12,LAQ,.004);n=7;H=[.80,.96,1.08,1.14,1.08,.96,.80];k=(W+.02)/n
    for i in range(n):
        x=(i-3)*k;q=np.array([(x-k/2+.002,.30),(x+k/2-.002,.30),*[(x+(k/2-.002)*np.cos(a),H[i]+k*.42*np.sin(a)) for a in np.linspace(0,pi,11)]]);upr(m,'velvet',q,z0+.02,.10,(1,1,1),.035)
    BW(m,'oak',W+.04,.70,.03,(0,.44,z0+.008),BUR,r=.006);[slab(m,'gloss',wavy(.075,.10,(),36,2.6)+[s*(W/2+.075),z0+.09],0,.78,LAQ,.012) for s in(-1,1)]
    cush(m,W-.06,.22,D-.22,(0,.37,.03),'cotton',puff=.02);BW(m,'cotton',W+.03,.10,D-.72,(0,.455,.30),(.97,.95,.90),r=.045,seg=.08,puff=.012);BW(m,'velvet',W+.04,.035,.62,(0,.505,.62),r=.016,seg=.08,puff=.008)
    for s in(-1,1):B(m,'cotton',.66,.15,.42,(s*.38,.555,-.70),(1,.99,.96),r=.07,seg=.05,puff=.05,rx=.22)
    return m
# ---------- lamps
def decha3():   # chandelier: three frosted dishes, chrome rods between
    m=M();cy(m,'steel',.075,.03,(0,-.03,0),CHR,n=36);[tub8(m,[(.045*np.cos(a),-.03,.045*np.sin(a)),(.045*np.cos(a),-.62,.045*np.sin(a))],.006,k=0) for a in np.arange(3)*2.0944]
    for r,y in((.34,-.62),(.24,-.48),(.14,-.36)):L(m,'glow',[(0,y-.055),(r*.6,y-.050),(r*.93,y-.028),(r,y),(r*.97,y),(r*.85,y-.02),(0,y-.040)],n=56,sm=3,C=(.92,.90,.84));ring(m,'steel',r+.004,.007,(0,y,0),CHR,n=56)
    S(m,'steel',.028,(0,-.70,0),CHR);return m
def depen():   # pendant like Saturn: a milk globe in two steel rings
    m=M();cy(m,'steel',.06,.022,(0,-.022,0),CHR,n=32);cy(m,'steel',.007,.42,(0,-.44,0),CHR);S(m,'glow',.115,(0,-.545,0),(.95,.93,.88),n=32);[ring(m,'steel',r,.007,(0,-.545+y,0),CHR,n=56) for r,y in((.175,0),(.205,.0),(.150,.035),(.150,-.035))];[tub8(m,[(.10*np.cos(a),-.545,.10*np.sin(a)),(.205*np.cos(a),-.545,.205*np.sin(a))],.004,k=0) for a in np.arange(4)*pi/2];return m
def deflu():   # close to the ceiling: a stepped drum of glass
    m=M();cy(m,'steel',.21,.025,(0,-.025,0),CHR,n=52)
    for r,y0,y1 in((.19,-.075,-.025),(.145,-.115,-.075),(.095,-.150,-.115)):L(m,'glow',[(0,y0),(r-.006,y0),(r,y0+.006),(r,y1)],n=52,C=(.92,.90,.85));ring(m,'steel',r+.002,.004,(0,y1-.003,0),CHR,n=52,q=6)
    S(m,'steel',.018,(0,-.155,0),CHR);return m
def descn():   # wall light: a fan of glass blades in a chrome cup
    m=M();BW(m,'steel',.09,.20,.016,(0,0,.008),CHR,r=.006)
    for i in range(5):
        a=(i-2)*.30;o=M();q=np.array([(-.022,0),(.022,0),(.040,.17-.018*abs(i-2)),(.0,.20-.018*abs(i-2)),(-.040,.17-.018*abs(i-2))]);upr(o,'glow',q,-.004,.008,(.93,.90,.82),.002);m.merge(o,(np.sin(a)*.03,-.02,.055-.006*abs(i-2)),rz=-a)
    o=M();L(o,'steel',[(0,-.05),(.03,-.045),(.075,-.01),(.080,.012),(.07,.012),(0,-.02)],n=30,C=CHR,sm=3);m.merge(o,(0,-.02,.055));return m
def detlp():   # table lamp: a globe of three glass rings on a black step
    m=M();[cy(m,'gloss',r,.02,(0,y,0),LAQ,n=40) for r,y in((.095,0),(.072,.02),(.050,.04))];cy(m,'steel',.012,.10,(0,.06,0),CHR);ring(m,'steel',.05,.006,(0,.16,0),CHR)
    for y,r in((.165,.085),(.215,.115),(.265,.085)):L(m,'glow',[(0,y),(r*.9,y+.002),(r,y+.022),(r*.9,y+.044),(0,y+.046)],n=44,sm=2,C=(.92,.88,.78))
    S(m,'steel',.02,(0,.328,0),CHR);return m
def deflo():   # torchiere: a fluted column that throws its light up from a wide bowl
    m=M();[cy(m,'gloss',r,.022,(0,y,0),LAQ,n=48) for r,y in((.17,0),(.135,.022),(.10,.044))];a=np.linspace(0,2*pi,73)[:-1];r=.028*(1+.10*np.cos(a*12));slab(m,'steel',np.stack([r*np.cos(a),r*np.sin(a)],1),.066,1.56,CHR,.002);[cy(m,'gloss',.042,.018,(0,y,0),LAQ,n=30) for y in(.36,1.0,1.60)];L(m,'steel',[(0,1.60),(.05,1.61),(.13,1.66),(.21,1.74),(.225,1.77),(.215,1.77),(.12,1.68),(0,1.64)],n=56,sm=3,C=CHR);L(m,'glow',[(0,1.72),(.16,1.735),(.205,1.765),(0,1.775)],n=48,C=(.95,.90,.80));return m
# ---------- pictures, glasses, clocks
def demir():   # round mirror over three stepped bars
    m=M();n=64;a=np.linspace(0,2*pi,n+1)[:-1]
    for i,w in enumerate((1.02,.86,.70)):BW(m,'gloss',w,.055,.014,(0,-.17+.075*i,.008),LAQ,r=.004)
    disk8(m,'steel',.350,.018,(0,.06,.012),CHR,n=72,rx=pi/2);o=M();flatg(o,np.stack([.340*np.cos(a),.340*np.sin(a)],1),0);m.merge(o,(0,.06,.0315));return m
def desun():   # sunburst mirror of chrome and lacquer rays
    m=M()
    for i in range(24):b=i*pi/12;r=(.42,.33)[i%2];o=M();upr(o,'brass' if i%2==0 else 'gloss',np.array([(-.012,.15),(.012,.15),(.026,r-.02),(0,r+.015),(-.026,r-.02)]),0,.010,(.80,.62,.34) if i%2==0 else LAQ,.002);m.merge(o,(0,0,.004),rz=b)
    disk8(m,'brass',.185,.020,(0,0,.004),(.80,.62,.34),n=56,rx=pi/2);a=np.linspace(0,2*pi,57)[:-1];o=M();flatg(o,np.stack([.170*np.cos(a),.170*np.sin(a)],1),0);m.merge(o,(0,0,.0255));return m
def face8(m,r,c,C=(.93,.89,.78)):   # a clock face with bars for hours
    disk8(m,'enamel',r,.004,(c[0],c[1],c[2]),C,n=44,rx=pi/2)
    for i in range(12):b=i*pi/6;o=M();BW(o,'black',.006 if i%3 else .010,r*.20,.002,(0,r*.82,0),r=.0005);m.merge(o,(c[0],c[1],c[2]+.005),rz=-b)
    for ln,w,b in((.52,.010,-.95),(.78,.007,.9)):o=M();BW(o,'black',w,r*ln,.002,(0,r*ln/2,0),r=.0006);m.merge(o,(c[0],c[1],c[2]+.007),rz=-b)
    S(m,'steel',r*.06,(c[0],c[1],c[2]+.007),CHR,n=10)
def declk():   # mantel clock: a skyscraper in miniature
    m=M();[BW(m,'gloss' if i%2 else 'oak',w,h,d,(0,h/2,0),LAQ if i%2 else BUR,r=.004) for i,(w,h,d) in enumerate(((.34,.10,.10),(.27,.15,.106),(.21,.205,.112),(.145,.245,.118)))];face8(m,.062,(0,.135,.062));ring(m,'steel',.064,.004,(0,.135,.066),CHR,rx=pi/2);return m
def dewck():   # wall clock for a kitchen: enamel, square with round corners
    m=M();upr(m,'enamel',rr8(.30,.30,.07),0,.032,(1,1,1),.008);ring(m,'steel',.118,.006,(0,0,.035),CHR,rx=pi/2,n=52);face8(m,.112,(0,0,.033),(.95,.93,.86));return m
# ---------- the machine age on a table top
def derad():   # table radio in Bakelite: round end, grille of bars, a glowing dial
    m=M();w,h,d=.36,.21,.17;q=np.array([(-w/2,0),(w/2,0),(w/2,h-.03),(w/2-.03,h),*[(-w/2+.10+.10*np.cos(a),h-.10+.10*np.sin(a)) for a in np.linspace(pi/2,pi,9)]]);upr(m,'enamel',q,-d/2,d,(1,1,1),.012)
    for i in range(5):y=.045+.028*i;BW(m,'enamel',.17,.012,.012,(-.065,y,d/2+.002),(.82,.82,.82),r=.005)
    BW(m,'black',.17,.145,.004,(-.065,.10,d/2-.0005),r=.001);disk8(m,'glow',.052,.006,(.10,.125,d/2),(.95,.75,.42),n=36,rx=pi/2);ring(m,'steel',.054,.005,(.10,.125,d/2+.006),CHR,rx=pi/2);o=M();BW(o,'black',.004,.045,.002,(0,.02,0),r=.0005);m.merge(o,(.10,.125,d/2+.009),rz=-.7);[disk8(m,'enamel',.017,.022,(x,.042,d/2),(.9,.85,.7),n=22,rx=pi/2) for x in(.066,.134)];[BW(m,'rubber',.03,.008,.03,(x,-.0,z),(.1,.1,.1),r=.002) for x in(-.13,.13) for z in(-.05,.05)];return m
def degra():   # console radio that stands on the floor, round shouldered, cloth behind the bars
    m=M();w,h,d=.66,1.02,.34;q=np.array([(-w/2,.05),(w/2,.05),(w/2,h-.20),*[(w/2-.20+.20*np.cos(a),h-.20+.20*np.sin(a)) for a in np.linspace(0,pi/2,9)],*[(-w/2+.20+.20*np.cos(a),h-.20+.20*np.sin(a)) for a in np.linspace(pi/2,pi,9)]]);upr(m,'oak',q,-d/2,d,BUR,.010);BW(m,'gloss',w-.05,.05,d-.04,(0,.025,0),LAQ,r=.004);z=d/2
    BW(m,'linen',.38,.44,.004,(0,.34,z),(.55,.42,.26),r=.001);[BW(m,'oak',.020,.46,.022,(x,.34,z+.006),BUR,r=.006) for x in np.linspace(-.18,.18,7)];[BW(m,'gloss',.44,.012,.014,(0,y,z+.004),LAQ,r=.003) for y in(.105,.575)];upr(m,'gloss',rr8(.40,.20,.09)+[0,.73],z-.001,.010,LAQ,.003);upr(m,'glow',rr8(.30,.105,.05)+[0,.745],z+.009,.003,(.95,.74,.40),.0005);BW(m,'black',.003,.09,.002,(.04,.745,z+.0135),r=.0005);[BW(m,'black',.004,.014,.001,(-.12+.03*i,.722,z+.0128),r=.0002) for i in range(9)];[disk8(m,'plas',.020,.024,(x,.655,z+.008),(.32,.17,.08),n=24,rx=pi/2) for x in(-.13,0,.13)];return m
def depho():   # desk telephone, our own shape
    m=M();L(m,'gloss',[(0,0),(.095,0),(.10,.012),(.088,.035),(.060,.075),(.050,.10),(0,.10)],n=40,sm=2,C=LAQ);o=M();cy(o,'steel',.047,.006,(0,0,0),CHR,n=36);[cy(o,'black',.0065,.002,(.033*np.cos(a),.006,.033*np.sin(a)),n=12) for a in np.linspace(-.9,4.0,10)];cy(o,'enamel',.018,.003,(0,.006,0),(.95,.93,.86),n=22);m.merge(o,(0,.057,.077),rx=.96);[BW(m,'gloss',.022,.022,.05,(s*.040,.108,0),LAQ,r=.005) for s in(-1,1)];limb(m,'gloss',[(-.115,.118,0),(-.075,.140,0),(0,.146,0),(.075,.140,0),(.115,.118,0)],[.034,.026,.024,.026,.034],None,LAQ,up=(0,0,1),k=6);[L(m,'gloss',[(0,0),(.024,0),(.030,.010),(.026,.026),(0,.03)],(s*.112,.096,0),LAQ,24) for s in(-1,1)];T(m,'matte',[(-.03,.01,-.09),(-.10,.006,-.13),(-.17,.006,-.10),(-.21,.006,-.13)],.004,6,(.05,.05,.05),k=6);return m
def defan():   # desk fan with brass blades
    m=M();L(m,'enamel',[(0,0),(.085,0),(.09,.012),(.06,.035),(.022,.05),(.018,.13),(0,.13)],n=36,sm=2);o=M();cy(o,'enamel',.045,.10,(0,-.10,0),n=32);S(o,'enamel',.045,(0,-.10,0),n=22,sy=.6);cy(o,'brass',.022,.03,(0,.0,0),(.80,.62,.34),n=22)
    for i in range(4):a=i*pi/2;q=M();V=np.array([[.018,-.004,-.012],[.05,.012,-.038],[.105,.014,-.044],[.128,.010,-.018],[.120,-.004,.028],[.06,-.010,.030],[.018,-.004,.012]]);cc=V.mean(0);F=np.array([[j,(j+1)%7,7] for j in range(7)]);V=np.r_[V,[cc]];q.add('brass',V,np.r_[F,F[:,::-1]],V[:,[0,2]],(.80,.62,.34));o.merge(q,(0,.018,0),ry=a)
    [ring(o,'steel',r,.0026,(0,y,0),CHR,n=44,q=5) for r,y in((.145,.018),(.145,.045),(.10,.052),(.055,.055),(.145,-.010),(.09,-.022))]
    for i in range(16):a=i*pi/8;c,s=np.cos(a),np.sin(a);T(o,'steel',[(.02*c,.056,.02*s),(.10*c,.052,.10*s),(.145*c,.040,.145*s),(.145*c,-.010,.145*s),(.05*c,-.028,.05*s)],.0016,4,CHR)
    m.merge(o,(0,.205,.02),rx=pi/2-.08);return m
def deshk():   # cocktail shaker with a tray and four glasses
    m=M();slab(m,'gloss',rr8(.40,.24,.08),0,.010,LAQ,.003);[tub8(m,[(s*.185,.012,-.05),(s*.205,.035,0),(s*.185,.012,.05)],.005,k=5) for s in(-1,1)];o=M();L(o,'steel',[(0,0),(.040,0),(.046,.01),(.050,.12),(.046,.155),(.034,.175),(.030,.20),(.016,.215),(0,.215)],n=36,sm=0,C=CHR);[ring(o,'gloss',.0485+.0005*i,.0022,(0,.03+.014*i,0),LAQ,n=36,q=5) for i in range(4)];m.merge(o,(-.10,.010,0))
    for x,z in((.02,-.05),(.11,-.05),(.02,.05),(.11,.05)):L(m,'clear',[(0,0),(.026,0),(.027,.002),(.004,.005),(.003,.060),(.038,.105),(.0368,.105),(0,.063)],(x,.010,z),n=26)
    return m
def desip():   # seltzer bottle in a steel net
    m=M();L(m,'clear',[(0,0),(.048,0),(.052,.01),(.052,.15),(.040,.20),(.020,.225),(0,.225)],n=32,C=(.62,.82,.86));cy(m,'steel',.024,.045,(0,.222,0),CHR,n=24);T(m,'steel',[(0,.255,0),(0,.262,.03),(0,.235,.052)],.006,8,CHR,k=5);limb(m,'steel',[(0,.268,-.02),(0,.278,-.05),(0,.262,-.085)],[.02,.016,.012],.006,CHR,up=(0,1,0),k=5);[ring(m,'steel',.0535,.0016,(0,.02+.032*i,0),CHR,n=30,q=4) for i in range(5)];return m
def degaz():   # leaping gazelle on a stepped block of black glass
    m=M();[BW(m,'gloss',w,.018,d,(0,.009+.018*i,0),LAQ,r=.003) for i,(w,d) in enumerate(((.30,.10),(.25,.08),(.20,.06)))];BZ=(.52,.38,.20);t=lambda p,w,d=None,k=8:limb(m,'brass',p,w,d,BZ,up=(0,0,1),k=k,sq=2.2)
    t([(-.115,.190,0),(-.05,.215,0),(.02,.225,0),(.085,.262,0),(.110,.31,0)],[.030,.052,.050,.046,.020],[.030,.044,.040,.034,.018]);t([(.100,.295,0),(.128,.328,0),(.162,.318,0),(.182,.306,0)],[.020,.030,.020,.010],[.018,.024,.016,.008])
    for z in(-.012,.012):
        t([(.115,.335,z),(.095,.375,z*1.4),(.060,.402,z*1.8),(.040,.396,z*1.9)],[.008,.007,.006,.003],k=6);t([(.075,.250,z),(.130,.232,z*1.3),(.120,.190,z*1.3),(.095,.182,z*1.3)],[.026,.014,.009,.007],k=6);t([(-.100,.190,z),(-.150,.160,z*1.2),(-.140,.110,z*1.2),(-.178,.050,z*1.2)] if z>0 else [(-.100,.190,z),(-.135,.140,z*1.2),(-.105,.095,z*1.2),(-.120,.050,z*1.2)],[.032,.016,.010,.009],k=6)
    t([(-.125,.200,0),(-.145,.215,0),(-.150,.232,0)],[.012,.010,.003],k=5);return m
def devas():   # vase in three steps, two square fins for handles
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.060,.008),(.060,.05),(.078,.055),(.080,.14),(.100,.146),(.104,.24),(.096,.25),(.090,.24),(.07,.06),(0,.02)],n=48);[[BW(m,'ceramic',.034-.004*i,.055,.014,(s*(.086,.108,.114)[i],(.095,.165,.212)[i],0),r=.003) for i in range(3)] for s in(-1,1)];return m
def deva2():   # disc vase with a ribbed edge
    m=M();o=M();L(o,'ceramic',[(0,0),(.05,0),(.10,.004),(.128,.018),(.135,.034),(.128,.050),(.10,.064),(.05,.068),(0,.068)],n=56);[ring(o,'ceramic',.137,.006,(0,.018+.016*i,0),n=56,q=6) for i in range(3)];m.merge(o,(0,.165,-.034),rx=pi/2);BW(m,'ceramic',.11,.035,.07,(0,.0175,0),r=.006);BW(m,'ceramic',.075,.03,.05,(0,.305,0),r=.006);BW(m,'black',.055,.002,.032,(0,.3205,0),r=.0004);return m
def debke():   # two bookends, quarter suns
    m=M()
    for s in(-1,1):
        o=M();q=np.array([(0,0),*[(.12*np.cos(a),.12*np.sin(a)) for a in np.linspace(0,pi/2,11)]]);upr(o,'gloss',q,-.045,.09,LAQ,.004);[upr(o,'brass',np.array([(0.004,0.004),*[(r*np.cos(a),r*np.sin(a)) for a in np.linspace(.03,pi/2-.03,9)]]),.044+.004*i,.005,(.80,.62,.34) if i%2==0 else LAQ,.001) for i,r in enumerate((.10,.075,.05))];m.merge(o,(s*.10,0,0),ry=0 if s>0 else pi)
    return m
def detyp():   # portable typewriter, a sheet of paper in it
    m=M();P=[(-.15,.0),(.15,.0),(.15,.018),(.02,.055),(-.02,.105),(-.15,.105)];side8(m,P,.30,(1,1,1),'enamel');[[cy(m,'gloss',.0085,.012,((i-4.5)*.026+.006*r,.030+.0125*r+.004,.118-.030*r),LAQ,n=12) for i in range(10)] for r in range(3)];BW(m,'gloss',.15,.008,.014,(0,.026,.140),LAQ,r=.003);o=M();cy(o,'rubber',.019,.33,(0,-.165,0),(.07,.07,.07),n=26);m.merge(o,(0,.118,-.075),rz=pi/2);[disk8(m,'gloss',.022,.016,(s*.175-(.008 if s>0 else .008),.118,-.075),LAQ,n=24,rz=-pi/2) for s in(-1,1)];o=M();BW(o,'paper',.205,.19,.0012,(0,.095,0),(.96,.95,.91),r=.0002);[BW(o,'black',.15-.03*(i%3),.0024,.0004,(-.015*(i%3)/2,.16-.013*i,.0011),r=.0001) for i in range(7)];m.merge(o,(0,.128,-.062),rx=-.20);T(m,'steel',[(-.165,.128,-.060),(-.20,.14,-.03),(-.215,.142,-.01)],.004,6,CHR,k=4);return m
# ---------- kitchen and bath
def debas(w=.75,k='door'):   # steel cabinet with a red linoleum-style edge: round corner doors, chrome trim
    m=M();d=.60;h=.90;BW(m,'enamel',w-.004,h-.120,d-.03,(0,.09+(h-.120)/2,-.005),r=.012);BW(m,'black',w-.02,.09,d-.09,(0,.045,-.03),r=.003);BW(m,'gloss',w,.034,d+.01,(0,h-.017,0),LAQ,r=.006);BW(m,'steel',w,.024,.006,(0,h-.017,d/2+.006),CHR,r=.002);[BW(m,'black',w,.003,.002,(0,h-.013-.007*i,d/2+.0095),r=.0005) for i in range(2)];z=d/2-.020
    pn=lambda x,y,W,H:upr(m,'enamel',rr8(W,H,.035)+[x,y],z-.002,.018,(1,1,1),.007)
    if k=='draw':
        for i in range(4):pn(0,.19+.175*i,w-.05,.155);pull8(m,0,.225+.175*i,z+.016,.16)
    elif k=='sink':
        pn(0,.755,w-.05,.10);[(pn(s*(w/4-.004),.40,w/2-.035,.56),BW(m,'steel',.012,.14,.012,(s*.035,.60,z+.034),CHR,r=.005),[BW(m,'steel',.010,.010,.018,(s*.035,.60+q*.055,z+.024),CHR,r=.002) for q in(-1,1)]) for s in(-1,1)]
        BW(m,'enamel',w-.06,.020,d-.10,(0,h+.004,.0),(.96,.96,.95),r=.010);bowl(m,'enamel',w/2-.095,d/2-.130,h+.013,.175,0,.025,e=6,C=(.97,.97,.96),rim=.022,lip=.010,DC=CHR)
        BW(m,'enamel',w-.06,.20,.03,(0,h+.10,-d/2+.045),(.96,.96,.95),r=.010);BW(m,'steel',.24,.035,.035,(0,h+.12,-d/2+.075),CHR,r=.012);[ (cy(m,'steel',.022,.03,(s*.10,h+.137,-d/2+.075),CHR,n=16),limb(m,'steel',[(s*.10-.03,h+.17,-d/2+.075),(s*.10+.03,h+.17,-d/2+.075)],.012,None,CHR,up=(0,1,0),k=2)) for s in(-1,1)];tub8(m,[(0,h+.12,-d/2+.08),(0,h+.14,-d/2+.15),(0,h+.12,-d/2+.23),(0,h+.085,-d/2+.24)],.010)
    else:
        pn(0,.755,w-.05,.10);pull8(m,0,.755,z+.016,.16);[(pn(s*(w/4-.004),.40,w/2-.035,.56),BW(m,'steel',.012,.14,.012,(s*.035,.60,z+.034),CHR,r=.005),[BW(m,'steel',.010,.010,.018,(s*.035,.60+q*.055,z+.024),CHR,r=.002) for q in(-1,1)]) for s in(-1,1)]
    return m
def dewal(w=.75):   # steel wall cabinet, open round shelves at one end
    m=M();h,d=.70,.32;BW(m,'enamel',w,h,d-.02,(0,0,(d-.02)/2),r=.012);z=d-.021;[(upr(m,'enamel',rr8(w/2-.03,h-.06,.035)+[s*(w/4-.002),0],z,.016,(1,1,1),.007),BW(m,'steel',.012,.12,.012,(s*.035,-.20,z+.032),CHR,r=.005),[BW(m,'steel',.010,.010,.018,(s*.035,-.20+q*.045,z+.022),CHR,r=.002) for q in(-1,1)]) for s in(-1,1)]
    for y in(-h/2+.012,-.02,h/2-.012):q=np.array([(0,0),*[(.24*np.cos(a),.29*np.sin(a)) for a in np.linspace(0,pi/2,11)]])+[w/2,.004];slab(m,'enamel',q,y-.010,.020,(1,1,1),.005)
    return m
def defri():   # refrigerator with round shoulders and three chrome lines
    m=M();w,d,h=.74,.68,1.52;q=np.array([(-w/2,.08),(w/2,.08),(w/2,h-.16),*[(w/2-.16+.16*np.cos(a),h-.16+.16*np.sin(a)) for a in np.linspace(0,pi/2,9)],*[(-w/2+.16+.16*np.cos(a),h-.16+.16*np.sin(a)) for a in np.linspace(pi/2,pi,9)]]);upr(m,'enamel',q,-d/2,d-.10,(1,1,1),.02);p=q*[.985,1];p[:,1]=np.clip(p[:,1],.34,h-.012);upr(m,'enamel',p,d/2-.095,.075,(1,1,1),.032);BW(m,'enamel',w*.97,.21,.06,(0,.205,d/2-.065),r=.02);BW(m,'black',w-.08,.08,d-.10,(0,.04,-.02),r=.004)
    [BW(m,'steel',.020,h-.62,.008,(x,.86,d/2-.018),CHR,r=.003) for x in(-.05,0,.05)];limb(m,'steel',[(w/2-.08,1.00,d/2-.02),(w/2-.08,.98,d/2+.03),(w/2-.08,.86,d/2+.035),(w/2-.08,.80,d/2-.01)],[.030,.026,.024,.030],.016,CHR,up=(1,0,0),k=6);[BW(m,'steel',.03,.07,.02,(-w/2+.012,y,d/2-.05),CHR,r=.006) for y in(.52,1.22)];return m
def deran():   # range: four burners at one side, a round-cornered oven door, a clock in the back panel
    m=M();w,d,h=1.0,.64,.91;BW(m,'enamel',w,h-.10,d-.04,(0,.07+(h-.10)/2,-.01),r=.03,rs=4,seg=.08);BW(m,'black',w-.06,.07,d-.12,(0,.035,-.02),r=.003);BW(m,'enamel',w,.028,d,(0,h-.03,0),(.97,.97,.96),r=.012);z=d/2-.030;pn=lambda x,y,W,H:upr(m,'enamel',rr8(W,H,.05)+[x,y],z-.002,.020,(1,1,1),.009)
    pn(-.22,.44,.50,.44);pn(.27,.56,.40,.20);pn(.27,.31,.40,.20);[pull8(m,x,y,z+.018,W) for x,y,W in((-.22,.60,.30),(.27,.62,.22),(.27,.37,.22))];BW(m,'black',w-.04,.055,.012,(0,.76,z+.004),r=.004);[disk8(m,'enamel',.021,.022,(-.38+.11*i,.76,z+.010),(.95,.93,.86),n=22,rx=pi/2) for i in range(5)];[BW(m,'steel',w-.02,.007,.006,(0,.715-.012*i,z+.004),CHR,r=.002) for i in range(3)]
    for x in(-.34,-.08):
        for q in(-.13,.13):cy(m,'black',.085,.006,(x,h-.016,q),(.10,.10,.10),n=32);[ring(m,'black',r,.005,(x,h-.004,q),(.09,.09,.095),n=32,q=6) for r in(.085,.045)];[BW(m,'black',.17,.008,.008,(x,h-.003,q),(.09,.09,.095),r=.002,ry=a) for a in(0,pi/2)]
    BW(m,'enamel',w,.24,.05,(0,h+.10,-d/2+.025),r=.02);disk8(m,'steel',.066,.008,(.27,h+.11,-d/2+.050),CHR,n=40,rx=pi/2);face8(m,.058,(.27,h+.11,-d/2+.058));BW(m,'steel',.50,.020,.012,(-.18,h+.20,-d/2+.055),CHR,r=.004);return m
def detb():   # dinette table: enamel top with a banded edge, bent chrome legs
    m=M();h=.75;w,d=1.12,.76;slab(m,'enamel',rr8(w,d,.12),h-.030,.030,(1,1,1),.004);[slab(m,'steel',rr8(w+.006,d+.006,.123),h-.026+.010*i,.006,CHR,.001) for i in range(2)]
    for s in(-1,1):tub8(m,[(s*(w/2-.10),h-.035,-d/2+.12),(s*(w/2-.07),.40,-d/2+.10),(s*(w/2-.07),.06,-d/2+.09),(s*(w/2-.07),.017,-d/2+.16),(s*(w/2-.07),.017,0),(s*(w/2-.07),.017,d/2-.16),(s*(w/2-.07),.06,d/2-.09),(s*(w/2-.07),.40,d/2-.10),(s*(w/2-.10),h-.035,d/2-.12)],.017,k=6)
    tub8(m,[(-w/2+.07,.017,0),(0,.017,0),(w/2-.07,.017,0)],.014,k=0);return m
def detc():   # dinette chair to go with it
    m=M();h=.46
    for s in(-1,1):tub8(m,[(s*.19,.88,-.24),(s*.19,.62,-.205),(s*.19,h-.01,-.17),(s*.19,h-.045,-.05),(s*.19,h-.045,.13),(s*.19,h-.09,.20),(s*.19,.20,.215),(s*.19,.05,.21),(s*.19,.014,.14),(s*.19,.014,-.05),(s*.19,.014,-.20)],.0125,k=6)
    tub8(m,[(-.19,.88,-.24),(0,.90,-.245),(.19,.88,-.24)],.0125,k=5);tub8(m,[(-.19,.014,-.20),(0,.014,-.20),(.19,.014,-.20)],.012,k=0);cush(m,.42,.06,.41,(0,h,.015),'leather',puff=.02);o=M();cush(o,.36,.25,.045,(0,0,0),'leather',puff=.014);m.merge(o,(0,.75,-.212),rx=-.13);return m
def deped():   # pedestal basin with stepped sides
    m=M();W=(.95,.95,.935);slab(m,'ceramic',rr8(.24,.20,.05)+[0,-.10],0,.66,(1,1,1),.012);[slab(m,'ceramic',rr8(.24+.05*i,.20+.03*i,.05)+[0,-.10],.60+.035*i,.036,(1,1,1),.006) for i in range(3)];slab(m,'ceramic',rr8(.66,.48,.10,(.3,.3,1,1)),.70,.12,(1,1,1),.018);bowl(m,'ceramic',.215,.135,.818,.095,0,.050,e=3.2,C=W,rim=.020,lip=.009,DC=CHR,under=.012);BW(m,'ceramic',.66,.10,.05,(0,.86,-.215),r=.014)
    for s in(-1,1):cy(m,'steel',.020,.035,(s*.13,.818,-.145),CHR,n=18);limb(m,'steel',[(s*.13-.030,.862,-.145),(s*.13+.030,.862,-.145)],.014,None,CHR,up=(0,1,0),k=2);limb(m,'steel',[(s*.13,.862,-.175),(s*.13,.862,-.115)],.014,None,CHR,up=(0,1,0),k=2)
    tub8(m,[(0,.82,-.145),(0,.89,-.140),(0,.905,-.09),(0,.88,-.055)],.011);return m
def debth():   # bath with a round end and speed lines
    m=M();L_,W=1.68,.78;out=rr8(L_,W,.30,(0,1,1,0));slab(m,'enamel',out*[.985,.97],.05,.50,(1,1,1),.010);slab(m,'black',out*[.96,.93],0,.05,(1,1,1),.003);[slab(m,'gloss',out*[.985+.004/L_*2,.97+.004/W*2],.14+.045*i,.014,LAQ,.002) for i in range(3)]
    I=wavy(L_/2-.10,W/2-.09,(),64,3.4)+[.01,0];n=64;O=rr8(L_,W,.30,(0,1,1,0),k=9);th=np.arctan2(I[:,1],I[:,0]-.01);b=np.arctan2(O[:,1],O[:,0]);o_=np.argsort(b);per=np.interp;OX=np.array([ray8(O,a) for a in th]);R=[(OX,.55),(OX*.995,.585),(OX*.985,.597),(I*1.01+(OX-I)*.12,.597),(I,.585),(I*[.97,.95],.50),(I*[.92,.88],.30),(I*[.84,.76],.18),(I*[.60,.45],.155),(I*0,.153)];V=np.concatenate([np.c_[q[:,0],np.full(n,y),q[:,1]] for q,y in R]);k=len(R);i=np.arange(k*n).reshape(k,n);j2=np.roll(i,-1,1);F=np.r_[np.c_[i[:-1].ravel(),j2[:-1].ravel(),j2[1:].ravel()],np.c_[i[:-1].ravel(),j2[1:].ravel(),i[1:].ravel()]];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=F if e[-n:,1].sum()>0 else F[:,::-1];m.add('ceramic',V,F,V[:,[0,2]],(.97,.97,.96))
    x=-L_/2+.10;[ (cy(m,'steel',.022,.03,(x-.03,.597,s*.10),CHR,n=16),BW(m,'steel',.05,.014,.014,(x-.03,.635,s*.10),CHR,r=.005)) for s in(-1,1)];tub8(m,[(x-.03,.597,0),(x-.03,.68,0),(x+.03,.70,0),(x+.09,.67,0)],.014);return m
def ray8(O,a):   # where a line from the middle meets an outline
    d=np.array([np.cos(a),np.sin(a)]);best=.5
    for p,q in zip(O,np.roll(O,-1,0)):
        e=q-p;D=d[0]*-e[1]+d[1]*e[0]
        if abs(D)<1e-12:continue
        t=(p[0]*-e[1]+p[1]*e[0])/D;u=(d[0]*p[1]-d[1]*p[0])/D
        if t>0 and -1e-6<=u<=1+1e-6:best=t
    return d*best
def demed():   # bathroom cabinet: round-topped mirror between two tubes of light
    m=M();q=np.array([(-.22,-.32),(.22,-.32),(.22,.18),*[(.22*np.cos(a),.18+.14*np.sin(a)) for a in np.linspace(.1,pi-.1,17)],(-.22,.18)]);upr(m,'steel',q*1.035,0,.075,CHR,.006);flatg(m,q,.0765);[(BW(m,'steel',.034,.05,.05,(s*.275,y,.03),CHR,r=.006)) for s in(-1,1) for y in(-.24,.16)];[cy(m,'glow',.013,.36,(s*.275,-.22,.045),(.95,.93,.88),n=16) for s in(-1,1)];return m
def degls():   # a square panel of glass block to stand between two rooms
    m=M();n,k=4,8;s=.20;W,H=n*s,k*s
    for i in range(n):
        for j in range(k):BW(m,'clear',s-.012,s-.012,.09,((i-(n-1)/2)*s,.06+(j+.5)*s,0),(.86,.94,.92),r=.012,rs=2,seg=.10)
    [BW(m,'white',.012,H,.07,((i-n/2)*s,.06+H/2,0),(.9,.9,.88),r=.002) for i in range(1,n)];[BW(m,'white',W,.012,.07,(0,.06+j*s,0),(.9,.9,.88),r=.002) for j in range(1,k)];[BW(m,'steel',.03,H+.06,.11,(q*(W/2+.012),(H+.06)/2,0),CHR,r=.006) for q in(-1,1)];BW(m,'steel',W+.054,.03,.11,(0,.06+H+.012,0),CHR,r=.006);BW(m,'gloss',W+.14,.06,.24,(0,.03,0),LAQ,r=.008);return m
# ---------- outdoors
def dedck():   # steamer chair with steel hoops, for a sun deck
    m=M()
    for s in(-1,1):tub8(m,[(s*.30,.30,.86),(s*.30,.02,.80),(s*.30,.015,.50),(s*.30,.24,.20),(s*.30,.30,-.05),(s*.30,.24,-.30),(s*.30,.015,-.52),(s*.30,.02,-.72),(s*.30,.40,-.62),(s*.30,.88,-.80)],.016,'enamel',(1,1,1),6)
    for p in((.30,.86),(.27,.20),(.24,-.30),(.88,-.80),(.015,.55),(.015,-.60)):tub8(m,[(-.30,p[0],p[1]),(.30,p[0],p[1])],.013,'enamel',(1,1,1),0)
    P=[(-.80,.90),(-.62,.46),(-.40,.335),(.0,.335),(.45,.335),(.88,.325),(.88,.285),(.45,.29),(0,.285),(-.42,.285),(-.665,.43),(-.845,.885)];side8(m,P,.56,(1,1,1),'canvas');[side8(m,[(a+.0,b+.002) for a,b in P],.05,(.30,.42,.44),'canvas',x,.003) for x in(-.16,.16)];o=M();cy(o,'canvas',.055,.50,(0,-.25,0),n=22);m.merge(o,(0,.86,-.745),rz=pi/2);return m
def dedtb():   # round deck table with a porthole of glass
    m=M();h=.52;L(m,'enamel',[(0,h-.02),(.28,h-.02),(.285,h-.01),(.28,h),(0,h)],n=48);ring(m,'enamel',.288,.012,(0,h-.01,0),n=52);cy(m,'gloss',.17,.003,(0,h,0),(.12,.20,.22),n=40);cy(m,'enamel',.024,h-.05,(0,.03,0),n=22);L(m,'enamel',[(0,0),(.19,0),(.19,.012),(.05,.035),(0,.035)],n=40);return m
def deurn():   # planter in three square steps, with clipped green balls
    m=M();[BW(m,'concr',w,h,w,(0,y+h/2,0),(1,1,1),r=.008) for w,y,h in((.40,0,.12),(.46,.12,.14),(.52,.26,.16))];BW(m,'soil',.44,.02,.44,(0,.425,0),r=.004);g=rnd(4)
    for y,r in((.68,.24),(1.06,.155)):
        S(m,'leafm',r*.80,(0,y,0),(.10,.20,.07),n=18)
        for i in range(int(520*r)):
            a=i*2.39996;c=1-2*(i+.5)/int(520*r);s=np.sqrt(1-c*c);leaf(m,(r*.80*s*np.cos(a),y+r*.80*c,r*.80*s*np.sin(a)),a+g.normal(0,.5),np.arcsin(c)+g.normal(0,.3),.055,.036,G[i%4],.6,'oval',3,.2,ns=2)
    T(m,'soil',[(0,.42,0),(0,.95,0)],.018,8,(.42,.32,.22));return m
DN='Art Deco'
add12(DN,'Seating',[('de_sof','Channel-back sofa','couch three seat velvet round arms living',desof,FB8),('de_arm','Channel-back armchair','club chair tub velvet round arms living',dearm,FB8),('de_cha','Chrome tube lounge chair','leather steel tubular living study',decha,['#2b2d31','#7d2f3a','#d9d2c1','#2f6f6b','#c9694f']),('de_din','Stepped-back dining chair','seat velvet black lacquer burl kitchen',dedin,FB8),('de_stl','Chrome bar stool','counter seat leather round kitchen bar',destl,['#c23a30','#2b2d31','#d9d2c1','#2f6f6b']),('de_pou','Channelled pouffe','ottoman footstool vanity stool velvet round bedroom',depou,FB8),('de_div','Curled-end chaise','daybed lounge velvet bedroom living',dediv,FB8),('de_tc','Dinette chair','chrome tube kitchen breakfast seat',detc,['#c23a30','#8fae9b','#2b2d31','#e2c56a'])])
add12(DN,'Tables',[('de_tab','Fluted-drum dining table','burl black lacquer long',dedt,WD8),('de_tb4','Small fluted-drum table','dining burl black lacquer card table',dedt4,WD8),('de_cof','Round cocktail table','coffee table black glass chrome living',decof),('de_sid','Three-disc side table','end table lamp burl living bedroom',desid,WD8),('de_nes','Half-round nesting tables','side end table pair burl living',denes,WD8),('de_dsk','Round-end desk','office study drawers burl leather',dedsk,WD8),('de_con','Half-circle hall table','console entry hallway burl',decon,WD8),('de_tb','Dinette table','chrome enamel kitchen breakfast',detb,EN8)])
add12(DN,'Storage',[('de_drs','Waterfall dresser','chest of drawers bedroom burl',dedrs,WD8),('de_tal','Waterfall tall chest','chest of drawers bedroom burl highboy',detal,WD8),('de_nig','Waterfall nightstand','bedside table drawers bedroom burl',denig,WD8),('de_ves','Vanity with a full-moon mirror','dressing table makeup bedroom burl',deves,WD8),('de_buf','Round-end sideboard','buffet credenza dining dishes chrome burl',debuf,WD8),('de_bar','Half-drum cocktail cabinet','bar drinks bottles glasses mirror burl',debar,WD8),('de_shl','Skyline bookcase','shelves books living study burl',deshl,WD8),('de_war','Round-shoulder wardrobe','armoire closet clothes bedroom mirror burl',dewar,WD8),('de_scr','Sunrise folding screen','room divider lacquer bedroom living',descr,['#8fae9b','#c9694f','#2f6f6b','#d9d2c1']),('de_gls','Glass block screen','room divider bathroom bar',degls)])
add12(DN,'Storage',[('de_shf','Rolled-end wall shelf','two planks chrome rail kitchen living',deshf,WD8),('de_hok','Coat rail, chrome and black','hooks pegs hallway entry',dehok)],'w')
add12(DN,'Beds',[('de_bed','Scalloped-headboard bed','queen bedroom sleep velvet burl',debed,FB8)])
add12(DN,'Lamps',[('de_chd','Three-dish chandelier','light ceiling frosted glass chrome dining living',decha3),('de_pen','Ringed globe pendant','light ceiling milk glass chrome kitchen hallway',depen),('de_flu','Stepped drum, close to the ceiling','light ceiling glass chrome bathroom hallway',deflu)],'c')
add12(DN,'Lamps',[('de_scn','Fan-of-glass sconce','wall light chrome hallway bedroom bathroom',descn)],'w')
add12(DN,'Lamps',[('de_tlp','Stacked-ring table lamp','light glass chrome bedroom living',detlp),('de_flo','Fluted torchiere','floor lamp uplight chrome living study',deflo)])
add12(DN,'Wall art',[('de_mir','Round mirror on three steps','looking glass chrome lacquer hallway bedroom',demir),('de_sun','Sunburst mirror','looking glass brass rays living hallway',desun)],'w')
add12(DN,'Little things',[('de_wck','Enamel wall clock','kitchen hallway time',dewck,EN8)],'w')
add12(DN,'Little things',[('de_clk','Skyscraper mantel clock','shelf desk time burl lacquer',declk,WD8),('de_rad','Bakelite table radio','music kitchen bedroom desk',derad,BK8),('de_gra','Console radio','music living floor standing burl',degra,WD8),('de_pho','Dial telephone','desk hallway phone',depho),('de_fan','Brass-blade desk fan','cooling electric desk bedroom',defan,EN8),('de_shk','Cocktail shaker, tray and glasses','bar drinks party chrome',deshk),('de_sip','Seltzer bottle','bar drinks soda siphon glass',desip),('de_gaz','Leaping gazelle','bronze sculpture statue animal mantel shelf',degaz),('de_vas','Stepped vase','ceramic mantel shelf living',devas,EN8),('de_va2','Disc vase','ceramic mantel shelf living',deva2,EN8),('de_bke','Quarter-sun bookends','books shelf desk brass lacquer',debke),('de_typ','Portable typewriter','desk office study writing',detyp,EN8)])
add12(DN,'Kitchen',[('de_bas','Steel base cabinet','counter kitchen enamel chrome',debas,EN8),('de_drw','Steel drawer cabinet','counter drawers kitchen enamel chrome',O(debas,w=.50,k='draw'),EN8),('de_snk','Steel sink cabinet','basin counter tap kitchen enamel chrome',O(debas,w=.95,k='sink'),EN8),('de_fri','Round-shoulder refrigerator','fridge icebox kitchen enamel chrome',defri,EN8),('de_ran','Enamel range with a clock','stove oven cooker kitchen gas chrome',deran,EN8)])
add12(DN,'Kitchen',[('de_wal','Steel wall cabinet with round shelves','cupboard kitchen enamel chrome',dewal,EN8)],'w')
add12(DN,'Bathroom',[('de_ped','Stepped pedestal basin','sink ceramic chrome taps',deped,['#f2efe6','#8fae9b','#d9a9a0','#e2c56a','#7fa3b0','#2b2d31']),('de_bth','Round-end bath','tub bathtub enamel lines',debth,EN8)])
add12(DN,'Bathroom',[('de_med','Mirror cabinet with tube lights','medicine cabinet looking glass light chrome',demed)],'w')
add12(DN,'Garden',[('de_dck','Sun deck lounger','deck chair steamer canvas patio pool outdoors',dedck,['#d9d2c1','#c9694f','#2f6f6b','#26344a']),('de_dtb','Round deck table','side table patio pool outdoors enamel',dedtb,EN8),('de_urn','Stepped planter with clipped balls','topiary pot plant patio entry outdoors',deurn)])
KM28={i:'velvet' for i in 'de_sof de_arm de_din de_pou de_div de_bed'.split()};KM28.update({i:'oak' for i in 'de_tab de_tb4 de_sid de_nes de_dsk de_con de_drs de_tal de_nig de_ves de_buf de_bar de_shl de_war de_shf de_clk de_gra'.split()});KM28.update({i:'enamel' for i in 'de_tb de_scr de_wck de_rad de_fan de_typ de_bas de_drw de_snk de_fri de_ran de_wal de_bth de_dtb'.split()});KM28.update({i:'leather' for i in 'de_cha de_stl de_tc'.split()});KM28.update(de_vas='ceramic',de_va2='ceramic',de_ped='ceramic',de_dck='canvas')
LAMP.update(de_chd=(2,2.2),de_pen=(2,1.6),de_flu=(2,1.6),de_scn=(1,.9),de_tlp=(0,.8),de_flo=(1,1.5),de_med=(1,.7))
