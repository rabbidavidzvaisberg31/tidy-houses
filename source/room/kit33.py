"""Made for the Prairie house of 1910 (runs in kit2's namespace, after kit32): straight oak boards and slats, flat caps, copper, lamps and doors of patterned glass. All our own drawing."""
OK3=(.74,.50,.28);OD3=(.64,.42,.235);CP3=(.66,.38,.22);VE3=(.42,.60,.50);BL3=(.05,.045,.04);CR3=(.94,.88,.72);ST3=(.80,.75,.66);GR3=(.24,.42,.20);GO3=(.86,.60,.18);RU3=(.74,.28,.10)
WD3=['#ffffff','#c98f60','#8a5a3c','#4a352a','#e6d2ac'];FB3=['#b9694f','#6f7f4a','#c99a45','#7a4a35','#d8c8a4','#4f5f58','#8a3b3a'];PT3=['#6f7f4a','#b9694f','#e6d2ac','#4a352a','#c99a45','#4f5f58']
def bx3(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.003,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,uvrot=h>max(w,d) if mat=='oak' else False,**k)   # y is the under side
def pbx(m,mat,w,h,d,c,C):   # the leanest box, for lead lines and thin slats: its front, sides, top and foot
    a,b,e=w/2,h/2,d/2;P=[];N=[];U_=[]
    for n,u,v,W,H in(((0,0,1),(1,0,0),(0,1,0),a,b),((0,0,-1),(-1,0,0),(0,1,0),a,b),((1,0,0),(0,0,-1),(0,1,0),e,b),((-1,0,0),(0,0,1),(0,1,0),e,b),((0,1,0),(1,0,0),(0,0,-1),a,e),((0,-1,0),(1,0,0),(0,0,1),a,e)):
        n,u,v=np.array(n,float),np.array(u,float),np.array(v,float);o=np.array(c)+n*(e if abs(n[2]) else a if abs(n[0]) else b)
        for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):P.append(o+u*i*W+v*j*H);N.append(n);U_.append(((j*H if abs(v[1]) else j*H),i*W))
    k=np.arange(0,24,4)[:,None];m.add(mat,np.array(P),np.concatenate([k+[0,1,2],k+[0,2,3]]),np.array(U_),C,np.array(N))
def agl(m,w,h,at,ry=0,rx=0,rz=0,bg='gloss',C=CR3,k=0,lead=.004,sq=1.,both=False):   # patterned glass: a pale sheet, lead lines like tall grass, small colored squares
    o=M();bg and quad(o,bg,w,h,(0,0,0),C);z=.0025;ln=lambda x,y,a,b:pbx(o,'black',a,b,.0035,(x,y,z),BL3);s=min(w*.20,h*.13,.045)*sq;f=-1 if k else 1
    for u in(-.36,.36):ln(u*w,0,lead,h)
    for u,v in((-.14,.62),(0,.80),(.14,.50)):ln(f*u*w,h*(v-1)/2,lead,h*v)
    for v in(-.40,.40):ln(0,v*h,w,lead)
    def q(x,y,a,c):
        pbx(o,'glow' if bg=='glow' else 'gloss',a,a,.004,(x,y,z+.001),c)
        for e in(-1,1):pbx(o,'black',lead,a+lead,.006,(x+e*a/2,y,z+.001),BL3);pbx(o,'black',a+lead,lead,.006,(x,y+e*a/2,z+.001),BL3)
    for u,v,a,c in((-.14,.62,1,GR3),(0,.80,1.15,RU3),(.14,.50,1,GO3)):q(f*u*w,h*(v-.5)-a*s/2,a*s,c);q(f*u*w,h*(v-.5)-a*s*1.75,a*s*.55,(GO3,GR3,GR3)[int(round((u+.14)/.14))])
    [q(x*w*.43,y*h*.45,s*.62,GR3 if y>0 else GO3) for x in(-1,1) for y in(-1,1)];m.merge(o,at,ry=ry,rx=rx,**({'rz':rz} if rz else {}))
    if both:o2=M();m.merge(o,at,ry=ry+pi,rx=rx)
def cap3(m,w,d,x,y,z,C=OK3,t=.028,o=.035):bx3(m,'oak',w+2*o,t,d+2*o,x,y,z,C,r=.005)
def slt(m,x0,x1,n,y0,y1,z,C=OK3,w=.022,t=.014,al=True):   # a row of upright slats
    for x in np.linspace(x0,x1,n):pbx(m,'oak',w if al else t,y1-y0,t if al else w,(x if al else z,(y0+y1)/2,z if al else x),C)
# ---------- seats
def prarm(w=.78,n=1):   # box of slats under wide flat arms
    m=M();W=w*n+.12 if n>1 else w;d=.84;h=.60
    for s in(-1,1):
        x=s*(W/2-.03);[bx3(m,'oak',.055,h if z>0 else .74,.055,x,0,z,OK3) for z in(d/2-.05,-d/2+.05)];slt(m,-d/2+.13,d/2-.13,9,.10,h-.01,x,al=False);[bx3(m,'oak',.030,.05,d-.12,x,y,0,OK3) for y in(.07,h-.06)];bx3(m,'oak',.15,.028,d+.03,s*(W/2-.045),h,0,OK3,r=.005)
    for z in(d/2-.05,-d/2+.05):bx3(m,'oak',W-.08,.10,.028,0,.17,z,OK3)
    bx3(m,'oak',W-.06,.045,.05,0,.74,-d/2+.05,OK3);slt(m,-W/2+.10,W/2-.10,round((W-.2)/.062)+1,.27,.75,-d/2+.05);bx3(m,'oak',W-.1,.02,d-.12,0,.25,0,OD3)
    for i in range(n):x=(i-(n-1)/2)*w;q=w-(.13 if n==1 else .02);cush(m,q,.16,d-.14,(x,.35,.04),'linen',puff=.02);cush(m,q-.02,.40,.15,(x,.62,-d/2+.18),'linen',puff=.025,rx=-.14)
    return m
def prchr(tall=1):   # dining chair, a high screen of slim uprights
    m=M();w,d,h=.44,.44,(1.18 if tall else .88);[bx3(m,'oak',.038,.45,.038,s*(w/2-.02),0,d/2-.02,OK3) for s in(-1,1)];[bx3(m,'oak',.040,h,.040,s*(w/2-.02),0,-d/2+.02,OK3) for s in(-1,1)];[bx3(m,'oak',w-.04,.055,.022,0,.385,z,OK3) for z in(-d/2+.02,d/2-.02)];[bx3(m,'oak',.022,.055,d-.04,s*(w/2-.02),.385,0,OK3) for s in(-1,1)];[bx3(m,'oak',.018,.03,d-.05,s*(w/2-.02),.16,0,OK3) for s in(-1,1)]
    bx3(m,'oak',w-.05,.07,.024,0,h-.09,-d/2+.02,OK3);bx3(m,'oak',w-.05,.03,.022,0,.14,-d/2+.02,OK3);slt(m,-w/2+.075,w/2-.075,8,.16,h-.08,-d/2+.02,w=.016,t=.013);bx3(m,'oak',w+.05,.022,.075,0,h,-d/2+.02,OK3);cush(m,w-.01,.055,d-.03,(0,.465,.012),'linen',puff=.012);[bx3(m,'oak',.026,.026,.05,s*(w/2-.10),h-.15,-d/2+.02,OD3) for s in(-1,1)] if tall else None;return m
def prott():m=M();w=.62;[bx3(m,'oak',.05,.30,.05,a*(w/2-.03),0,b*(w/2-.03),OK3) for a in(-1,1) for b in(-1,1)];[bx3(m,'oak',w-.05,.08,.024,0,.20,b*(w/2-.03),OK3) for b in(-1,1)];[bx3(m,'oak',.024,.08,w-.05,a*(w/2-.03),.20,0,OK3) for a in(-1,1)];bx3(m,'oak',w+.04,.022,w+.04,0,.285,0,OK3);cush(m,w,.13,w,(0,.37,0),'linen',puff=.02);return m
def prwin():m=M();w,d=1.40,.44;[ (bx3(m,'oak',.05,.40,d,s*(w/2-.025),0,0,OK3),bx3(m,'oak',.09,.026,d+.04,s*(w/2-.025),.62,0,OK3),[bx3(m,'oak',.045,.23,.045,s*(w/2-.025),.40,z,OK3) for z in(-d/2+.03,d/2-.03)]) for s in(-1,1)];bx3(m,'oak',w-.06,.035,d,0,.36,0,OK3);bx3(m,'oak',w-.1,.09,.022,0,.27,d/2-.03,OK3);slt(m,-w/2+.12,w/2-.12,18,.06,.28,d/2-.03);bx3(m,'oak',w-.1,.04,.03,0,.035,d/2-.03,OK3);cush(m,w-.10,.10,d-.02,(0,.445,0),'linen',puff=.015);return m
def prdch():
    m=M();[(bx3(m,'oak',.03,.62,.05,s*.27,0,.19,OK3),bx3(m,'oak',.03,.62,.05,s*.27,0,-.17,OK3),bx3(m,'oak',.075,.024,.52,s*.275,.62,0,OK3),slt(m,-.10,.12,4,.20,.62,s*.27,al=False),bx3(m,'oak',.026,.05,.36,s*.27,.16,.01,OK3)) for s in(-1,1)];bx3(m,'oak',.52,.05,.48,0,.40,.01,OK3);cush(m,.49,.06,.46,(0,.48,.01),'leather',puff=.015);o=M();[bx3(o,'oak',.04,.52,.03,s*.21,0,0,OK3) for s in(-1,1)];bx3(o,'oak',.46,.07,.026,0,.45,0,OK3);slt(o,-.15,.15,6,.0,.46,0);m.merge(o,(0,.44,-.19),rx=-.12);return m
# ---------- tables
def prtab(w,d,h,sh=0,low=0,n=0):   # square posts, a flat top that hangs over, a shelf or a row of slats at each end
    m=M();p=.07 if h>.6 else .055;[bx3(m,'oak',p,h-.035,p,a*(w/2-.09),0,b*(d/2-.07),OK3) for a in(-1,1) for b in(-1,1)];bx3(m,'oak',w,.035,d,0,h-.035,0,OK3,r=.006);[bx3(m,'oak',w-.18,.07,.024,0,h-.105,b*(d/2-.07),OK3) for b in(-1,1)];[bx3(m,'oak',.024,.07,d-.14,a*(w/2-.09),h-.105,0,OK3) for a in(-1,1)];[bx3(m,'oak',w-.02,.012,.02,0,h-.052,b*(d/2-.012),OD3) for b in(-1,1)]
    if sh:bx3(m,'oak',w-.10,.024,d-.06,0,sh,0,OK3)
    if n:[(slt(m,-d/2+.13,d/2-.13,n,.09,h-.10,a*(w/2-.09),al=False),bx3(m,'oak',.028,.045,d-.14,a*(w/2-.09),.06,0,OK3)) for a in(-1,1)]
    return m
def prdin():   # long dining table on two slatted piers
    m=M();w,d,h=2.10,1.0,.75;bx3(m,'oak',w,.040,d,0,h-.04,0,OK3,r=.006);bx3(m,'oak',w-.10,.018,d-.10,0,h-.058,0,OD3)
    for s in(-1,1):
        x=s*(w/2-.42);[bx3(m,'oak',.085,h-.10,.085,x,.05,b*.30,OK3) for b in(-1,1)];bx3(m,'oak',.16,.05,.86,x,0,0,OK3,r=.006);bx3(m,'oak',.12,.05,.82,x,h-.108,0,OK3);slt(m,-.22,.22,7,.05,h-.10,x-.025,al=False);slt(m,-.22,.22,7,.05,h-.10,x+.025,al=False)
    bx3(m,'oak',w-.84,.09,.035,0,.19,0,OK3);bx3(m,'oak',w-.84,.022,.13,0,.28,0,OK3);return m
def prend():m=prtab(.56,.56,.58,.20);[bx3(m,'oak',.12,.012,.12,a*(.28-.09),.205,b*(.28-.07),OK3) for a in() for b in()];return m
def prcon():m=prtab(1.22,.38,.80,.18,n=3);[bx3(m,'oak',.44,.075,.018,s*.235,.692,.38/2-.045,OK3) for s in(-1,1)];[bx3(m,'brass',.05,.016,.016,s*.235,.722,.38/2-.030,CP3) for s in(-1,1)];return m
def prdr3(m,w,k,x,y,z,C=OK3,n=2):   # a drawer front with square copper pulls
    bx3(m,'oak',w,k,.018,x,y,z,C,r=.003);[ (bx3(m,'brass',.045,.045,.004,x+q,y+k/2-.0225,z+.011,CP3,r=.001),bx3(m,'brass',.022,.022,.018,x+q,y+k/2-.011,z+.020,CP3,r=.003)) for q in((-w*.28,w*.28) if n>1 else(0,))]
def prnst():m=M();w,d,h=.50,.42,.64;[bx3(m,'oak',.04,h-.03,.04,a*(w/2-.03),0,b*(d/2-.03),OK3) for a in(-1,1) for b in(-1,1)];bx3(m,'oak',w-.05,.20,d-.05,0,h-.24,0,OK3);prdr3(m,w-.12,.15,0,h-.215,d/2-.018,n=1);bx3(m,'oak',w-.04,.02,d-.04,0,.16,0,OK3);cap3(m,w,d,0,h-.03,0,o=.02);[slt(m,-d/2+.10,d/2-.10,4,.17,h-.23,s*(w/2-.03),al=False) for s in(-1,1)];return m
def prdsk():
    m=M();w,d,h=1.50,.72,.76;[(bx3(m,'oak',.42,.58,d-.06,s*(w/2-.23),.10,0,OK3),bx3(m,'oak',.36,.10,d-.12,s*(w/2-.23),0,0,OD3),[prdr3(m,.36,k,s*(w/2-.23),y,d/2-.022,n=1) for y,k in((.13,.24),(.385,.125),(.525,.125))]) for s in(-1,1)];prdr3(m,w-.98,.085,0,h-.155,d/2-.04);bx3(m,'oak',w-.9,.10,d-.1,0,h-.165,0,OK3);cap3(m,w,d,0,h-.035,0,o=.02,t=.035)
    [ (bx3(m,'oak',.30,.22,.20,s*(w/2-.17),h,-d/2+.13,OK3),agl(m,.23,.16,(s*(w/2-.17),h+.115,-d/2+.232),k=s>0),bx3(m,'oak',.35,.02,.25,s*(w/2-.17),h+.22,-d/2+.13,OK3)) for s in(-1,1)];bx3(m,'oak',w-.62,.018,.18,0,h+.13,-d/2+.12,OK3);return m
def prpst():m=M();w=.34;[bx3(m,'oak',.035,.74,.035,a*(w/2-.03),0,b*(w/2-.03),OK3) for a in(-1,1) for b in(-1,1)];cap3(m,w,w,0,.74,0,o=.03,t=.026);[bx3(m,'oak',w-.05,.02,w-.05,0,y,0,OK3) for y in(.14,)];[bx3(m,'oak',w-.06,.05,.018,0,.68,b*(w/2-.03),OK3) for b in(-1,1)];[bx3(m,'oak',.018,.05,w-.06,b*(w/2-.03),.68,0,OK3) for b in(-1,1)];return m
# ---------- cupboards
def prcas(w,h,d,base=.09,o=.045):   # a long low case with a flat cap and bands
    m=M();bx3(m,'oak',w-.06,base,d-.05,0,0,-.01,OD3);bx3(m,'oak',w,h-base-.03,d,0,base,0,OK3);cap3(m,w,d,0,h-.03,0,o=o,t=.03);bx3(m,'oak',w+.03,.018,d+.03,0,h-.075,0,OK3);bx3(m,'oak',w+.03,.022,d+.03,0,base,0,OK3);return m
def prdoor(m,w,h,x,y,z,gl=1,k=0,C=OK3):   # a framed door with patterned glass or a plain panel
    [bx3(m,'oak',.045,h,.022,x+s*(w/2-.0225),y,z,C) for s in(-1,1)];[bx3(m,'oak',w-.09,.05,.020,x,q,z,C) for q in(y,y+h-.05)]
    if gl:agl(m,w-.09,h-.10,(x,y+h/2,z+.002),k=k)
    else:bx3(m,'oak',w-.09,h-.10,.008,x,y+.05,z,tuple(.92*c for c in C));[bx3(m,'oak',.012,h-.10,.014,x+q*(w/2-.10),y+.05,z,OD3) for q in(-1,1)]
    bx3(m,'brass',.020,.050,.014,x+(-1 if k else 1)*(w/2-.0225),y+h*.52,z+.016,CP3,r=.002)
def prbks(h=1.55,w=1.16):
    m=prcas(w,h,.34);n=3;W=(w-.06)/n
    [prdoor(m,W-.01,h-.24,(i-(n-1)/2)*W,.125,.34/2+.008,1,i%2) for i in range(n)];return m
def prlbk():   # low open bookcase, end piers with caps
    m=M();w,h,d=1.50,.86,.32;[(bx3(m,'oak',.10,h,d+.03,s*(w/2-.05),0,0,OK3),cap3(m,.10,d+.03,s*(w/2-.05),h,0,o=.02,t=.024)) for s in(-1,1)];bx3(m,'oak',w-.2,h-.06,.015,0,.05,-d/2+.012,OD3);[bx3(m,'oak',w-.2,.024,d-.02,0,y,0,OK3) for y in(.06,.33,.59,h-.07)];bx3(m,'oak',.022,h-.12,d-.03,0,.06,0,OK3);bx3(m,'oak',w-.2,.05,.02,0,.01,d/2-.02,OK3);return m
def prsid():   # sideboard: glass at both ends, drawers between, a low back shelf
    m=prcas(1.90,.94,.52);z=.268;[prdoor(m,.42,.70,s*.71,.125,z,1,s>0) for s in(-1,1)];[prdr3(m,.90,k,0,y,z) for y,k in((.13,.25),(.39,.25),(.65,.17))];[(bx3(m,'oak',.10,.34,.10,s*.86,.94,-.18,OK3),cap3(m,.10,.10,s*.86,1.28,-.18,o=.025,t=.02)) for s in(-1,1)];bx3(m,'oak',1.70,.024,.20,0,1.18,-.16,OK3);slt(m,-.76,.76,34,.94,1.18,-.24,w=.018);return m
def prdrs():
    m=prcas(1.30,.90,.50);z=.258;[prdr3(m,1.18,k,0,y,z) for y,k in((.13,.23),(.37,.21))];[prdr3(m,.58,.17,s*.30,.59,z,n=1) for s in(-1,1)];[bx3(m,'oak',.05,.72,.05,s*.44,.90,-.20,OK3) for s in(-1,1)];bx3(m,'oak',.94,.05,.05,0,1.55,-.20,OK3);bx3(m,'oak',1.06,.022,.11,0,1.60,-.20,OK3);bx3(m,'oak',.84,.04,.04,0,.95,-.20,OK3);bx3(m,'oak',.84,.60,.012,0,.98,-.215,OD3);quad(m,'mirror',.80,.55,(0,1.27,-.195));return m
def prwdr():m=prcas(1.24,2.02,.60);[prdoor(m,.58,1.44,s*.295,.44,.308,0,s>0) for s in(-1,1)];prdr3(m,1.16,.26,0,.145,.308);[agl(m,.30,.22,(s*.295,1.72,.324),k=s>0) for s in(-1,1)];[bx3(m,'oak',.34,.014,.012,s*.295,y,.322,OD3) for s in(-1,1) for y in(1.60,1.83)];return m
def prmed():m=prcas(1.80,.56,.44);[prdoor(m,.42,.33,s*.66,.125,.228,1,s>0) for s in(-1,1)];bx3(m,'black',.86,.33,.008,0,.125,.218,BL3);bx3(m,'oak',.86,.016,.02,0,.285,.224,OK3);return m
def prchi():   # china cabinet
    m=prcas(1.12,.90,.46,o=.03);[prdoor(m,.52,.60,s*.27,.125,.238,0,s>0) for s in(-1,1)];d=.32;z0=-.07;bx3(m,'oak',1.08,1.0,.014,0,.90,z0-d/2+.01,OD3);[bx3(m,'oak',.03,1.0,d,s*.525,.90,z0,OK3) for s in(-1,1)];[bx3(m,'oak',1.04,.02,d-.03,0,y,z0,OK3) for y in(.92,1.25,1.56)];[ (lambda x,k:([bx3(m,'oak',.04,.96,.02,x+q*.24,.92,z0+d/2,OK3) for q in(-1,1)],[bx3(m,'oak',.44,.04,.02,x,y,z0+d/2,OK3) for y in(.92,1.84)],agl(m,.44,.88,(x,1.40,z0+d/2+.004),bg='clear',C=(.95,.97,.95),k=k)))(s*.265,s>0) for s in(-1,1)];cap3(m,1.08,d,0,1.88,z0,o=.05,t=.032)
    for y in(.94,1.27,1.58):
        for i in range(5):cy(m,'gloss',.055,.012,(-.40+.2*i,y,z0-.02),CR3,n=24) if (i+int(y*10))%2 else L(m,'gloss',[(0,0),(.022,0),(.045,.05),(.042,.05),(.019,.006),(0,.006)],(-.40+.2*i,y,z0-.02),(.45,.55,.32),n=22)
    return m
def prchs():m=prcas(1.16,.50,.48,o=.03);[agl(m,.20,.24,(x,.27,.244),k=k) for x,k in((-.42,0),(.42,1))];[bx3(m,'oak',.022,.32,.014,x,.115,.244,OD3) for x in(-.29,.29)];return m
def prhal():   # hall settle: a bench with a chest below, hooks and a mirror above
    m=M();w,d=1.16,.44;[(bx3(m,'oak',.07,1.86,.07,s*(w/2-.035),0,-d/2+.035,OK3),bx3(m,'oak',.06,.66,.06,s*(w/2-.035),0,d/2-.03,OK3),bx3(m,'oak',.11,.026,d+.02,s*(w/2-.035),.66,0,OK3),slt(m,-.10,.12,5,.46,.66,s*(w/2-.035),al=False)) for s in(-1,1)];bx3(m,'oak',w-.10,.36,d-.05,0,.07,0,OK3);bx3(m,'oak',w-.08,.030,d,0,.43,0,OK3);[bx3(m,'oak',.014,.30,.010,x,.10,d/2-.022,OD3) for x in(-.42,-.36,.36,.42)]
    z=-d/2+.03;slt(m,-w/2+.12,w/2-.12,19,.46,1.00,z);bx3(m,'oak',w-.10,.08,.03,0,1.0,z,OK3);bx3(m,'oak',w-.10,.74,.014,0,1.06,z-.005,OD3);bx3(m,'oak',w-.10,.06,.03,0,1.76,z,OK3);cap3(m,w,.10,0,1.86,-d/2+.05,o=.05);quad(m,'mirror',.56,.56,(0,1.42,z+.008));[bx3(m,'oak',.035,.68,.026,s*.30,1.08,z+.004,OK3) for s in(-1,1)];[(bx3(m,'brass',.034,.034,.006,s*x,y+.02,z+.012,CP3,r=.001),T(m,'brass',[(s*x,y+.03,z+.015),(s*x,y,z+.05),(s*x,y+.05,z+.085)],.006,8,CP3,k=4)) for s in(-1,1) for x,y in((.42,1.55),(.42,1.24))];return m
def prbed(w=1.60):
    m=M();l=2.05
    for z,h in((-l/2-.03,1.16),(l/2+.03,.66)):[(bx3(m,'oak',.09,h,.08,s*(w/2+.02),0,z,OK3),cap3(m,.09,.08,s*(w/2+.02),h,z,o=.02,t=.022)) for s in(-1,1)];bx3(m,'oak',w,.07,.034,0,h-.12,z,OK3);bx3(m,'oak',w,.12,.034,0,.24,z,OK3);slt(m,-w/2+.40,w/2-.40,max(5,round((w-.8)/.055)),.34,h-.10,z);[bx3(m,'oak',.24,h-.44,.018,s*(w/2-.17),.34,z,OK3) for s in(-1,1)]
    [agl(m,.17,.44,(s*(w/2-.17),.80,-l/2-.018),k=s>0) for s in(-1,1)];[bx3(m,'oak',.035,.16,l,s*(w/2+.01),.22,0,OK3) for s in(-1,1)];bx3(m,'oak',w,.02,l,0,.28,0,OD3);cush(m,w-.04,.22,l-.04,(0,.40,0),'cotton',puff=.012);cush(m,w+.05,.05,l*.64,(0,.525,l*.165),'linen',puff=.012);cush(m,w+.06,.055,.26,(0,.535,-l*.17),'cotton',puff=.01);k=2 if w>1.2 else 1;[cush(m,w/k-.10,.13,.42,((i-(k-1)/2)*w/k,.585,-l/2+.27),'cotton',puff=.05,rx=.10) for i in range(k)];return m
# ---------- fire and heat
def prfir():   # wide hearth of long thin bricks under one stone
    m=M();W,H,D=2.16,1.24,.48;w,h=1.00,.70;z0=-D/2;rn=rnd(33);n=round((H-.10)/.052)
    bx3(m,'matte',W-.02,H-.02,.05,0,0,z0+.025,(.30,.18,.13));[bx3(m,'matte',(W-w)/2-.02,H-.12,D-.03,s*(W+w)/4,0,-.0,(.55,.42,.33)) for s in(-1,1)];bx3(m,'matte',w+.04,H-h-.14,D-.03,0,h+.02,0,(.55,.42,.33));bx3(m,'matte',w,h,.012,0,0,z0+.07,(.06,.045,.04))
    for i in range(n):
        y=i*.052+.002;off=(i%2)*.15
        for x in np.arange(-W/2-off,W/2,.30):
            a,b=max(x,-W/2),min(x+.294,W/2)
            segs=[(a,b)] if y+.05>h+.10 or b<=-w/2 or a>=w/2 else [(a,min(b,-w/2)),(max(a,w/2),b)]
            for p,q in segs:
                if q-p>.02:v=.86+.26*rn.rand();bx3(m,'matte',q-p-.004,.045,.024,(p+q)/2,y,D/2-.012,(.64*v,.36*v,.22*v),r=.002,seg=1)
        for s in(-1,1):
            for j in range(2):v=.86+.26*rn.rand();bx3(m,'matte',.024,.045,D/2-.012,s*(W/2-.012),y,z0+D/4+j*D/2+(.0),(.64*v,.36*v,.22*v),r=.002,seg=1)
    bx3(m,'stonef',w+.46,.11,D*.55,0,h,D/2-D*.55/2+.014,ST3,r=.004);bx3(m,'stonef',W+.14,.085,D+.10,0,H-.085,.03,ST3,r=.006);bx3(m,'stonef',W+.04,.035,.42,0,0,D/2+.20,ST3,r=.004)
    [ (bx3(m,'black',.022,.24,.022,s*.27,.035,.06,BL3),bx3(m,'black',.045,.045,.045,s*.27,.27,.06,BL3),bx3(m,'black',.018,.018,.30,s*.27,.10,-.07,BL3)) for s in(-1,1)];[cy(m,'walnut',r,.66,(-.33,y,z),(.62,.45,.32),n=14,rz=-pi/2) for r,y,z in((.048,.17,-.02),(.052,.17,-.13),(.044,.255,-.075))];flames0(m,0,.30,-.07,.50);return m
def prrad():   # radiator in a slatted oak case
    m=M();w,h,d=1.30,.72,.28;[bx3(m,'oak',.07,h,d,s*(w/2-.035),0,0,OK3) for s in(-1,1)];cap3(m,w,d,0,h,0,o=.03);[bx3(m,'oak',w-.14,.05,.024,0,y,d/2-.02,OK3) for y in(.05,h-.07)];slt(m,-w/2+.11,w/2-.11,27,.09,h-.06,d/2-.02,w=.020);bx3(m,'black',w-.14,h-.06,.012,0,.04,-d/2+.012,BL3);[cy(m,'steel',.032,h-.16,(x,.06,-.03),(.58,.56,.52),n=14) for x in np.linspace(-w/2+.14,w/2-.14,15)];return m
# ---------- lamps
def lbx(m,w,h,d,x,y,z,t=.012,bot=1,C=(1,.86,.62)):   # a lit box of patterned glass in a copper frame, y is its under side
    for a,b,ry,W in((0,d/2,0,w),(w/2,0,pi/2,d),(0,-d/2,pi,w),(-w/2,0,-pi/2,d)):agl(m,W-t,h-t,(x+a,y+h/2,z+b),ry=ry,bg='glow',C=C,lead=.0028)
    [bx3(m,'brass',t*1.4,h,t*1.4,x+a*w/2,y,z+b*d/2,CP3,r=.002) for a in(-1,1) for b in(-1,1)];[(bx3(m,'brass',w+t,t,t,x,q,z+b*d/2,CP3,r=.002),bx3(m,'brass',t,t,d+t,x+b*w/2,q,z,CP3,r=.002)) for q in(y,y+h-t) for b in(-1,1)]
    if bot:quad(m,'glow',w,d,(x,y+t/2,z),C,rx=pi/2)
def prpen():m=M();bx3(m,'oak',.16,.03,.16,0,-.03,0,OK3);bx3(m,'brass',.014,.50,.014,0,-.52,0,CP3,r=.002);bx3(m,'brass',.42,.018,.42,0,-.535,0,CP3);bx3(m,'brass',.30,.014,.30,0,-.52,0,CP3);lbx(m,.30,.30,.30,0,-.84,0);[bx3(m,'brass',.022,.05,.022,a*.15,-.885,b*.15,CP3) for a in(-1,1) for b in(-1,1)];return m
def prlin():   # long hanging light over a table
    m=M();[(bx3(m,'oak',.12,.025,.12,s*.42,-.025,0,OK3),bx3(m,'brass',.012,.62,.012,s*.42,-.64,0,CP3,r=.002)) for s in(-1,1)];bx3(m,'oak',1.44,.030,.40,0,-.66,0,OK3);bx3(m,'oak',1.30,.018,.32,0,-.678,0,OD3);lbx(m,.72,.17,.24,0,-.85,0);[(lbx(m,.20,.24,.20,s*.56,-.92,0),bx3(m,'brass',.23,.014,.23,s*.56,-.93,0,CP3)) for s in(-1,1)];return m
def prsky():   # flat panel of glass against the ceiling
    m=M();w=.92;[(bx3(m,'oak',w+.10,.055,.05,0,-.055,s*w/2,OK3),bx3(m,'oak',.05,.055,w,s*w/2,-.055,0,OK3)) for s in(-1,1)];bx3(m,'oak',w,.008,w,0,-.008,0,OD3);quad(m,'glow',w,w,(0,-.034,0),(1,.88,.66),rx=pi/2)
    for i in range(3):
        for j in range(3):o=M();agl(o,w/3-.01,w/3-.01,(0,0,0),bg='glow',C=(1,.88,.66),k=(i+j)%2);m.merge(o,((i-1)*w/3,-.036,(j-1)*w/3),rx=pi/2)
    [(bx3(m,'oak',w,.020,.018,0,-.052,s*w/6,OK3),bx3(m,'oak',.018,.020,w,s*w/6,-.052,0,OK3)) for s in(-1,1)];return m
def prbul():m=M();bx3(m,'oak',.26,.028,.26,0,-.028,0,OK3);lbx(m,.18,.12,.18,0,-.15,0);return m
def prfan():
    m=M();bx3(m,'oak',.15,.05,.15,0,-.05,0,OK3);bx3(m,'brass',.022,.20,.022,0,-.25,0,CP3);bx3(m,'brass',.20,.12,.20,0,-.36,0,CP3,r=.006);[(lambda o:(bx3(o,'oak',.13,.010,.50,0,0,.40,OK3),bx3(o,'brass',.05,.008,.16,0,-.004,.13,CP3),bx3(o,'oak',.012,.004,.50,0,-.004,.40,OD3),m.merge(o,(0,-.31,0),ry=i*2*pi/5)))(M()) for i in range(5)];lbx(m,.20,.12,.20,0,-.50,0);return m
def prsco():m=M();bx3(m,'oak',.13,.34,.022,0,0,.011,OK3);bx3(m,'brass',.05,.03,.10,0,.24,.07,CP3);bx3(m,'brass',.20,.012,.20,0,.262,.12,CP3);lbx(m,.14,.20,.14,0,.055,.12);return m
def rsh(m,w,d,h,y,t=.012,k=.42):   # a lamp shade like a low roof: four sloping faces of glass
    a,b=w/2,d/2;c=a*k;e=b*k
    for (x0,z0),(x1,z1),(u0,v0),(u1,v1) in(((-a,b),(a,b),(-c,e),(c,e)),((a,b),(a,-b),(c,e),(c,-e)),((a,-b),(-a,-b),(c,-e),(-c,-e)),((-a,-b),(-a,b),(-c,-e),(-c,e))):
        P=np.array([(x0,y,z0),(x1,y,z1),(u1,y+h,v1),(u0,y+h,v0)],float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);F=np.array([[0,1,2],[0,2,3]])
        if n[1]<0:F=F[:,::-1];n=-n
        m.add('glow',P,F,np.zeros((4,2)),(1,.84,.56),np.tile(n,(4,1)));m.add('glow',P-n*.002,F[:,::-1],np.zeros((4,2)),(1,.90,.70),np.tile(-n,(4,1)));at=lambda s,q:tuple((P[0]*(1-s)+P[1]*s)*(1-q)+(P[3]*(1-s)+P[2]*s)*q+n*.002)
        for s in(.14,.5,.86):bar7(m,'black',at(s,0),at(s,1),.0022,BL3,n=4)
        for q in(.22,.80):bar7(m,'black',at(0,q),at(1,q),.0022,BL3,n=4)
        for s,q,l,C in((.5,.34,.05,GR3),(.36,.30,.035,GO3),(.64,.30,.035,GO3),(.14,.10,.045,RU3),(.86,.10,.045,RU3),(.5,.88,.035,RU3)):
            g=[at(s-l/2,q-l),at(s+l/2,q-l),at(s+l/2,q+l),at(s-l/2,q+l)];V=np.array(g)+n*.0015;m.add('glow',V,F,np.zeros((4,2)),C,np.tile(n,(4,1)));[bar7(m,'black',tuple(V[i]),tuple(V[(i+1)%4]),.0018,BL3,n=4) for i in range(4)]
    E=[(-a,y,b),(a,y,b),(a,y,-b),(-a,y,-b)];G_=[(-c,y+h,e),(c,y+h,e),(c,y+h,-e),(-c,y+h,-e)];[ (bar7(m,'brass',E[i],E[(i+1)%4],t*.55,CP3,n=4),bar7(m,'brass',G_[i],G_[(i+1)%4],t*.45,CP3,n=4),bar7(m,'brass',E[i],G_[i],t*.45,CP3,n=4)) for i in range(4)];bx3(m,'brass',2*c+.02,.012,2*e+.02,0,y+h,0,CP3)
def prtbl():m=M();bx3(m,'oak',.22,.022,.16,0,0,0,OK3);bx3(m,'oak',.16,.018,.11,0,.022,0,OK3);[bx3(m,'oak',.026,.30,.026,s*.05,.04,0,OK3) for s in(-1,1)];slt(m,-.018,.018,2,.04,.34,0,w=.010);bx3(m,'oak',.17,.018,.05,0,.33,0,OK3);S(m,'glow',.030,(0,.375,0),(1,.9,.7),n=10);rsh(m,.50,.34,.13,.36);return m
def prtb2():m=M();bx3(m,'brass',.15,.018,.15,0,0,0,CP3);bx3(m,'brass',.10,.014,.10,0,.018,0,CP3);bx3(m,'brass',.18,.012,.18,0,.31,0,CP3);bx3(m,'brass',.024,.04,.024,0,.030,0,CP3);lbx(m,.13,.24,.13,0,.07,0);return m
def prflo():m=M();bx3(m,'oak',.32,.03,.32,0,0,0,OK3);bx3(m,'oak',.22,.026,.22,0,.03,0,OK3);[bx3(m,'oak',.026,1.32,.026,a*.035,.05,b*.035,OK3) for a in(-1,1) for b in(-1,1)];[bx3(m,'oak',.12,.018,.12,0,y,0,OK3) for y in(.44,.90,1.36)];S(m,'glow',.036,(0,1.42,0),(1,.9,.7),n=10);rsh(m,.52,.52,.17,1.40);return m
# ---------- on the wall
def prpan():m=M();w,h=.52,1.10;[(bx3(m,'oak',.045,h,.03,s*(w/2-.022),0,.015,OK3)) for s in(-1,1)];[bx3(m,'oak',w,.05,.032,0,y,.016,OK3) for y in(0,h-.05)];agl(m,w-.09,h-.10,(0,h/2,.016));[bx3(m,'black',.012,.05,.008,s*.16,h,.01,BL3) for s in(-1,1)];return m
def prmir():m=M();w,h=1.10,.76;[bx3(m,'oak',.07,h,.03,s*(w/2-.035),0,.015,OK3) for s in(-1,1)];[bx3(m,'oak',w,.07,.032,0,y,.016,OK3) for y in(0,h-.07)];bx3(m,'oak',w+.08,.022,.055,0,h,.027,OK3);quad(m,'mirror',w-.42,h-.14,(0,h/2,.018));[(agl(m,.11,h-.14,(s*(w/2-.145),h/2,.018),k=s>0,bg='gloss'),bx3(m,'oak',.022,h-.12,.026,s*(w/2-.215),.06,.014,OK3)) for s in(-1,1)];return m
def clkf(m,r,x,y,z):   # square copper clock face with bars for hours
    bx3(m,'brass',2*r,2*r,.006,x,y-r,z,CP3,r=.001);bx3(m,'paper',2*r-.02,2*r-.02,.004,x,y-r+.01,z+.003,CR3,r=.001)
    for i in range(12):a=i*pi/6;q=.80*r/max(abs(np.sin(a)),abs(np.cos(a)))*.95;BW(m,'plas',.008 if i%3 else .012,.022 if i%3 else .030,.002,(x+q*np.sin(a),y+q*np.cos(a),z+.006),BL3,r=.0005,rz=-a)
    for l,w,a in((r*.45,.011,-1.05),(r*.70,.007,.95)):o=M();BW(o,'plas',w,l,.002,(0,l/2-.01,0),BL3,r=.0005);m.merge(o,(x,y,z+.008),rz=-a)
def prclk():m=M();[bx3(m,'oak',.03,.78,.06,s*.15,0,.03,OK3) for s in(-1,1)];bx3(m,'oak',.30,.74,.02,0,.02,.012,OK3);cap3(m,.33,.08,0,.78,.045,o=.03,t=.022);clkf(m,.115,0,.60,.024);slt(m,-.09,.09,5,.06,.40,.045,w=.012);bx3(m,'brass',.05,.05,.006,0,.17,.032,CP3);bx3(m,'brass',.006,.26,.004,0,.20,.032,CP3);bx3(m,'oak',.30,.03,.05,0,.03,.03,OK3);return m
def prhok():m=M();bx3(m,'oak',.86,.12,.020,0,0,.010,OK3);bx3(m,'oak',.94,.020,.13,0,.12,.065,OK3);[(bx3(m,'brass',.036,.036,.005,x,.045,.022,CP3,r=.001),T(m,'brass',[(x,.05,.024),(x,.02,.06),(x,.07,.095)],.006,8,CP3,k=4)) for x in np.linspace(-.34,.34,5)];return m
def prshl():m=M();[(bx3(m,'oak',.022,.40,.20,s*.44,0,.10,OK3)) for s in(-1,1)];[bx3(m,'oak',.86,.020,.19,0,y,.095,OK3) for y in(.03,.24)];cap3(m,.90,.20,0,.40,.10,o=.0,t=.02);bx3(m,'oak',1.0,.022,.24,0,.40,.12,OK3);[slt(m,s*.40-.05,s*.40+.05,4,.05,.40,.012) for s in(-1,1)];return m
# ---------- small things
def prman():m=M();bx3(m,'oak',.40,.022,.15,0,0,0,OK3);bx3(m,'oak',.24,.22,.10,0,.022,0,OK3);bx3(m,'oak',.44,.018,.17,0,.242,0,OK3);[(slt(m,s*.16-.018,s*.16+.018,3,.022,.242,0,w=.010),) for s in(-1,1)];clkf(m,.082,0,.132,.052);return m
def prvas():   # tall narrow copper vase with dry grass
    m=M();bx3(m,'brass',.11,.012,.11,0,0,0,CP3);[bx3(m,'brass',.010,.62,.010,a*.040,.01,b*.040,CP3) for a in(-1,1) for b in(-1,1)];bx3(m,'brass',.052,.56,.052,0,.05,0,VE3,r=.004);bx3(m,'brass',.10,.012,.10,0,.62,0,CP3);R=rnd(5)
    for i in range(11):a=i*2.4;l=.34+.22*R.rand();s=.05+.10*R.rand();e=(s*np.cos(a),.62+l,s*np.sin(a));T(m,'leafm',[(0,.58,0),(e[0]*.35,.62+l*.55,e[2]*.35),e],.0022,5,(.66,.52,.26),k=3);o=M();L(o,'linen',[(0,0),(.009,.02),(.011,.06),(.005,.12),(0,.14)],(0,0,0),(.80,.62,.32),n=8);m.merge(o,e,rx=.25*np.sin(a),rz=-.25*np.cos(a))
    return m
def prurn():   # round copper urn with a square pattern
    m=M();L(m,'brass',[(0,0),(.085,0),(.085,.012),(.070,.02),(.10,.05),(.155,.12),(.17,.18),(.155,.24),(.11,.275),(.105,.30),(.118,.31),(.112,.312),(.095,.295),(0,.28)],(0,0,0),CP3,n=44,fl=False);[(lambda a:[BW(m,'brass',.035*q,.035*q,.004,((.166+.003*j)*np.sin(a),.18,(.166+.003*j)*np.cos(a)),c,r=.001,ry=a) for j,(q,c) in enumerate(((1.3,VE3),(.8,CP3)))])(i*pi/4) for i in range(8)];return m
def prcdl():m=M();[(bx3(m,'oak',.08,.016,.08,x,0,0,OK3),bx3(m,'oak',.024,h,.024,x,.016,0,OK3),bx3(m,'brass',.07,.008,.07,x,h+.016,0,CP3),cy(m,'gloss',.013,.16,(x,h+.024,0),CR3,n=14),limb(m,'glow',[(x,h+.19,0),(x+.002,h+.21,0),(x,h+.24,0)],[.006,.009,.001],None,(1,.72,.28),k=3,n=8,sq=2)) for x,h in((-.07,.16),(.07,.24))];return m
def prblk():   # plain maple building blocks, stacked into a small house
    m=M();C=(.95,.80,.58);c2=[(.95,.80,.58),(.86,.66,.42),(.72,.28,.18),(.28,.42,.24),(.90,.68,.28)];u=.05
    for x,y,z,a,b,c,k in((0,0,0,6,1,3,0),(-2,1,0,1,2,1,1),(2,1,0,1,2,1,1),(0,1,-.5,2,1,2,2),(0,2,-.5,1,1,1,4),(0,3,0,7,.5,3,0),(0,3.5,0,3,1,1,1),(0,4.5,0,4.6,.5,2,3),(4.6,0,1.2,1,1,1,2),(4.4,0,-1.2,1,2,1,4),(-4.6,0,.8,2,.5,1,3),(-4.5,.5,.8,1,1,1,0)):bx3(m,'oak' if k<2 else 'enamel',a*u-.001,b*u-.0008,c*u-.001,x*u,y*u,z*u,c2[k],r=.0025)
    return m
# ---------- kitchen and bath
def prbase(dr=0):
    m=M();w,d,h=.76,.61,.90;bx3(m,'oak',w-.02,.09,d-.08,0,0,-.03,OD3);bx3(m,'oak',w,h-.13,d-.03,0,.09,-.015,OK3);bx3(m,'stonef',w+.004,.04,d+.02,0,h-.04,.005,ST3,r=.004);z=d/2-.022
    if dr:[prdr3(m,w-.05,k,0,y,z) for y,k in((.11,.27),(.39,.25),(.65,.17))]
    else:[prdoor(m,w/2-.03,.52,s*(w/4-.005),.11,z,0,s>0) for s in(-1,1)];prdr3(m,w-.05,.17,0,.65,z)
    return m
def prupr():m=M();w,h,d=.80,.80,.34;bx3(m,'oak',w,h,d-.02,0,0,d/2-.01,OK3);[prdoor(m,w/2-.012,h-.06,s*w/4,.03,d-.012,1,s>0) for s in(-1,1)];bx3(m,'oak',w+.05,.028,d+.04,0,h,d/2+.01,OK3);return m
def prsin():
    m=M();w,d,h=1.10,.62,.90;bx3(m,'oak',w-.02,.09,d-.08,0,0,-.03,OD3);bx3(m,'oak',w,.54,d-.03,0,.09,-.015,OK3);[prdoor(m,w/2-.03,.50,s*(w/4-.005),.11,d/2-.022,0,s>0) for s in(-1,1)];o=.022
    for q,(a,b,c,e) in enumerate(((w,.27,.026,(0,d/2+.012)),(w,.27,.026,(0,-d/2+.013)),(.12,.27,d,(-w/2+.06,0)),(.12,.27,d,(w/2-.06,0)))):bx3(m,'gloss',a,b,c,e[0],h-.27,e[1],(.95,.94,.90),r=.008)
    bx3(m,'gloss',w-.2,.02,d-.02,0,h-.27,0,(.93,.92,.88));cy(m,'steel',.035,.004,(0,h-.25,0),(.6,.6,.6),n=20);bx3(m,'gloss',w,.24,.022,0,h,-d/2+.011,(.95,.94,.90),r=.008);z=-d/2+.02;y=h+.13;[(cy(m,'brass',.013,.05,(s*.10,y,z),CP3,n=14,rx=pi/2),bx3(m,'brass',.06,.012,.012,s*.10,y-.006,z+.055,CP3)) for s in(-1,1)];T(m,'brass',[(-.10,y,z+.03),(.10,y,z+.03)],.010,10,CP3);T(m,'brass',[(0,y,z+.03),(0,y+.10,z+.06),(0,y+.10,z+.18),(0,y+.03,z+.20)],.010,10,CP3,k=5);return m
def privt():m=prtab(1.40,.76,.90,.22);bx3(m,'stonef',1.44,.030,.80,0,.90,0,ST3,r=.004);[bx3(m,'oak',.50,.12,.70,s*.34,.755,0,OK3) for s in(-1,1)];[prdr3(m,.46,.10,s*.34,.765,.352,n=1) for s in(-1,1)];return m
def prtub():   # tub built into a tiled box with an oak rim
    m=M();w,d,h=1.72,.80,.56;t=.16;[bx3(m,'gloss',w-.04,h-.05,.03,0,0,s*(d/2-.03),(.52,.58,.40)) for s in(-1,1)];[bx3(m,'gloss',.03,h-.05,d-.06,s*(w/2-.03),0,0,(.52,.58,.40)) for s in(-1,1)]
    n=16;[bx3(m,'gloss',(w-.06)/n-.006,.090,.008,-w/2+.03+(w-.06)*(i+.5)/n,.012+j*.097,d/2-.010,[(.55,.61,.42),(.60,.65,.46),(.49,.56,.38),(.72,.52,.28)][3 if (i+2*j)%8==4 and j==3 else (i*7+j*5)%3],r=.003,seg=1) for i in range(n) for j in range(5)];[(bx3(m,'oak',w,.035,.11,0,h-.05,s*(d/2-.055),OK3),bx3(m,'oak',.14,.035,d-.2,s*(w/2-.07),h-.05,0,OK3)) for s in(-1,1)]
    a=np.linspace(0,2*pi,41)[:-1];rl=lambda p,q,y:np.stack([p*np.sign(np.cos(a))*abs(np.cos(a))**.5,0*a+y,q*np.sign(np.sin(a))*abs(np.sin(a))**.5],1);R=[rl(w/2-.135,d/2-.10,h-.012),rl(w/2-.155,d/2-.12,h-.012),rl(w/2-.18,d/2-.14,h-.10),rl(w/2-.24,d/2-.17,.14),rl(w/2-.34,d/2-.24,.10),rl(.01,.01,.095)];V=np.concatenate(R);k=len(a);F=[]
    for j in range(len(R)-1):
        for i in range(k):p,q=j*k+i,j*k+(i+1)%k;F+=[[p,q,q+k],[p,q+k,p+k]]
    F=np.array(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);c=V[F].mean(1);inw=np.stack([-c[:,0],0*c[:,0]+.6,-c[:,2]],1);F=np.where(((e*inw).sum(1)<0)[:,None],F[:,::-1],F);m.add('gloss',V,F,V[:,[0,2]],(.96,.95,.92),smooth(V,F));z=0;[(cy(m,'brass',.014,.06,(w/2-.06,h-.015,s*.10),CP3,n=12),bx3(m,'brass',.05,.012,.012,w/2-.06,h+.045,s*.10,CP3)) for s in(-1,1)];T(m,'brass',[(w/2-.06,h-.01,0),(w/2-.06,h+.10,0),(w/2-.16,h+.12,0),(w/2-.20,h+.07,0)],.011,10,CP3,k=5);return m
def prwst():m=prcas(.92,.80,.50,o=.02);[prdoor(m,.40,.52,s*.21,.125,.258,0,s>0) for s in(-1,1)];bx3(m,'stonef',.98,.03,.55,0,.80,0,ST3,r=.004);L(m,'gloss',[(.215,.001),(.225,.012),(.205,.012),(.17,.006),(.02,.003),(0,.003)],(0,.828,.02),(.97,.96,.93),n=44,fl=False);bx3(m,'stonef',.98,.12,.02,0,.83,-.265,ST3);[(cy(m,'brass',.012,.04,(s*.10,.83,-.20),CP3,n=12),bx3(m,'brass',.045,.010,.012,s*.10,.87,-.20,CP3)) for s in(-1,1)];T(m,'brass',[(0,.83,-.21),(0,.95,-.21),(0,.96,-.12),(0,.91,-.09)],.010,10,CP3,k=5);return m
def prmdc():m=M();w,h=.62,.78;bx3(m,'oak',w,h,.12,0,0,.06,OK3);bx3(m,'oak',w+.08,.022,.17,0,h,.085,OK3);quad(m,'mirror',.34,h-.12,(0,h/2,.1235));[agl(m,.10,h-.12,(s*.235,h/2,.1235),k=s>0) for s in(-1,1)];[bx3(m,'oak',.02,h-.06,.014,s*.178,.03,.124,OK3) for s in(-1,1)];return m
# ---------- garden
def prplt():   # wide shallow planter on a square foot
    m=M();bx3(m,'stonef',.40,.08,.40,0,0,0,ST3);bx3(m,'stonef',.26,.12,.26,0,.08,0,ST3);L(m,'stonef',[(0,.18),(.14,.18),(.36,.30),(.46,.40),(.47,.48),(.43,.485),(.40,.44),(0,.43)],(0,0,0),ST3,n=48,fl=False);cy(m,'matte',.405,.02,(0,.425,0),(.10,.07,.05),n=40);R=rnd(8)
    for i in range(46):a=i*2.4;r=.38*np.sqrt((i+.5)/46);leaf(m,(r*np.cos(a),.44,r*np.sin(a)),a+R.uniform(-.4,.4),1.25-.9*r/.38+R.uniform(-.1,.1),.22+.12*R.rand(),.035,G[i%4],droop=.9,sh='lance')
    for i in range(16):a=i*2.4+.5;r=.32*np.sqrt((i+.5)/16);y=.60+.10*R.rand();T(m,'leafm',[(r*np.cos(a),.44,r*np.sin(a)),(r*1.1*np.cos(a),y,r*1.1*np.sin(a))],.003,5,G[1]);[S(m,'petal',.022,(r*1.1*np.cos(a)+.02*np.cos(q),y+.01,r*1.1*np.sin(a)+.02*np.sin(q)),(.82,.30,.16) if i%2 else (.95,.68,.24),sy=.7,n=7) for q in(0,2.1,4.2)]
    return m
def prgbn():m=M();w=1.50;[(bx3(m,'stonef',.30,.40,.44,s*(w/2-.15),0,0,ST3),bx3(m,'stonef',.34,.05,.48,s*(w/2-.15),.40,0,ST3)) for s in(-1,1)];[bx3(m,'oak',w-.62,.035,.095,0,.39,-.165+.11*i,OK3) for i in range(4)];return m
def prlan():m=M();bx3(m,'stonef',.36,.10,.36,0,0,0,ST3);bx3(m,'stonef',.24,.62,.24,0,.10,0,ST3);bx3(m,'stonef',.32,.05,.32,0,.72,0,ST3);lbx(m,.20,.26,.20,0,.77,0,bot=0);bx3(m,'brass',.36,.022,.36,0,1.03,0,CP3);bx3(m,'brass',.24,.020,.24,0,1.052,0,CP3);return m
def prfnt():   # square pool with a low round bowl
    m=M();w=1.70;[(bx3(m,'stonef',w,.34,.18,0,0,s*(w/2-.09),ST3),bx3(m,'stonef',.18,.34,w-.36,s*(w/2-.09),0,0,ST3),bx3(m,'stonef',w+.06,.05,.24,0,.34,s*(w/2-.09),ST3),bx3(m,'stonef',.24,.05,w-.42,s*(w/2-.09),.34,0,ST3)) for s in(-1,1)];bx3(m,'gloss',w-.36,.02,w-.36,0,.24,0,(.16,.34,.36));bx3(m,'stonef',.30,.52,.30,0,.02,0,ST3);L(m,'stonef',[(0,.52),(.16,.52),(.42,.62),(.46,.68),(.42,.685),(.38,.655),(0,.65)],(0,0,0),ST3,n=48,fl=False);cy(m,'gloss',.40,.008,(0,.664,0),(.24,.44,.46),n=44);[bx3(m,'stonef',.30,.12,.30,a*(w/2-.09),.39,b*(w/2-.09),ST3) for a in(-1,1) for b in(-1,1)];return m
# ---------- the list
KM33={};DN='Prairie'
add12(DN,'Seating',[('pr_arm','Slatted armchair with wide arms','easy chair oak cushion',prarm,FB3),('pr_set','Long slatted sofa','settle couch oak wide arms three seat',lambda:prarm(.66,3),FB3),('pr_lov','Two-seat slatted sofa','loveseat settle couch oak',lambda:prarm(.70,2),FB3),('pr_chr','Tall slat-back dining chair','high back oak',prchr,FB3),('pr_ch2','Low slat-back chair','dining kitchen oak',lambda:prchr(0),FB3),('pr_ott','Square oak ottoman','footstool cushion',prott,FB3),('pr_win','Window seat with slats','bench cushion hall',prwin,FB3),('pr_dch','Oak desk chair with arms','office study leather',prdch)])
add12(DN,'Tables',[('pr_din','Long dining table on slatted piers','oak trestle eight',prdin,WD3),('pr_cof','Low oak table with a shelf','coffee table',lambda:prtab(1.24,.64,.40,.14),WD3),('pr_lib','Library table','desk oak slats sofa table',lambda:prtab(1.50,.72,.74,.14,n=7),WD3),('pr_end','Square side table','end table oak shelf',prend,WD3),('pr_con','Narrow hall table with drawers','console entry oak',prcon,WD3),('pr_nst','Slatted nightstand','bedside drawer oak',prnst,WD3),('pr_dsk','Desk with glass-door cubbies','office study writing oak drawers',prdsk,WD3),('pr_pst','Tall plant stand','pedestal oak square',prpst,WD3)])
add12(DN,'Storage',[('pr_bks','Bookcase with patterned-glass doors','library cabinet oak art glass',prbks,WD3),('pr_lbk','Low open bookcase','shelves oak wide',prlbk,WD3),('pr_sid','Sideboard with glass doors','buffet dining oak drawers',prsid,WD3),('pr_drs','Dresser with a wide mirror','chest drawers bedroom oak',prdrs,WD3),('pr_wdr','Oak wardrobe','armoire closet doors drawer',prwdr,WD3),('pr_med','Low cabinet for a TV','media console television oak glass doors',prmed,WD3),('pr_chi','China cabinet with leaded doors','hutch dishes display dining',prchi,WD3),('pr_chs','Blanket chest with glass panels','trunk storage bench oak',prchs,WD3),('pr_hal','Hall settle with mirror and hooks','entry bench coat rack chest',prhal,WD3)])
add12(DN,'Beds',[('pr_bed','Wide oak bed with glass panels','queen slats headboard',prbed,FB3),('pr_bd2','Single oak bed with slats','twin kids headboard',lambda:prbed(1.02),FB3)])
add12(DN,'Heating and cooling',[('pr_fir','Wide hearth of thin bricks','fireplace mantel stone lintel logs fire',prfir),('pr_rad','Radiator in a slatted case','heater oak cover',prrad,WD3)])
add12(DN,'Lamps',[('pr_pen','Hanging lantern of patterned glass','pendant ceiling light copper square',prpen),('pr_lin','Long light for over a table','pendant dining ceiling light oak glass',prlin),('pr_sky','Glass ceiling panel, lit from behind','ceiling light flush square oak grid',prsky),('pr_bul','Small square ceiling light','flush hall closet bathroom glass',prbul),('pr_fan','Five-blade oak fan with a light','ceiling fan',prfan)],'c')
add12(DN,'Lamps',[('pr_sco','Square glass wall light','sconce copper oak',prsco)],'w')
add12(DN,'Lamps',[('pr_tbl','Table lamp with a roof-shaped shade','art glass desk lamp oak',prtbl),('pr_tb2','Small box lamp of glass','table lamp copper lantern',prtb2),('pr_flo','Standing lamp with a roof-shaped shade','floor lamp art glass oak',prflo)])
add12(DN,'Wall art',[('pr_pan','Panel of patterned glass','art glass window hanging frame leaded',prpan),('pr_mir','Wide mirror with glass borders','looking glass oak mantel',prmir),('pr_clk','Long wall clock','time oak copper pendulum',prclk),('pr_hok','Coat shelf with copper hooks','rack hall entry oak',prhok,WD3),('pr_shl','Two-level wall shelf','bookshelf oak slats',prshl,WD3)],'w')
add12(DN,'Kitchen',[('pr_sin','Deep apron sink in an oak base','kitchen basin farmhouse faucet copper',prsin),('pr_bs1','Oak base cabinet with doors','lower counter stone',prbase),('pr_bs2','Oak base cabinet with drawers','lower counter stone',lambda:prbase(1)),('pr_isl','Oak work table with a stone top','island kitchen',privt)])
add12(DN,'Kitchen',[('pr_upr','Wall cabinet with glass doors','upper dishes oak',prupr)],'w')
add12(DN,'Bathroom',[('pr_tub','Tub in a green tile box','bath bathtub built in oak rim',prtub),('pr_wst','Oak washstand with a basin','sink vanity bathroom',prwst)])
add12(DN,'Bathroom',[('pr_mdc','Medicine cabinet with glass borders','mirror bathroom wall',prmdc)],'w')
add12(DN,'Little things',[('pr_man','Oak mantel clock','time copper face',prman),('pr_vas','Tall copper vase with dry grass','weed vase flowers',prvas),('pr_urn','Round copper urn','vase pot hammered',prurn),('pr_cdl','Square candlesticks','pair candles oak copper',prcdl),('pr_blk','Maple building blocks','toy wooden blocks kids kindergarten',prblk)])
add12(DN,'Garden',[('pr_plt','Wide stone planter with flowers','urn bowl terrace plants',prplt),('pr_gbn','Stone and oak bench','garden seat terrace',prgbn),('pr_fnt','Square pool with a stone bowl','fountain water garden pond',prfnt)])
add12(DN,'Outdoor lights',[('pr_lan','Stone post with a glass lantern','garden light path terrace',prlan)])
_h=[('linen','arm set lov chr ch2 ott win bed bd2'),('oak','din cof lib end con nst dsk pst bks lbk sid drs wdr med chi chs hal rad hok shl')]
for _m,_l in _h:KM33.update({'pr_'+i:_m for i in _l.split()})
LAMP.update(pr_pen=(0,1.5),pr_lin=(1,2.2),pr_sky=(1,2.0),pr_bul=(0,1.4),pr_fan=(1,1.5),pr_sco=(0,.7),pr_tbl=(1,1.0),pr_tb2=(0,.7),pr_flo=(1,1.4),pr_fir=(0,1.1),pr_lan=(0,1.0))
