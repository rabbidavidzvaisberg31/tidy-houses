"""A Swiss mountain chalet of the 1880s: a whitewashed stone ground floor, dark timber above, a wide low roof turned gable to the front, and a long carved balcony full of flowers. Our own design in the manner of the region."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from lodge import log
PIN=(.55,.40,.25);STO=(.52,.50,.46);TIL=(.62,.60,.56);G=0;EXT=16;WOOD='pine';U=2.78;H1,H2=2.42,2.44;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-5.4,5.4,-4.6,4.6;HL,HR=-.9,1.3
PLAN=dict(H=H1,tx=.08,u0=.73,hdri='je_gray_park',style='chalet',rail='pine',ground=1,gy=GY,lot=[0,-.3,8.6,9.4],path=[.2,0,8.4],foot=[0,-.4,6.6,7.0],rooms=[
 R('hall','Hall',HL,HR,C,D,PIN,0),R('stube','Sitting room',A,-1.02,-.2,D,PIN,.6),R('kitchen','Kitchen',A,-1.02,C,-.32,STO,.6),R('boots','Boot and ski room',1.42,B_,2.2,D,STO,-.6),R('bath','Bathroom',1.42,B_,-.3,2.08,TIL,-.5),R('mech','Furnace and laundry room',1.42,B_,C,-.42,STO,-.5),
 R('landing','Upstairs hall',HL,HR,C,D,PIN,0,U,H2),R('main','Main bedroom',A,-1.02,.6,D,PIN,.6,U,H2),R('closet','Wardrobe room',A,-3.3,-.98,.48,PIN,.5,U,H2),R('bathu','Upstairs bathroom',-3.18,-1.02,-.98,.48,TIL,.4,U,H2),R('two','Second bedroom',A,-1.02,C,-1.1,PIN,.6,U,H2),
 R('three','Third bedroom',1.42,B_,1.0,D,PIN,-.6,U,H2),R('linen','Linen closet',1.42,B_,-.6,.88,PIN,-.5,U,H2),R('bunk','Bunk room',1.42,B_,C,-.72,PIN,-.6,U,H2),
 R('stoop','Front step',-1.1,1.5,4.74,6.0,STO,.1,G,2.5),R('balc','Long balcony',A-.14,B_+.14,4.74,5.96,PIN,.1,U,H2),R('terrace','Back terrace',-5.4,-1.0,-7.6,-4.74,STO,pi-.3,G,2.5)],
 win=[(1,2,-4.5,-3.7,.85,2.0,2),(1,2,-2.8,-2.0,.85,2.0,2),(1,1,.5,1.3,.85,2.0,2),(1,1,2.5,3.3,.85,2.0,2),(2,1,-3.4,-2.5,1.08,2.0,2),(2,1,-1.9,-1.1,1.08,2.0,2),(2,0,-2.0,-1.3,1.08,2.0,1),(3,2,2.4,3.4,.95,2.0,2),(3,3,3.0,3.9,.95,2.0,2),(4,3,.5,1.3,1.2,2.0,1),(5,3,-3.2,-2.4,1.2,2.0,1),(5,0,3.0,3.9,1.2,2.0,1),
  (0,0,-.45,.35,.9,2.0,2),(6,0,-.2,.6,.8,2.0,2),(7,1,1.6,2.5,.75,2.0,2),(7,2,-5.0,-4.2,.75,2.0,2),(7,2,-2.1,-1.35,.75,2.0,2),(8,1,-.6,.1,1.15,2.0,1),(10,1,-3.3,-2.4,.75,2.0,2),(10,0,-3.7,-2.7,.75,2.0,2),(11,3,2.3,3.2,.75,2.0,2),(11,2,1.7,2.45,.75,2.0,2),(11,2,4.2,5.0,.75,2.0,2),(13,3,-3.1,-2.2,.75,2.0,2),(13,0,2.9,3.9,.75,2.0,2)],
 doors=[(0,1,1.7,2.55,2.05),(1,2,-4.6,-3.5,2.1),(0,2,-4.35,-3.5,2.05),(0,3,3.1,3.95,2.05),(0,4,.4,1.2,2.05),(0,5,-4.4,-3.55,2.05),(0,14,-.25,.65,2.08),(2,16,-5.05,-4.1,2.05),
  (6,7,3.0,3.8,2.05),(7,8,-4.9,-4.1,2.05),(6,9,-.7,.1,2.05),(6,10,-4.3,-3.5,2.05),(6,11,3.0,3.8,2.05),(11,12,2.95,3.75,2.05),(6,13,-4.3,-3.5,2.05),(6,15,-.25,.65,2.08),(7,15,-3.5,-2.65,2.05),(11,15,2.85,3.7,2.05)],
 out={14:(5,),15:(5,),16:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=.32,x1=HR,z0=-2.9,z1=1.0,ax=1,s=-1,n=15,well=[.32,HR,-2.9,.65],rail=1)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Stone cellar',-5.4,1.3,-4.6,1.6,Bs.ST,.5,'plain'),('mech','Furnace room',1.42,5.4,-4.6,-.42,Bs.CO,-.5,'plain')],[(0,1,-4.4,-3.55,2.05)],Bs.below(0,.32,1.3,-2.9,rail=1,under=1),('mech','stor','Laundry and pantry'))
X=5.54;ZB,ZF=-4.74,4.74;EV=U+H2+.10;SL=.36;OV=1.15;OF=1.75;RY=EV+X*SL;TY=U-.16   # where the stone stops and the timber begins
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZF,-X),(2,-X,X,ZF),(3,ZB,ZF,X)):W(w,3,a,b,GY,TY,at);W(w,0,a,b,TY,EV,at)
    s.gable_z(-X,X,ZB,ZF,EV,SL,OV,OF)
    W(2,3,-1.1,1.5,GY,-.03,6.0);W(1,3,ZF,6.0,GY,-.03,-1.1);W(3,3,ZF,6.0,GY,-.03,1.5)
    W(0,3,A,-1.0,GY,-.03,-7.6);W(1,3,-7.6,ZB,GY,-.03,A);W(3,3,-7.6,ZB,GY,-.03,-1.0)
    # the chimney, whitewashed, with a small roof of its own
    for w,a,b,at in((0,-2.62,-1.78,-2.12),(2,-2.62,-1.78,-1.28),(1,-2.12,-1.28,-2.62),(3,-2.12,-1.28,-1.78)):W(w,3,a,b,RY-1.6,RY+.95,at)
def plank(m,mat,c,h,prof,d,al=True,ry=0):   # an upright board sawn to a shape: prof = (height from 0 to 1, half width)
    x,y,z=c;P=[];F=[];N=[];k=len(prof);q=np.array(prof,float)
    for s in(1,-1):
        b=len(P)
        for v,w in q:P+=[[-w,y+v*h,s*d/2],[w,y+v*h,s*d/2]];N+=[[0,0,s]]*2
        for i in range(k-1):a=b+2*i;f=[[a,a+1,a+3],[a,a+3,a+2]];F+=f if s>0 else [e[::-1] for e in f]
    for s in(1,-1):
        for i in range(k-1):
            (v0,w0),(v1,w1)=q[i],q[i+1];b=len(P);n=np.array([(v1-v0)*h,-(w1-w0),0]);n=n/np.linalg.norm(n)*np.array([s,1,1]);P+=[[s*w0,y+v0*h,d/2],[s*w0,y+v0*h,-d/2],[s*w1,y+v1*h,-d/2],[s*w1,y+v1*h,d/2]];N+=[n]*4;f=[[b,b+1,b+2],[b,b+2,b+3]];F+=f if s>0 else [e[::-1] for e in f]
    P,N,F=np.array(P,float),np.array(N,float),np.array(F);r=np.array([[np.cos(ry),0,np.sin(ry)],[0,1,0],[-np.sin(ry),0,np.cos(ry)]]);U_=P[:,:2].copy();m.add(mat,P@r.T+np.array([x,0,z]),F,U_,N=N@r.T)
BAL=[(0,.085),(.10,.085),(.16,.045),(.24,.045),(.32,.088),(.42,.070),(.50,.036),(.58,.070),(.68,.088),(.76,.045),(.84,.045),(.90,.085),(1,.085)]
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;C_=g(EXT,'pine');S_=g(EXT,'trenc')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;up=lo>TY;t.sash(glass,w,a,b,lo,hi,at)
        bar(w,c,m,at,-.066,.045,H,.036);bar(w,c,lo+H*.64,at,-.066,W,.030,.032)
        for q in(a-.055,b+.055):bar(w,q,m,at,.022,.11,H+.02,.05,'pine' if up else 'white')
        bar(w,c,hi+.07,at,.035,W+.30,.14,.075,'pine' if up else 'white');bar(w,c,lo-.05,at,.055,W+.26,.07,.13,'pine' if up else 'white')
        if up:bar(w,c,hi+.16,at,.06,W+.38,.035,.13,'pine')
        if W>.72:   # painted shutters with a lighter diamond in each
            for q in(-1,1):
                ws=min(.40,W/2);u=c+q*(W/2+.12+ws/2);cl=(w in(0,2));bar(w,u,m,at,.045,ws,H+.02,.035,'trenc')
                for v in(-.30,.30):bar(w,u,m+v*H,at,.070,ws-.05,.07,.018,'trenc')
                bar(w,u,m,at,.066,.105,.105,.012,'white',**(dict(rz=pi/4) if cl else {}))
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;mt='pine' if lo>1 else 'white'
        for q in(a-.065,b+.065):bar(w,q,(lo+hi)/2,at,.03,.13,hi-lo,.06,mt)
        bar(w,c,hi+.08,at,.04,b-a+.38,.16,.08,mt);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'stonef' if lo<1 else 'pine')
    # beams where the timber sits on the stone, and between: ends of the cross walls show as short blocks
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZF,-X),(2,-X,X,ZF),(3,ZB,ZF,X)):bar(w,(a+b)/2,TY+.10,at,.035,b-a+.14,.22,.09,'pine');bar(w,(a+b)/2,EV-.12,at,.03,b-a+.12,.20,.07,'pine')
    for x in(-X,X):
        for z,f in((ZB,-1),(ZF,1)):
            for i in range(int((EV-TY)/.23)):   # squared timbers cross at the corners
                y=TY+.12+.23*i;e=1 if x>0 else -1
                if i%2:B(.30,.19,.13,(x+e*.13,y,z-f*.05),'pine')
                else:B(.13,.19,.30,(x-e*.05,y,z+f*.13),'pine')
    for x in(-.96,1.36):   # the inner walls show on the front in the same way
        for i in range(int((EV-TY)/.23)):
            if i%2==0:B(.14,.19,.24,(x,TY+.12+.23*i,ZF+.08),'pine')
    # the long balcony: beams under it, posts, a rail of sawn boards, flower boxes on it
    y0=U;zf=5.96
    for x in np.linspace(-X+.1,X-.1,9):log(C_,'pine',(x,y0-.15,ZF-.1),(x,y0-.15,zf+.10),.075,8)
    B(2*X+.2,.10,zf-ZF+.10,(0,y0-.075,(ZF+zf)/2),'pine');B(2*X+.24,.18,.06,(0,y0-.09,zf+.06),'pine')
    for x in(-X+.07,-1.75,1.75,X-.07):
        B(.13,EV-y0+.10,.13,(x,(y0+EV)/2+.0,zf-.05),'pine')
        for q in(-1,1):
            if abs(x+q*.35)<X:B(.075,.62,.075,(x+q*.24,EV-.24,zf-.05),'pine',rz=-q*.80)
    B(2*X+.1,.17,.15,(0,EV+.04,zf-.05),'pine')
    def rail_(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);c=(p+q)/2;ry=0 if abs(p[1]-q[1])<.01 else pi/2;B(L,.055,.12,(c[0],y0+1.02,c[1]),'pine',ry=ry);B(L,.07,.05,(c[0],y0+.12,c[1]),'pine',ry=ry);B(L,.07,.05,(c[0],y0+.90,c[1]),'pine',ry=ry);n=max(2,round(L/.185))
        for i in range(n):u=p+(q-p)*(i+.5)/n;plank(C_,'pine',(u[0],y0+.09,u[1]),.87,BAL,.024,ry=ry)
    rail_((-X+.07,zf-.05),(X-.07,zf-.05));rail_((-X+.05,ZF+.05),(-X+.05,zf-.05));rail_((X-.05,ZF+.05),(X-.05,zf-.05))
    for x0,x1 in((-5.2,-1.95),(-1.5,1.5),(1.95,5.2)):   # window boxes hang on the rail, full of red and white flowers
        L=x1-x0;c=(x0+x1)/2;B(L,.19,.21,(c,y0+.90,zf+.115),'pine');B(L-.05,.02,.16,(c,y0+.985,zf+.115),'soil')
    # under the wide roof: long beams with stepped ends, struts, sawn boards along the gable
    for z,e in((ZF+OF,1),(ZB-OF,-1)):
        for x in(-X+.08,-X/2,0,X/2,X-.08):
            yb=RY-abs(x)*SL-.20
            for j,(l,h) in enumerate(((OF-.10,.20),(OF-.55,.18),(OF-.95,.16))):B(.19,h,l+.1,(x,yb-.02-.18*j,(ZF if e>0 else ZB)+e*l/2),'pine')
        t.rake(0,X+OV,RY,SL,z-e*.03,.24,.05,gl=None)
        a=np.arctan(SL)
        for q in(1,-1):   # a scalloped edge under the boards
            l=(X+OV)*np.hypot(1,SL);n=round(l/.16)
            for i in range(n):u=(i+.5)/n*(X+OV);B(.105,.12,.024,(q*u,RY-u*SL-.27,z-e*.03),'white',rz=-q*a);
    for x in(-1,1):   # rafter ends along the eaves
        for z in np.arange(ZB-OF+.3,ZF+OF,.72):B(OV-.05,.13,.10,(x*(X+OV/2),EV-OV/2*SL-.10,z),'pine',rz=-x*np.arctan(SL))
        B(.05,.16,ZF-ZB+2*OF,(x*(X+OV-.02),EV-OV*SL-.03,0),'pine');t.lathe([(0,0),(.045,0),(.045,EV-OV*SL-GY-.30),(0,EV-OV*SL-GY-.30)],(x*(X+.09),GY,ZB-.10),10,'tin') if 0 else None
    for y in np.arange(0,1.0,.24):   # boards in the gables, wider ones marked by battens
        pass
    for e,z in((1,ZF),(-1,ZB)):
        for x in np.arange(-X+.35,X,.46):h=RY-abs(x)*SL-EV-.06;h>.12 and B(.05,h,.03,(x,EV+h/2,z+e*.012),'pine')
    # big stones hold the shingles down in the old way
    for q in(-1,1):
        for r_ in(1.7,3.5,5.4):
            x=q*r_;y=RY-r_*SL;B(.075,.075,ZF-ZB+2*OF-.4,(x+q*.18,y-.0,0),'pine')
            for i,z in enumerate(np.arange(ZB-OF+.6,ZF+OF-.4,1.35)):s_=.13+.035*((i*5+int(r_*2))%3);t.lathe([(0,-s_*.4),(s_*.7,-s_*.35),(s_,0),(s_*.75,s_*.42),(0,s_*.55)],(x,y+.10,z+.13*((i*3)%4)),9,'stonef')
    B(2*.55,.06,1.10,(-2.2,RY+1.16,-1.70),'black');[B(.10,.24,.10,(-2.2+a_*.32,RY+1.04,-1.70+b_*.32),'white') for a_ in(-1,1) for b_ in(-1,1)]
    # steps, the bench wall's stone edge, lanterns by the doors
    t.steps(-.6,1.0,6.0,1,2,'stonef');t.steps(-3.9,-2.5,-7.6,-1,2,'stonef');B(2.66,.06,1.30,(.2,-.03,5.38),'stonef') if 0 else None
    for w,c,at,y in((2,-.62,ZF,1.75),(2,1.02,ZF,1.75),(0,-3.72,ZB,1.75),(2,.98,ZF,U+1.75)):p=t.pt(w,c,y,at,.11);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],y+.12,p[2]),'black');B(.03,.03,.11,t.pt(w,c,y+.16,at,.05),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wood=n in('hall','stube','landing','main','two','three','bunk')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'pine');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.11,.02,(x+p)/2,.055,.01)
                x=k
            if wood:vic.bx(m,'pine',hi-lo,.07,.045,pt((lo+hi)/2,h-.045,.022),ry=ry)
        if wood or n=='kitchen':   # beams, and boards between them, carry the floor above
            m=g((r,4),'pine');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(2,round(L/.95))
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;vic.bx(m,'pine',*((.13,.13,Zr) if al else (Xr,.13,.13)),((u,y+h-.065,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.065,u)))
REG=dict(n='Swiss chalet',model='Swiss chalet',style='Alpine',look=5,after='lodge',heat='rad()',tp="[('bt_wood',None)]",ent=['hall',.2,3.6,0],
 note='In the Alps the snow lay deep on the roof all winter and kept the house warm, so roofs were built low and wide to hold it. The stones on top held the wooden shingles down in the wind.',
 hs=dict(sky='sky2',yr=1880,sz='Large',d='A farmhouse of dark timber on a whitewashed stone floor, under a wide low roof with stones on it. Inside: a green tiled stove with a warm bench, a corner table for fondue, a boot room full of skis, and a balcony of sawn boards with flowers all along it.'),
 lot="""n='Swiss chalet',D=18.4,gy=.45,dx=9.4,px=.2,front=(.2,6.75),drive=(-1.6,1.4),ground='lawn',yard='chalet',lab=9.4,letter='mred',
  body=[(-5.7,5.7,-4.9,4.9)],flat=[(-1.1,1.5,4.7,6.0),(-5.4,-1.0,-7.6,-4.7)],step=[(-.6,1.0,5.95,6.65,-.02,-.45),(-3.9,-2.5,-8.25,-7.55,-.45,-.02)],low=[],
  path=[(.2,6.8),(.2,5.5)],back=[(-3.2,-9.0),(-3.2,-7.6),(-3.2,-6.2)],wstep=[(-.75,1.15,5.95,6.8),(-4.05,-2.35,-8.4,-7.5)],edge=[(-5.7,5.7,-4.9,4.9),(-1.2,1.6,4.7,6.1),(-5.5,-.9,-7.7,-4.7)],
  lamps=[(-.62,5.0,1.75,.6),(1.02,5.0,1.75,.6),(-3.72,-5.0,1.75,.5)],park=[('car_pickup',9.4,.6,'#7a2f28',pi*0,.0)]""",
 yard="('binga',6.35,-3.6,P/2),('binre',6.35,-2.8,P/2),('binco',6.35,-2.0,P/2),('gmetr',5.95,-.6,P/2),('acout',2.6,-5.3,P),('firwd',-6.15,-2.6,-P/2),('firwd',-6.15,-1.2,-P/2),('lo_bnc',3.3,5.35,0),('fbox2',-3.3,5.2,0),('picnic',-7.4,-10.6,.3),('swing',3.8,-10.6,.2),('ch_ket',-5.2,-9.6,.4),('bfeed',7.6,-6.4,0)")
