"""Overhead garage doors, 4.70 x 2.20: shut, or rolled back along the ceiling on their tracks (used by conv.py)"""
import numpy as np
from math import pi
import kit2
M,B,T,cy,OO=kit2.M,kit2.B,kit2.T,kit2.cy,lambda f,*a,**k:lambda:f(*a,**k)
W,H,N=4.70,2.20,4
def section(st,k):   # one of the four sections, lying in x-y with its middle at the origin, outside towards -z
    m=M();h=H/N-.006;F_='front';C=(1,1,1)
    if st=='m':   # flush frames with frosted panes
        n=4;s=.05
        for y in(-1,1):B(m,F_,W-.02,s,.045,(0,y*(h-s)/2,0),C,r=.003,seg=.2)
        for i in range(n+1):B(m,F_,s,h-2*s,.045,(-W/2+.01+s/2+i*(W-.02-s)/n,0,0),C,r=.003,seg=.2)
        B(m,'clear',W-.08,h-2*s+.01,.008,(0,0,0),r=.001,seg=.3);return m
    top=k==N-1;q=(W-.02)/4
    B(m,F_,W-.02,h,.026,(0,0,.008),C,r=.002,seg=.2) if not top else None
    for i in range(4):
        x=-W/2+.01+q*(i+.5)
        for s in(-1,1):B(m,F_,.085,h,.045,(x+s*(q/2-.044),0,-.004),C,r=.004,seg=.2)
        if top:
            for y in(-1,1):B(m,F_,q-.17,.085,.045,(x,y*(h/2-.043),-.004),C,r=.004,seg=.2)
            B(m,'clear',q-.16,h-.16,.006,(x,0,0),r=.001,seg=.3)
            for j in(-1,0,1):B(m,F_,.022,h-.16,.03,(x+j*(q-.17)/4,0,-.004),C,r=.003,seg=.2)
        else:
            if k in(0,2):B(m,F_,q-.17,.085,.045,(x,(-1 if k==0 else 1)*(h/2-.043),-.004),C,r=.004,seg=.2)
            for j in(-1,0,1):B(m,F_,.012,h-.02,.034,(x+j*(q-.17)/4,0,.002),C,r=.003,seg=.2)
            if k==1 and i in(1,2):T(m,'black',[(x+(.42 if i==1 else -.42),-.09,-.028),(x+(.42 if i==1 else -.42),-.07,-.062),(x+(.42 if i==1 else -.42),.07,-.062),(x+(.42 if i==1 else -.42),.09,-.028)],.009,k=6)
            if i in(0,3) and k in(0,2):B(m,'black',.36,.035,.008,(x+(-1 if i==0 else 1)*(q/2-.20),0,-.030),r=.002)
    return m
def door(st,o=False):
    m=M();yo=H+.115
    for k in range(N):
        l=section(st,k)
        if not o:m.merge(l,(0,.004+H/N*(k+.5),.0))
        else:m.merge(l,(0,yo,.17+H/N*(N-1-k+.5)),rx=pi/2)
    for s in(-1,1):   # the tracks, rollers' brackets and the spring bar
        x=s*(W/2+.035);pts=[(x,.05,.055),(x,H-.10,.055),(x,H+.05,.10),(x,H+.115,.24),(x,H+.115,1.3),(x,H+.115,2.5)];T(m,'steel',pts,.013,n=26)
        B(m,'alu',.03,.42,.03,(x,H+.32,2.40),r=.002)
        cy(m,'black',.045,.86,(s*.62-.43,H+.30,.075),rz=-pi/2,n=20)
    T(m,'alu',[(-W/2,H+.30,.075),(0,H+.30,.075),(W/2,H+.30,.075)],.013,n=8)
    return m
CT=['#f4f2ec','#d8cfc0','#26374a','#5d7468','#8fb8c4','#c8453c','#35373a','#17171a','#6b4a33','#a97b52']
GAR=[(i+('_o' if o else ''),n if not o else '',w+' garage door overhead roll up car' if not o else '','d','Doors',OO(door,s,bool(o)),CT) for i,n,w,s in(('drgar','Carriage garage door','classic craftsman farmhouse','c'),('drgam','Glass-panel garage door','modern aluminium window','m')) for o in(0,1)]
