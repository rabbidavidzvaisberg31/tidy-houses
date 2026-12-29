"""A coral-stone town house of about 1850 from the coast of East Africa: thick white walls to a narrow lane, a deep porch with stone benches, a carved door, a court open to the sky, long rooms under mangrove poles, and a roof terrace shaded by palm thatch. Our own design in the manner of the towns there."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
LIM=(.66,.62,.54);STO=(.55,.50,.42);TIL=(.62,.60,.54);PIN=(.42,.27,.16);G=0;U=3.25;H1,H2=2.9,2.7;GY=-.45;EXT=18;BLOCKS=True;WOOD='walnut'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-5.6,5.6,-6.4,7.5;Q=2.5;C0,C1=-.8,4.5
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='swah',rail='walnut',midrail=False,ground=1,gy=GY,lot=[0,0,8.6,10.6],path=[0,0,10.4],foot=[0,.6,6.2,8.3],rooms=[
 R('entry','Entry',-1.5,1.5,4.64,ZF_,LIM,pi),R('kitchen','Kitchen',A,-1.62,4.64,ZF_,STO,.6),R('sitting','Guest room',1.62,B_,4.64,ZF_,LIM,-.6),R('hall','Stair hall',Q+.14,B_,C0,C1,LIM,0),
 R('mech','Furnace and laundry room',A,-Q-.14,2.2,C1,STO,.4),R('bath','Guest bathroom',A,-Q-.14,C0,2.08,TIL,.5),R('long','Long room on the court',A,B_,-3.5,-.94,LIM,pi/2),R('main','Room of niches',A,1.4,ZB_,-3.62,LIM,.5),R('closet','Closet',1.52,3.0,ZB_,-3.62,LIM,0),R('bathm','Bath with a deep basin',3.12,B_,ZB_,-3.62,TIL,-.4),
 R('landing','Upstairs hall',Q+.14,B_,C0,C1,LIM,0,U,H2),R('gallery','Upstairs long room',A,B_,-3.5,-.94,LIM,pi/2,U,H2),R('two','Sea room',A,-.4,ZB_,-3.62,LIM,.5,U,H2),R('bathu','Upstairs bathroom',-.28,2.0,ZB_,-3.62,TIL,0,U,H2),R('three','Corner bedroom',2.12,B_,ZB_,-3.62,LIM,-.5,U,H2),R('study','Room for reading and writing',A,-Q-.14,C0,C1,LIM,.4,U,H2),
 R('court','Court',-Q,Q,C0,C1,STO,pi,G,3.1),R('terrace','Thatched roof terrace',A,B_,4.64,ZF_,LIM,.5,U,2.5),R('porch','Front porch',-2.0,2.0,7.64,9.3,STO,.1,G,2.7)],
 win=[(1,2,-4.3,-3.3,1.15,2.25,1),(1,1,5.5,6.5,1.15,2.25,1),(2,2,3.3,4.3,1.15,2.25,1),(2,3,5.5,6.5,1.15,2.25,1),(4,1,3.0,3.7,1.4,2.25,1),(5,1,.3,1.0,1.4,2.25,1),(3,1,2.85,3.75,.75,2.25,1),(0,0,-1.25,-.45,.75,2.25,1),
  (6,1,-2.75,-1.75,.75,2.25,1),(6,3,-2.75,-1.75,.75,2.25,1),(7,0,-4.7,-3.6,.95,2.25,1),(7,0,-.6,.5,.95,2.25,1),(7,1,-5.5,-4.5,.95,2.25,1),(9,0,4.0,4.8,1.4,2.25,1),
  (10,1,-.2,.7,.75,2.05,1),(10,1,2.6,3.5,.75,2.05,1),(11,2,-1.85,-.95,.75,2.05,1),(11,2,-.45,.45,.75,2.05,1),(11,2,.95,1.85,.75,2.05,1),(11,1,-2.75,-1.75,.75,2.05,1),(11,3,-2.75,-1.75,.75,2.05,1),
  (12,0,-4.9,-3.8,.75,2.05,1),(12,0,-2.2,-1.1,.75,2.05,1),(12,1,-5.5,-4.5,.75,2.05,1),(13,0,.5,1.2,1.3,2.05,1),(14,0,3.3,4.4,.75,2.05,1),(14,3,-5.5,-4.5,.75,2.05,1),(15,3,-.2,.7,.75,2.05,1),(15,3,2.6,3.5,.75,2.05,1),(15,1,1.3,2.3,.75,2.05,1)],
 doors=[(0,1,5.5,6.4,2.15),(0,2,5.5,6.4,2.15),(0,16,.25,1.25,2.3),(0,18,-.7,.7,2.45),(1,4,-4.9,-4.0,2.1),(4,16,2.9,3.7,2.1),(5,6,-4.6,-3.8,2.1),(2,3,3.1,4.0,2.15),(3,16,1.1,2.1,2.25),(3,6,3.1,4.0,2.15),(6,16,-1.2,1.2,2.55),
  (6,7,-2.9,-1.9,2.2),(7,8,-5.7,-4.9,2.1),(6,9,4.1,4.9,2.1),(10,11,2.95,4.25,2.2),(10,17,3.1,4.0,2.15),(11,12,-3.9,-3.0,2.1),(11,13,.4,1.2,2.1),(11,14,3.2,4.1,2.1),(11,15,-4.6,-3.7,2.1),(15,17,-4.6,-3.7,2.1)],
 out={16:(5,),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=3,b=10,x0=4.62,x1=B_,z0=-.05,z1=3.78,ax=1,s=-1,n=17,well=[4.62,B_,-.05,3.2],mt='walnut',rail=1,frame='walnut')])
X=5.74;ZB,ZF=-6.54,7.64;ZU=4.64;RY=U+H2+.26;RT=RY+.50;PT=U+.95;ET=RT;FT=.62;Y0T=U+2.12;TX0,TX1,TZ0,TZ1=-6.25,6.25,4.72,8.10;TS=.92
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at,top in((2,-X,X,ZF,PT),(0,-X,X,ZB,RT),(1,ZB,ZU,-X,RT),(1,ZU,ZF,-X,PT),(3,ZB,ZU,X,RT),(3,ZU,ZF,X,PT)):W(w,3,a,b,GY,FT,at);W(w,0,a,b,FT,top,at)
    for a,b in((-X,-Q),(Q,X)):W(2,0,a,b,U-.02,RT,ZU)
    for w,a,b,at in((2,-Q,Q,C0-.0),(3,C0,C1,-Q),(1,C0,C1,Q)):W(w,1,a,b,-.02,RT,at)
    W(0,1,-Q,Q,-.02,PT,C1);W(3,1,C1,ZU,PT,RT,-Q);W(1,1,C1,ZU,PT,RT,Q)
    W(0,0,A,B_,U-.02,PT,ZF_);W(3,0,ZU,ZF_,U-.02,PT,A);W(1,0,ZU,ZF_,U-.02,PT,B_);W(2,0,-Q,Q,U-.02,PT,ZU)
    I=.14   # the flat roof of beaten lime behind its low wall
    for o,L,d in(((-X+I,RY,ZB+I),2*(X-I),C0-ZB-I),((-X+I,RY,C0),X-I-Q,ZU-C0-I),((Q,RY,C0),X-I-Q,ZU-C0-I)):s.PL.append((EXT,20,o,(1,0,0),(0,0,1),L,d,(0,1,0),COL[0],[]))
    W(2,0,-X+I,X-I,RY,RT,ZB+I);W(3,0,ZB+I,ZU-I,RY,RT,-X+I);W(1,0,ZB+I,ZU-I,RY,RT,X-I)
    for a,b in((-X+I,-Q),(Q,X-I)):W(0,0,a,b,RY,RT,ZU-I)
    s.hip(TX0,TX1,TZ0,TZ1,Y0T,TS)   # palm thatch over the terrace
    for w,a,b,at in((2,-2.14,2.14,9.3),(1,ZF,9.3,-2.14),(3,ZF,9.3,2.14)):W(w,3,a,b,GY,-.03,at)
def lobed(a,b,y1,rise=.34):   # an arch of three small curves, as over the doors of the coast
    c=(a+b)/2;r=(b-a)/2;y0=y1-.05-rise
    def f(u):
        t=min(1,abs(u-c)/r)
        return y0+rise*(np.sqrt(max(0,1-(t/.52)**2))*.42+.58 if t<.52 else .58*np.sqrt(max(0,1-((t-.52)/.48)**2)))
    return f
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    court=lambda w,a,b,at:(w==2 and abs(at-C0)<.05 or w==0 and abs(at-C1)<.05) and abs((a+b)/2)<Q or w in(1,3) and abs(abs(at)-Q)<.05
    def rose(w,u,y,at,o,s,m1='walnut',m2='oak'):   # a carved rosette: two squares turned over each other and a boss
        for rz in(0,pi/4):bar(w,u,y,at,o,s,s,.016,m2,**(dict(rz=rz) if w in(0,2) else dict(rx=rz)))
        bar(w,u,y,at,o+.012,s*.42,s*.42,.014,m1,**(dict(rz=pi/4) if w in(0,2) else dict(rx=pi/4)))
    def shut(w,a,b,lo,hi,at):   # carved shutters folded back, a grille of turned bars low in the window
        c=(a+b)/2;W=b-a;n=max(5,round(W/.13))
        for e in(-1,1):
            sw=W/2;x=c+e*(W/2+.10+sw/2);bar(w,x,(lo+hi)/2,at,.022,sw,hi-lo,.034,'walnut')
            for v in(-.32,0,.32):bar(w,x,(lo+hi)/2+v*(hi-lo),at,.044,sw-.10,(hi-lo)*.32-.07,.012,'oak');rose(w,x,(lo+hi)/2+v*(hi-lo),at,.056,.12)
        top=lo+(hi-lo)*.52
        for i in range(n+1):
            u=a+W*i/n;bar(w,u,(lo+top)/2,at,.02,.020,top-lo,.020,'walnut')
            for v in(.25,.5,.75):0<i<n and bar(w,u,lo+(top-lo)*v,at,.02,.040,.045,.040,'walnut')
        for y in(lo+.02,(lo+top)/2 if 0 else top):bar(w,c,y,at,.02,W,.045,.045,'walnut')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;t.sash(glass,w,a,b,lo,hi,at,1);bar(w,c,(lo+hi)/2,at,-.07,.045,hi-lo,.035,'walnut')
        for q in(a+.02,b-.02):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,'walnut')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,b-a,.045,.035,'walnut')
        for u in(a-.035,b+.035):bar(w,u,(lo+hi)/2,at,.012,.07,hi-lo+.02,.05,'walnut')
        bar(w,c,hi+.05,at,.016,b-a+.24,.10,.06,'walnut');bar(w,c,lo-.035,at,.03,b-a+.24,.06,.11,'walnut')
        if hi-lo>1.05:shut(w,a,b,lo,hi,at)
        else:
            for i in range(1,6):bar(w,a+(b-a)*i/6,(lo+hi)/2,at,.012,.020,hi-lo,.020,'walnut')
        if court(w,a,b,at):   # white plaster border round it
            bar(w,c,hi+.17,at,.012,b-a+.42,.06,.045,'trenc')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,'stonef')
        if w==2 and at>ZF-.1:continue
        if court(w,a,b,at) or at>ZU-.1 and lo>1:
            f=lobed(a,b,hi);s=1 if w>1 else -1;fill(g(EXT,'trenc'),'trenc',w in(0,2),at,at-s*.13,a,b,hi,f,11)
            for u in(a-.08,b+.08):bar(w,u,(lo+hi)/2+.05,at,.016,.16,hi-lo+.10,.05,'trenc');bar(w,u,lo+.14,at,.026,.20,.28,.06,'trenc')
            bar(w,c,hi+.17,at,.02,W+.32,.16,.055,'trenc');bar(w,c,hi+.27,at,.034,W+.44,.05,.08,'trenc')
            for i in range(max(4,round(W/.20))):n=max(4,round(W/.20));rose(w,a+W*(i+.5)/n,hi+.17,at,.05,.085,'trenc','trenc')
    # the front door: posts, lintel and middle post carved with bands of rosettes and little waves
    z=ZF;a,b,hi=-.7,.7,2.45
    for e in(-1,1):
        bar(2,e*.80,1.24,z,.04,.20,2.50,.10,'walnut');bar(2,e*.94,1.29,z,.03,.07,2.60,.07,'oak')
        for i in range(11):rose(2,e*.80,.18+.225*i,z,.095,.118)
        for i in range(22):bar(2,e*.94,.10+.115*i,z,.068,.045,.045,.014,'walnut',rz=pi/4)
    bar(2,0,2.60,z,.05,1.98,.28,.12,'walnut');bar(2,0,2.78,z,.07,2.12,.08,.16,'oak')
    for i in range(9):rose(2,-.80+.20*i,2.60,z,.115,.155 if i%2==0 else .10)
    for i in range(17):bar(2,-.88+.11*i,2.78,z,.153,.05,.05,.014,'walnut',rz=pi/4)
    # the porch: two square piers, a broad lobed arch between, a flat top with a little stepped edge
    zp=9.16;ht=2.62
    for e in(-1,1):B(.34,ht,.34,(e*1.90,ht/2,zp-.02),'trenc');B(.42,.10,.42,(e*1.90,.05,zp-.02),'trenc');B(.42,.07,.42,(e*1.90,1.92,zp-.02),'trenc');B(.24,ht,.16,(e*1.98,ht/2,ZF+.06),'trenc')
    fill(g(EXT,'trenc'),'trenc',True,zp+.15,zp-.19,-1.74,1.74,ht,lobed(-1.74,1.74,ht,.50),17)
    for e in(-1,1):x=e*2.04;fill(g(EXT,'trenc'),'trenc',False,x+.08,x-.08,ZF+.10,zp-.19,ht,lobed(ZF+.10,zp-.19,ht,.42),11)
    B(4.36,.20,zp-ZF+.30,(0,ht+.09,(ZF+zp)/2+.10),'trenc');B(4.52,.06,zp-ZF+.40,(0,ht+.215,(ZF+zp)/2+.13),'trenc')
    for x in np.arange(-1.9,1.95,.38):B(.20,.12,.10,(x,ht+.30,zp+.17),'trenc');B(.09,.09,.10,(x,ht+.40,zp+.17),'trenc')
    for x in np.arange(-1.65,1.7,.33):t.lathe([(.0,0),(.052,0),(.052,zp-ZF-.1),(0,zp-ZF-.1)],(x,ht-.06,ZF+.05),8,'walnut') if 0 else B(.085,.085,zp-ZF-.14,(x,ht-.05,(ZF+zp)/2),'walnut')
    t.steps(-1.2,1.2,9.3,1,2,'stonef')
    for x in(-1.36,1.36):   # lamps beside the door
        B(.03,.03,.22,(x,2.32,ZF+.11),'black');B(.15,.03,.15,(x,2.24,ZF+.20),'brass');B(.12,.26,.12,(x,2.09,ZF+.20),'brass');B(.15,.03,.15,(x,1.945,ZF+.20),'brass')
    # small steps along the tops of the walls
    def crest(al,a,b,at,y,step=1.0):
        L=b-a;n=max(1,round(L/step));B(*((L+.02,.06,.22) if al else (.22,.06,L+.02)),((a+b)/2,y+.03,at) if al else (at,y+.03,(a+b)/2),'trenc')
    crest(True,-X,X,ZF-.07,PT);crest(True,-X,X,ZB+.07,RT)
    for x in(-X+.07,X-.07):crest(False,ZU,ZF-.18,x,PT);crest(False,ZB+.18,ZU,x,RT)
    for a_,b_ in((-X+.1,-Q-.02),(Q+.02,X-.1)):crest(True,a_,b_,ZU-.07,RT)
    B(2*Q,.06,.24,(0,PT+.03,(C1+ZU)/2),'trenc');crest(True,-Q-.05,Q+.05,C0-.07,RT)
    for x in(-Q-.07,Q+.07):crest(False,C0,ZU,x,RT)
    for x in(-3.6,3.6):   # wooden spouts carry the rain off the roof
        B(.12,.10,.70,(x,RY+.02,ZB-.28),'walnut');B(.12,.10,.60,(x,U-.02,ZF+.24),'walnut')
    # mangrove posts and poles under the thatch
    m=g(EXT,'walnut');cz=(TZ0+TZ1)/2;h=(TZ1-TZ0)/2;ry=Y0T+h*TS
    def pole(p,q,r,n=7):K.tube(m,'walnut',[tuple(p),tuple(q)],r,n) if hasattr(K,'tube') else None
    def stick(p,q,r):   # a square-ish pole between two points
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;s=np.cross(d,[0,1,0]);s=np.array([1.,0,0]) if np.linalg.norm(s)<1e-6 else s/np.linalg.norm(s);u=np.cross(s,d);A_=np.arange(8)*pi/4;P=[];N=[];F=[]
        for a_ in A_:n_=s*np.cos(a_)+u*np.sin(a_);P+=[p+n_*r,q+n_*r*.86];N+=[n_,n_]
        for i in range(8):j=(i+1)%8;a0,a1,b0,b1=2*i,2*i+1,2*j,2*j+1;F+=[[a0,a1,b1],[a0,b1,b0]]
        P=np.array(P);F=np.array(F);v=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);F=F if v@N[0]>0 else F[:,::-1];m.add('walnut',P,F,np.c_[np.tile([0,L],8),np.repeat(np.arange(8)*.05,2)],(1,1,1),np.array(N))
    zf,zb=ZF-.07,ZU+.30
    for x in(-5.45,-2.75,0,2.75,5.45):
        stick((x,PT-.02 ,zf),(x,Y0T+.12,zf),.065);stick((x,U,zb),(x,Y0T+.20,zb),.065)
    for z_ in(zf,zb):stick((-6.0,Y0T+.14,z_),(6.0,Y0T+.14,z_),.055)
    for x in(-5.45,-2.75,0,2.75,5.45):stick((x,Y0T+.16,zb-.1),(x,Y0T+.16,zf+.1),.05)
    stick((TX0+h,ry-.10,cz),(TX1-h,ry-.10,cz),.055)
    for x in np.arange(TX0+h,TX1-h+.05,.62):
        for e in(-1,1):stick((x,ry-.09,cz),(x,Y0T-.07,cz+e*(h-.03)),.036)
    for e in(-1,1):
        xe=e*(TX1);xi=e*(TX1-h)
        for z_ in np.linspace(TZ0+.08,TZ1-.08,6):k=1-abs(z_-cz)/h;stick((e*(TX1-h*k),Y0T-.07+h*TS*k-.02,z_) if k>.03 else (xe*.99,Y0T-.05,z_),(e*(TX1-.03),Y0T-.07,z_),.034) if k>.06 else None
        for q in(-1,1):stick((xi,ry-.10,cz),(e*(TX1-.05),Y0T-.06,cz+q*(h-.05)),.042)
    for k in(.22,.44,.66,.86):   # thin cross sticks the leaves are tied to
        for e in(-1,1):y_=Y0T+h*TS*k-.045;stick((TX0+h*k,y_,cz+e*h*(1-k)),(TX1-h*k,y_,cz+e*h*(1-k)),.016)
        for e in(-1,1):stick((e*(TX1-h*k),Y0T+h*TS*k-.045,cz-h*(1-k)),(e*(TX1-h*k),Y0T+h*TS*k-.045,cz+h*(1-k)),.016)
    # a low step runs round the court, and a stone channel for the rain
    for w_,d_,x_,z_ in((.07,C1-C0-.5,-Q+.42,(C0+C1)/2),(.07,C1-C0-.5,Q-.42,(C0+C1)/2)):B(w_,.012,d_,(x_,.004,z_),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wet=n in('mech','bath','bathm','bathu','closet')
        for w in range(4):   # a band of lime plaster at the foot of the walls
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.020,(x+p)/2,.06,.010)
                x=k
        if not wet:   # mangrove poles across the short way
            m=g((r,4),'walnut');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(4,round(L/.42));skip=PLAN['stairs'][0]['well'] if n=='hall' else None
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;a_,b_=(z0,z1) if al else (x0,x1)
                if skip and not al and skip[2]-.05<u<skip[3]+.05:b_=skip[0]-.04
                if b_-a_<.2:continue
                A_=np.linspace(pi*.0,-pi,7);r_=.052;P=[];Nn=[];F=[]
                for t_ in A_:
                    for e in(a_,b_):c_=(r_*np.cos(t_),y+h+.004+r_*np.sin(t_)*1.0);P.append((u+c_[0],c_[1],e) if al else (e,c_[1],u+c_[0]));Nn.append((np.cos(t_),np.sin(t_),0) if al else (0,np.sin(t_),np.cos(t_)))
                for k in range(6):p0,p1,p2,p3=2*k,2*k+1,2*k+3,2*k+2;F+=[[p0,p1,p2],[p0,p2,p3]]
                P=np.array(P,float);F=np.array(F);v=np.cross(P[F[4][1]]-P[F[4][0]],P[F[4][2]]-P[F[4][0]]);F=F if v@np.array(Nn[F[4][0]])>0 else F[:,::-1];m.add('walnut',P,F,np.c_[np.tile([0,b_-a_],7),np.repeat(np.arange(7)*.03,2)],(1,1,1),np.array(Nn,float))
REG=dict(n='Swahili town house',model='Swahili coral-stone house',style='Swahili coast',look=10,after='spanish',heat='AC',tp="[('bt_wood',None)]",ent=['entry',.55,7.0,0],
 note='Towns such as Lamu, on the coast of Kenya, are built of coral cut from the reef, with ceilings of mangrove poles. No room is much wider than the poles could reach, so rooms are long and narrow. A family opened its best carving to the street: the front door.',
 hs=dict(sky='sky2',yr=1850,sz='Large',d='A town house from the Swahili coast of East Africa, built of coral stone and lime. Benches flank a carved door, long cool rooms open on a court, one bedroom wall is all niches, and a terrace on the roof catches the sea wind under palm thatch.'),
 lot="""n='Swahili town house',D=20.2,gy=.45,dx=9.2,px=0,front=(0,10.35),drive=(-1.5,1.4),ground='desert',yard='swah',lab=9.6,letter='mdoor' if 0 else 'mterra',
  body=[(-5.74,5.74,-6.54,7.64)],flat=[(-2.14,2.14,7.6,9.3)],step=[(-1.2,1.2,9.26,9.98,-.02,-.45)],
  low=[],
  path=[(0,10.2),(0,8.6)],back=[],wstep=[(-1.35,1.35,9.26,10.15)],edge=[(-5.74,5.74,-6.54,7.64),(-2.2,2.2,7.6,9.3)],
  lamps=[(-1.36,7.85,2.1,.6),(1.36,7.85,2.1,.6)],park=[]""",
 yard="('binga',6.35,-3.6,P/2),('binre',6.35,-2.8,P/2),('binco',6.35,-2.0,P/2),('gmetr',6.0,-.4,P/2),('acout',5.0,-7.3,P)")
