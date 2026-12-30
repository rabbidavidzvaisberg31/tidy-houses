"""Overhead garage doors, 4.70 x 2.20: shut, or rolled back along the ceiling on their tracks (used by conv.py)"""
import numpy as np
from math import pi
import kit2
M,B,T,cy,OO=kit2.M,kit2.B,kit2.T,kit2.cy,lambda f,*a,**k:lambda:f(*a,**k)
W,H,N=4.70,2.20,4
def section(st,k):   # one of the four sections, lying in x-y with its middle at the origin, outside towards -z
    m=M();h=H/N;F_='front';C=(1,1,1)
    if st=='m':   # flush frames with frosted panes
        n=4;s=.05
        for y in(-1,1):B(m,F_,W-.02,s,.045,(0,y*(h-s)/2,0),C,r=.003,seg=.2)
        for i in range(n+1):B(m,F_,s,h-2*s,.045,(-W/2+.01+s/2+i*(W-.02-s)/n,0,0),C,r=.003,seg=.2)
        B(m,'clear',W-.08,h-2*s+.01,.008,(0,0,0),r=.001,seg=.3);return m
    if st=='w':   # narrow boards of hardwood with shadow gaps, on a dark back
        B(m,'black',W-.02,h,.016,(0,0,.010),(.5,.45,.42),r=.001,seg=.4);n=6;q=h/n
        for i in range(n):c=[(.62,.41,.27),(.56,.36,.235),(.66,.45,.30)][(i*2+k)%3];B(m,'oak',W-.02,q-.010,.022,(0,-h/2+(i+.5)*q,-.008),c,r=.002,seg=.4)
        B(m,'oak',W-.05,h-.010,.006,(0,0,.021),(.86,.72,.56),r=.001,seg=.4)   # seen from the garage: pale boards on upright battens
        for i in range(5):B(m,'oak',.07,h-.012,.018,((i-2)*(W-.16)/4,0,.032),(.74,.58,.42),r=.003,seg=.3)
        if k==1:T(m,'steel',[(-.30,.0,-.019),(-.28,0,-.060),(.28,0,-.060),(.30,0,-.019)],.009,k=8)
        return m
    if st=='s':   # flush, with ribs pressed into each section and three diamond panes
        t=k==N-1;q=(W-.02)/3
        if not t:
            B(m,F_,W-.02,h,.026,(0,0,.004),C,r=.002,seg=.10)
            for i in range(3):[B(m,F_,q-.16,.085,.026,((i-1)*q,y,-.012),C,r=.008,seg=.2) for y in(-.125,.125)]
            if k==1:T(m,'carsil',[(-.11,.0,-.005),(-.09,0,-.055),(.09,0,-.055),(.11,0,-.005)],.010,k=8)
        else:
            for i in range(3):   # a square pane stood on its corner, filled in round about
                x=(i-1)*q;e=.19
                for sx in(-1,1):
                    for sy in(-1,1):
                        P=np.array([(x+sx*e,0,z) for z in(-.009,.017)]+[(x+sx*q/2,0,z) for z in(-.009,.017)]+[(x+sx*q/2,sy*h/2,z) for z in(-.009,.017)]+[(x,sy*h/2,z) for z in(-.009,.017)]+[(x,sy*e,z) for z in(-.009,.017)])
                        for z_,nz in((0,-1),(1,1)):
                            Q=P[z_::2];f=np.array([[0,a,a+1] for a in(1,2,3)]);n_=np.cross(Q[f[0][1]]-Q[0],Q[f[0][2]]-Q[0])[2];f=f if n_*nz>0 else f[:,::-1];m.add(F_,Q,f,Q[:,:2],C,np.tile([0,0,float(nz)],(5,1)))
                        T(m,F_,[(x+sx*e,0,-.012),(x,sy*e,-.012)],.012,k=5)
                B(m,'clear',2*e,2*e,.004,(x,0,.004),r=.001,seg=.4)
        return m
    top=k==N-1;q=(W-.02)/4
    B(m,F_,W-.02,h,.026,(0,0,.008),C,r=.002,seg=.06) if not top else None
    for i in range(4):
        x=-W/2+.01+q*(i+.5)
        for s in(-1,1):B(m,F_,.085,h,.045,(x+s*(q/2-.0425),0,-.004),C,r=.004,seg=.2)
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
SP=lambda st:(H+.13,2.50) if st in'sw' else (H+.30,.075)   # the springs: over the opening, or behind the rails where the ceiling is low
def door(st,o=False):
    global W;W=3.04 if st in'sw' else 4.70;m=M();yo=H+.115
    for k in range(N):
        l=section(st,k)
        if not o:m.merge(l,(0,.004+H/N*(k+.5),.0))
        else:m.merge(l,(0,yo,.17+H/N*(k+.5)),rx=pi/2)
    for s in(-1,1):   # the tracks, rollers' brackets and the spring bar
        x=s*(W/2+.035);pts=[(x,.05,.055),(x,H-.10,.055),(x,H+.05,.10),(x,H+.115,.24),(x,H+.115,1.3),(x,H+.115,2.5)];T(m,'steel',pts,.013,n=26)
        cy(m,'black',.045,.86,(s*.62-.43,*SP(st)),rz=-pi/2,n=20)
    y,z=SP(st);T(m,'alu',[(-W/2-.035,y,z),(0,y,z),(W/2+.035,y,z)],.013,n=8)
    return m
CT=['#f4f2ec','#d8cfc0','#26374a','#5d7468','#8fb8c4','#c8453c','#35373a','#17171a','#6b4a33','#a97b52']
GAR=[(i+('_o' if o else ''),n if not o else '',w+' garage door overhead roll up car' if not o else '','d','Doors',OO(door,s,bool(o)),CT) for i,n,w,s in(('drgar','Carriage garage door','classic craftsman farmhouse','c'),('drgam','Glass-panel garage door','modern aluminium window','m'),('drgas','Single garage door with diamond windows','1950s fifties ranch split level narrow','s'),('drgasw','Single garage door of hardwood boards','modern slatted timber narrow','w')) for o in(0,1)]
