"""Pointed arches: the curve, its fill, bars, mouldings and leaded panes. Used by several houses."""
import numpy as np,make as K,vic
from math import pi
from ext import *
def arcy(a,b,ys,x):W=b-a;return ys+np.sqrt(max(W*W-((b-x) if x<(a+b)/2 else (x-a))**2,0))   # a pointed arch over a..b
def fill(m,mat,al,q0,q1,a,b,y1,f,n=9,up=True,C=(1,1,1)):   # what lies between a curve and the straight edge y1, from q0 (front) to q1 (back)
    P=[];F=[];N=[];pt=(lambda u,y,q:(u,y,q)) if al else (lambda u,y,q:(q,y,u));s=1 if q0>q1 else -1
    def quad(p,nn):
        k=len(P);P.extend(p);N.extend([nn]*4);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0])
        if np.linalg.norm(v)<1e-9:v=np.cross(np.array(p[2])-p[0],np.array(p[3])-p[0])
        F.extend([[k,k+1,k+2],[k,k+2,k+3]] if v@np.array(nn)>0 else [[k,k+2,k+1],[k,k+3,k+2]])
    xs=np.concatenate([np.linspace(a,(a+b)/2,n),np.linspace((a+b)/2,b,n)[1:]])
    for u,v in zip(xs[:-1],xs[1:]):
        fu,fv=f(u),f(v)
        for q,e in((q0,s),(q1,-s)):quad([pt(u,fu,q),pt(v,fv,q),pt(v,y1,q),pt(u,y1,q)],pt(0,0,e))
        nn=np.array([fv-fu,-(v-u)] if up else [-(fv-fu),(v-u)]);nn=nn/np.linalg.norm(nn);quad([pt(u,fu,q0),pt(v,fv,q0),pt(v,fv,q1),pt(u,fu,q1)],pt(nn[0],nn[1],0))
    m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),C,np.array(N,float))
def sheet(m,al,q,p,C):   # one piece of colored glass
    p=[(u,y,q) if al else (q,y,u) for u,y in p];P=np.array(p,float);k=len(P);F=np.array([[0,i,i+1] for i in range(1,k-1)]);n=(0,0,1.) if al else (1.,0,0);m.add('stain',P,F,np.zeros((k,2)),C,np.tile(n,(k,1)))
def rod(m,mat,al,q,a,b,w=.012,d=.02):   # a straight bar in the plane of a window
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));t=np.arctan2(b[1]-a[1],b[0]-a[0]);c=(a+b)/2
    if al:vic.bx(m,mat,l,w,d,(c[0],c[1],q),rz=t,r=.002,seg=.6)
    else:vic.bx(m,mat,d,w,l,(q,c[1],c[0]),rx=-t,r=.002,seg=.6)
COB=(.10,.22,.80);RUB=(.80,.07,.09);AMB=(1.,.66,.14);GRN=(.14,.55,.27);VIO=(.48,.20,.66);PAL=(.90,.93,.80)
def lancet(m,k,g,al,q,a,b,y0,y1,n):   # colored borders and a colored head; the middle stays clear, to look out
    W=b-a;ys=y1-W*.866;c=(a+b)/2;t=.085 if W>1 else .07;y=y0+.05;f=lambda x:arcy(a,b,ys,x);h=.24;i=0;e=.05
    while y<ys-.02:
        z=min(y+h,ys)
        for s,x in((0,a+e),(1,b-e-t)):sheet(g,al,q,[(x,y),(x+t,y),(x+t,z),(x,z)],(COB,RUB,COB,AMB)[(i+s)%4]);rod(k,'black',al,q,(x,z),(x+t,z),.008,.012)
        y=z;i+=1
    for x in(a+e+t,b-e-t):rod(k,'black',al,q,(x,y0),(x,ys),.010,.014)
    rod(k,'black',al,q,(a,ys),(b,ys),.014,.016)
    A=[(x,f(x)) for x in np.linspace(a,b,13)]
    for j in range(6):P=[(c,ys),*A[j*2:j*2+3]];sheet(g,al,q,P,(COB,AMB,RUB,RUB,AMB,COB)[j]);rod(k,'black',al,q,(c,ys),A[j*2+2],.008,.012) if j<5 else None
def rose(m,k,g,al,q,cx,cy,r):
    p=lambda R_,t:(cx+R_*np.sin(t),cy+R_*np.cos(t));w=lambda r0,r1,t0,t1,C,n=4:[sheet(g,al,q,[p(r0,u),p(r1,u),p(r1,v),p(r0,v)],C) for u,v in zip(np.linspace(t0,t1,n+1)[:-1],np.linspace(t0,t1,n+1)[1:])]
    w(0,.20,0,2*pi,AMB,16)
    for i in range(8):t=i*pi/4;w(.20,.60,t-pi/8,t+pi/8,(COB,RUB)[i%2]);rod(m,'white',al,q,p(.18,t-pi/8),p(r,t-pi/8),.030,.05)
    for i in range(16):t=i*pi/8;w(.60,r,t,t+pi/8,(VIO,AMB,GRN,COB)[i%4],2)
    for R_,th,n in((.20,.03,16),(.60,.028,24),(r-.01,.05,32)):[rod(m,'white',al,q,p(R_,j*2*pi/n),p(R_,(j+1)*2*pi/n),th,.055) for j in range(n)]
    for i in range(16):rod(k,'black',al,q,p(.60,i*pi/8),p(r,i*pi/8),.012,.016)
def hood(bar,w,a,b,ys,at,o,W=.09,d=.07,n=7):   # a stone moulding that follows the arch
    pts=[(x,arcy(a-W/2,b+W/2,ys,x)) for x in np.linspace(a-W/2,(a+b)/2,n)]+[(x,arcy(a-W/2,b+W/2,ys,x)) for x in np.linspace((a+b)/2,b+W/2,n)[1:]]
    for (u,y),(v,z) in zip(pts[:-1],pts[1:]):
        l=np.hypot(v-u,z-y)+.02;t=np.arctan2(z-y,v-u);bar(w,(u+v)/2,(y+z)/2,at,o,l,W,d,t)
