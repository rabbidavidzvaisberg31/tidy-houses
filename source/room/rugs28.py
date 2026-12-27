"""Persian-style carpets, own drawings: five designs, each in six colour schemes -> site/mats/pic_rp??_d.jpg. python3 rugs28.py [--show] [design letters]
One quarter (or half) is drawn large and mirrored, the way such carpets are knotted."""
import sys,json,numpy as np;from PIL import Image,ImageDraw;from math import pi,sin,cos
W,H=2880,1920;w2,h2=W//2,H//2;hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
# field, middle, border, light, accent, second accent, leaf, outline
CW=dict(
a=('Ruby and gold','#7c1f27','#e9dcc0','#4a141c','#efe3c8','#c99a45','#d98a6a','#8c8a4e','#2a0d10'),
b=('Ivory and sage','#e9e0cd','#8fa088','#a9b39c','#f7f1e3','#c98f7c','#d9bd8a','#6f8468','#58604f'),
c=('Emerald and gold','#1f4d3c','#ead9ac','#143528','#f0e6cb','#cfa048','#c9694a','#7fa06a','#0c2119'),
d=('Midnight and copper','#1d2b44','#ece2cf','#141d30','#efe7d6','#b87446','#8fa3b5','#6f8a86','#0a101c'),
e=('Rose and gray','#d9b1a6','#6d6a72','#8a868c','#f6ebe2','#a85a62','#e8cf9f','#8d9a80','#4b4449'),
f=('Saffron and terracotta','#c98a2e','#8e3f26','#6f2f1f','#f3e4c2','#a8472a','#3f6a63','#6b7038','#33180f'))
def leafpts(x,y,a,l,w,bend=0.,n=12):
    t=np.linspace(0,1,n);wd=w*np.sin(pi*t**.8);cx=l*t;cy=bend*l*t*t;P=np.r_[np.c_[cx,cy+wd],np.c_[cx,cy-wd][::-1]];c,s=cos(a),sin(a);return [(x+c*u-s*v,y+s*u+c*v) for u,v in P]
class Art:
    def __init__(s,k,w=w2,h=h2):s.C=dict(zip('FMBLAEGO',map(hx,CW[k][1:])));s.im=Image.new('RGB',(w,h),s.C['F']);s.D=ImageDraw.Draw(s.im);s.w,s.h=w,h
    def poly(s,P,c,o=None,w=4):s.D.polygon(P,fill=c);o is not None and s.D.line(P+[P[0]],fill=o,width=w,joint='curve')
    def disc(s,x,y,r,c,o=None,w=4):s.D.ellipse([x-r,y-r,x+r,y+r],fill=c,outline=o,width=w)
    def leaf(s,x,y,a,l,w,c,vein=None,bend=0.):
        s.poly(leafpts(x,y,a,l,w,bend),c,s.C['O'],3)
        if vein:t=np.linspace(.08,.86,8);cc,ss=cos(a),sin(a);s.D.line([(x+cc*l*u-ss*bend*l*u*u,y+ss*l*u+cc*bend*l*u*u) for u in t],fill=vein,width=3)
    def saz(s,x,y,a,l,w,c1,c2,bend=.25):   # a long feathered leaf in two tones
        O=s.C['O'];n=9;t=np.linspace(0,1,2*n+1);wd=w*np.sin(pi*t**.75)*(1+.28*(np.arange(2*n+1)%2));cy=bend*l*t*t;R=lambda P:[(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v) for u,v in P]
        s.poly(R(list(zip(l*t,cy+wd))+list(zip(l*t,cy))[::-1]),c1,O,3);s.poly(R(list(zip(l*t,cy))+list(zip(l*t,cy-wd*.8))[::-1]),c2,O,3)
    def ros(s,x,y,r,c1,c2,c3,n=8,a0=0.):   # an open flower in three rings
        O=s.C['O']
        for q,m,c in((1.,n,c1),(.62,n,c2)):
            for i in range(m):a=a0+(i+(.5 if q<1 else 0))*2*pi/m;s.disc(x+r*q*.66*cos(a),y+r*q*.66*sin(a),r*q*.36,c,O,max(2,int(r*.045)))
        s.disc(x,y,r*.27,c3,O,max(2,int(r*.045)))
    def pal(s,x,y,r,a,c1,c2,c3,c4):   # a palmette: a fan of petals round a small pomegranate
        O=s.C['O'];e=max(2,int(r*.035))
        for k in(-1,1):s.saz(x-cos(a)*r*.55,y-sin(a)*r*.55,a+k*1.15,r*1.25,r*.16,s.C['G'],c2,bend=-k*.45)
        for q,m,sp,c,wd in((1.12,9,1.75,c1,.17),(.84,7,1.45,c2,.16),(.56,5,1.1,c3,.15)):
            for i in sorted(range(m),key=lambda i:-abs(i-(m-1)/2)):
                b=a+sp*(i/(m-1)*2-1);l=r*q*(1-.22*abs(i/(m-1)*2-1));s.poly(leafpts(x-cos(a)*r*.35,y-sin(a)*r*.35,b,l+r*.3,r*wd),c,O,e)
        s.poly(leafpts(x-cos(a)*r*.42,y-sin(a)*r*.42,a,r*.62,r*.17),c4,O,e);s.disc(x-cos(a)*r*.42,y-sin(a)*r*.42,r*.13,c3,O,e)
    def vine(s,P,wd=9,c=None):s.D.line(P,fill=s.C['O'],width=wd+6,joint='curve');s.D.line(P,fill=c or s.C['A'],width=wd,joint='curve')
    def curl(s,x,y,r,a0,d,g,end=None,wd=8,turns=1.35,ok=None):   # a spiral stem with leaves, buds and a flower at its heart
        t=np.linspace(0,1,70);R=r*(1-.80*t);A=a0+d*2*pi*turns*t;P=[(x+R[i]*cos(A[i]),y+R[i]*sin(A[i])) for i in range(70)]
        s.vine(P,wd);C=s.C
        for j,i in enumerate(range(4,64,6)):
            px,py=P[i];out=A[i];b=out+d*.9;sz=r*(.27-.12*i/70)
            if j%3==1:s.leaf(px,py,out+d*.35,sz*.8,sz*.16,C['G'],None);s.ros(px+cos(out)*sz*.72,py+sin(out)*sz*.72,sz*.36,C[g[j%len(g)]],C['L'],C['A'],6)
            else:s.leaf(px,py,b,sz,sz*.2,C['G'],C['L'],bend=.3*d);s.leaf(px,py,out+pi+d*-.7,sz*.62,sz*.15,C['E'] if j%2 else C['L'],None,bend=-.3*d)
        end and end(P[-1][0],P[-1][1])
def fill(A,cs='LEA',r=30,seed=3,n=9000):   # small blossoms and leaves wherever the ground still shows
    g=np.random.RandomState(seed);a=np.asarray(A.im).copy();C=A.C;f=np.array(C['F']);yy,xx=np.mgrid[-r:r+1,-r:r+1];disc=xx*xx+yy*yy<=r*r;free=(np.abs(a.astype(int)-f).sum(2)<6);k=0
    for x,y in zip(g.randint(r,A.w-r,n),g.randint(r,A.h-r,n)):
        if not free[y-r:y+r+1,x-r:x+r+1][disc].all():continue
        q=r*.62;t=g.uniform(0,6.28);k+=1
        if k%3:A.ros(x,y,q,C[cs[k%len(cs)]],C['L'] if cs[k%len(cs)]!='L' else C['A'],C['O'],6,t)
        [A.leaf(x+cos(t+z)*q*(.8 if k%3 else 0),y+sin(t+z)*q*(.8 if k%3 else 0),t+z,q*.95,q*.24,C['G'] if k%2 else C['A']) for z in(0,2.09,4.19)]
        free[max(0,y-int(1.45*r)):y+int(1.45*r),max(0,x-int(1.45*r)):x+int(1.45*r)]=False
def mirror(im,mode=4):
    a=np.asarray(im);a=np.concatenate([a[:,::-1],a],1) if True else a
    return np.concatenate([a[::-1],a],0) if mode==4 else a
def bands(A,bw,rows):   # guard stripes from the outer edge in; the quarter's far edges are the right and the bottom
    C=A.C;x=0
    for wd,c,kind in rows:
        e=bw*x;w_=bw*wd;X=A.w-e;Y=A.h-e;A.D.rectangle([0,Y-w_,X,Y],fill=C[c]);A.D.rectangle([X-w_,0,X,Y],fill=C[c]);m=w_/2
        if kind:
            k,c1,c2=kind;st=w_*(1.0 if k=='bud' else 1.15 if k=='dia' else 1.0)
            for ax in(0,1):
                L=(X if ax==0 else Y)-m;n=max(1,int(round(L/st)));d=L/n
                for i in range(n+1):
                    px,py=(i*d,Y-m) if ax==0 else (X-m,i*d)
                    if k=='dia':A.poly([(px-m*.8,py),(px,py-m*.75),(px+m*.8,py),(px,py+m*.75)],C[c1 if i%2 else c2],C['O'],2);A.disc(px,py,m*.22,C['O'])
                    elif k=='bud':A.ros(px,py,m*.78,C[c1 if i%2 else c2],C['L'] if c!='L' else C['A'],C['O'],6);a=0 if ax==0 else pi/2;A.leaf(px+(d*.30 if ax==0 else 0),py+(0 if ax==0 else d*.30),a,d*.4,m*.2,C['G'])
                    else:A.disc(px,py,m*.55,C[c1],C['O'],2)
        for q in(0,w_):A.D.line([(0,Y-q),(X-q,Y-q),(X-q,0)],fill=C['O'],width=5)
        x+=wd
    return x*bw
def mainborder(A,e,w_,g='B',big=('L','A','E','M')):   # a waving stem with palmettes turning in and out
    C=A.C;X=A.w-e;Y=A.h-e;A.D.rectangle([0,Y-w_,X,Y],fill=C[g]);A.D.rectangle([X-w_,0,X,Y],fill=C[g]);m=w_/2
    for ax in(0,1):
        L=(X if ax==0 else Y)-m;n=max(2,int(round(L/(w_*1.22))));d=L/n;at=lambda u,v:(u,Y-m+v) if ax==0 else (X-m+v,u);t=np.linspace(0,L-m*.6,200)
        A.vine([at(u,m*.62*sin(pi*u/d+ (0 if ax==0 else 0))) for u in t],9,C['A'])
        for i in range(n):
            s=1 if i%2==0 else -1;px,py=at((i+.5)*d,s*m*.62);
            for q in(-1,1):A.leaf(*at((i+.5)*d+q*d*.12,-s*m*.35),(0 if ax==0 else pi/2)+(0 if q>0 else pi),d*.36,m*.13,C['G'],C['L'],bend=.35*s*q*(1 if ax==0 else -1))
        for i in range(n):
            s=1 if i%2==0 else -1;px,py=at((i+.5)*d,s*m*.12);a=(-pi/2*s if ax==0 else (pi if s>0 else 0));A.pal(px,py,m*.60,a,*[C[c] for c in(big if i%2 else (big[2],big[0],big[1],big[3]))])
            if i:A.ros(*at(i*d,0),m*.30,C[big[1]],C[big[0]],C['O'],8)
        A.ros(*at(0,0),m*.36,C[big[0]],C[big[2]],C['A'],10)
    A.ros(X-m,Y-m,m*.74,C[big[0]],C[big[2]],C[big[1]],12);A.ros(X-m,Y-m,m*.36,C[big[1]],C[big[0]],C['O'],8)
    for q in(0,w_):A.D.line([(0,Y-q),(X-q,Y-q),(X-q,0)],fill=C['O'],width=6)
    return e+w_
def frame(A,bw=250,g='B'):
    e=bands(A,bw,((.10,'O',None),(.05,'A',None),(.14,'L',('dia','A','E')),(.03,'A',None)));e=mainborder(A,e,bw*.70,g);C=A.C
    X,Y=A.w-e,A.h-e;w_=bw*.17;A.D.rectangle([0,Y-w_,X,Y],fill=C['L']);A.D.rectangle([X-w_,0,X,Y],fill=C['L']);B=Art.__new__(Art);m=w_/2
    for ax in(0,1):
        L=(X if ax==0 else Y)-m;n=int(round(L/(w_*1.3)));d=L/n
        for i in range(n+1):
            px,py=(i*d,Y-m) if ax==0 else (X-m,i*d);a=0 if ax==0 else pi/2
            i<n and A.leaf(px+(d*.28 if ax==0 else 0),py+(0 if ax==0 else d*.28),a,d*.46,m*.24,C['G']);A.ros(px,py,m*.76,C['A' if i%2 else 'E'],C['L'],C['O'],6)
    for q in(0,w_):A.D.line([(0,Y-q),(X-q,Y-q),(X-q,0)],fill=C['O'],width=5)
    return e+w_
lobes=lambda rx,ry,n,dp,ph=0.,N=720:[(rx*(1+dp*abs(cos(n*t/2+ph)))*cos(t),ry*(1+dp*abs(cos(n*t/2+ph)))*sin(t)) for t in np.linspace(0,2*pi,N)]
def inside(A,P,f):   # paint only within a shape
    b=Art.__new__(Art);b.C=dict(A.C);b.w,b.h=A.w,A.h;b.im=A.im.copy();b.D=ImageDraw.Draw(b.im);f(b);m=Image.new('L',A.im.size,0);ImageDraw.Draw(m).polygon(P,fill=255);A.im.paste(b.im,(0,0),m);A.D=ImageDraw.Draw(A.im)
def d_m(k):   # a lobed medallion in a field of curling vines
    A=Art(k);C=A.C;g='LEA'
    for x,y,r,a,d in((610,150,150,2.6,1),(900,170,170,3.4,-1),(330,560,165,1.2,-1),(660,520,180,2.2,1),(990,480,170,3.0,-1),(120,640,120,0.4,1),(1010,170,0,0,1)):r and A.curl(x,y,r,a,d,g,(lambda X,Y,r=r:A.pal(X,Y,r*.36,-pi/2,C['L'],C['A'],C['E'],C['M'])))
    for x,y,r in((790,335,64),(480,350,58),(1090,330,58),(500,690,50),(830,690,52),(230,470,44)):A.ros(x,y,r,C['L'],C['E'],C['A'],10)
    fill(A)
    X,Y=A.w-250*1.19,A.h-250*1.19   # corner pieces: a quarter medallion
    cp=lambda q:[(X+30-x*q,Y+30-y*q) for x,y in lobes(430,330,16,.10)]
    inside(A,cp(1.05),lambda b:b.D.rectangle([0,0,b.w,b.h],fill=C['O']));inside(A,cp(1.0),lambda b:b.D.rectangle([0,0,b.w,b.h],fill=C['A']))
    def cor(b):
        b.D.rectangle([0,0,b.w,b.h],fill=C['M'])
        for x,y,r,a,d in((X-130,Y-90,105,1.0,1),(X-290,Y-60,85,2.0,-1),(X-70,Y-240,80,4.,-1)):b.C['G']=C['G'];b.curl(x,y,r,a,d,'AEB',None,6)
        b.ros(X-20,Y-20,95,C['A'],C['E'],C['L'],12)
    inside(A,cp(.94),cor)
    # pendant above and beside, then the medallion itself
    for f in(lambda q:[(x*q,-0+470+y*q) for x,y in lobes(66,96,8,.12)],lambda q:[(690+x*q,y*q) for x,y in lobes(110,66,8,.12)]):
        A.poly(f(1.18),C['O']);A.poly(f(1.08),C['A']);A.poly(f(.92),C['B'],C['O'])
    A.ros(690,0,46,C['L'],C['E'],C['A'],8);A.ros(0,470,42,C['L'],C['E'],C['A'],8)
    for q,c in((1.06,'O'),(1.03,'A'),(.98,'O'),(.965,'M')):A.poly([(x*q,y*q) for x,y in lobes(520,350,16,.11)],C[c])
    def med(b):
        b.C['F']=C['M']
        for x,y,r,a,d in((330,120,100,2.5,1),(150,235,85,1.0,-1),(420,30,0,0,1)):r and b.curl(x,y,r,a,d,'AEF',None,6)
        for t in np.linspace(0,pi/2,5):b.ros(470*cos(t),315*sin(t),40,C['A'],C['L'] if k!='x' else C['A'],C['E'],8)
    inside(A,[(x*.96,y*.96) for x,y in lobes(520,350,16,.11)],med)
    for q,c in((1.08,'O'),(1.0,'A'),(.93,'F')):A.poly([(x*q,y*q) for x,y in lobes(255,175,12,.13)],C[c],C['O'])
    for t in np.linspace(0,pi/2,4):A.pal(165*cos(t),112*sin(t),46,np.arctan2(sin(t),cos(t)),C['L'],C['E'],C['A'],C['M'])
    A.ros(0,0,82,C['A'],C['L'],C['E'],12);frame(A);return mirror(A.im)
def d_v(k):   # great palmettes on a wandering vine, all over
    A=Art(k);C=A.C;S=[(0,0,150,-pi/2),(420,170,165,-.5),(820,40,150,pi),(150,480,150,1.9),(620,520,170,-2.3),(1010,390,150,.5),(330,760,0,0),(980,720,120,2.6),(1130,120,0,0)]
    for x,y,r,a,d in((215,205,190,2.7,-1),(620,265,205,.4,1),(1000,205,165,2.4,-1),(390,470,185,4.4,1),(830,560,170,1.4,-1),(60,300,120,.2,1),(300,640,130,3.6,-1),(1080,600,120,5.,1)):A.curl(x,y,r,a,d,'LEA',(lambda X,Y,r=r:A.ros(X,Y,r*.27,C['L'],C['E'],C['A'],8)),9)
    for i,(x,y,r,a) in enumerate(S):
        if r:A.saz(x-cos(a+.9)*r*1.0,y-sin(a+.9)*r*1.0,a+.9+pi/2,r*1.9,r*.20,C['G'],C['A'],-.5);A.pal(x,y,r,a,*([C[c] for c in('LAEM','ELAB','ALEB')[i%3]]))
    A.pal(0,0,175,-pi/2,C['L'],C['A'],C['E'],C['B']);A.ros(0,0,70,C['A'],C['L'],C['E'],12);fill(A,r=27);frame(A,260);return mirror(A.im)
def d_g(k):   # a walled garden: panels, each with its own plant
    A=Art(k,W,H);C=A.C;q=Art(k);e=frame(q,215);A.im=Image.fromarray(mirror(q.im));A.D=ImageDraw.Draw(A.im);nx,ny=7,5 if 0 else 4;nx=6;X0,Y0=e+14,e+14;dx=(W-2*X0)/nx;dy=(H-2*Y0)/ny;A.D.rectangle([X0-14,Y0-14,W-X0+14,H-Y0+14],fill=C['A'])
    def vase(x,y,s,c1):
        for j,(u,v,r) in enumerate(((0,-.62,.20),(-.36,-.46,.16),(.36,-.46,.16),(-.55,-.12,.13),(.55,-.12,.13),(-.2,-.82,.10),(.2,-.82,.10))):A.vine([(x,y+.25*s),(x+u*s*.55,y+v*s*.35),(x+u*s,y+v*s)],5,C['G']);A.leaf(x+u*s*.55,y+v*s*.35,-pi/2+u*1.6,s*.26,s*.05,C['G']);A.ros(x+u*s,y+v*s,r*s,C['LEA'[j%3]] if c1!=C['LEA'[j%3]] else C['A'],C['A' if j%3!=2 else 'L'],C['O'],8)
        A.poly([(x-.22*s,y+.2*s),(x+.22*s,y+.2*s),(x+.3*s,y+.45*s),(x+.17*s,y+.72*s),(x+.24*s,y+.82*s),(x-.24*s,y+.82*s),(x-.17*s,y+.72*s),(x-.3*s,y+.45*s)],C['A'],C['O'],4);A.disc(x,y+.46*s,.09*s,C['L'],C['O'],3)
    def cyp(x,y,s,c1):
        A.D.rectangle([x-.05*s,y+.6*s,x+.05*s,y+.85*s],fill=C['E'],outline=C['O'],width=3);A.poly(leafpts(x,y+.68*s,-pi/2,1.5*s,.30*s,0,24),C['G'],C['O'],5)
        for i in range(7):v=.5-.18*i;b=.21*s*sin(pi*(i+1.2)/8.4);[A.leaf(x,y+v*s,-pi/2+z*.75,b*1.15,b*.24,C['L' if i%2 else 'E']) for z in(-1,1)]
        for z in(-1,1):A.vine([(x+z*.18*s,y+.8*s),(x+z*.5*s,y+.45*s),(x+z*.52*s,y+.1*s)],5,C['A']);A.ros(x+z*.52*s,y+.05*s,.16*s,C['L'] if c1!=C['L'] else C['E'],C['E'] if c1!=C['L'] else C['A'],C['O'],8);A.ros(x+z*.42*s,y-.42*s,.10*s,C['A'],C['L'],C['O'],6);A.leaf(x+z*.5*s,y+.45*s,-pi/2+z*.9,.22*s,.05*s,C['G'])
    def boteh(x,y,s,c1):
        for z in(1,):pai(A,x,y+.05*s,s*.98,1,(C['A'],C['L'] if c1!=C['L'] else C['E'],C['E'],C['A']))
        for u,v in((-.6,-.6),(.62,.62),(-.62,.62),(.62,-.62)):A.ros(x+u*s,y+v*s,.13*s,C['E'],C['A'],C['O'],6)
    def star(x,y,s,c1):
        for i in range(8):a=i*pi/4;A.pal(x+.50*s*cos(a),y+.50*s*sin(a),.25*s,a,C['L'] if c1!=C['L'] else C['A'],C['E'],C['A'],C['O']) if i%2==0 else A.saz(x+.1*s*cos(a),y+.1*s*sin(a),a,.85*s,.10*s,C['G'],C['A'],.0)
        A.ros(x,y,.30*s,C['A'],C['L'],C['E'],10)
    def tree(x,y,s,c1):
        A.vine([(x,y+.82*s),(x-.05*s,y+.3*s),(x+.03*s,y-.2*s),(x,y-.6*s)],13,C['E'])
        for i,(u,v) in enumerate(((-.5,.15),(.5,.05),(-.52,-.3),(.5,-.38),(-.24,-.68),(.24,-.72),(0,-.86))):A.vine([(x,y+(v+.35)*s),(x+u*.6*s,y+(v+.18)*s),(x+u*s,y+v*s)],6,C['E']);[A.leaf(x+u*s,y+v*s,z,.22*s,.055*s,C['G']) for z in np.arange(5)*1.257+i];A.ros(x+u*s,y+v*s,.115*s,C['L'] if c1!=C['L'] else C['A'],C['A'] if c1!=C['L'] else C['L'],C['O'],7)
    F=[vase,cyp,star,tree,boteh];G='FLBM'
    for i in range(nx):
        for j in range(ny):
            x=X0+i*dx;y=Y0+j*dy;ii=min(i,nx-1-i);c=C[G[(ii+j*3)%4]];A.D.rectangle([x+9,y+9,x+dx-9,y+dy-9],fill=C['O']);A.D.rectangle([x+14,y+14,x+dx-14,y+dy-14],fill=c)
            old=C['G'];lum=lambda q:q[0]*.3+q[1]*.6+q[2]*.1
            if abs(lum(old)-lum(c))<26:C['G']=tuple(int(v*(.55 if lum(c)>90 else 1.6)) if v*(1.6)<255 else 255 for v in old)
            F[(ii*2+j*3)%5](x+dx/2,y+dy/2,min(dx,dy)*.46,c);C['G']=old
            for u in(0,1):
                for v in(0,1):A.disc(x+dx*u,y+dy*v,17,C['L'],C['O'],4)
    return np.asarray(A.im)
def pai(A,x,y,s,f,cs):   # a paisley: a drop with a bent tip
    O=A.C['O'];t=np.linspace(0,2*pi,90)
    def shape(q):
        P=[]
        for a in t:
            r=.46*q;u=r*sin(a);v=.32-r*1.0*cos(a)*(1 if cos(a)<0 else 1.0)
            if cos(a)>0:v=.32-q*(.46*cos(a)+.62*cos(a)**3);u=u*(1-.55*cos(a)**2)+.36*q*cos(a)**5
            P.append((x+f*u*s,y+v*s))
        return P
    for q,c in((1.,cs[0]),(.86,cs[1]),(.66,cs[2]),(.50,cs[1])):A.poly(shape(q),c,O,4)
    for i in range(14):P=shape(.93);p=P[(i*6+45)%90];A.disc(*p,.028*s,O)
    A.ros(x,y+.32*s,.17*s,cs[3],cs[2],O,8);A.leaf(x,y+.12*s,-pi/2+f*.25,.36*s,.07*s,A.C['G'],None,bend=.3*f)
def d_b(k):   # rows of paisleys, each row leaning the other way, with small blossoms between
    A=Art(k,W,H);C=A.C;q=Art(k);e=frame(q,235);A.im=Image.fromarray(mirror(q.im));A.D=ImageDraw.Draw(A.im);nx,ny=9,5;dx=(W-2*e)/nx;dy=(H-2*e)/ny
    for j in range(ny):
        for i in range(nx+1):
            x=e+(i+(.5 if j%2==0 else 0))*dx;y=e+(j+.5)*dy
            if x>W-e-60 or x<e+60:continue
            pai(A,x,y+dy*.04,dy*.68,1 if j%2 else -1,[C[c] for c in(('A','L','E','B') if (i+j)%2 else ('L','B','A','E'))])
        for i in range(nx+1):
            x=e+(i+(0 if j%2==0 else .5))*dx;y=e+(j+.5)*dy
            if x>W-e-50 or x<e+50:continue
            for v in(-.27,.27):A.ros(x,y+v*dy,dy*.062,C['E'],C['L'],C['A'],7)
            A.ros(x,y,dy*.10,C['A'],C['L'],C['E'],8);[A.leaf(x,y+z*dy*.10,z*pi/2,dy*.13,dy*.028,C['G']) for z in(-1,1)];[A.leaf(x+z*dy*.08,y,0 if z>0 else pi,dy*.12,dy*.028,C['G']) for z in(-1,1)]
    for j in range(1,ny):
        for i in range(nx*2):
            x=e+(i+.5)*dx/2;y=e+j*dy;A.disc(x,y,9,C['A'],C['O'],3)
    return np.asarray(A.im)
def d_s(k):   # straight lines and steps: a great angular star with hooked leaves
    A=Art(k);C=A.C;O=C['O']
    def st(P,c,w=6):A.poly(P,c,O,w)
    def flo(x,y,r,c1,c2):   # a squared flower
        for a in range(8):t=a*pi/4;A.poly([(x+r*q*cos(t+z),y+r*q*sin(t+z)) for q,z in((.25,0),(.8,-.30),(1,0),(.8,.30))],c1 if a%2 else c2,O,3)
        A.poly([(x+r*.3*cos(t),y+r*.3*sin(t)) for t in np.arange(4)*pi/2],C['A'],O,3)
    def ang(x,y,a,l,c1,c2):   # a jagged leaf
        n=5;P=[];cc,ss=cos(a),sin(a)
        for i in range(n):u=i/n;v=.22*l*sin(pi*(u+.12));P+=[(u*l,v*.62),((u+.12)*l,v*1.25)]
        P=P+[(l,0)]+[(u,-v) for u,v in P[::-1]];A.poly([(x+cc*u-ss*v,y+ss*u+cc*v) for u,v in P],c1,O,3);A.poly([(x+cc*u-ss*v,y+ss*u+cc*v) for u,v in((.12*l,0),(.5*l,.05*l),(.85*l,0),(.5*l,-.05*l))],c2,None)
    def seg(P,c):A.D.line(P,fill=O,width=19);A.D.line(P,fill=c,width=12)
    seg([(560,0),(700,0),(700,190),(900,190),(900,400),(1080,400),(1080,600)],C['A']);seg([(0,420),(0,560),(250,560),(250,430),(470,430),(470,600),(720,600),(720,430)],C['A']);seg([(900,190),(1090,190),(1090,40)],C['E']);seg([(470,430),(610,330),(610,250)],C['E'])
    for x,y,a,l in((700,95,0,150),(790,190,pi/2,130),(790,190,-pi/2,130),(900,300,0,150),(900,300,pi,130),(1000,400,-pi/2,110),(990,400,pi/2,150),(1080,520,pi,130),(130,560,-pi/2,110),(130,560,pi/2,100),(360,430,-pi/2,100),(360,430,pi/2,120),(470,520,0,120),(600,600,-pi/2,120),(600,600,pi/2,90),(720,520,0,130),(1090,110,pi,130)):ang(x,y,a,l,C['G' if (x+y)%3 else 'E'],C['L'])
    for x,y,r in((700,0,58),(700,190,74),(900,190,82),(900,400,86),(1080,400,70),(1080,600,64),(0,560,64),(250,560,74),(250,430,56),(470,430,74),(470,600,60),(720,600,78),(720,430,62),(1090,30,60),(610,250,48)):flo(x,y,r,C['L'],C['E'])
    fill(A,'LAE',25,8)
    X,Y=A.w-255*1.19,A.h-255*1.19   # stepped corners
    stp=lambda n,s:[(X,Y)]+[p for i in range(n+1) for p in((X-(n-i)*s*1.35,Y-i*s),(X-(n-i)*s*1.35,Y-(i+1)*s))][:-1]+[(X,Y-(n+.0)*s)]
    for n,s,c in((6,62,'O'),(6,59,'A'),(6,54,'B')):st(stp(n,s),C[c],3)
    flo(X-95,Y-85,62,C['L'],C['A']);flo(X-250,Y-50,38,C['E'],C['L']);flo(X-55,Y-225,38,C['E'],C['L'])
    def star(q):   # eight-pointed with stepped edges (a quarter of it shows)
        R=[(620,0),(470,95),(470,190),(330,210),(300,330),(170,330),(0,430)];R=[(x*q,y*q) for x,y in R];return R+[(-x,y) for x,y in R[::-1][1:]]+[(-x,-y) for x,y in R[1:]]+[(x,-y) for x,y in R[::-1][1:-1]]
    for q,c in((1.06,'O'),(1.02,'A'),(.95,'O'),(.93,'M'),(.62,'O'),(.60,'A'),(.55,'B'),(.27,'O'),(.255,'L')):st(star(q),C[c],3)
    for x,y,a,l in((390,60,pi*.96,110),(300,150,pi*.75,90),(190,215,.9,85),(70,290,-1.2,95)):ang(x,y,a,l,C['G'],C['L'] if CW[k][2]!=CW[k][4] else C['A'])
    for x,y,r in((470,0,46),(400,120,40),(255,235,40),(115,270,36),(0,320,44)):flo(x,y,r,C['A'],C['E'])
    for x,y,r in((225,0,44),(140,90,36),(0,150,40)):flo(x,y,r,C['L'],C['E'])
    flo(0,0,72,C['A'],C['E']);frame(A,250);return mirror(A.im)
DS=dict(m=('Medallion Persian rug',d_m),v=('Great palmettes Persian rug',d_v),g=('Garden panels Persian rug',d_g),b=('Paisley Persian rug',d_b),s=('Great star Persian rug',d_s))
if __name__=='__main__':
    rs=np.random.RandomState(4);a=[x for x in sys.argv[1:] if x[0]!='-'];want=a[0] if a else 'mvgbs'
    n1=rs.randn(960,1440);from scipy.ndimage import gaussian_filter as gf
    big=gf(rs.randn(960,1440),(2,60));big/=big.std();knot=((np.arange(960)//2%2)[:,None]*2-1)*.012+((np.arange(1440)//2%2)[None]*2-1)*.008   # knots, and the slow change of shade from one batch of wool to the next
    for d in want:
        for k in(a[1] if len(a)>1 else CW):
            im=Image.fromarray(np.asarray(DS[d][1](k)).astype('u1')).resize((1440,960),Image.LANCZOS);x=np.asarray(im)/255.;x=np.clip(x*(1+.035*n1+.022*big+knot)[...,None],0,1);Image.fromarray((x*255).astype('u1')).save(f'site_rugs/pic_rp{d}{k}_d.jpg',quality=86)
