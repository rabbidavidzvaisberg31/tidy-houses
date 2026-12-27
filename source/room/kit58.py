"""For the stilt house of Chiloe: a rowing boat, a wood cookstove, wool, baskets, potatoes of every color, shingle patterns (kit2's namespace, after kit57). Our own designs of everyday island things."""
K58=len(KIT12);SEA_,OCH,CRE,WNE,MOS=(.07,.22,.27),(.62,.34,.09),(.88,.84,.74),(.36,.07,.09),(.17,.24,.11);NAT=(.62,.45,.30);WL=((.80,.74,.62),(.36,.30,.25),(.55,.12,.09),(.14,.30,.34),(.68,.46,.16),(.24,.33,.18))
def pl_boa():   # wooden rowing boat with oars, painted in two colors, ribs and three benches
    m=M();L_=3.6;U=np.linspace(0,1,25)
    hw=lambda t:.64*np.sin(pi*min(.985,.02+.80*t+.0))**.72 if t<.62 else .64*max(0,(1-((t-.62)/.38)**2.3))**.8*np.sin(pi*.516)**.72;sh=lambda t:.50+.22*(2*t-.9)**2;kl=lambda t:.10*max(0,t-.55)**1.5*2
    def hull(o,ins):   # girth runs from the keel to the gunwale
        G=[(0,0),(.45,.05),(.80,.22),(.94,.50),(1,1)];r=[]
        for t in U:
            w=max(.012,hw(t)-ins);y0,y1=kl(t)+ins,sh(t);r.append([((t-.5)*L_,y0+(y1-y0)*b,s*w*a) for s,(a,b) in([(-1,g) for g in G[::-1]]+[(1,g) for g in G[1:]])])
        return r
    H=hull(m,0);[sheet7(m,'matte',[r[a_:b_] for r in H],c_,.022) for a_,b_,c_ in((1,8,SEA_),(0,2,CRE),(7,9,CRE))]
    for s in(-1,1):T(m,'pine',[((t-.5)*L_,sh(t),s*hw(t)) for t in U],.022,6,OCH,k=1)
    for i in(3,6,9,12,15,18,21):T(m,'pine',[(p[0],p[1]+.014,p[2]*.985) for p in H[i]],.013,5,NAT,k=2)
    T(m,'pine',[((1-.5)*L_,.10,0),((1-.5)*L_+.05,.40,0),((1-.5)*L_+.07,.80,0)],.032,7,OCH,k=5)
    plank7=lambda t,w:b0(m,'pine',w,.028,2*hw(t)*.94,(t-.5)*L_,.38,0,NAT,r=.006);plank7(.20,.24);plank7(.46,.24);plank7(.72,.22);b0(m,'pine',2.3,.02,.34,-.15,.09,0,NAT,r=.004)
    tb=hw(0);slab_=[(0,.12)];b0(m,'matte',.03,.42,2*tb*.92,-.5*L_+.012,.37,0,SEA_,r=.01)
    for s in(-1,1):
        o=M();cX(o,'pine',.020,2.0,0,0,0,NAT,n=10);b0(o,'pine',.52,.016,.12,1.20,0,0,CRE,r=.006);m.merge(o,(-.05,.47,s*.20),ry=s*.07,rz=.02);T(m,'black',[((.40-.5)*L_,sh(.4),s*hw(.4)),((.40-.5)*L_,sh(.4)+.07,s*hw(.4))],.010,6,(.1,.1,.1))
    T(m,'cotton',[(1.80,.78,0),(1.6,.62,.05),(1.35,.45,.12),(1.2,.40,.0),(1.32,.40,-.12),(1.45,.41,0),(1.3,.42,.09)],.011,6,CRE,k=6);return m
def pl_stv():   # the island cookstove: iron and cream enamel, rail, warming oven, kettle, socks drying above
    m=M();W,D=1.05,.62;EN=(.86,.82,.70);b0(m,'enamel',W,.60,D,0,.46,0,EN,r=.02);b0(m,'black',W+.05,.04,D+.05,0,.80,0,(.07,.07,.07),r=.008);b0(m,'black',W-.05,.13,D-.06,0,.085,0,(.07,.07,.07),r=.01);[ring(m,'black',r,.005,(x,.822,.02),(.2,.2,.2),n=30,q=5) for x in(-.30,.12) for r in(.125,.08)]
    for x,w,h,y in((-.30,.30,.17,.62),(.17,.52,.40,.50),(-.30,.30,.15,.36)):b0(m,'enamel',w,h,.022,x,y,D/2+.010,EN,r=.010);b0(m,'brass',w+.012,h+.012,.008,x,y,D/2+.002,(1,1,1),r=.006);T(m,'brass',[(x-w*.28,y+h*.32,D/2+.024),(x-w*.28,y+h*.32,D/2+.05),(x+w*.28,y+h*.32,D/2+.05),(x+w*.28,y+h*.32,D/2+.024)],.007,6,(1,1,1))
    b0(m,'glow',.18,.020,.006,-.30,.575,D/2+.022,(1.,.42,.10),r=.002);T(m,'brass',[(-W/2+.05,.76,D/2+.03),(-W/2+.05,.76,D/2+.10),(W/2-.05,.76,D/2+.10),(W/2-.05,.76,D/2+.03)],.011,8,(1,1,1));cY(m,'black',.075,1.65,-.30,.80,-.19,(.08,.08,.08),n=18);cY(m,'black',.082,.025,-.30,1.7,-.19,(.08,.08,.08),n=18);b0(m,'enamel',.62,.24,.28,.20,1.30,-.18,EN,r=.02);[b0(m,'black',.035,.42,.20,x,1.0,-.20,(.07,.07,.07),r=.008) for x in(-.06,.46)];b0(m,'brass',.05,.05,.02,.20,1.30,-.032,(1,1,1),r=.02)
    L(m,'steel',[(0,0),(.105,0),(.11,.02),(.10,.11),(.055,.16),(.05,.175),(0,.19)],(-.30,.822,.05),(.8,.8,.78),n=28,sm=2);S(m,'black',.017,(-.30,1.03,.05),(.1,.1,.1),n=10);T(m,'steel',[(-.21,.88,.05),(-.15,.95,.05),(-.13,1.0,.05)],.013,8,(.8,.8,.78),k=5);T(m,'black',[(-.39,.95,.05),(-.36,1.08,.05),(-.24,1.08,.05),(-.21,.95,.05)],.008,6,(.1,.1,.1),k=6)
    L(m,'enamel',[(0,0),(.12,0),(.13,.02),(.13,.14),(.135,.145),(.125,.145),(0,.14)],(.12,.822,.02),SEA_,n=30,sm=0);L(m,'enamel',[(.133,0),(.10,.025),(.015,.035),(0,.036)],(.12,.965,.02),SEA_,n=30,sm=2);S(m,'black',.015,(.12,1.01,.02),(.1,.1,.1),n=10)
    T(m,'pine',[(-.10,1.75,.10),(.50,1.75,.10)],.011,7,NAT);[T(m,'black',[(x,1.75,.10),(x,1.75,-.30),(x,1.70,-.30)],.006,5,(.1,.1,.1)) for x in(-.08,.48)]
    for i,x in enumerate((.0,.10,.24,.34)):
        o=M();c=WL[(2,2,3,3)[i]];BW(o,'wool',.075,.20,.030,(0,-.10,0),c,r=.013,puff=.008,seg=.03);BW(o,'wool',.075,.055,.13,(0,-.215,.045),c,r=.02,puff=.008,seg=.03);b0(o,'wool',.078,.035,.034,0,-.018,0,CRE,r=.01);m.merge(o,(x,1.75,.10))
    return m
def pl_pot():   # basket of island potatoes: purple, red, gold, pink, long and round
    m=M();L(m,'rattan',[(0,0),(.20,0),(.25,.05),(.285,.17),(.27,.17),(.235,.06),(0,.02)],(0,0,0),(1.05,.95,.78),n=34);ring(m,'rattan',.278,.013,(0,.17,0),(.9,.75,.5),n=36,q=6);[T(m,'rattan',[(s*.27,.16,-.07),(s*.31,.23,-.03),(s*.31,.23,.03),(s*.27,.16,.07)],.010,6,(.9,.75,.5),k=5) for s in(-1,1)]
    R=np.random.default_rng(6);C_=((.15,.07,.17),(.42,.10,.10),(.66,.47,.20),(.62,.33,.30),(.30,.19,.13),(.22,.09,.22))
    for i in range(64):
        a=i*2.39996;r=.235*np.sqrt((i%40+.5)/40);y=.10+.10*(1-(r/.26)**2)+(.045 if i>=40 else 0);r*=(1 if i<40 else .72);o=M();S(o,'matte',.030*R.uniform(.85,1.2),(0,0,0),C_[i%6],sy=R.uniform(.75,.95),n=9,sx=R.uniform(1.1,1.9));m.merge(o,(r*np.cos(a),y,r*np.sin(a)),ry=R.uniform(0,3),rz=R.uniform(-.4,.4))
    return m
def pl_shi():   # board that shows the shingle cuts of the island
    m=M();b0(m,'pine',.92,1.16,.018,0,0,.009,NAT,r=.004);K_=['r','d','s','p','h','w'];rows=6
    for j in range(rows):
        for i in range(6):
            x=(i-2.5)*.145;y=.45-.175*j;c=((.62,.36,.20),(.70,.48,.30),(.52,.30,.18))[(i*2+j)%3] if j%2 else (SEA_,OCH,CRE)[j//2];w=.068;q={'r':[(-w,.09),(-w,-.03)]+[(w*np.cos(t),-.03+w*.95*np.sin(t)) for t in np.linspace(-pi,0,11)]+[(w,-.03),(w,.09)],'d':[(-w,.09),(-w,-.02),(0,-.095),(w,-.02),(w,.09)],'s':[(-w,.09),(-w,-.085),(-w*.33,-.085),(-w*.33,-.05),(w*.33,-.05),(w*.33,-.085),(w,-.085),(w,.09)],'p':[(-w,.09),(-w,-.04),(-w*.45,-.095),(w*.45,-.095),(w,-.04),(w,.09)],'h':[(-w,.09),(-w,-.095),(0,-.03),(w,-.095),(w,.09)],'w':[(-w,.09),(-w,-.05),(-w*.5,-.095),(0,-.05),(w*.5,-.095),(w,-.05),(w,.09)]}[K_[j]]
            q=np.array(q[1:-1] if K_[j]=='r' and 0 else q);C0=q.mean(0);n=len(q);V=np.r_[np.c_[q,np.full(n,.027)],[[*C0,.027]]];
            upr(m,'pine',[tuple(v) for v in q][::-1] if 0 else [tuple(v) for v in q],0,0.0001,c,r=.0) if 0 else fan7(m,'pine',q+np.array([x,y]),.019,.010,c)
    for s in(-1,1):S(m,'black',.008,(s*.43,.55,.02),(.1,.1,.1),n=8)
    return m
def fan7(m,mat,Q,z,t,C):   # a flat shape of any outline, by ears: front face and edges
    Q=np.array(Q,float);A=.5*np.sum(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]);Q=Q if A>0 else Q[::-1];n=len(Q);ix=list(range(n));F=[];cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);g=0
    while len(ix)>3 and g<200:
        g+=1
        for k in range(len(ix)):
            a,b,c=ix[k-1],ix[k],ix[(k+1)%len(ix)]
            v_=cr(Q[a],Q[b],Q[c])
            if abs(v_)<1e-9:ix.pop(k);break
            if v_<0:continue
            if any(cr(Q[a],Q[b],Q[p])>1e-9 and cr(Q[b],Q[c],Q[p])>1e-9 and cr(Q[c],Q[a],Q[p])>1e-9 for p in ix if p not in(a,b,c)):continue
            F.append([a,b,c]);ix.pop(k);break
    F.append(ix);V=np.c_[Q,np.full(n,z+t)];m.add(mat,V,np.array(F),V[:,:2]*1.,C,np.tile((0,0,1.),(n,1)));P=[];N=[];G=[]
    for i in range(n):a,b=Q[i],Q[(i+1)%n];d=(b-a)/(np.linalg.norm(b-a)+1e-9);k=len(P);P+=[(*a,z),(*b,z),(*b,z+t),(*a,z+t)];N+=[(d[1],-d[0],0)]*4;G+=[[k,k+1,k+2],[k,k+2,k+3]]
    m.add(mat,np.array(P),np.array(G),np.array(P)[:,:2],[c*.7 for c in C],np.array(N,float))
def pl_wol():   # raw wool, skeins dyed with plants and a drop spindle
    m=M();L(m,'rattan',[(0,0),(.21,0),(.25,.08),(.26,.24),(.245,.24),(.235,.08),(0,.02)],(0,0,0),(1.0,.88,.70),n=34);R=np.random.default_rng(2)
    for i in range(9):
        a=i*2.4;r=.15*np.sqrt(i/9);o=M();c=WL[i%6]
        for k in range(5):T(o,'wool',[(.095*np.cos(t)*(1+.05*k),.012*(k-2)+.006*np.sin(5*t+k),.055*np.sin(t)*(1+.12*(k%3))) for t in np.linspace(0,2*pi,19)],.016,6,[q*(1+.06*(k-2)) for q in c],k=1)
        BW(o,'wool',.030,.075,.125,(0,0,0),[q*.9 for q in c],r=.014,puff=.004,seg=.03);m.merge(o,(r*np.cos(a),.245+.030*(1-i/9)+.012*(i%2),r*np.sin(a)),ry=R.uniform(0,3),rx=R.uniform(-.25,.25))
    o=M();cY(o,'pine',.006,.34,0,0,0,NAT,n=8);cY(o,'pine',.040,.012,0,.03,0,NAT,n=20);L(o,'wool',[(.007,.045),(.026,.07),(.030,.12),(.008,.19)],(0,0,0),WL[0],n=16,sm=2);m.merge(o,(.12,.20,.13),rz=-.45,rx=.3);return m
def pl_ben():   # settle by the stove: a box seat with sheepskins, and wood under it
    m=M();W,D=1.55,.50;b0(m,'pine',W,.04,D,0,.42,0,NAT,r=.01);[b0(m,'pine',.04,.86,D,x*(W/2-.02),.43,0,NAT,r=.012) for x in(-1,1)];b0(m,'pine',W-.06,.025,D-.04,0,.05,0,NAT,r=.004);[b0(m,'pine',W-.08,.10,.022,0,y,-D/2+.03,NAT,r=.006) for y in(.56,.70,.84)];b0(m,'pine',.03,.38,D-.04,0,.23,0,NAT,r=.004);b0(m,'pine',W-.08,.05,.025,0,.385,D/2-.02,NAT,r=.006);R=np.random.default_rng(4)
    for s in(-1,1):
        for j in range(3):
            for i in range(6-j%2):r=R.uniform(.043,.052);cZ(m,'walnut',r,D-.10,s*.385+(i-(5-j%2)/2)*.105,.115+.092*j,-D/2+.06,(.50,.38,.27),n=9)
    g=17;u=np.linspace(-1,1,g)
    for x,s_,c in((-.34,1,(.88,.84,.76)),(.36,7,(.80,.74,.64))):
        q=np.random.default_rng(s_);H=q.uniform(0,1,(g,g));P=[[(x+a*(.34-.05*abs(b)**3+.02*np.sin(b*6+s_)),.445+.050*(1-a**8)*(1-b**8)+.020*H[i,j]*(abs(a)<.99)*(abs(b)<.99),b*(D/2-.0)+(.0)) for j,b in enumerate(u)] for i,a in enumerate(u)];sheet7(m,'boucle' if 0 else 'wool',P,c,.006)
    return m
def pl_cid():   # apple press: a slatted tub, a screw, juice running into a jug
    m=M();b0(m,'oak',.66,.07,.56,0,.30,0,NAT,r=.01);[limb(m,'oak',[(x*.27,.28,z*.21),(x*.31,0,z*.25)],[.06,.06],None,NAT,k=0,sq=4) for x in(-1,1) for z in(-1,1)];[b0(m,'oak',.07,.86,.09,x*.29,.76,0,NAT,r=.008) for x in(-1,1)];b0(m,'oak',.76,.12,.12,0,1.20,0,NAT,r=.012);n=22
    for i in range(n):a=i*2*pi/n;b0(m,'oak',.050,.36,.016,.20*np.sin(a),.545,.20*np.cos(a),NAT,r=.004,ry=a)
    [ring(m,'black',.212,.009,(0,y,0),(.12,.11,.10),n=36,q=5) for y in(.44,.65)];cY(m,'oak',.183,.05,0,.62,0,NAT,n=30);cY(m,'black',.022,.72,0,.67,0,(.16,.15,.14),n=14);[ring(m,'black',.024,.005,(0,.72+.035*i,0),(.16,.15,.14),n=14,q=4) for i in range(18)];cX(m,'oak',.020,.72,0,1.37,0,NAT,n=12);[S(m,'oak',.030,(s*.36,1.37,0),NAT,n=10) for s in(-1,1)]
    b0(m,'oak',.09,.02,.16,0,.345,.33,NAT,r=.004);T(m,'gloss',[(0,.352,.40),(0,.33,.425),(0,.10,.43)],.006,6,(.70,.38,.08),k=4);L(m,'gloss',[(0,0),(.075,0),(.095,.05),(.085,.13),(.055,.17),(.060,.20),(.053,.20),(.048,.17),(0,.12)],(0,0,.43),(.40,.20,.10),n=26,sm=2);R=np.random.default_rng(8);[S(m,'gloss',.034,(.17*np.sqrt(i/16)*np.cos(i*2.4),.665+.014*(i%3),.17*np.sqrt(i/16)*np.sin(i*2.4)),((.55,.08,.05),(.60,.52,.10),(.62,.22,.08))[i%3],n=10,sy=.9) for i in range(3,16)];return m
def pl_oil():   # yellow raincoats and knitted caps on pegs, boots beneath
    m=M();b0(m,'pine',1.10,.12,.024,0,.0,.012,NAT,r=.006);YE=(.80,.50,.04);[T(m,'pine',[(x,0,.02),(x,.03,.10)],.012,8,NAT) for x in(-.42,-.14,.14,.42)]
    for x,c in((-.42,YE),(.14,(.10,.16,.12))):
        A=np.linspace(0,2*pi,29);P=[]
        for v in np.linspace(0,1,13):w=.055+.155*min(1,v*4)**.7+.045*v;d=.045+.050*min(1,v*3);P.append([(x+w*np.cos(a)*(1+.03*np.sin(6*a+3*v)*v),-.02-.92*v,.065+d*np.sin(a)*(1+.10*np.sin(9*a+2)*v)*(1 if np.sin(a)>0 else .5)) for a in A])
        sheet7(m,'gloss',P,c,.006)
        for s in(-1,1):limb(m,'gloss',[(x+s*.17,-.13,.075),(x+s*.235,-.34,.085),(x+s*.225,-.60,.095)],[.095,.10,.085],[.07,.075,.065],c,k=5)
        [S(m,'black',.010,(x+.012,-.22-.13*i,.166),(.1,.1,.1),n=8) for i in range(4)];b0(m,'gloss',.010,.70,.006,x-.018,-.46,.165,[q*.7 for q in c],r=.002)
    for x,c,d in((-.14,WL[2],CRE),(.42,WL[3],WL[4])):L(m,'wool',[(0,.0),(.05,-.010),(.085,-.06),(.098,-.13),(.102,-.19),(.094,-.19),(.088,-.13),(0,-.05)][::-1],(x,.03,.115),c,n=26,sm=2);L(m,'wool',[(.099,-.19),(.108,-.17),(.106,-.14),(.099,-.13)],(x,.03,.115),d,n=26);S(m,'wool',.028,(x,.045,.115),d,n=10)
    return m
def pl_acc():   # button accordion, a little open
    m=M();RD_=(.48,.06,.05)
    for s in(-1,1):b0(m,'gloss',.085,.30,.17,s*.165,.15,0,RD_,r=.012);b0(m,'brass',.004,.24,.12,s*.2095,.15,0,(1,1,1),r=.002);b0(m,'gloss',.087,.012,.172,s*.165,.29,0,CRE,r=.003);b0(m,'gloss',.087,.012,.172,s*.165,.010,0,CRE,r=.003)
    n=17
    for i in range(n):x=-.118+.236*i/(n-1);k=i%2;b0(m,'leather' if k else 'linen',.012,.270+.020*k,.142+.020*k,x,.15,0,(.10,.08,.08) if k else CRE,r=.002)
    b0(m,'black',.05,.25,.035,.185,.15,.095,(.05,.05,.05),r=.006);[S(m,'gloss',.0085,(.175+.022*(j),.045+.023*i+.011*j,.114),CRE,n=8,sy=1) for i in range(10) for j in range(2)];[S(m,'gloss',.008,(-.165+.022*j,.10+.03*i,.088),CRE,n=8) for i in range(4) for j in range(2)];T(m,'leather',[(-.212,.27,.0),(-.245,.15,.0),(-.212,.03,.0)],.010,5,(.14,.08,.05),k=6);return m
_k='chile chiloe island south america'
add12('Island stilt house','Water',[('pl_boa','Painted wooden rowing boat','oars dory sea '+_k,pl_boa,['#ffffff','#d9a441','#7fa08f','#b9674a','#8aa0b8'])])
add12('Island stilt house','Kitchen',[('pl_stv','Cream enamel cookstove with socks drying','wood burning range kettle '+_k,pl_stv),('pl_cid','Apple press','cider juice wood '+_k,pl_cid)])
add12('Island stilt house','Food',[('pl_pot','Basket of island potatoes in many colors','vegetables purple '+_k,pl_pot)])
add12('Island stilt house','Little things',[('pl_wol','Basket of dyed wool with a spindle','yarn skeins knitting weaving '+_k,pl_wol)])
add12('Island stilt house','Seating',[('pl_ben','Settle with sheepskins and firewood','bench wood storage '+_k,pl_ben)])
add12('Island stilt house','Wall art',[('pl_shi','Board of wooden shingle cuts','patterns scales '+_k,pl_shi),('pl_oil','Raincoats and knitted caps on pegs','rack coat hooks '+_k,pl_oil)],'w')
add12('Island stilt house','Music',[('pl_acc','Button accordion','folk instrument squeezebox '+_k,pl_acc,['#ffffff','#7fa08f','#8aa0b8','#d9a441'])])
LAMP.update(pl_stv=(0,.35));KM58={'pl_boa':'matte'};KIT2+=KIT12[K58:]
