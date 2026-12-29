"""Wooden doors with inset panels in many arrangements (runs in kit2's namespace, after kit48). Traditional joinery, drawn by us."""
WT9=['#ffffff','#d2a57a','#a8714a','#6b4634','#3f2e26','=#f4f2ec','=#d8cfc0','=#26374a','=#5d7468','=#8fb8c4','=#c8453c','=#e6c36a','=#8b8781','=#17171a']
W9d='oak';C9d=(1,1,1);D9d=(.90,.90,.90);T9d=.040
def st9d(o,x,y,w,h,t=T9d,C=C9d,r=.003):BW(o,W9d,w,h,t,(x,y,0),C,r=r,uvrot=h>w)   # a stile or a rail, the grain along it
def bead9d(o,x0,x1,y0,y1,b=.014,top=True):   # the molding round an inset, on both faces
    for z in(1,-1):
        for y in(y0+b/2,y1-b/2)[:2 if top else 1]:BW(o,W9d,x1-x0,b,.010,((x0+x1)/2,y,z*.0125),D9d,r=.003)
        for x in(x0+b/2,x1-b/2):BW(o,W9d,b,y1-y0-2*b,.010,(x,(y0+y1)/2,z*.0125),D9d,r=.003,uvrot=True)
def pan9d(o,x0,x1,y0,y1,k='r',top=True):
    w,h,x,y=x1-x0,y1-y0,(x0+x1)/2,(y0+y1)/2;up=h>w
    if k=='g':BW(o,'clear',w,h,.006,(x,y,0),(1,1,1),r=.001);bead9d(o,x0,x1,y0,y1);return
    if k=='v':   # narrow boards side by side
        n=max(2,round(w/.075));q=w/n;BW(o,W9d,w,h,.010,(x,y,0),(.45,.45,.45),r=.001);[BW(o,W9d,q-.005,h,.020,(x0+q*(i+.5),y,0),(1-.05*(i%2),)*3,r=.004,uvrot=True) for i in range(n)];bead9d(o,x0,x1,y0,y1);return
    BW(o,W9d,w,h,.012,(x,y,0),C9d,r=.001,uvrot=up)
    if k=='r':BW(o,W9d,w-.075,h-.075,.030,(x,y,0),C9d,r=.009,uvrot=up)   # a raised field with a slope round it
    if k=='h':   # boards in a zigzag, cut to the field
        L_=.34;b=.074;a=pi/4
        import shapely.geometry as sg,shapely.affinity as sa
        bx=sg.box(x0+.012,y0+.012,x1-.012,y1-.012);e=b/np.cos(a);m_=x;j=0
        for yy in np.arange(y0-w,y1+w,e):
            for q in(-1,1):
                ln=(w/2)/np.cos(a)+.2;p=sg.Polygon([(m_,yy),(m_,yy+e-.006),(m_+q*w*.7,yy+e-.006+w*.7),(m_+q*w*.7,yy+w*.7)]).intersection(bx)
                if p.is_empty or p.area<4e-4 or p.geom_type!='Polygon':continue
                P=list(p.exterior.coords)[:-1];P=P if sg.LinearRing(P).is_ccw else P[::-1];j+=1;v=1-.045*((j*7)%4)
                for z in(-.0115,.0115):upr(o,W9d,P,z,.009,(v,v,v),.0015)
    if k=='d':   # a raised diamond
        a_,b_=w/2-.035,h/2-.035;[upr(o,W9d,[(x-a_,y),(x,y-b_),(x+a_,y),(x,y+b_)],z,.014,C9d,.005) for z in(-.012,.012)]
    if k=='s':   # rays from the middle of the foot
        n=7;R=min(w/2,h)*.96
        for z in(-.0115,.0115):
            for i in range(n):a0,a1=pi*(i+.07)/n,pi*(i+.93)/n;upr(o,W9d,[(x+.05*np.cos(a0),y0+.018+.05*np.sin(a0)),(x+R*np.cos(a0),y0+.018+(h-.034)*np.sin(a0)),(x+R*np.cos((a0+a1)/2),y0+.018+(h-.034)*np.sin((a0+a1)/2)),(x+R*np.cos(a1),y0+.018+(h-.034)*np.sin(a1)),(x+.05*np.cos(a1),y0+.018+.05*np.sin(a1))],z,.010,(1-.05*(i%2),)*3,.003)
    bead9d(o,x0,x1,y0,y1,top=top)
def arch9d(o,x0,x1,y1,r):   # fills the corners over an arched inset, whose top is at y1
    x=(x0+x1)/2;a=(x1-x0)/2;n=9;t=np.linspace(0,pi/2,n)
    for q in(-1,1):
        P=[(x+q*a*np.cos(u),y1-r+r*np.sin(u)) for u in t]+[(x+q*a,y1)];P=P if q<0 else P[::-1];P=P[::-1] if (sum(P[i][0]*P[i-1][1]-P[i-1][0]*P[i][1] for i in range(len(P)))>0) else P;upr(o,W9d,P,0,T9d-.002,C9d,.002)
        for z in(-.0125,.0125):T(o,W9d,[(x+q*a*np.cos(u),y1-r+(r-.006)*np.sin(u),z) for u in t],.0065,18,D9d,k=0)
# rows from the foot up: (height, how many side by side, kind); a height of 0 shares what is left; the number after '^' makes it arched
D9Ld=dict(
 one=([(0,1,'f')],.115),two=([(.62,1,'r'),(0,1,'r')],.115),arc=([(.62,1,'r'),(0,1,'r^')],.115),tri=([(0,3,'f'),(.34,1,'f')],.105),fou=([(.72,2,'r'),(0,2,'r')],.110),
 fiv=([(0,1,'r')]*5,.110),six=([(.60,2,'r'),(0,2,'r'),(.26,2,'r')],.105),eig=([(0,2,'r')]*4,.100),sqr=([(0,3,'r')]*6,.085),
 brd=([(0,1,'v')],.115),brx=([(.80,1,'vx'),(0,1,'v')],.115),her=([(0,1,'h')],.110),dia=([(.52,1,'r'),(0,1,'d'),(.40,1,'r')],.115),sun=([(.62,2,'r'),(0,2,'r'),(.40,1,'s')],.110),nin=([(.78,2,'r'),(0,3,'g3')],.110),lit=([(0,1,'v'),(.42,3,'g')],.110),sta=([(0,1,'v'),(.86,1,'v')],.105))
def pdoor9(k):
    R,sw=D9Ld[k]
    def f(o,s,g,c,H):
        w=sw if g>.6 else sw*.72;x0,x1=c-g/2,c+g/2;[st9d(o,x,H/2,w,H) for x in(x0+w/2,x1-w/2)];a,b=x0+w,x1-w;ft,tp,rl=.20,.115,min(.10,sw*.95)
        if len(R)>4:rl=.075
        n=len(R);free=H-ft-tp-rl*(n-1)-sum(r[0] for r in R);z0=sum(r[0]==0 for r in R);y=ft;st9d(o,c,ft/2,b-a,ft);st9d(o,c,H-tp/2,b-a,tp)
        for i,(h,m,t) in enumerate(R):
            h=h or free/z0;mu=min(.085,w*.8) if t[0]!='g' else .026;m=m if g>.6 else max(1,m-1) if m<3 else 2;q=(b-a-mu*(m-1))/m
            rows=3 if t=='g3' else 1;hh=(h-(rows-1)*mu)/rows
            for j in range(1,m):st9d(o,a+j*(q+mu)-mu/2,y+h/2,mu,h,T9d-.002 if t[0]!='g' else .030)
            for u in range(1,rows):st9d(o,c,y+u*(hh+mu)-mu/2,b-a,mu,.028)
            for j in range(m):
                for u in range(rows):
                    p=(a+j*(q+mu),a+j*(q+mu)+q,y+u*(hh+mu),y+u*(hh+mu)+hh);pan9d(o,*p,t[0],'^' not in t)
                    if '^' in t:arch9d(o,p[0],p[1],p[3],min(.17,q*.42))
                    if 'x' in t:
                        L_=np.hypot(p[1]-p[0],h)-.03;an=np.arctan2(h,p[1]-p[0])
                        for z in(1,-1):
                            for e in(1,-1):e_=M();BW(e_,W9d,L_-.05,.075,.011,(0,0,0),C9d if e>0 else D9d,r=.003);o.merge(e_,((p[0]+p[1])/2,y+h/2,z*(.0165+.002*(e>0))),rz=e*an)
            y+=h
            if i<n-1:st9d(o,c,y+rl/2,b-a,rl);y+=rl
        if k=='sta':   # the two halves: a dark gap across the middle, strap hinges and a bolt that joins them
            ym=H-tp-.86-rl/2;[pbx(o,'black',g-.002,.008,.002,(c,ym,z*(T9d/2+.0008)),(.05,.05,.05)) for z in(1,-1)]
            for z in(1,-1):
                for y_ in(.30,ym-.12,ym+.12,H-.20):pbx(o,'black',g*.52,.030,.006,(c-s*g*.23,y_,z*(T9d/2+.004)),(.14,.14,.15))
                pbx(o,'steel',.020,.15,.012,(c+s*g*.30,ym,z*(T9d/2+.007)),(.8,.8,.82))
        kx=c+s*(g/2-w/2)
        for z in(1,-1):
            cy(o,'brass',.027,.006,(kx,1.0,.020 if z>0 else -.026),rx=pi/2,n=20);cy(o,'brass',.010,.030,(kx,1.0,.024 if z>0 else -.054),rx=pi/2,n=12);S(o,'brass',.027,(kx,1.0,z*.066),n=14)
        [cy(o,'brass',.007,.09,(c-s*(g/2+.002),y_-.045,.020),n=10) for y_ in(.24,H/2,H-.24)]
    return f
N9=dict(one='Door with one long inset',two='Door with two insets',arc='Door with an arched inset',tri='Door with three tall insets',fou='Four-panel wooden door',fiv='Door with five insets in a stack',six='Six-panel wooden door',eig='Eight-panel wooden door',sqr='Door with eighteen small squares',
 brd='Boarded door in a frame',brx='Cottage door with a cross brace',her='Door with zigzag boards',dia='Door with a raised diamond',sun='Door with a sunburst',nin='Door with nine panes over two insets',lit='Boarded door with three small panes',sta='Stable door in two halves')
Y9=dict(one='shaker simple modern',two='classic traditional',arc='classic traditional round top',tri='craftsman bungalow mission',fou='four panel inset victorian classic',fiv='five panel inset 1920s horizontal',six='six panel inset colonial classic',eig='eight panel inset georgian',sqr='grid squares inset mediterranean',brd='cottage beadboard farmhouse',brx='farmhouse rustic x brace',her='herringbone chevron modern',dia='diamond deco',sun='sunburst fan deco front',nin='glass window kitchen back door farmhouse',lit='craftsman front door glass',sta='dutch door half door split barn cottage farmhouse shepherd hut')
KM49={}
for _q in D9Ld:
    for j_,x_ in enumerate(('','w','q')):
        for o_ in(0,1):i_='drw'+_q+x_+('_o' if o_ else '');KIT2.append((i_,N9[_q] if not(j_ or o_) else '','wood wooden timber inset panel painted '+Y9[_q]+' doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),pdoor9(_q)),WT9));KM49[i_]=W9d
