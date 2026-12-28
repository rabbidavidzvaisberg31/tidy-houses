"""The benches along the trails and by the showroom: slats on iron ends, the seat tipped a little back, the back leaning well away from it. Part of the street bakes"""
def seat_(x,y,z,a,h=None):   # a: the way it faces
    Ry=rot(a*180/pi)
    def tb(mat,w,hh,d,c,t=0.):   # a box tipped back by t about its long side
        T=np.array([[1,0,0],[0,cos(t),-sin(t)],[0,sin(t),cos(t)]]);R=Ry@T;s=np.array([w,hh,d]);P=[];N=[];F=[]
        for ax in range(3):
            for q in(1,-1):n=np.zeros(3);n[ax]=q;u=np.zeros(3);u[(ax+1)%3]=1;v=np.cross(n,u);b=len(P);P+=[(n*s+u*i*s+v*j*s)/2 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];N+=[n]*4;F+=[[b,b+1,b+2],[b,b+2,b+3]]
        verts(mat,np.array(P)@R.T+Ry@np.array(c)+[x,y,z],np.array(N)@R.T,F,local=False,h='' if h is None else h)
    st,bk=.07,.27   # how far seat and back are tipped
    for i in range(5):v=.195-.085*i;tb('cedarc',1.6,.028,.074,(0,.435-(.195-v)*np.tan(st),v),-st)
    for i in range(4):u=.115+.098*i;tb('cedarc',1.6,.086,.026,(0,.40+u*cos(bk),-.205-u*sin(bk)),-bk)
    for s in(-1,1):
        X=s*.62
        tb('black',.045,.42,.05,(X,.205,.185),.05);tb('black',.045,.42,.05,(X,.195,-.205),-.10)   # legs
        tb('black',.045,.045,.44,(X,.392,-.005),-st);tb('black',.045,.50,.035,(X,.40+.22*cos(bk),-.232-.22*sin(bk)),-bk)   # under the seat, behind the back
        tb('black',.035,.24,.035,(X+s*.045,.53,.17),0.);tb('cedarc',.062,.03,.47,(X+s*.045,.655,-.035),0.)   # the arm
