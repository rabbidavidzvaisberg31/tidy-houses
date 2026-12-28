"""Ceilings that are not flat. The ceiling of such a room is the lowest of a number of planes, y = a*x + b*z + c: two for a tent-shaped roof,
some eighty for a geodesic dome. Everything (walls, light, furniture, headroom) is worked out from the same planes."""
import numpy as np
from math import pi
def top(V,x,z):   # how high the ceiling is over a spot
    x=np.asarray(x,float);z=np.asarray(z,float);V=np.asarray(V,float);return np.min(V[:,0]*x[...,None]+V[:,1]*z[...,None]+V[:,2],-1)
def which(V,x,z):x=np.asarray(x,float);z=np.asarray(z,float);V=np.asarray(V,float);return np.argmin(V[:,0]*x[...,None]+V[:,1]*z[...,None]+V[:,2],-1)
def normal(V,k):q=np.asarray(V,float)[k];n=np.stack([q[...,0],-np.ones_like(q[...,0]),q[...,1]],-1);return n/np.linalg.norm(n,axis=-1,keepdims=True)   # down into the room
def cut(P,d):   # what is left of a polygon where d (one number per corner) is not negative
    o=[];n=len(P)
    for i in range(n):
        j=(i+1)%n
        if d[i]>=0:o.append(P[i])
        if (d[i]<0)!=(d[j]<0) and abs(d[i]-d[j])>1e-12:f=d[i]/(d[i]-d[j]);o.append(P[i]+(P[j]-P[i])*f)
    return np.array(o) if len(o)>2 else np.empty((0,P.shape[1]))
def area(P):x,z=P[:,0],P[:,1];return .5*abs((x*np.roll(z,-1)-z*np.roll(x,-1)).sum())
def newell(c):c=np.asarray(c,float);return np.cross(c-c[0],np.roll(c,-1,0)-c[0]).sum(0)   # which way a polygon faces, whatever its corners
def faces(V,Q):   # the part of the outline Q (n,2; bulging outwards) under each plane: [(k, corners (m,3))]
    V=np.asarray(V,float);R=[]
    for k,q in enumerate(V):
        P=np.asarray(Q,float)
        for j,r in enumerate(V):
            if j==k:continue
            P=cut(P,P@(r[:2]-q[:2])+r[2]-q[2])
            if len(P)<3:break
        if len(P)>2:P=P[np.linalg.norm(P-np.roll(P,1,0),axis=1)>2e-3]
        if len(P)>2 and area(P)>2e-4:R.append((k,np.c_[P[:,0],P@q[:2]+q[2],P[:,1]]))
    return R
def under(P,F,V,e=.02):   # triangles cut off where they rise more than e above the ceiling
    V=np.asarray(V,float);P=np.asarray(P,float);D=V[:,0]*P[:,:1]+V[:,1]*P[:,2:]+V[:,2]+e-P[:,1:2];O=[];G=[]
    for t in F:
        bad=[k for k in range(len(V)) if (D[t,k]<0).any()]
        q=P[t]
        for k in bad:
            q=cut(q,V[k,0]*q[:,0]+V[k,1]*q[:,2]+V[k,2]+e-q[:,1])
            if len(q)<3:break
        if len(q)<3:continue
        b=len(O);O+=list(q);G+=[[b,b+i,b+i+1] for i in range(1,len(q)-1)]
    return np.array(O).reshape(-1,3),np.array(G,int).reshape(-1,3)
def ico():
    g=(1+5**.5)/2;P=np.array([(s*a,t*b,0) for a,b in((1,g),) for s in(-1,1) for t in(-1,1)]+[(0,s,t*g) for s in(-1,1) for t in(-1,1)]+[(s*g,0,t) for s in(-1,1) for t in(-1,1)],float);P/=np.linalg.norm(P[0])
    e=min(np.linalg.norm(P[0]-p) for p in P[1:])*1.01;n=lambda i,j:np.linalg.norm(P[i]-P[j])<e;F=[(i,j,k) for i in range(12) for j in range(i+1,12) for k in range(j+1,12) if n(i,j) and n(j,k) and n(i,k)];return P,F
def geodesic(f,turn=0.):   # the triangles of a sphere of radius 1, a corner where five meet at the top; f: into how many each edge of the twenty sides is cut
    P,F=ico();u=P[0];ax=np.cross(u,(0,1,0));s=np.linalg.norm(ax);ax/=s;c=u[1];K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);M=np.eye(3)+s*K+(1-c)*K@K;P=P@M.T
    T=np.array([[np.cos(turn),0,np.sin(turn)],[0,1,0],[-np.sin(turn),0,np.cos(turn)]]);P=P@T.T;O=[]
    for i,j,k in F:
        A,B,C=P[i],P[j],P[k];q=lambda a,b:(lambda v:v/np.linalg.norm(v))(A+(B-A)*a/f+(C-A)*b/f)
        for a in range(f):
            for b in range(f-a):
                O.append((q(a,b),q(a+1,b),q(a,b+1)))
                if a+b<f-1:O.append((q(a+1,b),q(a+1,b+1),q(a,b+1)))
    O=np.array(O);n=np.cross(O[:,1]-O[:,0],O[:,2]-O[:,0]);fl=(n*O.mean(1)).sum(1)<0;O[fl]=O[fl][:,::-1];return O
class Dome:   # a dome over a round wall of radius R: springs at height ys, its crown at height A
    def __init__(s,cx,cz,R,ys,A,f=3,turn=0.):
        s.cx,s.cz,s.R,s.ys,s.A,s.f,s.turn=cx,cz,R,ys,A,f,turn;s.yc=(A*A-ys*ys-R*R)/(2*(A-ys));s.r=A-s.yc
        T=geodesic(f,turn);s.T=T*s.r+(cx,s.yc,cz);n=np.cross(s.T[:,1]-s.T[:,0],s.T[:,2]-s.T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True);k=(n[:,1]>.03)&(s.T[:,:,1].max(1)>ys-.45);s.T,s.n=s.T[k],n[k]
    def planes(s,out=0.):   # as y = a x + b z + c, moved out by so much
        d=(s.n*s.T[:,0]).sum(1)+out;return np.stack([-s.n[:,0]/s.n[:,1],-s.n[:,2]/s.n[:,1],d/s.n[:,1]],1)
    def edges(s):   # every strut once: its two ends and the way out between its two triangles
        E={}
        for t,n in zip(s.T,s.n):
            for i in range(3):
                a,b=t[i],t[(i+1)%3];k=tuple(sorted((tuple(a.round(4)),tuple(b.round(4)))));E.setdefault(k,[]).append(n)
        return [(np.array(k[0]),np.array(k[1]),sum(v)/np.linalg.norm(sum(v))) for k,v in E.items()]
    def find(s,az,el):   # the triangle that looks towards az (0 = +x, 90 = +z), el degrees up
        a,e=az*pi/180,el*pi/180;return int(np.argmax(s.n@np.array([np.cos(a)*np.cos(e),np.sin(e),np.sin(a)*np.cos(e)])))
def ring(cx,cz,R,n=60):t=np.arange(n)/n*2*pi;return np.stack([cx+R*np.cos(t),cz+R*np.sin(t)],1)
