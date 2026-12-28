"""A bench is never upright: its back leans away from the seat. id:(degrees, height where it starts to lean); used by conv.py"""
import numpy as np
LEAN=dict(obench=(10,.45),gw_gbn=(9,.41),vn_gbn=(9,.45),vn_ben=(9,.46),tu_gbn=(9,.45),pm_gbn=(10,.33),mtben=(8,.445),sb_bch=(10,.43),pl_ben=(8,.46),bs_hal=(6,.45),gw_set=(6,.43),tu_stl=(6,.45),lh_set=(6,.44),ch_cor=(8,.47),go_sof=(6,.45),go_sof2=(6,.45),csofa=(8,.45),pnben=(9,.66),pnsof=(8,.62))
def cut(p,y):   # every triangle that crosses the height y is cut there, so that the piece can bend
    F=p['F'];K=('P','N','U','C');T={k:np.asarray(p[k],float)[F] for k in K};h=T['P'][...,1]-y;out={k:[] for k in K};up=(h>1e-6).any(1);dn=(h<-1e-6).any(1);x=up&dn
    for k in K:out[k].append(T[k][~x])
    for t in np.where(x)[0]:
        for s in(1,-1):
            q=[]
            for i in range(3):
                j=(i+1)%3;a,b=h[t,i]*s,h[t,j]*s
                if a>=0:q.append((i,j,0.))
                if (a>0)!=(b>0) and abs(a-b)>1e-9 and 0<a/(a-b)<1:q.append((i,j,a/(a-b)))
            for m in range(1,len(q)-1):
                for k in K:out[k].append(np.array([[T[k][t,i]*(1-f)+T[k][t,j]*f for i,j,f in(q[0],q[m],q[m+1])]]))
    T={k:np.concatenate(out[k]) for k in K};n=len(T['P']);return dict(p,F=np.arange(n*3).reshape(-1,3),_up=np.repeat(T['P'][...,1].mean(1)>y,3),**{k:T[k].reshape(n*3,-1) for k in K})
def lean(id,src):
    deg,y=LEAN[id];t=np.tan(np.radians(deg));src=[cut(p,y) for p in src];A=np.concatenate([p['P'] for p in src]);lo,hi=A.min(0),A.max(0)
    for p in src:
        P=p['P'];N=p['N'];u=p.pop('_up');h=np.where(u,P[:,1]-y,0)
        for ax in((0,2) if id=='ch_cor' else (2,)):
            if id=='mtben':   # masonry: the wall behind stays plumb, only its face slopes
                z0,z1=lo[2]+.03,lo[2]+.15;w=np.clip((P[:,2]-z0)/(z1-z0),0,1);dw=1.*((P[:,2]>z0)&(P[:,2]<z1))/(z1-z0)
            else:
                z0=lo[ax]+.03;z1=lo[ax]+min(.62,hi[2]-lo[2])
                w=np.clip((z1-P[:,ax])/(z1-z0),0,1);dw=-1.*((P[:,ax]>z0)&(P[:,ax]<z1))/(z1-z0)
            a=np.where(u,-t*w,0);b=1-t*dw*h;nz=N[:,ax]/b;N=N.copy();N[:,1]=N[:,1]-a*nz;N[:,ax]=nz;P=P.copy();P[:,ax]-=t*w*h
        N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9);p['P']=P;p['N']=N
    A=np.concatenate([p['P'] for p in src]);l2,h2=A.min(0),A.max(0)
    for ax in(0,2):
        c=(l2[ax]+h2[ax])/2
        for p in src:p['P'][:,ax]-=c
    return src
