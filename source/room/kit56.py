"""For the Spanish Revival house: painted tile, carved dark oak, wrought iron, amber glass (kit2's namespace, after kit55). Our own designs in the manner of California in the 1920s."""
K56=len(KIT12);DO=(.40,.26,.17);DI=(.055,.05,.05);TC=(.62,.30,.18);AMB=(1.0,.66,.26);WHP=(.93,.90,.83)
_g=[((.05,.13,.42),(.80,.52,.08),(.82,.79,.70)),((.82,.79,.70),(.05,.13,.42),(.05,.27,.16)),((.80,.52,.08),(.05,.27,.16),(.05,.13,.42)),((.05,.27,.16),(.82,.79,.70),(.62,.20,.05))]
def tile6(m,s,k,T_):   # a painted tile, lying in the plane that T_ turns it to: T_(u,v,h) gives a point; k picks the pattern
    A,B_,D_=_g[k%4];h=s/2-.0025;P=[];F=[];C=[]
    def poly(q,c,e):b=len(P);P.extend([T_(u,v,e) for u,v in q]);C.extend([c]*len(q));F.extend([[b,b+i,b+i+1] for i in range(1,len(q)-1)])
    poly([(-h,-h),(h,-h),(h,h),(-h,h)],A,0)
    if k%2:poly([(0,-h*.92),(h*.92,0),(0,h*.92),(-h*.92,0)],B_,.0006);poly([(-h*.46,-h*.46),(h*.46,-h*.46),(h*.46,h*.46),(-h*.46,h*.46)],D_,.0012);poly([(h*.26*np.cos(a),h*.26*np.sin(a)) for a in np.arange(8)*pi/4],A,.0018)
    else:
        for q in range(4):
            a=q*pi/2;c_,s_=np.cos(a),np.sin(a);poly([(c_*u-s_*v,s_*u+c_*v) for u,v in((h*.12,0),(h*.5,-h*.26),(h*.9,0),(h*.5,h*.26))],B_,.0006);poly([(c_*u-s_*v,s_*u+c_*v) for u,v in((h*.95,h*.45),(h*.95,h*.95),(h*.45,h*.95))],D_,.0006)
        poly([(h*.24*np.cos(a),h*.24*np.sin(a)) for a in np.arange(8)*pi/4],D_,.0012)
    P=np.array(P,float);F=np.array(F);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);o=T_(0,0,1)-T_(0,0,0);F=F if n@o>0 else F[:,::-1];m.add('gloss',P,F,np.zeros((len(P),2)),np.array(C,float),np.tile(o/np.linalg.norm(o),(len(P),1)))
up6=lambda x,y,z:(lambda u,v,h:np.array([x+u,y+h,z+v],float))
fr6=lambda x,y,z:(lambda u,v,h:np.array([x+u,y+v,z+h],float))
def twist6(m,mat,x,y0,y1,z,r,C,n=20):   # a post turned like a rope
    t=np.linspace(0,1,n)
    for k in range(3):T(m,mat,[(x+r*.45*np.cos(a),y0+(y1-y0)*u,z+r*.45*np.sin(a)) for u in t for a in(u*(y1-y0)*22+k*2*pi/3,)],r*.62,6,C,k=2)
def sp_tab():   # a low table: painted tiles in a frame of dark oak, iron braces
    m=M();W,D,y=1.20,.72,.45;s=.12
    for i in range(9):
        for j in range(5):tile6(m,s,(i%2)+(2 if (i in(0,8) or j in(0,4)) else 0)+(1 if j%2 and 0 else 0),up6((i-4)*s,y+.002,(j-2)*s))
    b0(m,'matte',9*s+.01,.012,5*s+.01,0,y-.006,0,WHP,r=.001);[b0(m,'oak',W,.05,.062,0,y-.018,q*(D/2-.031),DO,r=.008) for q in(-1,1)];[b0(m,'oak',.062,.05,D-.12,q*(W/2-.031),y-.018,0,DO,r=.008) for q in(-1,1)]
    for x in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.032,0),(.038,.03),(.026,.06),(.034,.12),(.040,.20),(.030,.28),(.024,.31),(.036,.33),(.036,.41),(0,.41)],(x*(W/2-.07),0,z*(D/2-.07)),DO,n=18,sm=2)
        b0(m,'oak',.03,.03,D-.18,x*(W/2-.07),.10,0,DO,r=.006);T(m,'black',[(x*(W/2-.08),.12,0),(x*.30,.20,0),(x*.12,.40,0)],.007,6,DI,k=6)
    return m
def sp_stp():   # a small plant stand: three steps of tile
    m=M()
    for i,(h,z) in enumerate(((.22,.22),(.44,.0),(.66,-.22))):
        b0(m,'matte',.78,h,.22,0,h/2,z,WHP,r=.004);[(tile6(m,.156,(k+i)%4,fr6((k-2)*.156,h-.085,z+.1115))) for k in range(5)];b0(m,'terra',.81,.022,.245,0,h+.011,z+.006,TC,r=.006)
    return m
def sp_wri():   # writing chest on a stand: the front lets down, small drawers inside with bone lines
    m=M();W,D=.96,.42;yb=.74;BN=(.86,.78,.62)
    for x in(-1,1):
        for z in(-1,1):twist6(m,'oak',x*(W/2-.07),.07,.64,z*(D/2-.06),.030,DO);b0(m,'oak',.075,.075,.075,x*(W/2-.07),.0375,z*(D/2-.06),DO,r=.008);b0(m,'oak',.075,.07,.075,x*(W/2-.07),.67,z*(D/2-.06),DO,r=.006)
        b0(m,'oak',.04,.05,D-.16,x*(W/2-.07),.10,0,DO,r=.006)
    b0(m,'oak',W-.18,.05,.04,0,.10,0,DO,r=.006);b0(m,'oak',W+.02,.05,D+.02,0,yb-.025,0,DO,r=.008);H=.46;[b0(m,'oak',.028,H,D,x*(W/2-.014),yb+H/2,0,DO,r=.004) for x in(-1,1)];b0(m,'oak',W,.028,D,0,yb+H-.014,0,DO,r=.006);b0(m,'oak',W,H,.02,0,yb+H/2,-D/2+.01,DO);b0(m,'oak',W-.05,.022,D-.04,0,yb+.011,0,DO)
    zf=D/2-.05;[b0(m,'velvet' if 0 else 'walnut',W-.06,.40,.012,0,yb+.225,-D/2+.06,(.5,.3,.2))]
    G=[(-.31,.36,.24,.09),(0,.36,.34,.09),(.31,.36,.24,.09),(-.31,.255,.24,.09),(.31,.255,.24,.09),(-.31,.12,.24,.15),(.31,.12,.24,.15),(0,.20,.34,.20),(0,.065,.34,.05)]
    for x,y,w,h in G:b0(m,'oak',w,h,.26,x,yb+y+.01,zf-.15,(.58,.38,.24),r=.004);[b0(m,'matte',w-.03,.004,.002,x,yb+y+.01+q*(h/2-.012),zf-.019,BN,r=.0005) for q in(-1,1)];[b0(m,'matte',.004,h-.024,.002,x+q*(w/2-.014),yb+y+.01,zf-.019,BN,r=.0005) for q in(-1,1)];S(m,'black',.009,(x,yb+y+.01,zf-.012),DI,n=10)
    b0(m,'matte',.10,.10,.002,0,yb+.21,zf-.019,BN,r=.0005,rz=pi/4);b0(m,'oak',.076,.076,.003,0,yb+.21,zf-.018,(.58,.38,.24),r=.0005,rz=pi/4)
    b0(m,'oak',W-.02,.024,.42,0,yb+.0,D/2+.20,DO,r=.005);b0(m,'leather',W-.16,.003,.30,0,yb+.0135,D/2+.20,(.40,.17,.11),r=.001);[b0(m,'black',.05,.012,.10,x*.36,yb+.012,D/2+.02,DI,r=.002) for x in(-1,1)];[b0(m,'oak',.04,.05,.36,x*(W/2-.10),yb-.036,D/2+.12,DO,r=.006) for x in(-1,1)];return m
def sp_bed(w=1.55):   # a tall bed: rope-turned posts and an arched headboard with a painted garland
    m=M();l=2.06
    for x in(-1,1):
        for z,h in((-1,1.62),(1,1.02)):
            X_,Z=x*(w/2+.045),z*(l/2-.03);b0(m,'oak',.085,.46,.085,X_,.23,Z,DO,r=.008);twist6(m,'oak',X_,.47,h-.12,Z,.036,DO);L(m,'oak',[(0,0),(.042,0),(.046,.02),(.030,.04),(.044,.075),(.040,.11),(.014,.14),(0,.15)],(X_,h-.13,Z),DO,n=20,sm=2)
    a=np.linspace(pi,0,25);R=[(-w/2,.0)]+[(-w/2,.62)]+[(w/2*np.cos(t)*1.0,.62+.42*np.sin(t)) for t in a]+[(w/2,.0)];upr(m,'oak',R[::-1] if 0 else R,-l/2+.005,.045,DO,r=.008,c=(0,.40,0));upr(m,'oak',[(-w/2,0),(w/2,0),(w/2,.30),(w/2-.2,.36),(0,.44),(-w/2+.2,.36),(-w/2,.30)],l/2-.05,.04,DO,r=.008,c=(0,.36,0))
    z=-l/2+.052
    for i,t in enumerate(np.linspace(pi*.86,pi*.14,11)):x,y=(w/2-.20)*np.cos(t),1.0+.27*np.sin(t);flower5(m,x,y,z,.042 if i%2==0 else .030,((.70,.14,.08),(.82,.56,.14),(.10,.24,.48))[i%3])
    for i,t in enumerate(np.linspace(pi*.89,pi*.11,24)):x,y=(w/2-.20)*np.cos(t),1.0+.27*np.sin(t)+(-.03 if i%2 else .03);disc5(m,'matte',x,y,z-.0005,.018,(.16,.34,.20),n=6)
    [b0(m,'oak',.035,.17,l-.10,x*(w/2+.03),.36,0,DO,r=.008) for x in(-1,1)];b0(m,'oak',w,.03,l-.10,0,.30,0,DO);BW(m,'cotton',w-.03,.22,l-.12,(0,.43,0),WHP,r=.07,puff=.012,seg=.10);BW(m,'cotton',w+.03,.10,l*.70,(0,.545,.26),(1,1,1),r=.045,puff=.014,wr=.006,seg=.08,seed=2)
    for k,c in enumerate(((.62,.20,.05),(.80,.52,.08),(.05,.27,.16),(.62,.20,.05),(.05,.13,.42))):BW(m,'wool',w+.045,.012,.055,(0,.604,.62+.075*k),c,r=.004)
    for x in(-w/4,w/4):BW(m,'cotton',w/2-.06,.17,.44,(x,.60,-l/2+.32),WHP,r=.08,puff=.05,seg=.07,seed=7)
    return m
def sp_pan():   # picture of painted tiles: a peacock-blue vase of flowers under an arch, in a terracotta frame
    m=M();W,H=.80,1.10;[b0(m,'terra',w,h,.03,x,y,.015,TC,r=.006) for w,h,x,y in((W,.05,0,H/2-.025),(W,.05,0,-H/2+.025),(.05,H,-W/2+.025,0),(.05,H,W/2-.025,0))];b0(m,'matte',W-.08,H-.08,.012,0,0,.006,(.80,.77,.69),r=.001)
    for i in range(5):
        for j in range(7):b0(m,'gloss',.1385,.1405,.006,(i-2)*.140,(j-3)*.1422,.0145,(.90,.87,.78),r=.0015,rs=1)
    z=.0182
    for i in range(14):
        for s in(-1,1):disc5(m,'matte',s*.325,-.46+.0708*i,z,.022,(BLU5:=(.06,.16,.46)) if i%2 else (.80,.52,.10),n=12)
    a=np.linspace(pi,0,21)
    for k,t in enumerate(a):disc5(m,'matte',.27*np.cos(t),.20+.25*np.sin(t),z,.017,((.06,.16,.46),(.05,.30,.18))[k%2],n=10)
    for s in(-1,1):b0(m,'matte',.012,.62,.0012,s*.27,-.12,z,(.06,.16,.46),r=.0002)
    plt(m,'matte',[(-.05,-.42),(.05,-.42),(.10,-.30),(.085,-.20),(.045,-.15),(.06,-.12),(-.06,-.12),(-.045,-.15),(-.085,-.20),(-.10,-.30)],z,.0012,(.06,.16,.46),r=.0002);[flower5(m,x,-.28,z+.0014,.022,(.86,.66,.16),n=5) for x in(-.045,0,.045)]
    for i,(x,y,c,r) in enumerate(((0,.27,(.70,.14,.08),.062),(-.13,.16,(.82,.56,.14),.050),(.13,.16,(.82,.56,.14),.050),(-.09,.02,(.70,.14,.08),.044),(.10,.01,(.20,.32,.62),.044),(-.17,.04,(.20,.32,.62),.034),(.18,.05,(.70,.14,.08),.034))):stem5(m,[(0,-.12),(x*.5,-.04+y*.3),(x,y)],z+.0006,(.10,.32,.18));flower5(m,x,y,z+.002+.0004*i,r,c)
    for s in(-1,1):   # two little birds, facing each other
        x=s*.17;y=-.33;plt(m,'matte',[(x-s*.075,y+.03),(x-s*.03,y-.02),(x+s*.03,y-.015),(x+s*.045,y+.03),(x+s*.02,y+.035),(x-s*.02,y+.02)][::s],z,.0014,(.05,.30,.18),r=.0002);disc5(m,'matte',x+s*-.052 if 0 else x-s*.055,y+.040,z+.0016,.018,(.05,.30,.18));plt(m,'matte',[(x-s*.071,y+.048),(x-s*.092,y+.038),(x-s*.071,y+.034)][::-s],z+.0004,.0014,(.82,.56,.14),r=.0002)
    return m
def sp_chd():   # iron ring lamp with amber glass cups
    m=M();T(m,'black',[(0,0,0),(0,-.42,0)],.008,6,DI);cY(m,'black',.06,.03,0,-.015,0,DI,n=20);S(m,'black',.035,(0,-.44,0),DI,n=16);ring(m,'black',.36,.012,(0,-.72,0),DI,n=48);L(m,'black',[(0,0),(.018,.02),(.03,.06),(.016,.10),(0,.12)],(0,-.90,0),DI,n=16,sm=2)
    for i in range(6):
        a=i*pi/3;c,s=np.cos(a),np.sin(a);T(m,'black',[(0,-.44,0),(.16*c,-.50,.16*s),(.33*c,-.60,.33*s),(.36*c,-.72,.36*s)],.008,6,DI,k=6);T(m,'black',[(.36*c,-.72,.36*s),(.20*c,-.86,.20*s),(0,-.84,0)],.006,6,DI,k=6);o=(.36*c,-.71,.36*s);cY(m,'black',.045,.014,*o,DI,n=18);L(m,'amber' if 0 else 'shade',[(.026,.01),(.045,.05),(.050,.10),(.044,.15),(.041,.15),(.046,.10),(.041,.05),(.022,.014)],o,AMB,n=22,sm=2);bulb(m,(o[0],o[1]+.075,o[2]),.022)
    return m
def sp_scn():   # wall lamp: a tile behind, an iron arm, an amber cup
    m=M();b0(m,'terra',.19,.19,.02,0,0,.010,TC,r=.006);tile6(m,.155,1,fr6(0,0,.0215));T(m,'black',[(0,-.03,.02),(0,-.07,.08),(0,-.02,.13)],.008,6,DI,k=6);cY(m,'black',.045,.014,0,-.015,.13,DI,n=18);L(m,'shade',[(.026,.01),(.045,.05),(.050,.10),(.044,.15),(.041,.15),(.046,.10),(.041,.05),(.022,.014)],(0,-.01,.13),AMB,n=22,sm=2);bulb(m,(0,.06,.13),.022);return m
def sp_fir():   # corner of plaster with an arched fire, a tiled edge and a shelf
    m=M();W,D=1.55,.52;r=.40;c0=.52
    a=np.linspace(0,pi,25);op=[(r*np.cos(t),c0+r*np.sin(t)*.82) for t in a]   # opening
    P=[];F=[];N=[];z=D/2
    def q4(p,n_):b=len(P);P.extend(p);N.extend([n_]*4);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0]);F.extend([[b,b+1,b+2],[b,b+2,b+3]] if v@np.array(n_,float)>0 else [[b,b+2,b+1],[b,b+3,b+2]])
    H=1.18;yb=.20
    for i in range(24):
        (x0,y0),(x1,y1)=op[i],op[i+1];q4([(x0,y0,z),(x1,y1,z),(x1,H,z),(x0,H,z)],(0,0,1));k=(a[i]+a[i+1])/2;q4([(x0,y0,z),(x1,y1,z),(x1,y1,z-.40),(x0,y0,z-.40)],(-np.cos(k),-np.sin(k),0))
    for s in(-1,1):q4([(s*r,yb,z),(s*W/2,yb,z),(s*W/2,H,z),(s*r,H,z)],(0,0,1));q4([(s*r,yb,z),(s*r,c0,z),(s*r,c0,z-.40),(s*r,yb,z-.40)],(-s,0,0));q4([(s*W/2,yb,z),(s*W/2,H,z),(s*W/2,H,-z),(s*W/2,yb,-z)],(s,0,0))
    m.add('matte',np.array(P,float),np.array(F),np.zeros((len(P),2)),(.95,.93,.88),np.array(N,float));b0(m,'black',2*r+.1,.90,.02,0,.62,z-.41,(.10,.09,.085));b0(m,'black',2*r,.012,.40,0,yb+.004,z-.20,(.16,.14,.13));b0(m,'matte',W+.10,.20,D+.34,0,.10,.17,(.95,.93,.88),r=.012);b0(m,'terra',W+.14,.03,D+.38,0,.200,.17,TC,r=.008)
    prof=[(W/2,H),(W/2-.06,1.42),(.46,1.62),(.40,2.55)];V=[(x,y) for x,y in prof];o=[(-x,y) for x,y in prof[::-1]];upr(m,'matte',(V+o),-D/2,D-.10,(.95,.93,.88),r=.02);b0(m,'oak',W+.14,.085,D+.06,0,H+.02,.02,DO,r=.012);[b0(m,'oak',.10,.14,.12,x*.55,H-.09,z+.02,DO,r=.012) for x in(-1,1)]
    for i,t in enumerate(np.linspace(pi*.04,pi*.96,11)):x,y=(r+.085)*np.cos(t),c0+(r*.82+.085)*np.sin(t);c_,s_=np.cos(t-pi/2),np.sin(t-pi/2);tile6(m,.125,i%4,(lambda x,y,c_,s_:lambda u,v,h:np.array([x+u*c_-v*s_,y+u*s_+v*c_,z+.003+h],float))(x,y,c_,s_))
    for s in(-1,1):[tile6(m,.125,(i+1)%4,fr6(s*(r+.085),.285+.13*i,z+.003)) for i in range(2)]
    for x,zz,rr in((-.12,0,.05),(.10,.03,.045),(0,-.08,.042)):cX(m,'bark' if 0 else 'walnut',rr,.46,x*.3,yb+.055+(.0 if zz else .02),z-.20+zz*1.2,(.42,.32,.24),n=12)
    limb(m,'walnut',[(-.18,yb+.10,z-.24),(.16,yb+.17,z-.16)],.075,None,(.40,.30,.22),k=0,n=10);flames0(m,0,yb+.13,z-.20,.30);return m
def sp_tel():   # telephone table with a seat: dark wood, a candlestick telephone and the book under it
    m=M();b0(m,'oak',.40,.03,.38,-.24,.72,0,DO,r=.008);[twist6(m,'oak',-.24+x*.15,.06,.70,z*.14,.020,DO) for x in(-1,1) for z in(-1,1)];b0(m,'oak',.38,.025,.36,-.24,.42,0,DO,r=.006);b0(m,'paper',.20,.045,.26,-.24,.457,.02,(.88,.84,.72),r=.003);b0(m,'card',.205,.006,.265,-.24,.482,.02,(.62,.50,.22),r=.002);[b0(m,'oak',.05,.06,.05,-.24+x*.15,.03,z*.14,DO,r=.006) for x in(-1,1) for z in(-1,1)]
    b0(m,'oak',.42,.035,.38,.24,.44,0,DO,r=.010);BW(m,'leather',.40,.05,.36,(.24,.48,0),(.50,.20,.12),r=.02,puff=.012);[limb(m,'oak',[(.24+x*.17,.43,z*.15),(.24+x*.18,0,z*.16)],[.036,.030],None,DO,k=0,sq=5) for x in(-1,1) for z in(-1,1)];b0(m,'oak',.46,.03,.03,0,.20,-.14,DO,r=.005)
    x=-.24;L(m,'black',[(0,0),(.065,0),(.065,.012),(.030,.030),(.016,.06),(.014,.22),(.020,.24),(0,.245)],(x,.735,.0),DI,n=26,sm=0);L(m,'black',[(0,0),(.018,.0),(.022,.02),(.045,.055),(.042,.055),(.018,.022),(0,.018)],(0,0,0),DI,n=22) if 0 else None;o=M();L(o,'black',[(0,0),(.016,0),(.020,.03),(.044,.075),(.040,.075),(.016,.034),(0,.03)],(0,0,0),DI,n=22);m.merge(o,(x,.965,.0),rx=1.2);o=M();L(o,'black',[(0,0),(.013,0),(.012,.09),(.030,.13),(.032,.14),(0,.135)],(0,0,0),DI,n=20,sm=2);m.merge(o,(x+.055,.83,.0),rz=-.12);T(m,'black',[(x+.016,.94,0),(x+.055,.945,0),(x+.066,.925,0)],.005,6,DI);T(m,'black',[(x+.055,.83,0),(x+.10,.76,.05),(x+.05,.742,.09),(x+.0,.742,.065)],.004,6,(.10,.07,.05),k=6);return m
def sp_pot():   # a tall painted jar with a cactus garden
    m=M();L(m,'gloss',[(0,0),(.12,0),(.16,.05),(.20,.16),(.19,.27),(.15,.34),(.165,.37),(.15,.37),(.135,.33),(0,.33)],(0,0,0),(1,1,1),n=40,sm=2);[ring(m,'matte',r,.004,(0,y,0),(.05,.13,.42),n=40,q=6) for r,y in((.190,.115),(.196,.235))]
    for i in range(12):
        a=i*pi/6;r=.2005;c,s=np.cos(a),np.sin(a);u=np.array([-s,0,c]);o=np.array([r*c,.172,r*s]);q=[(0,-.045),(.028,0),(0,.045),(-.028,0)];V=np.array([o+u*x+[0,y,0] for x,y in q]);nn=np.array([c,0,s]);f=np.array([[0,1,2],[0,2,3]]);v=np.cross(V[1]-V[0],V[2]-V[0]);m.add('matte',V+nn*.002,f if v@nn>0 else f[:,::-1],np.zeros((4,2)),((.05,.13,.42),(.80,.52,.08))[i%2],np.tile(nn,(4,1)))
    cY(m,'soil',.145,.01,0,.335,0,(1,1,1),n=30)
    for x,z,r,h in((-.04,-.03,.045,.42),(.055,-.02,.036,.27),(.0,.06,.034,.17)):
        n=10;Y=np.linspace(0,h,9);a=np.arange(4*n)*2*pi/(4*n);P=[(x+(r*(1+.16*np.cos(n*t)))*(1 if y<h-.02 else .55)*np.cos(t),.335+y,z+(r*(1+.16*np.cos(n*t)))*(1 if y<h-.02 else .55)*np.sin(t)) for y in Y for t in a]+[(x,.335+h+.008,z)];k=len(a);F=[[i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k] for i in range(8) for j in range(k)]+[[i*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k] for i in range(8) for j in range(k)]+[[8*k+j,len(P)-1,8*k+(j+1)%k] for j in range(k)];m.add('leaf' if 0 else 'matte',np.array(P),np.array(F),np.zeros((len(P),2)),(.16,.32,.17))
    flower5(m,-.04,.335+.40,.012,.026,(.86,.28,.36),n=7);return m
_k='spanish revival california mission 1920s'
add12('Spanish Revival','Tables',[('sp_tab','Low table of painted tiles','coffee iron '+_k,sp_tab)])
add12('Spanish Revival','Storage',[('sp_wri','Writing chest on rope-turned legs','desk secretary drop front drawers '+_k,sp_wri)])
add12('Spanish Revival','Beds',[('sp_bed','Rope-turned bed with painted flowers','double queen arched headboard '+_k,sp_bed,['#efe9dc','#a8503f','#39465c','#c9a24a','#5f7f6a']),('sp_bd2','Narrow rope-turned bed with painted flowers','single twin arched headboard '+_k,lambda:sp_bed(.98),['#efe9dc','#a8503f','#39465c','#c9a24a','#5f7f6a'])])
add12('Spanish Revival','Seating',[('sp_tel','Telephone table with a seat','hall gossip bench candlestick phone '+_k,sp_tel)])
add12('Spanish Revival','Heating and cooling',[('sp_fir','Plaster fireplace with painted tiles','arched wood fire mantel '+_k,sp_fir)])
add12('Spanish Revival','Plants',[('sp_pot','Cactus garden in a painted jar','succulent flower '+_k,sp_pot,['#ffffff','#d9a441','#7fa08f','#b9674a']),('sp_stp','Stepped plant stand with tiles','shelf pots '+_k,sp_stp)])
add12('Spanish Revival','Wall art',[('sp_pan','Painted tile picture of flowers and two birds','mural ceramic '+_k,sp_pan)],'w')
add12('Spanish Revival','Lamps',[('sp_scn','Iron wall lamp on a painted tile','sconce amber glass '+_k,sp_scn)],'w')
add12('Spanish Revival','Lamps',[('sp_chd','Iron ring lamp with six amber cups','chandelier hanging '+_k,sp_chd)],'c')
LAMP.update(sp_chd=(0,1.8),sp_scn=(0,.8),sp_fir=(0,.9));KM56={'sp_bed':'cotton','sp_bd2':'cotton','sp_pot':'gloss'};KIT2+=KIT12[K56:]
