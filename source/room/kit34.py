"""Made for the Kyoto townhouse of the 1920s (runs in kit2's namespace, after kit33): plain cedar and cypress, paper, lacquer, iron, bamboo and straw. All our own drawing."""
CY4=(.82,.62,.40);KD4=(.42,.26,.16);LQ4=(.52,.07,.05);LB4=(.045,.038,.035);PA4=(.96,.92,.82);IR4=(.085,.085,.09);BM4=(.70,.62,.34);ST4=(.50,.50,.47);TA4=(.62,.58,.36)
WD4=['#ffffff','#c98f60','#7a4a30','#3d2a22','#ecd9b4'];FB4=['#35466b','#8a3b36','#6f7a4c','#c2a15a','#5a4a63','#d8cdb4','#3a3a40'];PT4=['#35466b','#5f7a5c','#b0b8ae','#8a4a34','#2e2c2c','#d8cdb4']
def bx4(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.003,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,uvrot=h>max(w,d) if mat in('oak','walnut') else False,**k)
def lat4(m,w,h,at,nx,ny,back='paper',C=CY4,t=.012,fr=.03,Cb=PA4,mat='oak',both=False):   # paper behind a grid of thin wood; at = middle of the panel
    x,y,z=at;bx4(m,mat,w,fr,.022,x,y+h/2-fr,z,C);bx4(m,mat,w,fr,.022,x,y-h/2,z,C);[bx4(m,mat,fr,h,.022,x+s*(w/2-fr/2),y-h/2,z,C) for s in(-1,1)];iw,ih=w-2*fr,h-2*fr
    back and pbx(m,back,iw+.004,ih+.004,.003,(x,y,z-.002),Cb)
    for s in((1,-1) if both else (1,)):
        for i in range(1,nx):pbx(m,mat,.007,ih,.008,(x-iw/2+iw*i/nx,y,z+s*.004),C)
        for j in range(1,ny):pbx(m,mat,iw,.007,.008,(x,y-ih/2+ih*j/ny,z+s*.004),C)
def boxj(m,w,h,d,x,y,z,C=CY4,mat='oak'):   # a case: sides, top, bottom, back
    [bx4(m,mat,.022,h,d,x+s*(w/2-.011),y,z,C) for s in(-1,1)];bx4(m,mat,w,.022,d,x,y+h-.022,z,C);bx4(m,mat,w,.022,d,x,y,z,C);bx4(m,mat,w-.02,h-.02,.010,x,y+.01,z-d/2+.006,C)
def pull4(m,x,y,z,w=.09):bx4(m,'black',w*1.25,.055,.004,x,y-.028,z,IR4,r=.001);T(m,'black',[(x-w/2,y+.008,z+.004),(x-w/2,y-.018,z+.022),(x+w/2,y-.018,z+.022),(x+w/2,y+.008,z+.004)],.0045,8,IR4)
def corner4(m,x0,x1,y0,y1,z,s=.045):[bx4(m,'black',s,s,.003,x+(s/2 if x==x0 else -s/2),y if y==y0 else y-s,z,IR4,r=.001) for x in(x0,x1) for y in(y0,y1)]
def drw4(m,w,h,x,y,z,C=CY4,n=1,iron=True):bx4(m,'oak',w-.008,h-.008,.020,x,y+.004,z,C);[pull4(m,x+(i-(n-1)/2)*w*.52,y+h*.56,z+.011) for i in range(n)];iron and corner4(m,x-w/2+.004,x+w/2-.004,y+.004,y+h-.004,z+.011)
# ---------- seats
def kyzab():m=M();cush(m,.56,.075,.56,(0,.040,0),'linen',puff=.030);S(m,'linen',.012,(0,.082,0),(.9,.86,.76),sy=.5);[T(m,'linen',[(0,.081,0),(a*.035,.080,b*.035)],.002,5,(.9,.86,.76)) for a in(-1,1) for b in(-1,1)];return m
def kyzai():   # a chair back with no legs
    m=M();bx4(m,'oak',.44,.018,.42,0,0,.02,CY4);cush(m,.44,.06,.42,(0,.05,.03),'linen',puff=.018);o=M();[bx4(o,'oak',.05,.50,.018,s*.17,0,0,CY4) for s in(-1,1)];bx4(o,'oak',.46,.10,.020,0,.42,0,CY4,r=.008);bx4(o,'oak',.40,.05,.016,0,.22,0,CY4);m.merge(o,(0,.01,-.18),rx=-.22);return m
def kyarm(n=1):   # low bent chair with a broad seat for sitting close to the floor
    m=M();w=.66*n
    for s in(-1,1):
        x=s*(w/2-.02);T(m,'oak',[(x,.018,.34),(x,.018,-.36)],.018,12,CY4);T(m,'oak',[(x,.02,.32),(x,.30,.30),(x,.50,.24),(x,.52,.05),(x,.50,-.20),(x,.30,-.30),(x,.02,-.34)],.018,12,CY4,k=6);bx4(m,'oak',.075,.020,.40,x,.505,.04,CY4,r=.008)
    for z in(.29,-.25):bx4(m,'oak',w-.04,.05,.025,0,.20,z,CY4)
    o=M();[bx4(o,'oak',.030,.56,.022,x,0,0,CY4) for x in np.linspace(-w/2+.06,w/2-.06,4*n+1)];bx4(o,'oak',w-.04,.055,.026,0,.53,0,CY4,r=.008);m.merge(o,(0,.22,-.24),rx=-.24)
    for i in range(n):x=(i-(n-1)/2)*.62;cush(m,.60,.12,.58,(x,.31,.02),'linen',puff=.022);cush(m,.58,.42,.10,(x,.60,-.24),'linen',puff=.020,rx=-.24)
    return m
def kystl():m=M();[bx4(m,'oak',.028,.34,.028,a*.15,0,b*.12,CY4) for a in(-1,1) for b in(-1,1)];bx4(m,'oak',.38,.026,.30,0,.34,0,CY4,r=.006);[bx4(m,'oak',.30,.03,.018,0,.12,b*.12,CY4) for b in(-1,1)];return m
def kybnc():m=M();[bx4(m,'oak',.045,.36,.30,s*.52,0,0,CY4) for s in(-1,1)];[bx4(m,'oak',1.30,.030,.112,0,.36,-.118+.118*i,CY4) for i in range(3)];bx4(m,'oak',1.04,.06,.022,0,.20,0,CY4);return m
# ---------- tables
def kylow(w=1.20,d=.80,h=.33):
    m=M();bx4(m,'walnut',w,.032,d,0,h-.032,0,KD4,r=.010);bx4(m,'walnut',w-.14,.05,d-.14,0,h-.082,0,KD4)
    for a in(-1,1):
        for b in(-1,1):bx4(m,'walnut',.065,h-.05,.065,a*(w/2-.09),0,b*(d/2-.09),KD4,r=.010);bx4(m,'walnut',.09,.022,.09,a*(w/2-.09),0,b*(d/2-.09),KD4,r=.008)
    return m
def kykot():   # low table with a heater under it and a thick quilt
    m=M();w=.86;h=.37
    t=np.linspace(0,1,9);n=20;a=np.arange(4*n);P=[]
    def sq(k,R):   # a point round a square, k from 0 to 4
        s=int(k)%4;u=(k%1)*2-1;return [(u,1),(1,-u),(-u,-1),(-1,u)][s][0]*R,[(u,1),(1,-u),(-u,-1),(-1,u)][s][1]*R
    for v in t:
        for i in a:
            k=i/n;x,z=sq(k,1.);out=.44+.30*v**1.5;wv=(.030*v)*np.sin(i*2*pi/n*3);c=max(abs(x),abs(z));rr=np.hypot(x,z);f=1-.10*v*(rr-1)/.414;P.append((x*(out*f+wv),h-.045-(h-.075)*np.sin(v*pi/2)**.9,z*(out*f+wv)))
    F=[[j*len(a)+i,(j+1)*len(a)+i,(j+1)*len(a)+(i+1)%len(a)] for j in range(8) for i in a]+[[j*len(a)+i,(j+1)*len(a)+(i+1)%len(a),j*len(a)+(i+1)%len(a)] for j in range(8) for i in a];P=np.array(P);F=np.array(F);U_=np.c_[P[:,0]+P[:,1]*.5,P[:,2]+P[:,1]*.5];nn=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);F=F if nn@(P[F[0][0]]*[1,0,1])>0 else F[:,::-1];m.add('linen',P,F,U_,(1,1,1))
    m.add('linen',P-smooth(P,F)*.02,F[:,::-1],U_,(.9,.86,.8));bx4(m,'linen',.90,.03,.90,0,h-.055,0,(1,1,1),r=.012);bx4(m,'walnut',w,.026,w,0,h-.022,0,KD4,r=.008);return m
def kycha():m=M();cy(m,'walnut',.40,.026,(0,.255,0),KD4,n=56);cy(m,'walnut',.33,.03,(0,.225,0),KD4,n=48);[bx4(m,'walnut',.05,.235,.05,.24*np.cos(a),0,.24*np.sin(a),KD4,r=.006,ry=-a) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)];return m
def kydsk():   # low writing desk with turned-up ends
    m=M();w,d,h=1.00,.42,.32;bx4(m,'walnut',w,.026,d,0,h-.026,0,KD4,r=.005);[bx4(m,'walnut',.05,.030,d,s*(w/2-.025),h-.004,0,KD4,r=.010) for s in(-1,1)];[bx4(m,'walnut',.030,h-.03,d-.05,s*(w/2-.10),0,0,KD4) for s in(-1,1)];bx4(m,'walnut',w-.23,.085,d-.07,0,h-.112,0,KD4);[(bx4(m,'walnut',.36,.07,.012,s*.19,h-.105,d/2-.032,KD4),S(m,'black',.011,(s*.19,h-.07,d/2-.018),IR4)) for s in(-1,1)];return m
def kytal(w=1.70,d=.86):   # an eating table at chair height, for a 1920s kitchen
    m=M();h=.74;bx4(m,'oak',w,.034,d,0,h-.034,0,CY4,r=.006);[bx4(m,'oak',.065,h-.034,.065,a*(w/2-.10),0,b*(d/2-.09),CY4,r=.006) for a in(-1,1) for b in(-1,1)];[bx4(m,'oak',w-.26,.08,.024,0,h-.114,b*(d/2-.09),CY4) for b in(-1,1)];[bx4(m,'oak',.024,.08,d-.24,a*(w/2-.10),h-.114,0,CY4) for a in(-1,1)];return m
def kychr():m=M();w,d=.42,.42;[bx4(m,'oak',.032,.43,.032,s*(w/2-.02),0,d/2-.02,CY4) for s in(-1,1)];[bx4(m,'oak',.032,.80,.032,s*(w/2-.02),0,-d/2+.02,CY4) for s in(-1,1)];[bx4(m,'oak',w-.04,.045,.02,0,.385,z,CY4) for z in(-d/2+.02,d/2-.02)];[bx4(m,'oak',.02,.045,d-.04,s*(w/2-.02),.385,0,CY4) for s in(-1,1)];bx4(m,'oak',w,.05,.026,0,.76,-d/2+.02,CY4,r=.006);[bx4(m,'oak',w-.06,.026,.016,0,y,-d/2+.02,CY4) for y in(.56,.66)];cush(m,w,.045,d-.02,(0,.45,.01),'linen',puff=.010);return m
def kynst():m=M();boxj(m,.44,.40,.36,0,0,0);drw4(m,.40,.13,0,.25,.175);bx4(m,'oak',.40,.016,.33,0,.23,0,CY4);return m
# ---------- storage
def kytan(w=.96,h=1.06,rows=((2,.20),(1,.20),(1,.20),(1,.20))):   # chest of drawers with black iron
    m=M();d=.42;boxj(m,w,h,d,0,0,0,CY4);y=.03
    for n,k in rows[::-1]:
        k=(h-.06)/len(rows);[drw4(m,(w-.05)/n,k,(i-(n-1)/2)*(w-.05)/n,y,d/2-.008,CY4,1 if n>1 else 2) for i in range(n)];y+=k
    corner4(m,-w/2,w/2,0,h,d/2+.001,.07);[T(m,'black',[(s*(w/2+.004),h*.70,-.06),(s*(w/2+.030),h*.66,-.06),(s*(w/2+.030),h*.66,.06),(s*(w/2+.004),h*.70,.06)],.006,8,IR4) for s in(-1,1)];return m
def kystp():   # a chest built like a flight of stairs
    m=M();d=.40;n=5;W=.34;H=.32
    for i in range(n):
        x=(i-(n-1)/2)*W;h=H*(i+1);boxj(m,W,h,d,x,0,0,CY4)
        for j in range(i+1):
            y=H*j
            if (i+j)%3==0:drw4(m,W-.05,H/2-.02,x,y+.02,d/2-.008,CY4);drw4(m,W-.05,H/2-.02,x,y+H/2,d/2-.008,CY4)
            elif (i+j)%3==1:bx4(m,'oak',W-.054,H-.05,.018,x,y+.025,d/2-.010,CY4);pull4(m,x+.07,y+H*.55,d/2,.05);corner4(m,x-W/2+.027,x+W/2-.027,y+.025,y+H-.025,d/2)
            else:lat4(m,W-.054,H-.05,(x,y+H/2,d/2-.012),7,1,back='walnut',Cb=(.5,.4,.3))
            bx4(m,'oak',W,.020,d,x,y+H-.020,0,CY4)
        bx4(m,'oak',W+.012,.026,d+.02,x+.006,h-.004,.006,CY4)
    return m
def kymiz(w=1.20,h=1.62):   # kitchen cupboard: sliding lattice above, drawers, sliding boards below
    m=M();d=.44;boxj(m,w,h,d,0,0,0,KD4);[bx4(m,'oak',w-.03,.022,d-.02,0,y,0,KD4) for y in(.62,.80,1.20)];z=d/2-.010
    for s in(-1,1):lat4(m,w/2-.01,.76,(s*(w/4-.011),1.20,z-(.022 if s>0 else 0)),9,3,back='black',C=KD4,Cb=(.10,.09,.08));bx4(m,'oak',w/2-.01,.59,.018,s*(w/4-.011),.025,z-(.02 if s>0 else 0),KD4);[bx4(m,'oak',.02,.55,.008,s*(w/4-.011)+q*w*.09,.045,z+.012-(.02 if s>0 else 0),KD4) for q in(-1,0,1)]
    [drw4(m,(w-.05)/3,.155,(i-1)*(w-.05)/3,.642,z,KD4,iron=False) for i in range(3)];bx4(m,'oak',w+.05,.028,d+.04,0,h-.004,.01,KD4);return m
def kyboo():   # low bookcase with sliding paper doors at one end
    m=M();w,h,d=1.40,.66,.32;boxj(m,w,h,d,0,0,0,CY4);bx4(m,'oak',.02,h-.04,d-.02,.10,.02,0,CY4);bx4(m,'oak',.80,.018,d-.02,-.29,h/2,0,CY4);[lat4(m,.30,h-.05,(.255+.285*i,h/2,d/2-.012-.02*i),3,5) for i in(0,1)];return m
def kyget():m=M();w,h,d=.92,.88,.36;boxj(m,w,h,d,0,0,0,CY4);[lat4(m,w/2-.012,h-.05,(s*(w/4-.012),h/2,d/2-.012-(.02 if s>0 else 0)),12,1,back='walnut',Cb=(.55,.42,.30)) for s in(-1,1)];bx4(m,'oak',w+.05,.026,d+.03,0,h-.004,.005,CY4);return m
def kywdr():   # tall wardrobe, papered sliding doors with a painted plum branch
    m=M();w,h,d=1.50,1.86,.62;boxj(m,w,h,d,0,0,0,KD4)
    for s in(-1,1):
        x=s*(w/4-.014);z=d/2-.012-(.024 if s>0 else 0);W=w/2-.006;H=h-.05;bx4(m,'black',W,H,.018,x,.025,z,LB4);quad(m,'pic_kyplm',W-.05,H-.05,(x,.025+H/2,z+.010),uv=1);cy(m,'black',.028,.005,(x+s*(W/2-.09),.92,z+.010),IR4,rx=pi/2,n=24)
    bx4(m,'oak',w+.05,.03,d+.03,0,h-.004,.005,KD4);return m
def kymed():m=M();w,h,d=1.60,.46,.40;boxj(m,w,h,d,0,0,0,KD4);[lat4(m,.50,h-.05,(s*.53,h/2,d/2-.012),11,1,back='black',C=KD4,Cb=(.08,.07,.06)) for s in(-1,1)];bx4(m,'oak',.54,.018,d-.03,0,h/2,0,KD4);[bx4(m,'oak',.02,h-.04,d-.02,s*.275,.02,0,KD4) for s in(-1,1)];return m
def kydis():   # open shelves at different heights, for a few good things
    m=M();w,h,d=1.10,1.10,.28;[bx4(m,'walnut',.026,h,d,s*(w/2-.013),0,0,KD4) for s in(-1,1)];bx4(m,'walnut',w,.026,d,0,h-.026,0,KD4);bx4(m,'walnut',w,.026,d,0,.05,0,KD4);bx4(m,'walnut',.62,.022,d,-w/2+.31,.42,0,KD4);bx4(m,'walnut',.56,.022,d,w/2-.28,.66,0,KD4);bx4(m,'walnut',.022,.25,d,.06,.43,0,KD4);lat4(m,.40,.32,(w/2-.225,.235,d/2-.012),4,3,back='paper',C=KD4,mat='walnut');bx4(m,'walnut',.014,.33,d-.02,.09,.07,0,KD4);return m
# ---------- beds
def kyfut(w=1.30,n=2):   # a thick sleeping mat spread on the floor, a quilt turned back
    m=M();l=2.04;cush(m,w,.09,l,(0,.045,0),'cotton',puff=.018,);cush(m,w-.02,.05,l-.02,(0,.105,0),'cotton',puff=.012);o=M();cush(o,w+.22,.11,1.42,(0,.165,.32),'linen',puff=.030);[cush(o,.12,.13,1.40,(s*(w/2+.09),.09,.32),'linen',puff=.02) for s in(-1,1)];m.merge(o,(0,0,0));cush(m,w+.20,.055,.34,(0,.235,-.24),'cotton',puff=.012)
    for i in range(n):cush(m,.46,.11,.28,((i-(n-1)/2)*.60,.175,-.80),'cotton',puff=.030)
    return m
def kybed():   # low platform bed
    m=M();w,l=1.62,2.10;[bx4(m,'oak',w+.22,.045,.105,0,.17,-l/2+.055+i*(l-.11)/18,CY4,r=.004) for i in range(19)];[bx4(m,'oak',.07,.17,l-.30,s*(w/2-.16),0,0,CY4) for s in(-1,1)];cush(m,w,.16,l-.10,(0,.295,.02),'cotton',puff=.012);cush(m,w+.02,.09,1.46,(0,.40,.30),'linen',puff=.025);cush(m,w+.02,.05,.30,(0,.44,-.30),'cotton',puff=.010);[cush(m,.62,.13,.38,(s*.40,.43,-.76),'cotton',puff=.032) for s in(-1,1)];o=M();bx4(o,'oak',w+.22,.05,.03,0,.42,0,CY4);[bx4(o,'oak',.05,.44,.03,s*(w/2+.06),0,0,CY4) for s in(-1,1)];lat4(o,w+.06,.30,(0,.26,0),14,1,back=None);m.merge(o,(0,.19,-l/2+.02));return m
def kyfol():m=M();[cush(m,1.00,.15,.66,(0,.075+.15*i,.01*(i%2)),'cotton' if i%2 else 'linen',puff=.030) for i in range(3)];cush(m,.96,.10,.60,(0,.50,0),'linen',puff=.03);[cush(m,.44,.10,.26,(s*.24,.60,0),'cotton',puff=.03) for s in(-1,1)];return m
# ---------- warmth
def ash4(m,r,y,sq=0):
    if sq:bx4(m,'matte',2*r,.012,2*r,0,y,0,(.30,.29,.28))
    else:cy(m,'matte',r,.012,(0,y,0),(.30,.29,.28),n=36)
    R=rnd(4);[BW(m,'glow' if i%3==0 else 'matte',.035,.030,.10,(.05*np.cos(i*2.1),y+.024,.05*np.sin(i*2.1)),(1,.30,.06) if i%3==0 else (.10,.09,.09),r=.006,ry=i*1.3+R.rand()) for i in range(7)]
def kettle4(m,x,y,z,r=.095):   # iron kettle with rows of small bumps
    L(m,'black',[(0,0),(r*.62,0),(r*.95,r*.30),(r*1.02,r*.72),(r*.86,r*1.22),(r*.42,r*1.44),(0,r*1.46)],(x,y,z),IR4,n=36);cy(m,'black',r*.34,.010,(x,y+r*1.46,z),IR4,n=24);S(m,'black',.014,(x,y+r*1.46+.018,z),IR4)
    for j,(v,q) in enumerate(((.55,1.015),(.78,1.02),(1.0,.965))):[S(m,'black',.0055,(x+r*q*np.cos(a),y+r*v,z+r*q*np.sin(a)),IR4,n=6) for a in np.linspace(0,2*pi,23)[:-1]+j*.14]
    T(m,'black',[(x+r*.90,y+r*.80,z),(x+r*1.25,y+r*1.02,z),(x+r*1.45,y+r*1.36,z)],.012,10,IR4,k=4);T(m,'black',[(x-r*.55,y+r*1.34,z),(x-r*.50,y+r*2.05,z),(x,y+r*2.35,z),(x+r*.50,y+r*2.05,z),(x+r*.55,y+r*1.34,z)],.006,8,IR4,k=6)
def kyhib():m=M();L(m,'ceramic',[(0,0),(.17,0),(.23,.10),(.24,.22),(.215,.26),(.235,.275),(.235,.29),(.20,.29),(.19,.27),(.19,.24),(0,.24)],(0,0,0),(1,1,1),n=48,fl=False);ash4(m,.19,.235);[T(m,'black',[(.10*np.cos(a),.24,.10*np.sin(a)),(.09*np.cos(a),.335,.09*np.sin(a))],.005,6,IR4) for a in(0,2.09,4.19)];ring(m,'black',.09,.005,(0,.335,0),IR4);kettle4(m,0,.34,0,.085);return m
def kyiro():   # floor hearth: a square frame, ash, a pot stand
    m=M();w=.96;[bx4(m,'walnut',w,.05,.09,0,0,s*(w/2-.045),KD4) for s in(-1,1)];[bx4(m,'walnut',.09,.05,w-.18,s*(w/2-.045),0,0,KD4) for s in(-1,1)];ash4(m,w/2-.09,.012,1);flames0(m,0,.045,0,.16);return m
def kyjiz():   # the hook that hangs from the ceiling over it, with a wooden fish as the lever
    m=M();cy(m,'bamboo',.026,1.10,(0,-1.10,0),BM4,n=16);cy(m,'black',.034,.012,(0,-.012,0),IR4,n=20);T(m,'black',[(0,-1.05,0),(0,-1.42,0),(.0,-1.52,.02),(.0,-1.55,.06),(0,-1.50,.085)],.007,8,IR4,k=4);t=np.linspace(0,1,15);Q=np.c_[np.r_[-.20+.36*t,(.16-.36*t)],np.r_[.045*np.sin(pi*t)**.7,-.045*np.sin(pi*t)**.7]];upr(m,'walnut',Q,-.014,.028,KD4,.006,c=(0,-1.12,0));upr(m,'walnut',np.array([(.14,0),(.23,.055),(.21,0),(.23,-.055)]),-.010,.020,KD4,.004,c=(0,-1.12,0));S(m,'black',.006,(-.15,-1.108,.016),IR4)
    kettle4(m,0,-1.80,.03,.10);return m
def kykam():   # cook stove of plaster and small tiles, two pots with wooden lids
    m=M();w,h,d=1.30,.66,.62;bx4(m,'white',w,h-.05,d,0,0,0,(.88,.85,.78),r=.04);bx4(m,'stonef',w+.03,.05,d+.03,0,h-.05,0,ST4,r=.012)
    for i in range(15):
        for j in range(2):pbx(m,'gloss',.078,.078,.006,(-w/2+.105+.0775*i,.44+.082*j,d/2+.003),(.40,.54,.52) if (i+j)%2 else (.74,.76,.70))
    for s in(-1,1):
        x=s*.32;bx4(m,'black',.26,.22,.016,x,.10,d/2,IR4,r=.01);bx4(m,'black',.20,.16,.014,x,.13,d/2+.010,(.14,.14,.15),r=.006);cy(m,'brass',.012,.016,(x+.07,.21,d/2+.018),rx=pi/2,n=14);L(m,'black',[(0,0),(.12,.0),(.19,.08),(.20,.16),(.225,.165),(.225,.18),(.19,.18),(0,.18)],(x,h-.06,0),IR4,n=44);cy(m,'oak',.185,.030,(x,h+.12,0),CY4,n=40);bx4(m,'oak',.26,.035,.035,x,h+.15,0,CY4)
    cy(m,'black',.065,2.6-h,(0,h,-d/2+.13),IR4,n=24);return m
# ---------- light through paper
def kyand():m=M();w,h=.27,.62;[bx4(m,'black',.018,h,.018,a*(w/2),0,b*(w/2),LB4) for a in(-1,1) for b in(-1,1)];bx4(m,'black',w+.03,.018,w+.03,0,.10,0,LB4);[ (pbx(m,'shade',w-.01,h-.16,.003,(0,.12+(h-.16)/2,s*(w/2-.004)),(1,.98,.92)),pbx(m,'shade',.003,h-.16,w-.01,(s*(w/2-.004),.12+(h-.16)/2,0),(1,.98,.92))) for s in(-1,1)]
def paperbox(m,w,h,d,x,y,z,nx,ny,C=LB4,mat='black',nz=None,Cp=(1,.98,.92)):   # a lit box of paper with a wooden grid; y is the under side
    t=.010
    for s in(-1,1):
        pbx(m,'shade',w-.01,h-.01,.002,(x,y+h/2,z+s*(d/2-.005)),Cp);pbx(m,'shade',.002,h-.01,d-.01,(x+s*(w/2-.005),y+h/2,z),Cp)
        for i in range(nx+1):pbx(m,mat,t,h,t,(x-w/2+w*i/nx,y+h/2,z+s*d/2),C)
        for i in range(1,(nz or nx)):pbx(m,mat,t,h,t,(x+s*w/2,y+h/2,z-d/2+d*i/(nz or nx)),C)
        for j in range(ny+1):pbx(m,mat,w+t,t,t,(x,y+h*j/ny,z+s*d/2),C);pbx(m,mat,t,t,d+t,(x+s*w/2,y+h*j/ny,z),C)
    pbx(m,'shade',w-.01,.002,d-.01,(x,y+.004,z),Cp)
def kyand():m=M();w=.26;[bx4(m,'black',.018,.60,.018,a*w/2,0,b*w/2,LB4) for a in(-1,1) for b in(-1,1)];bx4(m,'black',w+.05,.018,w+.05,0,.09,0,LB4);paperbox(m,w,.42,w,0,.13,0,2,3);[bx4(m,'black',.014,.014,w,s*w/2,.575,0,LB4) for s in(-1,1)];T(m,'black',[(-w/2,.58,0),(-w/2+.02,.70,0),(w/2-.02,.70,0),(w/2,.58,0)],.006,8,LB4);return m
def kytbl():m=M();bx4(m,'black',.20,.02,.20,0,0,0,LB4);paperbox(m,.16,.20,.16,0,.02,0,2,3);bx4(m,'black',.19,.012,.19,0,.22,0,LB4);return m
def kyflo():m=M();bx4(m,'walnut',.34,.03,.34,0,0,0,KD4);paperbox(m,.28,1.10,.28,0,.03,0,2,7,KD4,'walnut');bx4(m,'walnut',.32,.018,.32,0,1.13,0,KD4);return m
def kypen():m=M();cy(m,'black',.05,.02,(0,-.02,0),IR4,n=24);T(m,'black',[(0,-.02,0),(0,-.55,0)],.004,6,IR4);bx4(m,'oak',.50,.022,.50,0,-.572,0,CY4);[bx4(m,'oak',.50,.012,.012,0,-.58,s*.12,CY4) for s in(-1,1)];paperbox(m,.44,.24,.44,0,-.82,0,3,2,CY4,'oak');return m
def kyrnd(R=.24):   # round lantern: paper over many thin hoops
    m=M();cy(m,'black',.05,.02,(0,-.02,0),IR4,n=24);T(m,'black',[(0,-.02,0),(0,-.52,0)],.004,6,IR4);c=-.52-R*.92;t=np.linspace(-pi/2+.28,pi/2-.28,30);L(m,'shade',[(R*np.cos(a)+(.004 if i%2 else 0),R*.95*np.sin(a)) for i,a in enumerate(t)],(0,c,0),(1,.94,.80),n=44,fl=False);[ring(m,'black',R*np.cos(.28-pi/2)*1.0,.006,(0,c+s*R*.915,0),LB4) for s in(-1,1)];cy(m,'black',R*.27,.010,(0,c+R*.91,0),LB4,n=30);return m
def kybul():m=M();bx4(m,'oak',.42,.022,.42,0,-.022,0,CY4);paperbox(m,.38,.10,.38,0,-.122,0,4,1,CY4,'oak');[ (pbx(m,'oak',.008,.008,.38,(-.19+.095*i,-.122,0),CY4),pbx(m,'oak',.38,.008,.008,(0,-.122,-.19+.095*i),CY4)) for i in(1,2,3)];return m
def kysco():m=M();bx4(m,'oak',.20,.40,.014,0,0,.007,CY4);paperbox(m,.15,.30,.10,0,.05,.066,2,3,CY4,'oak');[bx4(m,'oak',.19,.012,.13,0,y,.075,CY4) for y in(.036,.352)];return m
# ---------- on the wall
def scr4(pic,w=.46,h=.92,Cf=(.36,.42,.40)):   # hanging picture scroll: painting, a cloth border, rollers
    m=M();H=1.50;pbx(m,'linen',w+.12,H,.003,(0,H/2+.03,.012),Cf);pbx(m,'linen',w+.02,h+.10,.002,(0,.80,.0145),(.80,.74,.58));quad(m,pic,w,h,(0,.80,.0165),uv=1);T(m,'black',[(-w/2-.10,.03,.016),(w/2+.10,.03,.016)],.014,12,LB4);[S(m,'gloss',.018,(s*(w/2+.10),.03,.016),(.86,.82,.72)) for s in(-1,1)];T(m,'black',[(-w/2-.065,H+.03,.012),(w/2+.065,H+.03,.012)],.007,8,LB4);T(m,'linen',[(-w/2+.05,H+.03,.012),(0,H+.13,.008),(w/2-.05,H+.03,.012)],.0025,6,(.45,.20,.14));[pbx(m,'linen',.014,.36,.002,(s*w*.26,H+.03-.18,.015),(.80,.74,.58)) for s in(-1,1)];return m
def kywin():   # a round window to hang on a wall: bamboo lattice over paper
    m=M();R=.42;ring(m,'walnut',R,.024,(0,R,.02),KD4,n=64,rx=pi/2,q=12);cy(m,'paper',R-.005,.004,(0,R,.006),PA4,n=56,rx=pi/2)
    for i in range(-3,4):
        u=i*.115;l=np.sqrt(R*R-u*u)-.01;T(m,'bamboo',[(u,R-l,.018),(u,R+l,.018)],.008,8,BM4);i%2==0 and T(m,'bamboo',[(-l,R+u,.030),(l,R+u,.030)],.008,8,BM4)
    return m
def kyclk():   # eight-sided wall clock with a pendulum box
    m=M();a=np.linspace(0,2*pi,9)[:-1]+pi/8;upr(m,'walnut',np.c_[.175*np.cos(a),.175*np.sin(a)],0,.055,KD4,.008,c=(0,.40,0));cy(m,'white',.125,.004,(0,.40,.057),(.95,.92,.84),rx=pi/2,n=44);ring(m,'brass',.128,.006,(0,.40,.060),n=48,rx=pi/2);[bx4(m,'black',.006,.020 if i%3 else .030,.002,.105*np.sin(i*pi/6),.40+.105*np.cos(i*pi/6)-(.010 if i%3 else .015),.062,IR4,rz=-i*pi/6) for i in range(12)]
    for l,w,q in((.062,.010,-.95),(.092,.007,1.05)):o=M();bx4(o,'black',w,l,.002,0,-.01,0,IR4);m.merge(o,(0,.40,.0645),rz=q)
    bx4(m,'walnut',.19,.25,.050,0,0,.025,KD4,r=.008);bx4(m,'black',.13,.17,.004,0,.035,.050,(.06,.05,.045));T(m,'brass',[(0,.21,.055),(.012,.085,.055)],.003,6);cy(m,'brass',.030,.006,(.013,.075,.053),rx=pi/2,n=24);return m
def kyhok():m=M();bx4(m,'oak',.92,.09,.020,0,0,.010,CY4);[ (cy(m,'walnut',.012,.075,(x,.045,.02),KD4,rx=pi/2,n=14),cy(m,'walnut',.017,.010,(x,.045,.09),KD4,rx=pi/2,n=16)) for x in np.linspace(-.38,.38,6)];return m
def kymir():m=M();w,h=.52,.74;bx4(m,'walnut',w,h,.016,0,0,.008,KD4);[bx4(m,'walnut',.040,h+.08,.030,s*(w/2-.02),-.04,.015,KD4,r=.006) for s in(-1,1)];[bx4(m,'walnut',w+.12,.040,.032,0,y,.016,KD4,r=.006) for y in(.0,h-.04)];quad(m,'mirror',w-.08,h-.08,(0,h/2,.0175));return m
def kycur():   # short split cloth curtain for a doorway
    m=M();w,h=1.30,.62;T(m,'bamboo',[(-w/2-.08,h,.05),(w/2+.08,h,.05)],.012,10,BM4);[T(m,'black',[(s*(w/2+.05),h,.0),(s*(w/2+.05),h,.05)],.007,6,IR4) for s in(-1,1)]
    for k in range(4):
        W=w/4-.012;x0=-w/2+k*w/4+.006;u,v,F=grid(8,10);z=.05+.020*np.sin(u*pi*2+k*1.3)*v**.8;P=np.c_[x0+u*W,h-v*h,z];N=smooth(P,F);m.add('linen',P,F,np.c_[u*W,v*h],(1,1,1),N);m.add('linen',P-N*.002,F[:,::-1],np.c_[u*W,v*h],(1,1,1),-N);[bx4(m,'linen',.035,.03,.026,x0+W*q,h-.018,.05,(1,1,1),r=.004) for q in(.15,.5,.85)]
        c=(x0+W/2,h*.42,.076);ring(m,'linen',.075,.0045,c,(2.2,2.1,1.9),n=36,rx=pi/2,q=5)
    return m
# ---------- screens
def kybyo(n=6,pw=.46,h=1.42):   # folding screen: a pine over gold clouds, painted across all its panels
    m=M();a=.42;x=0;z=0;P=[]
    for i in range(n):s=1 if i%2 else -1;P.append((x,z,s));x+=pw*np.cos(a);z+=s*pw*np.sin(a)
    cx=x/2;u,v,F=grid(1,1)
    for i,(x0,z0,s) in enumerate(P):
        o=M();bx4(o,'black',pw-.004,h,.020,0,0,0,LB4);bx4(o,'oak',pw-.05,h-.05,.021,0,.025,0,(.55,.42,.22));o.add('pic_kypin',np.stack([(u-.5)*(pw-.07),.035+(1-v)*(h-.07),0*u+.0115],1),F[:,::-1],np.stack([(i+u)/n,v],1),(1,1,1))
        for yy in(.0,h-.05):[bx4(o,'brass',.05,.05,.0225,q*(pw/2-.027),yy,0) for q in(-1,1)]
        m.merge(o,(x0-cx+pw/2*np.cos(a),0,z0+s*pw/2*np.sin(a)+.09),ry=-s*a)
    return m
def kysho():   # standing paper screen, two leaves
    m=M();a=.30
    for s in(-1,1):o=M();lat4(o,.78,1.62,(0,.87,0),4,7,both=True);bx4(o,'oak',.72,.30,.012,0,.09,0,CY4);[bx4(o,'oak',.03,.06,.03,q*.375,0,0,CY4) for q in(-1,1)];m.merge(o,(s*.39*np.cos(a),0,-.39*np.sin(a)+.11),ry=s*a)
    return m
# ---------- bath and kitchen
def kytub():   # deep square soaking tub of cypress
    m=M();w,d,h=1.16,.82,.66;t=.045;[bx4(m,'oak',w,h/5-.003,t,0,i*h/5,s*(d/2-t/2),CY4,r=.005) for i in range(5) for s in(-1,1)];[bx4(m,'oak',t,h/5-.003,d-2*t,s*(w/2-t/2),i*h/5,0,CY4,r=.005) for i in range(5) for s in(-1,1)];bx4(m,'oak',w-.05,.04,d-.05,0,.02,0,CY4);[bx4(m,'oak',w+.05,.035,.09,0,h,s*(d/2-.02),CY4,r=.008) for s in(-1,1)];[bx4(m,'oak',.09,.035,d-.13,s*(w/2-.02),h,0,CY4,r=.008) for s in(-1,1)];bx4(m,'gloss',w-.09,.01,d-.09,0,h-.13,0,(.42,.56,.54));T(m,'brass',[(w/2-.12,h+.03,-d/2+.03),(w/2-.12,h+.22,-d/2+.03),(w/2-.12,h+.24,-d/2+.10),(w/2-.12,h+.20,-d/2+.16)],.013,12,k=4);[S(m,'brass',.024,(w/2-.12+q*.09,h+.05,-d/2+.03)) for q in(-1,1)];return m
def kywst():m=M();w,d,h=.86,.48,.78;boxj(m,w,h,d,0,0,0,CY4);[lat4(m,w/2-.012,h-.06,(s*(w/4-.012),h/2,d/2-.012-(.02 if s>0 else 0)),10,1,back='walnut',Cb=(.62,.48,.34)) for s in(-1,1)];bx4(m,'oak',w+.05,.030,d+.03,0,h-.004,.005,CY4);L(m,'ceramic',[(0,0),(.10,0),(.20,.08),(.215,.125),(.205,.128),(.19,.09),(.09,.018),(0,.016)],(0,h+.026,.02),(.52,.62,.60),n=48,fl=False);T(m,'brass',[(0,h+.02,-.18),(0,h+.24,-.18),(0,h+.26,-.12),(0,h+.23,-.07)],.011,12,k=4);[S(m,'brass',.020,(q*.08,h+.05,-.18)) for q in(-1,1)];return m
def bucket4(m,x,y,z,r=.115,h=.115):
    [bx4(m,'oak',.030,h,.012,x+r*np.cos(a),y,z+r*np.sin(a),CY4,r=.002,ry=pi/2-a) for a in np.linspace(0,2*pi,25)[:-1]];cy(m,'oak',r-.004,.012,(x,y+.01,z),CY4,n=30);[ring(m,'brass',r+.008,.004,(x,y+q*h,z),n=36) for q in(.25,.75)]
def kystb():m=M();[bx4(m,'oak',.028,.24,.20,s*.12,0,0,CY4) for s in(-1,1)];bx4(m,'oak',.32,.028,.22,0,.24,0,CY4,r=.006);bucket4(m,.34,0,.03);return m
def kybas(kind=0,w=.90):   # base cabinet with a stone top
    m=M();h,d=.88,.60;bx4(m,'black',w-.02,.08,d-.08,0,0,-.02,LB4);bx4(m,'oak',w,h-.12,d-.03,0,.08,-.015,CY4)
    if kind:[drw4(m,w-.03,.24,0,.09+.247*i,d/2-.022,CY4,2,iron=False) for i in range(3)]
    else:[lat4(m,w/2-.012,.72,(s*(w/4-.004),.455,d/2-.018),9,1,back='walnut',Cb=(.66,.50,.34)) for s in(-1,1)]
    bx4(m,'stonef',w,.04,d,0,h-.04,0,ST4,r=.004);return m
def kysin():   # a shallow trough cut from one stone, on a cedar base
    m=M();w,h,d=1.30,.80,.62;[bx4(m,'oak',.08,h-.18,.08,a*(w/2-.08),0,b*(d/2-.08),CY4) for a in(-1,1) for b in(-1,1)];bx4(m,'oak',w-.10,.10,d-.10,0,h-.28,0,CY4);[bx4(m,'oak',w-.20,.024,.09,0,.16,-.18+.12*i,CY4) for i in range(4)];z=.045
    [bx4(m,'stonef',w,.18,.07,0,h-.18,s*(d/2-.035),ST4,r=.010) for s in(-1,1)];[bx4(m,'stonef',.07 if s<0 else .34,.18,d-.14,s*(w/2-(.035 if s<0 else .17)),h-.18,0,ST4,r=.010) for s in(-1,1)];bx4(m,'stonef',w-.10,.05,d-.10,0,h-.18,0,ST4);T(m,'brass',[(-.18,h,-d/2+.035),(-.18,h+.26,-d/2+.035),(-.18,h+.28,-d/2+.12),(-.18,h+.24,-d/2+.20)],.012,12,k=4);[S(m,'brass',.021,(-.18+q*.10,h+.03,-d/2+.035)) for q in(-1,1)];return m
def kyupr():m=M();w,h,d=.90,.62,.33;boxj(m,w,h,d,0,0,d/2,CY4);bx4(m,'oak',w-.03,.018,d-.03,0,h/2,d/2,CY4);[lat4(m,w/2-.004,h-.03,(s*(w/4-.004),h/2,d-.012-(.02 if s>0 else 0)),9,2,back='black',Cb=(.12,.10,.08)) for s in(-1,1)];return m
def kyisl():m=M();w,d,h=1.30,.66,.88;bx4(m,'oak',w,.05,d,0,h-.05,0,CY4,r=.006);[bx4(m,'oak',.07,h-.05,.07,a*(w/2-.06),0,b*(d/2-.06),CY4) for a in(-1,1) for b in(-1,1)];[bx4(m,'oak',w-.10,.12,.026,0,h-.17,b*(d/2-.05),CY4) for b in(-1,1)];[bx4(m,'oak',w-.14,.022,.095,0,.20,-.22+.11*i,CY4) for i in range(5)];return m
# ---------- small things
def kytea():   # tray, iron teapot, four cups
    m=M();cy(m,'black',.19,.010,(0,0,0),LQ4,n=48);ring(m,'black',.188,.007,(0,.012,0),LQ4,n=48);kettle4(m,-.03,.012,-.03,.055);[L(m,'ceramic',[(0,0),(.020,0),(.032,.018),(.034,.050),(.031,.050),(.028,.020),(0,.012)],(.12*np.cos(a),.012,.12*np.sin(a)),(.36,.50,.48) if i%2 else (.78,.72,.60),n=24,fl=False) for i,a in enumerate((-.5,.25,1.0,1.75))];return m
def kyket():m=M();kettle4(m,0,0,0,.105);return m
def kyvas():   # one branch in a bamboo cup
    m=M();cy(m,'bamboo',.052,.26,(0,0,0),BM4,n=28);[ring(m,'bamboo',.053,.004,(0,y,0),(.58,.48,.24),n=30) for y in(.07,.19)];cy(m,'matte',.046,.004,(0,.258,0),(.08,.06,.04),n=24);p=[(0,.24,0),(.03,.40,.01),(-.05,.55,.02),(.04,.72,0),(.16,.84,-.02)];T(m,'walnut',p,.006,8,(.35,.22,.16),k=4);T(m,'walnut',[(-.05,.55,.02),(-.16,.66,.03),(-.22,.78,.02)],.004,7,(.35,.22,.16),k=4);T(m,'walnut',[(.03,.40,.01),(.13,.50,.05)],.004,6,(.35,.22,.16));R=rnd(6)
    for q in[(-.22,.78,.02),(-.16,.67,.03),(-.10,.61,.025),(.16,.84,-.02),(.10,.79,-.01),(.04,.72,0),(.0,.64,.01),(.13,.50,.05),(.08,.455,.03),(-.04,.53,.02)]:
        c=np.array(q)+R.uniform(-.008,.008,3);[S(m,'petal',.0105,tuple(c+.011*np.array([np.cos(a),np.sin(a),.2])),(.96,.72,.76),sy=.8,n=7) for a in np.linspace(0,2*pi,6)[:-1]];S(m,'petal',.005,tuple(c+[0,0,.008]),(.95,.75,.25),n=6)
    return m
def kydol():   # two turned wooden dolls
    m=M()
    for x,h,c in((-.055,.21,(.72,.14,.10)),(.055,.16,(.20,.30,.42))):
        L(m,'gloss',[(0,0),(.030,0),(.033,.01),(.027,h*.45),(.021,h*.62),(0,h*.62)],(x,0,0),(.90,.74,.50),n=26);S(m,'gloss',.036,(x,h*.62+.027,0),(.92,.77,.54),sy=.92);[cy(m,'gloss',.0335-.006*q,.006,(x,.018+q*h*.42,0),c,n=26) for q in(.0,.16,.30,.72)];S(m,'gloss',.0372,(x,h*.62+.034,-.0065),(.04,.03,.03),sy=.86,n=22);[S(m,'black',.0032,(x+q*.012,h*.62+.026,.0345),(.04,.03,.03),n=6) for q in(-1,1)];S(m,'gloss',.0028,(x,h*.62+.014,.0345),(.75,.12,.10),n=6)
    return m
def kyumb():   # open umbrella of oiled paper, resting on its rim
    m=M();o=M();n=32;R=.52;a=np.linspace(0,2*pi,n+1)
    for i in range(n):
        A=np.array([(0,.20,0),(R*np.cos(a[i]),0,R*np.sin(a[i])),(R*np.cos(a[i+1]),0,R*np.sin(a[i+1]))]);w=.62;B_=A[0]+(A[1:]-A[0])*w;D_=A[0]+(A[1:]-A[0])*(w+.14);cl=lambda P,F,C:(o.add('paper',P,F,np.zeros((len(P),2)),C),o.add('paper',P-[0,.002,0],F[:,::-1],np.zeros((len(P),2)),C));cl(np.array([A[0],B_[0],B_[1]]),np.array([[0,2,1]]),(1,1,1));cl(np.array([B_[0],B_[1],D_[1],D_[0]]),np.array([[0,1,2],[0,2,3]]),(2.6,2.4,2.0));cl(np.array([D_[0],D_[1],A[2],A[1]]),np.array([[0,1,2],[0,2,3]]),(1,1,1));T(o,'bamboo',[tuple(A[0]-[0,.008,0]),tuple(A[1]-[0,.006,0])],.003,4,BM4)
    cy(o,'bamboo',.011,.62,(0,-.42,0),BM4,n=12);cy(o,'black',.030,.05,(0,.17,0),LB4,r2=.018,n=20);[T(o,'bamboo',[(0,-.02,0),(R*.55*np.cos(q),.082,R*.55*np.sin(q))],.002,4,BM4) for q in a[:-1:2]];b=1.02;m.merge(o,(0,.44,0),rx=b);return m
def kysan():   # wooden sandals
    m=M()
    for s in(-1,1):
        x=s*.065;bx4(m,'oak',.092,.018,.235,x,.042,0,CY4,r=.008);[bx4(m,'oak',.088,.044,.022,x,0,z,CY4) for z in(-.055,.060)];[T(m,'velvet',[(x,.060,.070),(x+q*.030,.092,.022),(x+q*.038,.060,-.040)],.0065,8,(.62,.10,.10),k=5) for q in(-1,1)]
    return m
def kybox():   # stacked lacquer boxes with a gold band
    m=M();[bx4(m,'gloss',.22,.075,.22,0,.079*i,0,LQ4 if i%2 else LB4,r=.006) for i in range(3)];bx4(m,'gloss',.228,.026,.228,0,.236,0,LB4,r=.008);[bx4(m,'brass',.224,.005,.224,0,.079*i+.070,0) for i in range(2)];R=rnd(3);[S(m,'brass',.006+.004*R.rand(),(R.uniform(-.08,.08),.262,R.uniform(-.08,.08)),sy=.2,n=8) for _ in range(14)];return m
def kykot2():   # long zither on two low feet
    m=M();w,l=.25,1.80;t=np.linspace(-1,1,9);n=2;P=[];F=[];u,v,F=grid(8,20);x=(u-.5)*w;P=np.c_[(v-.5)*l,.135+.028*(1-(2*u-1)**2)+.02*np.sin(pi*v),x];nn=smooth(P,F);F=F if nn[10,1]>0 else F[:,::-1];m.add('walnut',P,F,np.c_[v*l,u*w],(.62,.42,.28));bx4(m,'walnut',l,.075,w-.004,0,.062,0,(.55,.36,.24),r=.008);[bx4(m,'walnut',.05,.065,w-.03,s*.70,0,0,KD4) for s in(-1,1)];[bx4(m,'black',.022,.018,w-.01,s*.80,.150,0,LB4) for s in(-1,1)]
    for i in range(13):z=-w/2+.025+i*(w-.05)/12;y=.166+.024*(1-(2*(i/12)-1)**2);T(m,'white',[(-.80,y+.004,z),(-.45+.075*i,y+.045,z),(.80,y+.004,z)],.0009,4,(.95,.93,.85));bx4(m,'white',.010,.046,.030,-.45+.075*i,y-.004,z,(.92,.88,.78))
    return m
def kybon():   # small pine trained over a tray
    m=M();bx4(m,'ceramic',.34,.055,.22,0,.018,0,(.30,.38,.46),r=.010);[bx4(m,'ceramic',.05,.018,.04,a*.13,0,b*.08,(.30,.38,.46)) for a in(-1,1) for b in(-1,1)];bx4(m,'leafm',.32,.012,.20,0,.068,0,(.10,.20,.05),r=.005);limb_=[(.07,.07,0),(.05,.14,.01),(-.03,.20,.0),(-.05,.28,-.01),(.03,.34,0)];T(m,'walnut',limb_,[.022,.019,.016,.013,.009] if 0 else .015,10,(.42,.30,.22),k=5);T(m,'walnut',[(-.03,.20,0),(-.13,.23,.02),(-.19,.22,.03)],.008,8,(.42,.30,.22),k=4);T(m,'walnut',[(-.04,.26,0),(.07,.27,-.02),(.14,.25,-.02)],.007,8,(.42,.30,.22),k=4);R=rnd(7)
    for c,r in(((.03,.36,0),.085),((-.18,.245,.03),.075),((.14,.275,-.02),.07),((-.05,.31,.03),.05)):
        for i in range(70):a=R.uniform(0,2*pi);q=r*np.sqrt(R.rand());leaf(m,(c[0]+q*np.cos(a),c[1]+.018*(1-(q/r)**2),c[2]+q*np.sin(a)*.8),R.uniform(0,6.3),R.uniform(.7,1.5),.030,.0045,[(.05,.15,.05),(.08,.21,.07),(.11,.26,.08)][i%3],droop=.1,sh='lance',nt=2,ns=2)
    return m
# ---------- garden
def kylan(k=1.):   # stone lantern
    m=M();[L(m,'stonef',[(r*k,y*k) for r,y in Q],(0,0,0),ST4,n=n_,fl=False) for Q,n_ in((((0,0),(.21,0),(.22,.05),(.14,.10),(.085,.13),(.080,.52),(.095,.54),(.095,.57),(0,.57)),28),(((0,.57),(.10,.57),(.19,.65),(.19,.69),(0,.69)),6),(((0,.93),(.17,.93),(.27,.95),(.275,.975),(.13,1.06),(.05,1.09),(0,1.09)),6),(((0,1.08),(.035,1.08),(.06,1.13),(.045,1.18),(0,1.21)),18))]
    for i in range(6):a=i*pi/3+pi/6;bx4(m,'stonef',.034*k,.24*k,.034*k,.125*k*np.cos(a),.69*k,.125*k*np.sin(a),ST4,ry=-a)
    cy(m,'shade',.085*k,.23*k,(0,.695*k,0),(1,.80,.48),n=6);return m
def kywat():   # water basin with a bamboo spout
    m=M();L(m,'stonef',[(0,0),(.26,0),(.30,.10),(.29,.34),(.25,.42),(.17,.42),(.15,.37),(0,.36)],(0,0,0),ST4,n=22,fl=False);cy(m,'gloss',.155,.006,(0,.392,0),(.20,.32,.32),n=30);cy(m,'bamboo',.030,.86,(-.42,0,0),BM4,n=16);T(m,'bamboo',[(-.44,.76,0),(-.05,.60,0)],.020,12,BM4);T(m,'water',[(-.05,.595,0),(-.025,.50,0),(-.02,.39,0)],.006,6);o=M();cy(o,'bamboo',.030,.055,(0,0,0),BM4,n=18);T(o,'bamboo',[(.02,.03,0),(.42,.03,0)],.005,6,BM4);m.merge(o,(-.10,.425,.13),ry=.35);R=rnd(2);[S(m,'stonef',.05+.05*R.rand(),(.42*np.cos(a),.02,.42*np.sin(a)),tuple(np.array(ST4)*R.uniform(.7,1.05)),sy=.6,n=9) for a in np.linspace(.4,2*pi-1.0,9)];return m
def kybri():   # small arched red bridge
    m=M();l,w=2.2,.95;y=lambda x:.12+.34*(1-(2*x/l)**2);[bx4(m,'oak',.105,.035,w,x,y(x),0,(.60,.12,.07),r=.004,rz=np.arctan(-.34*8*x/l/l)) for x in np.linspace(-l/2+.05,l/2-.05,20)]
    for s in(-1,1):
        T(m,'enamel',[(x,y(x)-.03,s*(w/2-.05)) for x in np.linspace(-l/2,l/2,15)],.040,8,(.55,.09,.06));T(m,'enamel',[(x,y(x)+.52,s*(w/2-.05)) for x in np.linspace(-l/2+.05,l/2-.05,15)],.028,10,(.66,.10,.06))
        for x in(-l/2+.08,-.36,.36,l/2-.08):cy(m,'enamel',.034,.62,(x,y(x)-.02,s*(w/2-.05)),(.66,.10,.06),n=14);L(m,'black',[(0,0),(.038,0),(.040,.03),(.020,.06),(0,.075)],(x,y(x)+.60,s*(w/2-.05)),IR4,n=14)
    return m
def kyfen():   # bamboo screen, tied with black cord
    m=M();w,h=1.80,1.30;[cy(m,'bamboo',.040,h+.12,(s*(w/2-.02),0,0),(.52,.42,.22),n=16) for s in(-1,1)];R=rnd(5);[cy(m,'bamboo',.017,h-.05+R.uniform(-.015,.015),(x,.02,0),tuple(np.array(BM4)*R.uniform(.85,1.1)),n=9) for x in np.linspace(-w/2+.05,w/2-.05,46)]
    for y in(.18,.62,1.10):[T(m,'bamboo',[(-w/2,y,s*.028),(w/2,y,s*.028)],.014,8,(.60,.50,.26)) for s in(-1,1)];[ring(m,'black',.034,.004,(x,y,0),LB4,n=14,rx=pi/2,q=5) for x in np.linspace(-w/2+.20,w/2-.20,6)]
    return m
def kybmb():   # bamboo growing in a square trough
    m=M();bx4(m,'stonef',.90,.36,.36,0,0,0,(.30,.31,.32),r=.01);bx4(m,'matte',.84,.01,.30,0,.355,0,(.09,.07,.05));R=rnd(8)
    for i in range(11):
        x,z=-.38+.076*i,R.uniform(-.09,.09);h=R.uniform(1.6,2.35);dx=R.uniform(-.10,.10);p=lambda t:(x+dx*t*t,.35+h*t,z+.06*t*t);T(m,'leafm',[p(t) for t in np.linspace(0,1,7)],.011,8,(.20,.32,.10) if i%3 else (.34,.36,.12))
        for t in np.linspace(.32,1,8):
            c=p(t);a0=R.uniform(0,6.3)
            for q in range(5):a=a0+q*1.3;e=(c[0]+.10*np.cos(a),c[1]+.03,c[2]+.10*np.sin(a));leaf(m,e,a+R.uniform(-.5,.5),R.uniform(-.3,.5),R.uniform(.12,.19),.020,G[(i+q)%4],droop=.9,sh='lance',nt=3,ns=2)
    return m
def kybel():m=M();T(m,'linen',[(0,0,0),(0,-.10,0)],.002,5,(.8,.2,.15));L(m,'clear',[(0,-.10),(.030,-.105),(.052,-.14),(.055,-.17),(.046,-.20),(.044,-.20),(.052,-.17),(.049,-.142),(.028,-.108),(0,-.103)],(0,0,0),(.75,.90,.95),n=32,fl=False);[S(m,'gloss',.010,(.054*np.cos(a),-.165+.012*np.sin(a*3),.054*np.sin(a)),(.85,.18,.12),sy=.7,n=8) for a in(.2,1.3,2.6,4.0,5.2)];T(m,'linen',[(0,-.105,0),(0,-.28,0)],.0012,4,(.9,.88,.8));cy(m,'gloss',.010,.02,(0,-.20,0),(.3,.5,.6),n=12);pbx(m,'paper',.040,.15,.001,(0,-.355,0),(.85,1.05,1.1));return m
# ---------- sliding doors
def kydor(size=0,o=False,st='sho'):
    m=M();W,H_=((.92,2.12),(1.70,2.12),(3.40,2.12))[size];n=(1,2,4)[size];lw=W/n+.012;bx4(m,'walnut',W*(1 if n>1 else 1),.010,.075,0,0,0,KD4);bx4(m,'walnut',W,.030,.085,0,H_-.030,0,KD4)
    for k in range(n):
        c=-W/2+W*(k+.5)/n;z=.016 if (k in(1,2) if n==4 else k%2) else -.016
        if o:c=-W/2+W/n*(.5 if k<n/2 else n-.5) if n>1 else c-W*.93
        if o and n==1:z=.055
        if o and n==2:c=-W/4
        h=H_-.042;y=.011+h/2
        if st=='sho':q=M();b=.34;lat4(q,lw,h-b,(0,y+b/2,0),3 if lw<1 else 4,6,both=True);bx4(q,'oak',lw,b,.018,0,.011,0,CY4);m.merge(q,(c,0,z))
        else:
            u,v,F=grid(1,1);[m.merge(M().add('pic_kyplm',np.stack([(u-.5)*(lw-.05),(.5-v)*(h-.05),0*u],1),F[:,::-1],np.stack([u if (k<n/2)==(s>0) else 1-u,v],1),(1,1,1)),(c,y,z+s*.0105),ry=0 if s>0 else pi) for s in(-1,1)]
            bx4(m,'black',lw,h,.020,c,.011,z,LB4);e=1 if (k<n/2) else -1;[cy(m,'black',.030,.004,(c+e*(lw/2-.09),.92,z+s*.0105-(.004 if s<0 else 0)),IR4,rx=pi/2,n=24) for s in(-1,1)]
    return m
# ---------- the list
KM34={};DN='Kyoto'
add12(DN,'Seating',[('ky_zab','Floor cushion','square cushion seat pillow japanese tea',kyzab,FB4),('ky_zai','Legless chair with a back','floor chair low japanese',kyzai,FB4),('ky_arm','Low bentwood armchair','easy chair japanese cushion',kyarm,FB4),('ky_sof','Low two-seat wooden sofa','loveseat couch japanese',lambda:kyarm(2),FB4),('ky_chr','Plain ladder-back chair','dining kitchen cedar',kychr,FB4),('ky_stl','Small wooden stool','step seat cedar',kystl,WD4),('ky_bnc','Veranda bench','cedar plank seat outdoor',kybnc,WD4)])
add12(DN,'Tables',[('ky_low','Low table','coffee dining tea floor japanese',kylow,WD4),('ky_kot','Heated table with a quilt','low table heater blanket kotatsu warm japanese',kykot,FB4),('ky_cha','Round low table','folding tea family dining japanese',kycha,WD4),('ky_dsk','Low writing desk','floor desk drawers japanese',kydsk,WD4),('ky_tal','Cedar eating table','dining kitchen six',kytal,WD4),('ky_nst','Small bedside chest','nightstand drawer cedar iron',kynst,WD4)])
add12(DN,'Storage',[('ky_tan','Chest of drawers with iron fittings','dresser tansu clothes japanese',kytan,WD4),('ky_stp','Stair chest','staircase drawers cabinet tansu japanese',kystp,WD4),('ky_miz','Kitchen cupboard with lattice doors','pantry hutch dishes tansu japanese',kymiz,WD4),('ky_boo','Low bookcase with paper doors','shelves books japanese',kyboo,WD4),('ky_get','Shoe cupboard','entry shoes slats cabinet',kyget,WD4),('ky_wdr','Wardrobe with painted sliding doors','armoire closet plum blossom',kywdr,WD4),('ky_med','Low cabinet for a TV','media console slats',kymed,WD4),('ky_dis','Display shelves at many heights','etagere stand alcove',kydis,WD4)])
add12(DN,'Beds',[('ky_fut','Sleeping mat for two, on the floor','futon bed bedding quilt japanese',kyfut,FB4),('ky_fu1','Sleeping mat for one, on the floor','futon single bed bedding kids japanese',lambda:kyfut(.96,1),FB4),('ky_bed','Low cypress platform bed','queen bed slats',kybed,FB4),('ky_fol','Folded bedding','futon stack quilts pillows closet',kyfol,FB4)])
add12(DN,'Heating and cooling',[('ky_hib','Round charcoal brazier with a kettle','hibachi heater ceramic warm japanese',kyhib,PT4),('ky_iro','Floor hearth','sunken fire pit ash wood frame irori fireplace',kyiro),('ky_kam','Tiled cook stove with two pots','kitchen range rice kamado',kykam)])
add12(DN,'Heating and cooling',[('ky_jiz','Kettle on a ceiling hook','pot hanger hearth fish iron jizai kagi',kyjiz)],'c')
add12(DN,'Lamps',[('ky_pen','Square paper pendant','ceiling light cypress japanese',kypen),('ky_rnd','Round paper lantern','ceiling pendant globe japanese',kyrnd),('ky_bul','Flat paper ceiling light','flush lattice cedar hall closet',kybul)],'c')
add12(DN,'Lamps',[('ky_sco','Paper wall light','sconce cedar',kysco)],'w')
add12(DN,'Lamps',[('ky_and','Paper floor lantern','andon lamp lacquer',kyand),('ky_tbl','Small paper table lamp','bedside box',kytbl),('ky_flo','Tall paper floor lamp','standing column',kyflo)])
add12(DN,'Wall art',[('ky_scr','Hanging scroll: bamboo in ink','kakejiku picture painting japanese',lambda:scr4('pic_kybam')),('ky_sc2','Hanging scroll: hills in mist','kakejiku picture painting landscape japanese',lambda:scr4('pic_kymtn',Cf=(.30,.24,.28))),('ky_win','Round bamboo window panel','circle lattice paper moon',kywin),('ky_clk','Eight-sided wall clock','time pendulum schoolhouse',kyclk),('ky_hok','Peg rail','coat hooks cedar entry',kyhok,WD4),('ky_mir','Plain wood mirror','looking glass bathroom',kymir)],'w')
add12(DN,'Soft things',[('ky_cur','Split door curtain','noren cloth linen entrance japanese',kycur,FB4)],'w')
add12(DN,'Storage',[('ky_byo','Gold folding screen with a pine','room divider six panels byobu painting japanese',kybyo),('ky_sho','Paper folding screen','room divider shoji lattice japanese',kysho)])
add12(DN,'Bathroom',[('ky_tub','Deep cypress soaking tub','bath bathtub wood ofuro japanese',kytub),('ky_wst','Cedar washstand with a green bowl','sink vanity basin',kywst),('ky_stb','Bath stool and bucket','wash wood cypress japanese',kystb)])
add12(DN,'Kitchen',[('ky_sin','Stone trough sink','kitchen basin cedar faucet',kysin),('ky_bs1','Cedar base cabinet with slatted doors','lower counter stone',kybas),('ky_bs2','Cedar base cabinet with drawers','lower counter stone',lambda:kybas(1)),('ky_isl','Cedar work table','island kitchen',kyisl,WD4)])
add12(DN,'Kitchen',[('ky_upr','Wall cabinet with lattice doors','upper dishes cedar',kyupr)],'w')
add12(DN,'Little things',[('ky_tea','Tea tray with an iron pot','teapot cups lacquer japanese',kytea),('ky_ket','Iron kettle','tetsubin tea water japanese',kyket),('ky_vas','Plum branch in a bamboo vase','flowers blossom ikebana',kyvas),('ky_dol','Two turned wooden dolls','kokeshi toy japanese',kydol),('ky_umb','Open paper umbrella','parasol wagasa japanese',kyumb,FB4),('ky_san','Wooden sandals','geta shoes japanese',kysan),('ky_box','Stacked lacquer boxes','food picnic jubako japanese',kybox)])
add12(DN,'Music',[('ky_zit','Long zither','koto strings instrument japanese',kykot2)])
add12(DN,'Plants',[('ky_bon','Little trained pine in a tray','bonsai tree pot japanese',kybon)])
add12(DN,'Garden',[('ky_wat','Stone basin with a bamboo spout','water fountain garden tsukubai',kywat),('ky_bri','Small arched bridge','red garden pond',kybri),('ky_fen','Bamboo screen fence panel','garden privacy tied',kyfen),('ky_bmb','Bamboo in a stone trough','plant tall privacy screen',kybmb)])
add12(DN,'Garden',[('ky_bel','Glass wind bell','chime summer furin japanese hanging',kybel)],'c')
add12(DN,'Outdoor lights',[('ky_lan','Stone lantern','garden light toro japanese',kylan)])
for s_,n_,w_ in(('sho','Sliding paper door','shoji lattice japanese'),('plm','Sliding door with a plum branch','fusuma painted paper japanese')):
    for j_,x_ in enumerate(('','w','q')):
        for o_ in(0,1):KIT2.append(('dr'+s_+x_+('_o' if o_ else ''),n_ if not(j_ or o_) else '',w_+' doorway door' if not(j_ or o_) else '','d','Doors',OO(kydor,j_,bool(o_),s_),None))
_h=[('linen','zab zai arm sof chr kot fut fu1 bed fol cur'),('oak','stl bnc tal nst tan stp boo get wdr med hok isl miz'),('walnut','low cha dsk dis'),('ceramic','hib'),('paper','umb')]
for _m,_l in _h:KM34.update({'ky_'+i:_m for i in _l.split()})
LAMP.update(ky_pen=(0,1.8),ky_rnd=(0,1.7),ky_bul=(0,1.4),ky_sco=(0,.6),ky_and=(0,.8),ky_tbl=(0,.5),ky_flo=(0,1.0),ky_lan=(0,.8),ky_iro=(0,.8))
