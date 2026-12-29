"""Made for the Glasgow house of 1904 (runs in kit2's namespace, after kit29): tall straight backs, tapering posts with flat square caps, little square cut-outs, white enamel with rose glass, beaten metal. All our own drawing."""
OK0=(.20,.135,.095);WH0=(.96,.95,.92);PEW=(.74,.75,.78);RS0=(.86,.50,.60);PL0=(.40,.30,.46);GN0=(.52,.62,.50);IR0=(.06,.058,.06)
FB0=['#8f86a3','#b87c90','#7f8f82','#cfc6b8','#4c4757','#a39a86'];WD0=['#ffffff','#e3bd8f','#5a4438','#2c2826'];EN0=['#f5f2ea','#cfd6cf','#c9bfd0','#4c4757','#2f3432'];ST0=['#efeadf','#c9c4bb','#8f8896','#5f6a66']
from basin import bowl,cut,ring_
def bx0(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,uvrot=h>max(w,d) if mat=='oak' else False,**k)   # y is the under side
def post0(m,mat,x,z,y0,y1,s,C,cap=1,t=.78):   # a square post, a little slimmer at the top, with a flat square cap
    h=y1-y0;P,F,U=box(s,h,s,r=.003,rs=1,seg=9,uvrot=mat=='oak');P=np.array(P);P[:,[0,2]]*=(1-(1-t)*(P[:,1]/h+.5))[:,None];m.add(mat,P+[x,(y0+y1)/2,z],F,U,C)
    if cap:bx0(m,mat,s*1.55,.012,s*1.55,x,y1,z,C,r=.002)
def grid0(m,mat,w,h,x,y,z,nx,ny,b,t,C):   # a pierced panel: bars that leave square holes
    [bx0(m,mat,b,h,t,x-w/2+b/2+(w-b)*i/nx,y,z,C,r=.0015) for i in range(nx+1)];[bx0(m,mat,w,b,t*.96,x,y+(h-b)*j/ny,z,C,r=.0015) for j in range(ny+1)]
def sq0(m,x,y,z,s=.012,g=.020,n=3,k=3,C=PL0,mat='enamel',t=.003):[bx0(m,mat,s,s,t,x+(i-(n-1)/2)*g,y+(j-(k-1)/2)*g-s/2,z,C,r=.0008,seg=1) for i in range(n) for j in range(k)]
def rose0(m,x,y,z,r=.04,C=RS0,K_=PL0,mat='enamel',ln='black',t=.004):   # the folded rose, on something that faces forward
    o=M();cy(o,mat,r,t,(0,0,0),C,n=30)
    for a,b,rr in(((.2,3.5),(-.18,-.30),.62),((2.4,5.6),(.22,-.05),.55),((4.4,7.6),(-.10,.22),.58),((3.4,6.9),(.02,-.12),.24)):T(o,ln,[(r*b[0]+rr*r*np.cos(q),t,-(r*b[1]+rr*r*np.sin(q))) for q in np.linspace(a[0],a[1],12)],r*.032,5,K_)
    T(o,ln,[(r*np.cos(q),t*.6,r*np.sin(q)) for q in np.linspace(0,2*pi,31)],r*.045,5,K_);m.merge(o,(x,y,z),rx=pi/2)
def stem0(m,x,y0,y1,z,C=GN0,mat='enamel',w=.004,s=0):T(m,mat,[(x+s,y0,z),(x+s*.4,(y0+y1)/2,z),(x,y1,z)],w/2,5,C,k=4)
def leaf0(m,x,y,z,l=.05,w=.018,a=0,C=GN0,mat='enamel'):q=np.linspace(0,1,8);P=[(l*t,w/2*np.sin(t*pi)**.8) for t in q]+[(l*t,-w/2*np.sin(t*pi)**.8) for t in q[::-1][1:-1]];o=M();upr(o,mat,np.array(P),0,.003,C,.0008);m.merge(o,(x,y,z),rz=a)
def pull0(m,x,y,z,s=.03):bx0(m,'steel',s,s,.004,x,y-s/2,z,PEW,r=.001);S(m,'steel',s*.22,(x,y,z+.014),PEW,n=10);cy(m,'steel',s*.10,.012,(x,y,z),PEW,n=8,rx=pi/2)
def lead0(m,w,h,x,y,z,nx,ny,rs=None,C=(.86,.90,.90)):   # a leaded pane with, if wanted, a rose in it
    bx0(m,'clear',w,h,.003,x,y,z,C,r=.0005);[bx0(m,'black',.004,h,.006,x-w/2+w*i/nx,y,z,IR0,r=.001) for i in range(nx+1)];[bx0(m,'black',w,.004,.006,x,y+h*j/ny-.002,z,IR0,r=.001) for j in range(ny+1)]
    if rs:rose0(m,x,y+h*rs[0],z+.002,rs[1]);stem0(m,x,y+.01,y+h*rs[0]-rs[1],z+.004)
def door0(m,mat,w,h,x,y,z,C,t=.018,b=.05):   # a door: a frame round a sunk panel
    [bx0(m,mat,b,h,t,x+s*(w-b)/2,y,z,C,r=.002) for s in(-1,1)];[bx0(m,mat,w-2*b,b,t,x,q,z,C,r=.002) for q in(y,y+h-b)];bx0(m,mat,w-2*b+.004,h-2*b+.004,t*.45,x,y+b-.002,z-t*.2,C,r=.001)
# ---------- seats
def gwhal():   # hall chair: a back as tall as a person, five laths under a pierced square
    m=M();C=OK0;h=.44;w=.46;d=.42;H=1.46
    for s in(-1,1):post0(m,'oak',s*(w/2-.02),-d/2+.02,0,H,.040,C);post0(m,'oak',s*(w/2-.02),d/2-.02,0,h-.02,.040,C,0);bx0(m,'oak',.020,.05,d-.06,s*(w/2-.02),h-.075,0,C);[bx0(m,'oak',.014,.022,d-.06,s*(w/2-.02),y,0,C) for y in(.12,.17)]
    for z in(-d/2+.02,d/2-.02):bx0(m,'oak',w-.06,.05,.022,0,h-.075,z,C)
    cush(m,w-.02,.055,d,(0,h-.004,0),'linen',puff=.014);[bx0(m,'oak',.030,H-.38-h+.02,.012,(i-2)*.076,h+.02,-d/2+.02,C) for i in range(5)];bx0(m,'oak',w-.06,.035,.018,0,h+.02,-d/2+.02,C);grid0(m,'oak',w-.075,.27,0,H-.36,-d/2+.02,5,4,.022,.016,C);bx0(m,'oak',w+.03,.045,.045,0,H-.075,-d/2+.02,C);return m
def gwdin(arm=0):   # dining chair: low square back with one rose panel
    m=M();C=OK0;h=.45;w=.47 if not arm else .56;d=.44;H=.96
    for s in(-1,1):
        post0(m,'oak',s*(w/2-.02),-d/2+.02,0,H,.038,C);post0(m,'oak',s*(w/2-.02),d/2-.02,0,h-.02 if not arm else h+.20,.038,C,0);bx0(m,'oak',.020,.05,d-.06,s*(w/2-.02),h-.075,0,C);bx0(m,'oak',.014,.022,d-.06,s*(w/2-.02),.15,0,C)
        if arm:bx0(m,'oak',.055,.022,d+.02,s*(w/2-.02),h+.20,.0,C,r=.006);[bx0(m,'oak',.012,.18,.022,s*(w/2-.02),h+.02,q*.055,C) for q in(-2,-1,0,1)]
    for z in(-d/2+.02,d/2-.02):bx0(m,'oak',w-.06,.05,.022,0,h-.075,z,C)
    cush(m,w-.02,.055,d,(0,h-.004,0),'linen',puff=.014);bx0(m,'oak',w-.05,.085,.020,0,H-.125,-d/2+.02,C);bx0(m,'oak',w-.05,.028,.016,0,h+.09,-d/2+.02,C);[bx0(m,'oak',.022,H-.12-h-.10,.012,s*q,h+.11,-d/2+.02,C) for s in(-1,1) for q in(.075,.150)];bx0(m,'oak',.11,H-.12-h-.10,.012,0,h+.11,-d/2+.02,C);sq0(m,0,H-.08,-d/2+.032,.014,.024,3,1,WH0);rose0(m,0,h+.30,-d/2+.027,.034);stem0(m,0,h+.13,h+.266,-d/2+.028);return m
def gwarm():return gwdin(1)
def gwsof(w=1.95):   # a boxy sofa in a cage of laths
    m=M();C=OK0;D=.82;X=w/2;h=.40
    for s in(-1,1):
        for z in(-D/2+.03,D/2-.03):post0(m,'oak',s*(X-.03),z,0,.74,.055,C)
        bx0(m,'oak',.045,.035,D-.08,s*(X-.03),.70,0,C);bx0(m,'oak',.040,.05,D-.08,s*(X-.03),.17,0,C);[bx0(m,'oak',.014,.50,.028,s*(X-.03),.21,-D/2+.11+i*(D-.22)/8,C) for i in range(9)];bx0(m,'oak',.10,.022,D+.02,s*(X-.03),.752,0,C,r=.006);[bx0(m,'enamel',.004,.016,.016,s*(X+.026),.60,q,WH0,r=.0008) for q in(-.05,0,.05)]
    for z in(-D/2+.03,D/2-.03):bx0(m,'oak',w-.10,.07,.035,0,.16,z,C)
    bx0(m,'oak',w-.10,.05,.035,0,.70,-D/2+.03,C);n=2;k=(w-.14)/n
    bx0(m,'linen',w-.12,.10,D-.12,0,.21,0,(1,1,1),r=.02)
    for i in range(n):x=(i-(n-1)/2)*k;cush(m,k-.012,.16,D-.20,(x,.385,.05),'linen',puff=.035);o=M();cush(o,k-.02,.42,.16,(0,.21,0),'linen',puff=.04);m.merge(o,(x,.45,-D/2+.16),rx=-.12)
    return m
def gweas():return gwsof(.86) if 0 else gwone()
def gwone():   # easy chair of the same family, with a taller winged back
    m=M();C=OK0;D=.80;w=.78;X=w/2
    for s in(-1,1):post0(m,'oak',s*(X-.025),-D/2+.03,0,1.12,.050,C);post0(m,'oak',s*(X-.025),D/2-.03,0,.60,.050,C);bx0(m,'oak',.09,.022,D-.02,s*(X-.025),.612,.03,C,r=.006);bx0(m,'oak',.035,.045,D-.08,s*(X-.025),.16,0,C);[bx0(m,'oak',.014,.40,.026,s*(X-.025),.205,-D/2+.13+i*.105,C) for i in range(6)];bx0(m,'oak',.030,.40,.20,s*(X-.025),.64,-D/2+.15,C,r=.004);sq0(m,0,0,0,n=0)
    for z in(-D/2+.03,D/2-.03):bx0(m,'oak',w-.10,.06,.03,0,.16,z,C)
    bx0(m,'oak',w-.10,.09,.026,0,1.0,-D/2+.03,C);sq0(m,0,1.045,-D/2+.046,.016,.028,5,1,RS0);bx0(m,'linen',w-.12,.09,D-.12,0,.20,0,r=.02);cush(m,w-.12,.16,D-.16,(0,.365,.05),'linen',puff=.035);o=M();cush(o,w-.13,.60,.15,(0,.30,0),'linen',puff=.04);m.merge(o,(0,.42,-D/2+.15),rx=-.13);return m
def gwset(w=1.35):   # settle with a high back: three panels, the middle one stencilled
    m=M();C=OK0;D=.54;H=1.42;X=w/2
    for s in(-1,1):post0(m,'oak',s*(X-.025),-D/2+.025,0,H,.050,C);post0(m,'oak',s*(X-.025),D/2-.025,0,.66,.050,C);bx0(m,'oak',.022,.42,D-.06,s*(X-.025),.22,0,C);bx0(m,'oak',.07,.022,D,s*(X-.025),.672,0,C,r=.005)
    bx0(m,'oak',w-.06,.028,D-.03,0,.40,0,C);bx0(m,'oak',w-.10,.26,.020,0,.14,D/2-.05,C);bx0(m,'oak',w-.10,H-.50,.018,0,.42,-D/2+.02,C)
    for i in(-1,0,1):x=i*(w-.10)/3;[bx0(m,'oak',.030,H-.55,.020,x+s*(w-.10)/6,.45,-D/2+.035,C) for s in((-1,1) if i==0 else ())];bx0(m,'enamel',(w-.10)/3-.09,.62,.004,x,.68,-D/2+.031,WH0,r=.001) if i==0 else grid0(m,'oak',(w-.10)/3-.11,.20,x,1.08,-D/2+.034,4,3,.018,.012,C)
    for q,yy in((-.075,1.08),(0,1.17),(.075,1.08)):rose0(m,q,yy,-D/2+.036,.040);stem0(m,q,.72,yy-.04,-D/2+.036,s=-q*.4)
    bx0(m,'oak',w-.06,.10,.030,0,H-.12,-D/2+.030,C);bx0(m,'oak',w+.05,.022,.10,0,H-.018,-D/2+.045,C,r=.004);cush(m,w-.13,.07,D-.09,(0,.462,.01),'linen',puff=.014);return m
def gwwin(w=1.7):   # window seat with a book shelf at each end
    m=M();E='enamel';D=.55;X=w/2
    for s in(-1,1):[bx0(m,E,.022,.88,D-.02,s*(X-q),0,0,WH0) for q in(.011,.25)];[bx0(m,E,.22,.020,D-.03,s*(X-.13),y,0,WH0) for y in(.03,.32,.60)];bx0(m,E,.29,.026,D+.02,s*(X-.13),.88,0,WH0,r=.005);bx0(m,E,.22,.86,.012,s*(X-.13),.01,-D/2+.02,WH0);[bx0(m,'card',.030,.19+.03*(i%3),.16,s*(X-.13)+(-3+i)*.031+.01,.342 if s>0 else .62,.04,[(.45,.22,.26),(.30,.38,.34),(.36,.30,.46),(.78,.70,.55),(.22,.24,.32)][i%5],r=.002) for i in range(6)]
    k=w-.50;bx0(m,E,k,.03,D-.02,0,.36,0,WH0);bx0(m,E,k,.34,.020,0,.02,D/2-.04,WH0)
    for i in range(4):x=(i-1.5)*k/4;grid0(m,E,k/4-.03,.27,x,.055,D/2-.024,1,1,.030,.010,WH0);sq0(m,x,.19,D/2-.024,.016,.028)
    cush(m,k-.01,.09,D-.04,(0,.435,0),'linen',puff=.018);[(lambda o:m.merge(o,(s*(k/2-.17),.66,-.05),ry=-s*.75,rx=-.22))((lambda o:(cush(o,.38,.38,.12,(0,0,0),'linen',puff=.05),o)[1])(M())) for s in(-1,1)];return m
def gwsto():
    m=M();C=OK0;w=.42
    for a in(-1,1):
        for b in(-1,1):post0(m,'oak',a*(w/2-.02),b*(w/2-.02),0,.40,.036,C,0,.85)
    for r in(0,pi/2):o=M();[bx0(o,'oak',w-.06,.05,.018,0,.35,s*(w/2-.02),C) for s in(-1,1)];[grid0(o,'oak',w-.076,.10,0,.10,s*(w/2-.02),6,2,.012,.010,C) for s in(-1,1)];m.merge(o,ry=r)
    cush(m,w,.06,w,(0,.425,0),'linen',puff=.014);return m
def gwbch():   # white bedroom chair, a rose cut in its tall back
    m=M();E='enamel';C=(1,1,1);h=.43;w=.40;d=.38;H=1.12
    for s in(-1,1):post0(m,E,s*(w/2-.018),-d/2+.018,0,H,.034,C,1);post0(m,E,s*(w/2-.018),d/2-.018,0,h-.02,.034,C,0);bx0(m,E,.018,.045,d-.05,s*(w/2-.018),h-.07,0,C)
    for z in(-d/2+.018,d/2-.018):bx0(m,E,w-.05,.045,.018,0,h-.07,z,C)
    cush(m,w-.01,.05,d,(0,h-.002,0),'linen',puff=.012);bx0(m,E,.17,H-.10-h-.02,.012,0,h+.04,-d/2+.018,C);[bx0(m,E,.014,H-.10-h-.02,.012,s*.125,h+.04,-d/2+.018,C) for s in(-1,1)];bx0(m,E,w-.04,.07,.018,0,H-.09,-d/2+.018,C);rose0(m,0,H-.21,-d/2+.026,.046);stem0(m,0,h+.10,H-.256,-d/2+.028);[leaf0(m,0,h+.24+.06*(s>0),-d/2+.027,.05,.018,pi/2-s*.7) for s in(-1,1)];return m
# ---------- tables
def leg0(m,x,z,h,s,C,mat='oak'):   # a leg of four slim posts tied by little squares
    for a in(-1,1):
        for b in(-1,1):bx0(m,mat,.022,h,.022,x+a*(s/2-.011),0,z+b*(s/2-.011),C,r=.002)
    for y in(.04,h*.42,h*.42+.10,h-.09):bx0(m,mat,s-.004,.022,s-.004,x,y,z,C,r=.002)
def gwdtb():
    m=M();C=OK0;w,d,h=2.05,.98,.745;bx0(m,'oak',w,.032,d,0,h-.032,0,C,r=.006);bx0(m,'oak',w-.16,.065,d-.16,0,h-.097,0,C)
    for a in(-1,1):
        for b in(-1,1):leg0(m,a*(w/2-.13),b*(d/2-.13),h-.09,.13,C)
        bx0(m,'oak',.05,.035,d-.40,a*(w/2-.13),.10,0,C)
    bx0(m,'oak',w-.26,.035,.05,0,.10,0,C);[sq0(m,x,h-.064,s*(d/2-.079),.014,.024,5,1,WH0) for x in(-.55,0,.55) for s in(1,)];return m
def gwtea():   # round tea table: eight laths standing in a square
    m=M();C=OK0;h=.66;cy(m,'oak',.36,.024,(0,h-.024,0),C,n=56);cy(m,'oak',.24,.018,(0,.24,0),C,n=44)
    for i in range(8):a=i*pi/4+pi/8;o=M();bx0(o,'oak',.060,h-.024,.014,0,0,.235,C);bx0(o,'oak',.075,.018,.030,0,0,.235,C);[bx0(o,'enamel',.014,.014,.003,0,h-.10-.028*j,.2435,WH0,r=.0008) for j in range(3)];m.merge(o,ry=a)
    return m
def gwnst():   # white bedside table with a little cupboard
    m=M();E='enamel';C=(1,1,1);w,d,h=.42,.36,.70
    for a in(-1,1):
        for b in(-1,1):bx0(m,E,.030,h-.02,.030,a*(w/2-.03),0,b*(d/2-.03),C)
    bx0(m,E,w+.02,.022,d+.02,0,h-.022,0,C,r=.006);bx0(m,E,w-.05,.018,d-.05,0,.14,0,C);bx0(m,E,w-.05,.30,d-.05,0,h-.33,0,C);door0(m,E,w-.09,.27,0,h-.315,d/2-.022,C,.014,.035);rose0(m,0,h-.18,d/2-.017,.042);pull0(m,w/2-.075,h-.18,d/2-.012,.018);return m
def gwcon():   # hall table with a shelf and a pierced apron
    m=M();C=OK0;w,d,h=1.15,.36,.80
    for a in(-1,1):
        for b in(-1,1):post0(m,'oak',a*(w/2-.04),b*(d/2-.04),0,h-.03,.045,C,0,.8)
    bx0(m,'oak',w+.04,.028,d+.03,0,h-.028,0,C,r=.005);bx0(m,'oak',w-.10,.09,d-.08,0,h-.118,0,C);bx0(m,'oak',w-.06,.022,d-.06,0,.16,0,C);[pull0(m,s*.24,h-.072,d/2-.036,.026) for s in(-1,1)];bx0(m,'oak',.006,.07,.004,0,h-.108,d/2-.038,(.05,.03,.02),r=.001);[grid0(m,'oak',.20,.13,s*(w/2-.17),h-.25,d/2-.045,4,2,.014,.012,C) for s in(-1,1)];return m
def gwdes():   # tall writing cabinet: a flap with a beaten rose, pigeon holes behind glass
    m=M();C=OK0;w,d,H=.92,.40,1.36
    for s in(-1,1):post0(m,'oak',s*(w/2-.025),d/2-.025,0,H,.048,C);post0(m,'oak',s*(w/2-.025),-d/2+.025,0,H,.048,C);bx0(m,'oak',.018,.74,d-.06,s*(w/2-.025),.56,0,C)
    bx0(m,'oak',w-.05,.74,.016,0,.56,-d/2+.02,C);[bx0(m,'oak',w-.06,.020,d-.05,0,y,0,C) for y in(.56,.72,1.10,1.27)];bx0(m,'oak',w+.10,.024,d+.08,0,H-.05,0,C,r=.005);bx0(m,'oak',w-.10,.12,.018,0,.59,d/2-.03,C);[pull0(m,s*.22,.65,d/2-.020,.030) for s in(-1,1)]
    bx0(m,'oak',w-.10,.34,.020,0,.745,d/2-.032,C);bx0(m,'steel',.22,.26,.004,0,.785,d/2-.019,PEW,r=.001);rose0(m,0,.955,d/2-.015,.055,PEW,(.30,.30,.33),'steel');[stem0(m,s*.03,.80,.90,d/2-.014,PEW,'steel',.006,s*.02) for s in(-1,1)];[sq0(m,s*.27,.915,d/2-.021,.016,.028,3,3,WH0) for s in(-1,1)]
    for s in(-1,1):lead0(m,(w-.12)/2,.14,s*(w-.10)/4,1.125,d/2-.03,4,2)
    [bx0(m,'paper',.10,.11-.02*(i%2),.02,-.33+.11*i,1.125,-.03,(.93,.89,.80),r=.001) for i in range(6)];[bx0(m,'oak',w-.10,.022,.03,0,.18,q*(d/2-.03),C) for q in(-1,1)];[grid0(m,'oak',.030,.34,s*(w/2-.06),.205,d/2-.025,1,8,.006,.010,C) for s in(-1,1)];return m
def gwwri():   # library table with book troughs at the ends
    m=M();C=OK0;w,d,h=1.60,.80,.75;bx0(m,'oak',w,.030,d,0,h-.030,0,C,r=.006);bx0(m,'leather',w-.16,.003,d-.16,0,h-.001,0,(.30,.36,.32),r=.001)
    for s in(-1,1):
        for b in(-1,1):post0(m,'oak',s*(w/2-.05),b*(d/2-.05),0,h-.03,.060,C,0,.85)
        [bx0(m,'oak',.022,.52,.05,s*(w/2-.05),.18,-d/2+.15+i*.10,C) for i in range(6)];bx0(m,'oak',.24,.020,d-.12,s*(w/2-.16),.18,0,C);[bx0(m,'card',.17,.24+.03*(i%3),.034,s*(w/2-.16),.20,-d/2+.12+i*.037,[(.45,.22,.26),(.30,.38,.34),(.36,.30,.46),(.62,.52,.36),(.22,.24,.32)][i%5],r=.002) for i in range(14)]
    bx0(m,'oak',w-.50,.11,d-.14,0,h-.14,0,C);[(bx0(m,'oak',(w-.56)/2,.085,.012,q*(w-.52)/4,h-.128,d/2-.068,C),pull0(m,q*(w-.52)/4,h-.085,d/2-.060,.03)) for q in(-1,1)];return m
def gwkta():   # scrubbed kitchen table
    m=M();w,d,h=1.45,.80,.75;bx0(m,'pine',w,.032,d,0,h-.032,0,(.98,.90,.78),r=.005);bx0(m,'enamel',w-.12,.11,d-.12,0,h-.142,0)
    for a in(-1,1):
        for b in(-1,1):post0(m,'enamel',a*(w/2-.08),b*(d/2-.08),0,h-.03,.062,(1,1,1),0,.8)
    bx0(m,'enamel',.42,.08,.012,0,h-.128,d/2-.056);sq0(m,-.45,h-.088,d/2-.060,.016,.028,3,1);sq0(m,.45,h-.088,d/2-.060,.016,.028,3,1);pull0(m,0,h-.088,d/2-.048,.028);return m
# ---------- storage
def gwcab():   # white cabinet whose two doors open like wings: rose glass inside, a wide curved top
    m=M();E='enamel';C=(1,1,1);w,d,H=.92,.36,1.52;q=np.linspace(-1,1,25);top=[(x*(w/2+.09),H-.03+.055*(1-x*x)) for x in q];bot=[(x*(w/2+.09),H-.055+.050*(1-x*x)) for x in q[::-1]];o=M();upr(o,E,np.array(top+bot),-d/2-.02,d+.06,C,.004);m.merge(o)
    for s in(-1,1):bx0(m,E,.024,H-.05,d,s*(w/2-.012),0,0,C);door0(m,E,w/2-.03,.80,s*(w/4-.002),.62,d/2-.006,C,.018,.055);rose0(m,s*(w/4-.002),1.18,d/2+.004,.070);[stem0(m,s*(w/4-.002)+k*.03,.70,1.11,d/2+.004,s=k*.02) for k in(-1,1)];leaf0(m,s*(w/4),.92,d/2+.004,.075,.026,pi/2-s*.6);sq0(m,s*(w/4),.76,d/2+.004,.018,.030,3,2);pull0(m,s*.045,1.0,d/2+.005,.024)
    bx0(m,E,w-.04,H-.06,.014,0,.01,-d/2+.01,C);[bx0(m,E,w-.04,.020,d-.02,0,y,0,C) for y in(.10,.36,.60,1.44)];bx0(m,E,w-.04,.10,.018,0,0,d/2-.04,C);[bx0(m,'card',.034,.19,.14,-.30+.036*i,.12,0,[(.45,.22,.26),(.30,.38,.34),(.36,.30,.46),(.78,.70,.55)][i%4],r=.002) for i in range(9)];cy(m,'ceramic',.075,.13,(.22,.38,0),(.52,.62,.60),r2=.055,n=28);cy(m,'ceramic',.045,.10,(-.16,.38,.02),(.80,.60,.64),n=22);return m
def gwsid():   # long low sideboard, beaten hinges, a mirror rail behind
    m=M();C=OK0;w,d,h=1.75,.50,.92;bx0(m,'oak',w-.06,h-.20,d-.04,0,.17,0,C)
    for s in(-1,1):
        for b in(-1,1):post0(m,'oak',s*(w/2-.03),b*(d/2-.03),0,h-.03 if b>0 else h+.42,.055,C,b<0,.88)
        door0(m,'oak',.46,.50,s*.585,.21,d/2-.018,C,.018,.06);rose0(m,s*.585,.50,d/2-.012,.048,PEW,(.30,.30,.33),'steel');[bx0(m,'steel',.15,.018,.004,s*(.585+.16),y,d/2-.004,PEW,r=.001) for y in(.27,.64)];pull0(m,s*.40,.46,d/2-.006,.028)
    [(bx0(m,'oak',.60,.15,.018,0,.215+.165*j,d/2-.018,C),[pull0(m,q*.17,.29+.165*j,d/2-.008,.028) for q in(-1,1)]) for j in range(3)];[bx0(m,'oak',.52,.10,.018,s*.585,.735,d/2-.018,C) for s in(-1,1)];[sq0(m,s*.585,.785,d/2-.008,.018,.034,5,1,WH0) for s in(-1,1)];bx0(m,'oak',.60,.10,.018,0,.735,d/2-.018,C);sq0(m,0,.785,d/2-.008,.018,.034,5,1,RS0)
    bx0(m,'oak',w+.06,.030,d+.04,0,h-.03,0,C,r=.006);bx0(m,'oak',w-.10,.05,.022,0,h+.33,-d/2+.03,C);[bx0(m,'oak',.022,.34,.016,-w/2+.12+i*(w-.24)/14,h,-d/2+.03,C) for i in range(15) if abs(i-7)>3];bx0(m,'mirror',.74,.28,.006,0,h+.03,-d/2+.034,r=.001);[bx0(m,'oak',.03,.32,.022,s*.385,h,-d/2+.03,C) for s in(-1,1)];bx0(m,'oak',w-.06,.022,.14,0,h+.385,-d/2+.08,C,r=.004);return m
def gwbkc():   # bookcase with leaded doors above, open below
    m=M();C=OK0;w,d,H=1.10,.36,1.95
    for s in(-1,1):post0(m,'oak',s*(w/2-.025),d/2-.025,0,H,.050,C,1,.8);bx0(m,'oak',.020,H-.05,d-.03,s*(w/2-.020),0,-.01,C)
    bx0(m,'oak',w-.05,H-.08,.014,0,.02,-d/2+.012,C);[bx0(m,'oak',w-.06,.022,d-.04,0,y,0,C) for y in(.08,.42,.76,1.13,1.48,1.82)];bx0(m,'oak',w+.09,.026,d+.06,0,H-.04,0,C,r=.005);bx0(m,'oak',w-.08,.08,.016,0,0,d/2-.04,C)
    P=[(.45,.22,.26),(.30,.38,.34),(.36,.30,.46),(.62,.52,.36),(.22,.24,.32),(.72,.66,.54)];g=np.random.RandomState(5)
    for y,k in((.102,20),(.442,22),(.782,21),(1.152,20),(1.502,19)):
        x=-w/2+.06
        for i in range(k):
            t=.026+.016*g.rand();x+=t+.001
            if x>w/2-.09:break
            bx0(m,'card',t,.20+.07*g.rand(),.18+.03*g.rand(),x-t/2,y,-.02,P[g.randint(6)],r=.002)
    for s in(-1,1):x=s*(w/4-.014);[bx0(m,'oak',.036,1.02,.018,x+q*((w-.10)/4-.018),.79,d/2-.022,C) for q in(-1,1)];[bx0(m,'oak',(w-.10)/2-.03,.036,.018,x,y,d/2-.022,C) for y in(.79,1.774)];lead0(m,(w-.10)/2-.07,.95,x,.825,d/2-.024,3,8,(.84,.05));pull0(m,s*.045,1.28,d/2-.012,.022)
    return m
def gwwar():   # white wardrobe, tall curved top, a plum rose on each door
    m=M();E='enamel';C=(1,1,1);w,d,H=1.25,.58,2.02;q=np.linspace(-1,1,25);o=M();upr(o,E,np.array([(x*(w/2+.06),H-.03+.07*(1-x*x)) for x in q]+[(x*(w/2+.06),H-.06+.065*(1-x*x)) for x in q[::-1]]),-d/2-.01,d+.05,C,.004);m.merge(o);bx0(m,E,w,H-.14,d,0,.08,0,C,r=.006);bx0(m,E,w-.06,.08,d-.06,0,0,0,C);bx0(m,E,w-.10,.05,d-.04,0,H-.06,0,C)
    for s in(-1,1):x=s*w/4;door0(m,E,w/2-.03,H-.50,x,.38,d/2+.010,C,.018,.065);rose0(m,x,1.50,d/2+.018,.075);[stem0(m,x+k*.034,.52,1.43,d/2+.018,s=k*.03) for k in(-1,0,1)];[leaf0(m,x+k*.02,1.0+.1*k,d/2+.018,.09,.030,pi/2-k*.6) for k in(-1,1)];sq0(m,x,.62,d/2+.021,.020,.034,3,3);pull0(m,s*.05,1.05,d/2+.022,.026);bx0(m,E,w/2-.03,.25,.018,x,.10,d/2+.010,C);pull0(m,x,.225,d/2+.020,.032)
    return m
def gwchs():   # white chest of drawers
    m=M();E='enamel';C=(1,1,1);w,d,h=1.02,.48,.94;bx0(m,E,w-.03,h-.12,d-.02,0,.09,0,C)
    for a in(-1,1):
        for b in(-1,1):post0(m,E,a*(w/2-.02),b*(d/2-.02),0,h-.02,.042,C,0,.9)
    bx0(m,E,w+.07,.026,d+.05,0,h-.026,0,C,r=.006)
    for j,(y,k) in enumerate(((.115,.22),(.345,.22),(.575,.19))):bx0(m,E,w-.11,k,.016,0,y,d/2-.006,C,r=.003);[pull0(m,s*.28,y+k/2,d/2+.004,.034) for s in(-1,1)];rose0(m,0,y+k/2,d/2+.003,.040) if j<2 else sq0(m,0,y+k/2,d/2+.004,.018,.030,5,3)
    [(bx0(m,E,(w-.13)/2,.12,.016,s*(w-.11)/4,.775,d/2-.006,C,r=.003),pull0(m,s*(w-.11)/4,.835,d/2+.004,.028)) for s in(-1,1)];return m
def gwvan():   # white dressing table with a tall three-part mirror
    m=M();E='enamel';C=(1,1,1);w,d,h=1.10,.46,.74
    for s in(-1,1):bx0(m,E,.30,h-.12,d-.02,s*(w/2-.17),.09,0,C);[(bx0(m,E,.26,.17,.014,s*(w/2-.17),.11+.19*j,d/2-.006,C,r=.003),pull0(m,s*(w/2-.17),.195+.19*j,d/2+.002,.026)) for j in range(3)];[bx0(m,E,.034,.09,.034,s*(w/2-.17+q*.12),0,b*(d/2-.04),C) for q in(-1,1) for b in(-1,1)]
    bx0(m,E,w+.03,.024,d+.03,0,h-.024,0,C,r=.006);bx0(m,E,w-.64,.09,.016,0,h-.12,d/2-.03,C);sq0(m,0,h-.075,d/2-.020,.016,.028,7,1)
    for s in(-1,0,1):
        o=M();W=.36 if s==0 else .24;H=.82 if s==0 else .62;[post0(o,E,q*(W/2),0,0,H,.024,C,1,.8) for q in(-1,1)];bx0(o,'mirror',W-.02,H-.12,.006,0,.03,.002,r=.001);bx0(o,E,W-.02,H-.02,.010,0,.01,-.006,C);bx0(o,E,W-.02,.07,.014,0,H-.09,.002,C);rose0(o,0,H-.055,.010,.024);m.merge(o,(s*.325,h,-d/2+.05+abs(s)*.045),ry=-s*.42)
    return m
def gwdre():   # kitchen dresser: plate racks over cupboards
    m=M();E='enamel';C=(1,1,1);w,d,h,H=1.45,.46,.90,2.02;bx0(m,E,w-.02,h-.13,d-.02,0,.09,0,C);bx0(m,E,w-.08,.09,d-.08,0,0,0,C);bx0(m,'pine',w+.04,.030,d+.03,0,h-.03,0,(.98,.90,.78),r=.005)
    for i in(-1,0,1):x=i*(w-.06)/3;door0(m,E,(w-.06)/3-.02,.50,x,.11,d/2-.004,C,.016,.05);sq0(m,x,.40,d/2+.002,.018,.030);pull0(m,x+.17,.36,d/2+.008,.022);bx0(m,E,(w-.06)/3-.02,.15,.016,x,.64,d/2-.004,C,r=.003);pull0(m,x,.715,d/2+.006,.026)
    for s in(-1,1):bx0(m,E,.022,H-h,.20,s*(w/2-.02),h,-d/2+.11,C)
    bx0(m,E,w-.04,H-h,.012,0,h,-d/2+.015,C);bx0(m,E,w+.05,.028,.27,0,H-.02,-d/2+.13,C,r=.005);[bx0(m,E,w-.04,.018,.18,0,y,-d/2+.11,C) for y in(1.24,1.58)];g=np.random.RandomState(3)
    for j,y in enumerate((1.258,1.598)):
        for i in range(6):
            x=-w/2+.14+i*(w-.28)/5;r=.105 if j else .115
            if i in((1,4) if j else (2,)):cy(m,'ceramic',.040,.085,(x,y,-d/2+.12),(.80,.60,.64),n=20);T(m,'ceramic',[(x+.038,y+.065,-d/2+.12),(x+.068,y+.055,-d/2+.12),(x+.038,y+.02,-d/2+.12)],.005,6,(.80,.60,.64),k=4);continue
            o=M();L(o,'ceramic',[(0,0),(r*.6,0),(r,.014),(r,.018),(r*.6,.006),(0,.006)],n=36);ring(o,'ceramic',r*.92,.0025,(0,.016,0),PL0,n=36,q=5);sq0(o,0,0,0,n=0);m.merge(o,(x,y+r,-d/2+.045),rx=pi/2-.12)
    return m
def gwblk():
    m=M();C=OK0;w,d,h=1.15,.46,.50;bx0(m,'oak',w-.05,h-.10,d-.05,0,.07,0,C)
    for a in(-1,1):
        for b in(-1,1):post0(m,'oak',a*(w/2-.025),b*(d/2-.025),0,h-.03,.050,C,0,.9)
    bx0(m,'oak',w+.03,.030,d+.03,0,h-.03,0,C,r=.006);[grid0(m,'oak',.25,.30,x,.11,d/2-.018,1,1,.030,.014,C) for x in(-.36,0,.36)];[sq0(m,x,.26,d/2-.022,.022,.040,3,3,WH0 if x else RS0) for x in(-.36,0,.36)];return m
def gwumb():
    m=M();C=OK0;w=.30;h=.62
    for a in(-1,1):
        for b in(-1,1):post0(m,'oak',a*(w/2-.015),b*(w/2-.015),0,h,.030,C)
    for y in(.05,.34,h-.05):
        for r in(0,pi/2):o=M();[bx0(o,'oak',w-.04,.026,.012,0,y,s*(w/2-.015),C) for s in(-1,1)];m.merge(o,ry=r)
    for r in(0,pi/2):o=M();[bx0(o,'oak',.012,h-.12,.008,q*.05,.06,s*(w/2-.015),C) for s in(-1,1) for q in(-1,0,1)];m.merge(o,ry=r)
    bx0(m,'steel',w-.05,.02,w-.05,0,.03,0,PEW,r=.003)
    for x,z,c,t in((-.05,.03,(.16,.17,.22),.05),(.05,-.04,(.36,.22,.30),-.06)):o=M();L(o,'linen',[(0,.05),(.008,.05),(.026,.30),(.030,.60),(.012,.66),(0,.66)],n=14,C=c);cy(o,'oak',.007,.14,(0,.66,0),(.50,.32,.20),n=10);T(o,'oak',[(0,.80,0),(0,.86,0),(.03,.89,0),(.06,.86,0),(.06,.83,0)],.008,8,(.50,.32,.20),k=4);m.merge(o,(x,0,z),rz=t)
    return m
# ---------- beds
def gwbed():   # white bed: a wide curved headboard with roses, a low foot
    m=M();E='enamel';C=(1,1,1);w,l=1.58,2.08;q=np.linspace(-1,1,25)
    o=M();upr(o,E,np.array([(-w/2-.03,.10)]+[(w/2+.03,.10)]+[(x*(w/2+.03),1.12+.12*(1-x*x)) for x in q[::-1]]),-l/2,.035,C,.006);m.merge(o)
    for s in(-1,1):post0(m,E,s*(w/2+.05),-l/2+.018,0,1.28,.058,C);post0(m,E,s*(w/2+.05),l/2-.018,0,.70,.058,C);bx0(m,E,.030,.20,l-.08,s*(w/2+.045),.22,0,C)
    o=M();upr(o,E,np.array([(-w/2-.03,.10),(w/2+.03,.10)]+[(x*(w/2+.03),.56+.06*(1-x*x)) for x in q[::-1]]),l/2-.034,.032,C,.006);m.merge(o)
    for i in(-2,-1,0,1,2):x=i*.17;y=1.06-.018*i*i;rose0(m,x,y,-l/2+.040,.045,RS0 if i%2==0 else (.66,.60,.74));stem0(m,x,.72,y-.045,-l/2+.040)
    [sq0(m,s*.60,.86,-l/2+.040,.020,.034,3,3) for s in(-1,1)];[sq0(m,s*.32,.42,l/2+.002,.020,.034,3,3) for s in(-1,1)];rose0(m,0,.43,l/2+.002,.055)
    BW(m,'linen',w-.02,.26,l-.10,(0,.40,0),r=.05,seg=.08);duv0(m,w,l);return m
def duv0(m,w,l,y=.53,st=True):   # quilt with a turned-back sheet, pillows
    cush(m,w+.05,.075,l*.66,(0,y+.020,l*.145),'cotton',puff=.02);BW(m,'linen',w+.052,.082,.20,(0,y+.022,-l*.20),(.98,.97,.94),r=.03,seg=.08)
    [(lambda o:m.merge(o,(s*w*.245,y+.085,-l/2+.24),rx=-.25))((lambda o:(cush(o,w*.45,.15,.42,(0,0,0),'linen',puff=.05,),o)[1])(M())) for s in(-1,1)]
    if st:
        for s in(-1,0,1):
            o=M();rose0(o,0,0,.0,.060,mat='linen',ln='linen',t=.002);[stem0(o,k*.012,-.34,-.06,.001,mat='linen',w=.008,s=k*.02) for k in(-1,1)];m.merge(o,(s*w*.27,y+.081,l*.10),rx=-pi/2)
def gwbd2():   # dark bed with laths and squares
    m=M();C=OK0;w,l=1.42,2.05
    for s in(-1,1):post0(m,'oak',s*(w/2+.03),-l/2+.03,0,1.32,.060,C);post0(m,'oak',s*(w/2+.03),l/2-.03,0,.80,.060,C);bx0(m,'oak',.028,.20,l-.10,s*(w/2+.03),.22,0,C)
    for z,H in((-l/2+.03,1.20),(l/2-.03,.70)):bx0(m,'oak',w,.075,.028,0,H-.075,z,C);bx0(m,'oak',w,.10,.026,0,.22,z,C);[bx0(m,'oak',.030,H-.38,.014,-w/2+.10+i*(w-.20)/12,.31,z,C) for i in range(13) if abs(i-6)>1];bx0(m,'oak',.30,H-.38,.016,0,.31,z,C);sq0(m,0,H-.24,z+.010,.026,.046,3,3 if H>1 else 2,WH0);bx0(m,'oak',w+.16,.020,.09,0,H,z,C,r=.004)
    BW(m,'linen',w-.02,.26,l-.12,(0,.40,0),r=.05,seg=.08);duv0(m,w-.02,l-.04,st=False);return m
def gwcot():   # child's cot
    m=M();E='enamel';C=(1,1,1);w,l=.66,1.25
    for a in(-1,1):
        for b in(-1,1):post0(m,E,a*(w/2),b*(l/2),0,.92,.036,C)
    for a in(-1,1):[bx0(m,E,.022,.030,l-.04,a*w/2,y,0,C) for y in(.26,.84)];[bx0(m,E,.012,.56,.022,a*w/2,.28,-l/2+.09+i*(l-.18)/11,C) for i in range(12)]
    for b in(-1,1):bx0(m,E,w-.04,.62,.016,0,.26,b*l/2,C);[rose0(m,x,.66+.05*(x==0),b*l/2+.010,.040) for x in(-.13,0,.13)] if b>0 else [ (lambda o:m.merge(o,(x,.66,b*l/2-.010),ry=pi))((lambda o:(rose0(o,0,0,0,.04),o)[1])(M())) for x in(-.13,0,.13)]
    BW(m,'linen',w-.05,.12,l-.05,(0,.36,0),r=.04,seg=.08);cush(m,w-.06,.05,l*.60,(0,.445,l*.16),'cotton',puff=.015);cush(m,w*.6,.08,.24,(0,.46,-l/2+.18),'linen',puff=.03);return m
# ---------- fire
def flames0(m,x,y,z,w=.30):   # tongues of fire that taper and lean, over dark coals
    for i,(u,h,l,q) in enumerate(((-.40,.105,.010,1),(-.23,.165,-.018,-1),(-.06,.215,.016,1),(.11,.180,-.012,-1),(.27,.150,.020,1),(.41,.090,-.010,-1),(-.15,.110,.012,-1),(.19,.120,-.014,1))):
        f=w*1.1;a=x+u*f;b=z+.022*q;r=.30*w/2.9;T_=[(a,y-.01,b),(a-l*.6,y+h*.22,b),(a+l*.5,y+h*.50,b-.004),(a+l*1.5,y+h*.78,b),(a+l*1.1,y+h,b)]
        limb(m,'glow',T_,[r*1.1,r*1.45,r*1.05,r*.50,.002],None,(1,.40+.10*(i%3),.10+.03*(i%2)),k=4,n=8,sq=2);limb(m,'glow',[(p,y+(v-y)*.62,c+.010*q) for p,v,c in T_],[r*.6,r*.85,r*.6,r*.28,.002],None,(1,.78,.32),k=3,n=7,sq=2)
    [S(m,'matte',.040,(x+(i-2.5)*w/6,y,z+.03*((i*5)%3-1)),(.10,.07,.06),sy=.8,n=9) for i in range(6)];[S(m,'glow',.018,(x+(i-1.5)*w/5,y+.015,z+.05),(1,.36,.10),n=8) for i in range(4)]
def gwfir():   # white fireplace: a great plain front, five small squares of colored glass, a wide shelf
    m=M();E='enamel';C=(1,1,1);W,H,D=1.75,1.42,.34;w,h=.62,.66;z=D/2-.02
    [bx0(m,E,(W-w)/2-.12,H-.04,D-.04,s*(W+w+.24)/4,0,-.02,C) for s in(-1,1)];bx0(m,E,w+.25,H-h-.14,D-.04,0,h+.10,-.02,C);[bx0(m,'gloss',.115,h+.10,.03,s*(w/2+.058),0,z-.045,(.36,.36,.42)) for s in(-1,1)];bx0(m,'gloss',w+.23,.10,.03,0,h,z-.045,(.36,.36,.42))
    [bx0(m,'steel',.016,h,.012,s*(w/2+.004),0,z-.026,PEW,r=.002) for s in(-1,1)];bx0(m,'steel',w+.024,.016,.012,0,h,z-.026,PEW,r=.002)
    for i in range(5):bx0(m,'gloss',.050,.050,.006,(i-2)*.11,h+.22,z,[(.80,.48,.58),(.52,.46,.66),(.62,.74,.68),(.52,.46,.66),(.80,.48,.58)][i],r=.002)
    bx0(m,E,W+.14,.040,D+.10,0,H-.04,.03,C,r=.008);bx0(m,E,W+.04,.03,D+.04,0,H-.07,.0,C)
    for s in(-1,1):[sq0(m,s*.66,.95-.30*j,z+.002,.024,.042,3,3) for j in range(2)];bx0(m,E,.05,H-.10,.03,s*(W/2-.025),0,z+.012,C)
    bx0(m,'matte',w+.02,h+.02,.02,0,0,-D/2+.02,(.09,.085,.085));[bx0(m,'matte',.02,h,D-.08,s*(w/2+.005),0,-.02,(.10,.095,.09)) for s in(-1,1)];bx0(m,'matte',w,.02,D-.08,0,h,-.02,(.07,.07,.07));bx0(m,'black',w-.12,.03,.20,0,.10,-.02,IR0);[bx0(m,'black',.012,.13,.012,-w/2+.08+i*(w-.16)/9,.10,.085,IR0,r=.002) for i in range(10)];bx0(m,'black',w-.14,.012,.012,0,.225,.085,IR0,r=.002);[post0(m,'black',s*(w/2-.055),.085,0,.34,.026,IR0) for s in(-1,1)];flames0(m,0,.15,-.01,.34)
    bx0(m,'gloss',W-.10,.022,.42,0,0,D/2+.19,(.36,.36,.42),r=.003);[bx0(m,'gloss',.055,.004,.055,(i-3)*.20,.021,D/2+.33,(.80,.48,.58) if i%2 else (.62,.74,.68),r=.001) for i in range(7)];return m
def gwin():   # dark fireplace with book shelves built into its sides
    m=M();C=OK0;W,H,D=2.05,1.55,.38;w,h=.66,.68;z=D/2-.02
    for s in(-1,1):post0(m,'oak',s*(W/2-.03),z-.01,0,H-.03,.060,C,0,.9);post0(m,'oak',s*(w/2+.17),z-.01,0,H-.03,.060,C,0,.9);x=s*((W/2-.03+w/2+.17)/2);k=(W/2-.03)-(w/2+.17);bx0(m,'oak',k,H-.06,.014,x,.02,-D/2+.02,C);[bx0(m,'oak',k,.020,D-.05,x,y,-.01,C) for y in(.06,.42,.78,1.12)];[bx0(m,'card',.034,.21+.03*(i%3),.17,x-k/2+.055+.0365*i,.44+.36*j,-.04,[(.45,.22,.26),(.30,.38,.34),(.36,.30,.46),(.62,.52,.36),(.22,.24,.32)][(i*3+j)%5],r=.002) for j in range(2) for i in range(9)];bx0(m,'oak',.016,H-.06,D-.05,s*(W/2-.02),.02,-.01,C);bx0(m,'oak',.016,H-.06,D-.05,s*(w/2+.17),.02,-.01,C)
    bx0(m,'gloss',w+.30,h+.20,.03,0,0,z-.05,(.40,.46,.42)) if 0 else [bx0(m,'gloss',.145,h+.20,.03,s*(w/2+.072),0,z-.05,(.40,.47,.43)) for s in(-1,1)]+[bx0(m,'gloss',w+.02,.20,.03,0,h,z-.05,(.40,.47,.43))]
    bx0(m,'oak',w+.30,H-h-.26,.024,0,h+.20,z-.03,C);bx0(m,'steel',.62,.34,.005,0,1.02,z-.014,PEW,r=.002);[rose0(m,q*.17,1.23 if q==0 else 1.20,z-.007,.050,PEW,(.28,.28,.31),'steel') for q in(-1,0,1)];[stem0(m,q*.17,1.04,1.16,z-.007,PEW,'steel',.006) for q in(-1,0,1)]
    bx0(m,'oak',W+.10,.032,D+.10,0,H-.03,.03,C,r=.006);[sq0(m,s*(w/2+.17),1.30,z+.022,.014,.024,1,4,WH0) for s in(-1,1)]
    bx0(m,'matte',w+.02,h+.02,.02,0,0,-D/2+.02,(.09,.085,.085));[bx0(m,'matte',.02,h,D-.08,s*(w/2+.005),0,-.02,(.10,.095,.09)) for s in(-1,1)];bx0(m,'matte',w,.02,D-.08,0,h,-.02,(.07,.07,.07));bx0(m,'black',w-.12,.03,.20,0,.10,-.02,IR0);[bx0(m,'black',.012,.13,.012,-w/2+.08+i*(w-.16)/9,.10,.085,IR0,r=.002) for i in range(10)];bx0(m,'black',w-.14,.012,.012,0,.225,.085,IR0,r=.002);[post0(m,'black',s*(w/2-.055),.085,0,.34,.026,IR0) for s in(-1,1)];flames0(m,0,.15,-.01,.36);bx0(m,'gloss',W-.16,.022,.42,0,0,D/2+.19,(.40,.47,.43),r=.003);return m
def gwran():   # cast range with polished rails
    m=M();K_='black';w,d,h=1.30,.62,.86;bx0(m,K_,w,h-.12,d-.03,0,.08,0,IR0,r=.006);bx0(m,K_,w-.06,.08,d-.10,0,0,0,IR0);bx0(m,K_,w+.04,.035,d+.03,0,h-.04,0,(.09,.088,.09),r=.006)
    for s in(-1,1):bx0(m,K_,.36,.44,.022,s*.42,.24,d/2-.010,(.085,.083,.085),r=.004);[bx0(m,'steel',.10,.014,.006,s*(.42+.12),y,d/2+.004,PEW,r=.001) for y in(.31,.60)];T(m,'steel',[(s*.30,.40,d/2+.03),(s*.30,.50,d/2+.03)],.007,8,PEW);sq0(m,s*.42,.46,d/2+.003,.024,.042,3,3,PEW,'steel')
    bx0(m,'matte',.34,.26,.02,0,.44,d/2-.014,(.04,.035,.035));[bx0(m,K_,.012,.24,.012,-.14+i*.047,.45,d/2+.004,IR0,r=.002) for i in range(7)];[S(m,'glow',.035,(-.12+i*.06,.50,d/2-.02),(1,.42,.12),n=9) for i in range(5)];bx0(m,K_,.34,.13,.022,0,.24,d/2-.008,(.085,.083,.085));T(m,'steel',[(-w/2+.05,h-.10,d/2+.055),(w/2-.05,h-.10,d/2+.055)],.010,10,PEW);[T(m,'steel',[(s*(w/2-.08),h-.10,d/2-.01),(s*(w/2-.08),h-.10,d/2+.055)],.007,8,PEW) for s in(-1,1)]
    for x,r in((-.36,.12),(0,.10),(.36,.12)):cy(m,K_,r,.008,(x,h-.006,.02),(.13,.13,.135),n=36);ring(m,K_,r*.62,.003,(x,h+.003,.02),(.03,.03,.03),n=30,q=5)
    bx0(m,K_,w-.02,.58,.022,0,h,-d/2+.03,IR0);bx0(m,K_,w+.02,.022,.20,0,h+.56,-d/2+.10,IR0,r=.004);[bx0(m,'steel',.30,.02,.006,x,h+.47,-d/2+.044,PEW,r=.001) for x in(-.4,0,.4)];cy(m,K_,.065,.85,(0,h+.58,-d/2+.10),IR0,n=26)
    L(m,'enamel',[(0,0),(.095,0),(.105,.02),(.10,.10),(.06,.135),(.02,.14),(0,.155)],(-.36,h+.003,.02),(.92,.92,.89),30);T(m,'enamel',[(-.26,h+.06,.02),(-.20,h+.11,.02),(-.185,h+.13,.02)],.012,8,(.92,.92,.89),k=4);T(m,'black',[(-.43,h+.12,.02),(-.41,h+.22,.02),(-.31,h+.22,.02),(-.29,h+.12,.02)],.007,8,IR0,k=5);return m
def gwfen():
    m=M();w,d=1.10,.30
    for x0,z0,x1,z1 in((-w/2,d/2,w/2,d/2),(-w/2,-d/2,-w/2,d/2),(w/2,-d/2,w/2,d/2)):
        for y in(.03,.20):bx0(m,'steel',max(abs(x1-x0),.014)+.014,.014,max(abs(z1-z0),.014),(x0+x1)/2,y,(z0+z1)/2,PEW,r=.002)
    [bx0(m,'steel',.008,.16,.008,-w/2+.05+i*(w-.10)/20,.04,d/2,PEW,r=.001) for i in range(21)];[post0(m,'steel',s*w/2,b*d/2,0,.25,.026,PEW) for s in(-1,1) for b in(-1,1)];rose0(m,0,.125,d/2+.006,.045,PEW,(.28,.28,.31),'steel');return m
# ---------- lamps
def shade0(m,x,y,z,w,h,C=(1,.93,.80),R_=RS0,flare=1.25):   # four sides of white glass in metal, a rose-colored square in each
    for r in range(4):
        o=M();a=w/2;b=w*flare/2;P=np.array([(-a,h),(a,h),(b,0),(-b,0)]);t=np.arctan2(b-a,h);q=M();upr(q,'glow',np.array([(-a,h),(-b,0),(b,0),(a,h)]),-.002,.003,C,.0005);bx0(q,'gloss',w*.24,w*.24,.004,0,h*.42,.0025,R_,r=.0008);[T(q,'steel',[(s*b,0,0),(s*a,h,0)],.0035,6,PEW) for s in(-1,1)];bx0(q,'steel',2*b+.006,.007,.007,0,-.003,0,PEW,r=.001);bx0(q,'steel',2*a+.006,.007,.007,0,h-.003,0,PEW,r=.001);o.merge(q,(0,0,b),rx=-t);m.merge(o,(x,y,z),ry=r*pi/2)
    bx0(m,'steel',w+.01,.006,w+.01,x,y+h*np.cos(np.arctan2(w*(flare-1)/2,h)),z,PEW,r=.001);S(m,'glow',w*.17,(x,y+h*.45,z),(1,.92,.76),n=12)
def gwpen():   # one square lantern
    m=M();bx0(m,'steel',.10,.016,.10,0,-.016,0,PEW);T(m,'steel',[(0,-.01,0),(0,-.42,0)],.005,8,PEW);shade0(m,0,-.62,0,.17,.20);return m
def gwpn4():   # four lanterns hung from a square
    m=M();bx0(m,'steel',.62,.014,.62,0,-.030,0,PEW) if 0 else [bx0(m,'steel',.62 if a else .024,.016,.024 if a else .62,0 if a else s*.30,-.050,s*.30 if a else 0,PEW,r=.002) for s in(-1,1) for a in(0,1)];bx0(m,'steel',.14,.05,.14,0,-.05,0,PEW);[bx0(m,'steel',.60 if a else .02,.014,.02 if a else .60,0,-.046,0,PEW,r=.002) for a in(0,1)]
    for a in(-1,1):
        for b in(-1,1):T(m,'steel',[(a*.30,-.04,b*.30),(a*.30,-.44,b*.30)],.0035,6,PEW);shade0(m,a*.30,-.59,b*.30,.115,.15,R_=RS0 if a*b>0 else (.56,.50,.70))
    return m
def gwbul():   # small square glass against the ceiling
    m=M();bx0(m,'steel',.27,.018,.27,0,-.018,0,PEW,r=.003);bx0(m,'glow',.23,.10,.23,0,-.118,0,(1,.94,.82),r=.012);[bx0(m,'steel',.007,.11,.007,a*.117,-.124,b*.117,PEW,r=.001) for a in(-1,1) for b in(-1,1)];[bx0(m,'steel',.24 if k else .007,.007,.007 if k else .24,0 if k else s*.117,-.126,s*.117 if k else 0,PEW,r=.001) for s in(-1,1) for k in(0,1)];sq0(m,0,-.068,.1165,.014,.024,3,1,RS0,'gloss');return m
def gwwal():   # wall light: a beaten plate and one lantern
    m=M();upr(m,'steel',np.array([(-.05,0),(.05,0),(.075,.24),(.0,.31),(-.075,.24)]),0,.006,PEW,.002);rose0(m,0,.225,.008,.036,PEW,(.28,.28,.31),'steel');T(m,'steel',[(0,.10,.006),(0,.13,.07),(0,.115,.11)],.005,8,PEW,k=5);shade0(m,0,-.055,.11,.085,.13);T(m,'steel',[(0,.115,.11),(0,.075,.11)],.004,6,PEW);return m
def gwtbl():   # table lamp: four slim posts and a wide square shade
    m=M();C=OK0;bx0(m,'oak',.15,.022,.15,0,0,0,C);[bx0(m,'oak',.012,.27,.012,a*.034,.02,b*.034,C,r=.001) for a in(-1,1) for b in(-1,1)];[bx0(m,'oak',.084,.012,.084,0,y,0,C,r=.002) for y in(.09,.27)];[bx0(m,'enamel',.016,.016,.004,0,.15+.03*j,.040,WH0,r=.0008) for j in range(3)];cy(m,'steel',.006,.05,(0,.28,0),PEW,n=8);shade0(m,0,.30,0,.13,.15,flare=2.0);return m
def gwflo():   # standing lamp
    m=M();C=OK0;bx0(m,'oak',.30,.026,.30,0,0,0,C,r=.004);[bx0(m,'oak',.014,1.30,.014,a*.045,.024,b*.045,C,r=.001) for a in(-1,1) for b in(-1,1)];[bx0(m,'oak',.108,.014,.108,0,y,0,C,r=.002) for y in(.16,.45,.95,1.31)];[bx0(m,'enamel',.018,.018,.004,0,1.10+.036*j,.054,RS0 if j==1 else WH0,r=.0008) for j in range(4)];cy(m,'steel',.007,.08,(0,1.32,0),PEW,n=8);shade0(m,0,1.36,0,.24,.24,flare=1.9);return m
# ---------- walls
def gwclk():   # wall clock: a square face, twelve squares for the hours, laths below
    m=M();C=OK0;bx0(m,'oak',.34,.34,.10,0,.34,.05,C);bx0(m,'enamel',.27,.27,.004,0,.375,.101,WH0,r=.001)
    for i in range(12):a=i*pi/6;bx0(m,'enamel',.018,.018,.003,.105*np.sin(a),.51+.105*np.cos(a)-.009,.105,PL0 if i%3 else RS0,r=.0008)
    for a,l,w in((-.95,.062,.008),(.35,.09,.005)):o=M();bx0(o,'black',w,l,.003,0,-.012,0,IR0,r=.0008);m.merge(o,(0,.51,.109),rz=-a)
    [bx0(m,'oak',.022,.34,.016,(i-2)*.062,0,.03,C) for i in range(5)];bx0(m,'oak',.31,.026,.05,0,.05,.03,C);bx0(m,'oak',.42,.022,.14,0,.68,.06,C,r=.004);T(m,'steel',[(0,.34,.055),(0,.14,.055)],.003,6,PEW);cy(m,'steel',.032,.008,(0,.12,.052),PEW,n=26,rx=pi/2);return m
def gwmir():   # tall white mirror with a leaded head
    m=M();E='enamel';C=(1,1,1);w,H=.62,1.30;bx0(m,E,w-.02,H-.02,.012,0,.01,.006,C);[bx0(m,E,.050,H,.030,s*(w/2-.025),0,.015,C) for s in(-1,1)];[bx0(m,E,w-.09,.05,.026,0,y,.014,C) for y in(0,H-.36,H-.05)];bx0(m,'mirror',w-.10,H-.42,.004,0,.05,.016,r=.001);bx0(m,'glow',w-.10,.27,.002,0,H-.31,.014,(.62,.60,.56),r=.0005);[bx0(m,'black',.004,.27,.005,(i-2)*(w-.10)/4,H-.31,.017,IR0,r=.001) for i in range(5)];[rose0(m,x,H-.15+.035*(x==0),.020,.048,RS0 if x==0 else (.66,.60,.74)) for x in(-.14,0,.14)];bx0(m,E,w+.08,.020,.06,0,H,.03,C,r=.004);return m
def gwpan():   # beaten metal panel
    m=M();C=OK0;w,h=.42,.62;[bx0(m,'oak',.030,h,.024,s*(w/2-.015),0,.012,C) for s in(-1,1)];[bx0(m,'oak',w-.06,.030,.024,0,y,.012,C) for y in(0,h-.03)];bx0(m,'steel',w-.05,h-.05,.004,0,.025,.010,PEW,r=.001)
    for x,y,r in((-.09,.44,.050),(.09,.44,.050),(0,.52,.056)):rose0(m,x,y,.013,r,PEW,(.28,.28,.31),'steel');[stem0(m,x*.6,.06,y-r,.014,PEW,'steel',.006,s=-x*.5)]
    [leaf0(m,s*.03,.24,.013,.10,.036,pi/2-s*.5,PEW,'steel') for s in(-1,1)];sq0(m,-.13,.12,.013,.020,.034,2,3,PEW,'steel');sq0(m,.13,.12,.013,.020,.034,2,3,PEW,'steel');return m
def gwemb():   # embroidered linen hanging with two tall roses
    m=M();w,h=.62,1.35;T(m,'oak',[(-w/2-.05,h,.02),(w/2+.05,h,.02)],.012,12,OK0);bx0(m,'linen',w,h-.02,.006,0,0,.016,(.86,.82,.74),r=.002);[bx0(m,'linen',.05,h-.02,.003,s*(w/2-.05),0,.020,(.55,.48,.62),r=.001) for s in(-1,1)]
    for s in(-1,1):rose0(m,s*.11,h-.24+.05*s,.022,.085,(.84,.52,.62) if s>0 else (.68,.60,.78),mat='linen',ln='linen');[stem0(m,s*.11+k*.018,.12,h-.33+.05*s,.022,(.52,.60,.48),'linen',.009,s=k*.03) for k in(-1,1)];[leaf0(m,s*.11,.45+.22*j,.022,.13,.045,pi/2+(-1)**j*.6,(.56,.65,.52),'linen') for j in range(2)]
    [sq0(m,0,.10+.0*j,.021,.026,.044,9,2,(.45,.38,.54),'linen') for j in(0,)];[S(m,'linen',.010,(-w/2+.03+i*(w-.06)/9,-.012,.018),(.55,.48,.62),n=8) for i in range(10)];return m
def gwhok():   # coat rail
    m=M();C=OK0;w=.95;bx0(m,'oak',w,.12,.022,0,0,.011,C);bx0(m,'oak',w+.05,.018,.13,0,.115,.055,C,r=.003);[ (T(m,'steel',[(x,.075,.022),(x,.045,.075),(x,.075,.105)],.006,8,PEW,k=4),S(m,'steel',.011,(x,.08,.106),PEW,n=10),bx0(m,'steel',.034,.034,.004,x,.055,.023,PEW,r=.001)) for x in np.linspace(-w/2+.12,w/2-.12,5)];[sq0(m,x,.060,.024,.014,.024,1,3,WH0) for x in np.linspace(-w/2+.21,w/2-.21,4)];return m
# ---------- kitchen and bath
def gwsin():   # deep white sink on a painted stand, wooden drainer, taps out of the wall
    m=M();w,d,h=1.35,.54,.90;W_=(.97,.97,.95)
    for a in(-1,1):
        for b in(-1,1):post0(m,'enamel',a*(w/2-.04),b*(d/2-.05),0,h-.24,.055,(1,1,1),0,.9)
    bx0(m,'enamel',w-.05,.06,d-.06,0,h-.28,0);bx0(m,'enamel',w-.10,.022,d-.10,0,.18,0);x=-.30;[bx0(m,'ceramic',.66,.22,.035,x,h-.22,s*(d/2-.018),W_,r=.012) for s in(-1,1)];[bx0(m,'ceramic',.035,.22,d,x+s*.3125,h-.22,0,W_,r=.012) for s in(-1,1)];bx0(m,'ceramic',.62,.03,d-.05,x,h-.22,0,W_);cy(m,'brass',.022,.004,(x,h-.189,0),n=18)
    bx0(m,'pine',.66,.030,d,.355,h-.03,0,(.98,.90,.78),r=.004);[bx0(m,'pine',.60,.006,.010,.355,h-.001,-.18+.06*i,(.84,.74,.60),r=.001) for i in range(7)];[bx0(m,'gloss',.148,.148,.012,-w/2+.075+i*.15,h+.005+.15*j,-d/2+.006,(.95,.95,.93) if (i+j)%4 else (.56,.50,.66),r=.003) for i in range(9) for j in range(2)]
    for s in(-1,1):T(m,'brass',[(x+s*.10,h+.20,-d/2+.012),(x+s*.10,h+.20,-d/2+.12),(x+s*.10,h+.13,-d/2+.135)],.010,10,k=5);cy(m,'brass',.010,.035,(x+s*.10,h+.205,-d/2+.06),n=10);T(m,'brass',[(x+s*.10-.03,h+.24,-d/2+.06),(x+s*.10+.03,h+.24,-d/2+.06)],.006,8)
    return m
def gwtub():   # bath boxed in white panels
    m=M();E='enamel';C=(1,1,1);w,l,h=.80,1.75,.60;W_=(.98,.98,.97);bx0(m,E,.024,h-.03,l,-w/2+.012,0,0,C);bx0(m,E,.024,h-.03,l,w/2-.012,0,0,C);[bx0(m,E,w-.04,h-.03,.024,0,0,s*(l/2-.012),C) for s in(-1,1)]
    a=np.linspace(0,2*pi,49)[:-1];Q=lambda rx,rz,y:np.stack([rx*np.sign(np.cos(a))*np.abs(np.cos(a))**.6,0*a+y,rz*np.sign(np.sin(a))*np.abs(np.sin(a))**.6],1);R_=[Q(w/2-.07,l/2-.09,h),Q(w/2-.10,l/2-.13,h-.10),Q(w/2-.14,l/2-.20,.20),Q(w/2-.22,l/2-.32,.13)];n=len(a);V=np.concatenate(R_+[[[0,.125,0]]]);j=np.arange(n);j2=(j+1)%n;F=[];[F.extend([np.c_[j+n*k,j2+n*k,j2+n*(k+1)],np.c_[j+n*k,j2+n*(k+1),j+n*(k+1)]]) for k in range(3)];F.append(np.c_[j+3*n,j2+3*n,np.full(n,4*n)]);F=np.concatenate(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);c=V[F].mean(1);i_=np.array([0,.6,0])-c;F=np.where(((e*i_).sum(1)<0)[:,None],F[:,::-1],F);m.add('ceramic',V,F,V[:,[0,2]],W_,flat(V,F))
    O=np.stack([(w/2+.02)*np.sign(np.cos(a))*np.minimum(1,np.abs(np.cos(a))*1.42),0*a+h,(l/2+.02)*np.sign(np.sin(a))*np.minimum(1,np.abs(np.sin(a))*1.42)],1);V=np.concatenate([O,R_[0]]);F=np.concatenate([np.c_[j,j2,j2+n],np.c_[j,j2+n,j+n]]);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1];F=np.where((e<0)[:,None],F[:,::-1],F);m.add(E,V,F,V[:,[0,2]],C,np.tile((0,1.,0),(2*n,1)));[bx0(m,E,.012,.035,l+.04,s*(w/2+.014),h-.036,0,C) for s in(-1,1)];[bx0(m,E,w+.04,.035,.012,0,h-.036,s*(l/2+.014),C) for s in(-1,1)]
    for s in(-1,1):
        o=M();[ (grid0(o,E,.38,.46,x,.05,0,1,1,.05,.012,C),(rose0(o,x,.33,.006,.055),stem0(o,x,.14,.275,.006)) if i==2 or i==0 else sq0(o,x,.28,.004,.022,.038)) for i,x in enumerate((-.62,-.21,.21,.62))];m.merge(o,(s*(w/2+.004),0,0),ry=s*pi/2)
    for s in(-1,1):cy(m,'brass',.013,.09,(s*.06,h,-l/2+.055),n=12);T(m,'brass',[(s*.06,h+.07,-l/2+.055),(s*.06,h+.075,-l/2+.13),(s*.06,h+.035,-l/2+.145)],.010,8,k=4);T(m,'brass',[(s*.06-.028,h+.10,-l/2+.055),(s*.06+.028,h+.10,-l/2+.055)],.006,8)
    return m
def gwbas():   # wash basin in a white stand, tile behind
    m=M();E='enamel';C=(1,1,1);w,d,h=.72,.50,.84
    for a in(-1,1):
        for b in(-1,1):post0(m,E,a*(w/2-.03),b*(d/2-.03),0,h-.03,.042,C,0,.85)
    bx0(m,E,w-.06,.12,d-.06,0,h-.15,0,C);bx0(m,E,w-.08,.02,d-.08,0,.18,0,C);sq0(m,0,h-.09,d/2-.030,.018,.030,5,2)
    R_=.185;L(m,'ceramic',[(R_-.01,.0),(R_+.035,.006),(R_+.035,.016),(R_-.004,.016),(R_-.03,-.04),(.06,-.105),(0,-.11),(0,-.12),(.07,-.115),(R_-.02,-.05)][::-1] if 0 else [(0,-.11),(.06,-.105),(R_-.03,-.04),(R_-.004,.016),(R_+.035,.016),(R_+.035,.0)][::-1],(0,h,.03),(.98,.98,.97),44) if 0 else None
    a=np.linspace(0,2*pi,45);j=np.arange(44)
    def rings(rs,mat,Cc,up=1):
        V=np.concatenate([np.stack([r*np.cos(a),0*a+h+y,.03+r*np.sin(a)],1) for r,y in rs]);F=np.concatenate([np.concatenate([np.c_[j+45*k,j+1+45*k,j+46+45*k],np.c_[j+45*k,j+46+45*k,j+45+45*k]]) for k in range(len(rs)-1)]);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);tgt=np.array([0,h+.5,.03])-V[F].mean(1);F=np.where(((e*tgt).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,V,F,V[:,[0,2]],Cc,flat(V,F))
    cut(m,ring_(.172,.172,2.,40,0,.03)[:-1],h-.145,h-.02);rings([(R_+.03,.012),(R_,.012),(R_-.02,-.04),(.08,-.10),(.0005,-.105)],'ceramic',(.98,.98,.97));cy(m,'brass',.016,.004,(0,h-.104,.03),n=16)
    for x0,x1,z0,z1 in((-w/2-.02,-R_-.02,-d/2-.01,d/2+.02),(R_+.02,w/2+.02,-d/2-.01,d/2+.02),(-R_-.02,R_+.02,-d/2-.01,.03-R_-.02),(-R_-.02,R_+.02,.03+R_+.02,d/2+.02)):bx0(m,'gloss',x1-x0+.001,.026,max(z1-z0,.01),(x0+x1)/2,h-.026,(z0+z1)/2,(.93,.92,.90),r=.002)
    q=np.linspace(0,pi/2,9)
    for sx in(-1,1):
        for sz in(-1,1):   # the corners between the round bowl and the square top
            V=[(sx*(R_+.021),h,.03+sz*(R_+.021))]+[(sx*(R_+.02)*np.cos(t),h,.03+sz*(R_+.02)*np.sin(t)) for t in q];F=np.array([[0,i,i+1] for i in range(1,9)]);V=np.array(V);e=np.cross(V[2]-V[0],V[1]-V[0])[1];m.add('gloss',V,F if e<0 else F[:,::-1],V[:,[0,2]],(.93,.92,.90),np.tile((0,1.,0),(10,1)))
    [bx0(m,'gloss',.148,.148,.010,(i-2)*.15,h+.15*j,-d/2-.003,(.95,.95,.93),r=.003) for i in range(5) for j in range(2)];[rose0(m,s*.30,h+.225,-d/2+.003,.045) for s in(-1,1)]
    for s in(-1,1):cy(m,'brass',.012,.07,(s*.09,h,-d/2+.045),n=12);T(m,'brass',[(s*.09,h+.055,-d/2+.045),(s*.085,h+.065,-d/2+.10),(s*.08,h+.035,-d/2+.115)],.009,8,k=4);T(m,'brass',[(s*.09-.026,h+.08,-d/2+.045),(s*.09+.026,h+.08,-d/2+.045)],.0055,8)
    return m
def gwwc():   # high tank, long chain, white boxed seat
    m=M();E='enamel';C=(1,1,1);W_=(.98,.98,.97);D=.62
    L(m,'ceramic',[(0,0),(.13,0),(.12,.03),(.10,.12),(.13,.26),(.185,.36),(.19,.385),(0,.385)],(0,0,.06),W_,36);o=M();a=np.linspace(0,2*pi,37)[:-1];slab(o,'oak',np.c_[.205*np.cos(a),.235*np.sin(a)],.385,.030,OK0,.010);m.merge(o,(0,0,.06));bx0(m,E,.52,.34,.17,0,1.72,-D/2+.09,C);bx0(m,E,.58,.022,.21,0,2.06,-D/2+.10,C,r=.004);sq0(m,0,1.90,-D/2+.178,.024,.042,3,3);[rose0(m,s*.17,1.90,-D/2+.178,.040) for s in(-1,1)]
    T(m,'brass',[(0,1.72,-D/2+.08),(0,.60,-D/2+.08),(0,.36,-D/2+.10)],.017,12);T(m,'brass',[(.23,1.98,-D/2+.13),(.33,1.98,-D/2+.13)],.006,8);T(m,'brass',[(.32,1.98,-D/2+.13),(.32,1.12,-D/2+.13)],.0022,5);L(m,'ceramic',[(0,0),(.013,.005),(.016,.04),(.010,.075),(0,.08)],(.32,1.04,-D/2+.13),W_,14);[T(m,'black',[(s*.18,1.70,-D/2),(s*.18,1.70,-D/2+.16)],.010,8,IR0) for s in(-1,1)];return m
def gwtow():   # towel horse
    m=M();E='enamel';C=(1,1,1);w=.70
    for s in(-1,1):[post0(m,E,s*w/2,z,0,.86-.10*abs(z)/.12*0,.028,C) for z in(-.11,.11)];bx0(m,E,.026,.026,.24,s*w/2,.10,0,C);grid0(m,E,.024,.20,s*w/2,.50,0,1,3,.006,.20,C) if 0 else [bx0(m,E,.012,.022,.20,s*w/2,.42+.05*j,0,C) for j in range(4)]
    for y,z in((.80,-.11),(.80,.11),(.58,0),(.30,-.11),(.30,.11)):T(m,E,[(-w/2,y,z),(w/2,y,z)],.010,10,C)
    BW(m,'terry',.44,.012,.018,(0,.815,.11),(.72,.66,.80),r=.005);BW(m,'terry',.44,.46,.010,(0,.585,.126),(.72,.66,.80),r=.004);BW(m,'terry',.44,.38,.010,(0,.625,.094),(.72,.66,.80),r=.004);[bx0(m,'terry',.022,.022,.003,(i-2)*.045,.42,.1325,(.97,.96,.94),r=.001) for i in range(5)];return m
# ---------- small things
def gwvas():   # tall narrow vase with three paper roses
    m=M();L(m,'gloss',[(0,0),(.040,0),(.044,.01),(.026,.10),(.022,.20),(.034,.27),(.036,.275),(.030,.275),(.018,.20),(0,.19)],(0,0,0),(1,1,1),30);sq0(m,0,.15,.0255,.008,.014,1,5,WH0)
    for a,t,r in((.1,.16,.034),(2.3,.26,.030),(4.3,.22,.030)):
        o=M();T(o,'enamel',[(0,.18,0),(0,.36,.01),(0,.50,.03)],.0028,6,GN0,k=4);S(o,'linen',r,(0,.515,.03),(.86,.48,.58),sy=.72,n=16);[ring(o,'linen',r*q,r*.10,(0,.515+r*.72*np.sqrt(max(0,1-q*q)),.03),(.70,.30,.42),n=18,q=5) for q in(.25,.55,.82)];[leaf0(o,0,.33+.06*k,.008,.055,.020,pi/2+(-1)**k*.8,GN0,'linen') for k in range(2)];m.merge(o,rx=t*.8,ry=a)
    return m
def gwbox():   # beaten metal casket
    m=M();bx0(m,'steel',.24,.10,.15,0,.012,0,PEW,r=.006);bx0(m,'steel',.26,.018,.17,0,.112,0,PEW,r=.006);[bx0(m,'steel',.030,.014,.030,a*.105,0,b*.06,PEW) for a in(-1,1) for b in(-1,1)];rose0(m,0,.062,.077,.030,(.62,.40,.50),(.28,.28,.31));[sq0(m,s*.075,.062,.077,.010,.018,2,3,PL0) for s in(-1,1)];o=M();rose0(o,0,0,0,.045,PEW,(.28,.28,.31),'steel');m.merge(o,(0,.131,0),rx=-pi/2);return m
def gwcst():   # candlestick of four wires in a square
    m=M();bx0(m,'steel',.095,.010,.095,0,0,0,PEW,r=.002);[T(m,'steel',[(a*.034,.008,b*.034),(a*.012,.12,b*.012),(a*.022,.225,b*.022)],.0032,6,PEW,k=5) for a in(-1,1) for b in(-1,1)];bx0(m,'steel',.066,.008,.066,0,.222,0,PEW,r=.002);bx0(m,'gloss',.022,.022,.022,0,.075,0,RS0,r=.002);candle9(m,0,.230,0,.16,.011);return m
def gwtst():   # tea set on a tray
    m=M();W_=(.95,.94,.92);bx0(m,'oak',.46,.012,.32,0,0,0,OK0,r=.004);[bx0(m,'oak',.46 if k else .014,.024,.014 if k else .32,0 if k else s*.223,.008,s*.153 if k else 0,OK0,r=.002) for s in(-1,1) for k in(0,1)];Y=.012
    bx0(m,'ceramic',.115,.12,.115,-.12,Y,-.03,W_,r=.020);bx0(m,'ceramic',.085,.014,.085,-.12,Y+.12,-.03,W_,r=.005);bx0(m,'ceramic',.020,.020,.020,-.12,Y+.134,-.03,PL0,r=.003);T(m,'ceramic',[(-.065,Y+.045,-.03),(-.020,Y+.075,-.03),(-.008,Y+.115,-.03)],.009,8,W_,k=4);T(m,'ceramic',[(-.176,Y+.10,-.03),(-.215,Y+.095,-.03),(-.215,Y+.04,-.03),(-.176,Y+.025,-.03)],.007,8,W_,k=4);rose0(m,-.12,Y+.062,.0285,.028)
    for x,z in((.06,-.08),(.15,-.02),(.05,.07),(-.06,.105)):L(m,'ceramic',[(0,0),(.035,0),(.056,.006),(.057,.009),(0,.006)],(x,Y,z),W_,26);L(m,'ceramic',[(0,.006),(.020,.006),(.024,.02),(.034,.052),(.031,.052),(.021,.022),(0,.018)],(x,Y,z),W_,24);cy(m,'ceramic',.0275,.001,(x,Y+.042,z),(.45,.26,.14),n=20);T(m,'ceramic',[(x+.031,Y+.045,z),(x+.050,Y+.040,z),(x+.028,Y+.020,z)],.0032,6,W_,k=4);ring(m,'ceramic',.049,.0016,(x,Y+.009,z),PL0,n=24,q=5)
    L(m,'ceramic',[(0,0),(.026,0),(.030,.03),(.024,.055),(.028,.065),(.025,.065),(.020,.05),(0,.048)],(.155,Y,.085),W_,22);return m
def gwcus():
    m=M();o=M();cush(o,.42,.42,.13,(0,0,0),'linen',puff=.055);rose0(o,0,.02,.0845,.080,RS0,PL0,'linen','linen',.003);[sq0(o,s*.12,-.10,.066,.016,.028,2,2,PL0,'linen') for s in(-1,1)];m.merge(o,(0,.205,0),rx=-.22);return m
def gwfrm():   # small frame with a picture of the house
    m=M();o=M();[bx0(o,'steel',.018,.20,.010,s*.066,0,0,PEW,r=.002) for s in(-1,1)];[bx0(o,'steel',.150,.018,.010,0,y,0,PEW,r=.002) for y in(0,.182)];bx0(o,'paper',.118,.168,.002,0,.016,-.001,(.86,.83,.76),r=.0005);bx0(o,'paper',.075,.045,.001,-.005,.05,.001,(.55,.55,.56),r=.0003);bx0(o,'paper',.030,.075,.001,.026,.05,.0015,(.48,.48,.50),r=.0003);bx0(o,'paper',.118,.034,.001,0,.016,.001,(.50,.55,.44),r=.0003);[bx0(o,'gloss',.010,.010,.003,s*.066,.187,.005,RS0,r=.001) for s in(-1,1)];m.merge(o,(0,.004,0),rx=-.20);T(m,'steel',[(0,.12,-.028),(0,.002,-.075)],.003,6,PEW);return m
# ---------- garden
def gwgbn():   # white garden bench, a tall lattice of squares for a back
    m=M();E='enamel';C=(1,1,1);w=1.50;D=.56;X=w/2
    for s in(-1,1):post0(m,E,s*(X-.03),-D/2+.03,0,1.20,.055,C);post0(m,E,s*(X-.03),D/2-.03,0,.66,.055,C);bx0(m,E,.075,.024,D,s*(X-.03),.672,0,C,r=.004);bx0(m,E,.030,.05,D-.08,s*(X-.03),.34,0,C);grid0(m,E,.012,.22,s*(X-.03),.40,0,1,1,.004,D-.10,C) if 0 else [bx0(m,E,.014,.27,.030,s*(X-.03),.40,-.16+.08*i,C) for i in range(5)]
    [bx0(m,E,w-.05,.022,.075,0,.40,-D/2+.09+i*.085,C,r=.004) for i in range(6)];[bx0(m,E,w-.10,.05,.025,0,.35,z,C) for z in(-D/2+.03,D/2-.03)];grid0(m,E,w-.12,.54,0,.56,-D/2+.03,14,5,.022,.018,C);bx0(m,E,w-.08,.06,.030,0,1.10,-D/2+.03,C);bx0(m,E,.36,.36,.024,0,.65,-D/2+.032,C);rose0(m,0,.83,-D/2+.046,.12,(.84,.52,.62));return m
def gwpla():   # square planter with a clipped ball
    m=M();s=.42
    for a in(-1,1):
        for b in(-1,1):post0(m,'enamel',a*(s/2),b*(s/2),0,.50,.045,(1,1,1))
    for r in range(4):o=M();bx0(o,'enamel',s-.03,.40,.018,0,.05,s/2,(1,1,1));sq0(o,0,.27,s/2+.010,.034,.060,3,3,PL0);m.merge(o,ry=r*pi/2)
    bx0(m,'soil',s-.03,.02,s-.03,0,.42,0);cy(m,'oak',.018,.16,(0,.43,0),(.42,.32,.24),n=10);g=np.random.RandomState(7);S(m,'matte',.20,(0,.74,0),(.13,.20,.11),n=20)
    for i in range(420):
        v=g.normal(size=3);v/=np.linalg.norm(v);p=v*(.215+.02*g.rand());o=M();sz=.020+.010*g.rand();P=np.array([(-sz*.5,0,0),(sz*.5,0,0),(0,sz*1.3,0)]);t=g.normal(size=3);t-=v*(t@v);t/=np.linalg.norm(t);u=np.cross(v,t);n_=v+.5*t;n_/=np.linalg.norm(n_);V=np.array([p-u*sz*.45,p+t*sz*.2+v*.004,p+u*sz*.45,p+t*sz*1.1+v*.012])
        F=np.array([[0,1,3],[1,2,3]]);e=np.cross(V[1]-V[0],V[3]-V[0])@v;c=.75+.5*g.rand();m.add('matte',V+[0,.74,0],F if e>0 else F[:,::-1],np.zeros((4,2)),(.20*c,.32*c,.16*c),np.tile(n_,(4,1)))
    return m
# ---------- the list
KM30={};DN='Glasgow Style'
add12(DN,'Sofas & chairs',[('gw_hal','Tall lath-back hall chair','side chair dark oak high back entry',gwhal,FB0),('gw_din','Rose-panel dining chair','side chair dark oak',gwdin,FB0),('gw_arm','Rose-panel armchair','dining desk chair dark oak',gwarm,FB0),('gw_sof','Lath-sided sofa','couch settee dark oak living',gwsof,FB0),('gw_one','Winged easy chair','armchair fireside reading dark oak',gwone,FB0),('gw_set','High-back settle','hall bench stencil roses dark oak entry',gwset,FB0),('gw_win','Window seat with book shelves','bench white bay reading cushions',gwwin,FB0),('gw_sto','Square lath stool','footstool ottoman dark oak',gwsto,FB0),('gw_bch','White rose chair','bedroom side chair painted',gwbch,EN0)])
add12(DN,'Tables',[('gw_dtb','Dining table on lath legs','dark oak seats six',gwdtb,WD0),('gw_tea','Round lath tea table','side coffee dark oak',gwtea,WD0),('gw_nst','White rose nightstand','bedside table cupboard painted',gwnst,EN0),('gw_con','Hall table with pierced corners','console entry drawer dark oak',gwcon,WD0),('gw_des','Writing cabinet with a beaten rose','desk secretary study pigeon holes dark oak',gwdes,WD0),('gw_wri','Library table with book ends','desk writing study leather dark oak',gwwri,WD0),('gw_kta','Scrubbed kitchen table','work prep pine painted',gwkta,EN0)])
add12(DN,'Storage',[('gw_cab','White cabinet with rose doors','cupboard display living curved top',gwcab,EN0),('gw_sid','Long sideboard with a mirror','buffet server dining dark oak hinges',gwsid,WD0),('gw_bkc','Bookcase with leaded doors','shelves library glass rose dark oak',gwbkc,WD0),('gw_war','White rose wardrobe','armoire closet bedroom painted',gwwar,EN0),('gw_chs','White rose chest of drawers','dresser bureau bedroom painted',gwchs,EN0),('gw_van','Dressing table with three mirrors','vanity bedroom white painted',gwvan,EN0),('gw_dre','Kitchen dresser with plates','hutch cupboard china shelves painted',gwdre,EN0),('gw_blk','Chest inlaid with squares','trunk blanket box storage dark oak',gwblk,WD0),('gw_umb','Lath umbrella stand','hall entry dark oak',gwumb,WD0)])
add12(DN,'Beds',[('gw_bed','White bed with a rose headboard','queen bedroom painted curved',gwbed,EN0),('gw_bd2','Dark lath bed','full double bedroom oak squares',gwbd2,FB0),('gw_cot','White rose cot','crib baby nursery bed',gwcot,EN0)])
add12(DN,'Heating and cooling',[('gw_fir','White fireplace with colored squares','mantel hearth coal living bedroom',gwfir,EN0),('gw_inl','Dark fireplace with book shelves','mantel hearth inglenook library beaten metal',gwin,WD0),('gw_ran','Cast iron range with steel rails','stove oven coal kitchen kettle',gwran),('gw_fen','Square steel fender','fireplace hearth guard',gwfen)])
add12(DN,'Lamps',[('gw_pen','Square lantern','light ceiling pendant hall white pink glass',gwpen),('gw_pn4','Four square lanterns','light ceiling chandelier dining drawing room pink glass',gwpn4),('gw_bul','Square glass ceiling light','flush closet bathroom kitchen',gwbul)],'c')
add12(DN,'Lamps',[('gw_wal','Beaten-plate wall lantern','sconce light hallway rose',gwwal)],'w')
add12(DN,'Lamps',[('gw_tbl','Lath table lamp','light bedside desk square shade',gwtbl),('gw_flo','Lath standing lamp','light floor lamp living square shade',gwflo),('gw_cst','Wire candlestick','candle light metal pink glass',gwcst)])
add12(DN,'Wall art',[('gw_mir','White mirror with a leaded head','looking glass roses bedroom hall',gwmir,EN0),('gw_pan','Beaten metal rose panel','repousse picture hall',gwpan),('gw_emb','Embroidered rose hanging','linen textile needlework',gwemb),('gw_clk','Square wall clock','time dark oak hall',gwclk,WD0),('gw_hok','Coat rail with a shelf','hooks hall entry dark oak',gwhok,WD0)],'w')
add12(DN,'Little things',[('gw_vas','Slim vase with roses','flowers mantel',gwvas,['#5f6f86','#8f86a3','#7f8f82','#efeadf']),('gw_box','Beaten metal casket','jewelry box trinket',gwbox),('gw_tst','Square tea set on a tray','teapot cups china',gwtst),('gw_cus','Rose cushion','throw pillow embroidered',gwcus,['#cfc6b8','#8f86a3','#7f8f82','#efeadf']),('gw_frm','Metal picture frame','photo mantel desk',gwfrm)])
add12(DN,'Kitchen',[('gw_sin','Deep sink on a stand','kitchen laundry basin drainer white taps',gwsin,EN0)])
add12(DN,'Bathroom',[('gw_tub','Paneled bath','bathtub tub white roses',gwtub,EN0),('gw_bas','Wash basin with rose tile','sink vanity white stand',gwbas,EN0),('gw_wc','High-tank toilet with roses','wc lavatory chain',gwwc,EN0),('gw_tow','Towel horse','rack rail white stand',gwtow,EN0)])
add12(DN,'Garden',[('gw_gbn','White lattice garden bench','seat rose squares porch',gwgbn,EN0),('gw_pla','Square planter with a clipped ball','topiary box porch entry',gwpla,EN0)])
KM30.update({i:'linen' for i in 'gw_hal gw_din gw_arm gw_sof gw_one gw_set gw_win gw_sto gw_cus'.split()});KM30['gw_bd2']='cotton';KM30['gw_vas']='gloss'
KM30.update({i:'oak' for i in 'gw_dtb gw_tea gw_con gw_des gw_wri gw_sid gw_bkc gw_blk gw_umb gw_inl gw_clk gw_hok'.split()})
KM30.update({i:'enamel' for i in 'gw_bch gw_nst gw_kta gw_cab gw_war gw_chs gw_van gw_dre gw_bed gw_cot gw_fir gw_mir gw_sin gw_tub gw_bas gw_wc gw_tow gw_gbn gw_pla'.split()})
LAMP.update(gw_pen=(0,1.6),gw_pn4=(0,2.3),gw_bul=(0,1.5),gw_wal=(0,.8),gw_tbl=(0,.9),gw_flo=(0,1.3),gw_cst=(0,.14),gw_fir=(0,1.1),gw_inl=(0,1.1),gw_ran=(0,.4))
