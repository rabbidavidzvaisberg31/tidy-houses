"""Dormers: a steep roof left open where they stand, their own little gabled roofs, cheeks and faces, and the trim round them. Used by the Cape Cod and the brick colonial."""
import numpy as np
from math import pi
class Roof:   # one steep slope of a roof whose ridge runs along x: ridge height ry at z=zr, slope sl, eaves at |z-zr|=e, falling towards q (+1 front, -1 back)
    def __init__(s,ry,zr,sl,e,q=1):s.ry,s.zr,s.sl,s.e,s.q=ry,zr,sl,e,q
    def y(s,z):return s.ry-s.sl*abs(z-s.zr)
    def far(s,y):return (s.ry-y)/s.sl          # how far from the ridge the roof is so high
    def z(s,f):return s.zr+s.q*f
    def patch(s,sh,Q):                          # a piece of the slope, its outline as (x, distance from the ridge)
        x0,x1=min(p[0] for p in Q),max(p[0] for p in Q);f0,f1=min(p[1] for p in Q),max(p[1] for p in Q);k=np.hypot(1,s.sl);R=[(x-x0,(f-f0)*k) for x,f in Q]
        full=len(Q)==4 and {(round(a,4),round(b,4)) for a,b in Q}=={(round(a,4),round(b,4)) for a in(x0,x1) for b in(f0,f1)}
        sh.slope((x0,s.ry-s.sl*f0,s.z(f0)),(1,0,0),x1-x0,(0,-s.sl,s.q),(f1-f0)*k,(0,1,s.q*s.sl),None if full else R)
    def draw(s,sh,x0,x1,D=(),top=0.):           # D: dormers (middle, half width, distance of the face from the ridge, height of the eaves, overhang at the side, in front)
        x=x0
        for c,w,ff,ye,os,of in sorted(D):
            yp=ye+w*s.sl;v0,v1=s.far(yp),s.far(ye)
            if c-w>x:s.patch(sh,[(x,top),(c-w,top),(c-w,s.e),(x,s.e)])
            s.patch(sh,[(c-w,ff),(c+w,ff),(c+w,s.e),(c-w,s.e)])
            s.patch(sh,[(c-w,top),(c,top),(c,v0),(c-w,v1)]);s.patch(sh,[(c,top),(c+w,top),(c+w,v1),(c,v0)]);x=c+w
        if x1>x:s.patch(sh,[(x,top),(x1,top),(x1,s.e),(x,s.e)])
    def dormer(s,sh,D,mat=0):                   # its two roof planes, cheeks, face and gable
        c,w,ff,ye,os,of=D;sl=s.sl;yp=ye+w*sl;g=w+os;vg=s.far(yp-g*sl);v0=s.far(yp);k=np.hypot(1,sl);fe=ff+of
        for q in(-1,1):
            a,b=sorted((s.z(v0),s.z(fe)));L=b-a;U=lambda f:abs(s.z(f)-a);Q=[(U(v0),0),(U(fe),0),(U(fe),g*k),(U(vg),g*k)]
            sh.slope((c,yp,a),(0,0,1),L,(q,-sl,0),g*k,(q*sl,1,0),Q)
            v1=s.far(ye);a,b=sorted((s.z(v1),s.z(ff)));U=lambda f:abs(s.z(f)-a);yb=s.y(s.z(ff))-.06;h=ye-yb
            sh.wall(1 if q<0 else 3,mat,a,b,yb,ye,c+q*w,[(U(v1),0),(U(ff),0),(U(ff),h)])
        z=s.z(ff);W=2 if s.q>0 else 0;yb=s.y(z)-.06;sh.wall(W,mat,c-w,c+w,yb,ye,z);sh.wall(W,mat,c-w,c+w,ye,yp,z,[(0,yp-ye),(2*w,yp-ye),(w,0)])
    def trim(s,t,D,win,pil=.10,fan=False):       # corner boards, the boards along its little gable, a sill; fan: a round-headed window
        c,w,ff,ye,os,of=D;B=t.B;z=s.z(ff);q=s.q;sl=s.sl;yp=ye+w*sl;yb=s.y(z);a=np.arctan(sl);g=w+os;l=g*np.hypot(1,sl)
        for e in(-1,1):
            B(pil,ye-yb+.02,.035,(c+e*(w-pil/2+.012),(ye+yb)/2,z+q*.014));B(l+.03,.12,.035,(c+e*g/2,yp-g*sl/2-.055,z+q*(of-.01)),rz=-e*a)
            B(.05,.05,s.far(ye)*0+max(.1,ff-s.far(ye))+of*.5,(c+e*(g-.02),yp-g*sl-.03,z-q*(ff-s.far(ye))/2+q*of/4))   # the edge along the eaves
        lo,hi=win[4],win[5];B(2*w+.06,.10,.05,(c,ye-.02,z+q*.022));return z
    def flash(s,t,D):                            # lead where cheeks and valleys meet the big roof
        c,w,ff,ye,os,of=D;B=t.B;sl=s.sl;k=np.hypot(1,sl);v1=s.far(ye);a=np.arctan(sl)
        for e in(-1,1):B(.09,.012,(ff-v1)*k,(c+e*(w+.045),(s.y(s.z(ff))+ye)/2+.014,s.z((ff+v1)/2)),'steel',rx=s.q*a)
