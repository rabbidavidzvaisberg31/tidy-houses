#!/usr/bin/env python3
# Moving water in the finished models: takes jets, curtains and streams out of the still water and the glass and stores them as the material 'flow',
# so that the engine (water.gd) can let them run or stop. Writes what each of them does, and where its streams land, into water.json.
#   python3 flow.py [ids]   (after clocks.py; a model that has been done keeps its streams)
import sys,json,os,numpy as np
from clocks import read,write,comps,D
K=dict(an_wfo=3,eg_fnt=3,foun2=3,foun3=3,pondw=3,sprnk=1,bc_fnt=3,pr_fnt=3,ky_wat=3,vn_fnt=3,ri_fnt=3,cs_fnt=3,pk_spl=3,pk_fnt=1,tc_kid=3,wl_fot=1,wl_pul=1,pe_how=3,pe_hos=3,gy_fal=3,na_bwl=3,na_pol=3)
def do(i):
    H,L,tail=read(i);lo,sp=np.array(H['lo']),np.array(H['sp']);W=lambda q:q['P']/65535.*sp+lo;new=[];land=[]
    if any(q['p']['m']=='flow' for q in L):new=[q for q in L if q['p']['m']=='flow'];land=[p for q in new for c in comps(W(q),q['I']) for p in foot(W(q)[np.unique(q['I'].reshape(-1,3)[c])])];return save(i,land,0)
    out=[]
    for q in L:
        if q['p']['m'] not in('water','clear','glass'):out.append(q);continue
        P=W(q);F=q['I'].reshape(-1,3);mv=np.zeros(len(P),bool);n=0
        for c in comps(P,q['I']):
            v=np.unique(F[c]);s=np.ptp(P[v],axis=0)
            if s[1]>.045 and not(i=='gy_fal' and 0):mv[v]=True;n+=1;land+=foot(P[v])
        def cut(keep):
            ok=lambda I:I.reshape(-1,3)[keep[I.reshape(-1,3)].all(1)].ravel();r=dict(q);r['p']=dict(q['p']);r['I']=ok(q['I']);r['l']=[(e,ok(x)) for e,x in q['l']];r['l']=[(e,x) for e,x in r['l'] if len(x)]
            u=np.unique(np.concatenate([r['I']]+[x for e,x in r['l']])).astype(np.int64);mp=np.zeros(len(P),np.int64);mp[u]=np.arange(len(u))
            for a in 'PNUC':r[a]=q[a][u]
            r['I']=mp[r['I']];r['l']=[(e,mp[x]) for e,x in r['l']];return r
        if n:
            f=cut(mv);f['p']['m']='flow';new.append(f)
            if (~mv).any():
                r=cut(~mv)
                if len(r['I']):out.append(r)
        else:out.append(q)
        print('  ',i,q['p']['m'],n,'streams')
    if new:write(i,H,out+new,tail)
    save(i,land,1)
def foot(P):
    s=np.ptp(P,axis=0);w=max(s[0],s[2]);y=P[:,1].min()
    if w>.45:return []
    q=P[P[:,1]<y+.02];return [[*[round(float(v),3) for v in(q[:,0].mean(),y+.012,q[:,2].mean())],.07 if s[1]>.2 else .045]]
def save(i,land,say):
    T=json.load(open('water.json'));q=[]
    for p in land:
        if all(np.hypot(p[0]-a[0],p[2]-a[2])>.04 for a in q):q.append(p)
    T[i]=dict(k=K[i]);
    if q and i not in('gy_fal','sprnk','pondw'):T[i]['s']=q[:40]
    json.dump(T,open('water.json','w'),separators=(',',':'))
if __name__=='__main__':
    for i in [x for x in(sys.argv[1:] or K) if x in K and os.path.exists(D+x+'.bin')]:do(i)
