"""For the marina and beach club: four boats to take out (a small cruising sloop, a beach catamaran, an open motorboat, a cabin cruiser) and the things of docks, beach café and sailing school. Our own designs; no brands, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit115.py')).read();exec(_t[_t.index("_h='boat"):_t.index('# ---------- ') if '# ---------- ' in _t[:_t.index('def btrow')] else _t.index('def btrow')]);K125=len(KIT12);_k='marina harbor dock beach club '
NV=(.13,.20,.32);TK=(.72,.46,.25);TKL=(.84,.60,.36);CO=(.86,.38,.28);YL=(.94,.72,.28);SB=(.45,.68,.76);SN=(.90,.84,.70);GR=(.58,.60,.62);RP=(.90,.88,.82);AL=(.82,.83,.84);BK=(.075,.08,.09)
def sailc(m,tk,top,cl,belly,roach,C,n=16,q=9):   # a sail full of wind: its foot at the mast, its head, its other corner
    tk,top,cl=(np.array(v,float) for v in(tk,top,cl));G=[]
    for v in np.linspace(0,1,n):
        a=tk+(top-tk)*v;b=cl+(top-cl)*v;b=b+(cl-tk)/np.linalg.norm(cl-tk)*roach*sin(v*pi)*(1-v*.35);G.append([tuple(a+(b-a)*u+np.array((belly*sin(pi*u**.75)*(1-v*.72)*min(1,.35+v*3),0,0))) for u in np.linspace(0,1,q)])
    C=np.array(C);surf(m,'cotton',G,C);surf(m,'cotton',(np.array(G)+(.003,0,0)).tolist(),C,True)
def rail_(m,P,h,C=SS,r=.011,mid=True):   # a steel rail on posts along points of the deck
    top=[(x*.985,y+h,z) for x,y,z in P];T(m,'steel',top,r,7,C)
    for p,q in zip(P,top):rod(m,'steel',p,q,r*.85,C,7)
    if mid:T(m,'steel',[(x*.992,y+h*.52,z) for x,y,z in P],r*.45,5,C)
def btslp():   # a sloop to sleep on for a weekend: a low cabin, a deep cockpit, two sails
    m=M();H=Hull(7.2,lambda t:1.18*(.78+.22*sin(pi/2*t/.48) if t<.48 else max(0,1-((t-.48)/.52)**2.3)**.86),lambda t:.86-.05*sin(pi*min(1,t*1.2))+.20*max(0,t-.5)**1.4*1.6,lambda t:.0+.46*max(0,(t-.70)/.30)**2+.26*max(0,(.30-t)/.30)**1.5,p=1.9,th=.03,rake=.46)
    H.skin(m,'gloss','gloss',W_,(.92,.92,.89),n=34,na=11,two=(2,NV));H.stern(m,'gloss',W_,.05);H.rim(m,'oak',.024,TK,n=34,out=-.004,up=.012)
    for s in(-1,1):surf(m,'gloss',[[(s*(x+.004),y,z) for a in(.40,.44) for x,y,z in(H.at(t,a),)] for t in np.linspace(0,1,30)],NV,s<0)
    c0,c1=.10,.40;hw=.60;zc=lambda t:H.z(t)   # the cockpit between benches
    H.deck(m,'gloss',.0,c0,W_,n=2,k=4,crown=.02);H.deck(m,'gloss',c1,.992,(.93,.93,.90),n=2,k=16,crown=.05)
    Tn=np.linspace(c0,c1,8);fl=.30
    for s in(-1,1):
        surf(m,'oak',[[(s*u*(H.b(t)-.004),H.s(t)+.004,H.z(t)) for u in(hw+.22,.92,1.)] for t in Tn],TKL,s>0);x0=lambda t:(hw+.22)*H.b(t)
        surf(m,'gloss',[[(s*x0(t),H.s(t)+.004,H.z(t)),(s*(x0(t)-.03),.62,H.z(t))] for t in Tn],W_,s<0);surf(m,'oak',[[(s*(x0(t)-.03),.62,H.z(t)),(s*(x0(t)-.42),.62,H.z(t))] for t in Tn],TKL,s<0);surf(m,'gloss',[[(s*(x0(t)-.42),.62,H.z(t)),(s*(x0(t)-.42),fl,H.z(t))] for t in Tn],W_,s<0)
        [BW(m,'canvas',.36,.06,.92,(s*(x0(t)-.225),.652,H.z(t)),NV,r=.025,puff=.008,seg=.12) for t in(.175,.325)]
    surf(m,'oak',[[(s*((hw+.22)*H.b(t)-.42),fl,H.z(t)) for s in(-1,1)] for t in Tn],TK,True)
    for t in(c0,c1):surf(m,'gloss',[[(x,H.s(t)+.02,H.z(t)),(x,fl,H.z(t))] for x in np.linspace(-(hw+.22)*H.b(t),(hw+.22)*H.b(t),5)],W_,t!=c0)
    # the cabin: sides that lean in, a rounded roof, dark long windows, a way down
    ta,tb=.40,.74;w=lambda t:.70*H.b(t)*(1-.25*max(0,(t-.6)/.2));h=lambda t:.50-.30*max(0,(t-ta)/(tb-ta))**1.6;Tc=np.linspace(ta,tb,12);yb=lambda t:H.s(t)+.028
    for s in(-1,1):
        surf(m,'gloss',[[(s*w(t),yb(t)-.03,H.z(t)),(s*w(t)*.93,yb(t)+h(t),H.z(t))] for t in Tc],W_,s>0);T(m,'gloss',[(s*w(t)*.93,yb(t)+h(t),H.z(t)) for t in Tc],.022,8,W_)
        surf(m,'glass' if 0 else 'black',[[(s*(w(t)*(1-.07*k)+.004),yb(t)+h(t)*k,H.z(t)) for k in(.32,.78)] for t in np.linspace(ta+.03,tb-.10,8)],BK,s>0);T(m,'oak',[(s*w(t)*.80,yb(t)+h(t)+.055,H.z(t)) for t in np.linspace(ta+.03,tb-.08,7)],.014,6,TK)
    surf(m,'gloss',[[(u*w(t)*.93,yb(t)+h(t)+.05*(1-u*u),H.z(t)) for u in np.linspace(-1,1,9)] for t in Tc],W_,True);t=tb;surf(m,'gloss',[[(u*w(t)*.93,yb(t)+h(t)+.05*(1-u*u),H.z(t)),(u*w(t)*1.02,yb(t)-.03,H.z(t)+.10)] for u in np.linspace(-1,1,9)],W_)
    t=ta;surf(m,'gloss',[[(u*w(t)*.93,yb(t)+h(t)+.05*(1-u*u),H.z(t)),(u*w(t),yb(t)-.03,H.z(t))] for u in np.linspace(-1,1,9)],W_,True);b0(m,'oak',.58,.78,.02,0,H.s(t)+.14,H.z(t)-.012,TK,r=.004);[b0(m,'oak',.52,.012,.008,0,H.s(t)-.14+.18*i,H.z(t)-.026,TKL,r=.002) for i in range(4)];b0(m,'gloss',.66,.05,.86,0,yb(.45)+h(.45)+.075,H.z(.46),(.88,.89,.87),r=.02)
    b0(m,'black',.44,.02,.44,0,yb(.62)+h(.62)+.058,H.z(.62),BK,r=.008);b0(m,'black',.46,.02,.46,0,H.s(.83)+.065,H.z(.83),BK,r=.008)
    # mast, boom, sails, wires
    zm=H.z(.585);yd=yb(.585)+h(.585)+.04;cY(m,'alu',.050,8.1,0,yd,zm,AL,r2=.036,n=14);yb_=yd+.62;rod(m,'alu',(0,yb_+.03,zm-.05),(0,yb_-.02,zm-2.75),.036,AL,10)
    C=[RP]*16;C[4]=NV;sailc(m,(0,yb_+.10,zm-.065),(0,yd+7.75,zm-.055),(0,yb_+.06,zm-2.62),.26,.42,C)
    sailc(m,(0,H.s(.98)+.30,H.z(.985)),(0,yd+6.9,zm+.05),(.36,yd+.10,zm+.20),.22,0.,[RP]*13,13,7) if 0 else None
    ja,jt,jc=np.array((0,H.s(.985)+.22,H.z(.985)-.04)),np.array((0,yd+6.7,zm+.06)),np.array((.42,H.s(.55)+.55,zm-.10));G=[]
    for v in np.linspace(0,1,13):a=ja+(jt-ja)*v;b_=jc+(jt-jc)*v;G.append([tuple(a+(b_-a)*u+np.array((.20*sin(pi*u)*(1-v*.6),0,0))) for u in np.linspace(0,1,7)])
    surf(m,'cotton',G,RP);surf(m,'cotton',(np.array(G)+(.003,0,0)).tolist(),RP,True)
    rod(m,'steel',(0,H.s(.99)+.06,H.z(.99)),(0,yd+6.8,zm+.05),.005,SS,5);rod(m,'steel',(0,H.s(0)+.04,H.z(.0)+.04),(0,yd+8.05,zm-.04),.004,SS,5)
    for s in(-1,1):
        o=(s*(H.b(.57)-.05),H.s(.57)+.03,H.z(.565));tp=(s*.62,yd+4.0,zm-.02);rod(m,'steel',o,tp,.004,SS,4);rod(m,'steel',tp,(0,yd+7.0,zm),.004,SS,4);rod(m,'alu',(0,yd+4.05,zm),tp,.014,AL,6)
        cY(m,'steel',.055,.10,s*(H.b(.24)-.13),H.s(.24)+.004,H.z(.24),SS,n=18);cY(m,'black',.040,.03,s*(H.b(.24)-.13),H.s(.24)+.104,H.z(.24),BK,n=14)
    # rails at bow and stern, wires between posts, wheel post with a tiller instead, rudder, outboard, fenders
    B_=lambda t,i=.05:(H.b(t)-i,H.s(t)+.02,H.z(t))
    for s in(-1,1):
        f=lambda t:(s*B_(t)[0],B_(t)[1],B_(t)[2]);P=[f(t) for t in(.30,.45,.60,.74)];[rod(m,'steel',p,(p[0],p[1]+.55,p[2]),.010,SS,7) for p in P]
        for y in(.30,.54):T(m,'steel',[(x,yy+y,z) for x,yy,z in[f(.02)]+P+[f(.86)]],.0035,4,SS)
        fender(m,s*(H.b(.36)+.075),.42,H.z(.36),W_);fender(m,s*(H.b(.60)+.075),.46,H.z(.60),W_)
    rail_(m,[(-B_(.86)[0],*B_(.86)[1:]),(-B_(.94)[0],*B_(.94)[1:]),(0,H.s(.995)+.03,H.z(.995)),B_(.94),B_(.86)],.56);rail_(m,[(-B_(.10)[0],*B_(.10)[1:]),(-B_(.005)[0],*B_(.005)[1:]),B_(.005),B_(.10)],.56)
    zr=H.z(0);b0(m,'gloss',.05,1.0,.32,0,.42,zr-.17,W_,r=.02);rod(m,'oak',(0,H.s(0)+.10,zr-.10),(.0,H.s(0)+.20,zr+1.25),.020,TKL,9);cleat(m,0,H.s(.95)+.05,H.z(.955));[cleat(m,s*(H.b(.03)-.12),H.s(.03)+.02,H.z(.03)) for s in(-1,1)];rope(m,.30,H.s(.90)+.05,H.z(.90),.11)
    return m
def btcat():   # two slim hulls with a tight net between them
    m=M();L_=4.6
    for s in(-1,1):
        H=Hull(L_,lambda t:.165*max(0,1-abs(2*t-.86)**2.8)**.62,lambda t:.44+.10*max(0,t-.4)**1.3*1.8,lambda t:.0+.22*max(0,(t-.70)/.30)**1.7+.14*max(0,(.16-t)/.16)**2,p=1.7,th=.01,rake=.10);o=M();H.skin(o,'gloss','gloss',W_,W_,n=26,na=8,two=(2,CO));H.deck(o,'gloss',.005,.992,W_,n=2,k=16,crown=.025);m.merge(o,(s*.98,0,0))
        b0(m,'gloss',.03,.52,.15,s*.98,.24,H.z(0)-.09,W_,r=.012);rod(m,'alu',(s*.98,.56,H.z(0)-.05),(s*.90,.60,H.z(0)+.62),.012,AL)
    y=.60;zf,zb=.74,-1.12
    for z in(zf,zb):cX(m,'alu',.038,2.02,0,y,z,AL,n=12)
    for s in(-1,1):rod(m,'alu',(s*.94,y+.02,zf),(s*.94,y+.02,zb),.026,AL,9);rod(m,'black',(s*.99,.50,zf),(s*.99,y,zf),.030,BK,9);rod(m,'black',(s*.99,.48,zb),(s*.99,y,zb),.030,BK,9)
    b0(m,'canvas',1.86,.012,zf-zb-.05,0,y+.012,(zf+zb)/2,BK,r=.004);[b0(m,'canvas',1.80,.004,.02,0,y+.020,zb+.25+.37*i,(.30,.32,.35),r=.001) for i in range(5)];[T(m,'cotton',[(s*.42,y+.03,zf-.12),(s*.42,y+.055,-.2),(s*.42,y+.03,zb+.12)],.022,7,(.22,.24,.28),k=3) for s in(-1,1)]
    rod(m,'alu',(-.90,.62,-2.26+.62),(.90,.62,-2.26+.62),.012,AL);rod(m,'alu',(0,.63,-1.64),(.35,.72,-.45),.010,AL)
    zm=zf;cY(m,'alu',.040,6.9,0,y+.03,zm,AL,r2=.030,n=12);rod(m,'alu',(0,1.16,zm-.04),(0,1.12,zm-2.05),.026,AL,9)
    C=[RP]*18
    for i,c in((3,CO),(4,CO),(5,YL),(6,YL),(7,SB),(8,SB)):C[i]=c
    sailc(m,(0,1.22,zm-.055),(0,7.3,zm-.045),(0,1.18,zm-1.95),.22,.46,C,18)
    ja,jt,jc=np.array((0,.92,2.02)),np.array((0,5.1,zm+.04)),np.array((.30,1.02,zm-.12));G=[]
    for v in np.linspace(0,1,11):a=ja+(jt-ja)*v;b_=jc+(jt-jc)*v;G.append([tuple(a+(b_-a)*u+np.array((.15*sin(pi*u)*(1-v*.6),0,0))) for u in np.linspace(0,1,6)])
    surf(m,'cotton',G,SB);surf(m,'cotton',(np.array(G)+(.003,0,0)).tolist(),SB,True)
    for s in(-1,1):rod(m,'steel',(s*.98,.56,1.9),(0,.86,2.02),.004,SS,4);rod(m,'steel',(s*1.04,.50,.25),(0,5.3,zm),.004,SS,4)
    rod(m,'steel',(0,.86,2.02),(0,5.2,zm+.03),.004,SS,4);T(m,'cotton',[(0,1.10,zm-1.8),(.05,.90,-1.0),(.1,.65,-.7)],.007,5,(.75,.2,.16),k=3);return m
def pads(m,x,y,z,w,d,h,C,back=None,ry=0):   # a boat seat: a cushion and a rounded back
    o=M();BW(o,'leather',w,.12,d,(0,.06,0),C,r=.045,puff=.014,seg=.12)
    if back:b=M();BW(b,'leather',w,back,.12,(0,back/2,0),C,r=.045,puff=.014,seg=.12);o.merge(b,(0,.08,-d/2+.04),rx=-.18)
    m.merge(o,(x,y,z),ry=ry)
def wheel_(m,x,y,z,r=.17,rx=-.5):
    o=M();ring(o,'black',r,.014,(0,0,0),BK,n=30,q=7,rx=pi/2);[rod(o,'steel',(0,0,0),(r*cos(a),r*sin(a),0),.009,SS,6) for a in(-pi/2,.45,pi-.45)];S(o,'steel',.030,(0,0,.008),SS,n=12);m.merge(o,(x,y,z),rx=rx)
def shield(m,P,Q,frame=True):   # a windscreen: points along its foot, points along its upper edge
    G=[[p,q] for p,q in zip(P,Q)];surf(m,'clear',G,(.90,.95,.96));surf(m,'clear',G,(.90,.95,.96),True);T(m,'steel',Q,.012,7,SS);T(m,'steel',P,.012,7,SS);[rod(m,'steel',p,q,.009,SS,6) for p,q in list(zip(P,Q))[::2]]
def btbow():   # an open motorboat with seats in the bow
    m=M();b=lambda t:1.05*(.92+.08*sin(pi/2*min(1,t/.35)) if t<.35 else max(0,1-((t-.35)/.65)**3.0)**.72);H=Hull(5.7,b,lambda t:.90-.03*sin(pi*t)+.12*max(0,t-.5)**1.5*2,lambda t:.0+.44*max(0,(t-.62)/.38)**2.1,p=2.7,q=.9,th=.03,rake=.52)
    H.skin(m,'gloss','gloss',W_,(.93,.92,.88),n=34,na=11,two=(4,SB));H.stern(m,'gloss',W_,.05);H.rim(m,'steel',.014,SS,n=34,out=.012,up=-.02);[surf(m,'gloss',[[(s*(x+.004),y,z) for a in(.60,.635) for x,y,z in(H.at(t,a),)] for t in np.linspace(0,1,30)],YL,s<0) for s in(-1,1)]
    fl=.28;iw=.80
    def pit(t0,t1,n=9):   # a sunken part with padded sides
        Tn=np.linspace(t0,t1,n)
        for s in(-1,1):
            i=lambda t:max(.02,H.b(t)*iw-.02);surf(m,'gloss',[[(s*i(t),H.s(t)+.015,H.z(t)),(s*(i(t)+H.b(t))/2,H.s(t)+.03,H.z(t)),(s*(H.b(t)-.004),H.s(t)+.005,H.z(t))] for t in Tn],W_,s>0);surf(m,'leather',[[(s*i(t),H.s(t)+.015,H.z(t)),(s*i(t)*.97,fl,H.z(t))] for t in Tn],SN,s<0);T(m,'leather',[(s*i(t),H.s(t)+.018,H.z(t)) for t in Tn],.018,7,SN)
        surf(m,'cotton',[[(s*H.b(t)*iw*.97,fl+.003,H.z(t)) for s in(-1,1)] for t in Tn],(.62,.60,.56),True)
        for t,f in((t0,False),(t1,True)):surf(m,'leather',[[(x,H.s(t)+.02,H.z(t)),(x,fl,H.z(t))] for x in np.linspace(-H.b(t)*iw,H.b(t)*iw,5)],SN,f)
    H.deck(m,'gloss',0,.13,W_,n=2,k=4,crown=.02);pit(.13,.56);H.deck(m,'gloss',.56,.62,W_,n=2,k=3,crown=.03);pit(.62,.90,8);H.deck(m,'gloss',.90,.992,W_,n=2,k=5,crown=.03)
    z=H.z(.13)+.32;pads(m,0,.40,z,1.50,.50,.4,SN,.46);b0(m,'gloss',1.50,.12,.50,0,.34,z,W_,r=.02)
    for s in(-1,1):
        zc=H.z(.40);cY(m,'steel',.045,.20,s*.44,fl,zc,SS,n=14);pads(m,s*.44,.48,zc,.50,.48,.4,SN,.50);b0(m,'gloss',.54,.62,.42,s*.47,.59,H.z(.555),W_,r=.05);x0=s*.38
        o=M()
        for a in(.70,.80):t=a
        w1=H.b(.66)*iw-.03;w2=H.b(.86)*iw-.02;G=[((s*w1,.52,H.z(.635)),(s*max(.05,w1-.44),.52,H.z(.635))),((s*H.b(.75)*iw*.97,.52,H.z(.75)),(s*.24,.52,H.z(.75))),((s*w2,.52,H.z(.87)),(s*.08,.52,H.z(.87)))];surf(m,'leather',[list(g) for g in G],SN,s<0);surf(m,'gloss',[[g[1],(g[1][0],fl,g[1][2])] for g in G],W_,s<0)
    wheel_(m,-.47,.94,H.z(.555)-.27);b0(m,'black',.42,.13,.02,-.47,.985,H.z(.555)-.20,BK,r=.008);rod(m,'steel',(-.47,.94,H.z(.555)-.27),(-.47,.86,H.z(.555)-.18),.014,SS)
    y0=H.s(.58)+.03;zs=H.z(.60);W2=H.b(.58)*.92
    for s in(-1,1):shield(m,[(s*.24,y0+.02,zs),(s*.55,y0+.01,zs-.03),(s*W2,y0,zs-.22),(s*(W2+.01),y0,zs-.62)],[(s*.24,y0+.40,zs-.20),(s*.53,y0+.39,zs-.23),(s*(W2-.10),y0+.36,zs-.38),(s*(W2-.05),y0+.12,zs-.72)])
    G=[(s*(H.b(.33)-.06),H.s(.33)+.02,H.z(.33)) for s in(-1,1)];y1=2.08;za,zb=H.z(.18),H.z(.56)   # a canvas top on bent tubes
    for z_ in(za,(za+zb)/2,zb):T(m,'steel',[(-G[1][0],G[0][1],H.z(.33)),(-.92,1.75,(z_+H.z(.33))/2 if z_!=(za+zb)/2 else z_),(-.80,y1-.03,z_),(0,y1+.04,z_),(.80,y1-.03,z_),(.92,1.75,(z_+H.z(.33))/2 if z_!=(za+zb)/2 else z_),(G[1][0],G[0][1],H.z(.33))],.013,7,SS,k=4)
    Q=[[(x,y1+.055-.09*(x/.86)**2-.05*((z_-(za+zb)/2)/((zb-za)/2))**2,z_) for x in np.linspace(-.86,.86,11)] for z_ in np.linspace(za-.06,zb+.06,9)];surf(m,'canvas',Q,SB,True);surf(m,'canvas',(np.array(Q)-(0,.005,0)).tolist(),tuple(np.array(SB)*.8))
    motor(m,H.z(0)-.01,.74,DK,1.35,till=False);b0(m,'oak',1.7,.03,.34,0,.50,H.z(0)-.18,TKL,r=.01) if 0 else None;cleat(m,0,H.s(.95)+.045,H.z(.945));[cleat(m,s*(H.b(.05)-.12),H.s(.05)+.03,H.z(.05)) for s in(-1,1)]
    rail_(m,[(-(H.b(.80)-.07),H.s(.80)+.02,H.z(.80)),(-(H.b(.91)-.06),H.s(.91)+.03,H.z(.91)),(0,H.s(.985)+.03,H.z(.98)),(H.b(.91)-.06,H.s(.91)+.03,H.z(.91)),(H.b(.80)-.07,H.s(.80)+.02,H.z(.80))],.20,mid=False);[fender(m,s*(H.b(t)+.08),.42,H.z(t),W_) for s in(-1,1) for t in(.22,.52)];return m
def btcab():   # a motor cruiser with a cabin in front and an open deck behind
    m=M();b=lambda t:1.25*(.93+.07*sin(pi/2*min(1,t/.35)) if t<.35 else max(0,1-((t-.35)/.65)**2.8)**.74);H=Hull(7.4,b,lambda t:1.10-.02*sin(pi*t)+.34*max(0,t-.40)**1.4*1.5,lambda t:.0+.52*max(0,(t-.62)/.38)**2.1,p=2.7,q=.9,th=.03,rake=.62)
    H.skin(m,'gloss','gloss',NV,(.93,.92,.88),n=36,na=12,two=(3,W_));H.stern(m,'gloss',NV,.05);H.rim(m,'steel',.016,SS,n=36,out=.012,up=-.02);[surf(m,'gloss',[[(s*(x+.004),y,z) for a in(.40,.44) for x,y,z in(H.at(t,a),)] for t in np.linspace(0,1,30)],W_,s<0) for s in(-1,1)]
    fl=.46;ta,tb=.06,.60;iw=.86;Tn=np.linspace(ta,tb,11)
    H.deck(m,'gloss',0,ta,W_,n=2,k=3,crown=.01);H.deck(m,'gloss',tb,.992,W_,n=2,k=16,crown=.06)
    for s in(-1,1):surf(m,'gloss',[[(s*iw*H.b(t),H.s(t)+.012,H.z(t)),(s*(H.b(t)-.004),H.s(t)+.004,H.z(t))] for t in Tn],W_,s>0);surf(m,'gloss',[[(s*iw*H.b(t),H.s(t)+.012,H.z(t)),(s*iw*H.b(t),fl,H.z(t))] for t in Tn],(.93,.92,.88),s<0)
    H_=[[(s*iw*H.b(t),fl,H.z(t)) for s in(-1,1)] for t in Tn];surf(m,'oak',H_,TK,True)
    for i in range(-5,6):surf(m,'gloss',[[(i*.17+q,fl+.003,H.z(t)) for q in(-.005,.005)] for t in(ta,tb)],(.12,.11,.10),True)
    surf(m,'gloss',[[(x,H.s(ta)+.02,H.z(ta)),(x,fl,H.z(ta))] for x in np.linspace(-iw*H.b(ta),iw*H.b(ta),5)],W_)
    # the house: a wall with a door at the back, sides of dark glass, a sloping windscreen, a roof
    zb_,zf_=H.z(.32),H.z(.66);wr=1.02;yr=2.42;yw=1.18
    for s in(-1,1):
        xw=iw*H.b(.45)-.01;Q=[(zb_,yw),(H.z(.60),H.s(.60)+.05),(zf_+.12,H.s(.67)+.09)]
        surf(m,'gloss',[[(s*xw,H.s(t)-.02,H.z(t)),(s*(xw-.02),1.36+.10*max(0,t-.45)/.2,H.z(t))] for t in np.linspace(.32,.60,6)],W_,s>0)
        P=[(zb_+.06,1.36),(H.z(.60),1.44)];surf(m,'black',[[(s*(xw-.02),1.36+.08*u,zb_+.05+u*1.92),(s*(wr-.07),yr-.10,zb_+.05+u*1.45)] for u in np.linspace(0,1,6)],BK,s>0);surf(m,'black',[[(s*(xw-.03),1.36+.08*u,zb_+.05+u*1.92),(s*(wr-.08),yr-.10,zb_+.05+u*1.45)] for u in np.linspace(0,1,6)],BK,s<0)
        rod(m,'gloss',(s*(xw-.02),1.30,zb_+.03),(s*(wr-.07),yr-.08,zb_+.03),.045,W_,9);rod(m,'gloss',(s*(xw-.02),1.42,zb_+2.0),(s*(wr-.07),yr-.08,zb_+1.50),.032,W_,9);rod(m,'gloss',(s*(xw-.02),1.40,zb_+1.0),(s*(wr-.07),yr-.08,zb_+.80),.026,W_,8)
    zz=zb_+1.99;Fp=[(x,1.44+.10*(1-(x/1.0)**2),zz+.36*(1-(x/1.02)**2)) for x in np.linspace(-1.02,1.02,9)];Fq=[(x*.93,yr-.09,zb_+1.47+.22*(1-(x/1.02)**2)) for x in np.linspace(-1.02,1.02,9)];surf(m,'black',[[a,c] for a,c in zip(Fp,Fq)],BK);surf(m,'black',[[a,c] for a,c in zip(Fp,Fq)],BK,True);[rod(m,'gloss',Fp[i],Fq[i],.018,W_,7) for i in(3,5)]
    surf(m,'gloss',[[(p[0]*1.0,p[1]+.012,p[2]),(p[0]*.96,H.s(.72)+.055,p[2]+.30)] for p in Fp],W_,True)
    b0(m,'gloss',2.12,.09,2.75,0,yr-.02,zb_+.52,W_,r=.04,seg=.2);b0(m,'gloss',.9,.05,.8,0,yr+.04,zb_+.7,(.90,.91,.90),r=.02)
    [rod(m,'steel',(s*.98,H.s(.12)+.02,H.z(.13)),(s*.96,yr-.05,zb_-.62),.022,SS,9) for s in(-1,1)]
    for x,w_ in((-.62,.82),(.66,.74)):b0(m,'gloss',w_,1.92-.02,.04,x,fl+.96,zb_+.02,W_,r=.012);b0(m,'black',w_-.24,.62,.05,x,fl+1.30,zb_+.02,BK,r=.01)
    b0(m,'black',.44,.02,.03,.045,fl+1.94,zb_+.02,BK,r=.005)
    z=H.z(ta)+.32;b0(m,'gloss',1.9,.26,.52,0,fl+.13,z,W_,r=.03);pads(m,0,fl+.26,z,1.86,.50,.4,SN,.40);b0(m,'oak',.72,.03,.50,-.0,fl+.60,z+.78,TKL,r=.012);cY(m,'steel',.035,.58,0,fl,z+.78,SS,n=14);cY(m,'steel',.16,.02,0,fl,z+.78,SS,n=20)
    rail_(m,[*[(-(H.b(t)-.06),H.s(t)+.03,H.z(t)) for t in(.62,.74,.86,.95)],(0,H.s(.99)+.05,H.z(.99)),*[(H.b(t)-.06,H.s(t)+.03,H.z(t)) for t in(.95,.86,.74,.62)]],.58);b0(m,'black',.50,.02,.50,0,H.s(.82)+.085,H.z(.82),BK,r=.008)
    for s in(-1,1):[(ring(m,'steel',.085,.014,(s*(H.b(t)*.995),.93+.16*max(0,t-.5)*2,H.z(t)),SS,n=22,q=6) if 0 else None) for t in(.66,.76)];[fender(m,s*(H.b(t)+.08),.50,H.z(t),W_) for t in(.20,.50)];cleat(m,s*(H.b(.03)-.12),H.s(.03)+.02,H.z(.03))
    b0(m,'oak',2.0,.04,.50,0,.30,H.z(0)-.24,TK,r=.012);cY(m,'alu',.018,.9,0,yr+.05,zb_+.45,AL,n=10);S(m,'glow',.035,(0,yr+.98,zb_+.45),(1.,.97,.88),n=10);cY(m,'gloss',.16,.09,.45,yr+.06,zb_+.55,W_,n=22);S(m,'glow',.025,(-1.0,yr+.02,zb_+1.6),(.95,.25,.2),n=8);S(m,'glow',.025,(1.0,yr+.02,zb_+1.6),(.3,.95,.45),n=8)
    cleat(m,0,H.s(.95)+.07,H.z(.945));L(m,'steel',[(0,0),(.09,0),(.10,.05),(.06,.09),(0,.10)],(0,H.s(.90)+.07,H.z(.90)),SS,n=20);return m
# ---------- docks and beach
def powr():   # where a boat gets its electricity and water
    m=M();b0(m,'gloss',.30,.03,.30,0,.015,0,GR,r=.008);b0(m,'gloss',.22,.86,.20,0,.46,0,W_,r=.05);b0(m,'glow',.205,.07,.185,0,.925,0,(1.,.95,.82),r=.02);L(m,'gloss',[(0,0),(.125,0),(.115,.03),(.05,.07),(0,.075)],(0,.96,0),NV,n=4,ry=pi/4);[(b0(m,'gloss',.085,.10,.02,s*.05,.66,.105,NV,r=.01),cZ(m,'black',.026,.01,s*.05,.655,.114,BK,n=16)) for s in(-1,1)]
    cZ(m,'brass',.014,.06,0,.40,.10,(.92,.72,.35),n=12);rod(m,'brass',(0,.40,.15),(0,.355,.155),.010,(.92,.72,.35));[ring(m,'cotton',.115-.012*i,.011,(.135+.012*i,.42,0),YL,n=30,q=6) if 0 else None for i in range(3)];o=M();[ring(o,'rubber',.12,.011,(0,.022*i,0),YL,n=30,q=6) for i in range(4)];m.merge(o,(.115,.42,0),rz=-pi/2);T(m,'rubber',[(.05,.655,.125),(.10,.60,.16),(.155,.53,.05)],.011,7,YL,k=4);return m
def buoyp():   # a life ring on a post, with its line
    m=M();b0(m,'gloss',.10,1.55,.10,0,.775,0,W_,r=.012);b0(m,'gloss',.62,.70,.03,0,1.22,.06,W_,r=.02);n=8
    for k in range(n):a=np.linspace(k*2*pi/n,(k+1)*2*pi/n,7);T(m,'gloss',[(.225*cos(q),1.22+.225*sin(q),.135) for q in a],.055,10,CO if k%2 else W_)
    T(m,'cotton',[(.30*cos(q)+0,1.22+.30*sin(q)-.012*abs(sin(2*q)),.15) for q in np.linspace(0,2*pi,41)],.007,5,(.92,.88,.76));L(m,'gloss',[(0,0),(.09,0),(.0,.06)],(0,1.55,0),NV,n=4,ry=pi/4);return m
def dockb():   # a white box with a slanted lid for ropes, hoses and shoes
    m=M();w,d=1.10,.56;b0(m,'gloss',w,.52,d,0,.29,0,W_,r=.03);b0(m,'gloss',w-.06,.05,d-.06,0,.025,0,GR,r=.01);o=M();b0(o,'gloss',w+.05,.06,d+.05,0,0,0,(.90,.91,.90),r=.025);m.merge(o,(0,.60,0),rx=.10);b0(m,'steel',.10,.06,.02,0,.52,d/2+.012,SS,r=.006);[b0(m,'black',.12,.03,.02,s*(w/2-.22),.40,d/2+.008,BK,r=.006) for s in(-1,1)];rope(m,.22,.63,.03,.11,3);return m
def cart():   # a two-wheeled cart to bring bags and boxes to the boat
    m=M();o=M();w,d,h=.62,1.0,.32;Q=[(-w/2,0,-d/2),(w/2,0,-d/2),(w/2,0,d/2),(-w/2,0,d/2)]
    for x,z,ww,dd in((0,-d/2,w,.02),(0,d/2,w,.02),(-w/2,0,.02,d),(w/2,0,.02,d)):b0(o,'gloss',ww,h,dd,x,h/2,z,W_,r=.008)
    b0(o,'gloss',w,.02,d,0,.01,0,(.80,.81,.80),r=.004);[rod(o,'alu',(s*w/2,h,d/2),(s*w/2,h,-d/2-.05),.014,AL) for s in(-1,1)];[T(o,'alu',[(s*w/2,h,-d/2),(s*w/2,h+.06,-d/2-.35),(s*.24,h+.10,-d/2-.52)],.014,8,AL,k=4) for s in(-1,1)];cX(o,'rubber',.018,.50,0,h+.10,-d/2-.52,BK,n=12)
    b0(o,'canvas',.30,.26,.26,-.12,.16,.26,NV,r=.05);b0(o,'canvas',.26,.34,.24,.15,.19,.20,CO,r=.05);b0(o,'bamboo',.34,.24,.26,.06,.15,-.18,SN,r=.03);m.merge(o,(0,.36,.05),rx=.0)
    for s in(-1,1):cX(m,'rubber',.25,.07,s*(w/2+.06),.25,.05,BK,n=26);cX(m,'gloss',.15,.075,s*(w/2+.06),.25,.05,(.85,.86,.86),n=22);cX(m,'steel',.03,.085,s*(w/2+.06),.25,.05,SS,n=12);rod(m,'alu',(s*.24,.38,-.40),(s*.24,.0,-.44),.013,AL)
    cX(m,'steel',.012,w+.10,0,.25,.05,SS,n=10);[rod(m,'alu',(s*w/2,.36,.05),(s*w/2,.25,.05),.012,AL) for s in(-1,1)];return m
def yakk(m,at,C,L_=2.9,rz=0):   # one kayak lying at a place
    o=M();n=17;Z=np.linspace(-L_/2,L_/2,n);A=[]
    for z in Z:
        u=abs(z)/(L_/2);w=.31*max(0,1-u**2.4)**.75+.004;k=.10*u**3;h=.26+.06*u**2;A.append([(-w,k+.16,z),(-w*.72,h-.02,z),(0,h+.02,z),(w*.72,h-.02,z),(w,k+.16,z),(w*.62,k+.03,z),(0,k,z),(-w*.62,k+.03,z),(-w,k+.16,z)])
    A=np.array(A);surf(o,'plas',A[:,:5],C,True);surf(o,'plas',A[:,4:],tuple(np.array(C)*.85),True);T(o,'black',[(.21*cos(q),.285,.46*sin(q)-.05) for q in np.linspace(0,2*pi,25)],.018,7,BK);G=[[(r*.20*cos(q),.283-.10*(1-r),r*.44*sin(q)-.05) for q in np.linspace(0,2*pi,17)] for r in(0.01,1)];surf(o,'black',G,BK);b0(o,'black',.30,.16,.03,0,.27,-.40,BK,r=.01);m.merge(o,at,rz=rz)
def yakr():   # four kayaks on a timber rack
    m=M();w=.92
    for z in(-.72,.72):
        for x in(-w/2,w/2):b0(m,'oak',.07,1.72,.07,x,.86,z,TK,r=.006)
        for y in(.18,.58,.98,1.38):b0(m,'oak',w,.07,.05,0,y,z,TKL,r=.006);[b0(m,'cotton',.10,.03,.09,s*.26,y+.048,z,(.30,.32,.34),r=.01) for s in(-1,1)]
        b0(m,'oak',w+.16,.06,.10,0,1.72,z,TK,r=.006)
    for x in(-w/2,w/2):b0(m,'oak',.05,.07,1.44,x,.32,0,TK,r=.006);b0(m,'oak',.05,.07,1.44,x,1.66,0,TK,r=.006)
    for y,C in zip((.18,.58,.98,1.38),(CO,YL,SB,(.40,.62,.38))):yakk(m,(0,y+.066,0),C)
    return m
def padr():   # paddles and oars standing in a rack on the wall
    m=M();w=1.5;[b0(m,'oak',w,.10,.05,0,y,.025,TKL,r=.008) for y in(.30,1.25)]
    for i in range(7):
        x=-.63+.21*i;C=(TKL,CO,TK,SB,YL,TKL,NV)[i];y0=.0;h=1.75 if i%3 else 1.95;rod(m,'oak',(x,y0+.40,.095),(x,h,.095),.014,TKL if i%2 else TK,9);G=[[(x+u*.085*sin(min(1,.18+v*1.15)*pi)**.55,y0+.48*(1-v) if 0 else y0+.48*v,.095+.010*(1-u*u)) for u in np.linspace(-1,1,5)] for v in np.linspace(0,1,9)];surf(m,'gloss',G,C);surf(m,'gloss',(np.array(G)-(0,0,.012)).tolist(),C,True)
        cX(m,'oak',.013,.11,x,h,.095,TK,n=10);[(rod(m,'black',(x+s*.032,y,.04),(x+s*.032,y,.125),.007,BK)) for s in(-1,1) for y in(1.25,)]
    b0(m,'oak',w,.03,.16,0,-.02,.08,TK,r=.006);return m
def wets():   # wetsuits on wide hangers along a rail
    m=M();w=1.5
    for s in(-1,1):rod(m,'steel',(s*w/2,.03,0),(s*w/2,1.75,0),.018,SS,10);rod(m,'steel',(s*w/2,.03,-.26),(s*w/2,.03,.26),.018,SS,10)
    rod(m,'steel',(-w/2,1.75,0),(w/2,1.75,0),.018,SS,10);rod(m,'steel',(-w/2,.14,0),(w/2,.14,0),.012,SS,8);g=rnd(6)
    for i in range(7):
        x=-.60+.20*i;C=(SB,CO,YL,(.40,.62,.52),SB,CO,(.60,.56,.72))[i];o=M();sh=i%3==1;P=lambda pts,z,c:upr(o,'rubber',pts,z,.075,c,r=.03)
        P([(-.20,.95),(.20,.95),(.235,1.42),(.075,1.50),(-.075,1.50),(-.235,1.42)],0,BK);P([(-.20,.98),(-.205,.62 if sh else .18),(-.075,.62 if sh else .18),(-.01,.90),(-.01,.98)],0,BK);P([(.20,.98),(.205,.62 if sh else .18),(.075,.62 if sh else .18),(.01,.90),(.01,.98)],0,BK)
        [P([(s*.20,1.43),(s*.245,1.40),(s*.31,.92 if not sh else 1.20),(s*.22,.90 if not sh else 1.18)][::s],0,C) for s in(-1,1)];P([(-.21,1.05),(.21,1.05),(.225,1.18),(-.225,1.18)],.004,C) if 0 else b0(o,'rubber',.40,.10,.084,0,1.10,0,C,r=.02);T(o,'black',[(-.20,1.46,0),(0,1.57,0),(.20,1.46,0)],.014,7,BK,k=3);T(o,'steel',[(0,1.56,0),(0,1.70,0),(.0,1.785,.02),(0,1.76,.05)],.005,5,SS,k=3);m.merge(o,(x,-.02,0),ry=pi/2+g.uniform(-.12,.12))
    return m
def bags():   # sails folded into bags on a low shelf, one still half open
    m=M();w=1.6;d=.5
    for y in(.10,.62):b0(m,'oak',w,.03,d,0,y,0,TKL,r=.005)
    [b0(m,'oak',.04,1.10,d,s*(w/2-.02),.55,0,TK,r=.006) for s in(-1,1)];b0(m,'oak',w,.03,d,0,1.115,0,TKL,r=.005)
    for x,y,l,r_,C in((-.38,.12,.66,.17,NV),(.36,.12,.70,.19,CO),(-.40,.64,.62,.16,YL),(.34,.64,.72,.18,(.90,.90,.88))):
        o=M();L(o,'canvas',[(0,0),(r_*.8,0),(r_,.05),(r_*1.03,l*.5),(r_*.98,l-.10),(r_*.45,l-.01),(r_*.38,l+.03),(r_*.55,l+.07),(0,l+.05)],(0,0,0),C,n=22,sm=2);ring(o,'cotton',r_*.42,.010,(0,l+.01,0),(.95,.93,.86),n=20,q=6);T(o,'cotton',[(-.03,.10,r_*1.02),(0,l*.5,r_*1.16),(.03,l-.14,r_*1.0)],.014,6,(.95,.93,.86),k=4);m.merge(o,(x-l/2,y+r_,0),rz=-pi/2)
    BW(m,'cotton',.62,.09,.40,(-.36,1.18,0),RP,r=.035,puff=.02,seg=.08);BW(m,'cotton',.56,.07,.36,(-.34,1.26,.01),RP,r=.03,puff=.02,seg=.08);rope(m,.35,1.13,0,.15,4);return m
# ---------- the café
def coun():   # the café's counter: boards, a pale top, a glass case of pastries, cups on the machine's side
    m=M();w,d=2.40,.72;b0(m,'black',w-.10,.09,d-.12,0,.045,-.02,BK,r=.004);n=20;[b0(m,'gloss',w/n-.006,.90,.03,-w/2+w*(i+.5)/n,.53,d/2-.02,(SB,(.52,.73,.80),(.40,.63,.72))[i*7%3],r=.006) for i in range(n)];[b0(m,'gloss',.03,.90,d-.03,s*(w/2-.015),.53,0,SB,r=.006) for s in(-1,1)];b0(m,'matte',w-.05,.88,.02,0,.52,-d/2+.10,(.86,.86,.84),r=.002)
    b0(m,'slate' if 0 else 'conc',w+.08,.045,d+.08,0,1.0,0,(.93,.92,.88),r=.012);x0=-.52
    b0(m,'steel',1.10,.03,.46,x0,1.037,.02,SS,r=.004);[b0(m,'clear',1.08,.42,.006,x0,1.26,.02+s*.225,(1,1,1),r=.001) for s in(1,)];[b0(m,'clear',.006,.42,.45,x0+s*.54,1.26,.02,(1,1,1),r=.001) for s in(-1,1)];b0(m,'clear',1.08,.006,.45,x0,1.475,.02,(1,1,1),r=.001);b0(m,'clear',1.06,.006,.40,x0,1.25,.01,(1,1,1),r=.001);[rod(m,'steel',(x0+s*.54,1.05,.245),(x0+s*.54,1.475,.245),.006,SS) for s in(-1,1)]
    for y,z in((1.055,.0),(1.255,-.0)):
        for i in range(5):
            x=x0-.42+.21*i;k=(i+(y>1.2)*2)%4;cY(m,'ceramic',.085,.008,x,y,z+.02,W_,n=22)
            if k==0:T(m,'matte',[(x-.055,y+.035,z+.055),(x-.02,y+.045,z),(x+.03,y+.045,z),(x+.06,y+.035,z+.05)],.026,10,(.72,.44,.18),k=4)
            elif k==1:[S(m,'matte',.030,(x+.035*cos(a),y+.032,z+.02+.035*sin(a)),(.60,.36,.17),n=10) for a in(0,2.1,4.2)]
            elif k==2:ring(m,'matte',.042,.021,(x,y+.03,z+.02),(.80,.56,.28),n=22,q=9);ring(m,'gloss',.042,.0145,(x,y+.040,z+.02),(.93,.62,.60),n=22,q=8)
            else:L(m,'matte',[(0,0),(.032,0),(.044,.045),(.052,.06),(.035,.085),(0,.092)],(x,y+.008,z+.02),(.66,.42,.20),n=16,sm=2);S(m,'gloss',.012,(x,y+.10,z+.02),(.30,.25,.52),n=8)
    [cY(m,'ceramic',.036-.002*j,.055,.30+.085*(i%4),1.024+.058*j,-.20+.09*(i//4),(W_,SB)[(i+j)%2],n=16) for i in range(8) for j in range(2+i%2)]
    b0(m,'black',.20,.14,.20,.92,1.09,.10,BK,r=.02);o=M();b0(o,'black',.22,.16,.015,0,.08,0,BK,r=.008);m.merge(o,(.92,1.17,.10),rx=-.5);L(m,'ceramic',[(0,0),(.05,0),(.06,.05),(.045,.14),(.03,.17),(0,.17)],(.62,1.022,.18),CO,n=18,sm=2);[T(m,'leafm',[(.62,1.19,.18),(.62+.03*cos(a),1.27,.18+.03*sin(a)),(.62+.08*cos(a),1.36+.02*sin(3*a),.18+.08*sin(a))],.004,5,(.30,.48,.22),k=2) for a in np.linspace(0,6,7)];return m
def icec():   # a chest of ice cream under curved glass
    m=M();w,d=1.30,.66;b0(m,'gloss',w,.74,d,0,.44,0,W_,r=.03);b0(m,'black',w-.08,.07,d-.08,0,.035,0,BK,r=.004);[b0(m,'gloss',w+.004,.045,d+.004,0,y,0,C,r=.004) for y,C in((.30,CO),(.36,YL),(.42,SB))];b0(m,'steel',w+.02,.03,d+.02,0,.825,0,SS,r=.008)
    F=[(.96,.93,.84),(.42,.25,.15),(.93,.62,.66),(.62,.82,.64),(.96,.80,.45),(.72,.62,.82),(.88,.74,.55),(.95,.55,.40)]
    for i in range(8):
        x=-.45+.30*(i%4);z=-.13+.27*(i//4);b0(m,'steel',.26,.02,.235,x,.842,z,SS,r=.004);BW(m,'matte',.24,.09,.215,(x,.875,z),F[i],r=.03,puff=.018,seg=.03)
        o=M();S(o,'matte',.030,(0,0,0),F[i],n=10);m.merge(o,(x+.04,.93,z));T(m,'steel',[(x+.08,.90,z+.03),(x+.11,.98,z+.09)],.007,6,SS)
    Q=[[(x,.84+.34*sin(a),-.30+.63*(1-cos(a)) if 0 else .32-.62*(a/(pi/2))**1.4) for a in np.linspace(0,pi/2,9)] for x in(-w/2+.03,w/2-.03)];surf(m,'clear',Q,(1,1,1),True);surf(m,'clear',Q,(1,1,1));T(m,'steel',[(-w/2+.03,1.18,-.30),(w/2-.03,1.18,-.30)],.012,8,SS);[T(m,'steel',q,.008,6,SS) for q in Q];[rod(m,'steel',(s*(w/2-.03),.84,-.30),(s*(w/2-.03),1.18,-.30),.010,SS) for s in(-1,1)]
    for i in range(3):[L(m,'matte',[(0,0),(.004,0),(.026,.12),(.022,.12),(0,.02)],(-.40+.09*i,1.19+.022*j,-.30),(.82,.60,.34),n=14) for j in range(4)] if 0 else None
    return m
def ctab():
    m=M();L(m,'gloss',[(0,0),(.24,0),(.24,.012),(.05,.035),(.028,.06),(.028,.70),(.10,.715),(0,.72)],(0,0,0),W_,n=28,sm=0);n=9;R_=.38
    for i in range(n):x=-R_+2*R_*(i+.5)/n;l=2*(max(0,R_**2-(abs(x)+R_/n*.3)**2))**.5;b0(m,'oak',2*R_/n-.006,.022,max(.12,l),x,.732,0,TKL if i%2 else TK,r=.006)
    ring(m,'gloss',R_+.010,.014,(0,.732,0),W_,n=40,q=7);return m
def cchr(C1=SB,C2=W_):   # a café chair of bent tube with a woven seat, light enough to stack
    m=M()
    for s in(-1,1):T(m,'gloss',[(s*.20,.0,.21),(s*.20,.43,.20),(s*.20,.455,.0),(s*.20,.445,-.17),(s*.19,.62,-.215),(s*.17,.82,-.26)],.0115,8,W_,k=3);T(m,'gloss',[(s*.20,.44,-.15),(s*.215,.0,-.25)],.0115,8,W_)
    T(m,'gloss',[(-.17,.82,-.26),(-.09,.855,-.272),(.09,.855,-.272),(.17,.82,-.26)],.0115,8,W_,k=3);cX(m,'gloss',.010,.40,0,.44,.195,W_,n=10);cX(m,'gloss',.010,.40,0,.44,-.165,W_,n=10)
    n=15
    for i in range(n):z=-.155+.345*i/(n-1);T(m,'cord',[(-.20,.452,z),(0,.440,z),(.20,.452,z)],.0095,6,C1 if i%3 else C2,k=2)
    for i in range(8):y=.56+.032*i;z=-.196-.052*(y-.56)/.26*1.15;w=.193-.02*(y-.56)/.26;T(m,'cord',[(-w,y,z),(0,y,z-.012),(w,y,z)],.0095,6,C1 if i%3 else C2,k=2)
    return m
def dayb():   # a big round bed of woven cord with a hood of cloth
    m=M();R_=.92;L(m,'rattan',[(0,.06),(R_-.06,.06),(R_,.12),(R_+.02,.28),(R_-.03,.33),(0,.33)],(0,0,0),SN,n=44);[cY(m,'oak',.03,.07,.7*cos(a),0,.7*sin(a),TK,n=10) for a in np.arange(.78,6.3,pi/2)]
    L(m,'canvas',[(0,0),(R_-.10,0),(R_-.055,.05),(R_-.06,.11),(R_-.12,.15),(0,.165)],(0,.325,0),(.93,.91,.85),n=44,sm=2)
    n=9;A=np.linspace(pi*1.02,pi*1.98,n)
    for k in range(4):
        e=.30+.36*k;T(m,'rattan' if 0 else 'oak',[(R_*cos(a)*1.0,.30+1.15*sin((a-pi)*1.0)*-0+1.18*sin(e)*max(0,sin(a-pi))**.5,-R_*abs(sin(a))*cos(e)*1.0) for a in np.linspace(pi,2*pi,21)],.014,7,TK)
    G=[[(R_*cos(a),.30+1.19*sin(e)*max(0,sin(a-pi))**.5,-R_*abs(sin(a))*cos(e)) for a in np.linspace(pi,2*pi,21)] for e in np.linspace(.06,1.38,12)];surf(m,'linen',G,(.95,.93,.88));surf(m,'linen',(np.array(G)*(.995,.998,.99)).tolist(),(.90,.88,.82),True)
    for x,z,C,r_ in((-.42,-.36,SB,.3),(.0,-.52,W_,0),(.42,-.36,CO,-.3)):o=M();BW(o,'linen',.44,.44,.14,(0,.22,0),C,r=.055,puff=.03,seg=.08);m.merge(o,(x,.47,z),rx=-.35,ry=r_)
    return m
# ---------- the sailing school
def simu():   # a little boat on a round foot that tips and turns: to learn tiller and sail before going out
    m=M();cY(m,'black',.62,.03,0,0,0,BK,n=40);L(m,'steel',[(0,.03),(.30,.03),(.20,.10),(.12,.16),(.12,.26),(0,.28)],(0,0,0),SS,n=28,sm=1);o=M();H=Hull(2.1,lambda t:.52*(.84+.16*sin(pi/2*t/.45) if t<.45 else max(0,1-((t-.45)/.55)**2.4)**.85),lambda t:.36+.10*max(0,t-.4)**1.4*2,lambda t:.0+.13*max(0,(t-.62)/.38)**2+.04*max(0,(.25-t)/.25),p=2.0,th=.02,rake=.14)
    H.skin(o,'oak','oak',TKL,TK,n=22);H.stern(o,'oak',TKL,.03);H.rim(o,'oak',.018,W_,n=22);H.floor(o,'oak',.10,.03,.70,TK,n=5);H.deck(o,'oak',.66,.99,TKL,n=6,k=6,seam=SEAM,crown=.02)
    for s in(-1,1):surf(o,'oak',[[(s*(H.wide(t,.27)-.002),.27,H.z(t)),(s*(H.wide(t,.27)-.20),.27,H.z(t))] for t in np.linspace(.04,.62,8)],TKL,s<0)
    zm=H.z(.68);cY(o,'alu',.020,1.72,0,.30,zm,AL,n=10);rod(o,'alu',(0,.78,zm-.02),(0,.76,zm-1.12),.014,AL);sailc(o,(0,.82,zm-.03),(0,1.96,zm-.028),(0,.80,zm-1.05),.10,.16,[RP]*3+[CO]*2+[RP]*7,12,7);rod(o,'oak',(0,.44,H.z(0)),(.04,.50,H.z(0)+.62),.012,TK);T(o,'cotton',[(0,.76,zm-1.0),(.10,.45,-.45),(.16,.30,-.30)],.006,5,CO,k=3);m.merge(o,(0,.27,0),rz=.07);return m
def wind():   # a magnetic board: the wind from above, little boats at every angle to it
    m=M();w,h=1.30,1.0;b0(m,'gloss',w,h,.02,0,0,.012,(.93,.95,.95),r=.006);[b0(m,'oak',w+.05,.045,.035,0,s*h/2,.018,TKL,r=.008) for s in(-1,1)];[b0(m,'oak',.045,h+.045,.035,s*w/2,0,.018,TKL,r=.008) for s in(-1,1)];z=.024
    def P(pts,C,dz=0.):upr(m,'gloss',pts,z+dz,.006,C,r=.0015)
    def turn(pts,a,c,k=1):return [(c[0]+k*(x*cos(a)-y*sin(a)),c[1]+k*(x*sin(a)+y*cos(a))) for x,y in pts]
    P(turn([(-.022,.09),(.022,.09),(.022,-.01),(.06,-.01),(0,-.09),(-.06,-.01),(-.022,-.01)][::-1],0,(0,.36)),NV)
    T(m,'gloss',[(.30*cos(a),-.05+.30*sin(a),z+.002) for a in np.linspace(0,2*pi,49)],.0025,5,(.60,.68,.72));P([(0,-.05),(.21,.165),(.0,.255),(-.21,.165)],(.95,.80,.78),-.002)
    bt=[(-.028,-.07),(.028,-.07),(.036,-.01),(.025,.05),(0,.09),(-.025,.05),(-.036,-.01)]
    for a,C,sa in((.80,CO,.35),(1.57,YL,.8),(2.45,SB,1.25),(3.1416,(.45,.65,.45),1.45),(-2.45,SB,1.25),(-1.57,YL,.8),(-.80,CO,.35)):
        c=(-.30*sin(a),-.05+.30*cos(a));P(turn(bt,a,c),C,.003);q=(a-sa*np.sign(a) if abs(a)<3.1 else a-1.45);e=turn([(0,.03)],a,c)[0];d=(-sin(q)*-.10,cos(q)*-.10);T(m,'black',[(*e,z+.012),(e[0]+d[0]*.5-d[1]*.10,e[1]+d[1]*.5+d[0]*.10,z+.012),(e[0]+d[0],e[1]+d[1],z+.012)],.0045,6,BK,k=2)
    [cZ(m,'gloss',.016,.012,.54,-.38+.07*i,z,(CO,YL,SB,NV)[i],n=16) for i in range(4)];b0(m,'oak',.40,.015,.05,-.35,-h/2+.03,.045,TKL,r=.004);[rod(m,'gloss',(-.50+.16*i,-h/2+.045,.05),(-.39+.16*i,-h/2+.045,.05),.007,(NV,CO)[i%2]) for i in range(2)];return m
def flgs():   # a string of bright signal flags, made up of plain shapes
    m=M();W_f=3.2;n=11;y=lambda x:-.16*(1-(x/(W_f/2))**2)-.04;T(m,'cotton',[(x,y(x),.02) for x in np.linspace(-W_f/2,W_f/2,25)],.005,5,(.92,.90,.84));Q=(CO,NV,YL,W_,SB)
    for i in range(n):
        x=-W_f/2+W_f*(i+.5)/n;w=.22;h=.20;yt=y(x)-.006;a,b_=Q[i*2%5],Q[(i*2+3)%5];k=i%5
        def P(X0,X1,Y0,Y1,C):
            G=[[(x+w*(u-.5),yt-h*v,.02+.010*sin(u*5+i)*v) for v in np.linspace(Y0,Y1,4)] for u in np.linspace(X0,X1,5)];surf(m,'cotton',G,C);surf(m,'cotton',(np.array(G)-(0,0,.0015)).tolist(),C,True)
        if k==0:P(0,.5,0,1,a);P(.5,1,0,1,b_)
        elif k==1:P(0,1,0,.33,a);P(0,1,.33,.67,b_);P(0,1,.67,1,a)
        elif k==2:P(0,.33,0,1,a);P(.33,.67,0,.33,a);P(.33,.67,.33,.67,b_);P(.33,.67,.67,1,a);P(.67,1,0,1,a)
        elif k==3:P(0,1,0,.5,a);P(0,1,.5,1,b_)
        else:P(0,.5,0,.5,a);P(.5,1,0,.5,b_);P(0,.5,.5,1,b_);P(.5,1,.5,1,a)
    return m
def hull_():   # a lamp made like the frame of a rowing boat: bent ribs and long laths, lamps inside
    m=M();o=M();H=Hull(2.3,lambda t:.40*max(0,1-abs(2*t-1)**2.6)**.7+.004,lambda t:.40+.14*(2*t-1)**2,lambda t:.0+.22*abs(2*t-1)**3,p=1.7,th=.0)
    for t in np.linspace(.07,.93,13):H.rib(o,'oak',t,.010,TKL)
    for a in(0,.25,.5,.75,1.):[T(o,'oak',[(s*x,y,z) for t in np.linspace(.0,1,25) for x,y,z in(H.at(t,a),)],.009,6,TK) for s in((-1,1) if a else (1,))]
    m.merge(o,(0,-1.05,0),ry=pi/2)
    for x in(-.62,0,.62):S(m,'glow',.075,(x,-.72,0),(1.,.94,.80),n=16);rod(m,'black',(x,-.65,0),(x,-.02,0),.004,BK,5);cY(m,'brass',.022,.05,x,-.665,0,(.92,.72,.35),n=12)
    b0(m,'oak',1.5,.03,.10,0,-.015,0,TKL,r=.01);[rod(m,'black',(s*.72,-.02,0),(s*.98,-.52,0),.003,BK,4) for s in(-1,1)];return m
def harb():   # the desk of whoever keeps the harbor: berths on a sloping board, a radio, keys
    m=M();w,d=1.60,.80;b0(m,'oak',w,.035,d,0,.74,0,TKL,r=.01);[b0(m,'oak',.42,.70,d-.08,s*(w/2-.23),.36,0,W_,r=.012) for s in(-1,)];[(b0(m,'oak',.38,.20,.02,-(w/2-.23),.15+.22*i,d/2-.035,(.93,.93,.90),r=.006),cX(m,'brass',.008,.12,-(w/2-.23),.15+.22*i,d/2-.012,(.92,.72,.35),n=8)) for i in range(3)];b0(m,'oak',.04,.72,d-.08,w/2-.04,.36,0,W_,r=.008);b0(m,'oak',w-.10,.36,.02,0,.54,-d/2+.06,W_,r=.004)
    o=M();b0(o,'oak',.74,.50,.022,0,.25,0,TK,r=.006);b0(o,'gloss',.68,.44,.006,0,.25,.013,(.70,.84,.88),r=.002);b0(o,'gloss',.60,.018,.004,0,.25,.018,SN,r=.001)
    for i in range(6):
        x=-.25+.10*i
        for s in(-1,1):b0(o,'gloss',.008,.11,.004,x,.25+s*.064,.018,SN,r=.001);(upr(o,'gloss',[(x+.028,.25+s*.03),(x+.062,.25+s*.03),(x+.066,.25+s*.07),(x+.045,.25+s*.105),(x+.024,.25+s*.07)][::s],.020,.006,(CO,W_,YL,NV)[(i*3+s)%4],r=.001) if (i+s)%4 else None)
    m.merge(o,(-.28,.80,-.12),rx=-.95);b0(m,'black',.30,.12,.22,.46,.82,-.18,BK,r=.015);b0(m,'glow',.11,.045,.004,.40,.84,-.068,(.55,.90,.80),r=.001);[cZ(m,'steel',.015,.012,.50+.05*i,.835,-.07,SS,n=14) for i in range(2)];b0(m,'black',.05,.10,.035,.70,.81,.02,BK,r=.012);T(m,'black',[(.60,.80,-.10),(.68,.765,-.12),(.74,.765,-.02),(.70,.77,.02)],.005,5,BK,k=4)
    BW(m,'paper',.26,.02,.19,(.30,.768,.17),W_,r=.004);rod(m,'gloss',(.48,.768,.12),(.52,.768,.24),.005,NV);[(ring(m,'brass',.011,.002,(.10+.05*i,.762,.24),(.92,.72,.35),n=12,q=5),b0(m,'gloss',.022,.006,.045,.10+.05*i,.762,.28,(CO,YL,SB)[i],r=.002)) for i in range(3)];return m
_n='Marina';_1=['#ffffff'];_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e'];HM=['#ffffff','#a9c4cf','#e9c9a8','#b9c7a6','#d8a79c','#c8c8c8']
add12(_n,'Outdoor sports',[('mr_slp','Small cruising sloop',_h+'sailboat sail yacht weekend '+_k,btslp,HM),('mr_cat','Beach catamaran',_h+'sail two hulls '+_k,btcat,HM),('mr_bow','Open motorboat with a sun top',_h+'speedboat bowrider outboard '+_k,btbow,HM),('mr_cab','Cabin cruiser',_h+'motorboat yacht weekend '+_k,btcab,HM),('mr_yak','Rack with four kayaks','boat paddle storage '+_k,yakr,_1),('mr_wet','Wetsuits on a rail','surf diving clothes rack '+_k,wets,_1)])
add12(_n,'Outdoors',[('mr_pow','Power and water post for boats','electricity hose pedestal light '+_k,powr,_1),('mr_rng','Life ring on a post','buoy safety rescue '+_k,buoyp,_1),('mr_box','White dock box with a coil of rope','storage chest '+_k,dockb,_1),('mr_crt','Two-wheeled dock cart','trolley wagon bags '+_k,cart,_1),('mr_day','Round daybed with a sun hood','lounger bed beach '+_k,dayb,_1)])
add12(_n,'Kitchen',[('mr_cou','Café counter with a pastry case','bar coffee shop bakery serving '+_k,coun,_1),('mr_ice','Ice cream chest with eight flavors','freezer gelato shop '+_k,icec,_1)])
add12(_n,'Tables',[('mr_tab','Round slatted café table','bistro outdoor '+_k,ctab,_O),('mr_dsk','Harbor desk with a map of the berths','office radio keys marine '+_k,harb,_1)])
add12(_n,'Seating',[('mr_chr','Woven cord café chair','bistro outdoor stacking '+_k,cchr,HM)])
add12(_n,'Storage',[('mr_bag','Sail bags on a low shelf','sails rope storage '+_k,bags,_1)])
add12(_n,'Play',[('mr_sim','Practice boat on a swivel foot','learn to sail simulator school '+_k,simu,_1)])
add12(_n,'Storage',[('mr_pad','Paddles and oars in a wall rack','boat paddle storage '+_k,padr,_1)],'w')
add12(_n,'Wall art',[('mr_wnd','Magnet board: boats and the wind','sailing lesson school board '+_k,wind,_1),('mr_flg','String of bright signal flags','bunting garland pennant '+_k,flgs,_1)],'w')
add12(_n,'Lamps',[('mr_lmp','Hanging lamp like the frame of a boat','pendant ribs wood '+_k,hull_,_O)],'c')
LAMP.update(mr_lmp=(1,2.4),mr_pow=(1,.5))
KIT2+=KIT12[K125:]
