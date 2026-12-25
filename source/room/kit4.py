"""Pianos and things that hang on the wall and plug in. Same conventions as kit2.py; run through kit2's namespace."""
def slab(m,mat,pts,y0,y1,C=(1,1,1),o=(0,0)):   # an outline (x,z), given thickness; every corner must be visible from o
    p=np.array(pts,float);n=len(p);a=p.copy();ar=np.sum(a[:,0]*np.roll(a[:,1],-1)-np.roll(a[:,0],-1)*a[:,1])
    if ar>0:p=p[::-1]
    for y,up in((y1,1),(y0,0)):
        P=np.concatenate([[[o[0],y,o[1]]],np.stack([p[:,0],np.full(n,y),p[:,1]],1)]);i=np.arange(n);F=np.stack([0*i,1+i,1+(i+1)%n],1);m.add(mat,P,F if up else F[:,::-1],P[:,[0,2]],C,np.tile([0,1. if up else -1.,0],(n+1,1)))
    d=np.roll(p,-1,0)-p;l=np.linalg.norm(d,axis=1);N=np.stack([-d[:,1],0*l,d[:,0]],1)/l[:,None]*1.;c=np.concatenate([[0],np.cumsum(l)])
    if np.sum(N[:,[0,2]]*(p+d/2-np.array(o)))<0:N=-N
    k=np.roll(N,1,0);sm=np.sum(N*k,1)>.75;A=np.where(sm[:,None],N+k,N);Z=np.roll(N,-1,0);sz=np.roll(sm,-1);Bn=np.where(sz[:,None],N+Z,N);A=A/np.linalg.norm(A,axis=1)[:,None];Bn=Bn/np.linalg.norm(Bn,axis=1)[:,None];q=np.roll(p,-1,0)
    P=np.concatenate([np.stack([p[:,0],np.full(n,y0),p[:,1]],1),np.stack([q[:,0],np.full(n,y0),q[:,1]],1),np.stack([q[:,0],np.full(n,y1),q[:,1]],1),np.stack([p[:,0],np.full(n,y1),p[:,1]],1)]);i=np.arange(n);F=np.concatenate([np.stack([i,i+n,i+2*n],1),np.stack([i,i+2*n,i+3*n],1)])
    if np.sum(np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])*N[0])<0:F=F[:,::-1]
    return m.add(mat,P,F,np.stack([np.concatenate([c[:-1],c[1:],c[1:],c[:-1]]),P[:,1]],1),C,np.concatenate([A,Bn,Bn,A]))
def grand(l=1.75,open_=True,mat='enamel'):
    m=M();w=.75;z1=.52;zb=z1-l;c=curve([(w,0,-.12),(.68,0,-.42),(.42,0,-.72),(.28,0,zb+.32),(.1,0,zb+.06),(-.22,0,zb),(-.55,0,zb+.05),(-w,0,zb+.32)],7)
    R=[(-w,.32),(-.4,.32),(0,.32),(.4,.32),(w,.32)]+[(x,z) for x,_,z in c];o=(-.25,-.25);J=[(p[0]*.955,p[1]*.955-.01) for p in R]
    slab(m,mat,R,.66,.72,o=o)
    # the curved case wall, then what is inside it
    P=np.array(R);Q=np.array(J)
    for a,b,s in((P,P,0),):
        n=len(a);wl=M();slab(wl,mat,R,.70,.98,o=o);ps=wl.p[mat];ps.pop(0);ps.pop(0);m.merge(wl);wi=M();slab(wi,mat,J,.72,.98,o=o);t=wi.p[mat][-1];wi.p[mat]=[(t[0],t[1][:,::-1],t[2],t[3],-t[4])];m.merge(wi)
        rim=np.concatenate([np.stack([P[:,0],np.full(n,.98),P[:,1]],1),np.stack([Q[:,0],np.full(n,.98),Q[:,1]],1)]);i=np.arange(n);j=(i+1)%n;F=np.concatenate([np.stack([i,j,j+n],1),np.stack([i,j+n,i+n],1)]);nn=np.cross(rim[F[0,1]]-rim[F[0,0]],rim[F[0,2]]-rim[F[0,0]]);F=F if nn[1]>0 else F[:,::-1];m.add(mat,rim,F,rim[:,[0,2]],(1,1,1),np.tile([0,1.,0],(2*n,1)))
    slab(m,'brass',[(x*.985,z*.985) for x,z in J],.86,.868,(.95,.8,.5),o=o)
    for i in range(34):
        x=-.62+i*.036;z=max(zb+.13+.95*max(0,(x+.25))**1.25,zb+.13+.6*max(0,-.45-x));T(m,'steel',[(x,.885,.2),(x*.98-.01,.885,(.2+z)/2),(x*.96-.02,.885,z)],.0016,4)
    B(m,'black',1.36,.03,.05,(0,.9,.12),r=.004);B(m,'black',1.36,.035,.02,(0,.9,-.02),r=.004)
    # keyboard, music desk, lid
    B(m,mat,1.5,.06,.24,(0,.69,.42),r=.006);[B(m,mat,.075,.17,.24,(s*.7125,.80,.42),r=.012) for s in(-1,1)];B(m,mat,1.35,.2,.02,(0,.86,.315),r=.004);keys(m,1.34,.735,.43,52,.16);B(m,mat,1.35,.022,.02,(0,.735,.53),r=.004)
    if open_:
        B(m,mat,.9,.24,.014,(0,1.1,.2),rx=-.28,r=.005);B(m,mat,.9,.012,.05,(0,.99,.25),r=.003);B(m,'paper',.4,.27,.004,(0,1.115,.214),(1.05,1.05,1.03),rx=-.28)
        li=M();slab(li,mat,[(x+w,z) for x,z in R if z<.07 or 1][5:]+[(0,.02),(2*w,.02)][:2],0,.018,o=(.45,-.25));m.merge(li,(-w,.985,0),rz=.66);T(m,mat,[(.6,.95,-.12),(.5,1.4,-.12),(.42,1.8,-.12)],.011)
        B(m,mat,1.5,.018,.3,(0,.992,.17) if 0 else (0,.99,.17),r=.004)
    else:slab(m,mat,[(x*1.012,z*1.012) for x,z in R],.98,1.0,o=o)
    for x,z in((-.6,.3),(.6,.3),(-.25,zb+.32)):L(m,mat,[(0,.05),(.032,.05),(.036,.09),(.034,.4),(.05,.56),(.062,.66),(0,.66)],(x,0,z),n=28);cy(m,'brass',.024,.03,(x,.02,z));ring(m,'brass',.02,.006,(x,.022,z),rx=pi/2)
    [B(m,mat,.02,.46,.02,(s*.07,.44,.18),r=.003) for s in(-1,1)];B(m,mat,.2,.06,.07,(0,.19,.18),r=.006);[S(m,'brass',.02,(x,.17,.26),sy=.35,sx=.8) for x in(-.055,0,.055)];[B(m,'brass',.012,.008,.08,(x,.17,.22)) for x in(-.055,0,.055)]
    return m
def upright2():   # Victorian parlor upright: carved panels, candle arms
    m=M();W='walnut';B(m,W,1.5,1.24,.3,(0,.68,-.14),r=.006,seg=.3);B(m,W,1.6,.035,.4,(0,1.315,-.12),r=.008,uvrot=True);B(m,W,1.56,.03,.36,(0,1.285,-.12),r=.006,uvrot=True);B(m,W,1.58,.07,.42,(0,.035,-.08),r=.006,uvrot=True);B(m,W,1.5,.1,.3,(0,.64,.16),r=.006,uvrot=True);[B(m,W,.08,.17,.3,(s*.71,.75,.16),r=.014) for s in(-1,1)];keys(m,1.3,.7,.205)
    for s in(-1,1):L(m,W,[(0,.07),(.045,.07),(.05,.1),(.03,.15),(.042,.3),(.028,.42),(.05,.5),(.036,.56),(.05,.59),(0,.59)],(s*.69,0,.26),n=28)
    for x,w in((-.46,.36),(0,.46),(.46,.36)):
        for y,h in((1.05,.34),(.33,.34)):
            [B(m,W,w,.022,.02,(x,y+s*h/2,.018),r=.005,uvrot=True) for s in(-1,1)];[B(m,W,.022,h,.02,(x+s*w/2,y,.018),r=.005) for s in(-1,1)]
            ring(m,'brass',.07,.004,(x,y,.018),(.8,.62,.35),rx=pi/2);[ring(m,'brass',.028,.0035,(x+.05*np.cos(a),y+.05*np.sin(a),.018),(.8,.62,.35),rx=pi/2,n=20) for a in np.arange(4)*pi/2]
    for s in(-1,1):T(m,'brass',[(s*.62,1.08,.02),(s*.62,1.04,.1),(s*.66,1.06,.16),(s*.66,1.1,.16)],.006,k=6);cy(m,'brass',.034,.006,(s*.66,1.1,.16));cy(m,'ceramic',.011,.13,(s*.66,1.106,.16))
    B(m,'paper',.42,.28,.004,(0,.94,.05),(1.02,.99,.92),rx=-.14);B(m,W,.6,.02,.05,(0,.79,.05),r=.004,uvrot=True);[B(m,'brass',.03,.012,.1,(x,.08,.16)) for x in(-.09,.09)];return m
def digpiano():
    m=M();W='walnut';[B(m,W,.03,.76,.34,(s*.68,.38,0),r=.004) for s in(-1,1)];B(m,W,1.33,.36,.018,(0,.42,-.12),r=.004,uvrot=True);B(m,W,1.39,.12,.4,(0,.8,0),r=.006,uvrot=True);keys(m,1.22,.862,.11);B(m,'black',1.33,.012,.16,(0,.864,-.07),r=.003);[B(m,'plas',.022,.006,.012,(-.1+.034*i,.872,-.05),(.7,.7,.72)) for i in range(7)];B(m,'led',.06,.003,.022,(.2,.8715,-.05),(.5,.8,1.));cy(m,'alu',.012,.012,(-.2,.87,-.05));B(m,'black',.62,.2,.01,(0,.97,-.15),rx=-.2);B(m,'black',.62,.01,.03,(0,.875,-.115))
    B(m,W,.3,.05,.06,(0,.08,-.08),r=.004,uvrot=True);[B(m,'brass',.03,.01,.08,(x,.07,-.02)) for x in(-.08,0,.08)];return m
def toypiano():
    m=M();slab(m,'enamel',[(-.21,.1),(0,.1),(.21,.1)]+[(x,z) for x,_,z in curve([(.21,0,-.04),(.16,0,-.13),(.05,0,-.2),(-.08,0,-.23),(-.21,0,-.18)],6)],.15,.25,o=(0,-.03));B(m,'enamel',.42,.025,.1,(0,.163,.13),r=.006);[B(m,'enamel',.025,.05,.1,(s*.198,.19,.13),r=.006) for s in(-1,1)];keys(m,.36,.18,.135,15,.075);[cy(m,'oak',.013,.15,(x,0,z),r2=.017) for x,z in((-.17,.12),(.17,.12),(-.05,-.15))];B(m,'enamel',.2,.07,.008,(0,.285,.06),rx=-.25);return m
def pstool():
    m=M();cy(m,'black',.03,.3,(0,.12,0));L(m,'velvet',[(0,.47),(.165,.47),(.17,.5),(.155,.53),(0,.54)],sm=0,n=40);cy(m,'walnut',.17,.03,(0,.445,0),n=40)
    [T(m,'walnut',[(.02*np.cos(a),.2,.02*np.sin(a)),(.12*np.cos(a),.16,.12*np.sin(a)),(.2*np.cos(a),.02,.2*np.sin(a))],.016,k=6) for a in np.arange(4)*pi/2+pi/4];return m
# ---------- on the wall
def tvw(w=1.23,pic='pic_sea',arm=0):
    h=w*.5625;o=M();B(o,'gloss',w,h,.028,(0,0,0),(.02,.02,.022),r=.004,seg=.4);quad(o,pic,w-.018,h-.018,(0,0,.0146),uv=1);B(o,'black',w*.6,h*.5,.03,(0,-h*.1,-.025),r=.006,seg=.4)
    m=M();B(m,'black',.24,.24,.018,(0,0,.009),r=.004)
    if not arm:return m.merge(o,(0,0,.06))
    T(m,'black',[(-.03,0,.02),(-.1,0,.12),(-.16,0,.22)],.018);T(m,'black',[(-.16,0,.22),(-.08,0,.3),(0,0,.38)],.018);[cy(m,'black',.026,.09,(x,-.045,z)) for x,z in((-.03,.03),(-.16,.22),(0,.37))];return m.merge(o,(0,0,.42),ry=.3)
def frametv(pic='pic_art1',w=1.24):
    m=M();h=w*.5625;[B(m,'oak',.03,h+.06,.035,(s*(w/2+.015),0,.0175),r=.002,seg=.3) for s in(-1,1)];[B(m,'oak',w,.03,.035,(0,s*(h/2+.015),.0175),r=.002,seg=.3,uvrot=True) for s in(-1,1)];B(m,'paper',w,h,.01,(0,0,.015),(.95,.94,.92));quad(m,'pic_forest' if pic is None else pic,w-.26,h-.17,(0,0,.0206),uv=1);return m
def dots(m,w,h,z,nx,ny,r=.0022):   # a drilled grille
    for i in range(nx):
        for j in range(ny):cy(m,'black',r,.0015,(-w/2+w*(i+.5)/nx,-h/2+h*(j+.5)/ny,z),rx=pi/2,n=6)
def sbar():m=M();B(m,'black',1.0,.075,.09,(0,0,.055),r=.02,rs=3);B(m,'linen',.9,.055,.012,(0,0,.0965),(.12,.12,.13),r=.004);B(m,'led',.03,.004,.002,(.38,0,.1035),(.4,.8,1.));[B(m,'black',.05,.05,.02,(x,0,.01)) for x in(-.3,.3)];return m
def wspk():
    m=M();B(m,'white',.2,.32,.12,(0,0,.075),r=.012,rs=3);B(m,'linen',.18,.3,.008,(0,0,.137),(.35,.35,.36),r=.003);cy(m,'alu',.012,.004,(0,-.13,.142),rx=pi/2);B(m,'black',.08,.1,.02,(0,0,.01));return m
def thermo():
    m=M();B(m,'white',.125,.082,.02,(0,0,.011),r=.007,rs=3);B(m,'gloss',.072,.056,.002,(-.018,0,.0213),(.03,.035,.03),r=.0008);seg7(m,'72',.026,(-.018,0,.0226),(.75,1.,.8));[B(m,'plas',.014,.014,.004,(.042,y,.0215),(.86,.87,.88),r=.002) for y in(.014,-.014)];return m
SEGS={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'}
def seg7(m,s,h,c,C):   # glowing number segments
    w=h*.5;t=h*.13;adv=w*1.5;x=c[0]-adv*(sum(.45 if q==':' else 1 for q in s))/2
    for q in s:
        a=.45*adv if q==':' else adv;cx=x+a/2;x+=a
        if q==':':[B(m,'led',t,t,.001,(cx,c[1]+u*h*.2,c[2]),C) for u in(-1,1)];continue
        for g in SEGS[q]:
            dx,dy,v={'a':(0,.5,0),'g':(0,0,0),'d':(0,-.5,0),'b':(.5,.25,1),'c':(.5,-.25,1),'f':(-.5,.25,1),'e':(-.5,-.25,1)}[g];B(m,'led',t if v else w-t*1.1,h/2-t*1.1 if v else t,.001,(cx+dx*w,c[1]+dy*h,c[2]),C,r=.0002)
def whub():m=M();B(m,'white',.26,.17,.02,(0,0,.012),r=.008,rs=3);B(m,'gloss',.245,.155,.002,(0,0,.0225),(.02,.02,.024));quad(m,'pic_hills',.15,.142,(-.043,0,.0238),uv=1);seg7(m,'8:30',.028,(.078,.035,.0242),(1,1,1));[B(m,'led',.03,.03,.001,(.062+.034*i,-.025-.034*j,.0242),[(.3,.6,1),(1,.7,.3),(.4,.85,.55),(.85,.45,.8)][i+2*j],r=.0004) for i in(0,1) for j in(0,1)];return m
def dclock():m=M();B(m,'black',.42,.17,.03,(0,0,.017),r=.01,rs=3);seg7(m,'10:08',.105,(0,0,.0335),(1.,.28,.2));return m
def pscreen():
    m=M();B(m,'white',2.1,.075,.08,(0,.66,.045),r=.014,rs=3);B(m,'paper',2.0,1.27,.003,(0,.0,.045),(1.02,1.02,1.02),seg=.4);quad(m,'black',2.0,1.27,(0,0,.0468));quad(m,'pic_sea',1.9,1.07,(0,-.03,.0475),uv=1);cy(m,'black',.012,2.02,(-1.01,0,0)) if 0 else m.merge(cy(M(),'black',.012,2.02,(0,-1.01,0)),(0,-.64,.045),rz=pi/2);return m
def projc():m=M();cy(m,'white',.06,.02,(0,-.02,0));cy(m,'white',.014,.3,(0,-.3,0));B(m,'white',.34,.12,.28,(0,-.36,0),r=.02,rs=3);cy(m,'black',.04,.02,(.08,-.36,.135),rx=pi/2);S(m,'gloss',.032,(.08,-.36,.145),(.05,.06,.1),sy=1);[B(m,'black',.1,.004,.002,(-.08,-.35+.014*i-.02,.1405)) for i in range(5)];return m
def wfire():
    m=M();w,h=1.3,.46;B(m,'gloss',w,h,.02,(0,0,.01),(.02,.02,.022),r=.003,seg=.4);[B(m,'black',w,.05,.12,(0,s*(h/2-.025),.06),r=.004,seg=.4) for s in(-1,1)];[B(m,'black',.05,h,.12,(s*(w/2-.025),0,.06),r=.004,seg=.4) for s in(-1,1)];g=rnd(5)
    [leaf(m,(-.56+1.12*i/33,-.17,.05+.02*g.randn()*.5),g.rand()*6,1.5,.14+.16*g.rand(),.055,(1.,.4+.35*g.rand(),.1),-.3,'lance',6,.2,mat='neon') for i in range(34)];[S(m,'clear',.012+.008*g.rand(),(-.57+1.14*g.rand(),-.172,.04+.05*g.rand()),n=8) for _ in range(46)];return m
def minis():m=M();B(m,'white',.86,.29,.2,(0,0,.1),r=.035,rs=4);B(m,'black',.78,.018,.05,(0,-.128,.17),r=.004);B(m,'white',.8,.03,.012,(0,-.115,.2),rx=.5,r=.004);seg7(m,'70',.03,(.33,.02,.2008),(.6,.9,1.));return m
def wphone():
    m=M();B(m,'enamel',.2,.27,.09,(0,0,.045),r=.022,rs=4);cy(m,'enamel',.062,.008,(0,-.035,.09),(.9,.9,.9),rx=pi/2,n=40)
    for i in range(10):a=pi*.35-i*.52;cy(m,'white',.0105,.003,(.044*np.cos(a),-.035+.044*np.sin(a),.098),rx=pi/2,n=16)
    cy(m,'alu',.02,.004,(0,-.035,.098),rx=pi/2,n=24);o=M();T(o,'enamel',[(0,-.1,.0),(0,-.07,.028),(0,0,.034),(0,.07,.028),(0,.1,0)],.017,k=6,n=12);[S(o,'enamel',.03,(0,s*.105,-.004),sy=1) for s in(-1,1)];m.merge(o,(0,.095,.12),rz=pi/2);[B(m,'alu',.012,.03,.03,(s*.045,.09,.1)) for s in(-1,1)]
    t=np.linspace(0,1,260);a=t*2*pi*26;x=-.1-.05*np.sin(pi*t);y=.09-.34*np.sin(pi*t)**.9*(t<2)+0*t;y=np.where(t<.5,.09-.36*np.sin(pi*t),-.12-.15*np.sin(pi*t));T(m,'enamel',np.stack([x+.007*np.cos(a),y,.06+.007*np.sin(a)],1),.0022,5);return m
def wcam():m=M();cy(m,'white',.035,.012,(0,0,0),rx=pi/2);T(m,'white',[(0,0,.01),(0,.01,.05),(0,.0,.07)],.01,k=4);o=M();cy(o,'white',.032,.1,(0,0,-.03),rx=pi/2,n=36);cy(o,'gloss',.029,.003,(0,0,.0695),(.02,.02,.022),rx=pi/2,n=36);S(o,'gloss',.012,(0,0,.071),(.06,.07,.12));B(o,'led',.004,.004,.001,(0,-.02,.0732),(1,.2,.2));return m.merge(o,(0,.0,.1),rx=.3)
def bell():m=M();B(m,'steel',.07,.115,.014,(0,0,.008),r=.005,rs=3);B(m,'gloss',.056,.045,.006,(0,.028,.016),(.02,.02,.025),r=.003);cy(m,'gloss',.009,.004,(0,.03,.018),(.03,.03,.06),rx=pi/2,n=20);B(m,'white',.034,.034,.008,(0,-.028,.016),r=.004,rs=3);return m
def wcd():m=M();B(m,'white',.24,.24,.04,(0,0,.022),r=.018,rs=4);cy(m,'steel',.06,.0014,(0,.02,.0425),(1.1,1.1,1.15),rx=pi/2,n=50);cy(m,'white',.012,.006,(0,.02,.043),rx=pi/2);dots(m,.19,.03,.0422,24,4,.0016);T(m,'white',[(0,-.12,.02),(.004,-.2,.015),(0,-.3,.01)],.002);cy(m,'white',.006,.02,(0,-.32,.01));return m
def pframe():m=M();B(m,'white',.32,.23,.022,(0,0,.013),r=.004);quad(m,'pic_tree',.285,.195,(0,0,.0245),uv=1);return m
def wrecp():
    m=M();B(m,'walnut',.46,.36,.05,(0,0,.027),r=.01,uvrot=True);cy(m,'gloss',.15,.004,(-.05,0,.054),(.015,.015,.017),rx=pi/2,n=60);[ring(m,'gloss',r,.0008,(-.05,0,.0585),(.06,.06,.065),rx=pi/2,n=50) for r in(.07,.09,.11,.13)];cy(m,'card',.05,.0015,(-.05,0,.0585),(.8,.35,.2),rx=pi/2,n=36);cy(m,'alu',.004,.02,(-.05,0,.054),rx=pi/2,n=10);cy(m,'alu',.022,.025,(.17,.12,.052),rx=pi/2);T(m,'alu',[(.17,.12,.075),(.165,0,.07),(.09,-.06,.064)],.004,k=6);[cy(m,'brass',.014,.014,(.17,-.09-.04*i,.052),rx=pi/2) for i in(0,1)];return m
MU='Music';WE='Electronics';GL=['#17171a','#f2f0ea','#4a2a1c','#7d3f33','#2f4a5e'];WH=['#f4f2ec','#b5423a','#e6c36a','#8fb8c4','#1f1e1d','#8f9d8c']
KIT4=[('grandp','Grand piano','music instrument keys living baby','f',MU,grand,GL),('babyg','Baby grand, lid closed','music instrument keys piano living grand','f',MU,O(grand,l=1.5,open_=False),GL),('piano','Upright piano','music instrument keys living','f',MU,piano,GL),('parlor','Parlor piano','music instrument keys living victorian upright antique','f',MU,upright2,None),('digpi','Digital piano','music instrument keys living bedroom keyboard electric','f',MU,digpiano,None),('toypi','Toy piano','music instrument keys kids toy','f',MU,toypiano,['#c8453c','#f2c6cf','#8fb8c4','#17171a','#f2f0ea']),('pstool','Round piano stool','seat music velvet living','f',MU,pstool,['#7d2f38','#2f4a43','#26374a','#17171a']),
('tvw','Wall TV','television screen mounted hanging living bedroom','w',WE,O(tvw),None),('tvw1','','','w',WE,O(tvw,w=.72),None),('tvw2','','','w',WE,O(tvw,w=.97),None),('tvw4','','','w',WE,O(tvw,w=1.66),None),('tvw5','','','w',WE,O(tvw,w=2.0),None),('tvarm','TV on a swing arm','television screen wall mounted bedroom','w',WE,O(tvw,w=.97,pic='pic_hills',arm=1),None),('tvart','TV that looks like art','television frame wall painting living','w',WE,frametv,None),
('sbar','Wall sound bar','speaker music tv living','w',WE,sbar,None),('wspk','Wall speaker','music sound living office','w',WE,wspk,None),('wrecp','Wall record player','music vinyl turntable living','w',WE,wrecp,None),('wcd','Wall CD player','music bedroom teen','w',WE,wcd,None),('pscreen','Movie screen','projector wall theater living','w',WE,pscreen,None),('projc','Ceiling projector','movie theater living','c',WE,projc,None),('wfire','Wall fireplace','electric fire heater living bedroom','w',WE,wfire,None),('minis','Wall air conditioner','heat cool mini split bedroom office','w',WE,minis,None),('thermo','Thermostat','smart home temperature wall entry hallway','w',WE,thermo,None),('whub','Smart home screen','wall tablet kitchen entry hallway','w',WE,whub,None),('dclock','Digital wall clock','time bedroom gaming led','w',WE,dclock,None),('pframe','Digital photo frame','picture wall living entry','w',WE,pframe,None),('wphone','Wall telephone','phone retro kitchen','w',WE,wphone,WH),('wcam','Security camera','wall entry patio outdoor','w',WE,wcam,None),('bell','Video doorbell','wall entry patio outdoor','w',WE,bell,None)]
ZS['tvw']=[['32 inch','tvw1'],['43 inch','tvw2'],['55 inch','tvw'],['75 inch','tvw4'],['90 inch','tvw5']]

# ---------- bagels: boiled, baked and covered in seeds
OCT=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float);OCF=np.array([[2,4,0],[2,0,5],[2,5,1],[2,1,4],[3,0,4],[3,5,0],[3,1,5],[3,4,1]])
def bagel1(m,at=(0,0,0),kind='every',R=.031,q=.0215,seed=1,dough=(.72,.40,.15),dark=(.43,.18,.05),n=44,k=18,sq=.86,half=0):
    g=rnd(seed);ph=g.rand(6)*6.28;at=np.array(at,float)
    def pt(a,b):
        w=1+.045*np.sin(2*a+ph[0])+.04*np.sin(3*a+ph[1])+.02*np.sin(5*a+ph[2]);r=q*w*(1+.03*np.sin(3*b+2*a+ph[3]));RR=R*(1+.03*np.sin(2*a+ph[4]));y=r*np.sin(b)*sq
        y=np.maximum(y,-q*sq*.72);return np.stack([(RR+r*np.cos(b))*np.cos(a),y+q*sq*.72,(RR+r*np.cos(b))*np.sin(a)],-1)
    A,Bb=np.meshgrid(np.linspace(0,2*pi,n+1),np.linspace(0,2*pi,k+1),indexing='ij');P=pt(A,Bb);e=1e-3;N=np.cross(pt(A,Bb+e)-pt(A,Bb-e),pt(A+e,Bb)-pt(A-e,Bb));N/=np.linalg.norm(N,axis=-1)[...,None]+1e-12;N[np.sin(Bb)*q*sq<-q*sq*.72]=[0,-1,0]
    if np.sum(N[0,0]*[1,0,0])<0:N=-N
    t=np.clip(np.sin(Bb)*.75+.45+.16*np.sin(4*A+ph[5]+Bb)+.1*np.sin(9*A+3*Bb),0,1)[...,None];C=np.array(dough)*(1-t)*1.12+np.array(dark)*t+np.array([.10,.09,.05])*np.exp(-((Bb-.1)/.35)**2)[...,None]
    i,j=np.meshgrid(np.arange(n),np.arange(k),indexing='ij');v=lambda i,j:i*(k+1)+j;F=np.concatenate([np.stack([v(i,j),v(i,j+1),v(i+1,j)],-1).reshape(-1,3),np.stack([v(i+1,j),v(i,j+1),v(i+1,j+1)],-1).reshape(-1,3)]);P=P.reshape(-1,3);N=N.reshape(-1,3)
    f=F[len(F)//3];F=F if np.dot(np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]),N[f[0]])>0 else F[:,::-1]
    m.add('bake',P+at,F,np.stack([A,Bb],-1).reshape(-1,2)*.03,np.clip(C,.01,1).reshape(-1,3)**1.75,N)
    # toppings: (count, half sizes, colors)
    SES=((1.,.87,.62),(.96,.78,.48),(1.,.92,.74));POP=((.055,.06,.075),(.09,.09,.10));ON=((.86,.62,.30),(.62,.34,.12),(.93,.77,.48));GA=((.95,.84,.58),(.85,.66,.36));SA=((1.05,1.05,1.05),)
    mix=dict(every=[(190,(.0022,.0008,.0014),SES),(250,(.00095,.0009,.00095),POP),(80,(.0033,.0008,.0021),ON),(60,(.0019,.0012,.0016),GA),(30,(.0012,.0012,.0012),SA)],sesame=[(420,(.0021,.00075,.0013),SES)],mtl=[(560,(.0021,.00075,.0013),SES)],poppy=[(850,(.00085,.0008,.00085),POP)],plain=[])[kind]
    by=[[],[],[],[]];o=0
    for cnt,sz,cols in mix:
        a=g.rand(cnt)*2*pi;b=(pi/2+(g.rand(cnt)+g.rand(cnt)-1)*(2.4 if kind=='mtl' else 1.6));p=pt(a,b);nn=np.cross(pt(a,b+e)-pt(a,b-e),pt(a+e,b)-pt(a-e,b));nn/=np.linalg.norm(nn,axis=1)[:,None];nn*=np.sign(np.sum(nn*(p-np.stack([R*np.cos(a),0*a+q*sq*.72,R*np.sin(a)],1)),1))[:,None]
        t=g.randn(cnt,3);t-=nn*np.sum(t*nn,1)[:,None];t/=np.linalg.norm(t,axis=1)[:,None];u=np.cross(t,nn);s=np.array(sz)*(.8+.4*g.rand(cnt))[:,None]
        for l in range(cnt):
            M3=np.stack([t[l],nn[l],-u[l]]);V=(OCT*s[l])@M3+p[l]+nn[l]*sz[1]*.45+at;by[0].append(V);by[1].append(OCF+o);by[2].append(OCT@M3);by[3].append(np.tile(np.array(cols[g.randint(len(cols))])*(.88+.24*g.rand()),(6,1)));o+=6
    if by[0]:P=np.concatenate(by[0]);F=np.concatenate(by[1]);N=np.concatenate(by[2]);f=F[0];F=F if np.dot(np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]),N[f[0]])>0 else F[:,::-1];m.add('matte',P,F,P[:,[0,2]],np.concatenate(by[3]),N)
    return m
SPOT=[(-.058,0,-.056),(.057,0,-.058),(0,.0,.05)]
def bagset(kinds):
    m=M()
    for i,k in enumerate(kinds):bagel1(m,(SPOT+[(-.002,.0375,-.012)])[i],k,seed=i+3)
    return m
def bagmtl():   # Montreal: smaller, thinner, hand rolled with a wide hole, honey sweet, dark from the wood oven, thick with sesame
    m=M();[bagel1(m,p,'mtl',R=.034,q=.0135,seed=20+i,dough=(.70,.36,.11),dark=(.36,.13,.035),sq=.95) for i,p in enumerate([(-.052,0,-.05),(.052,0,-.052),(0,0,.045),(.0,.027,-.008)])];return m
def baglox():
    m=M();cy(m,'ceramic',.095,.008,(0,0,0),n=48);y=.008;D=(.95,.82,.58)
    def cutring(y,h,C,r0=.011,r1=.052):L(m,'matte',[(r0,y),(r1*.97,y),(r1,y+h*.5),(r1*.97,y+h),(r0,y+h),(r0*.8,y+h*.5),(r0,y)],(0,0,0),C,48)
    cutring(y,.017,(.66,.36,.13));cutring(y+.0165,.0015,D,.012,.05);g=rnd(4);a=np.linspace(0,2*pi,61);tube(m,'plas',np.stack([.031*np.cos(a),y+.0215+.0012*np.sin(7*a),.031*np.sin(a)],1)*[1,1,1],.0085,10,(1.02,1.0,.95))
    for i in range(6):
        t=i*pi/3;c=np.array([.031*np.cos(t),y+.0305,.031*np.sin(t)]);o=M();u,v,F=grid(26,12);a=(u-.5)*2;b=(v-.5)*2;w=1-.35*a**4
        P=np.stack([a*.027+.002*b,.0032*np.sin(a*4.2+i)+.0022*np.cos(b*3+i*2)-.004*a**2-.0015*b**2,b*.0145*w*(1+.12*np.sin(a*6+i))],1);st=np.clip(np.sin(b*9+a*2.2+.8*np.sin(a*3+i)),0,1)[:,None]**6
        C=np.array([.97,.34,.16])*(1-st*.35)+np.array([1.,.62,.42])*st*.35;e=np.stack([0*a,0*a+.0011,0*a],1);N=np.tile([0,1.,0],(len(a),1));f=F[len(F)//2];F=F if np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])[1]>0 else F[:,::-1]
        gu=np.stack([-.0032*4.2*np.cos(a*4.2+i)/.027+.008*a/.027,0*a+1,.0022*3*np.sin(b*3+i*2)/.0145+.003*b/.0145],1);N=gu/np.linalg.norm(gu,axis=1)[:,None]
        o.add('plas',P+e,F,P[:,[0,2]],C,N);o.add('plas',P-e,F[:,::-1],P[:,[0,2]],C,-N);m.merge(o,c,ry=-t+.6)
    for i in range(3):ring(m,'plas',.017,.0011,(.03*np.cos(i*2.1+.4),y+.0365,.03*np.sin(i*2.1+.4)),(.62,.22,.42),n=26,q=6)
    [S(m,'plas',.0026,(.034*np.cos(t)+g.randn()*.004,y+.038,.034*np.sin(t)+g.randn()*.004),(.23,.29,.10),n=8) for t in g.rand(11)*6.28]
    top=M();bagel1(top,(0,0,0),'every',seed=9,sq=.8);m.merge(top,(.066,.0245,.012),rz=-.95);return m
FD='Food'
KIT4+=[('bagel','Everything bagels, New York','bakery breakfast pantry sesame poppy onion garlic bagel','f',FD,O(bagset,kinds=['every']*4),None),('bagas','Assorted New York bagels','bakery breakfast pantry everything sesame poppy plain bagel','f',FD,O(bagset,kinds=['sesame','poppy','plain','every']),None),('bagmt','Sesame bagels, Montreal','bakery breakfast pantry bagel','f',FD,bagmtl,None),('baglx','Bagel with lox and cream cheese','bakery breakfast brunch everything bagel salmon','f',FD,baglox,None)]
