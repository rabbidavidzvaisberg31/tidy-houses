"""Made for the Vienna apartment house of 1898 (runs in kit2's namespace, after kit34): bent beech, white lacquer with black lines, small squares, pierced metal, marble, glass balls on chains. All our own drawing."""
BE5=(.46,.24,.13);WL5=(.95,.94,.90);BL5=(.045,.045,.05);SI5=(.80,.80,.80);GO5=(.86,.64,.26);MB5=(.93,.92,.89);CK5=(.94,.90,.80)
WD5=['#ffffff','#c98f60','#5a3524','#2b2523','#e9e4d6'];LQ5=['#f2efe6','#2c2b2d','#5f7f73','#b8a06a','#8a3b3a','#7b8fa3'];FB5=['#4f6f63','#7a3440','#2f3f5b','#b8944e','#d8d1bf','#7d6b8a','#34343a'];PT5=['#ffffff','#5f7f73','#b8944e','#2c2b2d','#8fa7b5']
bx5=bx4
from basin import bowl,cut,ring_
def wd5(m,p,r=.013,C=BE5,k=6,n=9):T(m,'walnut',p,r,n,C,k=k)   # a bent stick
def rg5(m,mat,R,r,c,C,n=40,rx=0,q=7):ring(m,mat,R,r,c,C,n=n,rx=rx,q=q)
def chk5(m,x0,x1,y0,z,s=.014,rows=2,ax='z',mat='black',C=BL5):   # a row of small dark squares, laid on; ax: which way it faces
    n=max(1,int(round((x1-x0)/s)));s=(x1-x0)/n;P=[];F=[]
    for i in range(n):
        for j in range(rows):
            if (i+j)%2:continue
            k=len(P);a,b,c,d=x0+i*s,x0+i*s+s,y0+j*s,y0+j*s+s;P+=[(a,c,z),(b,c,z),(b,d,z),(a,d,z)] if ax=='z' else [(z,c,b),(z,c,a),(z,d,a),(z,d,b)] if ax=='x' else [(a,z,d),(b,z,d),(b,z,c),(a,z,c)];F+=[[k,k+1,k+2],[k,k+2,k+3]]
    P=np.array(P,float);N=np.tile(dict(z=(0,0,1.),x=(1.,0,0),y=(0,1.,0))[ax],(len(P),1));m.add(mat,P,np.array(F),P[:,:2],C,N)
def ln5(m,x0,x1,y0,y1,z,t=.007,C=BL5,mat='black'):   # a thin dark frame drawn on a door
    for y in(y0,y1):pbx(m,mat,x1-x0+t,t,.002,((x0+x1)/2,y,z),C)
    for x in(x0,x1):pbx(m,mat,t,y1-y0,.002,(x,(y0+y1)/2,z),C)
def prc5(m,w,h,at,nx,ny,mat='gloss',C=WL5,ry=0,t=.0035,b=.30):   # sheet metal pierced with small squares
    o=M();a,c=w/nx,h/ny
    for i in range(nx+1):pbx(o,mat,a*b if 0<i<nx else a*b*1.6,h,t,(-w/2+a*i,h/2,0),C)
    for j in range(ny+1):pbx(o,mat,w,c*b if 0<j<ny else c*b*1.6,t,(0,c*j,0),C)
    m.merge(o,at,ry=ry)
def cas5(m,w,h,d,x=0,y=0,z=0,C=WL5,mat='gloss'):boxj(m,w,h,d,x,y,z,C,mat)
def dr5(m,w,h,x,y,z,k=1,C=WL5,mat='gloss',sq=True):   # a door or drawer front with a drawn frame and a square pull
    bx5(m,mat,w-.008,h-.008,.018,x,y+.004,z,C);i=min(.035,w*.12,h*.18);ln5(m,x-w/2+i,x+w/2-i,y+i,y+h-i,z+.0095,.006);kx=x+(k*(w/2-i-.03) if abs(k)==1 and h>w*.8 else 0);ky=y+h*.52
    if sq:bx5(m,'brass',.030,.030,.014,kx,ky-.015,z+.016,GO5,r=.002);chk5(m,x-w/2+i+.012,x-w/2+i+.054,y+h-i-.054,z+.0098,.014,3) if h>.35 else None
def ball5(m,x,y,z,r=.022,C=BL5,mat='black'):S(m,mat,r,(x,y,z),C,n=14)
# ---------- seats
def vncaf():   # the light chair of every cafe: six sticks bent over steam and a round seat
    m=M();R=.20;rg5(m,'walnut',R,.017,(0,.450,0),BE5,n=36);cy(m,'rattan',R-.008,.008,(0,.450,0),(.95,.82,.60),n=36);wd5(m,[(-.165,.0,-.215),(-.155,.44,-.165),(-.180,.68,-.215),(-.135,.84,-.262),(0,.895,-.285),(.135,.84,-.262),(.180,.68,-.215),(.155,.44,-.165),(.165,.0,-.215)],.0145,k=5);wd5(m,[(-.105,.45,-.165),(-.110,.62,-.195),(-.075,.745,-.228),(0,.785,-.240),(.075,.745,-.228),(.110,.62,-.195),(.105,.45,-.165)],.010,k=5);[wd5(m,[(s*.12,.44,.135),(s*.145,.22,.165),(s*.175,.0,.215)],.0145,k=4) for s in(-1,1)];rg5(m,'walnut',.155,.0085,(0,.255,0),BE5,n=32);return m
def vnarm(n=1):   # bent hoop arms with a row of slim slats, black balls where wood meets wood
    m=M();w=.70*n+(.0 if n==1 else .10);d=.72
    for s in(-1,1):
        x=s*w/2;wd5(m,[(x,.02,d/2),(x,.58,d/2),(x,.665,d/2-.09),(x,.665,-d/2+.10),(x,.58,-d/2),(x,.02,-d/2)],.019,k=5,n=11);wd5(m,[(x,.16,d/2),(x,.16,-d/2)],.012,k=0)
        for z in np.linspace(-d/2+.12,d/2-.12,6):pbx(m,'walnut',.012,.49,.020,(x,.41,z),BE5)
        [ball5(m,x-s*.004,y,z) for z in(-d/2,d/2) for y in(.02,)];[ball5(m,x-s*.025,.225,z,.018) for z in(-d/2+.02,d/2-.02)]
    bx5(m,'walnut',w-.02,.055,.030,0,.21,d/2-.02,BE5);bx5(m,'walnut',w-.02,.055,.030,0,.21,-d/2+.03,BE5);bx5(m,'walnut',w-.04,.016,d-.06,0,.245,0,BE5);o=M();wd5(o,[(-w/2+.03,0,0),(-w/2+.03,.46,0),(-w/2+.12,.545,0),(w/2-.12,.545,0),(w/2-.03,.46,0),(w/2-.03,0,0)],.016,k=5);[pbx(o,'walnut',.020,.50,.010,(x,.27,0),BE5) for x in np.linspace(-w/2+.12,w/2-.12,7*n)];m.merge(o,(0,.24,-d/2+.05),rx=-.17)
    for i in range(n):x=(i-(n-1)/2)*.70;cush(m,.66,.13,d-.10,(x,.325,.02),'linen',puff=.022);cush(m,.62,.36,.10,(x,.56,-d/2+.15),'linen',puff=.022,rx=-.17)
    return m
def vntub():   # a round tub of cloth, piped in black and white, on short square feet
    m=M();R=.38;t=np.linspace(0,pi,23);w=.115;zf=.32
    arc=lambda q:[(q*np.cos(a),-q*np.sin(a)) for a in t];out=[(R,zf),(R,.16)]+arc(R)+[(-R,.16),(-R,zf)];q=R-w;inn=[(-q,zf),(-q,.16)]+arc(q)[::-1]+[(q,.16),(q,zf)];p=np.array([(R-w/2,zf-.01),(R-w/2,.16)]+arc(R-w/2)+[(-R+w/2,.16),(-R+w/2,zf-.01)]);d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[-d[:,1],d[:,0]];nn*=np.sign((nn*p).sum(1))[:,None];h=w/2;e=.022
    pr=[(h,.10),(h,.25),(h,.45),(h,.70-e),(h-e*.3,.70-e*.3),(h-e,.70),(0,.703),(-h+e,.70),(-h+e*.3,.70-e*.3),(-h,.70-e),(-h,.45),(-h,.25),(-h,.10)];P=np.array([[p[i,0]+nn[i,0]*q_,y_,p[i,1]+nn[i,1]*q_] for i in range(len(p)) for q_,y_ in pr]);k=len(pr);F=np.array([f for i in range(len(p)-1) for j in range(k-1) for f in([i*k+j,i*k+j+1,(i+1)*k+j+1],[i*k+j,(i+1)*k+j+1,(i+1)*k+j])]);t0=P[F[2*(k//2)]] ;n0=np.cross(t0[1]-t0[0],t0[2]-t0[0]);F=F if n0[1]>0 else F[:,::-1];m.add('linen',P,F,np.c_[P[:,0]+P[:,2],P[:,1]],(1,1,1),smooth(P,F));[bx5(m,'linen',w-.012,.585,.03,s*(R-w/2),.105,zf-.016,(1,1,1),r=.010) for s in(-1,1)];cush(m,2*q-.01,.19,.62,(0,.355,.03),'linen',puff=.02);bx5(m,'linen',2*q,.17,.10,0,.10,.26,(1,1,1),r=.02)
    for y in(.692,.112):T(m,'black',[(x*1.004,y,z*1.004) for x,z in out],.0065,6,BL5)
    for s in(-1,1):T(m,'black',[(s*R,.112,zf+.001),(s*R,.692,zf+.001),(s*q,.692,zf+.001),(s*q,.45,zf+.001)],.0065,6,BL5)
    [bx5(m,'black',.05,.10,.05,a*.26,0,b*.22,BL5) for a in(-1,1) for b in(-1,1)];return m
def vnlou():   # rocking chair made of a few long loops, with a cane seat
    m=M()
    for s in(-1,1):
        x=s*.26;wd5(m,[(x,.115,-.62),(x,.035,-.30),(x,.018,.0),(x,.035,.30),(x,.13,.58),(x,.31,.60),(x,.42,.44),(x,.36,.24),(x,.20,.10),(x,.12,-.10),(x,.17,-.34),(x,.34,-.40),(x,.62,-.36),(x,.70,-.18),(x,.66,.06),(x,.50,.22)],.015,k=5,n=10);wd5(m,[(x*.92,.44,.36),(x*.92,.36,.10),(x*.92,.34,-.12),(x*.92,.60,-.32),(x*.92,1.02,-.56),(x*.92,1.10,-.62)],.014,k=5);wd5(m,[(x,.115,-.62),(x*.96,.30,-.42),(x*.92,.52,-.27)],.012,k=5)
    [wd5(m,[(-.25,y,z),(.25,y,z)],.012,k=0) for y,z in((.115,-.60),(.12,.56),(.44,.36),(1.10,-.62),(.36,.10),(.70,-.18))]
    C=curve([(0,.435,.35),(0,.355,.10),(0,.345,-.12),(0,.60,-.325),(0,1.0,-.55),(0,1.085,-.61)],6);u=np.linspace(-.235,.235,2);P=np.array([[x,p[1],p[2]] for p in C for x in u]);k=len(C);F=np.array([f for i in range(k-1) for f in([2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2])]);U_=np.c_[P[:,0],np.repeat(np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))],2)];N=smooth(P,F);q=1 if N[:,1].mean()>0 else -1;F=F if q>0 else F[:,::-1];N=N*q;m.add('rattan',P+N*.004,F,U_,(.95,.82,.60),N);m.add('rattan',P-N*.004,F[:,::-1],U_,(.80,.68,.48),-N);return m
def vnstl():m=M();cy(m,'gloss',.17,.022,(0,.44,0),WL5,n=36);T(m,'black',[(.171*np.cos(a),.452,.171*np.sin(a)) for a in np.linspace(0,2*pi,33)],.004,6,BL5);[(bx5(m,'gloss',.028,.44,.028,a*.105,0,b*.105,WL5),ball5(m,a*.105,.30,b*.105,.022)) for a in(-1,1) for b in(-1,1)];bx5(m,'gloss',.24,.014,.24,0,.13,0,WL5);return m
def vnben(w=1.30,out=0):   # hall bench, white, with a back of squares; the garden one has slats
    m=M();d=.44;C=WL5
    for s in(-1,1):[bx5(m,'gloss',.045,.44 if z>0 else .92,.045,s*(w/2-.025),0,z,C) for z in(d/2-.025,-d/2+.025)];bx5(m,'gloss',.045,.045,d+.02,s*(w/2-.025),.62,0,C);bx5(m,'gloss',.045,.20,.045,s*(w/2-.025),.43,d/2-.025,C);bx5(m,'gloss',.030,.05,d-.06,s*(w/2-.025),.10,0,C)
    [bx5(m,'gloss',w,.028,.10,0,.42,-d/2+.06+.108*i,C) for i in range(4)] if out else bx5(m,'gloss',w-.02,.05,d,0,.39,0,C);bx5(m,'gloss',w-.04,.06,.026,0,.34,d/2-.02,C)
    for y in(.55,.87):bx5(m,'gloss',w-.06,.040,.030,0,y,-d/2+.025,C)
    n=round((w-.1)/.10);[pbx(m,'gloss',.016,.30,.016,(-w/2+.05+(w-.1)*i/n,.72,-d/2+.025),C) for i in range(1,n)];[pbx(m,'gloss',w-.08,.016,.016,(0,.59+.093*j,-d/2+.025),C) for j in(1,2)];[pbx(m,'black',.035,.035,.018,(-w/2+.05+(w-.1)*(i+.5)/n,.73,-d/2+.025),BL5) for i in range(0,n,2)] if not out else None
    out or cush(m,w-.10,.07,d-.05,(0,.475,.01),'linen',puff=.012);return m
def vnchs():   # daybed with one rolled end
    m=M();w,d=1.78,.72;bx5(m,'gloss',w,.06,d,0,.17,0,WL5);[(bx5(m,'gloss',.05,.17,.05,a*(w/2-.05),0,b*(d/2-.05),WL5),ball5(m,a*(w/2-.05),.15,b*(d/2-.02),.018)) for a in(-1,1) for b in(-1,1)];chk5(m,-w/2+.02,w/2-.02,.186,d/2+.0008,.0142,2);cush(m,w-.04,.17,d-.02,(0,.31,0),'linen',puff=.02);T(m,'linen',[(-w/2+.13,.50,-d/2+.01),(-w/2+.13,.50,d/2-.01)],.13,24,(1,1,1));[cy(m,'gloss',.055,.006,(-w/2+.13,.50,s*(d/2-.005)),WL5,rx=pi/2,n=20) for s in(-1,1)];cush(m,.10,.30,d-.06,(-w/2+.05,.42,0),'linen',puff=.02);cush(m,.36,.12,.36,(-w/2+.34,.46,.02),'linen',puff=.04,rz=.35);return m
# ---------- tables
def vncof(R=.36,h=.54):   # round table on a bundle of bent legs
    m=M();cy(m,'marbt' if R<.34 else 'walnut',R,.022,(0,h-.022,0),MB5 if R<.34 else BE5,n=48);rg5(m,'walnut',R-.012,.014,(0,h-.030,0),BE5,n=44);[wd5(m,[(.05*np.cos(a),h-.05,.05*np.sin(a)),(.045*np.cos(a),h*.55,.045*np.sin(a)),(R*.62*np.cos(a),.16,R*.62*np.sin(a)),(R*.80*np.cos(a),.0,R*.80*np.sin(a))],.014,k=5) for a in np.arange(4)*pi/2+pi/4];[wd5(m,[(.05*np.cos(a),h*.62,.05*np.sin(a)),(R*.55*np.cos(a),h*.80,R*.55*np.sin(a)),(R*.86*np.cos(a),h-.035,R*.86*np.sin(a))],.010,k=5) for a in np.arange(4)*pi/2+pi/4];rg5(m,'brass',.062,.008,(0,h*.57,0),GO5,n=24);return m
def vncaft():   # cafe table: white marble on an iron foot
    m=M();h=.74;cy(m,'marbt',.33,.024,(0,h-.024,0),MB5,n=48);T(m,'brass',[(.332*np.cos(a),h-.012,.332*np.sin(a)) for a in np.linspace(0,2*pi,45)],.0065,6,GO5);L(m,'black',[(0,0),(.020,0),(.032,.10),(.019,.20),(.017,.52),(.030,.58),(.09,.645),(0,.645)],(0,.07,0),BL5,n=20);[T(m,'black',[(.02*np.cos(a),.17,.02*np.sin(a)),(.13*np.cos(a),.14,.13*np.sin(a)),(.235*np.cos(a),.035,.235*np.sin(a)),(.262*np.cos(a),.014,.262*np.sin(a))],.013,8,BL5,k=5) for a in np.arange(3)*2*pi/3+.5];return m
def vndin(w=1.90,d=1.02):   # oval dining table on two square columns
    m=M();h=.75;a=np.linspace(0,2*pi,57)[:-1];sq=lambda v:np.sign(v)*abs(v)**.62;Q=np.array([(w/2*sq(np.cos(t)),d/2*sq(np.sin(t))) for t in a]);slab(m,'walnut',Q,h-.032,.032,BE5,.008);slab(m,'walnut',Q*[.90,.84],h-.10,.07,BE5,.004)
    for s in(-1,1):
        bx5(m,'walnut',.17,h-.16,.17,s*.50,.06,0,BE5,r=.005);bx5(m,'walnut',.30,.06,.66,s*.50,0,0,BE5,r=.010);[pbx(m,'brass',.022,.022,.004,(s*.50+q*.034,.46+j*.034,z*.0865),GO5) for q in(-1,0,1) for j in(-1,0,1) if (q+j)%2==0 for z in(-1,1)];[bx5(m,'brass',.06,.03,.06,s*.50,0,q*.31,GO5) for q in(-1,1)]
    bx5(m,'walnut',.90,.07,.05,0,.16,0,BE5);return m
def vnnes():   # four tables that slide into one another
    m=M()
    for i in range(4):
        w,h,d=.60-.085*i,.70-.055*i,.40-.02*i;x=0;z=.0+.075*i;[wd5(m,[(x+s*(w/2),.0,z+q*(d/2-.03)),(x+s*(w/2),h-.02,z+q*(d/2-.03))],.010,k=0,n=8) for s in(-1,1) for q in(-1,1)];[wd5(m,[(x+s*w/2,.02,z-d/2+.03),(x+s*w/2,.02,z+d/2-.03)],.009,k=0,n=8) for s in(-1,1)];wd5(m,[(x-w/2,.10,z-d/2+.03),(x+w/2,.10,z-d/2+.03)],.008,k=0,n=8);bx5(m,'walnut',w+.03,.016,d,x,h-.016,z,BE5);chk5(m,x-w/2+.02,x+w/2-.02,z+d/2-.034,h+.0008,.014,2,'y','brass',GO5)
    return m
def vndsk():   # writing desk whose front folds down, inlaid with squares of gilded brass
    m=M();w,d,h=.98,.52,1.18;cas5(m,w,.46,d-.08,0,h-.46,-.04,BE5,'walnut');[bx5(m,'walnut',.05,h-.46,.05,a*(w/2-.03),0,b*(d/2-.07)-.04,BE5) for a in(-1,1) for b in(-1,1)];bx5(m,'walnut',w,.03,d+.16,0,h-.49,.08,BE5);bx5(m,'walnut',w-.05,.13,.02,0,h-.62,d/2-.08,BE5)
    for i in range(3):bx5(m,'walnut',.02,.42,d-.12,(i-1)*.30,h-.44,-.04,BE5)
    bx5(m,'walnut',w-.05,.016,d-.12,0,h-.24,-.04,BE5);[bx5(m,'paper',.018+.008*(i%3),.15,.17,-.42+.032*i,h-.224,-.06,[(.6,.3,.25),(.35,.42,.36),(.86,.80,.62)][i%3]) for i in range(6)];[dr5(m,.27,.17,.30,h-.44,.14,0,BE5,'walnut')]
    for i in range(12):
        for j in range(2):(i+j)%2==0 and pbx(m,'brass',.026,.026,.003,(-.42+.077*i,h-.62+.045+j*.045,d/2-.0685),GO5)
    [pbx(m,'brass',.055,.012,.055,(a*(w/2-.03),.012,b*(d/2-.07)-.04),GO5) for a in(-1,1) for b in(-1,1)];bx5(m,'walnut',w+.04,.026,d-.04,0,h,-.04,BE5);return m
def vncon():m=M();w,d,h=1.05,.34,.82;bx5(m,'marbt',w,.026,d,0,h-.026,0,MB5,r=.004);bx5(m,'gloss',w-.06,.10,d-.05,0,h-.126,0,WL5);chk5(m,-w/2+.04,w/2-.04,h-.105,d/2-.0242,.0165,3);[bx5(m,'gloss',.038,h-.12,.038,a*(w/2-.055),0,b*(d/2-.05),WL5) for a in(-1,1) for b in(-1,1)];bx5(m,'gloss',w-.10,.018,d-.07,0,.16,0,WL5);[ball5(m,a*(w/2-.055),h-.145,d/2-.028,.016) for a in(-1,1)];return m
def vnnst():m=M();w,h,d=.42,.66,.36;cas5(m,w,.34,d,0,h-.34);dr5(m,w-.03,.15,0,h-.165,d/2-.008);pbx(m,'gloss',w-.04,.012,d-.02,(0,h-.17,0),WL5);[bx5(m,'gloss',.032,h-.32,.032,a*(w/2-.018),0,b*(d/2-.018),WL5) for a in(-1,1) for b in(-1,1)];bx5(m,'marbt',w+.02,.018,d+.02,0,h,0,MB5);return m
def vnpst():m=M();w,h=.28,.86;[bx5(m,'gloss',.024,h,.024,a*(w/2-.012),0,b*(w/2-.012),WL5) for a in(-1,1) for b in(-1,1)];bx5(m,'gloss',w+.05,.022,w+.05,0,h-.01,0,WL5);[prc5(m,w-.04,.16,(q*(w/2-.012) if ax else 0,h-.20,0 if ax else q*(w/2-.012)),4,3,ry=pi/2 if ax else 0) for ax in(0,1) for q in(-1,1)];bx5(m,'gloss',w,.018,w,0,.14,0,WL5);return m
# ---------- storage
def vnbuf():   # sideboard: mirror and shelf above, checkered band, drawers and doors below
    m=M();w,h,d=1.56,.92,.50;cas5(m,w,h-.06,d,0,.06);bx5(m,'black',w-.06,.06,d-.06,0,0,-.01,BL5);[dr5(m,w/3-.012,.17,(i-1)*(w/3-.006),h-.20,d/2-.008,0) for i in range(3)];chk5(m,-w/2+.03,w/2-.03,h-.235,d/2+.0012,.015,2);bx5(m,'gloss',w-.04,.034,.016,0,h-.237,d/2-.008,WL5)
    [dr5(m,w/3-.012,.60,(i-1)*(w/3-.006),.075,d/2-.008,(1,-1,-1)[i]) for i in range(3)];bx5(m,'marbt',w+.03,.026,d+.03,0,h,0,MB5);y=h+.026;[bx5(m,'gloss',.045,.56,.045,s*(w/2-.04),y,-d/2+.05,WL5) for s in(-1,1)];bx5(m,'gloss',w-.04,.56,.018,0,y,-d/2+.02,WL5);quad(m,'mirror',w-.16,.36,(0,y+.21,-d/2+.031));bx5(m,'gloss',w,.022,.22,0,y+.44,-d/2+.12,WL5);prc5(m,w-.12,.08,(0,y+.462,-d/2+.215),20,2);[T(m,'brass',[(s*(w/2-.04),y,.04-d/2+.16),(s*(w/2-.04),y+.44,.04-d/2+.16)],.007,8,GO5) for s in(-1,1)];return m
def vnvit():   # display cabinet, all glass over a low base
    m=M();w,h,d=.84,1.72,.38;[bx5(m,'black',.030,h,.030,a*(w/2-.015),0,b*(d/2-.015),BL5) for a in(-1,1) for b in(-1,1)];bx5(m,'black',w,.030,d,0,h-.03,0,BL5);bx5(m,'black',w,.30,d-.01,0,.10,0,BL5);[pbx(m,'brass',.03,.03,.004,(-.30+.12*i+.0,.25+.045*(-1)**i,d/2-.004),GO5) for i in range(6)]
    for y in(.82,1.24):pbx(m,'clear',w-.06,.008,d-.05,(0,y,0),(1,1,1))
    pbx(m,'paper',w-.05,h-.44,.006,(0,.41+(h-.44)/2,-d/2+.018),CK5);[pbx(m,'black',.014,h-.44,.014,(x,.41+(h-.44)/2,d/2-.012),BL5) for x in(0,)];[pbx(m,'black',w/8,.010,.012,(-w/2+w/8*(i+.5),h-.17,d/2-.012),BL5) for i in range(8)];[pbx(m,'black',.010,.14,.012,(-w/2+w/8*i,h-.10,d/2-.012),BL5) for i in range(1,8)];pbx(m,'clear',w-.05,h-.43,.004,(0,.41+(h-.43)/2,d/2-.015),(1,1,1));[pbx(m,'clear',.004,h-.43,d-.05,(s*(w/2-.015),.41+(h-.43)/2,0),(1,1,1)) for s in(-1,1)];[bx5(m,'brass',.022,.05,.018,s*.035,.92,d/2+.002,GO5) for s in(-1,1)]
    g=[(-.24,.40,'ceramic',(.35,.50,.45),.055),(.04,.40,'gloss',(.70,.52,.25),.06),(.26,.40,'ceramic',(.9,.88,.8),.045),(-.20,.824,'gloss',(.30,.36,.52),.045),(.12,.824,'ceramic',(.75,.40,.36),.05),(-.06,1.244,'gloss',(.52,.42,.58),.05),(.24,1.244,'ceramic',(.92,.90,.84),.045)];[L(m,mt,[(0,0),(r*.6,0),(r,r*.8),(r*.9,r*1.8),(r*.4,r*2.6),(r*.55,r*3.),(r*.45,r*3.),(0,r*2.6)],(x,y,0),c,n=22) for x,y,mt,c,r in g];return m
def vnwdr():   # tall wardrobe, black lines and small squares on white
    m=M();w,h,d=1.34,2.02,.58;cas5(m,w,h-.08,d,0,.08);[bx5(m,'gloss',.06,.08,.06,a*(w/2-.03),0,b*(d/2-.03),WL5) for a in(-1,1) for b in(-1,1)];[dr5(m,w/2-.010,h-.40,s*(w/4-.004),.36,d/2-.008,-s) for s in(-1,1)];dr5(m,w-.014,.25,0,.10,d/2-.008,0);bx5(m,'gloss',w+.07,.030,d+.05,0,h,.01,WL5);bx5(m,'gloss',w+.02,.045,d+.01,0,h-.045,0,WL5);chk5(m,-w/2+.02,w/2-.02,h-.040,d/2+.0062,.0155,2)
    for s in(-1,1):
        for i in range(3):
            for j in range(3):pbx(m,'brass' if (i+j)%2==0 else 'black',.034,.034,.003,(s*w/4+(i-1)*.044,1.52+(j-1)*.044,d/2+.0025),GO5 if (i+j)%2==0 else BL5)
        pbx(m,'black',.006,.86,.002,(s*w/4,1.02,d/2+.0015),BL5)
    return m
def vndrs():   # dressing table: drawers each side of a tall glass
    m=M();w,h,d=1.16,.72,.44;[(cas5(m,.32,h,d,s*(w/2-.16)),[dr5(m,.30,.21,s*(w/2-.16),.05+.218*i,d/2-.008,0) for i in range(3)],bx5(m,'marbt',.34,.02,d+.02,s*(w/2-.16),h,0,MB5)) for s in(-1,1)];bx5(m,'gloss',w-.62,.03,d-.02,0,.42,0,WL5);[bx5(m,'gloss',.04,1.16,.04,s*(w/2-.34),.45,-d/2+.03,WL5) for s in(-1,1)];bx5(m,'gloss',w-.60,.05,.04,0,1.59,-d/2+.03,WL5);bx5(m,'gloss',w-.66,1.14,.014,0,.45,-d/2+.02,WL5);quad(m,'mirror',w-.72,1.10,(0,1.02,-d/2+.029));chk5(m,-w/2+.34,w/2-.34,1.60,-d/2+.0508,.0144,2);return m
def vnbks():   # tall open bookcase with a frieze of squares
    m=M();w,h,d=1.00,1.96,.32;cas5(m,w,h,d,0,0,0,BE5,'walnut');[bx5(m,'walnut',w-.04,.020,d-.02,0,y,0,BE5) for y in(.42,.78,1.14,1.48)];dr5(m,w/2-.024,.39,-w/4+.006,.024,d/2-.012,1,BE5,'walnut');dr5(m,w/2-.024,.39,w/4-.006,.024,d/2-.012,-1,BE5,'walnut');bx5(m,'walnut',w-.04,.10,.016,0,h-.122,d/2-.012,BE5);[pbx(m,'brass',.030,.030,.004,(-w/2+.08+(w-.16)*i/13,h-.072+(.018 if i%2 else -.018),d/2-.0025),GO5) for i in range(14)];bx5(m,'walnut',w+.05,.026,d+.03,0,h,.0,BE5);return m
def vncot():   # coat tree of bent wood
    m=M();T(m,'walnut',[(0,.05,0),(0,1.82,0)],.021,14,BE5);ball5(m,0,1.84,0,.030);A_=np.arange(4)*pi/2+pi/4
    for a in A_:
        c,s=np.cos(a),np.sin(a);q=lambda r,y:(r*c,y,r*s);wd5(m,[q(.02,.62),q(.06,.36),q(.20,.18),q(.275,.03),q(.255,.012),q(.23,.03)],.013,k=5);wd5(m,[q(.02,1.40),q(.07,1.56),q(.20,1.62),q(.25,1.74),q(.215,1.80),q(.18,1.76)],.0125,k=5);b=a+pi/4;c,s=np.cos(b),np.sin(b);wd5(m,[q(.02,1.28),q(.08,1.36),q(.16,1.38),q(.19,1.46)],.011,k=5)
    rg5(m,'walnut',.19,.010,(0,.42,0),BE5,n=36);return m
def vnumb():   # umbrella stand of pierced white metal
    m=M();w,h=.24,.56;[prc5(m,w,h-.03,(q*w/2 if ax else 0,.02,0 if ax else q*w/2),6,14,ry=pi/2 if ax else 0) for ax in(0,1) for q in(-1,1)];bx5(m,'gloss',w+.02,.02,w+.02,0,0,0,WL5);T(m,'black',[(-.05,.03,.02),(-.09,.80,-.05),(-.085,.87,-.05),(-.045,.88,-.03),(-.035,.84,-.03)],.010,8,BL5,k=3);T(m,'walnut',[(.05,.03,-.03),(.08,.84,.05)],.010,8,BE5);S(m,'brass',.022,(.081,.855,.051),GO5);return m
def vnnew():   # newspapers on wooden holders, as in a cafe
    m=M();bx5(m,'walnut',.62,.05,.035,0,.28,.018,BE5)
    for i in range(3):x=(i-1)*.19;T(m,'walnut',[(x,.30,.075),(x,-.42,.075)],.010,8,BE5);bx5(m,'paper',.15,.62,.012,x+.074,-.34,.078,(.93,.91,.85),r=.002);[pbx(m,'black',.10,.004,.001,(x+.078,.22-.036*j,.0848),(.35,.35,.35)) for j in range(9)];pbx(m,'black',.11,.018,.001,(x+.078,.252,.0848),BL5);pbx(m,'black',.10,.075,.001,(x+.078,-.135,.0848),(.45,.44,.42));[pbx(m,'black',.10,.004,.001,(x+.078,-.20-.034*j,.0848),(.35,.35,.35)) for j in range(4)];T(m,'brass',[(x,.315,.02),(x,.33,.06),(x,.30,.085)],.005,6,GO5)
    return m
# ---------- beds
def vnbed(w=1.62):
    m=M();l=2.06;C=WL5
    for z,h in((-l/2,1.18),(l/2,.66)):
        bx5(m,'gloss',w+.10,h-.14,.045,0,.12,z,C);[(bx5(m,'gloss',.06,h+.02,.06,s*(w/2+.05),0,z,C),ball5(m,s*(w/2+.05),h+.045,z,.030)) for s in(-1,1)];bx5(m,'gloss',w+.10,.03,.07,0,h-.03,z,C);q=1;zf=z+.0235
        ln5(m,-w/2+.05,w/2-.05,.40 if z<0 else .20,h-.09,zf,.008);n=9 if w>1.2 else 5;[pbx(m,'brass' if i%2==0 else 'black',.045,.045,.003,((i-(n-1)/2)*.075,h-.18,zf+.001),GO5 if i%2==0 else BL5) for i in range(n)]
    [bx5(m,'gloss',.04,.17,l-.06,s*(w/2+.02),.18,0,C) for s in(-1,1)];cush(m,w-.02,.20,l-.08,(0,.38,0),'cotton',puff=.015);cush(m,w+.04,.10,1.46,(0,.50,.27),'linen',puff=.026);cush(m,w+.02,.055,.28,(0,.545,-.36),'cotton',puff=.010);P=2 if w>1.2 else 1;[cush(m,.64,.15,.42,((i-(P-1)/2)*.76,.545,-.78),'cotton',puff=.035,rx=-.25) for i in range(P)];return m
# ---------- lamps
def shd5(m,r,h,c,mat='shade',C=(1,.97,.90)):L(m,mat,[(0,h),(r*.35,h*.99),(r*.72,h*.80),(r*.88,h*.60),(r*.95,h*.42),(r,0),(r-.004,0),(r*.93,h*.40),(r*.70,h*.76),(0,h*.95)][::-1],c,C,n=32,fl=False)
def vnlus():   # twelve small globes on straight chains under a brass ring
    m=M();cy(m,'brass',.07,.03,(0,-.03,0),GO5,n=28);[T(m,'brass',[(.05*np.cos(a),-.03,.05*np.sin(a)),(.30*np.cos(a),-.34,.30*np.sin(a))],.0035,6,GO5) for a in np.arange(6)*pi/3];rg5(m,'brass',.30,.012,(0,-.34,0),GO5,n=48);rg5(m,'brass',.16,.009,(0,-.34,0),GO5,n=36);[bx5(m,'brass',.03,.03,.03,.30*np.cos(a),-.355,.30*np.sin(a),GO5) for a in np.arange(8)*pi/4]
    for k,(R,n,y) in enumerate(((.30,8,-.60),(.16,4,-.74))):
        for i in range(n):a=(i+.5*k)*2*pi/n;x,z=R*np.cos(a),R*np.sin(a);T(m,'brass',[(x,-.35,z),(x,y+.055,z)],.0025,5,GO5);cy(m,'brass',.018,.022,(x,y+.035,z),GO5,n=14);S(m,'glow',.042,(x,y,z),(1,.93,.80),n=16)
    return m
def vnpen():m=M();cy(m,'brass',.055,.022,(0,-.022,0),GO5,n=26);T(m,'brass',[(0,-.02,0),(0,-.52,0)],.0055,8,GO5);bx5(m,'brass',.09,.05,.09,0,-.57,0,GO5);[pbx(m,'black',.012,.030,.002,(q*.022,-.545,.0462),BL5) for q in(-1,0,1)];S(m,'shade',.135,(0,-.69,0),(1,.96,.88),n=30);rg5(m,'brass',.136,.005,(0,-.69,0),GO5,n=44);cy(m,'brass',.02,.014,(0,-.836,0),GO5,n=16);return m
def vnbul():m=M();bx5(m,'brass',.20,.022,.20,0,-.022,0,GO5);S(m,'shade',.085,(0,-.095,0),(1,.96,.88),n=24);[ball5(m,a*.08,-.03,b*.08,.010) for a in(-1,1) for b in(-1,1)];return m
def vnsky():   # flat ceiling light: a square of milk glass in a pierced frame
    m=M();w=.52;[prc5(m,w,.07,(q*w/2 if ax else 0,-.09,0 if ax else q*w/2),13,2,'brass',GO5,ry=pi/2 if ax else 0) for ax in(0,1) for q in(-1,1)];pbx(m,'shade',w-.01,.008,w-.01,(0,-.082,0),(1,.97,.90));bx5(m,'brass',w+.02,.018,w+.02,0,-.018,0,GO5);[pbx(m,'brass',.007,.006,w,(q*w/6,-.088,0),GO5) for q in(-1,1)];[pbx(m,'brass',w,.006,.007,(0,-.088,q*w/6),GO5) for q in(-1,1)];return m
def vntbl():m=M();L(m,'brass',[(0,0),(.085,0),(.085,.014),(.030,.030),(.018,.06),(.016,.26),(0,.26)],(0,0,0),GO5,n=28);shd5(m,.155,.13,(0,.24,0),'brass',GO5);S(m,'glow',.045,(0,.245,0),(1,.92,.78),n=16);[ball5(m,.152*np.cos(a),.232,.152*np.sin(a),.009,GO5,'brass') for a in np.linspace(0,2*pi,19)[:-1]];return m
def vntb2():m=M();bx5(m,'black',.11,.018,.11,0,0,0,BL5);[pbx(m,'brass',.010,.22,.010,(a*.030,.125,b*.030),GO5) for a in(-1,1) for b in(-1,1)];S(m,'shade',.080,(0,.30,0),(1,.96,.88),n=24);bx5(m,'brass',.08,.014,.08,0,.222,0,GO5);return m
def vnflo():m=M();bx5(m,'black',.27,.024,.27,0,0,0,BL5);[pbx(m,'brass',.012,1.36,.012,(a*.038,.70,b*.038),GO5) for a in(-1,1) for b in(-1,1)];[bx5(m,'black',.095,.03,.095,0,y,0,BL5) for y in(.30,.80,1.30)];shd5(m,.225,.17,(0,1.40,0));S(m,'glow',.05,(0,1.42,0),(1,.92,.78),n=16);ball5(m,0,1.585,0,.018);[ball5(m,.222*np.cos(a),1.385,.222*np.sin(a),.010,GO5,'brass') for a in np.linspace(0,2*pi,25)[:-1]];return m
def vnsco():m=M();bx5(m,'brass',.10,.26,.014,0,0,.007,GO5);chk5(m,-.036,.036,.17,.0148,.012,5);T(m,'brass',[(0,.10,.014),(0,.10,.13)],.007,8,GO5);T(m,'brass',[(0,.10,.13),(0,.06,.13)],.007,8,GO5);S(m,'shade',.062,(0,.0,.13),(1,.96,.88),n=22);cy(m,'brass',.03,.02,(0,.05,.13),GO5,n=18);return m
# ---------- warmth
def vnstv():   # tall stove of white tiles
    m=M();w,d,h=.78,.56,2.02;C=(.93,.93,.89);G5=(.34,.50,.44)
    for y0,y1,q in((0,.14,.03),(.14,1.02,0),(1.02,1.10,.025),(1.10,h-.14,-.05),(h-.14,h,.0)):bx5(m,'ceramic',w+2*q,y1-y0-.002,d+2*q,0,y0,0,C if q!=.025 else G5,r=.008)
    for y0,y1,q in((.14,1.02,0),(1.10,h-.14,-.05)):
        n=4;k=round((y1-y0)/.19);W=w+2*q;H=(y1-y0)/k
        for i in range(n):
            for j in range(k):
                if y0<1 and i in(1,2) and j in(1,2):continue
                x=-W/2+W*(i+.5)/n;y=y0+H*(j+.5);bx5(m,'ceramic',W/n-.010,H-.010,.014,x,y-H/2+.005,d/2+q+.004,C,r=.006);(i+j)%2==0 and pbx(m,'ceramic',.030,.030,.004,(x,y,d/2+q+.0125),G5)
    bx5(m,'black',w/2-.02,.42,.022,0,.33,d/2+.004,BL5);bx5(m,'glow',w/2-.12,.10,.004,0,.40,d/2+.016,(1,.42,.12),r=.001);[pbx(m,'black',.010,.11,.008,(x,.45,d/2+.020),BL5) for x in np.linspace(-.12,.12,7)];bx5(m,'brass',.05,.022,.03,.10,.60,d/2+.022,GO5);[rg5(m,'brass',.030,.005,(q*.0,.66,d/2+.018),GO5,n=20,rx=pi/2) for q in(0,)]
    [ball5(m,a*(w/2-.05),h+.03,b*(d/2-.05),.032,G5,'ceramic') for a in(-1,1) for b in(-1,1)];return m
def vnrng(flue=0):   # white enameled kitchen range with nickel rails; with a flue it burns coal, and the pipe takes the place of one of the rings
    m=M();w,h,d=1.02,.86,.62;bx5(m,'enamel',w,h-.16,d,0,.12,0,WL5,r=.008);[L(m,'black',[(0,0),(.02,0),(.03,.06),(.024,.12),(0,.12)],(a*(w/2-.06),0,b*(d/2-.06)),BL5,n=12) for a in(-1,1) for b in(-1,1)];bx5(m,'black',w+.03,.035,d+.03,0,h-.04,0,BL5,r=.006);[(cy(m,'black',.095,.006,(x,h-.004,z),(.12,.12,.13),n=32),rg5(m,'alu',.095,.003,(x,h,z),SI5,n=32,q=5)) for x in(-.30,.02,.32) for z in(-.14,.14) if not(flue and x<-.2 and z<0)]
    [(bx5(m,'enamel',.36,.36,.02,x,.30,d/2+.006,WL5,r=.010),ln5(m,x-.15,x+.15,.335,.625,d/2+.0168,.006),bx5(m,'alu',.24,.018,.03,x,.585,d/2+.028,SI5)) for x in(-.26,.20)];chk5(m,-w/2+.03,w/2-.03,.735,d/2+.0008,.0165,3);T(m,'alu',[(-w/2,h-.07,d/2+.055),(w/2,h-.07,d/2+.055)],.011,10,SI5);[T(m,'alu',[(s*(w/2-.02),h-.07,d/2),(s*(w/2-.02),h-.07,d/2+.055)],.008,8,SI5) for s in(-1,1)];bx5(m,'enamel',w,.36,.03,0,h,-d/2+.02,WL5);chk5(m,-w/2+.02,w/2-.02,h+.31,-d/2+.0358,.0163,2);flue and (cy(m,'black',.088,.022,(-.33,h-.004,-d/2+.13),BL5,n=28),cy(m,'enamel',.065,.95,(-.33,h,-d/2+.13),WL5,n=24));return m
# ---------- on the wall
def vnclk():m=M();w,h=.26,.94;cas5(m,w,h,.13,0,0,.065,BE5,'walnut');cy(m,'white',.095,.004,(0,h-.14,.127),(.95,.93,.88),rx=pi/2,n=40);rg5(m,'brass',.097,.005,(0,h-.14,.130),GO5,rx=pi/2);[pbx(m,'black',.012,.012,.002,(.075*np.sin(i*pi/6),h-.14+.075*np.cos(i*pi/6),.132),BL5) for i in range(12)];[m.merge((lambda o:(pbx(o,'black',q,l,.002,(0,l/2-.01,0),BL5),o)[1])(M()),(0,h-.14,.134),rz=r) for l,q,r in((.050,.008,.9),(.072,.006,-1.1))];pbx(m,'clear',w-.05,h-.34,.003,(0,.03+(h-.34)/2,.126),(1,1,1));T(m,'brass',[(0,h-.26,.07),(.02,.20,.07)],.004,6,GO5);cy(m,'brass',.042,.008,(.021,.17,.066),GO5,rx=pi/2,n=28);[T(m,'brass',[(q*.055,h-.27,.05),(q*.055,.44+.1*q,.05)],.0015,4,GO5) for q in(-1,1)];[cy(m,'brass',.016,.11,(q*.055,.33+.1*q,.05),GO5,n=14) for q in(-1,1)];bx5(m,'walnut',w+.05,.022,.17,0,h,.075,BE5);chk5(m,-w/2+.02,w/2-.02,h-.024,.1308,.0122,1);return m
def vnmir():m=M();w,h=.72,.92;bx5(m,'gloss',w,h,.022,0,0,.011,WL5);quad(m,'mirror',w-.17,h-.17,(0,h/2,.0235));ln5(m,-w/2+.078,w/2-.078,.078,h-.078,.0228,.008);[pbx(m,'brass',.040,.040,.004,(a*(w/2-.040)+0,h/2+b*(h/2-.040),.0235),GO5) for a in(-1,1) for b in(-1,1)];[pbx(m,'black',.018,.018,.003,(x,y,.0228),BL5) for x in np.linspace(-w/2+.12,w/2-.12,9) for y in(.040,h-.040)];return m
def vnpan():   # enamel picture: a round tree of gold curls, drawn for this game
    m=M();w,h=.62,.62;bx5(m,'black',w,h,.022,0,0,.011,BL5);pbx(m,'gloss',w-.06,h-.06,.003,(0,h/2,.0232),(.86,.72,.42));c=h/2+.05
    pbx(m,'gloss',.030,.24,.003,(0,.15,.0255),(.28,.18,.12));g=rnd(12)
    for i,(R,n) in enumerate(((.05,5),(.115,10),(.180,16))):
        for k in range(n):a=k*2*pi/n+i*.3;x,y=R*np.cos(a),c+R*np.sin(a);r=.030;cy(m,'gloss',r,.003,(x,y,.0245+.0012*i),[(.20,.42,.38),(.72,.30,.28),(.90,.88,.80),(.32,.40,.60)][(i+k)%4],rx=pi/2,n=14);cy(m,'gloss',r*.45,.003,(x,y,.0268+.0012*i),(.93,.80,.46),rx=pi/2,n=10)
    for a0,sg in((.2,1),(1.0,1),(1.9,-1),(2.9,-1),(-.5,1),(3.7,-1)):t=np.linspace(0,1,26);R=.225*(1-t)**.6*1.;q=a0+sg*t*4.5;T(m,'brass',[(rr*np.cos(b)*1.05,c+rr*np.sin(b)*1.05,.0252) for rr,b in zip(R,q)],.0022,4,GO5)
    for i in range(16):x=-.255+.034*i;pbx(m,'gloss',.024,.024,.003,(x,.052+.012*(i%2),.0255),[(.20,.42,.38),(.93,.90,.80),(.15,.15,.18)][i%3])
    return m
def vnhok():m=M();w=.90;bx5(m,'gloss',w,.24,.018,0,0,.009,WL5);ln5(m,-w/2+.03,w/2-.03,.03,.21,.0188,.006);[(bx5(m,'brass',.034,.034,.008,x,.085,.022,GO5),T(m,'brass',[(x,.10,.022),(x,.085,.065),(x,.125,.090)],.0065,8,GO5,k=4),ball5(m,x,.130,.091,.011)) for x in np.linspace(-.34,.34,5)];bx5(m,'gloss',w+.04,.020,.20,0,.24,.10,WL5);return m
def vnmdc():m=M();w,h,d=.46,.60,.15;cas5(m,w,h,d,0,0,d/2);bx5(m,'gloss',w-.01,h-.01,.018,0,.005,d,WL5);quad(m,'mirror',w-.09,h-.16,(0,h/2-.03,d+.0100));chk5(m,-w/2+.04,w/2-.04,h-.055,d+.0095,.0146,2);bx5(m,'brass',.02,.03,.014,w/2-.035,.24,d+.014,GO5);bx5(m,'gloss',w+.04,.018,d+.04,0,h,d/2+.01,WL5);return m
def vnupr():m=M();w,h,d=.90,.66,.33;cas5(m,w,h,d,0,0,d/2);[(prc5(m,w/2-.012,h-.02,(s*(w/4-.003),.010,d-.004),4,6,t=.014,b=.16),pbx(m,'clear',w/2-.03,h-.04,.003,(s*(w/4-.003),h/2,d-.006),(1,1,1)),bx5(m,'brass',.022,.022,.014,s*.030,.08,d+.010,GO5)) for s in(-1,1)];pbx(m,'gloss',w-.04,.016,d-.03,(0,h/2,d/2),WL5);bx5(m,'gloss',w+.03,.022,d+.03,0,h,d/2+.01,WL5);return m
# ---------- bath and kitchen
def vntu2():   # tub in a case of white tile with a black line, steps of marble
    m=M();w,d,h=1.76,.80,.58;t=.075;[bx5(m,'gloss',w,h,t,0,0,s*(d/2-t/2),WL5) for s in(-1,1)];[bx5(m,'gloss',t,h,d-2*t,s*(w/2-t/2),0,0,WL5) for s in(-1,1)];bx5(m,'gloss',w-2*t,.06,d-2*t,0,.10,0,WL5);[bx5(m,'marbt',w+.04,.03,.12,0,h,s*(d/2-.04),MB5) for s in(-1,1)];[bx5(m,'marbt',.12,.03,d-.20,s*(w/2-.04),h,0,MB5) for s in(-1,1)];bx5(m,'water',w-2*t,.008,d-2*t,0,h-.17,0,(1,1,1))
    chk5(m,-w/2+.01,w/2-.01,h-.085,d/2+.0009,.022,2);chk5(m,-w/2+.01,w/2-.01,.05,d/2+.0009,.022,2);[pbx(m,'black',.006,h-.20,.002,(-w/2+w/6*i,h/2-.01,d/2+.0009),BL5) for i in range(1,6)];x=w/2-.09;tap1(m,x,h+.03,0,GO5) if 0 else (T(m,'brass',[(x,h+.03,0),(x,h+.17,0),(x-.05,h+.21,0),(x-.12,h+.17,0)],.013,12,GO5,k=4),[(cy(m,'brass',.012,.05,(x,h+.03,q*.10),GO5,n=12),bx5(m,'brass',.045,.016,.045,x,h+.08,q*.10,GO5)) for q in(-1,1)]);return m
def tap5(m,x,y,z,r=.13):T(m,'brass',[(x,y,z),(x,y+.20,z),(x,y+.24,z+.05),(x,y+.20,z+r)],.0115,12,GO5,k=4);[(cy(m,'brass',.011,.045,(x+q*.09,y,z),GO5,n=12),bx5(m,'brass',.040,.014,.040,x+q*.09,y+.045,z,GO5)) for q in(-1,1)]
def vnwst():m=M();w,h,d=.84,.82,.50;[bx5(m,'gloss',.04,h-.03,.04,a*(w/2-.03),0,b*(d/2-.03),WL5) for a in(-1,1) for b in(-1,1)];cas5(m,w-.06,.36,d-.04,0,h-.39);[dr5(m,w/2-.045,.34,s*(w/4-.018),h-.38,d/2-.026,-s) for s in(-1,1)];bx5(m,'gloss',w-.06,.018,d-.06,0,.13,0,WL5);bx5(m,'marbt',w+.02,.030,d+.02,0,h-.03,0,MB5,r=.004);bx5(m,'marbt',w+.02,.14,.018,0,h,-d/2,MB5);bowl(m,'ceramic',.185,.150,h-.001,.130,0,.030,C=WL5,rim=.026,lip=.014);tap5(m,0,h,-d/2+.06,.12);chk5(m,-w/2+.03,w/2-.03,h+.095,-d/2+.0098,.0150,2);return m
def vnbas(kind=0,w=.90):
    m=M();h,d=.88,.60;bx5(m,'black',w-.02,.08,d-.08,0,0,-.02,BL5);bx5(m,'gloss',w,h-.12,d-.03,0,.08,-.015,WL5);z=d/2-.022
    if kind:[dr5(m,w-.02,.242,0,.085+.247*i,z,0) for i in range(3)]
    else:[dr5(m,w/2-.012,.74,s*(w/4-.004),.09,z,-s) for s in(-1,1)]
    bx5(m,'marbt',w,.04,d,0,h-.04,0,MB5,r=.004);return m
def vnsin():m=M();w,h,d=1.20,.88,.60;[bx5(m,'gloss',.05,h-.06,.05,a*(w/2-.03),0,b*(d/2-.03),WL5) for a in(-1,1) for b in(-1,1)];[prc5(m,w-.10,.14,(0,.06,q*(d/2-.03)),16,2) for q in(1,)];bx5(m,'gloss',w-.04,.02,d-.06,0,.20,0,WL5);[bx5(m,'ceramic',w,.24,.05,0,h-.24,s*(d/2-.025),WL5,r=.010) for s in(-1,1)];[bx5(m,'ceramic',.05,.24,d-.10,s*(w/2-.025),h-.24,0,WL5,r=.010) for s in(-1,1)];bx5(m,'ceramic',.04,.20,d-.10,0,h-.24,0,WL5);bx5(m,'ceramic',w-.06,.04,d-.06,0,h-.24,0,WL5);bx5(m,'gloss',w,.40,.025,0,h,-d/2+.015,WL5);chk5(m,-w/2+.02,w/2-.02,h+.34,-d/2+.0283,.0193,2);[ (T(m,'brass',[(x,h+.16,-d/2+.03),(x,h+.16,-d/2+.10),(x,h+.13,-d/2+.17),(x,h+.10,-d/2+.17)],.011,10,GO5,k=4),[bx5(m,'brass',.038,.038,.020,x+q*.07,h+.14,-d/2+.045,GO5) for q in(-1,1)]) for x in(-.30,.30)];return m
def vnisl():m=M();w,d,h=1.36,.70,.90;bx5(m,'marbt',w,.035,d,0,h-.035,0,MB5,r=.005);bx5(m,'gloss',w-.08,.16,d-.08,0,h-.195,0,WL5);[dr5(m,(w-.10)/3,.14,(i-1)*(w-.10)/3,h-.185,d/2-.036,0) for i in range(3)];[bx5(m,'gloss',.06,h-.10,.06,a*(w/2-.07),0,b*(d/2-.07),WL5) for a in(-1,1) for b in(-1,1)];bx5(m,'gloss',w-.12,.025,d-.12,0,.20,0,WL5);return m
# ---------- small things
def vnbsk(w=.22,h=.13):   # flower basket of pierced metal
    m=M();[prc5(m,w,h,(q*w/2 if ax else 0,.004,0 if ax else q*w/2),7,4,'alu',SI5,ry=pi/2 if ax else 0) for ax in(0,1) for q in(-1,1)];bx5(m,'alu',w,.006,w,0,0,0,SI5);T(m,'alu',[(-w/2,h,0),(-w/2,h+.19,0),(-w/2+.03,h+.22,0),(w/2-.03,h+.22,0),(w/2,h+.19,0),(w/2,h,0)],.0055,8,SI5,k=4);bx5(m,'soil',w-.02,h-.03,w-.02,0,.006,0,(1,1,1));g=rnd(3)
    for i in range(13):
        a=i*2.4;R=.085*np.sqrt((i+.5)/13);x,z=R*np.cos(a),R*np.sin(a);y=h+.03+.03*g.rand();c=[(.90,.42,.46),(.95,.90,.80),(.86,.24,.30)][i%3];S(m,'petal',.026,(x,y,z),c,sy=.75,n=10);S(m,'petal',.013,(x,y+.014,z),tuple(np.array(c)*.8),n=8);leaf(m,(x,y-.03,z),a,.4,.07,.035,(.20,.36,.14),.6,'oval',3,ns=2)
    return m
def vnvas():m=M();L(m,'gloss',[(0,0),(.045,0),(.075,.035),(.080,.08),(.045,.15),(.030,.21),(.034,.27),(.062,.325),(.058,.326),(.030,.275),(.026,.21),(0,.20)],(0,0,0),(.34,.44,.50),n=36,fl=False);[rg5(m,'brass',r,.0022,(0,y,0),GO5,n=36,q=5) for r,y in((.0785,.05),(.0755,.095),(.058,.13),(.0365,.18))];return m
def vnjar():m=M();[pbx(m,'ceramic',.13,.17,.13,(0,.085,0),WL5)];[chk5(m,-.060,.060,.012+.146*k,.0658,.012,1) for k in(0,1)];[pbx(m,'ceramic',.045,.045,.003,(0,.09,.0655),(.30,.44,.40)),pbx(m,'ceramic',.15,.016,.15,(0,.178,0),WL5)];ball5(m,0,.200,0,.016);return m
def vnman():m=M();w,h,d=.22,.30,.12;bx5(m,'black',w,h,d,0,.02,0,BL5);bx5(m,'black',w+.03,.02,d+.03,0,0,0,BL5);bx5(m,'black',w+.03,.018,d+.03,0,h+.02,0,BL5);cy(m,'white',.068,.004,(0,.215,d/2),(.95,.93,.88),rx=pi/2,n=36);rg5(m,'brass',.069,.004,(0,.215,d/2+.003),GO5,rx=pi/2,n=36);[pbx(m,'black',.008,.008,.002,(.054*np.sin(i*pi/6),.215+.054*np.cos(i*pi/6),d/2+.0045),BL5) for i in range(12)];[m.merge((lambda o:(pbx(o,'black',q,l,.0015,(0,l/2-.006,0),BL5),o)[1])(M()),(0,.215,d/2+.006),rz=r) for l,q,r in((.034,.006,2.2),(.050,.004,-.6))];[pbx(m,'gloss' if (i+j)%2 else 'brass',.022,.022,.003,(-.0625+.025*i,.055+.025*j,d/2+.001),(.90,.88,.86) if (i+j)%2 else GO5) for i in range(6) for j in range(3)];return m
def vncfs():   # coffee as it is served in a Vienna cafe: a small metal tray, the cup, a glass of water with a spoon across it
    m=M();a=np.linspace(0,2*pi,37)[:-1];slab(m,'alu',np.c_[.165*np.cos(a),.105*np.sin(a)],0,.006,SI5,.002);T(m,'alu',[(.163*np.cos(t),.008,.103*np.sin(t)) for t in np.linspace(0,2*pi,41)],.004,6,SI5);L(m,'ceramic',[(0,.006),(.050,.006),(.066,.014),(.064,.016),(0,.012)],(-.06,0,.01),WL5,n=28);L(m,'ceramic',[(0,0),(.022,0),(.036,.022),(.040,.052),(.037,.052),(.033,.024),(0,.008)],(-.06,.012,.01),WL5,n=28,fl=False);cy(m,'gloss',.036,.003,(-.06,.050,.01),(.30,.16,.08),n=26);S(m,'cotton',.024,(-.06,.058,.01),(1,.98,.92),sy=.62,n=14);T(m,'ceramic',[(-.100,.052,.01),(-.118,.048,.01),(-.118,.030,.01),(-.094,.028,.01)],.0035,7,WL5,k=4);L(m,'clear',[(0,0),(.024,0),(.029,.085),(.027,.085),(.022,.004),(0,.004)],(.085,.006,.0),(1,1,1),n=22);cy(m,'water',.024,.055,(.085,.010,.0),(1,1,1),n=20);T(m,'alu',[(.035,.095,.0),(.13,.093,.0)],.0025,6,SI5);S(m,'alu',.011,(.036,.095,0),SI5,sy=.35,n=10);bx5(m,'cotton',.016,.010,.016,.0,.007,.07,(1,1,1));return m
def vncak():   # chocolate cake with a layer of jam, one slice cut
    m=M();a=np.linspace(.35,2*pi-.35,41);R=.115;h=.062;CH=(.17,.085,.05);Q=np.r_[[[0,0]],np.c_[R*np.cos(a),R*np.sin(a)]];cy(m,'ceramic',.155,.008,(0,0,0),WL5,n=44);rg5(m,'black',.146,.0025,(0,.009,0),BL5,n=44,q=5);slab(m,'gloss',Q,.009,h,CH,.006)
    for t in(.35,-.35):
        c,s=np.cos(t),np.sin(t);o=M();pbx(o,'matte',R-.012,h-.012,.002,(R/2-.002,.009+h/2-.001,0),(.36,.19,.10));pbx(o,'gloss',R-.010,.006,.003,(R/2-.002,.044,0),(.80,.40,.10));m.merge(o,(0,0,0),ry=-t);
    cy(m,'gloss',.022,.005,(-.06,.071,0),(.24,.12,.07),n=22);[S(m,'cotton',.017,(R*1.05+.0,.022,q) if 0 else (.10,.016,.0),(1,.98,.93),n=12) for q in(0,)];return m
def vnstr():m=M();slab(m,'ceramic',np.array([(.17*np.cos(t),.085*np.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]]),0,.010,WL5,.003);[ (cush(m,.062,.052,.092,(-.095+.066*i,.038,0),'bake',C=(.86,.60,.32),puff=.008),pbx(m,'matte',.002,.026,.060,(-.095+.066*i+.0318,.036,0),(.86,.66,.34))) for i in range(4)];g=rnd(2);[pbx(m,'cotton',.006,.0025,.006,(g.uniform(-.13,.13),.0665,g.uniform(-.038,.038)),(1,1,1)) for _ in range(34)];return m
def vncfm():   # tall coffee pot, milk jug, sugar box, on a square tray
    m=M();bx5(m,'alu',.32,.008,.24,0,0,0,SI5);[bx5(m,'alu',.32,.014,.006,0,.004,s*.117,SI5) for s in(-1,1)];[bx5(m,'alu',.006,.014,.228,s*.157,.004,0,SI5) for s in(-1,1)]
    def pot(x,z,r,h,sp):L(m,'alu',[(0,0),(r,0),(r*.98,h*.5),(r*.80,h),(0,h)],(x,.008,z),SI5,n=26);L(m,'alu',[(0,0),(r*.82,0),(r*.6,.012),(0,.016)],(x,.008+h,z),SI5,n=24);ball5(m,x,.034+h,z,.009);T(m,'black',[(x-r*.85,.008+h*.86,z),(x-r*1.75,.008+h*.84,z),(x-r*1.75,.008+h*.28,z),(x-r*.98,.008+h*.26,z)],.0045,8,BL5,k=3);T(m,'alu',[(x+r*.9,.008+h*sp,z),(x+r*1.35,.008+h*(sp+.12),z),(x+r*1.65,.008+h*.96,z)],.0075,8,SI5,k=4);rg5(m,'alu',r*.995,.0025,(x,.008+h*.12,z),SI5,n=26,q=5)
    pot(-.045,-.03,.046,.17,.45);pot(.075,.045,.032,.075,.55);bx5(m,'alu',.07,.05,.05,.085,.008,-.06,SI5);ball5(m,.085,.066,-.06,.008);return m
def vnbox():m=M();w,h,d=.26,.12,.17;bx5(m,'gloss',w,h,d,0,.012,0,WL5);[ball5(m,a*(w/2-.02),.012,b*(d/2-.02),.012) for a in(-1,1) for b in(-1,1)];bx5(m,'gloss',w+.012,.020,d+.012,0,h+.012,0,WL5);chk5(m,-w/2+.01,w/2-.01,.022,d/2+.0008,.0150,2);ln5(m,-w/2+.02,w/2-.02,.062,.118,d/2+.0008,.004);[pbx(m,'brass',.018,.018,.002,(x,h+.0328,z),GO5) for x in(-.03,0,.03) for z in(-.03,0,.03)];bx5(m,'brass',.022,.030,.006,0,h-.002,d/2+.007,GO5);return m
def vnmet():m=M();P=lambda y:.062-.034*y/.20;o=M();L(m,'walnut',[(0,0),(.088,0),(.088,.022),(.080,.024),(.040,.215),(0,.215)],(0,0,0),BE5,n=4,fl=True,ry=pi/4);pbx(m,'paper',.034,.135,.002,(0,.115,.0455),(.95,.92,.82)) if 0 else None;T(m,'alu',[(0,.04,.062),(.032,.205,.040)],.0022,6,SI5);bx5(m,'brass',.018,.014,.008,.023,.150,.050,GO5);S(m,'brass',.012,(0,.223,0),GO5,n=12);return m
def vnfrm():m=M();o=M();w,h=.17,.21;prc5(o,w,h,(0,0,0),8,10,'alu',SI5,t=.006,b=.35);bx5(o,'alu',w-.04,h-.04,.007,0,.02,0,SI5);pbx(o,'paper',w-.065,h-.065,.002,(0,h/2,.0045),(.86,.80,.68));upr(o,'paper',np.array([(.034*np.cos(a),.044+.062*max(0,np.sin(a))**.7) for a in np.linspace(0,pi,17)]),.0052,.0015,(.40,.33,.27),.0004);cy(o,'paper',.019,.0015,(0,.132,.0062),(.62,.50,.40),rx=pi/2,n=18);m.merge(o,(0,.002,0),rx=-.18);T(m,'alu',[(0,.13,-.025),(0,.0,-.085)],.003,6,SI5);return m
def vnnut():   # nutcrackers and such toys are later; a jumping jack to hang up
    m=M();c=(.72,.20,.18);pbx(m,'gloss',.09,.13,.010,(0,.27,.012),c);cy(m,'gloss',.040,.010,(0,.385,.012),(.95,.78,.64),rx=pi/2,n=24);upr(m,'gloss',np.array([(-.045,.415),(.045,.415),(0,.52)]),.004,.012,(.20,.36,.46),.002)
    for s in(-1,1):T(m,'gloss',[(s*.045,.325,.010),(s*.12,.365,.010),(s*.15,.44,.010)],.011,7,(.20,.36,.46));T(m,'gloss',[(s*.028,.205,.010),(s*.075,.13,.010),(s*.055,.035,.010)],.013,7,(.20,.36,.46));pbx(m,'gloss',.045,.018,.010,(s*.068,.028,.012),BL5);S(m,'gloss',.014,(s*.152,.452,.012),(.95,.78,.64),n=10);S(m,'gloss',.005,(s*.014,.392,.024),BL5,n=8)
    [pbx(m,'gloss',.013,.013,.003,(-.026+.026*i,.23+.028*j,.0185),(.94,.84,.44)) for i in range(3) for j in range(3) if (i+j)%2==0];T(m,'cord',[(0,.205,.008),(0,-.04,.008)],.0018,5,(.8,.7,.5));S(m,'gloss',.012,(0,-.05,.008),(.94,.84,.44),n=10);return m
# ---------- garden
def vnplt():   # white slatted box with a clipped round tree
    m=M();w,h=.46,.44;bx5(m,'gloss',w-.04,h-.05,w-.04,0,.03,0,WL5);[bx5(m,'gloss',.045,h+.02,.045,a*(w/2-.01),0,b*(w/2-.01),WL5) for a in(-1,1) for b in(-1,1)];[ball5(m,a*(w/2-.01),h+.045,b*(w/2-.01),.026,WL5,'gloss') for a in(-1,1) for b in(-1,1)]
    for ax in(0,1):
        for s in(-1,1):o=M();ln5(o,-w/2+.06,w/2-.06,.09,h-.07,0,.010);[pbx(o,'black',.028,.028,.002,(i*.045,.25+j*.045,0),BL5) for i in(-1,0,1) for j in(-1,0,1) if (i+j)%2==0];m.merge(o,(s*(w/2-.0185) if ax else 0,0,0 if ax else s*(w/2-.0185)),ry=(pi/2*s if ax else 0 if s>0 else pi))
    bx5(m,'soil',w-.07,.02,w-.07,0,h-.03,0,(1,1,1));T(m,'matte',[(0,h-.02,0),(.008,1.10,0)],.018,8,(.26,.19,.13));g=rnd(8);R=.33;c=np.array([0,1.32,0])
    for i in range(330):
        y=1-2*(i+.5)/330;r=np.sqrt(1-y*y);a=i*2.39996;d=np.array([r*np.cos(a),y,r*np.sin(a)]);leaf(m,c+d*R*.86,a+.6*(g.rand()-.5),np.arcsin(y)*.7+.5*(g.rand()-.2),.085+.02*g.rand(),.048,[(.13,.27,.09),(.18,.34,.12),(.23,.40,.15)][i%3],.4,'oval',2,ns=2)
    S(m,'leafm',R*.88,tuple(c),(.09,.18,.07),n=18);return m
def vnarb():   # a small arbor of white squares with a seat
    m=M();w,d,h=1.60,.86,2.16;C=WL5;[bx5(m,'gloss',.06,h,.06,a*(w/2-.03),0,b*(d/2-.03),C) for a in(-1,1) for b in(-1,1)]
    def pan(W,H,at,ry):
        o=M();nx,ny=round(W/.20),round(H/.20);[pbx(o,'gloss',.018,H,.018,(-W/2+W*i/nx,H/2,0),C) for i in range(nx+1)];[pbx(o,'gloss',W,.018,.018,(0,H*j/ny,0),C) for j in range(ny+1)];m.merge(o,at,ry=ry)
    pan(w-.12,h-.16,(0,.10,-d/2+.03),0);[pan(d-.12,h-.16,(s*(w/2-.03),.10,0),pi/2) for s in(-1,1)];bx5(m,'gloss',w+.24,.05,d+.24,0,h,0,C);[bx5(m,'gloss',w+.10,.09,.04,0,h-.09,s*(d/2-.03),C) for s in(-1,1)];[pbx(m,'brass',.05,.05,.004,(x,h-.045,d/2-.007),GO5) for x in np.linspace(-.66,.66,7)];[bx5(m,'gloss',w-.12,.026,.10,0,.42,-d/2+.12+.11*i,C) for i in range(4)];bx5(m,'gloss',w-.12,.07,.03,0,.35,-d/2+.46,C);return m
def vnfnt():   # square pool, a marble ball that water runs over
    m=M();w=1.30;[bx5(m,'marbt',w,.36,.14,0,0,s*(w/2-.07),MB5,r=.008) for s in(-1,1)];[bx5(m,'marbt',.14,.36,w-.28,s*(w/2-.07),0,0,MB5,r=.008) for s in(-1,1)];[chk5(m,-w/2+.04,w/2-.04,.26,w/2+.0009,.0305,2)];bx5(m,'gloss',w-.26,.02,w-.26,0,.02,0,(.30,.44,.44));bx5(m,'water',w-.28,.01,w-.28,0,.27,0,(1,1,1));bx5(m,'marbt',.26,.62,.26,0,.03,0,MB5,r=.006);bx5(m,'black',.32,.04,.32,0,.65,0,BL5);S(m,'marbt',.18,(0,.85,0),MB5,n=32);[T(m,'water',[(.03*np.cos(a),1.03,.03*np.sin(a)),(.16*np.cos(a),1.0,.16*np.sin(a)),(.24*np.cos(a),.72,.24*np.sin(a)),(.27*np.cos(a),.28,.27*np.sin(a))],.006,6,(1,1,1),k=5) for a in np.arange(8)*pi/4];return m
def vnlan():m=M();bx5(m,'black',.20,.05,.20,0,0,0,BL5);[pbx(m,'black',.022,1.7,.022,(a*.035,.88,b*.035),BL5) for a in(-1,1) for b in(-1,1)];[bx5(m,'brass',.11,.035,.11,0,y,0,GO5) for y in(.50,1.10,1.68)];S(m,'shade',.15,(0,1.88,0),(1,.96,.88),n=28);bx5(m,'black',.10,.03,.10,0,1.715,0,BL5);return m
# ---------- doors: white, two leaves, squares of glass over a panel with a drawn frame
def vndor(n=0,op=False):
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.040
    def lf(o,s):   # hinge at x=0, leaf toward +x*s
        c=s*w/2;[bx5(o,'gloss',.085,H,t,c+q*(w/2-.0435),0,0,WL5) for q in(-1,1)];bx5(o,'gloss',w-.17,.12,t,c,H-.12,0,WL5);bx5(o,'gloss',w-.17,.18,t,c,0,0,WL5);bx5(o,'gloss',w-.17,.10,t,c,.92,0,WL5);bx5(o,'gloss',w-.17,.76,.020,c,.17,0,WL5);gw,gh=w-.17,H-.12-1.02
        for z in(-1,1):
            q=M();ln5(q,-gw/2+.05,gw/2-.05,.25,.85,.0115,.007);[pbx(q,'black',.028,.028,.002,(i*.046,.55+j*.046,.0112),BL5) for i in(-1,0,1) for j in(-1,0,1) if (i+j)%2==0];o.merge(q,(c,0,0),ry=0 if z>0 else pi)
        pbx(o,'clear',gw,gh,.005,(c,1.02+gh/2,0),(1,1,1));[pbx(o,'gloss',.018,gh,.026,(c+gw*(i/3-.5),1.02+gh/2,0),WL5) for i in(1,2)];[pbx(o,'gloss',gw,.018,.026,(c,1.02+gh*j/5,0),WL5) for j in range(1,5)]
        [(bx5(o,'brass',.032,.17,.006,c+s*(w/2-.043),.95,z*(t/2+.003),GO5),T(o,'brass',[(c+s*(w/2-.043),1.04,z*t/2),(c+s*(w/2-.043),1.04,z*(t/2+.04)),(c+s*(w/2-.145),1.04,z*(t/2+.04))],.008,8,GO5)) for z in(-1,1)]
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M();lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
KM35={};DN='Secession'
add12(DN,'Seating',[('vn_caf','Bentwood café chair','dining chair beech cane vienna coffee house',vncaf,WD5),('vn_arm','Bentwood armchair with black balls','easy chair slats beech vienna',vnarm,FB5),('vn_set','Bentwood settee for two','sofa loveseat slats beech vienna',lambda:vnarm(2),FB5),('vn_tub','Round tub chair with black piping','armchair club vienna',vntub,FB5),('vn_lou','Bentwood rocking chair with cane','rocker loops vienna',vnlou,WD5),('vn_stl','Round white stool','seat black balls vienna',vnstl,LQ5),('vn_ben','White hall bench with squares','settle entry lacquer vienna',vnben,FB5),('vn_chs','Daybed with a rolled end','chaise longue couch sofa vienna',vnchs,FB5)])
add12(DN,'Tables',[('vn_cof','Round bentwood table','coffee table side beech brass vienna',vncof,WD5)])
add12(DN,'Tables',[('vn_cft','Marble café table','bistro round iron brass vienna coffee house',vncaft),('vn_din','Oval dining table with brass squares','eight pedestal vienna',vndin,WD5),('vn_nes','Four nesting tables','side tables stack beech vienna',vnnes,WD5),('vn_dsk','Writing cabinet with brass inlay','desk secretary squares vienna',vndsk,WD5),('vn_con','Marble-top console with squares','hall table white lacquer vienna',vncon,LQ5),('vn_nst','White night table','bedside nightstand marble drawer vienna',vnnst,LQ5),('vn_pst','White plant stand with squares','pedestal pierced metal vienna',vnpst,LQ5)])
add12(DN,'Storage',[('vn_buf','White sideboard with a mirror','buffet dining checkered marble vienna',vnbuf,LQ5),('vn_vit','Glass display cabinet with vases','vitrine black brass curio vienna',vnvit),('vn_wdr','White wardrobe with small squares','armoire closet lacquer vienna',vnwdr,LQ5),('vn_drs','Dressing table with a tall mirror','vanity drawers marble vienna',vndrs,LQ5),('vn_bks','Bookcase with a row of brass squares','shelves library doors vienna',vnbks,WD5),('vn_cot','Bentwood coat tree','hat stand hall café vienna',vncot,WD5),('vn_umb','Pierced metal umbrella stand','hall entry white squares vienna',vnumb,LQ5)])
add12(DN,'Beds',[('vn_bed','White bed with brass squares','queen lacquer headboard vienna',vnbed,FB5),('vn_bd2','Single white bed with brass squares','twin kids lacquer vienna',lambda:vnbed(.98),FB5)])
add12(DN,'Heating and cooling',[('vn_stv','Tall white tile stove','heater ceramic kachelofen fire vienna',vnstv,PT5)])
add12(DN,'Lamps',[('vn_lus','Ring of small globes on chains','chandelier ceiling brass vienna',vnlus),('vn_pen','Milk-glass ball on a brass stem','pendant ceiling light globe vienna',vnpen),('vn_bul','Small globe ceiling light','flush brass hall closet vienna',vnbul),('vn_sky','Square ceiling light with a pierced edge','flush milk glass brass vienna',vnsky)],'c')
add12(DN,'Lamps',[('vn_sco','Brass wall light with a globe','sconce checkered vienna',vnsco)],'w')
add12(DN,'Lamps',[('vn_tbl','Brass mushroom lamp','table desk dome vienna',vntbl),('vn_tb2','Small globe lamp on four posts','table bedside brass black vienna',vntb2),('vn_flo','Standing lamp with a bead edge','floor lamp brass four posts vienna',vnflo)])
add12(DN,'Wall art',[('vn_clk','Tall pendulum wall clock','regulator time weights vienna',vnclk,WD5),('vn_mir','White mirror with black squares','looking glass square vienna',vnmir,LQ5),('vn_pan','Enamel picture of a round tree','gold panel flowers vienna',vnpan),('vn_hok','White coat shelf with brass hooks','rack hall entry vienna',vnhok,LQ5),('vn_new','Newspapers on wooden holders','café rack paper vienna',vnnew,WD5)],'w')
add12(DN,'Kitchen',[('vn_rng','White enamel range','stove oven cooker checkered vienna',vnrng),('vn_rgf','White enamel coal range with a flue','stove oven cooker pipe checkered vienna',lambda:vnrng(1)),('vn_sin','Double sink on white legs','kitchen basin faucet vienna',vnsin,LQ5),('vn_bs1','White base cabinet with doors','lower counter marble lacquer vienna',vnbas,LQ5),('vn_bs2','White base cabinet with drawers','lower counter marble lacquer vienna',lambda:vnbas(1),LQ5),('vn_isl','White work table with a marble top','island kitchen pastry vienna',vnisl,LQ5)])
add12(DN,'Kitchen',[('vn_upr','White wall cabinet with glass squares','upper dishes vienna',vnupr,LQ5)],'w')
add12(DN,'Bathroom',[('vn_tu2','Bathtub in a checkered white case','bath built in marble rim vienna',vntu2),('vn_wst','White washstand with a marble top','sink vanity basin vienna',vnwst,LQ5)])
add12(DN,'Bathroom',[('vn_mdc','White medicine cabinet with squares','mirror bathroom wall vienna',vnmdc,LQ5)],'w')
add12(DN,'Little things',[('vn_bsk','Pierced metal basket of roses','flowers silver handle vienna',vnbsk),('vn_vas','Shimmering glass vase','iridescent blue gold vienna',vnvas,PT5),('vn_jar','Square white jar with a lid','ceramic canister vienna',vnjar,PT5),('vn_man','Black mantel clock with pearl squares','time desk vienna',vnman),('vn_cfm','Coffee service on a tray','silver pot milk sugar vienna',vncfm),('vn_box','White jewelry box','trinket checkered vienna',vnbox,LQ5),('vn_met','Metronome','music practice piano wood vienna',vnmet,WD5),('vn_frm','Pierced metal picture frame','photo silver vienna',vnfrm)])
add12(DN,'Kids',[('vn_jac','Jumping jack','toy puppet string wood wall vienna',vnnut)],'w')
add12(DN,'Food',[('vn_cfs','Coffee with whipped cream and a glass of water','cup tray melange café vienna',vncfs),('vn_cak','Chocolate cake with apricot jam','torte dessert slice vienna',vncak),('vn_str','Apple strudel','pastry dessert sugar vienna',vnstr)])
add12(DN,'Garden',[('vn_plt','Round clipped tree in a white box','laurel planter topiary vienna',vnplt),('vn_gbn','White garden bench with squares','seat outdoor lattice vienna',lambda:vnben(1.40,1),LQ5),('vn_arb','White arbor of squares with a seat','pergola trellis garden vienna',vnarb,LQ5),('vn_fnt','Square pool with a marble ball','fountain water garden vienna',vnfnt)])
add12(DN,'Outdoor lights',[('vn_lan','Garden lamp with a milk-glass ball','post light path brass black vienna',vnlan)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drvnd'+x_+('_o' if o_ else ''),'White door with squares of glass' if not(j_ or o_) else '','secession lacquer brass panel vienna doorway door' if not(j_ or o_) else '','d','Doors',OO(vndor,j_,bool(o_)),LQ5))
_h=[('linen','arm set tub ben chs bed bd2'),('walnut','caf lou cof din nes dsk bks cot clk new met'),('gloss','stl con nst pst buf wdr drs umb mir hok sin bs1 bs2 isl upr wst mdc box vas gbn arb'),('ceramic','stv jar')]
for _m,_l in _h:KM35.update({'vn_'+i:_m for i in _l.split()})
KM35.update({'drvnd'+x_+o_:'gloss' for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(vn_lus=(1,2.2),vn_pen=(0,1.8),vn_bul=(0,1.4),vn_sky=(1,2.0),vn_sco=(0,.7),vn_tbl=(1,.9),vn_tb2=(0,.6),vn_flo=(1,1.3),vn_lan=(0,1.0),vn_stv=(0,.7))
