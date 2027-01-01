"""A palace round a long pool, in the spirit of the palaces of Granada in the 1300s: plain red walls outside; inside an entry that turns twice, a marble court with a pool and myrtle hedges, porticoes with slender columns and pierced plaster at both ends, a tall hall under a ceiling of wooden stars, a lookout room over the garden and a bath lit by little stars of colored glass. Our own design; its ornament is geometry only."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2,floor
from ext import *
from arches import fill,sheet
from tashk import pbox
from persi import star8
import andal as AN
G,U=0,4.1;H1,HU,H2,HH_,HM=3.8,2.45,3.0,7.6,4.4;GY=-.45;E=.30   # E: how much thicker than drawn the walls to the outside are
WOOD='oak#5a3922';MB='limest#f6efe2';CV='limest#fbf4e2';GO='gloss#c9973a';TC='terra';IR='black'
MAR=(.80,.77,.70);TER=(.56,.36,.26);OAK_=(.38,.25,.16);STO=(.70,.66,.58)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-13.1,13.1;W0,W1=-5.64,5.64;ZF_,ZB_=13.0,-13.2;CX=5.5
ROOMS=[R('zag','Entry room',2.9,7.4,10.12,ZF_,MAR,pi),R('bend','Winding passage',-1.4,7.4,8.4,10.0,MAR,pi/2),R('bathg','Guest bathroom',-1.4,2.78,10.12,ZF_,MAR,0),R('din','Dining room',-5.9,-1.52,8.4,ZF_,TER,0),R('kit','Kitchen',A,-6.02,8.4,ZF_,TER,.4),
 R('stair','Stair hall',W1,B_,5.0,8.28,MAR,-pi/2),R('gues','Garden bedroom',7.52,B_,8.4,ZF_,OAK_,0),R('laun','Laundry and pantry',A,W0,4.72,8.28,TER,pi/2),R('mech','Furnace and pumps for the baths',A,W0,2.12,4.6,TER,pi/2),
 R('bathm','Star bath',A,W0,-3.28,2.0,MAR,pi/2),R('dress','Dressing room',A,W0,-6.22,-3.4,OAK_,pi/2),R('mus','Music room',W1,B_,.62,4.88,OAK_,-pi/2),R('lib','Library',W1,B_,-6.22,.5,OAK_,-pi/2),
 R('main','Main bedroom',A,-4.02,ZB_,-6.34,OAK_,0),R('hall','Hall of stars',-3.9,3.9,ZB_,-6.34,MAR,0,G,HH_),R('sal','Living room',4.02,B_,ZB_,-6.34,MAR,0),R('mir','Lookout room',-1.9,1.9,-16.4,-13.32,MAR,0,G,HM),
 R('hallu','Upstairs hall',W1,B_,5.0,8.28,OAK_,pi/2,U,HU),R('four','Corner bedroom',6.0,B_,8.4,ZF_,OAK_,pi,U,H2),R('two','Second bedroom',1.0,5.88,8.4,ZF_,OAK_,pi,U,H2),R('bathu','Upstairs bathroom',-1.9,.88,8.4,ZF_,MAR,pi,U,H2),R('three','Third bedroom',-7.0,-2.02,8.4,ZF_,OAK_,pi,U,H2),R('sew','Workroom',A,-7.12,8.4,ZF_,OAK_,pi,U,H2),
 R('front','Doorstep',2.9,5.7,ZF_+.14,14.3,STO,0,G,3.0),R('court','Court of the long pool',-CX,CX,-3.6,5.76,MAR,0,G,3.3),R('ps','South portico',-CX,CX,5.9,8.26,MAR,0,G,H1),R('pn','North portico',-CX,CX,-6.2,-3.74,MAR,0,G,3.45),R('gal','Upper loggia',-CX,CX,5.9,8.26,TER,0,U,2.5),R('azw','Roof terrace',A,-5.64,2.12,8.26,TER,0,U,3.0),R('gar','Garden terrace',B_+.14,15.7,-12.4,-7.4,STO,-pi/2,G,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
BAY=(-5.43,-3.42,-1.38,1.38,3.42,5.43)
DOORS=[D_('zag','front',3.7,4.9,2.6),D_('zag','bend',6.0,7.0,2.45),D_('bend','ps',-.6,.6,2.6),D_('bend','bathg',1.3,2.15,2.1),D_('gues','stair',8.4,9.3,2.2),D_('kit','din',10.2,11.2,2.3),D_('din','ps',-4.2,-3.2,2.4),D_('kit','laun',-9.6,-8.7,2.2),D_('laun','ps',6.6,7.5,2.2),D_('mech','court',2.9,3.75,2.1),
 D_('dress','pn',-5.65,-4.75,2.3),D_('dress','main',-9.6,-8.7,2.3),D_('dress','bathm',-7.7,-6.85,2.1),D_('lib','pn',-5.65,-4.75,2.3),D_('lib','court',-2.5,-1.4,2.5),D_('lib','mus',8.6,9.9,2.6),D_('lib','sal',8.6,9.6,2.4),D_('mus','court',1.3,2.3,2.4),D_('stair','ps',6.6,7.6,2.4),
 D_('main','pn',-5.2,-4.3,2.4),D_('sal','pn',4.3,5.2,2.4),D_('hall','pn',-1.35,1.35,3.05),D_('hall','main',-8.9,-7.9,2.4),D_('hall','sal',-10.7,-9.0,2.9),D_('hall','mir',-1.0,1.0,3.0),D_('sal','gar',-10.7,-9.3,2.6),
 D_('hallu','gal',6.9,7.8,2.15),D_('hallu','four',8.4,9.3,2.15),D_('two','gal',2.7,3.6,2.15),D_('bathu','gal',-.9,-.05,2.1),D_('three','gal',-4.6,-3.7,2.15),D_('three','sew',10.2,11.1,2.15),D_('sew','azw',-10.5,-9.6,2.2)]
WIN=[W_('kit',2,-11.3,1.1,.95,2.5),W_('kit',2,-8.2,1.1,.95,2.5),W_('kit',1,11.6,1.0,.95,2.5),W_('din',2,-3.7,1.2,.85,2.5),W_('bathg',2,.7,.5,1.6,2.4),W_('gues',2,9.0,1.1,.85,2.5),W_('gues',2,11.6,1.1,.85,2.5),W_('gues',3,10.7,1.1,.85,2.5),
 W_('laun',1,6.5,.8,1.4,2.4),W_('mech',1,3.4,.5,2.2,2.8),W_('bathm',1,-.6,.6,2.5,3.1),W_('dress',1,-4.8,.7,1.4,2.5),W_('main',1,-8.3,1.1,.8,2.6),W_('main',1,-11.3,1.1,.8,2.6),W_('main',0,-10.6,1.2,.8,2.6),W_('main',0,-6.6,1.2,.8,2.6),
 W_('sal',0,6.4,1.2,.8,2.6),W_('sal',0,10.8,1.2,.8,2.6),W_('sal',3,-7.6,1.0,.8,2.6),W_('sal',3,-12.1,1.0,.8,2.6),W_('lib',3,-5.1,.8,.9,2.6),W_('lib',3,-2.9,.8,.9,2.6),W_('lib',3,-.7,.8,.9,2.6),W_('lib',1,-.4,.8,.8,2.4),W_('mus',1,3.5,1.1,.8,2.4),W_('mus',3,1.7,1.0,.85,2.5),W_('mus',3,3.7,1.0,.85,2.5),
 W_('stair',3,7.4,.9,.9,2.5),W_('hallu',3,7.4,.9,.95,2.1),W_('hall',0,-2.95,.8,.7,2.6),W_('hall',0,2.95,.8,.7,2.6),*[W_('hall',w,c,.8,5.65,6.85) for w in(0,2) for c in(-2.3,0,2.3)],*[W_('hall',w,c,.8,5.65,6.85) for w in(1,3) for c in(-8.0,-9.77,-11.54)],
 *[W_('mir',0,c,.86,.55,2.75) for c in(-1.12,0,1.12)],*[W_('mir',w,c,.86,.55,2.75) for w in(1,3) for c in(-15.5,-14.36)],
 W_('four',2,7.8,1.1,.95,2.3),W_('four',2,10.8,1.1,.95,2.3),W_('four',3,10.7,1.1,.95,2.3),W_('two',2,2.2,1.1,.95,2.3),W_('two',2,4.8,1.1,.95,2.3),W_('bathu',2,-.5,.5,1.4,2.2),W_('three',2,-5.6,1.1,.95,2.3),W_('three',2,-3.4,1.1,.95,2.3),W_('sew',2,-11.3,1.1,.95,2.3),W_('sew',2,-8.8,1.1,.95,2.3),W_('sew',1,10.7,1.1,.95,2.3)]
STARS=[(x,z) for z in(-2.15,-.64,.87) for x in(-12.0,-10.2,-8.55,-6.75)]+[(-9.37,-1.40),(-9.37,.12)];SR=.21   # the stars in the bath's ceiling
F0,F1,FZ=6.70,11.98,6.10   # the flight
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='nasr',rail='white#f4ecdc',midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[0,0,10],foot=[0,0,13.4,13.6],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('court',k,p+.02,q-.02,3.0) for k in('ps','pn') for p,q in zip(BAY,BAY[1:])]+[D_('azw','gal',6.0,8.2,2.6)],archd={(IX['zag'],IX['bend']):'limest#f6efe2',(IX['hall'],IX['pn']):'limest#f6efe2',(IX['hall'],IX['mir']):'limest#f6efe2',(IX['hall'],IX['sal']):'limest#f6efe2',(IX['lib'],IX['mus']):'limest#f6efe2'},bare=[],sky=[(IX['bathm'],x-SR,x+SR,z-SR,z+SR) for x,z in STARS],
 stairs=[dict(a=IX['stair'],b=IX['hallu'],x0=F0,x1=F1,z0=5.0,z1=FZ,ax=0,s=1,n=22,well=[F0+.35,F1,5.0,FZ],mt='limest',rail=1,frame='white#f4ecdc')])
X=B_+.14+E;XC=5.5;ZF,ZB,ZM=ZF_+.14+E,ZB_-.14-E,-16.4-.14-E;XM=1.9+.14+E;TW=4.04;ZH=-6.2;Z8=8.26   # outer faces
WT,UT,TT,MT=3.92,7.22,7.86,4.62;PT=U+1.06;SH=lambda z:7.10-.13*(Z8+.04-z);SN=lambda z:3.86+.16*(-3.45-z)   # tops of walls; the lean-to roofs over the loggia and the north portico
BLU,YEL,GRN,CRM,TUR,BLK=(.20,.34,.62),(.90,.70,.34),(.26,.54,.42),(.97,.95,.89),(.30,.62,.62),(.22,.20,.22)
def dado(sm,W,L,al,at,s,a,b,cuts,y0,h=1.22):   # tiles on the lower wall: rows of small stars in changing colors, a blue band above them and a stepped edge
    S_=sorted((p-.16,q+.16) for p,q in cuts);u=a;o=[];P=[];F=[];N=[];C=[];nn=(0,0,s) if al else (s,0,0);cr=1 if (s>0)==al else -1   # which way round the corners go so that the front is seen
    for p,q in S_+[(b,b)]:
        if min(p,b)-u>.12:o.append((u,min(p,b)))
        u=max(u,q)
    def poly(q,d,c,I):
        k=len(P);P.extend([(x,y,at+s*d) if al else (at+s*d,y,x) for x,y in q]);N.extend([nn]*len(q));C.extend([c]*len(q));F.extend([[k+i[0],k+i[1],k+i[2]] if cr>0 else [k+i[0],k+i[2],k+i[1]] for i in I])
    R=lambda x0,x1,z0,z1,d,c:poly([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],d,c,[(0,1,2),(0,2,3)])
    st=[(cos(i*pi/8),sin(i*pi/8)) for i in range(16)]
    for p,q in o:
        l=q-p;top=h-.10;R(p,q,y0,y0+top,.004,CRM);R(p,q,y0+top-.09,y0+top-.005,.008,BLU);R(p,q,y0+top-.120,y0+top-.095,.008,YEL);R(p,q,y0,y0+.09,.008,BLK);R(p,q,y0+.095,y0+.120,.008,YEL)
        n=max(1,round(l/.16));w=l/n
        for i in range(n):c=p+w*(i+.5);R(c-w*.36,c+w*.36,y0+top,y0+top+.034,.006,BLU);R(c-w*.20,c+w*.20,y0+top+.034,y0+top+.068,.006,BLU);R(c-w*.07,c+w*.07,y0+top+.068,y0+top+.098,.006,BLU)
        H_=top-.26;m=max(1,round(H_/.29));n=max(1,round(l/(H_/m)));w=l/n;g=H_/m;r=min(w,g)*.47
        for i in range(n):
            for j in range(m):
                c=p+w*(i+.5);y=y0+.13+g*(j+.5);co=(BLU,GRN,YEL,BLK)[(i+2*j)%4];poly([(c+r*(1 if k%2==0 else .66)*x,y+r*(1 if k%2==0 else .66)*z) for k,(x,z) in enumerate(st)]+[(c+r*.46*x,y+r*.46*z) for x,z in st],.008,co,[t for k in range(16) for t in((k,(k+1)%16,16+k),((k+1)%16,16+(k+1)%16,16+k))])
                c2=(YEL,BLK,BLU,GRN)[(i+2*j)%4];e=r*.24;poly([(c-e,y),(c,y-e),(c+e,y),(c,y+e)],.008,c2,[(0,1,2),(0,2,3)])
                if i and j:e=min(w,g)*.13;x_,y_=p+w*i,y0+.13+g*j;poly([(x_-e,y_),(x_,y_-e),(x_+e,y_),(x_,y_+e)],.008,TUR,[(0,1,2),(0,2,3)])
    if P:sm.add('stain',np.array(P,float),np.array(F),np.zeros((len(P),2)),np.array(C,float),np.array(N,float))
def lob(a,b,top,n=13,d=.035,foot=None):   # a round arch with a scalloped edge
    c=(a+b)/2;r=(b-a)/2;yc=top-r if foot is None else foot;r_=r if foot is None else top-foot
    def f(u):
        t=min(1,abs(u-c)/r);th=np.arccos(t);return yc+r_*sin(th)-d*(1-abs(sin(th*n/2+(pi/2)*(n%2==0))))*(sin(th)**.5 if th>0 else 0)
    return f
def sebka(m,mat,al,at,s,a,b,y0,y1,p=.34,d=.026,w=.034,C=(1,1,1)):   # carved plaster: a net of slender curves, each mesh a pointed oval with a small bud in it
    nx=max(1,round((b-a)/p));px=(b-a)/nx;ny=max(1,round((y1-y0)/(px*1.25)));py=(y1-y0)/ny;P=[];F=[];N=[]
    pt=(lambda u,y,q:(u,y,at+s*q)) if al else (lambda u,y,q:(at+s*q,y,u));vn=(lambda u,y,q:(u,y,s*q)) if al else (lambda u,y,q:(s*q,y,u))
    def quad(p4,nn):
        k=len(P);P.extend(p4);N.extend([nn]*4);v=np.cross(np.array(p4[1])-p4[0],np.array(p4[2])-p4[0]);F.extend([[k,k+1,k+2],[k,k+2,k+3]] if v@np.array(nn)>0 else [[k,k+2,k+1],[k,k+3,k+2]])
    T_=np.linspace(0,1,4)
    for i in range(nx):
        for j in range(ny):
            for sx in(-1,1):
                for h in(0,1):   # from the foot of the mesh out to its side, and back to its head
                    q=[(a+px*(i+.5+sx*.5*(.5-.5*cos(pi*t) if h==0 else .5+.5*cos(pi*t))),y0+py*(j+(h+t)/2)) for t in T_]
                    for (u0,v0),(u1,v1) in zip(q,q[1:]):
                        L=sqrt((u1-u0)**2+(v1-v0)**2);nu,nv=-(v1-v0)/L*w/2,(u1-u0)/L*w/2;c=[(u0+nu,v0+nv),(u1+nu,v1+nv),(u1-nu,v1-nv),(u0-nu,v0-nv)]
                        quad([pt(x,y,d) for x,y in c],vn(0,0,1));e=.5
                        for (x0,y0_),(x1,y1_),g in((c[0],c[1],1),(c[3],c[2],-1)):quad([pt(x0,y0_,d),pt(x1,y1_,d),pt(x1+g*nu*e,y1_+g*nv*e,0),pt(x0+g*nu*e,y0_+g*nv*e,0)],vn(g*nu*2/w*.8,g*nv*2/w*.8,.6))
            c=(a+px*(i+.5),y0+py*(j+.5));r=px*.17;o=[(c[0]+r*cos(k*pi/2),c[1]+1.35*r*sin(k*pi/2)) for k in range(4)]
            for k in range(4):
                p3=[pt(*c,d*.95),pt(*o[k],0),pt(*o[(k+1)%4],0)];k_=len(P);P.extend(p3);nn=vn(cos(k*pi/2+pi/4)*.6,sin(k*pi/2+pi/4)*.6,.8);N.extend([nn]*3);v=np.cross(np.array(p3[1])-p3[0],np.array(p3[2])-p3[0]);F.append([k_,k_+1,k_+2] if v@np.array(nn)>0 else [k_,k_+2,k_+1])
    N=np.array(N,float);m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),C,N/np.linalg.norm(N,axis=1,keepdims=True))
def muq(m,mat,al,at,s,a,b,y,tiers=3,w=.26,h=.20,d=.075,C=(1,1,1)):   # honeycomb work: rows of small hollow points, each standing out over the one below
    n=max(1,round((b-a)/w));w=(b-a)/n;P=[];F=[];N=[]
    pt=(lambda u,yy,q:(u,yy,at+s*q)) if al else (lambda u,yy,q:(at+s*q,yy,u))
    def tri(p,nn):
        k=len(P);P.extend(p);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0]);v=v/(np.linalg.norm(v)+1e-9);nn=np.array(pt(*nn))-np.array(pt(0,0,0));g=v@nn>0;F.append([k,k+1,k+2] if g else [k,k+2,k+1]);N.extend([v if g else -v]*3)
    for t in range(tiers):
        yt=y-h*(tiers-1-t);q0,q1=d*t,d*(t+1);sh=.5*((tiers-t)%2)
        for i in range(-1,n+1):
            u0,u1=a+w*(i+sh),a+w*(i+1+sh)
            if u1<=a+1e-6 or u0>=b-1e-6:continue
            c=min(max((u0+u1)/2,a),b);u0,u1=max(u0,a),min(u1,b);yb=yt-h
            tri([pt(u0,yt,q0),pt(c,yt,q1),pt(c,yb,q0)],(-.6,-.5,.7));tri([pt(u1,yt,q0),pt(c,yt,q1),pt(c,yb,q0)],(.6,-.5,.7))
            for e,x in((-1,u0),(1,u1)):tri([pt(x,yt,q0),pt(c,yb,q0),pt(x,yb,q0-.012)],(0,-.2,1))
        for i in range(n):   # the ledge the next row stands on
            u0,u1=a+w*i,a+w*(i+1);tri([pt(u0,yt,0),pt(u1,yt,0),pt(u1,yt,q1)],(0,1,0));tri([pt(u0,yt,0),pt(u1,yt,q1),pt(u0,yt,q1)],(0,1,0))
    m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),C,np.array(N,float))
def star_(cx,cz,r,k=.62):return [(cx+(r if i%2==0 else r*k)*cos(i*pi/8),cz+(r if i%2==0 else r*k)*sin(i*pi/8)) for i in range(16)]
OUTER=lambda w,at:(w==2 and at>ZF_) or (w==0 and (abs(at-(ZB_-.14))<.02 or at<-16)) or (w in(1,3) and abs(at)>B_) or (w in(1,3) and abs(abs(at)-2.04)<.02)
sg=lambda w:1 if w>1 else -1
sh_=lambda L:[(*q[:5],q[5]+sg(q[0])*E) for q in L if OUTER(q[0],q[5])]
def planes(PL,wins,doors):
    s=Shell(PL,list(wins)+sh_(wins),list(doors)+sh_(doors),EXT);W=s.wall;b=-.02
    def solid(w,a,c,y1,at):W(w,3,a,c,GY,.62,at);W(w,0,a,c,.62,y1,at)
    solid(2,-X,X,UT,ZF);solid(1,ZB,2.0,WT+.36,-X);solid(1,2.0,Z8,PT,-X);W(1,0,Z8,ZF,.62,UT,-X);W(1,3,Z8,ZF,GY,.62,-X)
    solid(3,ZB,4.86,WT,X);solid(3,Z8+.04,ZF,UT,X);W(3,3,4.86,Z8+.04,GY,.62,X);W(3,0,4.86,Z8+.04,.62,SH(4.86),X);W(3,0,4.86,Z8+.04,SH(4.86),SH(Z8+.04),X,[(3.44,SH(Z8+.04)-SH(4.86)),(0,SH(Z8+.04)-SH(4.86)),(3.44,0)])
    for a,c in((-X,-TW),(TW,X)):solid(0,a,c,WT,ZB)
    solid(0,-TW,-XM,TT,ZB);solid(0,XM,TW,TT,ZB);W(0,0,-XM,XM,HM+.02,TT,ZB);solid(0,-XM,XM,MT,ZM);solid(1,ZM,ZB,MT,-XM);solid(3,ZM,ZB,MT,XM)
    # the tower above the roofs
    W(2,1,-TW,TW,b,TT,ZH);W(1,0,ZB,ZH,3.6,TT,-TW);W(3,0,ZB,ZH,3.6,TT,TW)
    # the court: walls of ivory plaster
    W(2,1,-XC,-TW,b,WT,ZH);W(2,1,TW,XC,b,WT,ZH);W(3,1,ZH,2.0,b,WT+.36,-XC);W(3,1,2.0,Z8,b,U+.02,-XC);W(1,1,ZH,4.86,b,WT,XC);W(1,1,4.86,Z8,b,SH(4.86),XC);W(1,1,5.6,Z8,SH(5.6)-.2,SH(5.6),XC)
    W(0,1,-XC,XC,b,U-.02,Z8);W(0,1,-X,X,U-.10,UT,Z8);W(0,0,XC,X,3.6,SH(4.86)+.02,4.86)
    # parapets of the roof terrace and of the flat roof over the bath
    W(3,1,2.0,Z8,U,PT,-X+E);W(2,1,-X,-XC,U,PT,2.0);W(0,1,-X,-XC,3.7,PT,2.0-.20);W(3,1,ZH,1.8,3.7,WT+.36,-X+E);W(1,1,ZH,1.8,3.7,WT+.36,-XC-.22)
    # roofs
    s.hip(-X-.42,X+.42,Z8-.34,ZF+.42,UT-.03,.36)
    def lean(x0,x1,z0,z1,f):y0,y1=f(z0),f(z1);hi,lo=(z0,z1) if y0>y1 else (z1,z0);s.slope((x0,max(y0,y1),hi),(1,0,0),x1-x0,(0,min(y0,y1)-max(y0,y1),lo-hi),np.hypot(y1-y0,z1-z0),(0,abs(z1-z0),(y0-y1)*(1 if z1>z0 else -1)))
    lean(-XC-.06,XC,5.40,Z8+.04,SH);lean(XC-.02,X+.30,4.52,Z8+.04,SH)
    lean(-TW,TW,ZH,-3.40,SN);lean(-XC,-TW,-8.70,-3.40,SN);lean(TW,7.2,-8.70,-3.40,SN)
    s.gable_x(TW-.02,X,ZB,ZH,WT+.02,.32,.36,.0,walls=(3,),mat=0);s.gable_x(-X,-TW+.02,ZB,ZH,WT+.02,.32,.36,.0,walls=(1,),mat=0)
    s.gable_z(XC,X,-9.9,4.86,WT+.02,.30,.34,.0,walls=(),cut=[(1,-14.,ZH)])
    s.hip(-TW-.55,TW+.55,ZB-.55,ZH+.55,TT-.03,.46)
    z0=ZM-.42;z1=ZB+.02;h=XM+.42;sl=.42;ry=MT-.03+h*sl;d=np.hypot(h,h*sl);L=z1-z0
    for q in(1,-1):s.slope((0,ry,z0),(0,0,1),L,(q*h,-h*sl,0),d,(q*sl,1,0),[(0,d),(L,d),(L,0),(h,0)])
    s.slope((-h,ry,z0+h),(1,0,0),2*h,(0,-h*sl,-h),d,(0,1,-sl),[(0,d),(2*h,d),(h,0)])
    # dress of the outside lies on the thick walls
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;sm=g(EXT,'stain');CR_='trenc';RW='skin';cm=g(EXT,CV)
    def reveal(w,a,b,lo,hi,at,mat):
        for u in(a-.02,b+.02):bar(w,u,(lo+hi)/2,at,E/2,.04,hi-lo+.08,E,mat)
        for y in(lo-.02,hi+.02):bar(w,(a+b)/2,y,at,E/2,b-a,.04,E,mat)
    def twin(w,a,b,lo,hi,at,o,mat,low=False):   # a pair of small arches on a thin marble column
        al=w in(0,2);q0=at+sg(w)*o;c=(a+b)/2;r=(b-a)/4;tp=hi-.05;m=g(EXT,mat);hs=[(a,c),(c,b)] if b-a>.75 else [(a,b)]
        for p,q in hs:fill(m,mat,al,q0+sg(w)*.05,q0-sg(w)*.05,p+.03,q-.03,hi,lob(p+.03,q-.03,tp,9,.02),9)
        for u in([a+.015,b-.015]+([c] if len(hs)>1 else [])):bar(w,u,hi-(r if len(hs)>1 else 2*r)*.5,at,o,.075 if u==c else .04,(r if len(hs)>1 else 2*r)+.0,.10,mat)
        if len(hs)>1:t.lathe([(0,0),(.055,0),(.055,.03),(.034,.06),(.030,hi-r-lo-.20),(.040,hi-r-lo-.18),(.034,hi-r-lo-.15),(.060,hi-r-lo-.06),(.060,hi-r-lo-.02),(0,hi-r-lo-.02)],t.pt(w,c,lo,at,o),10,MB)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;ou=OUTER(w,at);o=E if ou else 0;t.sash(glass,w,a,b,lo,hi,at,1);hall=lo>5
        for q in(a+.02,b-.02,c):bar(w,q,(lo+hi)/2,at,-.07,.04,hi-lo,.035,WOOD)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,W,.04,.035,WOOD)
        if ou:reveal(w,a,b,lo,hi,at,CV if w!=9 else RW)
        mir=at<-14 or (w in(1,3) and abs(abs(at)-2.04)<.02)
        if W>.55:twin(w,a,b,lo,hi,at,(o-.10) if ou else .03,CV,)
        bar(w,c,lo-.045,at,o+.03,W+.22,.07,.14,MB)
        for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+hi)/2,at,o+.012,.14,hi-lo,.03,CV)
        bar(w,c,hi+.07,at,o+.012,W+.28,.14,.03,CV)
        if W>.75 and not hall and hi+.52<(MT if mir else UT if lo>4 or (w==2 and at>12) else WT)-.05 and not(lo<4 and hi+.6>U and False):
            y0,y1=hi+.17,hi+.50;al=w in(0,2);sebka(cm,CV,al,at+sg(w)*(o+.004),sg(w),a-.14,b+.14,y0,y1,.21,.018,.022);bar(w,c,y1+.02,at,o+.015,W+.32,.045,.05,CV)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;ou=OUTER(w,at);o=E if ou else 0;bar(w,c,lo-.021,at,-.07 if not ou else E/2-.05,W+.02,.05,.20 if not ou else E+.24,MB)
        if ou:
            for u in(a-.02,b+.02):bar(w,u,(lo+hi)/2,at,E/2,.04,hi-lo,E,CV)
            bar(w,c,hi+.02,at,E/2,W+.08,.04,E,CV)
        if W<2.2:
            for e in(-1,1):bar(w,c+e*(W/2+.08),(lo+hi)/2,at,o+.014,.16,hi-lo,.036,CV)
            bar(w,c,hi+.08,at,o+.014,W+.32,.16,.036,CV)
    # ---- the street front: plain red walls, all the richness at the door
    for w,at,a,b,ye in((2,ZF,-X,X,UT),):
        bar(w,0,.66,at,.02,b-a+.06,.09,.07,CV);bar(w,0,ye-.12,at,.05,b-a+.10,.12,.12,CV)
        for i in range(34):u=a+.35+(b-a-.7)*i/33;bar(w,u,ye-.24,at,.17,.10,.13,.34,WOOD)
    for s_ in(-1,1):bar(2+s_ if s_>0 else 1,(ZB+4.8)/2,.66,s_*X,.02,4.8-ZB,.09,.07,CV)
    x0,x1=2.62,5.98;zf=ZF+.10;c=4.3;fd=lob(3.52,5.08,2.92,11,.03);fill(g(EXT,CV),CV,True,ZF+.20,ZF-.04,3.52,5.08,3.10,fd,16)   # the portal: a tall frame, a scalloped arch, tiles, carved net, a wooden eave
    for s_ in(-1,1):
        bar(2,c+s_*1.23,1.35,ZF,.09,.90,2.7,.22,CV);bar(2,c+s_*.80,1.05,ZF,.10,.06,2.1,.24,MB);dado(sm,None,None,True,ZF+.20,1,c+s_*1.25-.42,c+s_*1.25+.42,[],GY+.47,1.15);sebka(cm,CV,True,ZF+.202,1,c+s_*1.25-.38,c+s_*1.25+.38,1.32,2.62,.25,.022,.026);bar(2,c+s_*1.23,1.24,ZF,.13,.86,.05,.18,CV)
    [bar(2,c+s_*1.23,2.90,ZF,.09,.90,.40,.22,CV) for s_ in(-1,1)];bar(2,c,3.14,ZF,.11,3.36,.08,.24,CV);bar(2,c,3.54,ZF,.08,3.36,.74,.20,CV);sebka(cm,CV,True,ZF+.182,1,x0+.10,x1-.10,3.24,3.84,.29,.024,.03);muq(cm,CV,True,ZF+.18,1,x0,x1,4.22,2,.21,.17,.09);bar(2,c,3.90,ZF,.10,3.44,.06,.24,CV)
    for i in range(12):bar(2,x0+.05+(x1-x0-.1)*i/11,4.30,ZF,.42,.08,.13,.84,WOOD)
    bar(2,c,4.385,ZF,.44,x1-x0+.30,.045,.96,WOOD);s_=.26
    B(x1-x0+.44,.05,1.10,(c,4.50,ZF+.44),'terra',rx=.14);[B(.09,.07,1.10,(x0-.16+(x1-x0+.32)*i/17,4.545,ZF+.44),'terra',rx=.14) for i in range(18)]
    for e in(-1,1):   # lanterns
        x=c+e*1.95;zl=ZF+.22;B(.03,.03,.24,(x,2.62,ZF+.12),IR);B(.18,.03,.18,(x,2.50,zl),IR);B(.14,.26,.14,(x,2.35,zl),'clear');B(.05,.16,.05,(x,2.32,zl),'white#ffe2a0');[B(.014,.28,.014,(x+i*.075,2.35,zl+j*.075),IR) for i in(-1,1) for j in(-1,1)];B(.18,.02,.18,(x,2.21,zl),IR);B(.10,.06,.10,(x,2.54,zl),IR)
    # ---- porticoes at both ends of the pool: five scalloped arches on slender columns, the middle one higher
    def portico(z,s,y0,spr,top,tm,ytop,net,n0=0,r=.082,rail=False):
        m=g(EXT,CR_);th=.26
        for i,(p,q) in enumerate(zip(BAY,BAY[1:])):
            e=.15;tp=y0+(tm if i==2 else top);c=(p+q)/2;R_=(q-p)/2-e;yc=max(tp-R_,y0+spr+.01);RY=tp-yc;f=lob(p+e,q-e,tp,17 if i==2 else 13,.04,foot=yc);fill(m,CR_,True,z+th/2,z-th/2,p+e,q-e,ytop,f,24)
            for sd in(-1,1):   # a raised band round every arch
                N_=14
                for j in range(N_):v=pi*(j+.5)/N_;rr=R_+.075;B(pi*rr/N_+.012,.075,.02,(c+rr*cos(v),yc+(RY+.075)*sin(v),z+sd*(th/2+.008)),CV,rz=v-pi/2)
        for i,u in enumerate(BAY):
            sp=y0+spr;us=[u] if i in(0,5) else ([u-.11,u+.11] if i in(2,3) else [u]);B(.36 if len(us)<2 else .46,ytop-sp,th,(u,(sp+ytop)/2,z),CR_)
            for x in us:AN.column(t,min(max(x,-XC+.12),XC-.12),y0,z,spr,r,MB,14)
        B(2*XC,.16,th+.10,(0,ytop+.06,z),CV)
        for sd in(-1,1):
            for p,q,lo in net:sebka(cm,CV,True,z+sd*(th/2+.002),sd,p,q,y0+lo[0],y0+lo[1],.27,.022,.026)
            for y in{y0+net[0][2][0]-.03,y0+net[0][2][1]+.03}:B(2*XC-.04,.05,.03,(0,y,z+sd*(th/2+.012)),CV)
        if rail:
            for p,q in zip(BAY,BAY[1:]):pierced(True,z,p+.14,q-.14,y0)
    def pierced(al,at,a,b,y,h=1.08):   # a marble rail pierced with crossing bars
        pt=lambda u,yy,d=0:(u,yy,at+d) if al else (at+d,yy,u);L=b-a;BX=lambda w,hh,d,c,m,**k:B(*((w,hh,d) if al else (d,hh,w)),c,m,**k);BX(L,.09,.15,pt((a+b)/2,y+h-.045),MB);BX(L,.08,.12,pt((a+b)/2,y+.06),MB);n=max(1,round(L/.40));w=L/n;H=h-.19
        for i in range(n+1):BX(.055,H,.085,pt(a+w*i if 0<i<n else (a+.03 if i==0 else b-.03),y+.10+H/2),MB)
        for i in range(n):
            c=a+w*(i+.5)
            for yy,hh in((y+.10+H*.25,H/2),(y+.10+H*.75,H/2)):
                an=atan2(hh,w);D=np.hypot(hh,w)
                for e in(-1,1):BX(D-.03,.034,.05-.004*e,pt(c,yy),MB,**(dict(rz=e*an) if al else dict(rx=-e*an)))
    portico(5.83,-1,0,2.02,2.86,3.06,U-.18,[(-XC+.10,XC-.10,(3.16,3.80))])
    portico(-3.67,1,0,2.02,2.86,3.06,3.52,[(-XC+.10,XC-.10,(3.16,3.46))])
    portico(5.83,-1,U,1.52,2.20,2.26,SH(5.6)-.19,[(-XC+.10,XC-.10,(2.29,2.46))],rail=True,r=.072)
    pierced(False,-5.57,2.12,5.70,U)
    for y in(0,U):B(2*XC,.014,.18,(0,y-.007,5.83),MB)
    B(2*XC,.014,.18,(0,-.007,-3.67),MB);B(.18,.014,2.36,(-5.57,U-.007,7.08),MB)
    # ceilings of the porticoes: dark wood with a row of stars
    for y,z0,z1,H in((H1,5.76,Z8,U-.03),(3.45,ZH,-3.6,3.50),(U+2.5,5.76,Z8,U+2.53)):
        B(2*XC,max(.02,H-y-.09),z1-z0,(0,y+.09+max(.02,H-y-.09)/2,(z0+z1)/2),WOOD);n=18
        for i in range(n+1):B(.085,.12,z1-z0,(min(max(-XC+2*XC*i/n,-XC+.05),XC-.05),y+.04,(z0+z1)/2),WOOD)
        for i in range(n):B(.20,.012,.20,(-XC+2*XC*(i+.5)/n,y+.078,(z0+z1)/2),GO,ry=pi/4);[B(.10,.014,.10,(-XC+2*XC*(i+.5)/n,y+.078,(z0+z1)/2+q*.62),('gloss#3f6f9c','gloss#4f8a6a')[i%2],ry=pi/4) for q in(-1,1)]
    # tiles, carved bands and honeycomb work on the walls of court and porticoes
    dr=lambda w,at,y=0:[(a-.04,b+.04) for ww,a,b,lo,hi,p in doors if ww==w and abs(p-at)<.1 and abs(lo-y)<1];wn=lambda w,at:[(p,q) for ww,p,q,lo,hi,pp in wins if ww==w and abs(pp-at)<.1 and lo<1.2]
    for w,al,at,s,a,b,h in((0,True,Z8,-1,-XC,XC,1.24),(2,True,ZH,1,-XC,XC,1.24),(3,False,-XC,1,ZH,Z8,1.24),(1,False,XC,-1,ZH,-.95,1.24),(1,False,XC,-1,-.95,Z8,.66)):dado(sm,None,None,al,at,s,a,b,dr(w,at),0,h)
    def band(al,at,s,a,b,y0,y1,p=.30):sebka(cm,CV,al,at+s*.004,s,a,b,y0,y1,p,.024,.03);[B(*((b-a,.05,.05) if al else (.05,.05,b-a)),((a+b)/2,y,at+s*.02) if al else (at+s*.02,y,(a+b)/2),CV) for y in(y0-.02,y1+.02)]
    band(True,Z8,-1,-XC+.06,XC-.06,2.86,3.66);band(True,ZH,1,-XC+.06,-1.62,2.72,3.32);band(True,ZH,1,1.62,XC-.06,2.72,3.32)
    for sx in(-1,1):band(False,sx*XC,-sx,-3.5,5.64,2.94,3.62)
    for z in(-2.1,-.1):   # blind arches on the wall of the bath
        f=lob(z-.62,z+.62,2.55,13,.035);fill(g(EXT,CV),CV,False,-XC+.05,-XC-.02,z-.62,z+.62,2.72,f,14);[B(.07,2.72-1.24,.12,(-XC+.015,(2.72+1.24)/2,z+e*.68),CV) for e in(-1,1)]
        sebka(cm,CV,False,-XC+.004,1,z-.55,z+.55,1.40,1.98,.275,.022,.026)
    # the wall of the hall above the portico, and the tower's cornice
    fs=[(True,ZH,1,-TW,TW,2),(True,ZB,-1,-TW,TW,0),(False,-TW,-1,ZB,ZH,1),(False,TW,1,ZB,ZH,3)]
    for al,at,s,a,b,w in fs:
        L=b-a;bar(w,(a+b)/2,TT-.10,at,.05,L+.12,.12,.12,CV);bar(w,(a+b)/2,5.42,at,.02,L+.06,.07,.06,CV);n=round(L/.42)
        for i in range(n+1):bar(w,a+.05+(L-.1)*i/n,TT-.23,at,.22,.09,.12,.44,WOOD)
        for i in range(3):   # a frame round each high window pair
            pass
    for w,at,a,b in((0,ZM,-XM,XM),(1,-XM,ZM,ZB),(3,XM,ZM,ZB)):
        bar(w,(a+b)/2,MT-.10,at,.04,b-a+.10,.12,.10,CV);bar(w,(a+b)/2,.46,at,.02,b-a+.05,.07,.06,CV);n=round((b-a)/.42);[bar(w,a+.05+(b-a-.1)*i/n,MT-.22,at,.17,.08,.11,.34,WOOD) for i in range(n+1)]
        sebka(cm,CV,w==0,at+sg(w)*.004,sg(w),a+.06,b-.06,3.40,4.24,.30,.024,.03)
    # ---- the flat roof over the bath and the dressing room, with its little glass stars
    x0,x1,z0,z1=-X+E-.01,-XC-.21,ZH-.02,1.81;xs=sorted({x0,x1,*[x+e*SR for x,z in STARS for e in(-1,1)]});rt=WT+.02;zz=sorted({z0,z1,*[z+e*SR for x,z in STARS for e in(-1,1)]})
    for a,b in zip(zz,zz[1:]):
        cu=sorted((x-SR,x+SR) for x,z in STARS if z-SR<(a+b)/2<z+SR);u=x0
        for p,q in cu+[(x1,x1)]:
            if p-u>.01:B(p-u,.08,b-a,((u+p)/2,rt,(a+b)/2),'terra#c9875f')
            u=q
    for i,(x,z) in enumerate(STARS):
        C=((.35,.60,.85),(.95,.72,.30),(.45,.75,.55),(.85,.45,.40))[(i*3+i//4)%4];S_=star_(x,z,SR*1.05);P=np.array([(x,H1+.33,z)]+[(a,H1+.30,b) for a,b in S_]);F=np.array([[0,1+(j+1)%16,1+j] for j in range(16)])
        for f_,n_ in((F,(0,1.,0)),(F[:,::-1],(0,-1.,0))):sm.add('stain',P+np.array([0,.0,0]),f_,np.zeros((17,2)),C,np.tile(n_,(17,1)))
        for e in(-1,1):B(2*SR+.16,.24,.06,(x,rt+.14,z+e*(SR+.05)),CV);B(.06,.24,2*SR+.04,(x+e*(SR+.05),rt+.14,z),CV)
        for a_ in range(4):B(.022,.022,2*SR,(x,H1+.35,z),IR,ry=a_*pi/4)
    B(.36,.07,1.8-ZH,(-X+E/2,WT+.40,(1.8+ZH)/2),CV);B(.34,.07,1.8-ZH,(-XC-.11,WT+.40,(1.8+ZH)/2),CV)
    B(E+.10,.08,Z8-2.0+.22,(-X+E/2,PT+.02,(Z8+1.9)/2),CV);B(X-XC,.08,.30,(-(X+XC)/2,PT+.02,1.90),CV)
    # chimneys: the living room fire, the kitchen, the boiler
    for x,z,y0,h in((8.6,-12.62,3.9,2.35),(-12.55,9.6,7.2,1.9),(-13.18,3.0,U,2.9)):
        w_=.62 if z<0 else .50;B(w_,h,.46,(x,y0+h/2,z),RW);B(w_+.12,.08,.58,(x,y0+h+.02,z),CV);[B(.09,.24,.09,(x+i*w_*.36,y0+h+.17,z+j*.16),RW) for i in(-1,1) for j in(-1,1)];B(w_+.18,.06,.64,(x,y0+h+.32,z),'terra')
    # stone steps and the terraces' floors
    B(2.8,.43,14.3-ZF_-.14+.02,(4.3,-.02-.215,(14.3+ZF_+.14)/2),MB)
    for i in range(2):B(2.6,.15*(2-i),.32,(4.3,GY+.15*(2-i)/2,14.3+.16+.32*i),MB)
    B(15.7-X+.02,.43,5.0,((15.7+X)/2,-.02-.215,-9.9),MB)
    for i in range(2):B(.32,.15*(2-i),2.6,(15.7+.16+.32*i,GY+.15*(2-i)/2,-9.9),MB)
    for z0,z1 in((-12.4,-11.25),(-8.55,-7.4)):pierced(False,15.62,z0+.02,z1,0,.95)
    for z in(-12.33,-7.47):pierced(True,z,X+.02,15.55,0,.95)
    # the floor of the court: pale marble with darker lines; stone rills from the porticoes to the pool
    for x in(-2.5,2.5):B(.10,.006,9.3,(x,.001,1.08),'limest#b99f78')
    for z in(-3.0,5.16):B(5.1,.006,.10,(0,.001,z),'limest#b99f78')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    def wall(n,w):r=IX[n];x0,x1,z0,z1=q(n);al=w in(0,2);return r,al,{0:z0,1:x0,2:z1,3:x1}[w],(1 if w<2 else -1),*((x0,x1) if al else (z0,z1))
    def holes(r,w,y0,y1,m=.05):return sorted([(p-m-.10,q_+m+.10) for i,j,p,q_,h in DOORS if r in(i,j) and side(r,j if r==i else i)==w and h+.12>y0]+[(p-m-.08,q_+m+.08) for rr,ww,p,q_,lo,hi,_ in WIN if rr==r and ww==w and lo-.1<y1 and hi+.12>y0])
    def runs(a,b,C,least=.22):
        u=a;o=[]
        for p,q_ in C+[(b,b)]:
            if min(p,b)-u>least:o.append((u,min(p,b)))
            u=max(u,q_)
        return o
    def net(n,w,y0,y1,p=.30):
        r,al,at,s,a,b=wall(n,w)
        for c,d in runs(a+.03,b-.03,holes(r,w,y0,y1)):sebka(g((r,w),CV),CV,al,at+s*.004,s,c,d,Y0[r]+y0,Y0[r]+y1,p,.022,.028)
        for c,d in runs(a,b,holes(r,w,y0-.06,y1+.06)):
            for y in(y0-.03,y1+.03):vic.bx(g((r,w),CV),CV,*((d-c,.05,.035) if al else (.035,.05,d-c)),((c+d)/2,Y0[r]+y,at+s*.016) if al else (at+s*.016,Y0[r]+y,(c+d)/2),r=.004,seg=.5)
    def tile(n,ws=(0,1,2,3),h=1.22):
        for w in ws:
            r,al,at,s,a,b=wall(n,w);C=[(p-.13,q_+.13) for i,j,p,q_,hh in DOORS if r in(i,j) and side(r,j if r==i else i)==w];lo=[lo for rr,ww,p,q_,lo,hi,_ in WIN if rr==r and ww==w];dado(g((r,w),'stain'),None,None,al,at,s,a,b,C,Y0[r],max(.42,min([h]+[l-.12 for l in lo])))
    def corn(n,tiers=2,w=.26,h=.17,d=.07):
        r=IX[n];q=d*tiers+.03;yt=Y0[r]+HH[r]
        for k in range(4):   # the honeycomb hangs from a plain board under the ceiling
            _,al,at,s,a,b=wall(n,k);muq(g((r,k),CV),CV,al,at,s,a,b,yt-.074,tiers,w,h,d);vic.bx(g((r,k),CV),CV,*((b-a,.07,q) if al else (q,.07,b-a)),((a+b)/2,yt-.039,at+s*q/2) if al else (at+s*q/2,yt-.039,(a+b)/2),r=.006,seg=.6)
    for n in('zag','din','hall','mir','sal','main','bathm','bend'):tile(n)
    # the tall hall: tiles, a net of carved plaster over the arches, a second below the high windows, honeycomb under the ceiling
    for w in range(4):net('hall',w,3.42,4.52,.36);net('hall',w,4.72,5.30,.29)
    corn('hall',4,.30,.19,.085)
    for w in range(4):net('mir',w,3.02,3.92,.27)
    corn('mir',2)
    for w in range(4):net('sal',w,2.95,3.40,.28);net('main',w,2.95,3.40,.28)
    for n in('sal','main','din'):corn(n)
    def stars(n,step,r_,gold=GO,dy=0.):   # a wooden ceiling: stars of eight points, their lines running on from one to the next
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];nx=round((x1-x0)/step);nz=round((z1-z0)/step);dx,dz=(x1-x0)/nx,(z1-z0)/nz;m=g((r,4),WOOD);gm=g((r,4),gold);C=('gloss#3f6f9c','gloss#4f8a6a')
        B_=lambda mt,w,h,d,c,**k:vic.bx(g((r,4),mt),mt,w,h,d,c,r=.003,seg=.5,**k)
        B_(WOOD,x1-x0,.03,z1-z0,((x0+x1)/2,y-.016,(z0+z1)/2))
        for i in range(nx+1):B_(WOOD,.07,.10,z1-z0,(min(max(x0+dx*i,x0+.035),x1-.035),y-.075,(z0+z1)/2))
        for j in range(nz+1):B_(WOOD,x1-x0,.094,.07,((x0+x1)/2,y-.074,min(max(z0+dz*j,z0+.035),z1-.035)))
        for i in range(nx):
            for j in range(nz):
                x,z=x0+dx*(i+.5),z0+dz*(j+.5);k=min(dx,dz)
                for a_ in(0,pi/4):B_(gold,k*.46,.012,k*.46,(x,y-.037-.003*(a_>0),z),ry=a_)
                for a_ in(0,pi/4):B_(WOOD,k*.39,.012,k*.39,(x,y-.043-.003*(a_>0),z),ry=a_)
                B_(C[(i+j)%2],k*.20,.012,k*.20,(x,y-.052,z),ry=pi/4);B_(gold,k*.09,.014,k*.09,(x,y-.057,z))
    stars('hall',.98,0);stars('mir',.76,0);stars('sal',1.14,0);stars('main',1.14,0);stars('zag',.96,0);stars('lib',1.12,0)
    for n in('kit','din','gues','mus','dress','four','two','three','sew','stair','hallu','bend'):   # dark beams
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];al=(x1-x0)>=(z1-z0);L=max(x1-x0,z1-z0);k=round(L/.70);m=g((r,4),WOOD)
        for i in range(k+1):
            u=min(max((x0 if al else z0)+L*i/k,(x0 if al else z0)+.05),(x1 if al else z1)-.05);vic.bx(m,WOOD,*((.11,.15,z1-z0) if al else (x1-x0,.15,.11)),(u,y-.075,(z0+z1)/2) if al else ((x0+x1)/2,y-.075,u))
    # scalloped heads and thin columns in the great openings
    def head(n,w,a,b,y1,c=1):
        r,al,at,s,*_=wall(n,w);m=g((r,w),CV);o=.055;k=.17;fill(m,CV,al,at+s*(o+.05),at+s*.004,a-.02,b+.02,y1+.30,lob(a+.03,b-.03,y1-.04,17,.04),24)
        for u in(a-.02-k/2,b+.02+k/2):
            vic.bx(m,CV,*((k,1.0,.10) if al else (.10,1.0,k)),(u,y1-.20,at+s*o) if al else (at+s*o,y1-.20,u),r=.004,seg=.5)
            H=y1-.70;P,F,U_=K.lathe([(0,0),(.075,0),(.075,.05),(.05,.10),(.046,H-.24),(.058,H-.22),(.048,H-.18),(.082,H-.06),(.082,H),(0,H)],12);mm=g((r,w),MB);mm.add(MB,P+np.array((u,Y0[r],at+s*.09) if al else (at+s*.09,Y0[r],u)),F,U_)
    head('hall',2,-1.35,1.35,3.05);head('hall',3,-10.7,-9.0,2.9);head('hall',0,-1.0,1.0,3.0);head('sal',1,-10.7,-9.0,2.9);head('mir',2,-1.0,1.0,3.0)
    # stars cut in the ceiling of the bath
    r=IX['bathm'];m=g((r,4),CV);y=HH[r]
    for x,z in STARS:
        S_=star_(x,z,SR*.96);P=[];F=[];k=SR+.02
        for j in range(16):
            a,b=S_[j],S_[(j+1)%16];f=lambda p:(x+(p[0]-x)*k/max(abs(p[0]-x),abs(p[1]-z)),z+(p[1]-z)*k/max(abs(p[0]-x),abs(p[1]-z)));A_,B1=f(a),f(b);n=len(P);P+=[(a[0],y-.012,a[1]),(b[0],y-.012,b[1]),(B1[0],y-.012,B1[1]),(A_[0],y-.012,A_[1])];F+=[[n,n+1,n+2],[n,n+2,n+3]]
            if abs(A_[0]-B1[0])>1e-6 and abs(A_[1]-B1[1])>1e-6:c_=(x+k*np.sign(a[0]+b[0]-2*x),z+k*np.sign(a[1]+b[1]-2*z));P+=[(A_[0],y-.012,A_[1]),(B1[0],y-.012,B1[1]),(c_[0],y-.012,c_[1])];F+=[[n+4,n+5,n+6]]
        P=np.array(P);F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where((v[:,1]>0)[:,None],F[:,::-1],F);m.add(CV,P,F,np.zeros((len(P),2)),(1,1,1),np.tile((0,-1.,0),(len(P),1)))
    for x,z in((-11.1,-1.95),(-11.1,.67),(-7.65,-1.95),(-7.65,.67)):   # four columns carry the middle of the bath
        for k_,(mt,pr) in enumerate(((MB,[(0,0),(.15,0),(.15,.08),(.11,.11),(.13,.16),(.095,.22),(.085,2.42),(.10,2.44),(.10,2.47),(.088,2.50),(.15,2.70),(.15,2.78),(0,2.78)]),)):P,F,U_=K.lathe(pr,16);g((r,5),mt).add(mt,P+np.array((x,0,z)),F,U_)
    for al,at,a,b in((True,-1.95,-11.1,-7.65),(True,.67,-11.1,-7.65),(False,-11.1,-1.95,.67),(False,-7.65,-1.95,.67)):
        mm=g((r,4),CV);n=1;w_=(b-a)/n
        for k in range(n):fill(mm,CV,al,at+.11,at-.11,a+.13+w_*k,a-.13+w_*(k+1),y-.02,lob(a+.13+w_*k,a-.13+w_*(k+1),3.55,15,.04,2.80),24)
        for u in [a+w_*k for k in range(n+1)]:vic.bx(mm,CV,*((.27,1.02,.22) if al else (.22,1.02,.27)),(u,2.78+.50,at) if al else (at,2.78+.50,u),r=.004,seg=.5)
def side(i,j):   # on which wall of room i room j lies
    a,b=ROOMS[i][2:6],ROOMS[j][2:6];d=[abs(a[2]-b[3]),abs(a[0]-b[1]),abs(b[2]-a[3]),abs(b[0]-a[1])];ov=lambda k:(min(a[1],b[1])-max(a[0],b[0])) if k in(0,2) else (min(a[3],b[3])-max(a[2],b[2]));return int(np.argmin([d[k] if ov(k)>.3 else 9 for k in range(4)]))
PV={'ext.0':(.80,.56,.40),'ext.1':(.95,.91,.82),'ext.2':(.62,.36,.25)}
REG=dict(n='Palace of the long pool',model='Palace round a long pool',style='Granada palace',look=8,after='villa',heat='AC',tp="[('bt_wood',None)]",ent=['zag',4.3,12.0,0],
 note='Outside there are only red walls and one carved door. Inside, the passage turns twice, and then the court opens: a long pool, myrtle hedges, and arches at both ends that stand upside down in the water.',
 hs=dict(sky='sky2',yr=1360,sz='Extra large',d='A palace in the spirit of old Granada, Spain. A passage that turns twice leads to a marble court with a long pool. There is a tall hall under a ceiling of wooden stars, a lookout room over the garden, a bath lit by small stars of colored glass, a library, a music room, and bedrooms above the south portico.'),
 lot="""n='Palace of the long pool',D=23.6,gy=.45,dx=15.6,px=4.3,front=(4.3,15.2),drive=(6.4,1.4),ground='lawn',yard='nasr',deep=42.9,lab=12.6,letter='mblack',
  body=[(-13.54,13.54,-13.64,13.44),(-2.34,2.34,-16.84,-13.6)],flat=[(2.9,5.7,13.4,14.34),(13.5,15.74,-12.4,-7.4)],step=[(3.0,5.6,14.30,14.94,-.02,-.45)],low=[(15.54,15.70,-12.4,-11.25,-.45,.95),(15.54,15.70,-8.55,-7.4,-.45,.95),(13.5,15.7,-12.41,-12.25,-.45,.95),(13.5,15.7,-7.55,-7.39,-.45,.95)],
  path=[(4.3,16.6),(4.3,14.9)],back=[],wstep=[(2.9,5.7,14.26,15.0)],edge=[(-13.56,13.56,-13.66,13.46),(-2.36,2.36,-16.86,-13.6),(2.9,5.7,13.4,14.95),(13.5,16.4,-12.42,-7.38)],
  lamps=[(2.35,13.66,2.35,.6),(6.25,13.66,2.35,.6)],park=[('car_sedan',15.6,9.6,'#7a2f2a',0,0)]""",
 yard="('binga',-14.2,9.0,P/2),('binre',-14.2,9.8,P/2),('binco',-14.2,10.6,P/2),('acout',-14.1,5.6,-P/2),('acout',-14.1,3.9,-P/2),('gmetr',-13.75,12.0,-P/2)")
