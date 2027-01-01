"""Things for a terrace house in Sydney, Australia: garden iron with gum leaves, native flowers, a chart of the southern stars, things for the beach. Everyday pieces only, our own designs."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
_lf=leaf_
def leaf_(m,p,d,n,l,w,C):d=np.asarray(d,float);d=d/np.linalg.norm(d);n=np.asarray(n,float);n=n-d*(n@d)*.8;n/=np.linalg.norm(n)+1e-9;_lf(m,[np.asarray(p,float)],[d],[n],l,w,[C])
K140=len(KIT12);_ir=['#ffffff','#1f3f33','#2b2c2e','#8d2f2a','#c9a06a','#5f8ba0']
IR=(.9,.9,.9);CD=(.26,.095,.042);CX=(.17,.058,.026);MA=(.78,.78,.76);MV=(.60,.61,.61);BK=(.035,.035,.04);BR=(.80,.55,.18);GL=(.13,.24,.12);GM=(.20,.30,.19)
def gleaf(m,a,an,l,C=IR,mat='paint',th=.008,nz=(0,0,1)):   # a flat gum leaf in the plane that faces z
    o=M();P=[(0,0),(.30,.13),(.62,.11),(1,-.05),(.62,-.07),(.30,-.05)];P=np.array([(l*u,l*v) for u,v in P]);k=len(P)
    V=np.array([(u,v,s) for s in(th/2,-th/2) for u,v in P]);F=[[0,i+1,i] for i in range(1,k-1)]+[[k,k+i,k+i+1] for i in range(1,k-1)]
    for s,f in((1,F[:k-2]),(-1,F[k-2:])):
        f=np.array(f)
        q=V[f[0]];n=np.cross(q[1]-q[0],q[2]-q[0])
        if n[2]*s<0:f=f[:,::-1]
        o.add(mat,V,f,np.zeros((len(V),2)),np.tile(C,(len(V),1)),np.tile((0,0,s),(len(V),1)).astype(float))
    m.merge(o,a,0,1,0,an);return m
def lacep(m,w,h,y0,z=0):   # one panel of iron lace, as on the verandas
    u=0;c=y0+h/2;cZ(m,'paint',.030,.014,u,c,z,IR,n=10);rod(m,'paint',(u,y0,z),(u,y0+h,z),.006,IR,6)
    for e in(-1,1):
        T(m,'paint',[(e*(w*.46-w*.20*sin(v*pi)),y0+h*v,z) for v in np.linspace(0,1,7)],.006,6,IR,k=1)
        for q in(-1,1):
            for an,l in((.35,.34),(.95,.42)):gleaf(m,(e*.012,c+q*.012,z),(an if e>0 else pi-an)*q,l*min(w,h)*.9)
def bnc(W=1.22):   # a garden seat of cast iron lace, a slatted wooden seat
    m=M();D=.52;ys=.43;t=.17
    for i in range(5):b_(m,'oak',W-.05,.026,.082,0,ys,-D/2+.07+.095*i,(.33,.20,.10),.006)
    b=M();n=3
    for i in range(n):o=M();lacep(o,(W-.06)/n,.40,0);b.merge(o,(-W/2+.03+(W-.06)*(i+.5)/n,0,0))
    for i in range(n+1):rod(b,'paint',(-W/2+.03+(W-.06)*i/n,0,0),(-W/2+.03+(W-.06)*i/n,.40,0),.008,IR,8)
    rod(b,'paint',(-W/2+.03,0,0),(W/2-.03,0,0),.010,IR,8);P=[(x,.40+.085*cos(pi*x/W),0) for x in np.linspace(-W/2+.03,W/2-.03,13)];T(b,'paint',P,.014,8,IR,k=1)
    for x in np.linspace(-W/2+.20,W/2-.20,5):rod(b,'paint',(x,.40,0),(x,.40+.08*cos(pi*x/W),0),.006,IR,6)
    m.merge(b,(0,ys+.05,-D/2+.04),0,1,-t)
    for s in(-1,1):
        x=s*(W/2-.02);zb=-D/2+.04;T(m,'paint',[(x,0,D/2-.02),(x,.12,D/2+.02),(x,.28,D/2-.03),(x,ys-.02,D/2-.02)],.015,8,IR,k=1);T(m,'paint',[(x,0,-D/2-.05),(x,.14,-D/2+.01),(x,.30,-D/2+.06),(x,ys-.02,-D/2+.04)],.015,8,IR,k=1);rod(m,'paint',(x,ys-.02,D/2-.02),(x,ys-.02,-D/2+.04),.013,IR,8)
        rod(m,'paint',(x,.16,-D/2+.02),(x,.16,D/2),.008,IR,6);T(m,'paint',[(x,.40+.035+ys-.20,-D/2-.01),(x,ys+.24,-D/2+.12),(x,ys+.235,D/2-.06),(x,ys+.15,D/2+.01),(x,ys-.01,D/2-.03)],.014,8,IR,k=1)
        o=M();lacep(o,.30,.20,0);m.merge(o,(x,ys+.02,.03),pi/2)
    return m
def tbl():   # a round garden table: a top of iron leaves
    m=M();H=.72;r=.37
    ring(m,'paint',r,.014,(0,H-.012,0),IR,40,0,8);ring(m,'paint',.13,.009,(0,H-.012,0),IR,24,0,7);o=M();ring(o,'paint',r-.06,.007,(0,0,0),IR,36,0,6);m.merge(o,(0,H-.012,0))
    for i in range(12):
        v=i*pi/6;rod(m,'paint',(.13*cos(v),H-.012,.13*sin(v)),(r*cos(v),H-.012,r*sin(v)),.006,IR,6)
        q=M();gleaf(q,(0,0,0),0,.20);z=M();z.merge(q,(0,0,0),0,1,-pi/2);m.merge(z,(.125*cos(v+.2),H-.008,.125*sin(v+.2)),-v-.33)
    cy(m,'paint',.035,.012,(0,H-.010,0),IR,n=16)
    for i in range(5):v=i*2*pi/5;rod(m,'paint',(0,H-.012,0),(.13*cos(v),H-.012,.13*sin(v)),.006,IR,6)
    L(m,'paint',[(0,0),(.05,0),(.055,.03),(.025,.07),(.020,.20),(.034,.26),(.020,.32),(.020,.52),(.05,.60),(.10,.62),(0,.625)],(0,.08,0),IR,16)
    for i in range(3):
        v=i*2*pi/3;c,s=cos(v),sin(v);T(m,'paint',[(.03*c,.14,.03*s),(.14*c,.13,.14*s),(.24*c,.035,.24*s),(.30*c,.012,.30*s)],.014,8,IR,k=1);T(m,'paint',[(.03*c,.66,.03*s),(.16*c,.62,.16*s),(.26*c,H-.02,.26*s)],.009,7,IR,k=1)
    return m
def chr_():   # a small iron chair with a back of leaves
    m=M();ys=.44;r=.20
    BW(m,'paint',.01,.01,.01,(0,ys,0),IR);ring(m,'paint',r,.012,(0,ys,0),IR,30,0,8);ring(m,'paint',.07,.007,(0,ys,0),IR,18,0,6)
    for i in range(14):v=i*pi/7;rod(m,'paint',(.07*cos(v),ys,.07*sin(v)),(r*cos(v),ys,r*sin(v)),.0065,IR,6)
    cy(m,'paint',.05,.008,(0,ys,0),IR,n=14)
    for s in(-1,1):
        for q in(-1,1):T(m,'paint',[(s*.13,ys,q*.14),(s*.15,.26,q*.16),(s*.135,.12,q*.15),(s*.18,0,q*.20)],.011,8,IR,k=1)
    ring(m,'paint',.145,.006,(0,.17,0),IR,20,0,6);b=M();T(b,'paint',[(-.155,0,.02),(-.19,.16,0),(-.18,.34,0),(-.10,.45,0),(0,.475,0),(.10,.45,0),(.18,.34,0),(.19,.16,0),(.155,0,.02)],.012,8,IR,k=1)
    lacep(b,.30,.38,.06);rod(b,'paint',(-.17,.06,0),(.17,.06,0),.008,IR,6);m.merge(b,(0,ys,-.155),0,1,-.20);return m
def clo():   # a rotary clothesline: four arms, lines in squares, a little washing
    m=M();H=1.92;R=1.32;ST=(.62,.64,.65);cy(m,'concr',.13,.04,(0,.02,0),(.5,.5,.48),n=16);rod(m,'steel',(0,.03,0),(0,H+.20,0),.024,ST,12);cy(m,'steel',.045,.16,(0,H-.04,0),ST,n=14)
    rod(m,'steel',(.03,1.25,0),(.17,1.25,0),.010,ST,8);rod(m,'black',(.17,1.25,0),(.17,1.33,0),.013,BK,8);P=[]
    for i in range(4):
        v=i*pi/2+pi/4;c,s=cos(v),sin(v);P.append((c,s));rod(m,'steel',(.03*c,H-.02,.03*s),(R*c,H+.10,R*s),.013,ST,8);rod(m,'steel',(.02*c,H+.19,.02*s),(R*.55*c,H+.055,R*.55*s),.006,ST,6);rod(m,'steel',(.03*c,H-.34,.03*s),(R*.42*c,H+.03,R*.42*s),.009,ST,6)
    for f in(.40,.60,.80,.99):
        for i in range(4):a,b=P[i],P[(i+1)%4];y=H+.11*f;T(m,'plast',[(R*f*(a[0]+(b[0]-a[0])*t),y-.05*f*sin(pi*t),R*f*(a[1]+(b[1]-a[1])*t)) for t in np.linspace(0,1,7)],.0035,5,(.82,.84,.80))
    def cloth(i,f,t0,t1,h,C,mat='cotton'):
        a,b=P[i],P[(i+1)%4];n=8;q=lambda t:np.array([R*f*(a[0]+(b[0]-a[0])*t),H+.11*f-.05*f*sin(pi*t)+.006,R*f*(a[1]+(b[1]-a[1])*t)]);N=np.array([a[0]+b[0],0,a[1]+b[1]],float);N/=np.linalg.norm(N)
        for s in(-1,1):
            V=[];F=[]
            for j in range(n+1):
                for k in range(4):y=k/3;p=q(t0+(t1-t0)*j/n);V.append(p-np.array([0,h*y,0])+N*(.025*y*sin(j*1.5)+.004*s))
            for j in range(n):
                for k in range(3):u=j*4+k;F+=[[u,u+1,u+5],[u,u+5,u+4]]
            V=np.array(V);F=np.array(F);z=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])
            if z@N*s<0:F=F[:,::-1]
            m.add(mat,V,F,V[:,:2]*1.0,np.tile(C,(len(V),1)),np.tile(N*s,(len(V),1)))
        for t in(t0+.01,(t0+t1)/2,t1-.01):c=q(t);b_(m,'oak',.012,.06,.014,c[0],c[1]+.005,c[2],(.62,.45,.25),.003)
    cloth(0,.99,.10,.86,.95,(.80,.82,.80));cloth(1,.99,.08,.40,.62,(.20,.42,.52),'terry');cloth(1,.99,.50,.84,.62,(.85,.62,.28),'terry');cloth(2,.80,.15,.80,.70,(.72,.38,.30));cloth(3,.80,.12,.34,.30,(.85,.85,.82));cloth(3,.80,.44,.66,.30,(.52,.66,.52));return m
def chi(o=0):   # a cedar sideboard with a carved back: two arched doors, a wavy drawer
    m=M();W,H,D=1.24,.94,.48
    for s in(-1,1):b_(m,'oak',.05,H-.13,D-.04,s*(W/2-.05),.08+(H-.13)/2,-.01,CD,.005);T(m,'oak',[(s*(W/2-.045),.09,D/2-.01),(s*(W/2-.045),.60,D/2-.015),(s*(W/2-.045),.72,D/2+.02)],.026,10,CD,k=1)
    b_(m,'oak',W,.08,D,0,.04,0,CD,.008);b_(m,'oak',W-.12,H-.16,.016,0,H/2,-D/2+.02,CX,0);b_(m,'oak',W+.05,.035,D+.04,0,H-.018,.01,CD,.014);b_(m,'oak',W-.10,.02,D-.07,0,.09,0,CX,0);b_(m,'oak',W-.10,.02,D-.07,0,.42,-.02,CD,0);b_(m,'oak',W-.10,.02,D-.07,0,.715,0,CD,0)
    dr=M();b_(dr,'oak',W-.11,.155,.030,0,0,0,CD,.014);T(dr,'oak',[(-W/2+.11,0,.016),(-W/4,.018,.020),(0,0,.022),(W/4,.018,.020),(W/2-.11,0,.016)],.008,6,CX,k=1)
    if o:
        for s in(-1,1):b_(dr,'oak',.014,.11,D-.12,s*(W/2-.09),-.005,-D/2+.06,CX,0)
        b_(dr,'oak',W-.18,.010,D-.12,0,-.06,-D/2+.06,CX,0);b_(dr,'oak',W-.18,.11,.014,0,-.005,-D+.13,CX,0)
        for i in range(6):BW(dr,'linen',.14,.045,.20,(-.42+.168*i,-.03,-.16),((.80,.78,.70),(.35,.50,.58),(.62,.30,.24))[i%3],r=.015)
    m.merge(dr,(0,.81,D/2-.005+(.24 if o else 0)))
    for s in(-1,1):
        d=M();w=W/2-.075;h=.60;b_(d,'oak',w,h,.022,0,h/2,0,CD,.004);yt=h-.16;P=[(-w/2+.07,.07),(-w/2+.07,yt)]+[(-(w/2-.07)*cos(v),yt+.085*sin(v)) for v in np.linspace(0,pi,9)][1:]+[(w/2-.07,.07),(-w/2+.07,.07)]
        T(d,'oak',[(x,y,.013) for x,y in P],.010,6,CX);S(d,'oak',.035,(0,.30,.010),CX,1.6,14)
        for q in(-1,1):
            for an in(.5,1.1):gleaf(d,(0,.30+q*.05,.016),(an if q>0 else -an),.12,CX,'oak',.01);gleaf(d,(0,.30+q*.05,.016),pi-(an if q>0 else -an),.12,CX,'oak',.01)
        S(d,'brass',.013,(-s*(w/2-.03),.34,.024),BR,1,10);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.075),.10,D/2-.008),s*(1.75 if o else 0))
    if o:
        for x,y,r_ in((-.36,.10,.10),(-.10,.10,.085),(.20,.10,.10),(-.30,.43,.11),(.05,.43,.09),(.34,.43,.10)):
            for j in range(3):L(m,'gloss',[(0,0),(r_*.6,0),(r_,.03),(r_*.97,.032),(r_*.55,.010),(0,.010)],(x,y+.012+.018*j,0),(.80,.80,.76) if j%2 else (.30,.45,.58),20)
    b=M();n=17   # the back: a low wave with a carved blossom in the middle
    for i in range(n):x=-W/2+.03+(W-.06)*(i+.5)/n;u=x/(W/2);h=.10+.20*max(0,cos(u*pi/2))**2+.05*cos(u*pi*3)**2;b_(b,'oak',(W-.06)/n+.001,h,.024,x,h/2,0,CD,0)
    T(b,'oak',[(x,.10+.20*max(0,cos(x/(W/2)*pi/2))**2+.05*cos(x/(W/2)*pi*3)**2,.004) for x in np.linspace(-W/2+.03,W/2-.03,33)],.014,7,CD,k=1);S(b,'oak',.035,(0,.19,.012),CX,1,12)
    for v in range(8):o_=v*pi/4+.2;gleaf(b,(.03*cos(o_),.19+.03*sin(o_),.016),o_,.10,CX,'oak',.012)
    m.merge(b,(0,H-.002,-D/2+.02));return m
def man():   # a white marble mantelpiece, an arched iron grate with painted tiles at the sides, a coal fire
    m=M();W,H=1.52,1.18;ow,oh=.62,.72;D=.20
    for s in(-1,1):
        x=s*(W/2-.16);b_(m,'ceramic',.24,H-.10,D,x,(H-.10)/2,0,MA,.006);b_(m,'ceramic',.30,.14,D+.04,x,.07,.01,MA,.008);b_(m,'ceramic',.12,.62,.02,x,.50,D/2+.006,MV,.006);b_(m,'ceramic',.20,.20,.05,x,H-.20,D/2+.02,MA,.016);S(m,'ceramic',.045,(x,H-.20,D/2+.045),MA,1,14)
        for v in range(8):a=v*pi/4;gleaf(m,(x+.03*cos(a),H-.20+.03*sin(a),D/2+.052),a,.075,MV,'ceramic',.012)
    b_(m,'ceramic',W-.50,.24,D-.03,0,H-.20,-.01,MA,.004);b_(m,'ceramic',W-.62,.12,.02,0,H-.20,D/2-.02,MV,.006);b_(m,'ceramic',W+.10,.05,.36,0,H-.055,.05,MA,.016);b_(m,'ceramic',W+.02,.04,.30,0,H-.095,.03,MA,.012)
    iw=W-.64;zz=.02;b_(m,'black',iw,H-.32,.03,0,(H-.32)/2,-.07,BK,0)
    for s in(-1,1):   # five tiles on each side with flannel flowers
        for i in range(5):
            x=s*(iw/2-.065);y=.10+.152*i;b_(m,'gloss',.118,.146,.012,x,y+.02,zz,(.16,.30,.27),.003)
            for v in range(8):a=v*pi/4;o=M();b_(o,'gloss',.030,.011,.003,.022,0,0,(.82,.80,.70),0);m.merge(o,(x,y+.02,zz+.008),0,1,0,a)
            cZ(m,'gloss',.009,.005,x,y+.02,zz+.008,(.55,.62,.25),n=10)
    fw=iw-.28;n=12   # the arched iron front
    for s in(-1,1):b_(m,'black',.05,.50,.04,s*(fw/2-.02),.25,zz,BK,.004)
    for i in range(n):x0=-fw/2+fw*i/n;x=x0+fw/n/2;y=.48+.22*sqrt(max(0,1-(x/(fw/2))**2));b_(m,'black',fw/n+.001,H-.32-y,.04,x,(y+H-.32)/2,zz,BK,0)
    T(m,'black',[(-fw/2*cos(v)*.98,.48+.22*sin(v),zz+.022) for v in np.linspace(0,pi,15)],.012,7,(.09,.09,.10),k=1)
    for i in range(7):x=-fw/2+.06+(fw-.12)*i/6;T(m,'black',[(x,.12,zz+.02),(x,.17,zz+.06),(x,.30,zz+.05)],.007,6,BK,k=1)
    for y in(.13,.30):T(m,'black',[(-fw/2+.03,y,zz+.0),(-fw/4,y,zz+.05),(fw/4,y,zz+.05),(fw/2-.03,y,zz+.0)],.009,7,BK,k=1)
    rn=np.random.default_rng(4)
    for i in range(26):S(m,'matte',.030+.014*rn.random(),(-fw/2+.08+(fw-.16)*rn.random(),.17+.09*rn.random(),zz-.05+.06*rn.random()),(.03,.03,.032),.8,7)
    for i in range(7):S(m,'glow',.026+.010*rn.random(),(-fw/2+.11+(fw-.22)*(i+.5)/7,.255+.02*rn.random(),zz-.02+.04*rn.random()),(1,.42,.12),.7,7)
    b_(m,'slate',W,.035,.42,0,.018,D/2+.20,(.16,.17,.19),.006);rod(m,'brass',(-W/2+.03,.10,D/2+.38),(W/2-.03,.10,D/2+.38),.012,BR,8)
    for x in np.linspace(-W/2+.03,W/2-.03,7):rod(m,'brass',(x,.035,D/2+.38),(x,.10,D/2+.38),.007,BR,7)
    return m
def ovr():   # a big mirror for over the mantelpiece, a gilt frame with an arched top
    m=M();W,H=1.24,1.42;G_=(.62,.43,.14);h0=H-.34;n=20;f=lambda x:h0+.30*sqrt(max(0,1-(x/(W/2))**2));y0=-H/2
    V=[(0,y0+h0*.5,.012)];P=[(-W/2+.06,y0+.08)]+[(x,y0+f(x)-.07) for x in np.linspace(-W/2+.06,W/2-.06,n)]+[(W/2-.06,y0+.08)];V+=[(x,y,.012) for x,y in P];k=len(P);m.add('mirror',np.array(V),np.array([[0,(i+1)%k+1,i+1] for i in range(k)]),np.zeros((k+1,2)),np.ones((k+1,3)),np.tile((0,0,1.),(k+1,1)))
    Q=[(-W/2+.04,y0+.05)]+[(x*(W/2-.04)/(W/2),y0+f(x)-.03) for x in -W/2*np.cos(np.linspace(0,pi,n+1))]+[(W/2-.04,y0+.05)];T(m,'brass',[(x,y,.02) for x,y in Q],.034,8,G_);T(m,'brass',[(x*.93,y0+(y-y0)*.955+.02,.03) for x,y in Q],.012,6,G_)
    b_(m,'brass',W,.10,.06,0,y0+.05,.02,G_,.012)
    for v in range(9):a=pi*v/8;gleaf(m,(.02*cos(a),y0+H-.07+.02*sin(a),.06),a,.15,G_,'brass',.02)
    S(m,'brass',.040,(0,y0+H-.06,.06),G_,1,12)
    for s in(-1,1):
        for an in(.3,-.2):gleaf(m,(s*.10,y0+H-.085,.055),an if s>0 else pi-an,.24,G_,'brass',.02)
        S(m,'brass',.030,(s*(W/2-.03),y0+h0-.02,.05),G_,1,10)
    return m
def vase_(m,r,h,C,mat='gloss',ba=None):L(m,mat,[(0,0),(r*.62,0),(r*.70,h*.05),(r,h*.38),(r*.92,h*.62),(r*.55,h*.84),(r*.60,h*.95),(r*.72,h),(r*.60,h*.985),(r*.45,h*.84),(0,h*.80)],(0,0,0),C,26)
def wara(m,x,y,z,ry,rx,k=1):   # a waratah: a dome of curled red florets on a collar of red leaves
    o=M();RD=(.62,.030,.045);RL=(.72,.06,.06)
    for i in range(9):a=i*2*pi/9;leaf_(o,np.array([.018*cos(a),0,.018*sin(a)]),np.array([cos(a),.25-.45*(i%2),sin(a)]),np.array([0,1,0]),.085,.030,RL)
    for j in range(6):
        e=j/6*1.35;n=max(1,int(11*cos(e)))
        for i in range(n):a=i*2*pi/n+j*.4;d=np.array([cos(e)*cos(a),sin(e)*1.15,cos(e)*sin(a)]);p=d*.040+np.array([0,.012,0]);q=d*.056+np.array([0,.020,0]);T(o,'matte',[tuple(p*.5),tuple(p),tuple(q)],.0062,5,RD if (i+j)%3 else RL);S(o,'matte',.0074,tuple(q),RL if (i+j)%2 else RD,1,6)
    m.merge(o,(x,y,z),ry,k,rx)
def stem(m,a,b,C=GL,r=.005,n=6):T(m,'leafm',[a,((a[0]+b[0])/2*1.0,(a[1]+b[1])/2+.02,(a[2]+b[2])/2),b],r,n,C,k=1)
def vwa():
    m=M();vase_(m,.085,.24,(.82,.80,.72))
    for i,(x,y,z,t) in enumerate(((0,.46,0,0),(.12,.40,.05,.5),(-.11,.41,.06,.5),(.03,.38,-.12,.5),(-.05,.35,.13,.6))):
        stem(m,(0,.20,0),(x,y-.005,z));wara(m,x,y,z,atan2(x,z) if t else 0,t)
        for j in range(3):f=.45+.18*j;a=i*1.3+j*2.2;leaf_(m,np.array([x*f,.20+(y-.20)*f,z*f]),np.array([cos(a),.5,sin(a)]),np.array([0,1,0]),.13,.032,GL)
    return m
def flan(m,x,y,z,ry,rx,k=1):   # a flannel flower: soft pointed petals, tips washed with green
    o=M()
    for i in range(10):a=i*pi/5;d=np.array([cos(a),.10,sin(a)]);leaf_(o,d*.010,d,np.array([0,1,0]),.046,.015,(.82,.82,.74));leaf_(o,d*.044+np.array([0,.0015,0]),d,np.array([0,1,0]),.012,.006,(.40,.52,.28))
    S(o,'matte',.012,(0,.006,0),(.55,.62,.40),.7,10)
    for i in range(12):a=i*pi/6;S(o,'matte',.0028,(.009*cos(a),.013,.009*sin(a)),(.78,.78,.62),1,5)
    m.merge(o,(x,y,z),ry,k,rx)
def vfl():
    m=M();vase_(m,.06,.15,(.16,.34,.40));rn=np.random.default_rng(7)
    for i in range(13):
        a=i*2.4;r=.02+.095*sqrt(i/13);x,z=r*cos(a),r*sin(a);y=.31-.9*r+.03*rn.random();stem(m,(0,.13,0),(x,y,z),(.34,.42,.32),.0025,5);flan(m,x,y+.004,z,atan2(x,z),r*6.5)
        if i%2:b=a+.6;leaf_(m,np.array([x*.7,.13+(y-.13)*.6,z*.7]),np.array([cos(b),.4,sin(b)]),np.array([0,1,0]),.07,.014,(.36,.44,.36))
    return m
def tub_(m,r,h,C):L(m,'matte',[(0,0),(r*.72,0),(r*.78,.01),(r*.98,h*.86),(r*1.06,h*.87),(r*1.06,h),(r*.93,h),(r*.90,h*.90),(0,h*.90)],(0,0,0),C,28);cy(m,'matte',r*.90,.01,(0,h*.90,0),(.09,.06,.04),n=24)
def bnk():   # a banksia in a tub: yellow candles of blossom, stiff leaves with saw edges
    m=M();tub_(m,.21,.34,(.40,.17,.08));rn=np.random.default_rng(5);hd=[]
    for i in range(7):
        a=i*2*pi/7+.3;r=.16+.14*rn.random();h=.78+.42*rn.random() if i else 1.28;x,z=(r*cos(a),r*sin(a)) if i else (0,0);T(m,'bark' if 0 else 'oak',[(.02*cos(a),.30,.02*sin(a)),(x*.45,.30+(h-.30)*.5,z*.45),(x,h,z)],.011,7,(.30,.23,.17),k=1);hd.append((x,h,z,a))
    for i,(x,h,z,a) in enumerate(hd):
        for j in range(4):
            y=h-.02-.085*j;f=(y-.30)/(h-.30);px,pz=x*f**1.2,z*f**1.2
            for k in range(8):v=k*pi/4+j*.4;leaf_(m,np.array([px,y,pz]),np.array([cos(v),.35-.12*j,sin(v)]),np.array([0,1,0]),.15+.02*(k%2),.026,GL if (k+j)%2 else GM)
        if i%4!=3:
            L(m,'matte',[(0,0),(.026,.004),(.032,.02),(.032,.125),(.022,.148),(0,.155)],(x,h-.005,z),(.62,.40,.07),14)
            for j in range(8):
                for k in range(10):v=k*pi/5+j*.31;d=(cos(v),sin(v));yy=h+.008+.016*j;rod(m,'matte',(x+.030*d[0],yy,z+.030*d[1]),(x+.046*d[0],yy+.006,z+.046*d[1]),.0026,(.80,.58,.12) if (k+j)%2 else (.72,.46,.08),4)
    return m
def kpw():   # kangaroo paw in a pot: tall stems, furry red and green flowers like little hands
    m=M();tub_(m,.15,.24,(.20,.33,.36));rn=np.random.default_rng(9)
    for i in range(26):a=i*2.4;r=.02+.07*rn.random();l=.32+.16*rn.random();leaf_(m,np.array([r*cos(a),.21,r*sin(a)]),np.array([cos(a)*.35,1,sin(a)*.35]),np.array([cos(a),0,sin(a)]),l,.020,GM if i%2 else (.22,.36,.15))
    for i in range(7):
        a=i*2*pi/7+.2;h=.66+.26*rn.random();x,z=.13*cos(a),.13*sin(a);R_=(.50,.05,.04);T(m,'matte',[(.03*cos(a),.21,.03*sin(a)),(x*.6,h*.62,z*.6),(x,h,z)],.0055,6,R_,k=1)
        for j in range(7):
            b=a+(j-3)*.42;y=h-.010*abs(j-3);d=np.array([cos(b),.35,sin(b)]);p=np.array([x,y,z]);q=p+d*.055;T(m,'matte',[tuple(p),tuple(p+d*.03+np.array([0,.008,0])),tuple(q)],.0075,6,R_ if j%2 else (.58,.10,.05),k=1)
            for k in(-1,0,1):e=np.array([cos(b+k*.5),.15+.2*abs(k),sin(b+k*.5)]);rod(m,'matte',tuple(q),tuple(q+e*.022),.0034,(.24,.42,.14),5)
    return m
def starc():   # the stars round the south pole of the sky, each where it belongs, in a wooden frame
    m=M();W=.86;b_(m,'paper',W,W,.010,0,0,.008,(.012,.030,.075),0)
    for s in(-1,1):b_(m,'oak',.035,W+.05,.026,s*(W/2+.008),0,.013,CD,.005);b_(m,'oak',W+.05,.035,.026,0,s*(W/2+.008),.013,CD,.005)
    R_=.40;z=.0145;p=lambda ra,de:(-(90+de)/66*R_*sin(ra*pi/12),(90+de)/66*R_*cos(ra*pi/12))
    for d in(-60,-30):r=(90+d)/66*R_;T(m,'paper',[(r*cos(v),r*sin(v),z-.001) for v in np.linspace(0,2*pi,49)],.0009,4,(.16,.28,.42))
    T(m,'brass',[(R_*1.02*cos(v),R_*1.02*sin(v),z-.001) for v in np.linspace(0,2*pi,65)],.0022,5,(.55,.45,.22))
    for i in range(24):a=i*pi/12;rod(m,'brass',(R_*1.0*sin(a),R_*1.0*cos(a),z),(R_*(1.045 if i%6 else 1.065)*sin(a),R_*(1.045 if i%6 else 1.065)*cos(a),z),.0011,(.55,.45,.22),4)
    for ra,de,rr in((5.39,-69.76,.030),(.877,-72.8,.018)):   # the two Clouds of Magellan
        x,y=p(ra,de);cZ(m,'paper',rr,.0006,x,y,z-.0015,(.05,.09,.16),n=18);cZ(m,'paper',rr*.6,.0008,x+.003,y,z-.0012,(.10,.16,.25),n=16)
    S_=dict(acr=(12.443,-63.10,.8),bcr=(12.795,-59.69,1.2),gcr=(12.519,-57.11,1.6),dcr=(12.252,-58.75,2.8),ecr=(12.356,-60.40,3.6),ace=(14.660,-60.83,-.3),bce=(14.064,-60.37,.6),can=(6.399,-52.70,-.7),ach=(1.629,-57.24,.5),mia=(9.220,-69.72,1.7),avi=(8.375,-59.51,1.9),asp=(9.285,-59.28,2.2),dve=(8.745,-54.71,1.9),kve=(9.369,-55.01,2.5),gve=(8.159,-47.34,1.7),lve=(9.133,-43.43,2.2),atr=(16.811,-69.03,1.9),btr=(15.919,-63.43,2.8),gtr=(15.315,-68.68,2.9),pea=(20.427,-56.74,1.9),agr=(22.137,-46.96,1.7),bgr=(22.711,-46.88,2.1),fom=(22.961,-29.62,1.2),bar=(17.422,-55.53,2.8),aar=(17.531,-49.88,2.9),tsc=(17.622,-43.0,1.9),lsc=(17.560,-37.10,1.6),esc=(16.836,-34.29,2.3),ksc=(17.708,-39.03,2.4),msc=(16.864,-38.05,3.),zsc=(16.910,-42.36,3.6),hsc=(17.203,-43.24,3.3),ant=(16.490,-26.43,1.),aph=(.438,-42.31,2.4),atu=(22.308,-60.26,2.9),bhy=(.429,-77.25,2.8),ahy=(1.980,-61.57,2.9),ghy=(3.787,-74.24,3.2))
    for ab in 'acr gcr|bcr dcr|ace bce|avi asp|asp kve|kve dve|dve avi|dve gve|gve lve|lve kve|atr btr|btr gtr|gtr atr|agr bgr|aar bar|ant esc|esc msc|msc zsc|zsc hsc|hsc tsc|tsc ksc|ksc lsc|bhy ahy|ahy ghy|ghy bhy|avi can'.split('|'):a,b=(p(*S_[k][:2]) for k in ab.split());rod(m,'paper',(*a,z),(*b,z),.0009,(.30,.44,.58),4)
    for k,(ra,de,mg) in S_.items():x,y=p(ra,de);cZ(m,'paper',.0092-.0017*mg,.0022,x,y,z+.0008,(.95,.93,.82) if k not in('gcr','ant') else (.95,.62,.40),n=10)
    return m
def slab(m,mat,P,t,C,z=0):   # a flat shape with a smooth outline, t thick
    k=len(P);V=np.array([(x,y,z+e*t/2) for e in(1,-1) for x,y in P]);c=V[:k].mean(0)
    for e in(0,1):
        v=np.vstack([V[e*k:e*k+k],[[c[0],c[1],z+(1-2*e)*t/2]]]);F=np.array([[k,i,(i+1)%k] for i in range(k)]);n=np.array((0,0,1.-2*e))
        if np.cross(v[F[0][1]]-v[F[0][0]],v[F[0][2]]-v[F[0][0]])@n<0:F=F[:,::-1]
        m.add(mat,v,F,v[:,:2],np.tile(C,(k+1,1)),np.tile(n,(k+1,1)))
    for i in range(k):
        j=(i+1)%k;v=V[[i,j,j+k,i+k]];d=v[1]-v[0];n=np.array((d[1],-d[0],0));n/=np.linalg.norm(n)+1e-9
        if n@(v[0]-c)<0:n=-n
        F=np.array([[0,1,2],[0,2,3]])
        if np.cross(v[1]-v[0],v[2]-v[0])@n<0:F=F[:,::-1]
        m.add(mat,v,F,v[:,1:],np.tile(C,(4,1)),np.tile(n,(4,1)))
def bod():   # a bodyboard leaning on its tail, two swim fins beside it
    m=M();o=M();H=1.06;f=lambda u:(.225+.030*sin(u*pi*.9))*(1 if u<.80 else sqrt(max(0,1-((u-.80)/.26)**2)))
    U=[*np.linspace(.03,.8,12),.86,.91,.95,.98,1.];P=[(f(u),H*u) for u in U]+[(-f(u),H*u) for u in U[::-1]]+[(-.13,0),(-.07,.03),(.07,.03),(.13,0)]
    slab(o,'plas',P,.046,(.9,.9,.9));slab(o,'plas',[(x*1.02,.5*H+(y-.5*H)*1.01) for x,y in P],.018,(.86,.45,.10))
    b_(o,'plas',.045,.045,.012,0,.80,.028,BK,.005);T(o,'plas',[(.03*cos(v)+.0015*v,.755+.022*sin(v)-.0045*v,.030) for v in np.linspace(0,10*pi,61)],.0032,5,BK);b_(o,'plas',.05,.11,.012,.045,.565,.030,BK,.005)
    for s in(-1,1):b_(o,'plas',.05,.28,.004,s*.10,.18,.0265,(.86,.45,.10),0)
    m.merge(o,(0,.008,0),0,1,-.16)
    for s in(-1,1):
        f=M();BW(f,'plas',.13,.07,.13,(0,.035,-.15),(.07,.09,.10),r=.03,seg=1);w=6
        for i in range(w):b_(f,'plas',.12+.016*i,.020-.0016*i,.048,0,.022-.0015*i,-.08+.046*i,(.86,.45,.10) if i>3 else (.07,.09,.10),.002)
        m.merge(f,(s*.13+.02,0,.24+.03*s),s*.15)
    return m
def rok():   # for looking into rock pools: a bucket with a clear bottom, a hand lens, a tray of finds
    m=M();L(m,'plas',[(.088,0),(.118,.20),(.124,.20),(.124,.212),(.110,.212),(.084,.01),(.088,0)],(-.14,0,0),(.05,.33,.40),28);cy(m,'clear',.084,.006,(-.14,.012,0),(.8,.9,.9),n=24);T(m,'steel',[(-.14-.118*cos(v),.20+.02*sin(v),.118*sin(v)) for v in np.linspace(.0,pi,11)],.0035,6,(.6,.6,.62))
    b_(m,'oak',.30,.014,.22,.15,.007,0,(.50,.34,.18),.004);[b_(m,'oak',.30,.030,.010,.15,.018,s*.105,(.50,.34,.18),.003) for s in(-1,1)];[b_(m,'oak',.010,.030,.22,.15+s*.145,.018,0,(.50,.34,.18),.003) for s in(-1,1)];b_(m,'oak',.28,.022,.006,.15,.022,0,(.50,.34,.18),0);[b_(m,'oak',.006,.022,.20,.15+x,.022,0,(.50,.34,.18),0) for x in(-.048,.048)]
    for i,(x,z_) in enumerate(((.055,-.05),(.15,-.05),(.245,-.05),(.055,.05),(.15,.05),(.245,.05))):
        C=((.75,.55,.40),(.62,.62,.66),(.80,.72,.62),(.70,.28,.20),(.28,.36,.34),(.86,.80,.66))[i]
        if i in(0,2):   # a top shell: rings that grow smaller
            for j in range(6):r=.028*(1-j/6.5);ring(m,'gloss',r*.72,r*.34,(x,.020+.0062*j,z_),C if j%2 else tuple(c*.72 for c in C),14,0,6)
        elif i==3:   # a sea star
            for k in range(5):a=k*2*pi/5;rod(m,'matte',(x,.019,z_),(x+.032*cos(a),.016,z_+.032*sin(a)),.0066,C,6);S(m,'matte',.0045,(x+.034*cos(a),.016,z_+.034*sin(a)),C,1,6)
        elif i==1:   # a scallop: ribs like a fan
            for k in range(9):a=-.9+.225*k;rod(m,'gloss',(x,.017,z_+.026),(x+.046*sin(a),.022,z_+.026-.046*cos(a)),.0042,C if k%2 else (.80,.62,.60),6)
        elif i==4:[S(m,'glow' if 0 else 'gloss',.008+.002*(k%3),(x+.022*cos(k*1.9),.021,z_+.020*sin(k*1.9)),((.20,.48,.42),(.55,.70,.68),(.42,.28,.12))[k%3],.6,8) for k in range(7)]
        else:S(m,'gloss',.026,(x,.018,z_),C,.55,14);[rod(m,'gloss',(x,.031,z_),(x+.022*cos(k*pi/3),.022,z_+.022*sin(k*pi/3)),.0022,(.60,.45,.34),5) for k in range(6)]
    o=M();ring(o,'brass',.042,.005,(0,0,0),BR,24,0,7);cy(o,'clear',.040,.005,(0,0,0),(.85,.92,.95),n=20);rod(o,'oak',(.046,0,0),(.13,0,0),.008,CD,8);m.merge(o,(-.02,.010,.17),-.5);return m
def bwl():   # lawn bowls: four dark bowls, a little white jack, a measuring string
    m=M();b_(m,'leather',.40,.012,.30,0,.006,0,(.24,.11,.05),.004)
    for i,(x,z_) in enumerate(((-.11,-.07),(.04,-.08),(-.05,.065),(.11,.06))):
        o=M();S(o,'gloss',.062,(0,0,0),(.045,.030,.030) if i<2 else (.05,.10,.16),.94,24)
        for s in(-1,1):cZ(o,'gloss',.020,.003,0,0,s*.0605,(.80,.74,.58),n=18);cZ(o,'gloss',.013,.004,0,0,s*.0608,(.62,.10,.10) if i<2 else (.10,.34,.40),n=16)
        m.merge(o,(x,.070,z_),.5+i*1.4)
    S(m,'gloss',.032,(.165,.044,-.06),(.86,.86,.82),1,16);L(m,'brass',[(0,0),(.022,0),(.022,.014),(0,.014)],(-.16,.012,.08),BR,16);return m
def pie():   # four small meat pies on a board, a jug of tomato sauce
    m=M();b_(m,'oak',.44,.020,.28,0,.010,0,(.52,.34,.18),.008)
    for i,(x,z_) in enumerate(((-.13,-.065),(.0,-.065),(-.13,.065),(.0,.065))):
        L(m,'matte',[(0,0),(.042,0),(.055,.030),(.060,.031),(.060,.038),(.050,.042),(.020,.046),(0,.046)],(x,.020,z_),(.66,.38,.14),22)
        for k in range(16):a=k*pi/8;S(m,'matte',.0062,(x+.056*cos(a),.056,z_+.056*sin(a)),(.58,.31,.10),.7,6)
        if i!=2:
            for a in(0,pi/2):b_(m,'matte',.030 if a==0 else .004,.002,.004 if a==0 else .030,x,.0665,z_,(.30,.14,.05),0)
        else:cy(m,'gloss',.026,.004,(x,.067,z_),(.55,.05,.02),n=16);S(m,'gloss',.014,(x+.004,.069,z_),(.55,.05,.02),.5,10)
    L(m,'gloss',[(0,0),(.030,0),(.040,.03),(.036,.06),(.028,.075),(.034,.09),(.028,.088),(.022,.072),(0,.07)],(.14,.020,0),(.82,.80,.72),20);T(m,'gloss',[(.175,.085,0),(.205,.075,0),(.198,.045,0),(.176,.035,0)],.005,6,(.82,.80,.72),k=1);return m
def gas():   # three bell shades of etched glass on brass arms, made for gaslight, now electric
    m=M();H=.86;rod(m,'brass',(0,0,0),(0,-H+.22,0),.011,BR,10);L(m,'brass',[(0,0),(.06,0),(.055,.02),(.02,.035),(0,.035)],(0,-.036,0),BR,20);L(m,'brass',[(0,0),(.02,.01),(.045,.05),(.05,.08),(.02,.13),(.012,.18),(0,.18)],(0,-H+.06,0),BR,20);S(m,'brass',.018,(0,-H+.05,0),BR,1.3,10)
    for i in range(3):
        v=i*2*pi/3+.3;c,s=cos(v),sin(v);T(m,'brass',[(.02*c,-H+.16,.02*s),(.12*c,-H+.07,.12*s),(.23*c,-H+.08,.23*s),(.28*c,-H+.17,.28*s),(.28*c,-H+.22,.28*s)],.008,8,BR,k=1)
        T(m,'brass',[((.13+.045*cos(u))*c,-H+.145+.045*sin(u),(.13+.045*cos(u))*s) for u in np.linspace(.4,5.4,11)],.004,6,BR);L(m,'brass',[(0,0),(.030,.005),(.034,.02),(.022,.03),(0,.03)],(.28*c,-H+.215,.28*s),BR,16)
        L(m,'shade',[(.030,0),(.052,.02),(.064,.06),(.062,.09),(.074,.125),(.086,.14),(.082,.14),(.070,.125),(.058,.09),(.060,.06),(.048,.022),(.030,.006)],(.28*c,-H+.24,.28*s),(.95,.90,.80),22);S(m,'glow',.022,(.28*c,-H+.30,.28*s),(1,.90,.70),1.3,10)
    return m
S_='Sydney terrace';_h='sydney australia victorian terrace'
add12(S_,'Outdoors',[('sy_bnc','Garden bench of iron gum leaves','seat cast iron lace patio '+_h,bnc,_ir),('sy_tbl','Round garden table of iron leaves','cast iron lace patio '+_h,tbl,_ir),('sy_chr','Small iron garden chair with leaves','seat cast iron lace patio '+_h,chr_,_ir),('sy_clo','Rotary clothesline with washing','washing line laundry drying yard spin '+_h,clo,_1)])
add12(S_,'Storage',[('sy_chi','Cedar chiffonier with a carved back','sideboard cupboard buffet drawer '+_h,chi,_1)])
add12(S_,'Heating and cooling',[('sy_man','White marble mantelpiece with a coal grate','fireplace fire hearth tiles '+_h,man,_1)])
add12(S_,'Wall art',[('sy_ovr','Arched gilt mirror for over a mantel','overmantel mirror gold frame '+_h,ovr,_1),('sy_str','Chart of the southern stars','southern cross constellations astronomy map learning sky '+_h,starc,_1)],'w')
add12(S_,'Plants',[('sy_vwa','Waratahs in a cream vase','flowers bouquet native red '+_h,vwa,_1),('sy_vfl','Flannel flowers in a small vase','flowers bouquet native white '+_h,vfl,_1),('sy_bnk','Banksia in a tub','native shrub yellow flower patio '+_h,bnk,_1),('sy_kpw','Kangaroo paw in a pot','native flower red patio '+_h,kpw,_1)])
add12(S_,'Outdoor sports',[('sy_bod','Bodyboard and swim fins','surf beach wave '+_h,bod,['#ffffff','#5fb3c4','#f0c24a','#d8645a','#7f9f5a']),('sy_bwl','Set of lawn bowls','bowling green game jack '+_h,bwl,_1)])
add12(S_,'Play',[('sy_rok','Rock pool explorer’s set','beach shells bucket magnifying glass science learning nature '+_h,rok,_1)])
add12(S_,'Food',[('sy_pie','Small meat pies with sauce','snack lunch pastry '+_h,pie,_1)])
add12(S_,'Lamps',[('sy_gas','Brass hanging lamp with three glass bells','gasolier chandelier pendant '+_h,gas,_1)],'c')
LAMP.update(sy_gas=(.55,2.0))
KIT2+=KIT12[K140:]
import opener;opener.OWN['sy_chi']=lambda:chi(1)
