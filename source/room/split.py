"""Finds the separate objects inside a set (three tomatoes, a pair of pillows) so a set can be taken apart"""
import numpy as np
def comps(P,F):   # connected pieces of a mesh, joining points that share a place
    _,inv=np.unique(np.round(P,5),axis=0,return_inverse=True);inv=inv.ravel();par=np.arange(inv.max()+1);f=inv[F]
    while 1:
        a=par[f].min(1);new=par.copy();[np.minimum.at(new,f[:,i],a) for i in range(3)];new=new[new];new=np.minimum(new,new[new])
        if (new==par).all():break
        par=new
    return par[f[:,0]]
def pieces(src,spec,id=''):   # -> [(parts, name)]: the biggest lumps (or one material) lead, everything else joins the nearest leader
    how,name=spec;B=[]
    for i,p in enumerate(src):
        c=comps(p['P'],p['F'])
        for k in np.unique(c):f=np.where(c==k)[0];q=p['P'][p['F'][f]].reshape(-1,3);B.append((q.min(0),q.max(0),i,f))
    lo=np.array([b[0] for b in B]);hi=np.array([b[1] for b in B]);mid=(lo+hi)/2;V=np.prod(hi-lo+.002,axis=1);mat=[src[b[2]]['mat'] for b in B]
    if isinstance(how,int):S=list(np.argsort(-(np.prod(hi-lo,axis=1) if id=='ency' else V))[:how])
    elif how=='pairs':S=[i for i in np.argsort(-V) if mat[i]=='steel'][:2]
    elif how=='xhalf':S=[int(np.argmax(V)),max((i for i in range(len(B)) if lo[i,0]>.13),key=lambda i:V[i])]
    elif how=='touch':   # bits that touch belong together, except stacked china
        par=list(range(len(B)))
        def fd(x):
            while par[x]!=x:x=par[x]
            return x
        for i in range(len(B)):
            for j in range(i):
                if 'ceramic' not in(mat[i],mat[j]) and (np.maximum(lo[i],lo[j])-np.minimum(hi[i],hi[j])).max()<.003:par[fd(i)]=fd(j)
        S=[];gr={}
        for i in np.argsort(-V):
            if fd(i) not in gr:gr[fd(i)]=i;S.append(int(i))
    else:S=[i for i in range(len(B)) if mat[i].startswith(how)]
    if isinstance(name,str):S.sort(key=lambda i:(round(mid[i,1],2),mid[i,0]))
    G=[[] for _ in S]
    for i in range(len(B)):
        if i in S:G[S.index(i)].append(i);continue
        gap=np.maximum(0,np.maximum(lo[S]-mid[i],mid[i]-hi[S]));d=np.linalg.norm(gap,axis=1)
        if how=='paper':d=np.abs(gap[:,1])*1+np.linalg.norm((mid[S]-mid[i])[:,[0,2]],axis=1)*.6+np.abs((hi-lo)[S]-(hi-lo)[i])[:,[0,2]].max(1)*.6
        if how=='pairs':d=np.abs(mid[S]-mid[i])[:,2]
        if how=='touch':d=np.array([0. if fd(q)==fd(i) else 1. for q in S])
        d=d+1e-3*np.linalg.norm(mid[S]-mid[i],axis=1);G[int(np.argmin(d))].append(i)
    if id=='booken':G=ends(G,B,S,mat,lo,hi,mid)
    out=[]
    for j,g in enumerate(G):
        by={}
        for i in g:by.setdefault(B[i][2],[]).append(B[i][3])
        ps=[]
        for i,fs in by.items():
            p=src[i];f=p['F'][np.concatenate(fs)];u,inv=np.unique(f,return_inverse=True);ps.append(dict(mat=p['mat'],F=inv.reshape(-1,3),**{a:p[a][u] for a in 'PNUC'}))
        out.append((ps,name if isinstance(name,str) else name[j]))
    return out
def ends(G,B,S,mat,lo,hi,mid):   # books by their paper, then the two bookends
    pg=[i for i in range(len(B)) if mat[i]=='paper'];st=[i for i in range(len(B)) if mat[i] not in('paper','card')];g=[[i] for i in pg]
    for i in range(len(B)):
        if mat[i]=='card':g[int(np.argmin([abs(mid[i,0]-mid[j,0]) for j in pg]))].append(i)
    L=[i for i in st if mid[i,0]<0];R=[i for i in st if mid[i,0]>=0];return g+[x for x in(L,R) if x]
