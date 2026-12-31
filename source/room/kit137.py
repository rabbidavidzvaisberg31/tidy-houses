"""Furniture and things for a tube house in Hanoi in the 1990s and 2000s: everyday pieces only, our own designs."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
import make as _mk
K_lathe=_mk.K.lathe if hasattr(_mk,'K') else _mk.lathe
K137=len(KIT12);_rw=['#ffffff','#b5714a','#7a4530','#4a2a1c'];RW=(.42,.20,.10);WP=(.86,.83,.78);IN=(.03,.07,.26);SS=(.62,.64,.66)
def scr(m,x,y,z,s,C,r=.007,rx=0):   # a flat spiral of wood or iron, standing
    P=[(x+s*(.02+.10*t)*cos(t*7.5),y+(.02+.10*t)*sin(t*7.5),z) for t in np.linspace(0,1,17)];T(m,'oak',P,r,5,C)
def bench(W,arms=True):   # a settee of polished wood: slatted back that leans, a frame with rounded rail, loose cushions
    m=M();D=.66;H=.42;lx=W/2-.04
    for s in(-1,1):
        bx(m,'oak',.07,H,.07,s*lx,0,D/2-.05,WP,.012);rod(m,'oak',(s*lx,0,-D/2+.12),(s*lx,H,-D/2+.10),.036,WP,10);rod(m,'oak',(s*lx,H,-D/2+.10),(s*lx,1.00,-D/2-.03),.034,WP,10)
        bx(m,'oak',.08,.045,D-.02,s*lx,.63,.03,WP,.014);bx(m,'oak',.06,.20,.06,s*lx,H,D/2-.06,WP,.012);cX(m,'oak',.045,.082,s*lx,.655,D/2-.01,WP,None,14)
    bx(m,'oak',W-.02,.06,.05,0,H-.075,D/2-.05,WP,.010);bx(m,'oak',W-.02,.035,D-.12,0,H-.02,.01,WP,.006);bx(m,'oak',W-.12,.05,.04,0,.12,-D/2+.12,WP)
    rod(m,'oak',(-W/2+.01,1.01,-D/2-.035),(W/2-.01,1.01,-D/2-.035),.036,WP,12);rod(m,'oak',(-W/2+.04,.55,-D/2+.07),(W/2-.04,.55,-D/2+.07),.020,WP,8)
    n=round((W-.1)/.085)
    for i in range(n):
        x=-W/2+.05+(W-.1)*(i+.5)/n
        if i%6 in(2,3):
            if i%6==2 and i<n-1:c=x+(W-.1)/n/2;bx(m,'oak',(W-.1)/n*1.7,.40,.014,c,.575,-D/2+.02,WP);cZ(m,'gloss',.055,.006,c,.785,-D/2+.031,(.30,.12,.05),None,20)
            continue
        rod(m,'oak',(x,.56,-D/2+.068),(x,1.0,-D/2-.03),.011,WP,6)
    k=max(1,round(W/.62))
    for i in range(k):w=(W-.16)/k;BW(m,'linen',w-.012,.055,D-.16,(-W/2+.08+w*(i+.5),H+.045,.045),(.62,.10,.08),r=.02,seg=1.2,puff=.010)
    return m
def ltab():
    m=M();table(m,1.10,.42,.60,WP,t=.035,l=.055);bx(m,'oak',.98,.02,.48,0,.12,0,WP);bx(m,'mirror' if 0 else 'gloss',1.04,.008,.54,0,.4205,0,(.10,.13,.12));return m
def din():   # a round table of polished steel on folding legs
    m=M();disc(m,'steel',.50,.022,0,.725,0,SS,40);T(m,'steel',[(.497*cos(t),.728,.497*sin(t)) for t in np.linspace(0,2*pi,41)],.012,6,SS)
    for s in(-1,1):
        for q in(-1,1):rod(m,'alu',(s*.30,.0,q*.30),(-s*.26,.72,q*.24),.012,SS,8);cY(m,'plast',.016,.03,s*.30,.012-(.03)/2,q*.30,BK)
        rod(m,'alu',(s*.30,.06,-.30),(s*.30,.06,.30),.009,SS,6);rod(m,'alu',(s*.26,.70,-.24),(s*.26,.70,.24),.009,SS,6)
    return m
def stl(h=.44):   # a stackable plastic stool
    m=M();C=WP;k=h/.44;a=.15
    BW(m,'plast',.30,.035,.30,(0,h-.0175,0),C,r=.012);disc(m,'plast',.022,.002,0,h,0,(.03,.03,.03),12)
    for s in(-1,1):
        for q in(-1,1):rod(m,'plast',(s*.165,0,q*.165),(s*.125,h-.02,q*.125),.021,C,8)
    for y,r in((.13*k,.155),(.30*k,.137)):
        for s in(-1,1):b_(m,'plast',2*r,.035,.008,0,y,s*r,C,.002);b_(m,'plast',.008,.035,2*r,s*r,y,0,C,.002)
    return m
def stk():
    m=M()
    for i in range(4):m.merge(stl(),(0,i*.085,0),0)
    return m
def fan(h=1.18):   # a standing fan with a wire cage
    m=M();cY(m,'plast',.17,.035,0,.0175-(.035)/2,0,WP,.15,24);cY(m,'alu',.013,h-.14,0,(h-.14)/2+.03-(h-.14)/2,0,SS);BW(m,'plast',.10,.11,.17,(0,h,-.07),WP,r=.03);y=h
    for z,r in((.035,.19),(.085,.19),(.06,.205)):ring(m,'alu',r,.0035,(0,y,z),SS,32,pi/2)
    ring(m,'alu',.10,.0025,(0,y,.105),SS,24,pi/2);cZ(m,'plast',.04,.012,0,y,.112,(.05,.16,.40),None,20)
    for i in range(24):a=i*pi/12;T(m,'alu',[(.035*cos(a),y+.035*sin(a),.108),(.13*cos(a),y+.13*sin(a),.104),(.202*cos(a),y+.202*sin(a),.06),(.13*cos(a),y+.13*sin(a),.022),(.04*cos(a),y+.04*sin(a),.016)],.0016,4,SS)
    for i in range(3):
        a=i*2*pi/3;P=np.array([(.02*cos(a),y+.02*sin(a),.055),(.10*cos(a+.35),y+.10*sin(a+.35),.075),(.165*cos(a+.55),y+.165*sin(a+.55),.075),(.17*cos(a+.05),y+.17*sin(a+.05),.05),(.09*cos(a-.25),y+.09*sin(a-.25),.045)])
        for F in([[0,1,2],[0,2,3],[0,3,4]],[[0,2,1],[0,3,2],[0,4,3]]):m.add('plast',P,np.array(F),np.zeros((5,2)),np.tile((.10,.30,.62),(5,1)))
    return m
def wfan():
    m=M();o=fan(.0+1.18);t=M()
    BW(m,'plast',.14,.20,.05,(0,0,.025),WP,r=.012);rod(m,'plast',(0,.0,.05),(0,.06,.16),.02,WP,10);BW(m,'plast',.10,.11,.15,(0,.08,.20),WP,r=.03);y=.08
    for z,r in((.295,.19),(.345,.19),(.32,.205)):ring(m,'alu',r,.0035,(0,y,z),SS,32,pi/2)
    cZ(m,'plast',.04,.012,0,y,.372,(.05,.16,.40),None,20)
    for i in range(24):a=i*pi/12;T(m,'alu',[(.035*cos(a),y+.035*sin(a),.368),(.13*cos(a),y+.13*sin(a),.364),(.202*cos(a),y+.202*sin(a),.32),(.13*cos(a),y+.13*sin(a),.282),(.04*cos(a),y+.04*sin(a),.276)],.0016,4,SS)
    for i in range(3):
        a=i*2*pi/3;P=np.array([(.02*cos(a),y+.02*sin(a),.315),(.10*cos(a+.35),y+.10*sin(a+.35),.335),(.165*cos(a+.55),y+.165*sin(a+.55),.335),(.17*cos(a+.05),y+.17*sin(a+.05),.31),(.09*cos(a-.25),y+.09*sin(a-.25),.305)])
        for F in([[0,1,2],[0,2,3],[0,3,4]],[[0,2,1],[0,3,2],[0,4,3]]):m.add('plast',P,np.array(F),np.zeros((5,2)),np.tile((.10,.30,.62),(5,1)))
    for s in(-.03,.03):T(m,'cord',[(s,-.10,.04),(s,-.30,.045)],.002,4,WP);S(m,'plast',.009,(s,-.31,.045),WP,1,8)
    return m
def pbed(W,L_=2.0):   # a low wooden bed with a woven mat instead of a thick mattress, pillows, a folded quilt
    m=M();H=.40;C=WP
    for s in(-1,1):
        for q in(-1,1):bx(m,'oak',.08,H,.08,s*(W/2-.04),0,q*(L_/2-.04),C,.01)
        bx(m,'oak',.045,.16,L_,s*(W/2-.022),H-.18,0,C,.008)
    bx(m,'oak',W,.16,.045,0,H-.18,L_/2-.022,C,.008);bx(m,'oak',W-.06,.03,L_-.06,0,H-.06,0,C)
    b=H-.02;bx(m,'oak',W,.07,.05,0,1.02,-L_/2+.03,C,.02)
    for s in(-1,1):bx(m,'oak',.07,1.05,.05,s*(W/2-.035),0,-L_/2+.03,C,.012)
    n=round(W/.11)
    for i in range(n):bx(m,'oak',.045,.62,.018,-W/2+.09+(W-.18)*i/(n-1),.42,-L_/2+.03,C,.006)
    BW(m,'linen',W-.10,.10,L_-.12,(0,b+.05,.02),(.80,.78,.72),r=.03,seg=1.4)
    nx,nz=14,18;w,l=W-.09,L_-.16   # the mat: narrow stripes woven of sedge, with a colored border
    bx(m,'jute',w,.008,l,0,b+.101,.03,(.70,.56,.30))
    for s in(-1,1):
        for k,cc in enumerate(((.52,.05,.05),(.08,.26,.13),(.52,.05,.05))):lin(m,s*(w/2-.05-.03*k),.03-l/2+.01,s*(w/2-.05-.03*k),.03+l/2-.01,b+.109,cc,.014,'jute');lin(m,-w/2+.12,.03+s*(l/2-.05-.03*k),w/2-.12,.03+s*(l/2-.05-.03*k),b+.109,cc,.014,'jute')
    k=2 if W>1.3 else 1
    for i in range(k):BW(m,'cotton',.55,.11,.34,((i-.5)*.64 if k>1 else 0,b+.16,-L_/2+.32),(.78,.86,.80),r=.04,seg=1.2,puff=.02)
    BW(m,'cotton',W*.62,.12,.42,(0,b+.17,L_/2-.36),(.72,.16,.16),r=.045,seg=1.3);BW(m,'cotton',W*.62+.01,.045,.43,(0,b+.17,L_/2-.36),(.86,.66,.36),r=.02,seg=1.3)
    return m
def war():   # a wardrobe with a looking glass in the middle door
    m=M();W,H,D=1.42,2.05,.58;C=WP
    bx(m,'oak',W,.09,D-.03,0,0,-.015,(.60,.56,.52));bx(m,'oak',W,H-.15,D-.03,0,.09,-.015,C);bx(m,'oak',W+.06,.05,D+.03,0,H-.06,0,C,.014);bx(m,'oak',W+.02,.03,D,0,H-.09,0,C)
    w=W/3
    for i in(-1,0,1):
        x=i*w;y0,y1=.12,H-.12;bx(m,'oak',w-.012,y1-y0,.022,x,y0,D/2-.020,C,.004)
        if i==0:frame_=.045;bx(m,'mirror',w-.11,y1-y0-.10,.004,x,y0+.05,D/2+.0025,(.9,.9,.9))
        else:
            for a,b in((y0+.05,y0+.72),(y0+.77,y1-.05)):bx(m,'oak',w-.11,b-a,.012,x,a,D/2-.002,C,.005);bx(m,'oak',w-.19,b-a-.08,.008,x,a+.04,D/2+.008,C,.003)
        hx=x+(w/2-.030)*(1 if i<1 else -1);bx(m,'brass',.012,.13,.014,hx,1.02,D/2+.012,BR,.003)
    return m
def cab(o=0):   # a glass-topped dish cabinet of aluminum and glass
    m=M();W,H,D=.86,1.55,.42;A_=SS
    for s in(-1,1):
        for q in(-1,1):bx(m,'alu',.03,H,.03,s*(W/2-.015),0,q*(D/2-.015),A_)
    for y in(.10,.55,.90,1.22,H-.03):bx(m,'alu',W,.022,D,0,y,0,A_)
    bx(m,'alu',W-.03,H-.12,.006,0,.10,-D/2+.01,(.55,.57,.58))
    for s in(-1,1):bx(m,'alu',.006,.45,D-.04,s*(W/2-.012),.10,0,(.55,.57,.58));bx(m,'clear',.005,H-.60,D-.05,s*(W/2-.012),.57,0,(.8,.9,.9))
    for s in(-1,1):
        x=s*W/4;w=W/2-.035;body=m;m=M() if o else m
        for y0,h in((.13,.41),(.58,H-.62)):
            frame2=[(w,.022,0,y0),(w,.022,0,y0+h-.022)]
            for ww,hh,dx,y in frame2:bx(m,'alu',ww,hh,.014,x,y,D/2-.004,A_)
            for e in(-1,1):bx(m,'alu',.022,h,.014,x+e*(w/2-.011),y0,D/2-.004,A_)
            bx(m,'alu' if y0<.3 else 'clear',w-.04,h-.04,.004,x,y0+.02,D/2-.006,(.50,.53,.55) if y0<.3 else (.85,.93,.93))
        bx(m,'plast',.012,.09,.014,x-s*(w/2-.011),.95,D/2+.008,BK);bx(m,'plast',.012,.07,.014,x-s*(w/2-.011),.33,D/2+.008,BK)
        if o:hx=s*(W/2-.02);hz=D/2;q=M().merge(m,(-hx,0,-hz));body.merge(q,(hx,0,hz),ry=s*1.75);m=body   # the two doors of a side stand open
    g=np.random.RandomState(4)
    for y,k in((.572,0),(.922,1),(1.242,2)):
        for i in range(5):
            x=-W/2+.12+i*.155;z=g.uniform(-.05,.03)
            if k==0:[bowl(m,'ceramic',.062,.045,x,y+j*.020,z,WP,.005,16) for j in range(4)]
            elif k==1:[disc(m,'ceramic',.070,.006,x,y+j*.010,z,WP if j%2 else (.45,.55,.75),20) for j in range(6)]
            else:cY(m,'ceramic',.034,.075,x,y+.0375-(.075)/2,z,WP,.040,16);cY(m,'gloss',.0405,.012,x,y+.055-(.012)/2,z,IN,None,16)
    return m
def hob():   # two gas burners on a steel plate, the bottle stands below
    m=M();BW(m,'steel',.70,.085,.38,(0,.0525,0),SS,r=.012);bx(m,'gloss',.67,.004,.34,0,.095,-.01,(.02,.02,.022))
    for s in(-1,1):
        x=s*.17;disc(m,'steel',.085,.006,x,.098,-.02,SS,24);disc(m,'metal' if 0 else 'black',.040,.018,x,.104,-.02,BK,20);disc(m,'brass',.026,.006,x,.122,-.02,BR,16)
        for i in range(4):a=pi/4+i*pi/2;rod(m,'black',(x+.03*cos(a),.137,-.02+.03*sin(a)),(x+.125*cos(a),.137,-.02+.125*sin(a)),.005,BK,5);rod(m,'black',(x+.115*cos(a),.10,-.02+.115*sin(a)),(x+.115*cos(a),.137,-.02+.115*sin(a)),.005,BK,5)
        ring(m,'black',.118,.005,(x,.110,-.02),BK,24,0);cZ(m,'plast',.022,.022,x,.050,.200,BK,None,16);bx(m,'plast',.006,.030,.008,x,.035,.212,WP)
    return m
def phin():   # a small metal filter dripping onto condensed milk in a glass, on a tray with a tin pot
    m=M();disc(m,'steel',.15,.008,0,0,0,SS,32);T(m,'steel',[(.148*cos(t),.010,.148*sin(t)) for t in np.linspace(0,2*pi,33)],.005,5,SS);x=-.045
    L(m,'clear',[(0,.010),(.028,.010),(.033,.105),(.031,.105),(.026,.014),(0,.014)],(x,0,.01),(.92,.97,.97),20);cY(m,'gloss',.0262,.018,x,.0235-(.018)/2,.01,(.86,.76,.55),.0268,18);cY(m,'gloss',.0272,.030,x,.0475-(.030)/2,.01,(.10,.03,.012),.0285,18)
    disc(m,'alu',.050,.004,x,.106,.01,SS,24);cY(m,'alu',.031,.050,x,.135-(.050)/2,.01,SS,.033,20);disc(m,'alu',.036,.004,x,.160,.01,SS,20);S(m,'alu',.007,(x,.170,.01),SS,1,8)
    cY(m,'enamel' if 1 else 'steel',.032,.055,.065,.0375-(.055)/2,-.03,WP,.028,20);disc(m,'enamel',.034,.005,.065,.065,-.03,IN,20);T(m,'gloss',[(.095,.055,-.03),(.118,.05,-.03),(.118,.025,-.03),(.096,.018,-.03)],.004,5,IN)
    b_(m,'steel',.012,.003,.11,.03,.013,.075,SS,0);S(m,'steel',.013,(.03,.014,.135),SS,.25,10);return m
def tray():   # a round tray with the family meal: rice, greens, tofu in tomato, fish sauce in the middle
    m=M();disc(m,'alu',.30,.010,0,0,0,SS,40);ring(m,'alu',.298,.008,(0,.012,0),SS,40,0);g=np.random.RandomState(3)
    bowl(m,'ceramic',.045,.028,0,.010,0,WP,.004,16);cY(m,'gloss',.036,.004,0,.030-(.004)/2,0,(.36,.13,.03),None,16);[S(m,'gloss',.004,(.02*cos(i),.033,.02*sin(i)),RD,.6,6) for i in range(5)]
    P=[(.15*cos(a),.15*sin(a)) for a in(.5,2.6,4.7)]
    for i,(x,z) in enumerate(P):
        L(m,'ceramic',[(0,0),(.055,0),(.095,.022),(.093,.025),(.053,.006),(0,.006)],(x,.010,z),WP,28);ring(m,'gloss',.088,.0018,(x,.0325,z),IN,28,0)
        if i==0:[leaf(m,x+g.uniform(-.05,.05),.020+g.rand()*.02,z+g.uniform(-.05,.05),g.uniform(0,6.28),.07,.022,(.05,.20,.04),g.uniform(-.1,.4),'leafm') for _ in range(38)]
        elif i==1:
            for _ in range(11):b_(m,'matte',.034,.022,.030,x+g.uniform(-.045,.045),.030+g.rand()*.014,z+g.uniform(-.045,.045),(.74,.50,.20),.004)
            cY(m,'gloss',.066,.006,x,.022-(.006)/2,z,(.55,.09,.03),.07,20)
        else:
            for k in range(7):a=k*.9;T(m,'matte',[(x+.05*cos(a)-.03*sin(a),.034+.006*(k%3),z+.05*sin(a)+.03*cos(a)),(x+.05*cos(a)+.03*sin(a),.034+.006*(k%3),z+.05*sin(a)-.03*cos(a))],.013,8,(.58,.30,.10))
    for a in(1.55,3.65,5.75,.0):
        x,z=.235*cos(a),.235*sin(a);bowl(m,'ceramic',.052,.042,x,.010,z,WP,.004,18);L(m,'matte',[(0,.014),(.040,.014),(.046,.036),(.025,.052),(0,.056)],(x,.0,z),(.88,.86,.80),16)
        for s in(-.004,.004):rod(m,'oak',(x+s*3+.04,.056,z-.09),(x+s*3-.02,.056,z+.12),.0028,DW,5)
    return m
def pho():
    m=M();bowl(m,'ceramic',.10,.075,0,0,0,WP,.006,30);ring(m,'gloss',.0965,.002,(0,.0755,0),IN,30,0);cY(m,'gloss',.088,.005,0,.058-(.005)/2,0,(.42,.24,.09),.090,28);g=np.random.RandomState(8)
    for i in range(26):a=g.uniform(0,6.28);r=g.uniform(0,.05);T(m,'matte',[(r*cos(a)+.035*cos(a+t),.0615+.004*g.rand(),r*sin(a)+.035*sin(a+t)) for t in np.linspace(0,3,7)],.0026,4,(.86,.82,.74))
    for i in range(5):BW(m,'matte',.050,.004,.030,(-.025+.012*i,.068+.002*i,.02-.012*i),(.40,.16,.10),r=.0015)
    for i in range(26):leaf(m,g.uniform(-.055,.055),.066,g.uniform(-.055,.055),g.uniform(0,6.28),.016,.008,(.07,.28,.05),.3,'leafm')
    for i in range(5):T(m,'gloss',[(.03+.008*cos(t+i),.071+.001*i,-.035+.006*i+.008*sin(t+i)) for t in np.linspace(0,6.28,9)],.0014,4,RD)
    for s in(-.006,.006):rod(m,'oak',(-.12,.079,s+.03),(.13,.082,s*1.5+.05),.0028,DW,5)
    return m
def banh():   # filled baguettes on a plate
    m=M();L(m,'ceramic',[(0,0),(.09,0),(.14,.016),(.138,.019),(.088,.005),(0,.005)],(0,0,0),WP,30)
    for s in(-1,1):
        z=s*.048;C=(.66,.36,.11)
        for y,k in((.028,.62),(.050,.80)):
            P,F,U_=K_lathe([(0,-.118),(.010,-.114),(.022,-.098),(.030,-.066),(.032,0),(.030,.066),(.022,.098),(.010,.114),(0,.118)],18);P=np.array(P);Q_=np.stack([P[:,1],y+P[:,0]*k,z+P[:,2]],1);m.add('matte',Q_,np.array(F)[:,::-1],U_,np.tile(C,(len(P),1)))
        for i in range(4):b_(m,'matte',.022,.003,.020,-.066+.044*i,.0755,z,(.80,.52,.22),.001)
        for i in range(20):x=-.088+.0093*i;b_(m,'matte',.010,.007,.022,x,.041,z+.018,((.80,.30,.05),(.86,.84,.76),(.10,.34,.07),(.52,.20,.13))[i%4],.001)
    return m
def nem():   # fresh rice-paper rolls with a dip
    m=M();BW(m,'ceramic',.30,.012,.16,(0,.006,0),WP,r=.005)
    for i in range(5):
        x=-.115+.043*i;rod(m,'gloss',(x,.031,-.055),(x,.031,.055),.0185,(.80,.80,.74),14)
        for z,cc in((-.03,(.70,.24,.12)),(-.005,(.12,.36,.09)),(.025,(.70,.24,.12))):S(m,'matte',.011,(x,.0420,z),cc,.75,10)
    bowl(m,'ceramic',.032,.026,.112,.012,0,WP,.003,16);cY(m,'gloss',.026,.004,.112,.033-(.004)/2,0,(.32,.11,.03),None,16);return m
def hat():   # a pointed leaf hat with its chin ribbon, hanging on a peg
    m=M();n=16;R_,H=.205,.17;C=(.78,.66,.42)
    L(m,'jute',[(0,H),(.012,H-.006),(R_,0),(R_-.004,-.004),(.010,H-.014),(0,H-.010)],(0,0,0),C,40)
    for i in range(1,n):y=H*(1-i/n);T(m,'jute',[((R_*i/n+.0015)*cos(t),y,(R_*i/n+.0015)*sin(t)) for t in np.linspace(0,2*pi,33)],.0016,4,(.60,.46,.24))
    T(m,'satin' if 0 else 'cotton',[(-.09,.08,.0),(-.06,-.06,.05),(0,-.13,.06),(.06,-.06,.05),(.09,.08,0)],.005,5,(.62,.10,.22))
    o=M();o.merge(m,(0,0,0),0,1.0,pi/2);t=M();t.merge(o,(0,0,.012),0);cZ(t,'oak',.012,.05,0,.0,.0,DW,None,10) if 0 else None;return t
def lacq():   # a lacquer picture: lotus leaves and flowers in gold, red and eggshell white on black
    m=M();W,H=.62,.92;bx(m,'gloss',W,H,.022,0,-H/2,.011,(.012,.010,.010));frame_=[(W+.03,.022,0,-H/2-.022),(W+.03,.022,0,H/2)]
    for w,h,x,y in frame_:bx(m,'gloss',w,h,.034,x,y,.017,(.18,.02,.012))
    for s in(-1,1):bx(m,'gloss',.018,H,.034,s*(W/2+.006),-H/2,.017,(.18,.02,.012))
    z=.0225
    def poly(P,C,mat='gloss',dz=0):
        P=np.array([(x,y,z+dz) for x,y in P]);k=len(P);m.add(mat,P,np.array([[0,i,i+1] for i in range(1,k-1)]),np.zeros((k,2)),np.tile(C,(k,1)),np.tile((0,0,1.),(k,1)))
    GO=(.70,.46,.12);j=0
    for x,y,rx,ry,cc in((-.14,-.20,.15,.055,(.10,.16,.05)),(.13,-.27,.16,.06,(.34,.21,.04)),(.05,-.05,.13,.05,(.06,.12,.04)),(-.19,.06,.09,.04,(.34,.21,.04)),(.20,-.08,.08,.034,(.10,.16,.05))):
        j+=1;poly([(x+rx*cos(t)*(1+.05*sin(5*t)),y+ry*sin(t)) for t in np.linspace(0,2*pi,25)[:-1]],cc,dz=.0004*j)
        for t in np.linspace(0,2*pi,10)[:-1]:T(m,'brass',[(x,y,z+.0008+.0004*j),(x+rx*.9*cos(t),y+ry*.9*sin(t),z+.0008+.0004*j)],.0009,3,GO)
        T(m,'brass',[(x,y-ry,z+.0004),(x+.02,(y-.45)/2,z+.0004),(x,-.44,z+.0004)],.0018,4,GO)
    for x,y,r,cc in((-.06,.22,.085,(.62,.05,.035)),(.14,.12,.065,(.86,.80,.68)),(-.18,.28,.045,(.62,.05,.035)),(.10,.33,.040,(.86,.80,.68))):
        T(m,'brass',[(x,y-r*.3,z+.0004),(x+.015,y-.22,z+.0004),(x-.005,-.10,z+.0004)],.0018,4,GO)
        for k,a in enumerate((-1.15,1.15,-.75,.75,-.36,.36,0)):   # petals, the outer ones first
            d=np.array((sin(a),cos(a)));s=np.array((d[1],-d[0]));c=np.array((x,y-r*.35));poly([tuple(c),*(tuple(c+d*r*u+s*r*v) for u,v in((.45,.20),(.85,.19),(1.25,0),(.85,-.19),(.45,-.20)))],tuple(np.array(cc)*(.72+.05*k)),dz=.003+.0006*k)
    return m
def vase():
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.078,.015),(.10,.10),(.135,.24),(.125,.33),(.065,.40),(.050,.44),(.070,.48),(.064,.48),(.044,.44),(.03,.40),(0,.40)],(0,0,0),(.84,.85,.84),36)
    for y,r in((.022,.080),(.030,.0825),(.335,.122),(.352,.107),(.445,.0515),(.462,.0600)):ring(m,'gloss',r,.0016,(0,y,0),IN,36,0)
    for i in range(6):   # sprays of leaves painted in cobalt blue
        a=i*pi/3
        f=lambda da,y:(np.interp(y,[.015,.10,.24,.33],[.078,.10,.135,.125])+.0012)*np.array((cos(a+da),0,sin(a+da)))+np.array((0,y,0))
        T(m,'gloss',[f(.12*sin(t*4),.05+.27*t) for t in np.linspace(0,1,12)],.0018,4,IN)
        for t in np.linspace(.12,.95,7):
            for s in(-1,1):
                y=.05+.27*t;d=.12*sin(t*4);T(m,'gloss',[f(d,y),f(d+s*.10,y+.012),f(d+s*.17,y+.030)],.0030,4,IN)
    return m
def shut():   # a foot shuttlecock: rubber discs and a tuft of feathers
    m=M()
    for k in range(4):cY(m,'plast',.019,.0032,0,.002+k*.0036-(.0032)/2,0,((.62,.05,.04),(.85,.62,.06),(.06,.30,.12),(.62,.05,.04))[k],None,18)
    cY(m,'plast',.006,.022,0,.026-(.022)/2,0,WP,None,10)
    for i in range(4):
        a=i*pi/2+.3
        for s in(-1,1):leaf(m,0,.034,0,a+s*.12,.105,.036,((.80,.06,.10),(.90,.86,.80),(.80,.06,.10),(.95,.62,.10))[i],1.12,'cotton')
    return m
def rakt():   # two badminton rackets with a feather shuttlecock, on hooks
    m=M()
    for s in(-1,1):
        o=M();ring(o,'gloss',.105,.0045,(0,.20,0),(.55,.05,.04) if s<0 else (.05,.18,.45),32,pi/2);rod(o,'alu',(0,.095,0),(0,-.14,0),.0040,SS,8);rod(o,'cord',(0,-.14,0),(0,-.30,0),.013,WP,10)
        for k in range(-5,6):h=.105*sqrt(1-(k*.0185/.105)**2) if abs(k*.0185)<.105 else 0;rod(o,'cord',(k*.0185,.20-h,0),(k*.0185,.20+h,0),.0007,WP,3);rod(o,'cord',(-h,.20+k*.0185,0),(h,.20+k*.0185,0),.0007,WP,3)
        t=np.array([1.]);a=s*.30
        for mt,rows in o.p.items():
            for P,F,U,C,N in rows:P=np.asarray(P);Q_=np.stack([P[:,0]*cos(a)-P[:,1]*sin(a)+s*.03,P[:,0]*sin(a)+P[:,1]*cos(a),P[:,2]+.022+.012*s],1);m.p.setdefault(mt,[]).append((Q_,F,U,C,None))
    cZ(m,'oak',.009,.055,0,.088,.0275,DW,None,10);return m
def zith():   # a sixteen-string zither on its stand
    m=M();W=1.22;n=22;H=.66
    for i in range(n):
        x0=-W/2+W*i/n;x1=x0+W/n;w0=.27-.12*i/n;w1=.27-.12*(i+1)/n
        P=[];
        for x,w in((x0,w0),(x1,w1)):
            for k in range(7):t=-1+k/3;P.append((x,H+.10+.035*(1-t*t),t*w/2))
        P=np.array(P);F=[]
        for k in range(6):F+=[[k,k+1,k+8],[k,k+8,k+7]]
        m.add('oak',P,np.array(F),np.stack([P[:,2]*3,P[:,0]*2],1),np.tile((.66,.42,.19),(14,1)))
    m2=M()
    for s in(-1,1):   # sides, following the taper
        a=atan2(.06,W)*s;o=M();b_(o,'oak',hypot(W,.06),.085,.012,0,0,0,(.30,.12,.05),.002);m.merge(o,(0,H+.062,s*.105),a)
    bx(m,'oak',.014,.10,.27,-W/2,H+.02,0,(.30,.12,.05));bx(m,'oak',.014,.09,.15,W/2,H+.02,0,(.30,.12,.05));bx(m,'oak',W-.02,.010,.15,0,H+.02,0,(.30,.12,.05))
    for k in range(16):
        t=-1+2*(k+.5)/16;z0,z1=t*.125,t*.066;xb=.10-.025*k+.18;zb=z0+(z1-z0)*(xb+W/2)/W;rod(m,'steel',(-W/2+.06,H+.150,z0),(xb,H+.163,zb),.0008,SS,3);rod(m,'steel',(xb,H+.163,zb),(W/2-.05,H+.145,z1),.0008,SS,3)
        for e in(-1,1):rod(m,'oak',(xb,H+.161,zb),(xb+.004,H+.134,zb+e*.008),.0022,IV,4)
        cY(m,'oak',.004,.022,W/2-.06-.012*(k%4),H+.140-(.022)/2,z1,DW,None,6)
    for x in(-.42,.40):   # two trestles
        for s in(-1,1):rod(m,'oak',(x,0,s*.19),(x,H+.02,-s*.07),.014,DW,8)
        rod(m,'oak',(x,H*.32,-.11),(x,H*.32,.11),.010,DW,8)
    rod(m,'oak',(-.42,H*.32,0),(.40,H*.32,0),.010,DW,8);return m
def kum():   # a kumquat tree in a glazed pot
    m=M();L(m,'ceramic',[(0,0),(.13,0),(.19,.14),(.20,.27),(.215,.29),(.195,.29),(.18,.26),(0,.26)],(0,0,0),(.07,.16,.34),28);cY(m,'soil',.18,.01,0,.262-(.01)/2,0,SL,None,20);g=np.random.RandomState(5)
    rod(m,'bark' if 0 else 'oak',(0,.26,0),(.01,.55,0),.020,(.22,.15,.09),8)
    for i in range(9):a=i*2.4;h=.62+.05*i;r=.20*(1-i/14);rod(m,'oak',(0,.48+.02*i,0),(r*cos(a),h,r*sin(a)),.007,(.22,.15,.09),5)
    for i in range(420):
        t=g.rand()**.8;R_=.31*(1-t)**.75+.02;a=g.uniform(0,6.28);r=R_*g.uniform(.55,1);y=.46+.72*t;leaf(m,r*cos(a),y,r*sin(a),a+g.uniform(-.8,.8),.075,.030,tuple(np.array((.05,.17,.035))*g.uniform(.75,1.4)),g.uniform(-.3,.7),'leafm')
    for i in range(60):t=g.rand()**.8;R_=.31*(1-t)**.75+.03;a=g.uniform(0,6.28);S(m,'gloss',.017,(R_*cos(a),.45+.70*t,R_*sin(a)),(.92,.36,.02),1.15,8)
    return m
def drag():   # a dragon fruit cactus climbing a post in a big tub
    m=M();cY(m,'plast',.27,.36,0,.18-(.36)/2,0,(.04,.04,.045),.30,28);cY(m,'soil',.28,.01,0,.35-(.01)/2,0,SL,None,24);bx(m,'concr',.09,1.25,.09,0,.3,0,(.58,.57,.54));ring(m,'plast',.24,.022,(0,1.53,0),BK,28,0);[rod(m,'alu',(0,1.53,0),(.24*cos(a),1.53,.24*sin(a)),.007,SS,6) for a in(0,pi/2,pi,3*pi/2)]
    G_=(.09,.23,.07)
    def stem(P,w):   # three thin wings along a line
        P=np.array(P);n=len(P)
        for k in range(3):
            V=[];F=[]
            for i in range(n):
                t=P[min(i+1,n-1)]-P[max(i-1,0)];t/=np.linalg.norm(t);u=np.cross(t,(0,1,.13) if abs(t[1])<.9 else (1,0,.13));u/=np.linalg.norm(u);v=np.cross(t,u);a=k*2*pi/3;d=u*cos(a)+v*sin(a);V+=[P[i],P[i]+d*w*(1+.22*(i%2))]
            for i in range(n-1):a,b,c,e=2*i,2*i+1,2*i+3,2*i+2;F+=[[a,b,c],[a,c,e],[a,c,b],[a,e,c]]
            V=np.array(V);m.add('leafm',V,np.array(F),np.zeros((len(V),2)),np.tile(G_,(len(V),1)),np.tile((0,.9,.3),(len(V),1)))
    g=np.random.RandomState(2)
    for i in range(4):a=i*pi/2+pi/4;stem([(.10*cos(a+.25*sin(t*6)),.35+1.17*t,.10*sin(a+.25*sin(t*6))) for t in np.linspace(0,1,13)],.038)
    for i in range(13):
        a=i*2*pi/13;l=g.uniform(.5,.85);pts=[(.10*cos(a),1.50,.10*sin(a)),(.22*cos(a),1.60,.22*sin(a)),(.33*cos(a),1.54,.33*sin(a)),(.40*cos(a),1.38,.40*sin(a)),(.42*cos(a),1.54-l*.6,.42*sin(a)),(.42*cos(a),1.54-l,.42*sin(a))]
        q=np.array(pts);tt=np.linspace(0,5,15);stem(np.stack([np.interp(tt,range(6),q[:,j]) for j in range(3)],1),.034)
        if i%3==0:
            c=np.array(pts[-1])+(0,-.06,0);S(m,'gloss',.045,tuple(c),(.68,.03,.16),1.35,12)
            for k in range(12):b=k*2.4;leaf(m,c[0]+.038*cos(b),c[1]-.03+.006*k,c[2]+.038*sin(b),b,.055,.020,(.30,.40,.10) if k%2 else (.68,.05,.18),.6,'leafm')
    return m
def herb():   # herbs and greens in foam boxes, as on roofs all over town
    m=M();g=np.random.RandomState(9)
    for i,(x,cc,h,l,w) in enumerate(((-.50,(.07,.26,.05),.16,.07,.045),(0,(.20,.07,.13),.20,.07,.050),(.50,(.10,.33,.06),.24,.16,.018))):
        frame(m,.46,.34,0,.24,.028,(.86,.86,.83),'matte');bx(m,'matte',.44,.02,.32,x,0,0,(.86,.86,.83)) if 0 else None
        o=M();frame(o,.46,.34,0,.24,.028,(.86,.86,.83),'matte');bx(o,'matte',.42,.02,.30,0,.0,0,(.8,.8,.77));bx(o,'soil',.405,.17,.285,0,.02,0,SL,0)
        for _ in range(130):leaf(o,g.uniform(-.17,.17),.19+h*g.rand(),g.uniform(-.11,.11),g.uniform(0,6.28),l,w,tuple(np.array(cc)*g.uniform(.7,1.3)),g.uniform(.1,1.2),'leafm')
        m.merge(o,(x,0,0),0) if x else m.merge(o,(x,0,0),0)
    return m
def pump():   # a small electric water pump on a concrete foot, its pipes going into the wall behind
    m=M();bx(m,'concr',.42,.10,.26,0,0,.02,(.55,.54,.52));cX(m,'gloss',.085,.24,-.06,.20,.02,(.05,.20,.42),None,24);[ring(m,'gloss',.086,.006,(0,0,0),(.05,.20,.42),24,pi/2) for _ in range(0)];cX(m,'gloss',.080,.10,.12,.20,.02,(.05,.20,.42),None,24);bx(m,'plast',.10,.06,.09,-.06,.275,.02,BK)
    for y,z in((.36,.02),(.20,.02)):pass
    T(m,'plast',[(.12,.28,.02),(.12,.46,.02),(.12,.50,-.02),(.12,.50,-.16)],.017,8,WP);T(m,'plast',[(.17,.20,.02),(.24,.20,.02),(.26,.20,-.02),(.26,.20,-.16)],.017,8,WP);cY(m,'brass',.012,.05,.12,.40-(.05)/2,.02,BR);return m
def rack():   # shoes by the door on a slatted rack
    m=M()
    for s in(-1,1):bx(m,'oak',.03,.62,.28,s*.38,0,0,WP)
    for y in(.10,.34,.58):
        for z in(-.10,-.035,.03,.095):bx(m,'oak',.74,.012,.045,0,y,z,WP)
    cols=((.10,.10,.12),(.50,.30,.16),(.10,.20,.42),(.62,.08,.07),(.74,.70,.62),(.06,.24,.14))
    for k,y in enumerate((.112,.352)):
        for i in range(3):
            x=-.25+.25*i;cc=cols[k*3+i]
            for s in(-1,1):BW(m,'plast',.085,.022,.25,(x+s*.048,y+.011,0),cc,r=.010);T(m,'plast',[(x+s*.048-.036,y+.022,.05),(x+s*.048,y+.052,.02),(x+s*.048+.036,y+.022,.05)],.007,5,tuple(np.array(cc)*.6))
    return m
_h='vietnam vietnamese hanoi tube house '
add12('Hanoi tube house','Seating',[('hn_sof','Settee of polished wood','sofa bench wooden living room '+_h,lambda:bench(1.86),_rw),('hn_arm','Armchair of polished wood','chair wooden living room '+_h,lambda:bench(.74),_rw),
 ('hn_stl','Plastic stool','stool stackable street food kitchen '+_h,stl,['#c8322c','#2f6fb0','#3f8a56','#e0b23a']),('hn_stk','Stack of plastic stools','stools stackable '+_h,stk,['#c8322c','#2f6fb0','#3f8a56','#e0b23a'])])
add12('Hanoi tube house','Tables',[('hn_tab','Low table with a glass top','coffee tea table '+_h,ltab,_rw),('hn_din','Folding table of polished steel','round dining kitchen table '+_h,din,_1)])
add12('Hanoi tube house','Beds',[('hn_bed','Wooden bed with a sedge mat','double bed cool summer mat '+_h,lambda:pbed(1.62),_rw),('hn_be1','Single bed with a sedge mat','single bed child cool summer mat '+_h,lambda:pbed(1.02),_rw)])
add12('Hanoi tube house','Storage',[('hn_war','Wardrobe with a mirror door','closet clothes '+_h,war,_rw),('hn_cab','Dish cabinet of aluminum and glass','cupboard kitchen bowls plates '+_h,cab,_1),('hn_rck','Shoe rack with sandals','shoes slippers entrance '+_h,rack,_rw)])
add12('Hanoi tube house','Heating and cooling',[('hn_fan','Standing fan with blue blades','electric fan cooling '+_h,fan,_1)])
add12('Hanoi tube house','Heating and cooling',[('hn_wfn','Wall fan with pull cords','electric fan cooling '+_h,wfan,_1)],'w')
add12('Hanoi tube house','Kitchen',[('hn_hob','Two gas burners','stove cooker cooktop '+_h,hob,_1)])
add12('Hanoi tube house','Food',[('hn_phi','Coffee dripping from a metal filter','phin ca phe condensed milk '+_h,phin,_1),('hn_tra','Family meal on a round tray','mam com rice greens tofu fish sauce dinner '+_h,tray,_1),('hn_pho','Bowl of beef noodle soup','pho noodles soup '+_h,pho,_1),('hn_ban','Filled baguettes','banh mi sandwich '+_h,banh,_1),('hn_nem','Rice-paper rolls with a dip','goi cuon summer rolls shrimp herbs '+_h,nem,_1)])
add12('Hanoi tube house','Little things',[('hn_vas','Blue and white vase from a pottery village','vase cobalt ceramic '+_h,vase,_1)])
add12('Hanoi tube house','Wall art',[('hn_hat','Pointed leaf hat on a peg','non la hat palm leaf sun rain '+_h,hat,_1),('hn_lac','Lacquer picture of lotus flowers','lacquer painting gold red eggshell '+_h,lacq,_1),('hn_rkt','Badminton rackets on a hook','badminton rackets sport '+_h,rakt,_1)],'w')
add12('Hanoi tube house','Outdoor sports',[('hn_shu','Foot shuttlecock','da cau jianzi kick shuttlecock game '+_h,shut,_1)])
add12('Hanoi tube house','Music',[('hn_zit','Sixteen-string zither','dan tranh zither strings music '+_h,zith,_1)])
add12('Hanoi tube house','Plants',[('hn_kum','Kumquat tree in a blue pot','citrus tree fruit '+_h,kum,_1),('hn_drg','Dragon fruit on a post','cactus pitaya fruit '+_h,drag,_1),('hn_hrb','Herbs and greens in foam boxes','vegetable garden roof herbs '+_h,herb,_1)])
add12('Hanoi tube house','Workshop',[('hn_pmp','Small water pump','pump water pipes '+_h,pump,_1)])
KIT2+=KIT12[K137:]
import opener;opener.OWN['hn_cab']=lambda:cab(1)
