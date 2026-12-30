"""The opening parts of the windows: takes them out of the finished trim, so that the engine can swing, slide or lift them.
split(T,...) -> list of leaves; every trim part gets its moving corners at the end, in runs: t['lf']=[[leaf, first corner, end], ...]"""
import numpy as np
from math import pi,cos,sin
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
HUNG={'cape','colon','libr','mill','octa','sheph','cabo','cresc','sanfr','neco','farmh','neocl','montr','wald','vic','craft','lodge','school','shot','brown','treeh','lhouse','ranch','grdn','prk','club','palaf','splt'}   # the lower half lifts
SLIDE={'calco','beach','seven','eigh','cargo','mobil','bunkr','camper','van','yach','hbot','glas','kyoto'}   # one pane slides behind its neighbor
INWARD={'vien','barca','paris','sovi'}   # everything else swings out, unless a grille stands in front
def kind(nm,W,H,n):
    if nm in SLIDE:return 'slide' if W>1.05 or n>1 else 'awn' if H<1.2 else 'case'
    if H<.66 or n==1 and W>1.45*H:return 'awn'
    if nm in HUNG and W<=1.7 and H>=.8 and n==1:return 'hung'
    return 'case'
def comps(P,F):
    _,w=np.unique(np.round(P*5000).astype(int),axis=0,return_inverse=True);w=w.ravel();J=w[F];k=w.max()+1;_,c=cc(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(k,k)),False);c=c[w];K=c.max()+1;lo=np.full((K,3),9e9);hi=-lo;np.minimum.at(lo,c,P);np.maximum.at(hi,c,P);return c,lo,hi
def cut(tri,ax,at,s):   # triangles (m,3,k): what lies on the side s of the plane
    out=[]
    for t in tri:
        d=(t[:,ax]-at)*s
        if (d>=-1e-7).all():out.append(t);continue
        if (d<=1e-7).all():continue
        q=[]
        for i in range(3):
            a,b,x,y=t[i],t[(i+1)%3],d[i],d[(i+1)%3]
            if x>=0:q.append(a)
            if x*y<0:q.append(a+(b-a)*(x/(x-y)))
        out+=[np.array([q[0],q[i],q[i+1]]) for i in range(1,len(q)-1)]
    return np.array(out).reshape(-1,3,tri.shape[2])
BX=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])/2
def bar(lo,hi,k):   # a plain bar
    lo,hi=np.minimum(lo,hi),np.maximum(lo,hi);C=(lo+hi)/2+BX*(hi-lo);T=[]
    for n,(a,b,c,d) in(((0,0,-1),(0,3,2,1)),((0,0,1),(4,5,6,7)),((-1,0,0),(0,4,7,3)),((1,0,0),(1,2,6,5)),((0,-1,0),(0,1,5,4)),((0,1,0),(3,7,6,2))):
        v=lambda i:np.r_[C[i],n,np.zeros(k-6)];T+=[[v(a),v(b),v(c)],[v(a),v(c),v(d)]]
    return np.array(T,float)
def split(T,win,RMS,Y0,nm,ways=(),deep=None):   # deep: how much further out than usual the frame of each window sits
    IT={}
    for key,t in T.items():
        if len(t['F'])==0:continue
        P=np.asarray(t['P'],float);F=np.asarray(t['F']);IT[key]=(t,P,F,*comps(P,F))
    LV=[];W_=[];take={k:np.zeros(len(v[4]),bool) for k,v in IT.items()};add={}   # key -> [(leaf, triangles)]
    for i,(r,w,a,b,s,h,n) in enumerate(win):
        W_.append([]);
        if not n:continue
        R=RMS[r];y0=Y0[r]+s;y1=Y0[r]+h;u=0 if w in(0,2) else 2;z=2-u;sg=1 if w<2 else -1;at=(R[4],R[2],R[5],R[3])[w]-sg*(deep[i] if deep else 0);W,Hh=b-a,h-s
        if any(d['a']==r and d['wa']==w and d['p']<b and d['q']>a for d in ways):continue   # a glass wall with a way through already stands open
        L=[];grille=False
        for key,(t,P,F,c,lo,hi) in IT.items():
            if key[1]<4 and key[1]!=w and key[0]==r:continue
            A,B=sg*(lo[:,z]-at),sg*(hi[:,z]-at);A,B=np.minimum(A,B),np.maximum(A,B);k=(lo[:,u]>a-.012)&(hi[:,u]<b+.012)&(lo[:,1]>y0-.012)&(hi[:,1]<y1+.012)&(B<.03)&(A>-.40)&~take[key]
            grille|=bool((k&(A<-.156)).any());k&=A>-.156
            if k.any():L.append((key,np.flatnonzero(k)))
        if not L:continue
        kd=kind(nm,W,Hh,n);ins=grille or nm in INWARD;pt=lambda x,y,o:np.array([x,y,at+sg*o] if u==0 else [at+sg*o,y,x],float);up=np.array([0,1.,0]);al=np.eye(3)[u];inn=sg*np.eye(3)[z]
        def hinge(p,ax,g,c):   # turn whichever way leads out (or in)
            q=c-p;v=np.cross(ax,q)@inn;return dict(p=p.round(4).tolist(),a=(ax*(1 if (v>0)==ins else -1)).tolist(),g=round(g,3))
        po=-.008 if ins else -.128;m=(a+b)/2;ym=(y0+y1)/2;big=max(R[3]-R[2],R[5]-R[4]);cuts=[];g=1.38 if ins else 1.2
        if kd=='awn':cuts=[([],hinge(pt(m,y1-.01,-.128),al,.50,pt(m,ym,-.10)) if not ins else hinge(pt(m,y0+.01,-.008),al,.42,pt(m,ym,-.05)))]   # hung from the top; behind a grille it tips in from the bottom
        elif kd=='hung':cuts=[([(1,ym,-1)],dict(d=[0,round(Hh/2-.10,4),0],s=(inn*.072).round(4).tolist()))]
        elif kd=='slide':
            pw=W/max(n,2);cuts=[([(u,a+pw,-1)],dict(d=(al*(pw-.07)).round(4).tolist(),s=(inn*.072).round(4).tolist()))]
        elif n<2 and W<.78:cuts=[([],hinge(pt(a+.01,0,po),up,g,pt(m,0,-.09)))]
        else:
            q=m if n<3 else None;pw=W/n;cuts=[([(u,q or a+pw,-1)],hinge(pt(a+.01,0,po),up,g,pt(a+.3,0,-.09))),([(u,q or b-pw,1)],hinge(pt(b-.01,0,po),up,g,pt(b-.3,0,-.09)))]
        base=max(((len(k),key) for key,k in L if key[1]<27 and key[2]!='stain'),default=(0,None))[1]
        for pl,mv in cuts:
            j=len(LV);LV.append(dict(w=i,k=kd,**mv));W_[-1].append(j);span=[False]*len(pl)
            for key,k in L:
                t,P,F,c,lo,hi=IT[key];q=[np.asarray(t['N'],float)]+([np.asarray(t['C'],float)] if t.get('C') is not None else []);V=np.concatenate([P,*q],1);tr=V[F[np.isin(c[F[:,0]],k)]]
                for ax,p_,sd in pl:tr=cut(tr,ax,p_,sd)
                if len(tr):add.setdefault(key,[]).append((j,tr))
                for e,(ax,p_,sd) in enumerate(pl):
                    o=1 if ax!=1 else u;ok=(np.abs((lo[k,ax]+hi[k,ax])/2-p_)<.05)&(hi[k,o]-lo[k,o]>.75*(Hh if o==1 else W));span[e]|=bool(ok.any()) and key[1]<27
            for e,(ax,p_,sd) in enumerate(pl):   # the edge where two halves meet needs a rail of its own
                if span[e] or base is None:continue
                k=next(iter(add[base]))[1].shape[2] if base in add else 6
                lo3=pt(p_,y0+.004,-.127) if ax!=1 else pt(a+.004,p_,-.127);hi3=pt(p_+sd*.042,y1-.004,-.083) if ax!=1 else pt(b-.004,p_+sd*.042,-.083);add.setdefault(base,[]).append((j,bar(lo3,hi3,k)))
        rest=[]   # what no leaf took stays where it is
        for key,k in L:
            take[key][k]=True;t,P,F,c,lo,hi=IT[key]
            for ax,p_,sd in ([cuts[0][0][0]] if len(cuts)==1 and cuts[0][0] else [cuts[0][0][0],cuts[1][0][0]] if len(cuts)==2 and n>2 else []):rest.append((ax,p_,sd))
            if rest:
                q=[np.asarray(t['N'],float)]+([np.asarray(t['C'],float)] if t.get('C') is not None else []);V=np.concatenate([P,*q],1);tr=V[F[np.isin(c[F[:,0]],k)]]
                for ax,p_,sd in rest:tr=cut(tr,ax,p_,-sd)
                if len(tr):add.setdefault(key,[]).append((-1,tr))
            rest=[]
        if len(cuts)==1 and cuts[0][0] and base is not None and not span[0]:   # and so does the half that stays
            (ax,p_,sd)=cuts[0][0][0];k=add[base][0][1].shape[2];lo3=pt(p_,y0+.004,-.127) if ax!=1 else pt(a+.004,p_,-.127);hi3=pt(p_-sd*.036,y1-.004,-.083) if ax!=1 else pt(b-.004,p_-sd*.036,-.083);add[base].append((-1,bar(lo3,hi3,k)))
    for key,A in add.items():
        t,P,F,c,lo,hi=IT[key];keep=~take[key][c[F[:,0]]];F0=F[keep];us,inv=np.unique(F0,return_inverse=True);has=t.get('C') is not None;out=dict(t);p=[P[us]];nn=[np.asarray(t['N'],float)[us]];cc_=[np.asarray(t['C'],float)[us]] if has else [];f=[inv.reshape(-1,3)] if len(F0) else [];o=len(us);lf=[]
        for j,tr in sorted(A,key=lambda q:q[0]):
            v=tr.reshape(-1,tr.shape[2]);v_,iv=np.unique(np.round(v,5),axis=0,return_inverse=True);p.append(v_[:,:3]);nq=v_[:,3:6];nn.append(nq/np.maximum(np.linalg.norm(nq,axis=1,keepdims=True),1e-9));cc_.append(v_[:,6:6+(np.asarray(t['C']).shape[1] if has else 0)]);f.append(iv.reshape(-1,3)+o)
            if j>=0:
                if lf and lf[-1][0]==j:lf[-1][2]=o+len(v_)
                else:lf.append([j,o,o+len(v_)])
            o+=len(v_)
        out.update(P=np.concatenate(p),N=np.concatenate(nn),F=np.concatenate(f).astype(F.dtype));out['lf']=lf
        if has:out['C']=np.concatenate(cc_)
        for k in [k for k in out if k not in('P','N','F','C','lf') and hasattr(out[k],'__len__') and len(out[k])==len(P)]:del out[k]
        T[key]=out
    return LV,W_
