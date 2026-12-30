"""The boiler room of a big old building: a heap of coal, and the iron ladder up to a manhole. Our own designs."""
from math import pi
K113=len(KIT12);_h='boiler room cellar basement coal vault '
IRN_=(.09,.10,.10);COA=(.085,.085,.095)
def coalh():   # a heap that has slid down from the chute, a shovel stuck in it
    m=M();g=rnd(5);W,D,H=1.7,1.25,.74;n=26;u,v,F=grid(n,n);x=(u-.5)*W;z=(v-.5)*D;f=lambda x,z:H*np.clip(1-np.hypot(x/(W/2),(z+.10)/(D/2)*.92),0,1)**.82
    Y=f(x,z);Y=np.maximum(Y+(g.rand(len(x))-.5)*.05*(Y>.03),0.004);m.add('stone',np.c_[x,Y,z],F,np.c_[u*W,v*D],COA)
    for i in range(110):
        a=g.rand()*2*pi;r=np.sqrt(g.rand())*.97;px,pz=r*np.cos(a)*W/2,r*np.sin(a)*D/2-.04*(1-r);s=.034+.040*g.rand()
        if abs(pz)>D/2-.04:continue
        S(m,'gloss' if i%3 else 'stone',s,(px,f(px,pz)+s*.28,pz),tuple(np.array(COA)*(.8+.7*g.rand())),.8,n=6)
    o=M();T(o,'oak',[(0,.30,0),(0,.75,.01),(0,1.18,0)],.017,12,(.62,.46,.30),k=6);T(o,'oak',[(-.07,1.24,0),(.07,1.24,0)],.015,10,(.62,.46,.30),k=2)
    for s in(-1,1):T(o,'black',[(s*.012,1.10,0),(s*.066,1.20,0),(s*.072,1.25,0)],.008,8,IRN_,k=4)
    b8(o,'steel',.24,.32,.012,0,.15,.012,(.34,.34,.36),r=.004);[b8(o,'steel',.014,.30,.05,s*.118,.16,.034,(.30,.30,.32),r=.004) for s in(-1,1)];m.merge(o,(.34,.30,.10),rx=-.32,rz=-.10);return m
def manhol(H=2.70):   # an iron ladder fixed to the wall, a round iron lid with little glass lenses over it
    m=M();zr=-.17;zc=.10
    for s in(-1,1):
        b8(m,'black',.014,H-.06,.055,s*.21,(H-.06)/2+.02,zr,IRN_,r=.003)
        for y in(.45,1.25,2.05):b8(m,'black',.030,.040,.16,s*.21,y,zr-.10,IRN_,r=.004)
    for i in range(8):cX(m,'black',.011,.42,0,.30+.30*i,zr,IRN_,n=12)
    L(m,'black',[(.385,H),(.385,H-.055),(.30,H-.055),(.30,H-.012),(.385,H-.002)],(0,0,zc),C=IRN_,n=44);cY(m,'black',.302,.016,0,H-.028,zc,(.12,.13,.13),n=44)
    for r,k in((.09,6),(.17,12),(.245,18)):
        for i in range(k):a=2*pi*i/k;S(m,'glow' if 0 else 'ceramic',.021,(r*np.cos(a),H-.030,zc+r*np.sin(a)),(.80,.88,.88),.45,n=8)
    S(m,'ceramic',.021,(0,H-.030,zc),(.80,.88,.88),.45,n=8);return m
add12('Tower penthouse' if 0 else 'Public library','Heating and cooling',[('lr_col','Heap of coal with a shovel',_h+'fuel furnace pile',coalh),('lr_man','Iron ladder to a manhole',_h+'exit way out lid climb emergency',manhol)])
KIT2+=KIT12[K113:]
