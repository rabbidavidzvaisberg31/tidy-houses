"""Kitchen, bathroom, closet and laundry pieces. Metres, front faces +Z. 'front' = cabinet fronts, 'ctop' = worktops (both can be refinished)"""
import numpy as np; from make import *; from math import pi
import make as _K
def B(m,mat,w,h,d,c,C=(1,1,1),**k):
    if k.get('r',.006)<=.009:k.setdefault('rs',1);k['seg']=9
    return _K.B(m,mat,w,h,d,c,C,**k)
def bar(m,x,y,z,l,vert=False,mat='brass',o=.03,r=.005):   # a pull handle
    a=(lambda t,q:(x,y+t,z+q)) if vert else (lambda t,q:(x+t,y,z+q))
    tube(m,mat,[a(-l/2,o),a(0,o),a(l/2,o)],r,10)
    for s in(-1,1):tube(m,mat,[a(s*(l/2-.012),0),a(s*(l/2-.012),o/2),a(s*(l/2-.012),o)],r*.8,8)
def plate(m,mat,w,h,x,y,z,g=.003,sh=False,t=.02):
    if not sh:B(m,mat,w-g,h-g,t,(x,y,z),r=.002,seg=.2);return
    f=.055
    for s in(-1,1):B(m,mat,f,h-g,t,(x+s*(w/2-g/2-f/2),y,z),r=.0015,seg=.2);B(m,mat,w-g-2*f,f,t,(x,y+s*(h/2-g/2-f/2),z),r=.0015,seg=.2)
    _K.B(m,mat,w-g-2*f-.0006,h-g-2*f-.0006,t*.45,(x,y,z-t*.2),r=.001,rs=1,seg=.06)
def door(m,w,h,x,y,z,hinge,open_,pull='v',py=.0,sh=True,mat='front',a=1.75):   # cabinet door on a hinge at its left (-1) or right (1)
    d=M();plate(d,mat,w,h,-hinge*w/2,0,0,sh=sh)
    if pull=='v':bar(d,-hinge*(w-.04),py,.01,.14,True)
    m.merge(d,(x+hinge*w/2,y,z),ry=(hinge*a) if open_ else 0)
def carc(m,w,h,d,y0,shelves=(),t=.018,back=True,mat='white',top=True):
    for s in(-1,1):B(m,mat,t,h,d,(s*(w/2-t/2),y0+h/2,0),r=.001,seg=.2)
    B(m,mat,w-2*t,t,d,(0,y0+t/2,0),r=.001,seg=.2)
    if top:B(m,mat,w-2*t,t,d,(0,y0+h-t/2,0),r=.001,seg=.2)
    if back:B(m,mat,w-2*t,h,.006,(0,y0+h/2,-d/2+.003),r=.001,seg=.2)
    for y in shelves:B(m,mat,w-2*t-.002,t,d-.03,(0,y,-.01),r=.001,seg=.2)
def top(m,w,d,y=.9,t=.03,hole=None,mat='ctop',ov=.02,back=0):
    z0,z1=-d/2,d/2+ov
    if not hole:B(m,mat,w,t,z1-z0,(0,y-t/2,(z0+z1)/2),r=.0025,seg=.15);return
    a,b,c,e=hole
    for x0,x1,p,q in((-w/2,a,z0,z1),(b,w/2,z0,z1),(a,b,z0,c),(a,b,e,z1)):
        P,F,U=box(x1-x0,t,q-p,r=.0022,seg=.15);C=np.array([(x0+x1)/2,y-t/2,(p+q)/2]);P=P+C;N=np.abs(smooth(P,F));U=np.where((N[:,1]>.5)[:,None],P[:,[0,2]],np.where((N[:,2]>.5)[:,None],P[:,[0,1]],P[:,[2,1]]));m.add(mat,P,F,U)
def basin(m,mat,a,b,c,e,y,dp,t=.004,r=.03):   # open box sunk below the worktop
    w,d=b-a,e-c;x,z=(a+b)/2,(c+e)/2;B(m,mat,w+.02,t,d+.02,(x,y-dp,z),r=.001,seg=.2)
    for s in(-1,1):B(m,mat,t,dp,d+.02,(x+s*(w/2+t/2),y-dp/2,z),r=.001,seg=.2);B(m,mat,w+.02,dp,t,(x,y-dp/2,z+s*(d/2+t/2)),r=.001,seg=.2)
    cyl(m,'alu',.035,.004,(x,y-dp+t/2,z));cyl(m,'black',.016,.002,(x,y-dp+t/2+.0035,z))
def tap(m,x,y,z,h=.34,reach=.2,mat='brass'):
    cyl(m,mat,.024,.012,(x,y,z));tube(m,mat,curve([(x,y,z),(x,y+h*.6,z),(x,y+h*.92,z+reach*.18),(x,y+h,z+reach*.5),(x,y+h*.9,z+reach*.9),(x,y+h*.72,z+reach)],8),.0115,16);tube(m,mat,[(x+.02,y+.05,z),(x+.045,y+.055,z),(x+.10,y+.075,z)],.006,10)
def kick(m,w,d,h=.1):B(m,'front',w,h,.018,(0,h/2,d/2-.07),r=.001,seg=.2);B(m,'white',w-.01,.01,d-.08,(0,h-.005,-.03),r=.001,seg=.3)
def base(w=.6,o=False,D=.6):
    m=M();kick(m,w,D);carc(m,w,.77,D-.02,.1,(.46,),top=False);top(m,w,D)
    if w<.7:door(m,w,.77,0,.485,D/2,-1,o,py=.27)
    else:
        for s in(-1,1):door(m,w/2,.77,s*w/4,.485,D/2,s,o,py=.27)
    return m
def drawb(w=.6,o=False,D=.6,ys=((.1,.33),(.43,.25),(.68,.19)),pull=(.42,.30,.18),tp=True):
    m=M();kick(m,w,D);t=.018
    for s in(-1,1):B(m,'white',t,.77,D-.02,(s*(w/2-t/2),.485,0),r=.001,seg=.2)
    B(m,'white',w-2*t,.77,.006,(0,.485,-D/2+.005),r=.001,seg=.2)
    if tp:top(m,w,D)
    for (y,h),q in zip(ys,pull):
        dz=q if o else 0;plate(m,'front',w,h,0,y+h/2,D/2+dz,sh=h>.24);bar(m,0,y+h-.05 if h>.24 else y+h/2,D/2+.01+dz,min(.3,w*.45));iw=w-2*t-.024;hh=h-.06
        for s in(-1,1):B(m,'oak',.012,hh,D-.06,(s*(iw/2),y+.02+hh/2,dz-.02),r=.001,seg=.2)
        B(m,'oak',iw,hh,.012,(0,y+.02+hh/2,dz-D/2+.02),r=.001,seg=.2);B(m,'oak',iw,.01,D-.06,(0,y+.028,dz-.02),r=.001,seg=.2)
    return m
def sinkb(w=.9,o=False,D=.6):
    m=M();kick(m,w,D);carc(m,w,.77,D-.02,.1,(),top=False);h=(-.31,.31,-.17,.21);top(m,w,D,hole=h);basin(m,'ceramic',*h,.872,.2)
    for s in(-1,1):door(m,w/2,.77,s*w/4,.485,D/2,s,o,py=.27)
    tap(m,0,.9,-.225,.36,.2);return m
def upper(w=.6,h=.75,D=.33,o=False,glass=False):
    m=M();carc(m,w,h,D,0,(h*.34,h*.67))
    if w<.7:door(m,w,h,0,h/2,D/2+.01,-1,o,py=-h/2+.12)
    else:
        for s in(-1,1):door(m,w/2,h,s*w/4,h/2,D/2+.01,s,o,py=-h/2+.12)
    return m
def island(w=2.2,D=.95):
    m=M();B(m,'ctop',.04,.87,D,(-w/2+.02,.435,0),r=.002,seg=.15);B(m,'ctop',.04,.87,D,(w/2-.02,.435,0),r=.002,seg=.15);top(m,w,D,y=.91,t=.04,ov=0);d=.58;z=D/2-d/2-.01
    q=M();n=4;W=w-.08;kick(q,W,d)
    for i in range(n+1):B(q,'front' if i in(0,n) else 'white',.018,.77,d,(-W/2+.009+(W-.018)*i/n,.485,0),r=.001,seg=.2)
    B(q,'front',W,.87,.018,(0,.435,-d/2),r=.001,seg=.2)
    for y in(.11,.36,.61):B(q,'oak',W-.03,.018,d-.03,(0,y,0),r=.001,seg=.2)
    return m.merge(q,(0,0,z))
def range_():
    m=M();w,D=.76,.64;B(m,'enamel',w,.86,D-.04,(0,.45,-.01),r=.004,seg=.2);B(m,'black',w,.012,D,(0,.897,.0),r=.003,seg=.2)
    for x,z,r in((-.2,-.14,.09),(.2,-.14,.075),(-.2,.14,.075),(.2,.14,.10)):
        cyl(m,'black',r*.35,.012,(x,.903,z));a=np.linspace(0,2*pi,33);tube(m,'black',np.stack([r*np.cos(a),0*a,r*np.sin(a)],1),.006,8,c=(x,.925,z))
        for k in range(4):t=k*pi/2+pi/4;tube(m,'black',[(x+r*1.25*np.cos(t),.905,z+r*1.25*np.sin(t)),(x+r*1.1*np.cos(t),.925,z+r*1.1*np.sin(t)),(x+r*.4*np.cos(t),.925,z+r*.4*np.sin(t))],.005,8)
    B(m,'enamel',w-.004,.11,.03,(0,.825,D/2-.02),r=.004,seg=.2)
    for i in range(5):cyl(m,'brass',.019,.028,(-.28+.14*i,.825,D/2-.007),rx=pi/2)
    B(m,'enamel',w-.006,.52,.035,(0,.49,D/2-.02),r=.005,seg=.2);B(m,'gloss',w-.2,.28,.004,(0,.46,D/2-.002),(.02,.02,.022),r=.001,seg=.4);bar(m,0,.71,D/2-.004,w-.12,mat='brass',o=.045,r=.009);B(m,'enamel',w-.006,.16,.035,(0,.135,D/2-.02),r=.005,seg=.2);return m
def hood():
    m=M();u,v,F=grid(1,1);w,d=.76,.5
    B(m,'front',w,.09,d,(0,.045,d/2),r=.003,seg=.2);pts=[]
    P=np.array([[-w/2,.09,0],[w/2,.09,0],[w/2,.09,d],[-w/2,.09,d],[-.17,.42,0],[.17,.42,0],[.17,.42,.28],[-.17,.42,.28]],float)
    for a,b,c,e in((3,2,6,7),(2,1,5,6),(0,3,7,4)):
        Q=P[[a,b,c,e]];o=Q[0];x=(Q[1]-Q[0])/np.linalg.norm(Q[1]-Q[0]);n=np.cross(Q[1]-Q[0],Q[3]-Q[0]);n/=np.linalg.norm(n);y=np.cross(n,x);m.add('front',Q,np.array([[0,1,2],[0,2,3]]),np.stack([(Q-o)@x,(Q-o)@y],1),(1,1,1),np.tile(n,(4,1)))
    B(m,'front',.34,.55,.28,(0,.69,.14),r=.002,seg=.2);B(m,'black',w-.1,.004,d-.1,(0,.0,d/2),r=.001,seg=.4);[B(m,'glow',.07,.004,.045,(s*.22,-.003,d-.14),r=.0015,seg=.4) for s in(-1,1)];return m
def fridge(o=False):
    m=M();w,h,D=.9,1.8,.68;t=.03;mat='enamel'
    for s in(-1,1):B(m,mat,t,h-.03,D,(s*(w/2-t/2),h/2+.015,0),r=.003,seg=.25)
    B(m,mat,w,t,D,(0,h-t/2,0),r=.003,seg=.25);B(m,mat,w-.02,h-.04,t,(0,h/2+.015,-D/2+t/2),r=.002,seg=.3);B(m,'black',w-.04,.03,D-.08,(0,.015,-.02),r=.002)
    B(m,mat,w-2*t,.04,D-.02,(0,.66,-.0),r=.002,seg=.25);B(m,'white',w-2*t,.02,D-.05,(0,.05,0),r=.002,seg=.25)
    if o:
        import opener as _o;_o.coldin(m,[-w/2+t,w/2-t,.682,h-t],-D/2+t,D/2-.004)
    for y in(.95,1.22,1.49) if not o else ():B(m,'clear',w-2*t-.01,.008,D-.14,(0,y,-.05),r=.002,seg=.4);B(m,'white',w-2*t-.01,.022,.012,(0,y,D/2-.125),r=.003,seg=.3)
    for s in(-1,1):
        d=M();W=w/2-.003;B(d,mat,W,1.125,.055,(-s*W/2,0,0),r=.007,seg=.25)
        bar(d,-s*(W-.05),0,.027,.6,True,'alu',.045,.009)
        if o:_o.coldleaf(d,[-s*W/2-W/2,-s*W/2+W/2,-.55,.55],-.0275)
        m.merge(d,(s*w/2,1.235,D/2+.03),ry=s*1.75 if o else 0)
    B(m,mat,w-.004,.63,.055,(0,.345,D/2+.03+(.36 if o else 0)),r=.007,seg=.25);bar(m,0,.6,D/2+.057+(.36 if o else 0),.6,mat='alu',o=.045,r=.009)
    if o:
        for s in(-1,1):B(m,'white',.01,.26,.4,(s*(w/2-.06),.32,D/2+.16),r=.002,seg=.3)
        B(m,'white',w-.12,.01,.42,(0,.2,D/2+.16),r=.002,seg=.3)
    return m
def dishw():
    m=M();kick(m,.6,.6);carc(m,.6,.77,.58,.1,(),top=False);top(m,.6,.6);plate(m,'enamel',.6,.77,0,.485,.3);B(m,'black',.594,.05,.004,(0,.84,.3115),r=.001);bar(m,0,.765,.31,.46,mat='alu',o=.04,r=.008);return m
def pantry(o=False,w=.9,h=2.2,D=.58):
    m=M();kick(m,w,D);carc(m,w,h-.1,D-.02,.1,(.5,.84,1.18,1.52,1.86),mat='white');
    for s in(-1,1):door(m,w/2,h-.1,s*w/4,.1+(h-.1)/2,D/2,s,o,py=-.05)
    return m
def pshelf(w=1.2,h=2.1,D=.4):
    m=M();n=6
    for s in(-1,1):
        for z in(-1,1):B(m,'black',.022,h,.022,(s*(w/2-.011),h/2,z*(D/2-.011)),r=.002,seg=.4)
    for i in range(n):B(m,'oak',w-.01,.024,D-.004,(0,.12+i*(h-.16)/(n-1),0),r=.002,seg=.2,uvrot=True)
    return m
def wardrobe(o=False,w=1.2,h=2.25,D=.6):
    m=M();carc(m,w,h,D-.02,0,(.24,1.92),mat='front');tube(m,'brass',[(-w/2+.018,1.78,0),(0,1.78,0),(w/2-.018,1.78,0)],.013,16)
    for s in(-1,1):door(m,w/2,h,s*w/4,h/2,D/2,s,o,py=-.1)
    return m
def closet(w=1.8,h=2.25,D=.5):   # open closet system: shelves in the middle, rails either side
    m=M();t=.02;f='front';xs=(-w/2+t/2,-.26,.26,w/2-t/2)
    for x in xs:B(m,f,t,h,D,(x,h/2,0),r=.0015,seg=.2)
    B(m,f,w,.006,.006,(0,.1,-D/2+.003),r=.001);B(m,f,w,h,.01,(0,h/2,-D/2+.005),r=.001,seg=.2);B(m,f,w,t,D,(0,h-t/2,0),r=.001,seg=.2)
    for y in(.08,.42,.76,1.10,1.44,1.84):B(m,f,.5,t,D-.01,(0,y,0),r=.001,seg=.2)
    for s in(-1,1):
        c=s*(w/4+.13-.005);W=w/2-.26-t
        for y in(.08,1.84):B(m,f,W,t,D-.01,(c,y,0),r=.001,seg=.2)
        tube(m,'brass',[(c-W/2,1.7,0),(c,1.7,0),(c+W/2,1.7,0)],.013,16)
    return m
def washer(dry=False):
    m=M();B(m,'enamel',.6,.85,.6,(0,.425,0),r=.012,seg=.15);a=np.linspace(0,2*pi,49);c=np.stack([.17*np.cos(a),.17*np.sin(a),0*a],1);tube(m,'alu' if not dry else 'white',c,.022,14,c=(0,.42,.305));P,F,U=lathe([(0,.03),(.06,.028),(.12,.018),(.155,.0)][::-1],40);m.merge(M().add('gloss',P,F,U,(.03,.035,.045)),(0,.42,.302),rx=pi/2)
    B(m,'white',.58,.1,.006,(0,.775,.301),r=.002,seg=.3);cyl(m,'alu',.028,.022,(.0,.775,.303),rx=pi/2);B(m,'black',.13,.035,.003,(.17,.775,.305),r=.001);B(m,'alu',.15,.05,.004,(-.18,.775,.304),r=.002);return m
def vanity(w=1.2,o=False):
    m=M();D=.52;h=(-.24,.24,-.13,.17);top(m,w,D,y=.86,t=.03,hole=h);basin(m,'ceramic',*h,.832,.13);t=.018
    for s in(-1,1):B(m,'front',t,.55,D-.02,(s*(w/2-t/2),.555,0),r=.001,seg=.2)
    B(m,'front',w,t,D-.02,(0,.28,0),r=.001,seg=.2);B(m,'white',w-.04,.54,.006,(0,.555,-D/2+.005),r=.001,seg=.2)
    for i,s in enumerate((-1,0,1)):
        W=(w-.0)/3
        if s:
            for k,(y,hh) in enumerate(((.29,.27),(.56,.27))):
                dz=(.28 if k==0 else .16) if o else 0;plate(m,'front',W,hh,s*W,y+hh/2,D/2+dz,sh=True);bar(m,s*W,y+hh/2,D/2+.01+dz,.13)
                for q in(-1,1):B(m,'oak',.012,hh-.08,D-.07,(s*W+q*(W/2-.025),y+.02+(hh-.08)/2,dz-.02),r=.001,seg=.2)
                B(m,'oak',W-.05,.01,D-.07,(s*W,y+.025,dz-.02),r=.001,seg=.2);B(m,'oak',W-.05,hh-.08,.012,(s*W,y+.02+(hh-.08)/2,dz-D/2+.03),r=.001,seg=.2)
        else:plate(m,'front',W,.54,0,.56,D/2,sh=True)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'brass',.013,.28,(x*(w/2-.05),0,z*(D/2-.05)))
    tap(m,0,.86,-.2,.2,.13);return m
def tub():
    m=M();n=72;a=np.linspace(0,2*pi,n+1);sup=lambda A,B_:np.stack([A*np.sign(np.cos(a))*np.abs(np.cos(a))**.78,B_*np.sign(np.sin(a))*np.abs(np.sin(a))**.78],1)
    prof=[(.62,.27,0,1),(.68,.31,.02,1),(.74,.345,.25,1),(.80,.375,.5,1),(.835,.395,.575,1),(.84,.4,.59,1),(.835,.396,.602,1),(.815,.376,.604,1),(.80,.36,.595,1),(.76,.335,.45,1),(.70,.30,.25,1),(.62,.25,.14,1),(.45,.17,.11,1),(.02,.01,.105,1)]
    P=np.concatenate([np.stack([sup(A,b)[:,0],np.full(n+1,y),sup(A,b)[:,1]],1) for A,b,y,_ in prof]);u,v,F=grid(n,len(prof)-1);m.add('ceramic',P,F[:,::-1],np.stack([u*4,v*2],1));cyl(m,'brass',.025,.004,(0,.107,0))
    tube(m,'brass',curve([(-.0,0,-.47),(0,.5,-.47),(0,.88,-.47),(0,.98,-.42),(0,.98,-.32),(0,.9,-.26)],8),.014,16);cyl(m,'brass',.045,.012,(0,0,-.47));tube(m,'brass',[(.0,.72,-.47),(.05,.72,-.47),(.09,.75,-.47)],.007,10);return m
def toilet():
    m=M();n=48;a=np.linspace(0,2*pi,n+1);oval=lambda w,l,c:np.stack([w*np.sin(a),0*a,c+l*np.cos(a)*np.where(np.cos(a)>0,1.12,.9)],1);R=[(.115,.2,-.03,0),(.115,.2,-.03,.02),(.11,.19,-.03,.12),(.14,.21,.0,.26),(.178,.225,.02,.36),(.182,.23,.02,.385),(.17,.215,.02,.392),(.13,.17,.03,.385),(.11,.15,.03,.33),(.07,.1,.02,.23),(.01,.01,.0,.2)]
    u,v,F=grid(n,len(R)-1);m.add('ceramic',np.concatenate([oval(w,l,c)+[0,y,0] for w,l,c,y in R]),F,np.stack([u,v],1))
    L=[(.0,.0,.02,.4),(.178,.226,.02,.4),(.185,.233,.02,.405),(.185,.233,.02,.42),(.178,.226,.02,.426),(0,0,.02,.43)];u,v,F=grid(n,len(L)-1);m.add('white',np.concatenate([oval(w,l,c)+[0,y,0] for w,l,c,y in L]),F,np.stack([u,v],1))
    B(m,'ceramic',.38,.4,.17,(0,.58,-.27),r=.025,seg=.08);B(m,'ceramic',.4,.03,.19,(0,.79,-.27),r=.01,seg=.1);cyl(m,'brass',.02,.008,(0,.805,-.27));B(m,'ceramic',.22,.38,.16,(0,.2,-.24),r=.03,seg=.08);return m
def shower(w=1.0,D=1.0,h=2.05):
    m=M();B(m,'ceramic',w,.05,D,(0,.025,0),r=.008,seg=.2);cyl(m,'alu',.045,.004,(0,.05,0));B(m,'clear',.008,h-.05,D-.02,(w/2-.012,.05+(h-.05)/2,0),r=.001,seg=.5)
    B(m,'clear',w*.45,h-.05,.008,(w*.275-.005,.05+(h-.05)/2,D/2-.012),r=.001,seg=.5)
    for a in((w/2-.012,D/2-.012),(w/2-.012,-D/2+.012),(w*.05,D/2-.012)):B(m,'brass',.016,h-.04,.016,(a[0],.05+(h-.05)/2,a[1]),r=.002,seg=.5)
    B(m,'brass',.016,.016,D,(w/2-.012,h,0),r=.002,seg=.5);B(m,'brass',w*.46,.016,.016,(w*.275,h,D/2-.012),r=.002,seg=.5)
    tube(m,'brass',curve([(-w/2+.03,1.0,-D/2+.04),(-w/2+.03,1.0,-D/2+.04+.0),(-w/2+.03,2.1,-D/2+.04),(-w/2+.06,2.2,-D/2+.06),(-w/2+.2,2.22,-D/2+.2),(-w/2+.28,2.2,-D/2+.28)],8),.011,14);cyl(m,'brass',.11,.012,(-w/2+.28,2.17,-D/2+.28),n=40);cyl(m,'brass',.035,.03,(-w/2+.03,1.0,-D/2+.02),rx=pi/2);return m
def towbar(w=.6):
    m=M();tube(m,'brass',[(-w/2,0,.07),(0,0,.07),(w/2,0,.07)],.009,14)
    for s in(-1,1):tube(m,'brass',[(s*(w/2-.02),0,0),(s*(w/2-.02),0,.035),(s*(w/2-.02),0,.07)],.008,12);cyl(m,'brass',.022,.008,(s*(w/2-.02),0,0),rx=pi/2)
    return m
def widemirror(w=1.1,h=.8):
    m=M();B(m,'mirror',w,h,.006,(0,0,.018),r=.002,seg=2);f=.018
    for s in(-1,1):B(m,'brass',f,h+2*f,.028,(s*(w/2+f/2),0,.014),r=.003,seg=.4);B(m,'brass',w,f,.028,(0,s*(h/2+f/2),.014),r=.003,seg=.4)
    return m
def dtable(w=2.0,D=.95):
    m=M();B(m,'oak',w,.036,D,(0,.732,0),r=.006,seg=.15,uvrot=True)
    for x in(-1,1):
        for z in(-1,1):cyl(m,'oak',.022,.714,(x*(w/2-.12),0,z*(D/2-.12)),r2=.034)
    B(m,'oak',w-.3,.06,.022,(0,.684,D/2-.12),r=.002);B(m,'oak',w-.3,.06,.022,(0,.684,-D/2+.12),r=.002);return m
def dchair():
    m=M();B(m,'linen',.45,.06,.44,(0,.455,.01),r=.028,seg=.05,puff=.012,wr=.002);B(m,'oak',.44,.03,.43,(0,.415,.01),r=.006)
    for x in(-1,1):tube(m,'oak',curve([(x*.2,0,.2),(x*.195,.22,.19),(x*.19,.42,.18)],6),.015,12);tube(m,'oak',curve([(x*.2,0,-.23),(x*.2,.42,-.19),(x*.2,.62,-.2),(x*.19,.80,-.245)],8),.015,12)
    u,v,F=grid(20,6);t=(u-.5)*2;P=np.stack([t*.215,.66+v*.17,-.205-.03*v-.035*(1-t*t)],1);m.add('oak',np.concatenate([P,P-[0,0,.018]]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([v*.17,u*.43],1)]*2));return m
def bstool():
    m=M();P,F,U=lathe(curve([(0,.0),(.15,.0),(.175,.012),(.18,.03),(.165,.045),(0,.05)],5),44);m.merge(M().add('linen',P,F,P[:,[0,2]]),(0,.62,0))
    for k in range(4):a=k*pi/2+pi/4;tube(m,'black',[(.2*np.cos(a),0,.2*np.sin(a)),(.165*np.cos(a),.31,.165*np.sin(a)),(.13*np.cos(a),.62,.13*np.sin(a))],.011,12)
    a=np.linspace(0,2*pi,41);tube(m,'black',np.stack([.178*np.cos(a),0*a+.22,.178*np.sin(a)],1),.008,8);return m
def bench():
    m=M();B(m,'oak',1.2,.035,.38,(0,.435,0),r=.004,seg=.15,uvrot=True);B(m,'oak',1.12,.02,.34,(0,.16,0),r=.002,seg=.15,uvrot=True)
    for x in(-1,1):B(m,'oak',.03,.42,.36,(x*.55,.21,0),r=.003,seg=.15)
    return m
def lounger():
    m=M()
    for z in(-1,1):tube(m,'oak',[(-.95,.27,z*.3),(0,.27,z*.3),(.95,.27,z*.3)],.02,12)
    for x in(-.8,.8):
        for z in(-1,1):cyl(m,'oak',.02,.27,(x,0,z*.3))
    B(m,'canvas',1.25,.08,.62,(.32,.33,0),r=.035,seg=.07,puff=.015,wr=.003);B(m,'canvas',.75,.08,.62,(-.6,.5,0),rz=-.55,r=.035,seg=.07,puff=.015,wr=.003);return m
def plates(n=6,r=.13,cup=False):
    m=M()
    for i in range(n):P,F,U=lathe([(0,.0),(r*.55,0),(r*.6,.004),(r*.97,.018),(r,.021),(r*.97,.024),(r*.6,.010),(0,.007)][::1],56);m.merge(M().add('ceramic',P,F,U),(.001*np.sin(i*9),i*.0085,.001*np.cos(i*7)))
    return m
def bowls(n=4):
    m=M()
    for i in range(n):P,F,U=lathe(curve([(0,.004),(.035,.0),(.06,.018),(.078,.055),(.08,.06),(.077,.06),(.056,.022),(.03,.008),(0,.007)],4),44);m.merge(M().add('ceramic',P,F,U),(0,i*.02,0))
    return m
def glass():
    m=M();P,F,U=lathe([(0,0),(.032,0),(.034,.003),(.037,.118),(.036,.12),(.0345,.118),(.0315,.01),(0,.009)],36);return m.add('clear',P,F,U)
def pan():
    m=M();P,F,U=lathe([(0,0),(.10,0),(.108,.006),(.13,.045),(.127,.046),(.104,.009),(0,.006)],48);m.add('black',P,F,U);tube(m,'black',curve([(0,.036,.125),(0,.05,.18),(0,.058,.28),(0,.056,.33)],6),.0095,12);return m
def pot():
    m=M();P,F,U=lathe([(0,0),(.10,0),(.105,.005),(.105,.12),(.108,.123),(.108,.126),(0,.14)],52);m.add('enamel',P,F,U,(1,1,1),flat(P,F));cyl(m,'brass',.016,.02,(0,.136,0))
    for s in(-1,1):tube(m,'enamel',curve([(s*.1,.09,-.035),(s*.135,.092,-.03),(s*.142,.092,0),(s*.135,.092,.03),(s*.1,.09,.035)],5),.007,10)
    return m
def boxy(w,h,d,c,c2):   # a printed carton
    m=M();B(m,'card',w,h,d,(0,h/2,0),c,r=.0015,seg=.2);B(m,'card',w-.02,h*.32,.0012,(0,h*.62,d/2+.0004),c2,r=.0004,seg=.3);B(m,'card',w-.05,h*.05,.0012,(0,h*.36,d/2+.0004),c2,r=.0004,seg=.3);return m
def tp(n=3):
    m=M()
    for i in range(n):P,F,U=lathe([(.021,0),(.052,.0),(.055,.003),(.055,.097),(.052,.1),(.021,.1),(.021,0)],36);m.merge(M().add('cotton',P,F,U*.5,(1.05,1.05,1.05)),(0,.1*i,0))
    return m
def spice(k):
    m=M();col=[(.55,.16,.05),(.72,.42,.08),(.24,.27,.10),(.33,.16,.08)][k%4];cyl(m,'card',.021,.062,(0,.003,0),C=col,n=24);P,F,U=lathe([(0,0),(.0235,0),(.024,.002),(.024,.085),(.019,.092),(.0,.092)],28);m.add('clear',P,F,U);cyl(m,'black',.022,.02,(0,.09,0),n=24);B(m,'paper',.03,.03,.0008,(0,.045,.0243),r=.0003);return m
def spices():
    m=M()
    for i in range(6):m.merge(spice(i),(-.135+.054*i,0,0),ry=(i*37%11-5)*.03)
    return m
def basketl():   # tall laundry hamper
    m=M();P,F,U=lathe(curve([(0,.0),(.17,.0),(.185,.02),(.205,.3),(.21,.56),(.2,.565),(.19,.55),(.175,.05),(0,.03)],5),48);m.add('rattan',P,F,U)
    for s in(-1,1):tube(m,'leather',curve([(s*.2,.47,-.05),(s*.235,.52,-.03),(s*.235,.52,.03),(s*.2,.47,.05)],5),.008,8,(.35,.2,.12))
    return m
FR=['#f4f2ec','#e3dccd','#c3cbbd','#7f927f','#3f5a50','#b9ccd3','#5d7c93','#26374a','#c9a28d','#8b8781','#35373a']
O=lambda f,**k:(lambda:f(**k))
KB,BT,CL='Kitchen','Bathroom','Storage'
KIT=[('kbase','Cabinet','kitchen base cupboard counter','f',KB,O(base),FR),('kbase_o','',"",'f',KB,O(base,o=True),FR),('kbase2','Wide cabinet','kitchen base cupboard counter double','f',KB,O(base,w=.9),FR),('kbase2_o','','','f',KB,O(base,w=.9,o=True),FR),
('kdraw','Drawer cabinet','kitchen drawers counter','f',KB,O(drawb),FR),('kdraw_o','','','f',KB,O(drawb,o=True),FR),('kdraw2','Wide drawers','kitchen drawers counter','f',KB,O(drawb,w=.9),FR),('kdraw2_o','','','f',KB,O(drawb,w=.9,o=True),FR),
('ksink','Kitchen sink','cabinet faucet tap counter','f',KB,O(sinkb),FR),('ksink_o','','','f',KB,O(sinkb,o=True),FR),('kup','Wall cabinet','kitchen upper cupboard','w',KB,O(upper),FR),('kup_o','','','w',KB,O(upper,o=True),FR),('kup2','Wide wall cabinet','kitchen upper cupboard','w',KB,O(upper,w=.9),FR),('kup2_o','','','w',KB,O(upper,w=.9,o=True),FR),
('island','Kitchen island','counter shelves','f',KB,O(island),FR),('krange','Stove','oven cooker range','f',KB,range_,['#f4f2ec','#26374a','#3f5a50','#7d3f4a','#35373a']),('khood','Range hood','stove vent','w',KB,hood,FR),('fridge','Refrigerator','fridge freezer','f',KB,O(fridge),['#f4f2ec','#b9bcbf','#35373a','#b9ccd3','#c3cbbd']),('fridge_o','','','f',KB,O(fridge,o=True),['#f4f2ec']),('kdish','Dishwasher','counter','f',KB,dishw,['#f4f2ec','#b9bcbf','#35373a']),
('pantry','Pantry cabinet','tall cupboard kitchen food larder','f',KB,O(pantry),FR),('pantry_o','','','f',KB,O(pantry,o=True),FR),('pshelf','Pantry shelves','open shelving rack','f',KB,pshelf,['#ffffff','#a9805a','#5d4433','#d8cfc0']),
('plates','Plates','dishes stack','f',KB,plates,['#efece6','#a9b3a4','#6d7f92','#c9a08c','#3b3a3a']),('bowls','Bowls','dishes stack','f',KB,bowls,['#efece6','#a9b3a4','#6d7f92','#c9a08c','#3b3a3a']),('glass','Drinking glass','cup water','f',KB,glass,None),('pan','Frying pan','skillet cooking','f',KB,pan,None),('pot','Cooking pot','saucepan dutch oven','f',KB,pot,['#7d3f4a','#26374a','#3f5a50','#efece6','#c9a66b']),
('cereal','Cereal box','food breakfast pantry','f',KB,O(boxy,w=.19,h=.3,d=.06,c=(.95,.62,.12),c2=(.9,.88,.82)),None),('cereal2','Granola box','food breakfast pantry cereal','f',KB,O(boxy,w=.17,h=.26,d=.06,c=(.16,.38,.36),c2=(.93,.9,.8)),None),('cracker','Crackers','food snack box pantry','f',KB,O(boxy,w=.15,h=.2,d=.055,c=(.72,.12,.1),c2=(.95,.85,.55)),None),('pasta','Pasta box','food pantry','f',KB,O(boxy,w=.09,h=.18,d=.045,c=(.1,.24,.5),c2=(.92,.8,.5)),None),('spices','Spice jars','herbs seasoning','f',KB,spices,None),
('vanity','Bathroom sink','vanity drawers cabinet faucet','f',BT,O(vanity),FR),('vanity_o','','','f',BT,O(vanity,o=True),FR),('tub','Bathtub','bath','f',BT,tub,None),('toilet','Toilet','bathroom','f',BT,toilet,None),('shower','Shower','bathroom glass','f',BT,shower,None),('mirw','Wide mirror','bathroom wall','w',BT,widemirror,None),('towbar','Towel bar','rail rack bathroom','w',BT,towbar,None),('tp','Toilet paper','rolls bathroom','f',BT,tp,None),('washer','Washing machine','laundry washer','f',BT,O(washer),['#f4f2ec','#b9bcbf','#35373a']),('dryer','Dryer','laundry tumble','f',BT,O(washer,dry=True),['#f4f2ec','#b9bcbf','#35373a']),('hamper','Laundry hamper','basket bin','f',BT,basketl,None),
('wardr','Wardrobe','closet armoire clothes','f',CL,O(wardrobe),FR),('wardr_o','','','f',CL,O(wardrobe,o=True),FR),('closet','Closet system','open wardrobe clothes shelves rail','f',CL,closet,FR),('bench','Entry bench','seat hallway mudroom shoes','f','Seating',bench,None),
('dtable','Dining table','table wood oak','f','Tables',dtable,None),('dchair','Oak dining chair','chair seat','f','Seating',dchair,['#efece6','#d9d2c5','#8f9a8b','#6d7f92','#57524e','#c9a66b']),('bstool','Counter stool','bar seat stool','f','Seating',bstool,['#efece6','#b98b7a','#8f9a8b','#6d7f92','#57524e']),('lounger','Lounger','daybed chaise sun chair','f','Seating',lounger,['#efece6','#d9d2c5','#8f9a8b','#6d7f92'])]
