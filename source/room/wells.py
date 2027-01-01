#!/usr/bin/env python3
# The fountains that are part of a house or its garden: where their water runs. Writes godot/wells.gd (python3 wells.py).
# IN: in the house itself (drawn by the house when you are in it); OUT: in its garden, not on row house lots. House frame: x, floor height, z.
from math import *
R=lambda v:[round(float(x),3) for x in v]
def up(y0,h,r,y1,n,w=.007,a0=0.):   # n jets that rise from one spot, open like a flower and fall back to height y1 at radius r
    T=[];S=[]
    for i in range(n):
        a=a0+2*pi*i/n;c,s=cos(a),sin(a);p=[w];d=y1-y0;b=(4*h-0)*.5+sqrt(max(0,(2*h)**2-0)) if 0 else 0
        for k in range(10):
            t=k/9;tp=.42;y=y0+h*(1-((t-tp)/tp)**2) if t<=tp else y0+h-(y0+h-y1)*((t-tp)/(1-tp))**2;p+=[r*t*c,y,r*t*s]
        T.append(R(p));S.append(R([r*c,y1+.006,r*s,.055]))
    return T,S
def spill(r0,y0,r1,y1,n,w=.008,a0=0.):   # water over the rim of a bowl, in n strands
    T=[];S=[]
    for i in range(n):
        a=a0+2*pi*i/n;c,s=cos(a),sin(a);p=[w]
        for r,y in((r0-.05,y0-.004),(r0,y0+.006),(r0+(r1-r0)*.35,y0-.025)):p+=[r*c,y,r*s]
        for k in range(1,6):t=k/5;p+=[(r0+(r1-r0)*(.35+.65*sqrt(t)))*c,y0-.025+(y1-y0+.025)*t,(r0+(r1-r0)*(.35+.65*sqrt(t)))*s]
        T.append(R(p));S.append(R([r1*c,y1+.006,r1*s,.07]))
    return T,S
def well(b,*g):   # b: how far a finger reaches (radius, bottom, top)
    q=dict(k=3,t=[],s=[],b=b)
    for t,s in g:q['t']+=t;q['s']+=s
    return q
def fall(x0,y0,z0,x1,y1,z1,w):   # out of a spout and down
    p=[w,x0,y0,z0]
    for k in range(1,8):t=k/7;p+=[x0+(x1-x0)*sqrt(t),y0+(y1-y0)*t**1.6,z0+(z1-z0)*sqrt(t)]
    return [R(p)],[R([x1,y1+.006,z1,.10])]
def chan():   # the crossing jets over the long garden channel
    T=[];S=[];z=-14.0+.9;b=.09
    while z<8.4-.4:
        if not -10.9<z<-8.9:
            for s in(-1,1):
                p=[.008]
                for k in range(9):t=k/8;p+=[s*.50+(-s*.10-s*.50)*t,.16+4*.62*t*(1-t)-.07*t,z]
                T.append(R(p));S.append(R([-s*.10,b+.01,z,.06]))
        z+=1.35
    return T,S
DISH=well([.85,0,.8],up(.40,.16,.16,.405,4))
NZ=1.   # (kept for the numbers below)
IN=dict(
 riad=[(0,0,0,well([1.1,0,1.2],up(.92,.26,.21,.797,6),spill(.40,.822,.50,.302,10,a0=.2))),(2.74,0,0,well([.55,.3,1.4],fall(.045,1.035,0,-.03,.43,0,.013)))],
 pueb=[(3.69,0,-.15,well([.45,.3,1.4],fall(0,1.195,0,-.05,.415,0,.013)))],
 andal=[(0,0,None,well([.95,0,1.3],up(1.11,.24,.22,.925,5),spill(.43,.932,.53,.345,10)))],
 villa=[(2.75,0,5.2,well([1.1,0,1.9],up(1.76,.20,.12,1.57,4),spill(.23,1.58,.30,1.195,6),spill(.50,1.222,.62,.445,12)))])
OUT=dict(
 spanish=[(-.4,-.45,-11.6,well([1.4,0,1.6],up(1.29,.24,.10,1.318,4),spill(.17,1.33,.26,1.035,6),spill(.46,1.062,.62,.345,10)))],
 chato=[(0.,-.90,-28.55,well([1.6,0,3.0],up(2.70,.75,.42,2.425,6,.012),spill(.76,2.445,.95,1.675,12,.012),spill(1.50,1.705,1.85,.31,20,.013)))],
 bohem=[(3.6,-.90,-37.4,well([1.1,0,2.9],up(2.58,.55,.28,2.325,5,.010),spill(.52,2.345,.68,1.645,10,.010),spill(1.06,1.665,1.35,.34,16,.011)))],
 pent=[(-1.2,-.30,-13.0,well([1.4,0,1.7],up(1.42,.40,.32,1.118,6),spill(.58,1.105,.74,.405,12)))],
 chalet=[],
 nasr=[(21.6,-.45,0,well([.6,0,.7],chan())),(21.6,-.45,-15.0,DISH),(21.6,-.45,9.4,DISH)])
def chalet():   # a hollowed log with a spout from a post, as in the street file: p, q its ends
    p=(4.7,8.2);q=(6.8,8.6);l=hypot(q[0]-p[0],q[1]-p[1]);d=((q[0]-p[0])/l,(q[1]-p[1])/l);c=((p[0]+q[0])/2,(p[1]+q[1])/2);g=(c[0]+d[0]*(l/2+.16),c[1]+d[1]*(l/2+.16));e=(g[0]-d[0]*.42,g[1]-d[1]*.42)
    return [(round(e[0],3),-.45,round(e[1],3),well([.5,.3,1.1],fall(0,.86,0,-d[0]*.08,.585,-d[1]*.08,.014)))]
OUT['chalet']=chalet()
if __name__=='__main__':
    import json,andal
    cz=(andal.CB+andal.CF)/2;IN['andal']=[(0,0,round(cz,3),IN['andal'][0][3])]
    j=lambda D:json.dumps({h:[[x,y,z,w] for x,y,z,w in v] for h,v in D.items()},separators=(',',':'))
    open('godot/wells.gd','w').write('# made by wells.py: the water of the fountains that belong to a house (IN) or stand in its garden (OUT)\nconst IN = '+j(IN)+'\nconst OUT = '+j(OUT)+'\n');print({h:[len(w[3]['t']) for w in v] for h,v in {**IN,**OUT}.items()})
