"""The Victorian: plan, mouldings, stairs and the outside of the house (used by house.py)"""
import numpy as np,make as K
from math import pi
OAK=(.42,.31,.21);DARK=(.26,.16,.10);TIL=(.72,.71,.69);BRK=(.40,.26,.21)
G=0;U=3.4;C=-2.7
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=3.05:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=3.05,tx=.095,u0=.73,hdri='je_gray_park',style='vic',ground=1,gy=-.75,lot=[0,0,6.5,5.5],path=[.1,.8,8.45],foot=[0,1.0,6.3,6.3],rooms=[
 R('parlor','Parlor',-6,-1.32,.9,5,OAK,.55),R('bay','Bay window',-5.2,-2.6,5.12,6.9,OAK,pi-.01),R('library','Library',-6,-1.32,-3,.78,DARK,.6),R('bathd','Downstairs bathroom',-6,-1.32,-5,-3.12,TIL,1.35),
 R('hall','Front hall',-1.2,1.2,-5,5,OAK,pi),R('dining','Dining room',1.32,6,.4,5,OAK,-.55),R('kitchen','Kitchen',1.32,6,-5,.28,TIL,-.6),
 R('porch','Front porch',-2.46,6.14,5.14,7.4,(.40,.40,.40),.35,G,2.8),R('garden','Garden terrace',-6.6,6.6,-10.6,-5.14,BRK,pi-.35),
 R('landing','Upstairs landing',-1.2,1.2,-5,5,OAK,0.0,U,2.75),R('main','Main bedroom',-6,-1.32,.9,5,OAK,.55,U,2.75),R('nook','Tower nook',-5.2,-2.6,5.12,6.9,OAK,pi-.01,U,2.75),R('sewing','Sewing room',-6,-1.32,-3,.78,OAK,.6,U,2.75),
 R('closet','Dressing closet',-6,-1.32,-5,-3.12,OAK,.5,U,2.75),R('second','Second bedroom',1.32,6,-1.08,5,OAK,-.6,U,2.75),R('bathu','Upstairs bathroom',1.32,6,-5,-1.2,TIL,-.6,U,2.75),
 R('cellar','Cellar',-1.2,6,-3.6,5,(.45,.44,.42),-.6,C,2.35),R('boiler','Boiler room',-6,-1.32,-3,.78,(.45,.44,.42),.6,C,2.35)],
 # rooms by number: 0 parlor 1 bay 2 library 3 bathd 4 hall 5 dining 6 kitchen 7 porch 8 garden 9 landing 10 main 11 nook 12 sewing 13 closet 14 second 15 bathu 16 cellar 17 boiler
 win=[(0,1,1.55,2.45,.55,2.55,1),(0,1,3.4,4.3,.55,2.55,1),(1,2,-4.85,-3.95,.55,2.55,1),(1,2,-3.85,-2.95,.55,2.55,1),(1,1,5.55,6.45,.55,2.55,1),(1,3,5.55,6.45,.55,2.55,1),(2,1,-2.55,-1.65,.55,2.55,1),(2,1,-.55,.35,.55,2.55,1),(3,0,-4.2,-3.4,1.2,2.45,1),
  (5,2,1.9,2.8,.55,2.55,1),(5,2,3.3,4.2,.55,2.55,1),(5,2,4.7,5.6,.55,2.55,1),(5,3,1.4,2.3,.55,2.55,1),(5,3,3.1,4.0,.55,2.55,1),(6,0,2.6,3.5,1.15,2.5,1),(6,0,3.6,4.5,1.15,2.5,1),(6,3,-3.9,-3.0,1.15,2.5,1),(6,3,-1.6,-.7,1.15,2.5,1),
  (9,0,-.45,.45,.6,2.3,1),(9,2,-.45,.45,.5,2.3,1),(10,1,1.55,2.45,.5,2.3,1),(10,1,3.4,4.3,.5,2.3,1),(11,2,-4.85,-3.95,.5,2.3,1),(11,2,-3.85,-2.95,.5,2.3,1),(11,1,5.55,6.45,.5,2.3,1),(11,3,5.55,6.45,.5,2.3,1),(12,1,-2.3,-1.4,.5,2.3,1),(12,1,-.8,.1,.5,2.3,1),(13,0,-4.1,-3.3,1.2,2.3,1),
  (14,2,2.7,3.6,.5,2.3,1),(14,2,3.75,4.65,.5,2.3,1),(14,3,.2,1.1,.5,2.3,1),(14,3,2.7,3.6,.5,2.3,1),(15,0,3.2,4.1,1.1,2.3,1),(15,3,-3.6,-2.7,1.1,2.3,1),(16,3,-1.9,-1.0,1.98,2.24,1),(16,3,1.4,2.3,1.98,2.24,1)],
 trans=[(6,4,2.66,3),(3,4,2.66,3),(5,6,2.66,3),(9,10,2.5,3),(9,12,2.5,3),(9,14,2.5,3),(9,15,2.5,3)],doors=[(0,1,-4.95,-2.85,2.62),(0,2,-4.5,-2.8,2.45),(4,0,3.2,4.7,2.45),(4,5,2.4,4.1,2.45),(6,4,-3.5,-2.6,2.2),(3,4,-4.55,-3.7,2.2),(5,6,2.1,3.0,2.2),(4,7,-.5,.5,2.3),(4,8,-.45,.45,2.3),
  (9,10,3.2,4.1,2.12),(10,11,-4.95,-2.85,2.4),(9,12,-2.92,-2.05,2.12),(9,13,-4.55,-3.7,2.12),(9,14,3.0,3.9,2.12),(9,15,-3.6,-2.75,2.12),(16,17,-2.95,-2.0,2.05)],
 out={7:(0,1,4,5),8:(2,5)},bare=[(7,1,7.04,7.5),(8,2,-6.7,-6.14),(8,2,6.14,6.7)],sky=[],
 # a below, b above, footprint, axis (1: along z), which way is up, treads, opening in the floor above
 stairs=[dict(a=4,b=9,x0=-1.2,x1=-.15,z0=-1.9,z1=2.9,ax=1,s=-1,n=17,well=[-1.2,-.15,-1.9,1.5]),dict(a=16,b=4,x0=-1.2,x1=-.15,z0=-1.9,z1=1.9,ax=1,s=-1,n=13,well=[-1.2,-.15,-1.9,1.3])])
_V=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)]);_Q=[((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((0,2,6,4),(0,0,-1)),((1,5,7,3),(0,0,1))]
_BP=np.array([_V[i] for q,_ in _Q for i in q]);_BN=np.array([n for q,n in _Q for _ in range(4)],float);_BF=np.array([[k,k+1,k+2] for k in range(0,24,4)]+[[k,k+2,k+3] for k in range(0,24,4)])
def bx(m,mat,w,h,d,c,ry=0,rx=0,rz=0,**k):   # a plain box, light enough for hundreds of them
    b=K.M().add(mat,_BP*[w,h,d],_BF,np.zeros((24,2)),N=_BN);m.merge(b,c,ry=ry,rx=rx,rz=rz)
CROWN=[(0,-.16),(.013,-.16),(.017,-.135),(.045,-.098),(.080,-.052),(.098,-.036),(.112,-.036),(.112,0)]
BASE=[(0,.215),(.007,.213),(.010,.206),(.018,.197),(.018,.187),(.013,.180),(.013,.168),(.019,.161),(.019,.020),(.026,.017),(.031,.009),(.032,0)]
def mold(m,mat,prof,c0,c1,pt,mit0=1,mit1=1):   # a moulding run along a wall, mitred into the corners
    P=[];F=[]
    for i in range(len(prof)-1):
        (a,y0),(b,y1)=prof[i],prof[i+1];k=len(P);P+=[pt(c0+a*mit0,y0,a),pt(c1-a*mit1,y0,a),pt(c1-b*mit1,y1,b),pt(c0+b*mit0,y1,b)];F+=[[k,k+1,k+2],[k,k+2,k+3]]
    P=np.array(P,float);F=np.array(F);n=np.cross(P[1]-P[0],P[2]-P[0]);d=np.array(pt(c0,0,1.))-np.array(pt(c0,0,0.));up=np.array([0,-1. if prof[0][1]<0 else 1.,0])
    if n@d+n@up*.5<0:F=F[:,::-1]
    N=np.repeat(np.cross(P[1::4]-P[0::4],P[2::4]-P[0::4]),4,0);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N=N if n@d+n@up*.5>=0 else -N
    m.add(mat,P,F,np.zeros((len(P),2)),N=N)
def newel(m,x,y,z,h=1.12,mat='white',s=.10):
    bx(m,mat,s,h*.42,s,(x,y+h*.21,z),r=.006,seg=.4);m.merge(_turn(h*.36,.036),(x,y+h*.42,z));bx(m,mat,s,h*.16,s,(x,y+h*.86,z),r=.006,seg=.4);bx(m,mat,s+.03,.022,s+.03,(x,y+h*.95,z),r=.006,seg=.4)
    P,F,U_=K.lathe([(0,0),(.022,.004),(.045,.03),(.052,.055),(.045,.08),(.025,.10),(0,.108)],14);m.add(mat,P+[x,y+h*.96,z],F,U_)
_tc={}
def _turn(h,r,mat='white',n=8):   # a turned post
    n=6 if r<.021 else n
    k=(round(h,3),r,mat)
    if k not in _tc:
        p=[(.8,0),(.55,.1),(1,.22),(.55,.55),(.5,.72),(.85,.8),(.8,1)] if r<.021 else [(.9,0),(.9,.06),(.55,.09),(.95,.13),(1,.2),(.85,.32),(.6,.5),(.5,.66),(.5,.74),(.85,.80),(.55,.84),(.9,.90),(.9,1)];m=K.M();P,F,U_=K.lathe([(r*a,h*b) for a,b in p],n);m.add(mat,P,F,U_);_tc[k]=m
    return _tc[k]
def step_(b,x0,x1,zc,d,top,nxt,gy):   # one solid step: its face as far down as the next tread, its cheeks down to the ground. b(w,h,d,centre) draws a box
    b(x1-x0-.06,top-nxt,d,((x0+x1)/2,(top+nxt)/2,zc))
    for x in(x0+.015,x1-.015):b(.03,top-gy,d-.004,(x,(top+gy)/2,zc))
def belly(g,q,x0,x1,z0,z1,ya,yb,CAP,W='white',O='walnut',panels=1):   # the closed side below a flight, and the nook behind it. W: paint, O: wood
    w=g(q['a'],W);o=g(q['a'],O);L=z1-z0
    P=[];F=[];N=[];e=.13;x=x1+.06;xb=x1-.034   # the wall below the flight, as thick as a wall, open at the back where the cellar steps go down
    zf=z1-.14;zk=z1-L*.985;top_=lambda z:min(ya+(yb-ya)*(z1-z)/L-e+.06,ya+CAP);zs=np.linspace(zf,zk,13)
    def quad(p,nn):
        k=len(P);P.extend(p);N.extend([nn]*4);a_,b_,c_=map(np.array,p[:3]);o_=np.dot(np.cross(b_-a_,c_-a_),nn)>0;F.extend([[k,k+1,k+2],[k,k+2,k+3]] if o_ else [[k,k+2,k+1],[k,k+3,k+2]])
    for za_,zb_ in zip(zs,zs[1:]):
        ta,tb=max(top_(za_),ya+.02),max(top_(zb_),ya+.02)
        for v0,v1 in((0,.34),(.34,.67),(.67,1)):
            for sx,s in((x,1),(xb,-1)):quad([(sx,ya+(ta-ya)*v0,za_),(sx,ya+(tb-ya)*v0,zb_),(sx,ya+(tb-ya)*v1,zb_),(sx,ya+(ta-ya)*v1,za_)],(s,0,0))
        nn=np.array([0,za_-zb_,tb-ta]);quad([(x,ta,za_),(x,tb,zb_),(xb,tb,zb_),(xb,ta,za_)],tuple(nn/np.linalg.norm(nn)))
    tk=top_(zk)
    for v0 in np.linspace(0,1,7)[:-1]:quad([(x,ya+(tk-ya)*v0,zk),(xb,ya+(tk-ya)*v0,zk),(xb,ya+(tk-ya)*(v0+1/6),zk),(x,ya+(tk-ya)*(v0+1/6),zk)],(0,0,-1))
    w.add(W,np.array(P,float),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
    for a in np.arange(z0+.35,z1-1.1,.62):   # raised panels
        h=(z1-a-.55)*(yb-ya)/L-.42
        if h>.3 and panels==1:bx(w,W,.016,min(h,2.5),.46,(x+.004,ya+.14+min(h,2.5)/2,a+.25),r=.007,seg=.4)
    # the space below, finished as a nook: a cased opening at the tall end, panels and a skirting inside, and a low wall where nobody can stand any more
    g_=(yb-ya)/L;so=lambda z:ya+g_*(z1-z)-.19;hk=tk-ya;zn=z1-1.34/g_;xm=(x+xb)/2
    bx(o,O,x-xb+.05,hk,.13,(xm,ya+hk/2,zk-.01),r=.006,seg=.5);bx(o,O,x-xb+.08,.16,.16,(xm,ya+.08,zk-.01),r=.006,seg=.5)
    bx(o,O,.022,hk-.06,.13,(x0+.011,ya+hk/2-.03,zk-.01),r=.004,seg=.5);bx(o,O,xb-x0,.17,.13,((xb+x0)/2,so(zk)-.075,zk-.01),r=.006,seg=.5)
    if not q.get('over'):
        bx(w,W,xb-x0,1.17,.04,((xb+x0)/2,ya+.585,zn-.02),r=.002,seg=.4);bx(w,W,xb-x0-.34,.62,.014,((xb+x0)/2,ya+.60,zn-.047),r=.006,seg=.4);bx(o,O,xb-x0,.13,.018,((xb+x0)/2,ya+.065,zn-.049),r=.004,seg=.5)
        bx(o,O,.018,.13,zn-zk-.06,(xb-.009,ya+.065,(zn+zk)/2+.03),r=.004,seg=.5)
        for a in np.arange(zk+.22,zn-.5,.62):
            h=so(a+.46)-ya-.42
            if h>.3:bx(w,W,.014,min(h,2.3),.46,(xb-.004,ya+.24+min(h,2.3)/2,a+.23),r=.006,seg=.4)
    bx(o,O,.018,.13,z1-.16-zk-.06,(x+.009,ya+.065,(z1-.14+zk)/2+.02),r=.004,seg=.5)
def stairx(g,q,ya,yb,ra=None,room=None):   # a flight that climbs along x: built along z, then turned
    t={};x0,x1=q['x0'],q['x1'];up=q['s']>0;tz=(lambda a,b:(x0+x1-b,x0+x1-a)) if up else (lambda a,b:(a,b));R=lambda k:k and [k[0],k[3],k[4],*tz(k[1],k[2])];w_=q.get('well')
    stair(lambda r,m:t.setdefault((r,m),K.M()),dict(q,ax=1,s=-1,x0=q['z0'],x1=q['z1'],z0=x0,z1=x1,ra=R(ra),well=[w_[2],w_[3],*tz(w_[0],w_[1])] if w_ else [q["z0"],q["z1"],x0,x1]),ya,yb,R(room))
    o=[0,0,0] if not up else [x0+x1,0,0];sg=-1 if up else 1
    for (r,mt),m in t.items():
        for k,l in m.p.items():
            for P,F,U,C,N in l:
                N=K.smooth(P,F) if N is None else np.asarray(N);w=lambda V,q_:np.stack([sg*V[:,2]+q_[0],V[:,1]+q_[1],V[:,0]+q_[2]],1)
                g(r,mt).p.setdefault(k,[]).append((w(np.asarray(P),o),np.asarray(F) if up else np.asarray(F)[:,::-1],U,C,w(N,[0,0,0])))
def stair(g,q,ya,yb,room=None):   # g(room, material) gives the mesh to add to
    if q.get('flip'):   # the same stair seen in a mirror: its open side is on the left
        nm=lambda k:{'walnut':q.get('mt'),'white':q.get('wh')}.get(k) or k   # mt: the treads and rails in another material, wh: the painted parts
        t={};c=q['x0']+q['x1'];stair(lambda r,m:t.setdefault((r,m),K.M()),dict(q,flip=0,ra=q.get('ra') and [q['ra'][0],c-q['ra'][2],c-q['ra'][1],*q['ra'][3:]]),ya,yb,room and [room[0],c-room[2],c-room[1],*room[3:]])   # the room turns with it
        for (r,mt),m in t.items():
            for k,l in m.p.items():
                for P,F,U,C,N in l:N=K.smooth(P,F) if N is None else np.asarray(N);g(r,nm(mt)).p.setdefault(nm(k),[]).append((np.asarray(P)*[-1,1,1]+[c,0,0],np.asarray(F)[:,::-1],U,C,N*[-1,1,1]))
        return
    if q['s']>0 and q['ax']:   # one that climbs the other way: the same stair seen in a mirror across its length
        t={};c=q['z0']+q['z1'];w=q.get('well');stair(lambda r,m:t.setdefault((r,m),K.M()),dict(q,s=-1,ra=q.get('ra') and [*q['ra'][:3],c-q['ra'][4],c-q['ra'][3]],well=w and [w[0],w[1],c-w[3],c-w[2]]),ya,yb,room and [*room[:3],c-room[4],c-room[3]])
        for (r,mt),m in t.items():
            for k,l in m.p.items():
                for P,F,U,C,N in l:N=K.smooth(P,F) if N is None else np.asarray(N);g(r,mt).p.setdefault(k,[]).append((np.asarray(P)*[1,1,-1]+[0,0,c],np.asarray(F)[:,::-1],U,C,N*[1,1,-1]))
        return
    if q.get('st'):   # in the manner of its house
        import flight;flight.draw(g,q,ya,yb,room);return
    CAP=q.get('cap',3.0);n=q['n'];x0,x1,z0,z1=q['x0'],q['x1'],q['z0'],q['z1'];L=z1-z0;ri=(yb-ya)/(n+1);td=L/n;main=(q['b']==9 or bool(q.get('sq')) or bool(q.get('main'))) and not q.get('rail');wd=x1-x0;xc=(x0+x1)/2
    zt=lambda k:z1-td*(k+.5);w=g(q['a'],'white');o=g(q['a'],'walnut' if main else 'oak');fr=q.get('frame','oak');of=g(q['a'],fr) if not main else o   # frame: what the sides and the rails are made of
    for k in range(n):
        y=ya+ri*(k+1);bx(o if main or not q.get('tread') else g(q['a'],q['tread']),'walnut' if main else q.get('tread','oak'),wd-.02,.032,td+.03,(xc,y-.016,zt(k)+.012),r=.007,seg=.4)
        if main:bx(w,'white',wd-.02,ri,.018,(xc,y-ri/2-.016,z1-td*k-.008),r=.002,seg=.5)
    if main:bx(w,'white',wd-.02,ri,.018,(xc,yb-ri/2-.02,z0+.009),r=.002,seg=.5)
    # stringers, soffit and the panelled side below
    sl=np.arctan2(yb-ya,L);ln=np.hypot(L,yb-ya)
    for x in(x0+.012,x1-.012):bx(w if main else of,'white' if main else fr,.024,.30 if main else .24,ln,(x,(ya+yb)/2-.02 if main else (ya+yb)/2-.06,(z0+z1)/2),rx=sl,r=.003,seg=.5)
    if main:
        bx(w,'white',wd-.03,.03,ln-.1,(xc,(ya+yb)/2-.17,(z0+z1)/2),rx=sl,r=.003,seg=.6)
        belly(g,q,x0,x1,z0,z1,ya,yb,CAP)
    # balusters and rail on the open side
    x=x1-.05;hr=.88;ir=q.get('iron')
    def nw(m,x,y,z,h=1.12,s=.10):   # the post at the end of a rail
        if not q.get('sq'):return newel(m,x,y,z,h,s=s)
        m=g(q['b'] if y>=yb-.01 else q['a'],'walnut');k_=.22 if q['sq']==1 else .02;bx(m,'walnut',s,h+k_,s,(x,y+(h+k_)/2,z));bx(m,'walnut',s+(.10 if k_>.1 else .02),.035,s+(.10 if k_>.1 else .02),(x,y+h+k_+.015,z));[bx(g(q['b'] if y>=yb-.01 else q['a'],'white'),'white',*d,(x,y+h+.10-.075*j,z)) for j in range(4 if q['sq']==1 else 0) for d in((.036,.036,s+.006),(s+.006,.036,.036))]
    def post(m,h,at):
        if ir:bx(g(q['b'] if at[1]>=yb-.01 else q['a'],'black'),'black',.016,h,.016,(at[0],at[1]+h/2,at[2]))
        elif q.get('sq'):bx(g(q['b'] if at[1]>=yb-.01 else q['a'],'walnut'),'walnut',.030,h,.030,(at[0],at[1]+h/2,at[2]))
        else:m.merge(_turn(h,.019),at)
    top=q['well'][3];end=max(top,z0) if main else z0
    for k in range(n):
        z=zt(k);y=ya+ri*(k+1)
        if main and y+1.0>ya+CAP+.02 and z<top:   # the last ones, where the rail has met the ceiling, go up to it
            for j in range(k,n):
                y=ya+ri*(j+1);h=ya+CAP+.04-y
                if h<.12:break
                for d in(-.07,.07):post(w,h,(x,y,zt(j)+d))
            break
        if main:
            for d in(-.07,.07):post(w,hr-(d)*(yb-ya)/L,(x,y,z+d))
    if main:
        k=max(1,sum(1 for i in range(n) if not(ya+ri*(i+1)+1.0>ya+CAP+.02 and zt(i)<top)));za=z1-.05;zb=zt(k-1)-td/2;ya_=ya+ri*.5+hr+.09;yb_=ya_+(za-zb)*(yb-ya)/L;m=(za+zb)/2;bx(o,'walnut',.062,.05,np.hypot(za-zb,yb_-ya_),(x,(ya_+yb_)/2+.01,m),rx=sl,r=.02,seg=.4);nw(w,x,ya,z1+.02,1.22,s=.12)
        b=g(q['b'],'white');bo=g(q['b'],'walnut');wx0,wx1,wz0,wz1=q['well'];X=wx1+.03;Z=wz1+.04   # around the opening upstairs
        for z in np.arange(wz0+.16,Z-.08,.125):post(b,.86,(X,yb,z))
        for z in np.arange(wx0+.10,X-.08,.125):post(b,.86,(z,yb,Z))
        bx(bo,'walnut',.062,.05,Z-wz0,(X,yb+.885,(wz0+Z)/2),r=.02,seg=.4);bx(bo,'walnut',X-wx0,.05,.062,((wx0+X)/2,yb+.885,Z),r=.02,seg=.4);nw(b,X,yb,wz0+.05);nw(b,X,yb,Z)
    else:
        for a,b_ in((x0+.05,0),(x1-.05,1)):bx(of,fr,.045,.045,ln*.92,(a,(ya+yb)/2+.86,(z0+z1)/2),rx=sl,r=.015,seg=.5)
        for z in(z1-.15,(z0+z1)/2):bx(of,fr,.05,.95,.05,(x1-.05,ya+(z1-z)/L*(yb-ya)+.42,z),r=.006,seg=.5)
        ra=q.get('ra')   # a slat on every half tread, on each side that has no wall beside it
        for a,op in((x0+.05,not ra or x0-ra[1]>.25),(x1-.05,not ra or ra[2]-x1>.25)):
            if q.get('glass') and op:   # sheets of glass, cut to the slope
                gm=g(q['a'],'clear');nn=max(2,round(L/1.3))
                for i in range(nn):
                    za,zb=z1-L*(i+.012)/nn,z1-L*(i+.988)/nn;yl=lambda z,h:ya+(z1-z)/L*(yb-ya)+h;P=np.array([(a+e,yl(z,h),z) for e in(-.005,.005) for z,h in((za,.10),(zb,.10),(zb,.84),(za,.84))]);gm.add('clear',P,np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),N=np.array([[-1.,0,0]]*4+[[1.,0,0]]*4))
                continue
            for k in range(n if op else 0):
                for d in(-.25,.25):bx(of,fr,.02,.86,.02,(a,ya+ri*(k+1)+.43-d*ri*.9,zt(k)+d*td),r=.003,seg=.8)
        if q.get('rail'):   # square posts and slats round the opening above, on the sides that are not walls
            b=g(q['b'],fr);wx0,wx1,wz0,wz1=q['well'];e=.065 if q.get('under') else .045   # under: another flight stands over this opening and closes its end
            run=([] if q.get('sides') or q.get('under') and wx0-room[1]<.3 else [(wx0-e,wz0,wx0-e,wz1+e)])+([(wx1+e,wz0,wx1+e,wz1+e)] if room[2]-wx1>.3 else [])+([] if q.get('under') else [(max(wx0-e,room[1]+.03),wz1+e,min(wx1+e,room[2]-.03),wz1+e)])
            for ax_,az,bx_,bz in run:
                d=np.array([bx_-ax_,bz-az]);l_=np.hypot(*d);al=abs(d[0])>abs(d[1]);S=lambda w,h,t,u,y:bx(b,fr,*((w,h,t) if al else (t,h,w)),(ax_+d[0]*u,yb+y,az+d[1]*u))
                S(l_,.045,.075,.5,.93);S(l_,.03,.05,.5,.84);S(l_,.035,.05,.5,.09);n_=max(2,int(l_/.115))
                if q.get('glass'):
                    bx(g(q['b'],'clear'),'clear',*((l_-.05,.72,.010) if al else (.010,.72,l_-.05)),(ax_+d[0]/2,yb+.465,az+d[1]/2))
                    for u in(0,1):S(.045,.98,.045,u,.49)
                    continue
                for i in range(1,n_):S(.022,.72,.022,i/n_,.465)
                for u in(0,1):S(.095,1.03,.095,u,.515);S(.125,.03,.125,u,1.045)
def shaft(g,q,y0,y1,hi):   # the edge of the floor, seen inside the opening
    a,b,c,d=q['well'];m=g(q['a'],'white');y1-=.006;y0+=.006;h=y1-y0;y=(y0+y1)/2;t=.02
    s_=.004;[bx(m,'white',t,h,d-c,(x,y,(c+d)/2)) for x in(b+t/2-s_,a-t/2+s_)]
    for z in(c-t/2+s_,d+t/2-s_):bx(m,'white',b-a+2*t,h,t,((a+b)/2,y,z))
def medallion(m,x,y,z,r=.42):
    P,F,U_=K.lathe([(0,-.05),(.05,-.048),(.07,-.03),(.13,-.022),(.16,-.036),(.19,-.022),(.30,-.014),(.34,-.034),(.38,-.030),(.42,0)],48);k=r/.42;m.add('white',P*[k,1,k]+[x,y,z],F,U_)
    for a in np.arange(12)*pi/6:bx(m,'white',.075*k,.014,.03*k,(x+.245*k*np.cos(a),y-.021,z+.245*k*np.sin(a)),ry=-a,r=.006,seg=.3)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];m=g(r,'white');plain=q[0] in('cellar','boiler')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1)
            pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)))
            if plain:continue
            m2=g((r,w),'white');mold(m2,'white',CROWN,lo,hi,pt(y+h));x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:mold(m2,'white',BASE,x,p,pt(y),x==lo,p==hi)
                x=k
        if q[0] in('parlor','dining','main','library'):medallion(g((r,4),'white'),(x0+x1)/2,y+h,(z0+z1)/2,.5 if q[0]!='library' else .4)
        if q[0]=='hall':medallion(g((r,4),'white'),.55,y+h,3.9,.34)
# ---------- the outside: planes to paint (siding, shingles, roof, brick), and trim
SID,SHI,ROOF,FND=(.66,.70,.70),(.58,.62,.63),(.20,.20,.22),(.42,.25,.20)
BX=(-6.14,6.14,-5.14,5.14);EV=6.32;OV=.42;SL=.86;TW=(-5.34,-2.46,7.04)
def planes(PL,wins,doors):
    x0,x1,z0,z1=BX
    def wall(w,mat,a,b,y0,y1,at,poly=None):   # w: which way it faces: 0 back 1 left 2 front 3 right
        at+=(.006 if mat in(1,3) else 0)*(1 if w>1 else -1);al=w in(0,2);nn=((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w];o=(a,y1,at) if al else (at,y1,a);hs=[]
        for (ww,p,q,s,t,pos) in wins+doors:
            if ww==w and abs(pos-at)<.2 and p<b and q>a and s<y1 and t>y0:hs.append((p-a,q-a,y1-t,y1-s))
        PL.append((7,20+mat,o,(1,0,0) if al else (0,0,1),(0,-1,0),b-a,y1-y0,nn,(SID,SHI,ROOF,FND)[mat],hs)+((poly,) if poly else ()))
    gy=-.75;bt=3.22
    for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(3,z0,z1,x1),(2,x0,TW[0],z1),(2,TW[1],x1,z1),(1,z1,TW[2],TW[0]),(3,z1,TW[2],TW[1]),(2,TW[0],TW[1],TW[2])):
        wall(w,3,a,b,gy,-.10,at)
        if w==2 and at==z1 and a>-3 or w==3 and at==TW[1]:wall(w,0,a,b,2.84,bt,at)   # the porch has its own wall lower down
        elif w==0:wall(w,0,a,b,3.05,bt,at)
        else:wall(w,0,a,b,-.10,bt,at)
        wall(w,0,a,b,bt,EV,at)
    for w in(1,2,3,0):   # top of the tower
        a,b,at=((TW[0],TW[1],TW[2]) if w==2 else (TW[0],TW[1],z1-.3) if w==0 else (z1-.3,TW[2],TW[0] if w==1 else TW[1]));wall(w,1,a,b,EV,8.75,at)
    n=lambda v:tuple(np.array(v,float)/np.linalg.norm(v))
    # main roof: ridge along x, gables at the sides
    E=5.14+OV;top=EV+E*SL;ln=np.hypot(E,top-EV);X0,X1=x0-.35,x1+.35
    for s in(1,-1):PL.append((7,22,(X0,top,0),(1,0,0),n((0,-(top-EV),s*E)),X1-X0,ln,n((0,E,s*(top-EV))),ROOF,[]))
    for w,at in((1,x0),(3,x1)):
        h=(z1)*SL;wall(w,1,z0,z1,EV+OV*SL-.02,EV+OV*SL+h,at,[(0,h+.02),(2*z1,h+.02),(z1,0)]);wall(w,1,z0,z1,EV-.02,EV+OV*SL,at)
    # front gable over the second bedroom
    cx,hw=3.68,2.42;gx=hw+.35;ry=EV+gx*1.12+.0;zf=z1+OV;zb=(top-ry)/SL;gl=np.hypot(gx,ry-EV)
    for s in(1,-1):
        v=n((s*gx,-(ry-EV),0));L=zf-zb;PL.append((7,22,(cx,ry,zf),(0,0,-1),v,L,gl,n((s*(ry-EV),gx,0)),ROOF,[],[(0,0),(L,0),(0,gl)]))
    hh=hw*1.12;wall(2,1,cx-hw,cx+hw,EV+.35*1.12-.02,EV+.35*1.12+hh,z1,[(0,hh+.02),(2*hw,hh+.02),(hw,0)]);wall(2,1,cx-hw,cx+hw,EV-.02,EV+.35*1.12,z1)
    # tower roof: a steep pyramid
    a0,a1,b0,b1=TW[0]-.34,TW[1]+.34,z1-.3-.34,TW[2]+.34;ax,az=(a0+a1)/2,(b0+b1)/2;ty=8.72;tp=12.1
    for o,u,L,d,nn in(((a0,ty,b1),(1,0,0),a1-a0,(b1-az),(0,1,1)),((a0,ty,b0),(1,0,0),a1-a0,(az-b0),(0,1,-1)),((a0,ty,b0),(0,0,1),b1-b0,(ax-a0),(-1,1,0)),((a1,ty,b0),(0,0,1),b1-b0,(a1-ax),(1,1,0))):
        h=tp-ty;s=np.hypot(d,h);side=np.array([np.sign(nn[0])*-d,h,np.sign(nn[2])*-d]);v=side/s;N=n((np.sign(nn[0])*h,d,np.sign(nn[2])*h));O=np.array(o)+v*s
        PL.append((7,22,tuple(O),u,tuple(-v),L,s,N,ROOF,[],[(0,s),(L,s),(L/2,0)]))
    # porch roof: a low lean-to
    px0,px1,pz=-2.46,6.14+.45,7.4+.42;yt=3.62;yb=3.06;s=np.hypot(pz-z1,yt-yb);PL.append((7,22,(px0,yt,z1),(1,0,0),n((0,yb-yt,pz-z1)),px1-px0,s,n((0,pz-z1,yt-yb)),ROOF,[]))
    PL.append((7,22,(x1-.02,yb,z1),(0,0,1),(0,-1,0),.01,.01,(1,0,0),ROOF,[]))
def t_lat(B,p,a,b,ry):   # a lattice panel under a porch, framed, from a to b
    for y in(-.20,-.71):B(b-a,.07,.04,p((a+b)/2,y,.012),ry=ry)
    for u in np.linspace(a+.03,b-.03,max(2,round((b-a)/1.2)+1)):B(.07,.58,.045,p(u,-.455,.012),ry=ry)
    for y in np.arange(-.64,-.24,.085):B(b-a,.022,.014,p((a+b)/2,y,-.004),ry=ry)
    for u in np.arange(a+.08,b-.04,.085):B(.022,.48,.014,p(u,-.455,.008),ry=ry)
def outside(g,wins,doors,glass):
    x0,x1,z0,z1=BX;m=g(7,'ext');B=lambda w,h,d,c,**k:bx(m,'ext',w,h,d,c,**{**dict(r=.006,seg=.5),**k});gy=-.75
    pt=lambda w,c,y,at,o:(c,y,at+(o if w==2 else -o)) if w in(0,2) else (at+(o if w==3 else -o),y,c)
    def bar(w,c,y,at,o,W,h,d,**k):B(W,h,d,pt(w,c,y,at,o),ry=0 if w in(0,2) else pi/2,**k)
    for w,a,b,s,t,at in wins:   # casings, hoods and sashes
        W=b-a;c=(a+b)/2;small=t-s<.5
        for q in(a-.055,b+.055):bar(w,q,(s+t)/2,at,.014,.11,t-s,.03)
        if not small:bar(w,c,t+.075,at,.02,W+.24,.15,.045);bar(w,c,t+.165,at,.045,W+.34,.035,.10);bar(w,c,s-.03,at,.035,W+.28,.05,.09);[bar(w,q,s-.10,at,.02,.07,.10,.05) for q in(a-.03,b+.03)]
        glass.append((w,a,b,s,t,at-(.09 if w>1 else -.09)))
        bar(w,c,(s+t)/2,at,-.075,W,.05,.03)
        for q in(a+.02,b-.02):bar(w,q,(s+t)/2,at,-.075,.04,t-s,.03)
        for q in(s+.02,t-.02):bar(w,c,q,at,-.075,W,.05,.03)
    F=[(0,x0,x1,z0),(1,z0,z1,x0),(3,z0,z1,x1),(2,x0,TW[0],z1),(2,TW[1],x1,z1),(1,z1,TW[2],TW[0]),(3,z1,TW[2],TW[1]),(2,TW[0],TW[1],TW[2])]
    for w,a,b,at in F:
        c=(a+b)/2;W=b-a
        porch=w==2 and at==z1 and a>-3 or w==3 and at==TW[1]
        if not porch:bar(w,c,-.10,at,.02,W+.06,.16,.05)
        bar(w,c,3.24,at,.022,W+.05,.20,.05);bar(w,c,3.355,at,.05,W+.10,.03,.11);bar(w,c,EV-.16,at,.02,W+.04,.28,.045)
        n=max(2,int(W/.62))   # brackets under the eaves
        for i in range(n+1):bar(w,a+.12+(W-.24)*i/n,EV-.12,at,.10,.07,.20,.18)
    for x in(x0,x1):
        for z in(z0,z1):B(.16,6.4,.16,(x,3.05,z))
    for x in TW[:2]:B(.16,9.4,.16,(x,4.05,TW[2]));[B(.14,2.45,.14,(x,7.5,z)) for z in(TW[2],z1-.3)]
    # eaves, fascias, bargeboards
    E=5.14+OV;top=EV+E*SL
    for s in(1,-1):B(x1-x0+.72,.17,.05,(0,EV-.05,s*E));B(x1-x0+.70,.03,OV+.02,(0,EV-.12,s*(z1+OV/2)))
    a=np.arctan2(top-EV,E);l=np.hypot(E,top-EV)
    for x in(x0-.34,x1+.34):
        for s in(1,-1):B(.05,.24,l+.1,(x,(EV+top)/2-.07,s*E/2),rx=s*a)
        B(.05,.05,1.9,(x,top-1.05,0));B(.05,1.25,.06,(x,top-.55,0));[B(.045,.05,.95,(x,top-.62,s*.36),rx=s*-.75) for s in(1,-1)]
        P,F_,U_=K.lathe([(.03,-1.5),(.05,-1.42),(.03,-1.3),(.03,.1),(.06,.2),(.03,.3),(.05,.42),(.012,.62),(0,.66)],10);m.add('ext',P+[x,top,0],F_,U_)
    cx,gx,ry=3.68,2.77,EV+2.77*1.12;zf=z1+OV;a=np.arctan2(ry-EV,gx);l=np.hypot(gx,ry-EV)
    for s in(1,-1):B(l+.1,.24,.05,(cx+s*gx/2,(EV+ry)/2-.07,zf),rz=-s*a);B(.95,.05,.045,(cx+s*.32,ry-.78,zf),rz=s*.8)
    B(1.7,.05,.05,(cx,ry-.98,zf));B(.06,1.2,.05,(cx,ry-.55,zf));P,F_,U_=K.lathe([(.03,-1.45),(.05,-1.36),(.03,-1.25),(.03,.1),(.06,.2),(.03,.3),(.05,.42),(.012,.62),(0,.66)],10);m.add('ext',P+[cx,ry,zf],F_,U_)
    # round window in the gable
    P,F_,U_=K.lathe([(.30,0),(.30,.05),(.40,.05),(.42,.02),(.42,0)],28);R_=P[:,[0,2,1]]*[1,1,1];m.add('ext',R_+[cx,EV+1.35,z1],F_[:,::-1],U_);B(.62,.03,.03,(cx,EV+1.35,z1+.03));B(.03,.62,.03,(cx,EV+1.35,z1+.03));glass.append((2,cx-.26,cx+.26,EV+1.35-.26,EV+1.35+.26,z1+.024))
    a0,a1,b0,b1=TW[0]-.34,TW[1]+.34,z1-.64,TW[2]+.34;ty=8.72
    for z in(b0,b1):B(a1-a0,.18,.05,((a0+a1)/2,ty-.05,z))
    for x in(a0,a1):B(.05,.18,b1-b0,(x,ty-.05,(b0+b1)/2))
    B(a1-a0-.04,.03,b1-b0-.04,((a0+a1)/2,ty-.12,(b0+b1)/2))
    for w,a,b,at in((2,TW[0],TW[1],TW[2]),(1,z1-.3,TW[2],TW[0]),(3,z1-.3,TW[2],TW[1])):
        c=(a+b)/2;W=b-a;n=max(2,int(W/.5));[bar(w,a+.1+(W-.2)*i/n,ty-.22,at,.09,.07,.20,.17) for i in range(n+1)]
        for d in((-.62,.62) if w==2 else (0,)):
            s,t=7.05,8.15;A,B_=c+d-.36,c+d+.36;[bar(w,q,(s+t)/2,at,.014,.09,t-s,.03) for q in(A-.04,B_+.04)];bar(w,c+d,t+.05,at,.03,.96,.11,.06);bar(w,c+d,s-.03,at,.03,.92,.05,.07);bar(w,c+d,(s+t)/2,at,.012,.72,.03,.02);glass.append((w,A,B_,s,t,at+(.017 if w>1 else -.017)))
    P,F_,U_=K.lathe([(.10,-.25),(.05,-.05),(.09,.06),(.04,.18),(.02,.6),(.05,.68),(.02,.76),(.012,1.15),(0,1.2)],12);m.add('ext',P+[(a0+a1)/2,12.1,(b0+b1)/2],F_,U_)
    # porch: columns, frieze, railings, steps
    X0,X1,ZF=-2.30,5.98,7.24;st=(-.75,.95);cols=[X0,st[0]-.1,st[1]+.1,2.75,4.4,X1];_,_,H=0,0,2.8
    for x in cols:
        B(.17,.75,.17,(x,.375,ZF));m.merge(_turn(1.62,.075,'ext',14),(x,.75,ZF));B(.15,.44,.15,(x,2.58,ZF));B(.22,.03,.22,(x,.76,ZF))
        for s in(1,-1):
            if x+s*.1<X0 or x+s*.1>X1:continue
            for i in range(5):t=i/4*pi/2;B(.10,.035,.035,(x+s*(.10+.30*(1-np.cos(t))),2.28-.36*(1-np.sin(t))+.0,ZF),rz=s*(pi/2-t))
    B(.17,.75,.17,(X1,.375,5.3));B(.15,2.05,.15,(X1,1.78,5.3))
    B(X1-X0+.2,.16,.16,((X0+X1)/2,2.76,ZF));B(X1-X0,.035,.05,((X0+X1)/2,2.30,ZF));B(.16,.16,ZF-5.14,(X1,2.76,(ZF+5.14)/2));B(.05,.035,ZF-5.14,(X1,2.30,(ZF+5.14)/2))
    for x in np.arange(X0+.12,X1-.05,.105):
        if min(abs(x-c) for c in cols)>.09:m.merge(_turn(.36,.014,'ext',6),(x,2.32,ZF))
    for z in np.arange(5.42,ZF-.1,.105):m.merge(_turn(.36,.014,'ext',6),(X1,2.32,z))
    def rail(a,b,al,at):
        L=b-a;p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));r=0 if al else pi/2;B(L,.05,.08,p((a+b)/2,.88),ry=r);B(L,.04,.06,p((a+b)/2,.12),ry=r)
        for u in np.arange(a+.07,b-.03,.115):m.merge(_turn(.72,.02,'ext',7),p(u,.14))
    for a,b in zip(cols[:-1],cols[1:]):
        if a!=cols[1]:rail(a+.08,b-.08,True,ZF)
    rail(5.38,ZF-.08,False,X1)
    B(X1-X0+.5,.16,.06,((X0+X1)/2,-.086,7.435));B(.06,.16,2.2,(X1+.18,-.09,6.3))
    for i in range(3):y=-.1875*(i+1);B(st[1]-st[0]+.1,.05,.34,((st[0]+st[1])/2,y,7.42+.15+.3*i));step_(lambda *a:B(*a),st[0]-.03,st[1]+.03,7.575+.3*i,.31,y-.02,-.1875*(i+2)-(.0 if i<2 else .02),-.77)
    B(st[1]-st[0]+.06,.2,.05,((st[0]+st[1])/2,-.112,7.40))
    for x in st:[newel(m,x+(-.1 if x<0 else .1),-.60 if z>8 else -.75,z,1.1 if z>8 else 1.1,'ext') for z in(8.38,)];B(.06,.06,1.25,(x+(-.1 if x<0 else .1),.62,7.82),rx=.42)
    for a,b in((X0-.05,st[0]-.02),(st[1]+.02,X1+.14)):t_lat(B,lambda u,y,o:(u,y,7.34+o),a,b,0);bx(g(7,'black'),'black',b-a,.62,.02,((a+b)/2,-.46,7.30))
    t_lat(B,lambda u,y,o:(X1+.12+o,y,u),5.16,7.36,pi/2);bx(g(7,'black'),'black',.02,.62,2.2,(X1+.08,-.46,6.26))
    px1=6.14+.45;B(px1+2.46,.14,.05,((px1-2.46)/2,3.02,7.82));B(.05,.14,2.68,(px1,3.02,6.48));B(px1+2.46-.1,.03,2.6,((px1-2.46)/2,2.945,6.5))
    P=np.array([(px1-.02,3.05,5.14),(px1-.02,3.05,7.80),(px1-.02,3.60,5.14)]);m.add('ext',P,np.array([[0,2,1]]),np.zeros((3,2)),N=np.array([[1.,0,0]]*3))
    # garden: steps down from the terrace and a low wall
    for a,b in((-6.5,-1.0),(1.0,6.5)):bx(g(8,'brickt'),'brickt',b-a,.42,.20,((a+b)/2,.21,-10.48),r=.01,seg=.5);B(b-a+.05,.06,.27,((a+b)/2,.45,-10.48))
    for x in(-6.48,6.48):bx(g(8,'brickt'),'brickt',.20,.42,5.3,(x,.21,-7.85),r=.01,seg=.5);B(.27,.06,5.35,(x,.45,-7.85))
    for x in(-1.0,1.0):bx(g(8,'brickt'),'brickt',.36,.80,.36,(x,.40,-10.48),r=.01,seg=.5);B(.44,.06,.44,(x,.83,-10.48));P,F_,U_=K.lathe([(0,0),(.09,0),(.10,.03),(.05,.06),(.12,.13),(.15,.21),(.12,.29),(.05,.33),(0,.335)],18);m.add('ext',P+[x,.86,-10.48],F_,U_)
    for i in range(3):y=-.1875*(i+1);step_(lambda *a:bx(g(8,'brickt'),'brickt',*a),-.93,.93,-10.75-.3*i,.31,y-.02,-.1875*(i+2)-(.0 if i<2 else .02),-.77);B(1.96,.05,.35,(0,y,-10.62-.15-.3*i))
    for x in(-1.09,1.09):bx(g(8,'brickt'),'brickt',.22,.62,1.02,(x,-.44,-11.07));B(.28,.05,1.08,(x,-.11,-11.07))
    T=.06;bx(g(8,'brickt'),'brickt',13.20,.76,.24,(0,-.38-T,-10.48));[bx(g(8,'brickt'),'brickt',.23,.75,5.30,(x,-.38-T,-7.82)) for x in(-6.48,6.48)];B(13.26,.05,.30,(0,-.055,-10.48));[B(.30,.05,5.31,(x,-.055,-7.82)) for x in(-6.48,6.48)]
    # chimneys
    for x,z,h in((-4.2,-1.2,12.3),(5.0,-1.0,12.3)):bx(g(7,'brickt'),'brickt',.85,h-8.2,.6,(x,(h+8.2)/2,z),r=.01,seg=.6);bx(g(7,'brickt'),'brickt',1.0,.14,.75,(x,h-.35,z),r=.01,seg=.6);bx(g(7,'brickt'),'brickt',1.0,.12,.75,(x,h,z),r=.01,seg=.6)
