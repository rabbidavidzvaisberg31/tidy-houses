"""Pieces shared by the houses with a full outside: roofs, windows, posts, stairs down to the garden"""
import numpy as np,make as K,vic
from math import pi
bx=vic.bx
SID,SHI,ROOF,FND=vic.SID,vic.SHI,vic.ROOF,vic.FND;COL=(SID,SHI,ROOF,FND)
unit=lambda v:tuple(np.array(v,float)/np.linalg.norm(v))
NW=((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))
class Shell:   # planes to paint: 0 siding, 1 shingles, 2 roof, 3 foundation
    def __init__(s,PL,wins,doors,r):s.PL,s.h,s.r=PL,list(wins)+list(doors),r
    def wall(s,w,mat,a,b,y0,y1,at,poly=None):
        at+={1:.006,3:.009}.get(mat,0)*(1 if w>1 else -1)   # each its own depth: where two meet they overlap
        if not poly:a-=.004;b+=.004;y0-=.004;y1+=.004   # neighbours overlap by a hair, so no light shows between them
        al=w in(0,2);o=(a,y1,at) if al else (at,y1,a);hs=[(p-a,q-a,y1-t,y1-u) for ww,p,q,u,t,pos in s.h if ww==w and abs(pos-at)<.2 and p<b and q>a and u<y1 and t>y0]
        s.PL.append((s.r,20+mat,o,(1,0,0) if al else (0,0,1),(0,-1,0),b-a,y1-y0,NW[w],COL[mat],hs)+((poly,) if poly else ()))
    def box(s,x0,x1,z0,z1,gy,ev,skip=(),mat=0,base=-.10):
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w in skip:continue
            s.wall(w,3,a,b,gy,base,at);s.wall(w,mat,a,b,base,ev,at)
    def slope(s,o,u,L,down,d,n,poly=None,soft=None):s.PL.append((s.r,22,tuple(o),u,unit(down),L,d,unit(n),ROOF,[])+((poly,) if poly or soft else ())+((None,(*map(unit,soft[:2]),*soft[2:])) if soft else ()))   # soft: the way it faces at its upper and its lower edge, where strips of cloth run on into each other; and how much cloth lies above
    def gable_z(s,x0,x1,z0,z1,ev,sl,ov,ovz,walls=(0,2),mat=1,cut=()):   # ridge runs front to back; cut: (side, from, to) where the eaves would stand inside the next part of the house
        cx=(x0+x1)/2;hw=(x1-x0)/2;g=hw+ov;ry=ev+hw*sl;ye=ry-g*sl;d=np.hypot(g,g*sl)
        for q in(1,-1):
            c=[k for k in cut if k[0]==q];s.slope((cx,ry,z0-ovz),(0,0,1),z1-z0+2*ovz,(q*g,-g*sl,0),d if not c else np.hypot(hw,hw*sl),(q*sl,1,0))
            for _,a,b in c:[s.slope((cx+q*hw,ev,u),(0,0,1),v-u,(q,-sl,0),ov*np.hypot(1,sl),(q*sl,1,0)) for u,v in((z0-ovz,a),(b,z1+ovz)) if v-u>.02]
        for w in walls:s.wall(w,mat,x0,x1,ev,ry,z0 if w==0 else z1,[(0,ry-ev),(2*hw,ry-ev),(hw,0)])
        return cx,ry,g,ye
    def gable_x(s,x0,x1,z0,z1,ev,sl,ov,ovx,walls=(1,3),mat=1):
        cz=(z0+z1)/2;hw=(z1-z0)/2;g=hw+ov;ry=ev+hw*sl;d=np.hypot(g,g*sl)
        for q in(1,-1):s.slope((x0-ovx,ry,cz),(1,0,0),x1-x0+2*ovx,(0,-g*sl,q*g),d,(0,1,q*sl))
        for w in walls:s.wall(w,mat,z0,z1,ev,ry,x0 if w==1 else x1,[(0,ry-ev),(2*hw,ry-ev),(hw,0)])
        return cz,ry,g,ry-g*sl
    def hip(s,x0,x1,z0,z1,ye,sl):   # eaves already counted in; ridge along the longer side
        X=x1-x0;Z=z1-z0;h=min(X,Z)/2;d=np.hypot(h,h*sl);ry=ye+h*sl;cx,cz=(x0+x1)/2,(z0+z1)/2
        for q in(1,-1):
            zb=cz+q*Z/2;xb=cx+q*X/2;t=lambda L,k:[(0,d),(L,d),(L-k,0),(k,0)] if L-2*k>.01 else [(0,d),(L,d),(L/2,0)]
            s.slope((x0,ry,zb-q*h),(1,0,0),X,(0,-h*sl,q*h),d,(0,1,q*sl),t(X,h));s.slope((xb-q*h,ry,z0),(0,0,1),Z,(q*h,-h*sl,0),d,(q*sl,1,0),t(Z,h))
        return ry
class Trim:
    def __init__(s,g,r,gy):s.g=g;s.m=g(r,'ext');s.gy=gy;s.r=r
    def B(s,w,h,d,c,mat='ext',**k):bx(s.m if mat=='ext' else s.g(s.r,mat),mat,w,h,d,c,**k)
    def pt(s,w,c,y,at,o):return (c,y,at+(o if w==2 else -o)) if w in(0,2) else (at+(o if w==3 else -o),y,c)
    def bar(s,w,c,y,at,o,W,h,d,mat='ext',**k):s.B(W,h,d,s.pt(w,c,y,at,o),mat,ry=0 if w in(0,2) else pi/2,**k)
    def sash(s,glass,w,a,b,lo,hi,at,n=1,cross=True):
        c=(a+b)/2;W=b-a;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)))
        for q in(a+.02,b-.02):s.bar(w,q,(lo+hi)/2,at,-.075,.04,hi-lo,.03)
        for q in(lo+.02,hi-.02):s.bar(w,c,q,at,-.075,W,.04,.03)
    def skirt(s,a,b,al,at,out,mat='ext',lat=True):   # boards and lattice from a deck's edge down to the ground
        ry=0 if al else pi/2;p=(lambda u,y,o:(u,y,at+out*o)) if al else (lambda u,y,o:(at+out*o,y,u));c=(a+b)/2;L=b-a;g0=s.gy;h=-g0-.20
        s.B(L,h,.02,p(c,g0+h/2,-.05),'black',ry=ry);s.B(L,.07,.04,p(c,g0+.035,0),mat,ry=ry)
        for u in np.linspace(a+.04,b-.04,max(2,round(L/1.3)+1)):s.B(.08,h,.045,p(u,g0+h/2,0),mat,ry=ry)
        for y in np.arange(g0+.11,-.22,.085):s.B(L,.024,.014,p(c,y,-.012),mat,ry=ry)
        for u in np.arange(a+.12,b-.06,.085):s.B(.024,h-.02,.014,p(u,g0+h/2,.0),mat,ry=ry)
    def lathe(s,P,at,n=12,mat='ext'):
        if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,[*P[1:],P[0]]))<0:P=P[::-1]   # an outline given from the top down would come out inside out
        P,F,U=K.lathe(P,n);(s.m if mat=='ext' else s.g(s.r,mat)).add(mat,P+np.array(at,float),F,U)
    def steps(s,x0,x1,z,q,n=3,mat='ext'):   # down from floor level towards q (+1 front, -1 back)
        c=(x0+x1)/2;ri=-s.gy/(n+1)
        for i in range(n):y=-ri*(i+1);s.B(x1-x0,.05,.34,(c,y,z+q*(.17+.30*i)),mat);vic.step_(lambda *a:s.B(*a,mat),x0+.02,x1-.02,z+q*(.167+.30*i),.305,y-.02,-ri*(i+2)-(0 if i<n-1 else .02),s.gy-.02)   # solid down to the ground
        s.B(x1-x0-.04,ri,.03,(c,-ri/2-.012,z+q*.005),mat)
    def rake(s,cx,g,ry,sl,z,w=.22,t=.05,q=1,gl=None):   # boards along the edge of a gable facing z; gl: another reach for the left one
        a=np.arctan(sl)
        for e in(1,-1):
            if e<0:g=gl or g
            l=g*np.hypot(1,sl);s.B(l+.06,w,t,(cx+e*g/2,ry-g*sl/2-w/2*.8,z),rz=-e*a)
    def rakex(s,cz,g,ry,sl,x,w=.22,t=.05):
        a=np.arctan(sl);l=g*np.hypot(1,sl)
        for e in(1,-1):s.B(t,w,l+.06,(x,ry-g*sl/2-w/2*.8,cz+e*g/2),rx=e*a)
